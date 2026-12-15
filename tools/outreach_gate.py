"""One MSI dispatcher for both seats. See projects/money-desk/OUTREACH-GATE.md."""
from contextlib import closing
from datetime import UTC, datetime
import json
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
from uuid import uuid4
from zoneinfo import ZoneInfo

from outreach_delivery import Gmail
from outreach_rules import (ACTORS, ID, Refused, compose, confirm_page, digest, fetch_page,
                            principal_office, receipt, require)

ROOT = Path(__file__).resolve().parents[1]
HOME = Path.home() / ".heartbeat-outreach"
LOG = ROOT / "projects/money-desk/OUTREACH-LOG.md"
FILING = ROOT / "projects/life/llc-filing-2026-10-08/RECORD.md"
MATCH = "(company=? OR domain=? OR recipient=?)"
CREATE = """
CREATE TABLE attempts (
    id TEXT PRIMARY KEY, day TEXT NOT NULL, company TEXT NOT NULL,
    domain TEXT NOT NULL, recipient TEXT NOT NULL, proof TEXT NOT NULL,
    phase TEXT NOT NULL, source TEXT NOT NULL, actor TEXT NOT NULL,
    started TEXT NOT NULL, result TEXT NOT NULL, thread TEXT,
    UNIQUE(company, phase), UNIQUE(domain, phase), UNIQUE(recipient, phase)
);
CREATE INDEX starts ON attempts(day,phase);
CREATE TABLE suppressed (fingerprint TEXT PRIMARY KEY, reason TEXT NOT NULL);
"""


def run_tool(arguments):
    # Helpers read their own configuration. They never inherit the sender credentials.
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith("OUTREACH_")}
    proc = subprocess.run([sys.executable, "-B", *arguments], cwd=ROOT / "tools",
                          stdin=subprocess.DEVNULL, capture_output=True, timeout=28, env=env)
    return proc.returncode, proc.stdout


def enabled():
    # New interpreter on each call to avoid settings.py's 60-second cache.
    result, _ = run_tool(["-c", "import settings,sys; "
                         "sys.exit(0 if settings.setting('outreach_enabled',False) is True else 1)"])
    return result == 0


def mailbox(line):
    result, output = run_tool(["mailbox.py", "send", "--from", "codex-desk", "--to", "claude",
                               "--subject", "outreach log", "--body", line])
    if result:
        return False
    response = json.loads(output)
    if isinstance(response, list) and len(response) == 1:
        response = response[0]
    return isinstance(response, dict) and bool(response.get("id"))


def utcnow():
    return datetime.now(UTC)


def day(now):
    return now.astimezone(ZoneInfo("America/Indiana/Indianapolis")).date().isoformat()


class Audit:
    """A durable queue tracks the two receipts separately. Retrying never sends an offer."""
    def __init__(self, directory, logfile, notify):
        self.directory, self.logfile, self.notify = directory, logfile, notify

    def append(self, line):
        with self.logfile.open("a", encoding="utf-8") as stream:
            stream.write("- " + line + "\n")
            stream.flush()
            os.fsync(stream.fileno())

    def flush(self, line=None):
        self.directory.mkdir(parents=True, exist_ok=True, mode=0o700)
        with closing(sqlite3.connect(self.directory / "audit.db", timeout=65)) as db:
            db.execute("CREATE TABLE IF NOT EXISTS events "
                       "(line TEXT PRIMARY KEY, local INTEGER DEFAULT 0, sent INTEGER DEFAULT 0)")
            if line:
                with db:
                    db.execute("INSERT INTO events(line) VALUES(?)", (line,))
            with db:
                db.execute("BEGIN IMMEDIATE")
                for item, local, sent in db.execute("SELECT * FROM events ORDER BY rowid").fetchall():
                    if not local:
                        try:
                            self.append(item)
                            db.execute("UPDATE events SET local=1 WHERE line=?", (item,))
                        except Exception:
                            pass
                    if not sent:
                        try:
                            if self.notify(item) is True:
                                db.execute("UPDATE events SET sent=1 WHERE line=?", (item,))
                        except Exception:
                            pass
                db.execute("DELETE FROM events WHERE sent=1 AND local=1")
                return db.execute("SELECT count(*) FROM events").fetchone()[0] == 0

    def report(self, details):
        line = f"{utcnow().isoformat(timespec='seconds')} | {uuid4().hex[:12]} | {details}"
        try:
            return self.flush(line)
        except Exception:
            # If the queue itself is unavailable, still try both independent destinations.
            for sink in (self.append, self.notify):
                try:
                    sink(line)
                except Exception:
                    pass
            return False


def init(home):
    require(not home.exists(), "state already exists")
    home.mkdir(mode=0o700)
    (home / "requests").mkdir(mode=0o700)
    (home / "suppression.jsonl").write_text('{"version":1}\n', encoding="utf-8")
    with closing(sqlite3.connect(home / "ledger.db")) as db:
        db.executescript(CREATE)


def ledger(home):
    database = home / "ledger.db"
    require(database.is_file() and database.stat().st_size > 0, "ledger unavailable")
    db = sqlite3.connect(database.resolve().as_uri() + "?mode=rw", uri=True, timeout=45)
    db.row_factory = sqlite3.Row
    return db


def suppression_file(home):
    target = home / "suppression.jsonl"
    try:
        lines = target.read_text(encoding="utf-8").splitlines()
        require(lines and lines[0] == '{"version":1}', "suppression unavailable")
        blocked = set()
        for line in lines[1:]:
            row = json.loads(line)
            require(isinstance(row, list) and len(row) in (1, 3) and
                    all(re.fullmatch("[a-f0-9]{64}", value) for value in row),
                    "invalid suppression data")
            blocked.update(row)
        return blocked
    except (TypeError, ValueError, OSError) as exc:
        raise Refused("invalid suppression data") from exc


def remember(db, home, identities, reason):
    # Persist to the ledger first. A partial file write cannot erase a stop.
    with db:
        db.executemany("INSERT OR IGNORE INTO suppressed VALUES(?,?)",
                       ((item, reason) for item in identities))
    suppression_file(home)
    with (home / "suppression.jsonl").open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(identities) + "\n")
        stream.flush()
        os.fsync(stream.fileno())


def check_stops(db, home, identities, *, importing=False):
    from_file = suppression_file(home)
    saved = {row[0] for row in db.execute("SELECT fingerprint FROM suppressed")}
    missing = from_file - saved
    if missing:
        require(importing, "suppression changed")
        db.executemany("INSERT OR IGNORE INTO suppressed VALUES(?, 'imported')",
                       ((item,) for item in missing))
        db.commit()
        db.execute("BEGIN IMMEDIATE")
        saved = {row[0] for row in db.execute("SELECT fingerprint FROM suppressed")}
    require(not (set(identities) & saved), "business permanently stopped")
    require(saved <= from_file, "suppression records disagree")


def prior_thread(db, target, phase, today):
    rows = db.execute("SELECT * FROM attempts WHERE " + MATCH, target.identity).fetchall()
    if phase == "initial":
        require(not rows, "already contacted or reserved")
        count = db.execute("SELECT count(*) FROM attempts WHERE day=? AND phase='initial'",
                           (today,)).fetchone()[0]
        require(count < 5, "daily limit reached")
        return None
    require(len(rows) == 1 and rows[0]["phase"] == "initial" and
            rows[0]["result"] == "accepted" and rows[0]["thread"], "reminder unavailable")
    row = rows[0]
    require(tuple(row[k] for k in ("company", "domain", "recipient")) == target.identity
            and row["proof"] == target.proof, "changed recipient or request")
    return row["thread"]


class Gate:
    def __init__(self, home, filing, audit, control, provider, fetch, clock, verifier):
        self.home, self.filing, self.audit = home, filing, audit
        self.control, self.provider = control, provider
        self.fetch, self.clock, self.verifier = fetch, clock, verifier

    def switch(self):
        try:
            on = self.control()
        except Exception:
            on = False
        require(on is True, "disabled or control unavailable")

    def stop(self, company, reason):
        with closing(ledger(self.home)) as db:
            row = db.execute("SELECT company,domain,recipient FROM attempts WHERE company=?",
                             (digest(company),)).fetchone()
            if row:
                identities = tuple(row)
            else:
                identities = (digest(company),)
                try:
                    identities = self.lookup(company, "initial").identity
                except Exception:
                    pass
            remember(db, self.home, identities, reason)
        return "permanently stopped"

    def lookup(self, company, phase):
        return receipt(self.home / "requests" / (company + ".json"), company, phase,
                       self.clock(), self.verifier)

    def send(self, actor, company, phase, label):
        self.switch()
        target = self.lookup(company, phase)
        with closing(ledger(self.home)) as db:
            with db:
                db.execute("BEGIN IMMEDIATE")
                check_stops(db, self.home, target.identity, importing=True)
                prior_thread(db, target, phase, day(self.clock()))
            confirm_page(target, self.fetch(target.source))
            provider = self.provider()
            provider.verify(self.clock())
            message = compose(actor, target, phase, principal_office(self.filing))
            # Both sinks must actually work. The queue never contains a recipient or message.
            require(self.audit.report(label + " | checked, pending final checks"), "audit unavailable")
            with db:
                db.execute("BEGIN IMMEDIATE")
                check_stops(db, self.home, target.identity)
                now = self.clock()
                today = day(now)
                thread = prior_thread(db, target, phase, today)
                if provider.replied(target.domain, thread) is not False:
                    remember(db, self.home, target.identity, "inbound")
                    raise Refused("inbound mail stopped contact")
                self.switch()
                require(self.lookup(company, phase) == target, "changed request")
                require(day(self.clock()) == today, "date changed")
                check_stops(db, self.home, target.identity)
                job = uuid4().hex
                db.execute("INSERT INTO attempts VALUES(?,?,?,?,?,?,?,?,?,?,?,NULL)",
                           (job, today, *target.identity, target.proof, phase, target.source,
                            actor, now.isoformat(), "reserved"))
            # A crash or ambiguous provider response consumes the slot. Never retry the POST.
            try:
                with db:
                    db.execute("BEGIN IMMEDIATE")
                    check_stops(db, self.home, target.identity)
                    sent_thread = provider.send(message)
                    require(bool(sent_thread), "delivery status unknown")
                    db.execute("UPDATE attempts SET result='accepted', thread=? WHERE id=?",
                               (sent_thread, job))
            except Exception:
                return "unknown delivery, slot held, do not retry"
        return "provider accepted"

    def run(self, args):
        label = "invalid request"
        try:
            require(len(args) == 3, "invalid arguments")
            action, actor, company = args
            require(actor in ACTORS, "unknown seat")
            require(ID.fullmatch(company), "invalid business identifier")
            require(action in ("initial", "followup", "opt-out", "record-reply"), "invalid action")
            label = f"{actor} | {action} | business {digest(company)[:12]}"
            if action in ("opt-out", "record-reply"):
                result = self.stop(company, action)
            else:
                result = self.send(actor, company, action, label)
        except Refused as exc:
            result = "refused, " + str(exc)
        except Exception:
            result = "refused, check unavailable"
        complete = self.audit.report(label + " | " + result)
        return result, complete


def main(args):
    audit = Audit(HOME.parent / ".heartbeat-outreach-audit", LOG, mailbox)
    if args == ["flush"]:
        try:
            return 0 if audit.flush() else 1
        except Exception:
            return 1
    if args == ["init"]:
        try:
            init(HOME)
            print("Empty ledger created. No change to sending permission.")
            return 0
        except Exception:
            print("Cannot initialize. Existing state must be preserved.")
            return 1
    secret = os.environ.get("OUTREACH_RECEIPT_SECRET", "").encode()
    gate = Gate(HOME, FILING, audit, enabled, Gmail, fetch_page, utcnow, secret)
    result, logged = gate.run(args)
    print(result)
    if not logged:
        print("Audit incomplete. Repair the audit and run flush. Do not repeat a send.")
        return 3
    if result.startswith("unknown"):
        return 2
    return int(result.startswith("refused"))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
