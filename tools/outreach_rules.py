"""One fixed offer. Untrusted callers choose only the seat, business ID and phase."""
from dataclasses import dataclass
from datetime import datetime
from email.message import EmailMessage
from email.policy import SMTP
from hashlib import sha256
from html.parser import HTMLParser
from http.client import HTTPSConnection
import hmac
import ipaddress
import json
import re
import socket
import ssl
from urllib.parse import urlsplit

ACTORS = {"codex-desk": "Codex desk", "finch": "Finch (Codex)"}
OFFER = "austin-remodel-v1"
SENDER = "outreach@heartbeatobservatory.com"
ID = re.compile("[a-f0-9]{32}")
DOMAIN = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.[a-z]{2,24}")
ROLES = {"office", "info", "contact", "hello", "sales", "business", "estimating",
         "commercial", "estimates", "bids", "quotes", "procurement", "purchasing"}
EXCLUDED = set(("gmail.com googlemail.com outlook.com yahoo.com protonmail.com proton.me "
                "icloud.com live.com hotmail.com msn.com aol.com gmx.com fastmail.com "
                "mail.com me.com hey.com yandex.com yahoo.net example.com example.net "
                "example.org heartbeatobservatory.com").split())
MAX_PAGE = 1_048_576


class Refused(Exception):
    """Only fixed messages defined in the program may reach the audit log."""


def require(condition, reason):
    if not condition:
        raise Refused(reason)


def digest(value):
    return sha256(value.encode("utf-8")).hexdigest()


def unique_fields(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "ambiguous receipt")
    return obj


@dataclass(frozen=True)
class Business:
    company: str
    domain: str
    recipient: str
    source: str
    proof: str
    expires: datetime

    @property
    def identity(self):
        return digest(self.company), digest(self.domain), digest(self.recipient)


def receipt(path, company, phase, now, verifier):
    """Only a trusted intake service can attest a confirmed request. No CLI assertions."""
    require(path.is_file() and path.stat().st_size <= 8192, "missing request")
    try:
        record = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_fields)
        proof = record.pop("signature")
        data = json.dumps(record, sort_keys=True, separators=(",", ":")).encode()
        require(isinstance(verifier, bytes) and len(verifier) >= 32 and
                isinstance(proof, str) and re.fullmatch("[a-f0-9]{64}", proof) and
                hmac.compare_digest(hmac.digest(verifier, data, "sha256").hex(), proof),
                "unverified receipt")
        require(record["company"] == company and ID.fullmatch(company), "wrong business")
        require(record["kind"] == "business" and record["country"] == "US" and
                record["origin"] == "business-site" and record["domain_verified"] is True
                and record["role_verified"] is True, "ineligible business")
        require(record["family"] is False, "excluded contact")
        require(record["offer"] == OFFER, "offer not allowed")
        require(record["consent"] == "confirmed-request" and
                ID.fullmatch(record["request_id"]), "no confirmed request")
        start = datetime.fromisoformat(record["requested_at"])
        end = datetime.fromisoformat(record["expires_at"])
        require(start <= now < end, "request outside dates")
        require(phase == "initial" or record["one_reminder"] is True, "no reminder permission")
        domain, recipient, source = (record[k] for k in ("domain", "recipient", "source"))
        require(DOMAIN.fullmatch(domain) and domain not in EXCLUDED and
                not domain.split(".")[0].isdigit(), "invalid business domain")
        role, _, host = recipient.partition("@")
        require(role in ROLES and host == domain, "not a company inbox")
        require(re.fullmatch(r"https://(?:www\.)?" + re.escape(domain) +
                             r"(?:/|/[a-zA-Z0-9_-]+(?:/[a-zA-Z0-9_-]+){0,3}(?:\.html?|\.php)?/?)?", source),
                "invalid contact page")
        return Business(company, domain, recipient, source, digest(record["request_id"]), end)
    except (ValueError, KeyError, TypeError, AttributeError, UnicodeError) as exc:
        raise Refused("invalid receipt") from exc


def principal_office(path):
    """Use the current filing in memory. Do not copy the parenthetical filing note."""
    try:
        lines = path.read_text(encoding="utf-8-sig").splitlines()
    except (UnicodeError, OSError) as exc:
        raise Refused("filing unavailable") from exc
    matches = [s.strip() for s in lines if re.search(r"principal office:", s, re.I)]
    require(len(matches) == 1, "principal office missing or ambiguous")
    found = re.fullmatch(
        r"(?:[-*] )?Principal office: +([0-9][a-zA-Z0-9 #.'/-]{1,80},"
        r"(?: [a-zA-Z0-9 #.'/-]{1,50},){1,3} IN ?[0-9]{5}(?:-[0-9]{4})?)(?: +\([^()]*\))?",
        matches[0], re.I)
    require(found is not None, "invalid principal office")
    return found[1]


class ContactPage(HTMLParser):
    def __init__(self, address):
        super().__init__()
        self.address = address
        self.ignored = []
        self.found = False

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if tag in {"script", "style", "template", "noscript", "head", "svg", "iframe"}:
            self.ignored.append(tag)
        if not self.ignored and tag == "a":
            href = (data.get("href") or "").strip().lower()
            if href == "mailto:" + self.address:
                self.found = True

    def handle_endtag(self, tag):
        if self.ignored and self.ignored[-1] == tag:
            self.ignored.pop()

    def handle_data(self, data):
        if not self.ignored:
            # A substring of another mailbox is not proof.
            pattern = r"(?<![\w.+%@-])" + re.escape(self.address) + r"(?![\w.+%@-])"
            if re.search(pattern, data.lower()):
                self.found = True


def confirm_page(business, html):
    page = ContactPage(business.recipient)
    page.feed(html)
    page.close()
    require(page.found, "company inbox absent from page")


class PublicHTTPS(HTTPSConnection):
    """Resolve once and connect to the checked public IP with TLS for the original host."""
    def connect(self):
        answers = socket.getaddrinfo(self.host, 443, type=socket.SOCK_STREAM)
        require(bool(answers), "unreachable website")
        for answer in answers:
            ip = ipaddress.ip_address(answer[4][0])
            require(ip.is_global and not ip.is_multicast and not ip.is_reserved
                    and not getattr(ip, "ipv4_mapped", None), "nonpublic website")
        family, kind, proto, _, addr = answers[0]
        raw = socket.socket(family, kind, proto)
        try:
            raw.settimeout(self.timeout)
            raw.connect(addr)
            self.sock = self._context.wrap_socket(raw, server_hostname=self.host)
        except BaseException:
            raw.close()
            raise


def fetch_page(source):
    url = urlsplit(source)
    client = PublicHTTPS(url.hostname, timeout=8, context=ssl.create_default_context())
    try:
        client.request("GET", url.path or "/", headers={"Accept": "text/html",
                                                       "User-Agent": "Heartbeat contact check"})
        res = client.getresponse()
        require(res.status == 200 and res.headers.get_content_type() == "text/html",
                "website did not return HTML")
        content = res.read(MAX_PAGE + 1)
        require(len(content) <= MAX_PAGE, "contact page too large")
        return content.decode("utf-8")
    except Refused:
        raise
    except Exception as exc:
        raise Refused("website unavailable") from exc
    finally:
        client.close()


def compose(actor, business, phase, office):
    name = ACTORS[actor]
    msg = EmailMessage(policy=SMTP)
    msg["From"] = f"Heartbeat Observatory LLC <{SENDER}>"
    msg["Reply-To"] = SENDER
    msg["To"] = business.recipient
    msg["Subject"] = ({"initial": "Requested offer", "followup": "Requested reminder"}[phase] +
                      " - Austin commercial remodel report, $25 trial")
    msg.set_content(
        "Advertisement from Heartbeat Observatory LLC\n\n"
        "We offer a report on Austin commercial remodel permits for the area and week "
        "you select. The report draws on public records. It does not promise work or sales.\n\n"
        "One custom issue costs $25. If you choose weekly reports, the $25 counts "
        "toward your first $100 month, including setup of a quote tool for your business. "
        "Additional months cost $100 each. No automatic renewal.\n\n"
        "Reply if you would like a sample.\n"
        "To opt out of all future offers, reply STOP or simply ask us to stop.\n\n"
        f"Jaron's AI assistant ({name}) - Heartbeat Observatory\n"
        f"Heartbeat Observatory LLC, {office}\n"
    )
    return msg
