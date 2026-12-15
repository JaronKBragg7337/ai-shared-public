"""Offline only. Every directory is temporary and all addresses are invented."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from datetime import UTC, datetime, timedelta
import hmac
import json
from pathlib import Path
from threading import Barrier
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

import outreach_gate as gate
import outreach_delivery as delivery
import outreach_rules as rules


class FakeMail:
    def __init__(self):
        self.items = []
        self.inbound = False
        self.threads = []
        self.fail = False

    def verify(self, now):
        pass

    def replied(self, domain, thread):
        self.threads.append(thread)
        return self.inbound

    def send(self, message):
        self.items.append(message)
        if self.fail:
            raise TimeoutError("do not print this")
        return "thread" + str(len(self.items))


def number(n):
    return f"{n:032x}"


@pytest.fixture
def rig(tmp_path, monkeypatch):
    def no_network(*a, **kw):
        raise AssertionError("live call forbidden")
    monkeypatch.setattr(gate, "run_tool", no_network)
    monkeypatch.setattr(rules.socket, "getaddrinfo", no_network)
    monkeypatch.setattr(delivery, "HTTPSConnection", no_network)
    home = tmp_path / "state"
    gate.init(home)
    filing = tmp_path / "test-filing.md"
    filing.write_text("- Principal office: <address>, Fiction, IN 00000 (test, note)\n")
    notes = []
    log = tmp_path / "log.md"
    audit = gate.Audit(tmp_path / "audit", log, lambda line: notes.append(line) is None)
    mail = FakeMail()
    now = [datetime(2026, 12, 14, 19, tzinfo=UTC)]
    def website(url):
        return '<a href="mailto:info@' + url.split("/")[2] + '">Email</a>'
    validator = b"x" * 32
    tool = gate.Gate(home, filing, audit, lambda: True, lambda: mail, website,
                     lambda: now[0], validator)
    def register(n=1, **updates):
        host = f"firm{n}.test"
        payload = dict(company=number(n), kind="business", country="US",
                       origin="business-site", domain_verified=True, role_verified=True,
                       family=False, offer=rules.OFFER, consent="confirmed-request",
                       request_id=number(100+n), requested_at="2026-12-01T00:00:00+00:00",
                       expires_at="2027-01-15T00:00:00+00:00", one_reminder=True,
                       domain=host, recipient="info@" + host, source=f"https://{host}/contact")
        payload.update(updates)
        canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
        payload["signature"] = hmac.digest(validator, canonical, "sha256").hex()
        dest = home / "requests" / (number(n) + ".json")
        dest.write_text(json.dumps(payload))
        return dest
    def run(n=1, phase="initial", actor="finch"):
        result, logged = tool.run([phase, actor, number(n)])
        assert logged
        return result
    proof = register()
    return SimpleNamespace(**locals())


@pytest.mark.parametrize("values,reason", [
    ({"origin": "individual permit record"}, "ineligible"),
    ({"kind": "consumer"}, "ineligible"), ({"country": "CA"}, "ineligible"),
    ({"domain_verified": False}, "ineligible"), ({"role_verified": 1}, "ineligible"),
    ({"family": True}, "excluded"), ({"family": None}, "excluded"),
    ({"offer": "auto-renew"}, "offer not allowed"), ({"consent": "public"}, "confirmed"),
    ({"request_id": "self-assertion"}, "confirmed"), ({"company": number(2)}, "wrong"),
    ({"requested_at": "2026-12-15T00:00:00+00:00"}, "dates"),
    ({"expires_at": "2026-12-13T00:00:00+00:00"}, "dates"),
    ({"expires_at": "malformed"}, "invalid receipt"),
    ({"domain": "gmail.com", "recipient": "<email>"}, "invalid business"),
    ({"domain": "localhost"}, "invalid business"), ({"domain": "127.0.0.1"}, "invalid business"),
    ({"recipient": "<email>"}, "company inbox"),
    ({"recipient": "<email>"}, "company inbox"),
    ({"recipient": "<email>\r\nCc: extra"}, "company inbox"),
    ({"source": "https://directory.test/contact"}, "contact page"),
    ({"source": "http://firm1.test"}, "contact page"),
    ({"source": "https://<email>"}, "contact page"),
    ({"source": "https://firm1.test/contact?addr=info"}, "contact page"),
    ({"source": "https://firm1.test:8000"}, "contact page"),
])
def test_policy(rig, values, reason):
    rig.register(**values)
    assert reason in rig.run()
    assert not rig.mail.items
    assert reason in rig.notes[-1] and rig.notes[-1] in rig.log.read_text()


@pytest.mark.parametrize("bad", [
    [], ["initial", "unknown", number(1)], ["initial", "finch", "../../file"],
    ["freeform", "finch", number(1)], ["initial", "finch", number(1), "change price"],
    ["initial", "finch", "<email>"],
])
def test_no_untrusted_message_or_recipient(rig, bad):
    assert rig.tool.run(bad)[0].startswith("refused")
    assert not rig.mail.items and "@" not in rig.notes[-1]


@pytest.mark.parametrize("switch", [False, "true", "false", 1, None, ConnectionError()])
def test_off_unavailable_or_wrong_type(rig, switch):
    def read():
        if isinstance(switch, Exception):
            raise switch
        return switch
    rig.tool.control = read
    assert "disabled" in rig.run()
    assert len(rig.notes) == 1 and not rig.mail.items


def test_switch_changes_while_checking(rig):
    rig.tool.control = Mock(side_effect=[True, False])
    assert "disabled" in rig.run() and not rig.mail.items


def test_invalid_receipt_and_no_bypass(rig):
    rig.proof.write_text(rig.proof.read_text().replace("info@", "office@"))
    assert "unverified" in rig.run()
    rig.proof.write_text('{"k":1,"k":2}')
    assert "ambiguous" in rig.run()
    rig.proof.unlink()
    assert "missing request" in rig.run()
    rig.register()
    rig.tool.verifier = b""
    assert "unverified" in rig.run()
    assert not rig.mail.items


@pytest.mark.parametrize("content", ["", "Principal office: placeholder", "Principal office: TBD",
                                     "Principal office: x\nPrincipal office: y", None])
def test_filing_required(rig, content):
    if content is None:
        rig.filing.unlink()
    else:
        rig.filing.write_text(content)
    assert rig.run().startswith("refused")
    assert not rig.mail.items


@pytest.mark.parametrize("html", [
    "<!-- <email> -->", "<script><email></script>", "<email>",
    "<email>", '<a href="mailto:<email>?bcc=x">mail</a>',
    "<style><email></style>", "<p><email></p>",
])
def test_page_required(rig, html):
    rig.tool.fetch = lambda url: html
    assert "absent" in rig.run()
    assert not rig.mail.items


def test_positive_and_limits(rig):
    assert "unavailable" in rig.run(phase="followup")
    assert rig.run() == "provider accepted"
    assert "already" in rig.run(actor="codex-desk")
    assert rig.run(phase="followup", actor="codex-desk") == "provider accepted"
    assert "unavailable" in rig.run(phase="followup")
    assert rig.mail.threads == [None, "thread1"]
    with closing(gate.ledger(rig.home)) as db:
        rows = db.execute("SELECT source,result FROM attempts").fetchall()
        assert len(rows) == 2
        assert all(tuple(row) == ("https://firm1.test/contact", "accepted") for row in rows)
    for msg, name in zip(rig.mail.items, ("Finch (Codex)", "Codex desk")):
        body = msg.get_content()
        assert "Advertisement" in body and "reply STOP" in body and "opt out" in body
        assert "No automatic renewal" in body and "$25" in body and "$100" in body
        assert "Jaron's AI assistant (" + name + ") - Heartbeat Observatory" in body
        assert "Heartbeat Observatory LLC, <address>, Fiction, IN 00000" in body
        assert "test, note" not in body and "$25" in msg["Subject"]
        assert msg["Reply-To"] == rules.SENDER and msg["To"] == "<email>"
        assert not msg["Cc"] and not msg["Bcc"] and not list(msg.iter_attachments())
    public = rig.log.read_text()
    assert all(line in public for line in rig.notes)
    for value in ["@", "Test Way", "firm1", number(1), "test, note", "signature"]:
        assert value not in public


def test_daily_cap_eastern_and_existing_reminder(rig):
    rig.now[0] = datetime(2026, 12, 15, 4, 59, tzinfo=UTC)
    for i in range(1, 7):
        rig.register(i)
        result = rig.run(i, actor="finch" if i % 2 else "codex-desk")
        assert ("daily limit" in result) == (i == 6)
    assert rig.run(phase="followup") == "provider accepted"
    rig.now[0] += timedelta(minutes=1)
    assert rig.run(6) == "provider accepted"
    assert len(rig.mail.items) == 7


def test_no_rekey_or_new_recipient(rig):
    assert rig.run() == "provider accepted"
    rig.register(2, domain="firm1.test", recipient="<email>",
                 source="https://firm1.test/contact")
    assert "already" in rig.run(2)
    rig.register(request_id=number(999))
    assert "changed" in rig.run(phase="followup")
    rig.register(one_reminder=False)
    assert "permission" in rig.run(phase="followup")
    assert len(rig.mail.items) == 1


@pytest.mark.parametrize("action", ["opt-out", "record-reply"])
def test_stop_works_while_disabled_and_survives_file_rollback(rig, action):
    assert rig.run() == "provider accepted"
    rig.tool.control = lambda: False
    assert "permanently" in rig.run(phase=action)
    rig.tool.control = lambda: True
    assert "permanently" in rig.run(phase="followup")
    (rig.home / "suppression.jsonl").write_text('{"version":1}\n')
    assert "permanently" in rig.run(phase="followup")
    assert len(rig.mail.items) == 1


def test_stop_before_initial_and_external_stop(rig):
    rig.run(phase="opt-out")
    assert "permanently" in rig.run()
    rig.register(2)
    with (rig.home / "suppression.jsonl").open("a") as out:
        out.write(json.dumps([rules.digest("firm2.test")]) + "\n")
    assert "permanently" in rig.run(2)
    assert not rig.mail.items


def test_inbound_and_disappearing_inbound(rig):
    assert rig.run() == "provider accepted"
    rig.mail.inbound = True
    assert "inbound mail" in rig.run(phase="followup")
    rig.mail.inbound = False
    assert "permanently" in rig.run(phase="followup")
    assert len(rig.mail.items) == 1


@pytest.mark.parametrize("kind", ["file missing", "file bad", "file empty", "db", "invalid row"])
def test_state_fail_closed(rig, kind):
    target = rig.home / "suppression.jsonl"
    if kind == "file missing":
        target.unlink()
    if kind == "file bad":
        target.write_text('{"version":1}\nINVALID')
    if kind == "file empty":
        target.write_text("")
    if kind == "invalid row":
        target.write_text('{"version":1}\n["abc"]\n')
    if kind == "db":
        (rig.home / "ledger.db").unlink()
    assert rig.run().startswith("refused") and not rig.mail.items
    with pytest.raises(rules.Refused):
        gate.init(rig.home)


@pytest.mark.parametrize("which", ["local", "mailbox"])
def test_broken_audit_blocks_and_retry_only_drains_events(rig, which):
    notify, logfile = rig.audit.notify, rig.audit.logfile
    if which == "local":
        rig.audit.logfile = rig.home
    else:
        rig.audit.notify = lambda line: False
    result, logged = rig.tool.run(["initial", "finch", number(1)])
    assert not logged and "audit unavailable" in result and not rig.mail.items
    rig.audit.logfile, rig.audit.notify = logfile, notify
    assert rig.audit.flush() and rig.audit.flush()
    assert len(rig.notes) == 2 and all(line in rig.log.read_text() for line in rig.notes)
    assert not rig.mail.items


def test_failure_after_acceptance_only_retries_log(rig):
    notify = rig.audit.notify
    rig.audit.notify = lambda line: "accepted" not in line and notify(line)
    assert rig.tool.run(["initial", "finch", number(1)]) == ("provider accepted", False)
    rig.audit.notify = notify
    assert rig.audit.flush()
    assert "already" in rig.run() and len(rig.mail.items) == 1


def test_timeout_is_never_retried(rig):
    rig.mail.fail = True
    assert "unknown delivery" in rig.run()
    assert "already" in rig.run()
    assert "unavailable" in rig.run(phase="followup")
    assert "do not print this" not in rig.log.read_text() and len(rig.mail.items) == 1


def test_two_seats_only_one_send(rig):
    wait = Barrier(2)
    def fetch(_):
        wait.wait(timeout=10)
        return "<p>INFO&#64;firm1.test</p>"
    rig.tool.fetch = fetch
    with ThreadPoolExecutor(2) as pool:
        results = list(pool.map(lambda actor: rig.run(actor=actor), rules.ACTORS))
    assert sum(r == "provider accepted" for r in results) == 1
    assert any("already" in r for r in results) and len(rig.mail.items) == 1


@pytest.mark.parametrize("step", ["fetch", "verify", "replied"])
def test_dependency_errors_private(rig, step):
    setattr(rig.tool if step == "fetch" else rig.mail, step,
            Mock(side_effect=OSError("sensitive text")))
    assert rig.run() == "refused, check unavailable"
    assert not rig.mail.items and "sensitive text" not in rig.log.read_text()


def test_verified_gmail_and_phaseout(monkeypatch):
    monkeypatch.delenv("OUTREACH_GMAIL_ACCESS_TOKEN", raising=False)
    with pytest.raises(rules.Refused):
        delivery.Gmail()
    gmail = object.__new__(delivery.Gmail)
    gmail.api = Mock(side_effect=[{"emailAddress": gmail.INBOX, "historyId": "123"},
                                 {"sendAsEmail": rules.SENDER, "verificationStatus": "accepted"}])
    gmail.verify(datetime(2026, 12, 14, tzinfo=UTC))
    for account, alias in [(gmail.INBOX, {}), ("wrong", {}),
                           (rules.SENDER, {"sendAsEmail": rules.SENDER, "verificationStatus": "pending"})]:
        gmail.api = Mock(side_effect=[{"emailAddress": account, "historyId": "123"}, alias])
        with pytest.raises(rules.Refused):
            gmail.verify(datetime(2027 if account == gmail.INBOX else 2026, 1, 1, tzinfo=UTC))


def test_gmail_threads_and_malformed_replies():
    gmail = object.__new__(delivery.Gmail)
    no_hits = {"resultSizeEstimate": 0}
    history = {"historyId": "42"}
    sent = {"id": "orig", "labelIds": ["SENT"]}
    gmail.api = Mock(return_value={"messages": [{"id": "x"}]})
    assert gmail.replied("firm1.test", None)
    assert gmail.api.call_args.args[1]["includeSpamTrash"] == "true"
    for items in [[sent], [sent, {"labelIds": ["SPAM"]}]]:
        gmail.api = Mock(side_effect=[no_hits, history, {"id": "one", "messages": items}])
        assert gmail.replied("firm1.test", "one:orig:12") == (len(items) > 1)
    for outcomes in [[{}], [no_hits, {}], [no_hits, history, {"id": "one", "messages": [{}]}]]:
        gmail.api = Mock(side_effect=outcomes)
        with pytest.raises(rules.Refused):
            gmail.replied("firm1.test", "one:orig:12")
    added = {"messagesAdded": [{"message": {"id": "gone", "threadId": "one"}}]}
    gmail.api = Mock(side_effect=[no_hits, {"historyId": "42", "nextPageToken": "more"},
                                 {"historyId": "43", "history": [added]}])
    assert gmail.replied("firm1.test", "one:orig:12")


def test_provider_requires_acknowledgement(rig):
    gmail = object.__new__(delivery.Gmail)
    rig.run()
    gmail.cursor = "12"
    gmail.api = Mock(return_value={"id": "msg", "threadId": "accepted"})
    assert gmail.send(rig.mail.items[0]) == "accepted:msg:12"
    assert gmail.api.call_args.args[0] == "messages/send"
    gmail.api = Mock(return_value={"id": "msg"})
    with pytest.raises(rules.Refused):
        gmail.send(rig.mail.items[0])


def test_private_destination_blocked_before_connect(monkeypatch):
    monkeypatch.setattr(rules.socket, "getaddrinfo", lambda *args, **kw: [
        (2, 1, 6, "", ("127.0.0.1", 443))])
    with pytest.raises(rules.Refused, match="nonpublic"):
        rules.fetch_page("https://firm1.test/")


@pytest.mark.parametrize("status,size", [(302, 1), (403, 1), (200, rules.MAX_PAGE+1)])
def test_web_errors(monkeypatch, status, size):
    client = Mock()
    res = client.getresponse.return_value
    res.status = status
    res.headers.get_content_type.return_value = "text/html"
    res.read.return_value = b"x" * size
    monkeypatch.setattr(rules, "PublicHTTPS", lambda *a, **kw: client)
    with pytest.raises(rules.Refused):
        rules.fetch_page("https://firm1.test/contact")


def test_control_and_mailbox_call_contract(monkeypatch):
    helper = Mock(side_effect=[(1, b""), (0, b""), (0, b'[{"id":"one"}]'), (1, b"")])
    monkeypatch.setattr(gate, "run_tool", helper)
    assert not gate.enabled() and gate.enabled()
    assert "outreach_enabled" in helper.call_args.args[0][-1]
    assert gate.mailbox("safe event")
    assert helper.call_args.args[0][4:8] == ["--to", "claude", "--subject", "outreach log"]
    assert not gate.mailbox("safe event")


def test_request_and_suppression_rechecked_immediately(rig):
    def edit_request(domain, thread):
        rig.register(request_id=number(1200))
        return False
    rig.mail.replied = edit_request
    assert "changed request" in rig.run()
    def stop_now(domain, thread):
        with (rig.home / "suppression.jsonl").open("a") as out:
            out.write(json.dumps([rules.digest(domain)]) + "\n")
        return False
    rig.mail.replied = stop_now
    assert "suppression changed" in rig.run()
    assert "permanently" in rig.run() and not rig.mail.items


def test_sixth_concurrent_business_cannot_pass(rig):
    for n in range(1, 7):
        rig.register(n)
        if n <= 4:
            assert rig.run(n) == "provider accepted"
    wait = Barrier(2)
    def fetch(url):
        wait.wait(timeout=10)
        return rig.website(url)
    rig.tool.fetch = fetch
    with ThreadPoolExecutor(2) as pool:
        results = list(pool.map(rig.run, [5, 6]))
    assert sum(r == "provider accepted" for r in results) == 1
    assert any("daily limit" in r for r in results)
    assert len(rig.mail.items) == 5


def test_date_rollover_during_checks(rig):
    def advance(domain, thread):
        rig.now[0] += timedelta(days=1)
        return False
    rig.mail.replied = advance
    assert "date changed" in rig.run() and not rig.mail.items


def test_broken_mail_service_does_not_pass(monkeypatch):
    monkeypatch.setenv("OUTREACH_GMAIL_ACCESS_TOKEN", "synthetic")
    connection = Mock()
    monkeypatch.setattr(delivery, "HTTPSConnection", lambda *a, **kw: connection)
    client = delivery.Gmail()
    result = connection.getresponse.return_value
    for status, payload in [(403, b"{}"), (200, b'{"error":1}'), (200, b'not json'),
                            (200, b"x"*131073)]:
        result.status = status
        result.read.return_value = payload
        with pytest.raises(rules.Refused, match="mail service failure"):
            client.api("profile")
    result.read.return_value = b'{"historyId":"123"}'
    assert client.api("profile")["historyId"] == "123"


def test_history_must_be_complete():
    gmail = object.__new__(delivery.Gmail)
    gmail.api = Mock(return_value={"historyId": "22", "nextPageToken": "more"})
    with pytest.raises(rules.Refused, match="history incomplete"):
        gmail.thread_changed("one", "orig", "12")
    gmail.api = Mock(return_value={"resultSizeEstimate": 0})
    with pytest.raises(rules.Refused, match="unknown mail thread"):
        gmail.replied("firm1.test", "bad")
