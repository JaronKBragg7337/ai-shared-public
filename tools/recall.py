"""Search Claude Code and ChatGPT history in the local, redacted Recall index."""

import argparse
import base64
import binascii
from contextlib import closing, contextmanager
from datetime import date, datetime, time as wall_time, timedelta, timezone
from functools import cache
import hashlib
import http.client
import importlib.util
import json
import math
import os
from pathlib import Path
import re
import shutil
import sqlite3
import subprocess
import sys
import time
from urllib.parse import unquote_plus
import urllib.request
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from transcript_text import MAIN, SKIP_PREFIXES


HOME = Path.home()
TRANSCRIPTS = MAIN.parent
STORE = HOME / ".recall"
TMP = STORE / "tmp"
DB = STORE / "recall.db"
TESSERACT = HOME / "scoop/apps/tesseract/current/tesseract.exe"
REPOS = (HOME / "AI-Shared", HOME / "Projects/watch")
CHECKPOINT_LINES = 500
OCR_TIMEOUT = 120
REDACTION_VERSION = 1
try:
    FORT_WAYNE = ZoneInfo("America/Indiana/Indianapolis")
except ZoneInfoNotFoundError:
    raise SystemExit("Recall needs time zone data. Install it with python -m pip install tzdata.") from None
SYSTEM_PREFIXES = (*SKIP_PREFIXES, "This session is being continued", "<command-",
                   "<local-command", "Base directory for this skill", "[Request interrupted",
                   "Stop hook", "A session-scoped Stop hook")
PRIVATE_PATHS = (
    ".env*", "*.env", ".secrets*", "*secret*", "*credential*", "*key*",
    "*.pem", "*.p12", "*.pfx", "*.ppk", "id_rsa*", "id_ed25519*",
)
SSN_LABEL = r"\b(?:ss\s*#|(?:ssn|social(?:\s+security)?|soc\s+sec|tax\s+id|ein|itin|taxpayer|my\s+number)\b)"
BANK_LABEL = r"\b(?:routing|rtn|aba|account|acct|iban|checking|savings|direct\s+deposit)\b"
ID_LABEL = r"\b(?:dl|dln|driver'?s?|licen[cs]e|passport|member\s+id|policy|id\s+card)\b"
QUALIFIERS = r"(?:[\s:#=.]|\b(?:card|number|no|id|is|identification)\b)*"
LABELED_NUMBER = re.compile(
    rf"(?:(?P<ssn>{SSN_LABEL})|(?P<id>{ID_LABEL})|{BANK_LABEL}){QUALIFIERS}$", re.I,
)
STRICT_LABEL = re.compile(
    rf"{SSN_LABEL}|{BANK_LABEL}|{ID_LABEL}|\b(?:card|cvv|cvc|cid|exp|password|passcode|pin)\b", re.I,
)
MASKED_ID = re.compile(
    r"(?:[*x]{3}[\s.-]*[*x]{2}[\s.-]*|\b(?:last\s+(?:4|four)|(?:ending|ends)\s+in)\W+)"
    r"\d{4}(?!\d)", re.I,
)
DIGIT_RUN = re.compile(r"\d+(?:[\s.\-]+\d+)*")
DIGITS = re.compile(r"\d+")
OCR_DIGITS = str.maketrans("OolI|SBЗзZzG", "001115833226")   # 12/9: + Z/z->2, G->6 (OCR confusions)
DIGIT_LIKE = re.compile(r"(?<![^\W\d])[\dOolI|SBЗзZzG]+(?![^\W\d])")
OCR_SEQUENCE = re.compile(r"(?<=\d)[\s.-]+(?:[OolI|SBЗзZzG][\s.-]+)+(?=\d)")
ZERO_WIDTH = re.compile(
    r"[\u200b\u200c\u200e\u200f\ufeff]"
    r"|(?<![\u2600-\u27bf\ufe0f\U0001f000-\U0001faff])\u200d"
    r"|\u200d(?![\u2600-\u27bf\U0001f000-\U0001faff])"
)
DASH = dict.fromkeys(map(ord, "‐‑‒–—―"), "-")
CVV = re.compile(r"\b(?:cvv2?|cvc2?|cid|csc|security\s+code|card\s+code)\b[\s:#=.-]*"
                 r"(\d{3,4})(?!\d|[ -]\d{3}\b)", re.I)
OTP = re.compile(
    r"\b(?:otp|2fa|passcode|(?:verification|security|login|auth\w*|one-time|sign-?in)\s+code|code)\b"
    r"[^\d\n\[]{0,15}(?:\n[ \t]*)?(?:G-)?(\d{3}[ -]\d{3}|\d{4,8})(?!\d)"
    r"|\bG-(\d{6})(?!\d)|(?<!\d)(\d{6})(?=\s+is\s+your\b[^\n]{0,30}\bcode\b)", re.I,
)
DOB = re.compile(
    r"\b(?:dob\b|d\.o\.b\b\.?|date\s+of\s+birth\b|birth\s?date\b|born\b)[:\s]*"
    r"(\d{1,2}[/.-]\d{1,2}[/.-]\d{2,4}|\d{4}-\d{2}-\d{2}|"
    r"[A-Za-z]{3,9}\.?\s+\d{1,2},?\s+\d{4}|\d{1,2}\s+[A-Za-z]{3,9}\s+\d{4}|"
    r"\d{1,2}[ \t]+\d{1,2}[ \t]+\d{4})(?!\d)", re.I,
)
STACKED_BANK = re.compile(
    r"^[ \t]*bank\b[^\n]*\n[ \t]*(\d{9})[ \t]*\n[ \t]*(\d{8,20})[ \t]*$", re.I | re.M,
)
EXPIRY_LABEL = r"exp(?:ires|iry|iration)?(?:\s+date)?[\s.:#=]*"
EXPIRY = re.compile(
    r"\b(?:0?[1-9]|1[0-2])\s*[/.-]\s*(?:\d{4}|\d{2})\b(?!\s*/\s*\d)"
    rf"|\b{EXPIRY_LABEL}(?:0?[1-9]|1[0-2])\s*(?:\d{{4}}|\d{{2}})\b", re.I,
)
BEFORE_EXPIRY = re.compile(rf"\s*(?:{EXPIRY_LABEL})?", re.I)
AFTER_EXPIRY = re.compile(r"[ \t]+(\d{3,4})(?!\d)")
KEY_PREFIX = (r"sk-(?:ant-|proj-)?|sk_|github_pat_|xai-|xox[baprs]-|"
              r"(?:rk|pk|sk)_(?:live|test)_|sbp_|sb_secret_")
PROVIDER_PREFIX = r"gh[pousr]_|npm_|glpat-|hf_|gsk_|r8_|pplx-|nvapi-|tvly-|fc-|rpa_|whsec_|dop_v1_|ya29\."
KEY_TOKEN = r"A-Za-z0-9_\-+/="
KEY_SHAPE = re.compile(
    rf"(?<![\w-])(?:(?:{KEY_PREFIX}|ghp_)[\w-]{{3,}}"
    rf"|(?:{PROVIDER_PREFIX})[\w.-]{{16,}}"
    r"|(?:AKIA|ASIA)[A-Z0-9]{16}|(?:SK|AC)[0-9a-f]{32}|AIza[\w-]{8,}|SG\.[\w-]+\.[\w-]+"
    r"|eyJ[\w-]+\.+[\w-]+\.+[\w-]+)(?![\w-])"
    r"|\bBearer[ \t\n]+(?:[\w./+~=-]{16,}|(?=[\w./+~=-]*[./+~=-])[\w./+~=-]+)"
    r"|(?<=://)[^\s/:@]+:[^\s/@]+@"
    r"|-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----.*?(?:-----END [A-Z0-9 ]*PRIVATE KEY-----|\Z)"
    r"|-----BEGIN ([A-Z0-9 ]+)-----.*?-----END \1-----",
    re.I | re.S,
)
AUTH_HEADER = re.compile(r"\bAuthorization[ \t]*:[ \t]*((?:Basic|Bearer)[ \t\n]+[\w./+~=-]+)", re.I)
BASIC_AUTH = re.compile(r"\bBasic[ \t]+([A-Za-z0-9+/]+={0,2})(?![\w+/=])", re.I)
GENERIC_KEY = re.compile(rf"[{KEY_TOKEN}]{{32,}}")
HEX_KEY = re.compile(r"[0-9a-fA-F]{40,}")
UUID = re.compile(r"\b[0-9a-fA-F]{8}(?:-[0-9a-fA-F]{4}){3}-[0-9a-fA-F]{12}\b")
SLUG_PART = re.compile(r"[a-z]+|[0-9a-f]+")
URL = re.compile(
    r"\bhttps?://[^\s<>\"\x60]+"
    r"|(?<![\w./@-])(?:[\w.%+-]+:[^\s/@?#<>\"\x60]+@)?"
    r"(?:(?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+[a-z]{2,63}|(?:\d{1,3}\.){3}\d{1,3})"
    r"(?::\d{1,5})?[/\?][^\s<>\"\x60]*"
    r"|\bstatus/\d+\b",
    re.I,
)
URL_USERINFO = re.compile(r"^((?:https?://)?)[^/:@?#]+:[^/@?#]+@", re.I)
URL_QUERY_VALUE = re.compile(r"(^|&)([^=&]+)=([^&]*)")
SECRET_PARAMETERS = frozenset(
    ("token", "key", "apikey", "api_key", "secret", "sig", "signature",
     "password", "pass", "auth", "code", "access_token")
)
WRAPPED_KEY = re.compile(
    rf"(?<![\w-])(?:{KEY_PREFIX}|{PROVIDER_PREFIX}|(?:AKIA|ASIA)|AIza)"
    r"[\w.+/=-]*(?:\n(?=[\w.+/=-])[\w.+/=-]+)+", re.I,
)
SPACED_KEY = re.compile(
    r"(?<![\w-])(?:sk-[ \t]+(?:proj-|ant-)[\w-]{3,}"
    r"|(?:AKIA|ASIA)(?:[ \t]+[A-Z0-9]{4}){4})(?![\w-])", re.I,
)
LABELED_KEY = re.compile(
    r"(\b(?:apikey|api[ \t]+key|(?:[a-z0-9]+[_-])*(?:key|token|secret))\b[\x22\x27`]*"
    r"(?:[ \t]*[:=][ \t]*[\x22\x27`]*))(?=\[REDACTED\]|[\w+/-])\S+"
    r"|(\b(?:apikey|(?:[a-z0-9]+[_-])*(?:key|token|secret))\b\s+(?:is\s+)?[\x22\x27`]*)"
    r"[A-Za-z0-9+/_=-]{32,}",
    re.I,
)
PASSWORD_LABEL = r"passw[o0]rds?|pass[ \t]+word|passwd|pwd|pw|passcode|passphrase|security[ \t]+answer|private[ \t]+key"
QUOTED_VALUE = r'"[^"\n]*"|\x27[^\x27\n]*\x27|`[^`\n]*`'
PASSWORD = re.compile(
    rf"(\b(?:(?:{PASSWORD_LABEL})\b[\x22\x27`]*[ \t]*[:=]|pass[ \t]*=)[ \t]*(?:\n[ \t]*)?)"
    rf"(?:\[REDACTED\]|{QUOTED_VALUE}|[^\n]+)"
    rf"|(\b(?:{PASSWORD_LABEL})\b[ \t]+(?:(?:for|of|to|\[REDACTED\])[ \t]+[^\n]+?[ \t]+is[ \t]+"
    r"|(?:is|was)[ \t]+)|\blogin[ \t]+\S+[ \t]+/[ \t]+)"
    rf"(?:{QUOTED_VALUE}|\S+)"
    r"|(\bpin\b(?:[ \t]*[:=])?[ \t]*(?:(?:is|was)[ \t]+)?(?:\n[ \t]*)?)\d{4,8}(?![\w-])",
    re.I,
)
PASSWORD_PROSE = re.compile(
    r"^(?:a|an|the|that|this|it|in|on|at|for|from|not|already|required|incorrect|correct|"
    r"wrong|missing|expired|accepted|rejected|set|saved|stored|changed|reset|updated|used|"
    r"working|valid|invalid|different|still|only|now|never|needed)[.!?,;:]?$"
    r"|^[\w-]+['’]s[.!?,;:]?$", re.I,
)
LIST_NUMBER = r"\d{1,2}[.)]?[ \t]+"
SEED_LIST_NUMBER = r"\d{1,2}[.)]?\s+"
SEED = re.compile(
    r"\b(?:secret\s+recovery\s+phrase|(?:seed|recovery)\s+(?:phrase|words)|"
    r"wallet\s+seed|mnemonic(?:\s+phrase)?|bip39\s+words|(?:12|15|18|21|24)\s+words|seed(?=\s*[:=]))\b"
    r"(?:\s*\(\s*(?:12|15|18|21|24)\s+words\s*\))?(?:\s+is\b)?[\s:=]*[\x22\x27`]*"
    rf"((?:{SEED_LIST_NUMBER})?[a-z]+(?:[\s,-]+(?:{SEED_LIST_NUMBER})?[a-z]+){{2,23}})\b", re.I,
)
SEED_LABEL_END = re.compile(r"[:=\n]")
DATE_TOKEN = re.compile(r"(?<!\d)\d{4}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12]\d|3[01])(?!\d)")
MARKDOWN_TABLE_ROW = re.compile(r"^[ \t]*\|[^\n]*\|[ \t]*$", re.M)
SEED_LENGTHS = {12, 15, 18, 21, 24}
SEED_LINE = re.compile(rf"^[ \t]*(?:{LIST_NUMBER})?([a-z]{{3,8}})[ \t]*$", re.M)
SEED_WORD = re.compile(r"\b[a-z]{3,8}\b")
SEED_GAP = re.compile(rf"[\s,;:.-]+(?:{LIST_NUMBER})?")
CONTROL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f\u202a-\u202e\u2066-\u2069]|\r(?!\n)")
SCHEMA = """
CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS files (
    name TEXT PRIMARY KEY, size INTEGER, mtime INTEGER, device TEXT,
    inode TEXT, offset INTEGER, anchor TEXT
);
CREATE TABLE IF NOT EXISTS turns (
    id INTEGER PRIMARY KEY, digest TEXT UNIQUE, source TEXT, who TEXT,
    stamp TEXT, moment REAL, session TEXT, body TEXT
);
CREATE INDEX IF NOT EXISTS turns_stamp ON turns(stamp, moment, id);
CREATE VIRTUAL TABLE IF NOT EXISTS turn_search USING fts5(body, content='turns', content_rowid='id');
CREATE TRIGGER IF NOT EXISTS turns_insert AFTER INSERT ON turns BEGIN
    INSERT INTO turn_search(rowid, body) VALUES (new.id, new.body);
END;
CREATE TABLE IF NOT EXISTS images (
    id INTEGER PRIMARY KEY, identity TEXT UNIQUE, digest TEXT, name TEXT, offset INTEGER, part INTEGER,
    stamp TEXT, moment REAL, session TEXT, done INTEGER DEFAULT 0, attempts INTEGER NOT NULL DEFAULT 0
);
CREATE INDEX IF NOT EXISTS images_pending ON images(done, id);
"""


def luhn(digits):
    total = 0
    for index, char in enumerate(reversed(digits)):
        value = int(char) * (2 if index % 2 else 1)
        total += value - 9 if value > 9 else value
    return total % 10 == 0


def without_zero_width(body):
    offsets = None
    if ZERO_WIDTH.search(body):
        offsets = [i for i, char in enumerate(body) if not ZERO_WIDTH.fullmatch(char)]
        body = "".join(body[i] for i in offsets)
    return body, offsets


def ocr_scratch(body):
    def normalize(match):
        token = match[0]
        # Leave isolated lookalike letters in prose alone. A full all-letter
        # group can still be part of a card number such as 4111 1111 1111 llll.
        if len(token) >= 3 or DIGITS.search(token):
            return token.translate(OCR_DIGITS)
        return token

    body = MARKDOWN_TABLE_ROW.sub(lambda m: m[0].replace("|", ";"), body)
    body = DIGIT_LIKE.sub(normalize, body)
    return OCR_SEQUENCE.sub(lambda match: match[0].translate(OCR_DIGITS), body)


def card_run(groups, strict):
    for start in range(len(groups)):
        digits = ""
        lengths = []
        for group in groups[start:start + 19]:
            digits += group
            lengths.append(len(group))
            if len(digits) > 19:
                break
            if len(digits) < 13:
                continue
            if strict:
                if (len(lengths) == 1 or lengths == [4, 6, 5]
                        or (all(n == 4 for n in lengths[:-1]) and lengths[-1] <= 4)):
                    return True
            if luhn(digits):
                return True
    return False


def number_spans(body, strict):
    scratch, offsets = without_zero_width(body.translate(DASH))
    if strict:
        scratch = ocr_scratch(scratch)
    matches = [m.span() for m in MASKED_ID.finditer(scratch)]
    matches.extend(m.span(1) for m in CVV.finditer(scratch))
    matches.extend(m.span(1) for m in DOB.finditer(scratch))
    for match in OTP.finditer(scratch):
        start, end = match.span(match.lastindex)
        matches.extend((part.start(), part.end()) for part in DIGITS.finditer(scratch, start, end))
    if strict:
        for match in STACKED_BANK.finditer(scratch):
            matches.extend((match.span(1), match.span(2)))
    whole_image = strict and STRICT_LABEL.search(scratch)
    # Keep date and UUID digits out of the unstructured number heuristics.
    # Explicit fields such as DOB above still inspect the original text.
    unstructured = UUID.sub(lambda m: "|" * len(m[0]), scratch)
    unstructured = DATE_TOKEN.sub(lambda m: "|" * len(m[0]), unstructured)
    cards = []
    for run in DIGIT_RUN.finditer(unstructured):
        start, end = run.span()
        groups = list(DIGITS.finditer(run[0]))
        lengths = [len(group[0]) for group in groups]
        count = sum(lengths)
        if count >= 13:
            card_end = end
            if len(groups) > 1:
                month = start + groups[-1].start()
                if EXPIRY.match(scratch, month) and card_run([group[0] for group in groups[:-1]], strict):
                    card_end = start + groups[-2].end()
            if card_end != end or card_run([group[0] for group in groups], strict):
                cards.append((start, card_end))
        if count < 7:
            continue
        label = LABELED_NUMBER.search(scratch, max(0, start - 100), start)
        minimum = (9 if label['ssn'] else 7 if label['id'] else 8) if label else 8
        if (label or whole_image and not decimal_or_money(scratch, start, end)) and count >= minimum:
            matches.append((start, end))
            continue
        # Keep the bare nine-digit screenshot check away from monetary and decimal amounts.
        if strict and count == 9 and not decimal_or_money(scratch, start, end):
            matches.append((start, end))
            continue
        for i, group in enumerate(groups):
            group_start, group_end = start + group.start(), start + group.end()
            if strict and lengths[i] == 9 and not decimal_or_money(scratch, group_start, group_end):
                matches.append((group_start, group_end))
            elif lengths[i:i + 3] == [3, 2, 4]:
                matches.append((group_start, start + groups[i + 2].end()))
    matches.extend(cards)
    for start, end in cards:
        for expiry in EXPIRY.finditer(scratch, max(0, start - 80), min(len(scratch), end + 80)):
            matches.append(expiry.span())
            if expiry.start() >= end and BEFORE_EXPIRY.fullmatch(scratch, end, expiry.start()):
                code = AFTER_EXPIRY.match(scratch, expiry.end())
                if code:
                    matches.append(code.span(1))
    return original_spans(matches, offsets)


def decimal_or_money(body, start, end):
    return (body[start - 1:start] == "$"
            or body[end:end + 1] == "." and body[end + 1:end + 2].isdigit()
            or re.fullmatch(r"\d{7,}\.\d+", body[start:end]) is not None)


def original_spans(matches, offsets):
    if offsets is None:
        return matches
    return [(offsets[start], offsets[end - 1] + 1) for start, end in matches]


def replace_spans(body, spans):
    pieces = []
    cursor = 0
    for start, end in sorted(spans):
        if end <= cursor:
            continue
        if start >= cursor:
            pieces.extend((body[cursor:start], "[REDACTED]"))
        cursor = end
    return "".join((*pieces, body[cursor:]))


@cache
def bip39_words():
    package = importlib.util.find_spec("mnemonic")
    if package and package.origin:
        path = Path(package.origin).with_name("wordlist") / "english.txt"
        try:
            words = frozenset(path.read_text(encoding="utf-8").split())
        except (OSError, UnicodeError):
            return frozenset()
        if len(words) == 2048 and all(SEED_WORD.fullmatch(word) for word in words):
            return words
    return frozenset()


def seed_spans(body, strict):
    words = bip39_words()
    if not words and not strict:
        return []
    tokens = SEED_WORD.finditer(body) if words else SEED_LINE.finditer(body)
    spans = []
    start = end = count = 0
    for token in tokens:
        valid = not words or token[0] in words
        gap = body[end:token.start()]
        consecutive = SEED_GAP.fullmatch(gap) if words else gap == "\n"
        if not valid or not consecutive:
            if count in SEED_LENGTHS:
                spans.append((start, end))
            count = 0
        if valid:
            if count == 0:
                start = token.start()
            count += 1
        end = token.end()
    if count in SEED_LENGTHS:
        spans.append((start, end))
    return spans


def generic_secret(value):
    if "/" in value or UUID.fullmatch(value):
        return False
    if HEX_KEY.fullmatch(value):
        return len(set(value.lower())) > 1
    parts = re.split(r"[-_]", value)
    if len(parts) > 1 and sum(bool(SLUG_PART.fullmatch(part)) for part in parts) * 2 > len(parts):
        return False
    return (any(char.isupper() for char in value) and any(char.islower() for char in value)
            and any(char.isdigit() for char in value))


def basic_credentials(value):
    try:
        return b":" in base64.b64decode(value + "=" * (-len(value) % 4), validate=True)
    except binascii.Error:
        return False


def redact_url(url):
    url = URL_USERINFO.sub(r"\1[REDACTED]", url, count=1)
    head, hash_mark, fragment = url.partition("#")
    path, question_mark, query = head.partition("?")
    if question_mark:
        def redact_parameter(match):
            name = match[2]
            if match[3] and unquote_plus(name).lower() in SECRET_PARAMETERS:
                return f"{match[1]}{name}=[REDACTED]"
            return match[0]

        query = URL_QUERY_VALUE.sub(redact_parameter, query)
    return path + question_mark + query + hash_mark + fragment


def redact_text(body, strict):
    body = PASSWORD.sub(redact_password, body)
    keys = [m.span() for m in KEY_SHAPE.finditer(body)]
    keys.extend(m.span(1) for m in AUTH_HEADER.finditer(body))
    keys.extend(m.span() for m in BASIC_AUTH.finditer(body) if basic_credentials(m[1]))
    keys.extend(m.span() for m in GENERIC_KEY.finditer(body) if generic_secret(m[0]))
    if strict:
        keys.extend(m.span() for m in WRAPPED_KEY.finditer(body)
                    if KEY_SHAPE.fullmatch(m[0].replace("\n", "")))
        keys.extend(m.span() for m in SPACED_KEY.finditer(body))
    body = replace_spans(body, keys)
    body = SEED.sub(redact_seed, body)
    body = replace_spans(body, seed_spans(body, strict))
    body = replace_spans(body, number_spans(body, strict))
    return LABELED_KEY.sub(redact_labeled_key, body)


def redact_seed(match):
    label = match[0][:match.start(1) - match.start()]
    if SEED_LABEL_END.search(label) or len(re.findall(r"[a-z]+", match[1], re.I)) in SEED_LENGTHS:
        return "[REDACTED]"
    return match[0]


def redact_labeled_key(match):
    label = match[1] or match[2]
    value = match[0][len(label):]
    # A closing quote can belong to a prose label ending in the word "key".
    if (re.match(r'key["\x27]:', label, re.I) and not value.startswith("[REDACTED]")
            and match.string[match.start() - 1:match.start()] not in ('"', "'")):
        return match[0]
    return label + "[REDACTED]"


def redact_password(match):
    label = next(group for group in match.groups() if group is not None)
    value = match[0][len(label):]
    if match[2] and PASSWORD_PROSE.match(value):
        return match[0]
    return label + "[REDACTED]"


def redact(body, *, strict=False):
    body = CONTROL.sub("", body).encode("utf-8", "replace").decode("utf-8")
    body = ZERO_WIDTH.sub("", body)
    pieces = []
    cursor = 0
    for match in URL.finditer(body):
        pieces.append(redact_text(body[cursor:match.start()], strict))
        url = match[0]
        # Leave surrounding Markdown punctuation outside the URL.
        while url and ((url.endswith(")") and url.count(")") > url.count("("))
                       or (url.endswith("]") and url.count("]") > url.count("["))
                       or (url.endswith("'") and body[match.start() - 1:match.start()] == "'")):
            url = url[:-1]
        pieces.append(redact_url(url))
        cursor = match.start() + len(url)
    return "".join((*pieces, redact_text(body[cursor:], strict)))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def turn_identity(uuid, part, who, timestamp, session, body):
    fields = (uuid, part, who) if uuid else (timestamp, session, who, body)
    return digest(json.dumps(fields, ensure_ascii=True, separators=(",", ":")).encode("ascii"))


def store_turn(db, source, who, stamp, moment, session, body, identity):
    body = redact(body.strip(), strict=who == "screenshot").strip()
    if not body:
        return 0
    return db.execute(
        "INSERT OR IGNORE INTO turns(digest,source,who,stamp,moment,session,body) "
        "VALUES (?,?,?,?,?,?,?)",
        (identity, redact(source), redact(who), redact(stamp), moment, redact(session), body),
    ).rowcount


def times(value):
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(FORT_WAYNE).isoformat(timespec="seconds"), dt.timestamp()


def record(raw):
    if b'"timestamp"' not in raw:
        return None
    if not any(tag in raw for tag in (b'"user"', b'"assistant"', b'"system"', b'"isMeta"', b'"isCompactSummary"')):
        return None
    try:
        row = json.loads(raw)
    except (ValueError, RecursionError):
        return None
    if isinstance(row, dict) and (row.get("type") in ("user", "assistant", "system")
                                  or row.get("isMeta") or row.get("isCompactSummary")):
        return row
    return None


def image_bytes(part):
    if not isinstance(part, dict):
        return None
    source = part.get("source")
    if not isinstance(source, dict) or source.get("type") != "base64":
        return None
    try:
        return base64.b64decode(source.get("data", ""), validate=True) or None
    except (TypeError, ValueError, binascii.Error):
        return None


def text_parts(content):
    if isinstance(content, str):
        yield 0, content
    elif isinstance(content, list):
        for index, part in enumerate(content):
            if isinstance(part, dict) and part.get("type") == "text" and isinstance(part.get("text"), str):
                yield index, part["text"]


def system_text(body):
    return body.lstrip().startswith(SYSTEM_PREFIXES)


def file_key(path):
    # Keep transcript names out of the database without losing the OCR locator.
    return digest(os.fsencode(path.name))


def index_line(db, path, offset, raw, counts):
    row = record(raw)
    if row is None:
        return
    try:
        stamp, moment = times(row["timestamp"])
    except (KeyError, TypeError, ValueError, AttributeError, OverflowError):
        return
    message = row.get("message")
    if not isinstance(message, dict):
        return
    who = {"user": "jaron", "assistant": "claude"}.get(row.get("type"), "system")
    content = message.get("content")
    parts = list(text_parts(content))
    if row.get("isMeta") or row.get("isCompactSummary") or any(system_text(body) for _, body in parts):
        who = "system"
    session = str(row.get("sessionId") or "")
    uuid = row.get("uuid")
    for number, body in parts:
        if body.strip():
            identity = turn_identity(uuid, number, who, row["timestamp"], session, body)
            counts["turns"] += store_turn(db, "claude code", who, stamp, moment, session, body, identity)
    if who != "jaron" or not isinstance(content, list):
        return
    for number, part in enumerate(content):
        if not isinstance(part, dict) or part.get("type") != "image":
            continue
        counts["seen"] += 1
        data = image_bytes(part)
        if data is None:
            counts["invalid"] += 1
        else:
            image_digest = digest(data)
            identity = turn_identity(uuid, number, "screenshot", row["timestamp"], session, image_digest)
            counts["queued"] += db.execute(
                "INSERT INTO images(identity,digest,name,offset,part,stamp,moment,session) "
                "VALUES (?,?,?,?,?,?,?,?) ON CONFLICT(identity) DO UPDATE SET "
                "digest=excluded.digest,name=excluded.name,offset=excluded.offset,part=excluded.part,"
                "done=CASE WHEN images.done=3 THEN 0 ELSE images.done END "
                "WHERE images.done=3 OR (images.done=0 AND images.name=excluded.name "
                "AND (images.offset<>excluded.offset OR images.digest<>excluded.digest))",
                (identity, image_digest, file_key(path), offset, number, redact(stamp), moment, redact(session))
            ).rowcount
        if counts["seen"] % 500 == 0:
            print(f"Scan progress: {counts['seen']:,} image blocks, "
                  f"{counts['queued']:,} image records queued", flush=True)


def anchor(stream, offset):
    start = max(0, offset - 4096)
    stream.seek(start)
    return digest(stream.read(offset - start))


def scan_file(db, path, counts, deadline):
    name = file_key(path)
    previous = db.execute("SELECT * FROM files WHERE name=?", (name,)).fetchone()
    stat = path.stat()
    identity = (str(stat.st_dev), str(stat.st_ino))
    if (previous and identity == (previous["device"], previous["inode"])
            and stat.st_size == previous["size"] and stat.st_mtime_ns == previous["mtime"]
            and previous["offset"] == stat.st_size):
        return
    counts["files"] += 1
    with path.open("rb") as stream:
        offset = 0
        if previous and identity == (previous["device"], previous["inode"]):
            old_offset = previous["offset"]
            if old_offset <= stat.st_size and anchor(stream, old_offset) == previous["anchor"]:
                offset = old_offset
        stream.seek(offset)
        lines = 0
        while offset < stat.st_size and time.monotonic() < deadline:
            raw = stream.readline(stat.st_size - offset)
            if not raw.endswith(b"\n"):
                # An active writer may have left an incomplete line. A complete
                # final JSON record is accepted even without a trailing newline.
                if not raw or not raw.rstrip().endswith(b"}"):
                    break
                try:
                    json.loads(raw)
                except (ValueError, RecursionError):
                    break
            index_line(db, path, offset, raw, counts)
            offset = stream.tell()
            lines += 1
            if lines % CHECKPOINT_LINES == 0:
                checkpoint(db, stream, name, stat, offset)
        checkpoint(db, stream, name, stat, offset)


def checkpoint(db, stream, name, stat, offset):
    fingerprint = anchor(stream, offset)
    db.execute("INSERT OR REPLACE INTO files VALUES (?,?,?,?,?,?,?)",
               (name, stat.st_size, stat.st_mtime_ns, str(stat.st_dev), str(stat.st_ino), offset, fingerprint))
    db.commit()


def load_image(row, paths):
    path = paths.get(row["name"])
    if path is None or path.is_symlink():
        return None
    with path.open("rb") as stream:
        stream.seek(row["offset"])
        message = json.loads(stream.readline())["message"]
    data = image_bytes(message["content"][row["part"]])
    return data if data and digest(data) == row["digest"] else None


def ocr(data, timeout):
    result = subprocess.run(
        [str(TESSERACT), "stdin", "stdout"], input=data,
        env={**os.environ, "OMP_THREAD_LIMIT": "1"},
        creationflags=subprocess.IDLE_PRIORITY_CLASS | subprocess.CREATE_NO_WINDOW,
        stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=timeout, check=False,
    )
    return result.stdout.decode("utf-8", "replace") if result.returncode == 0 else None


def process_images(db, paths, limit, deadline, counts):
    cursor = 0
    while counts["attempted"] < limit and time.monotonic() < deadline:
        rows = db.execute("SELECT * FROM images WHERE done=0 AND id>? ORDER BY id LIMIT 100",
                          (cursor,)).fetchall()
        if not rows:
            return
        for row in rows:
            if counts["attempted"] >= limit or time.monotonic() >= deadline:
                return
            cursor = row["id"]
            try:
                data = load_image(row, paths)
            except (OSError, ValueError, KeyError, IndexError, TypeError):
                data = None
            if data is None:
                counts["unavailable"] += 1
                db.execute("UPDATE images SET done=3 WHERE id=?", (cursor,))
                db.commit()
                continue
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                return
            started = time.monotonic()
            counts["attempted"] += 1
            try:
                body = ocr(data, min(remaining, OCR_TIMEOUT))
            except subprocess.TimeoutExpired:
                if remaining < OCR_TIMEOUT:
                    counts["ocr_seconds"] += time.monotonic() - started
                    return
                body = None
            counts["ocr_seconds"] += time.monotonic() - started
            if body is None:
                counts["failed"] += 1
                db.execute("UPDATE images SET attempts=attempts+1, "
                           "done=CASE WHEN attempts+1 >= 2 THEN 2 ELSE 0 END WHERE id=?", (cursor,))
                db.commit()
                continue
            counts["ocr_text"] += store_turn(db, "claude code", "screenshot", row["stamp"],
                                             row["moment"], row["session"], body, row["identity"])
            db.execute("UPDATE images SET done=1 WHERE id=?", (row["id"],))
            db.commit()
            counts["done"] += 1
            if counts["done"] % 500 == 0:
                print(f"OCR progress: {counts['done']:,} images completed", flush=True)


@contextmanager
def writer():
    import msvcrt

    try:
        STORE.mkdir(parents=True, exist_ok=True)
        TMP.mkdir(exist_ok=True)
    except PermissionError:
        raise SystemExit(f"Recall cannot create or write to its private directory: {STORE}") from None
    with (STORE / "writer.lock").open("a+b") as lock:
        lock.seek(0)
        try:
            msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        except OSError:
            raise SystemExit("Recall already has a writer running.") from None
        if TMP.is_symlink() or TMP.is_junction():
            raise SystemExit("Recall's private scratch directory cannot be a link.")
        for entry in TMP.iterdir():
            if entry.is_dir() and not entry.is_symlink() and not entry.is_junction():
                shutil.rmtree(entry)
            elif entry.is_junction():
                entry.rmdir()
            else:
                entry.unlink()
        with closing(sqlite3.connect(DB)) as db:
            db.row_factory = sqlite3.Row
            db.execute("PRAGMA journal_mode=WAL")
            fresh = db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='turns'").fetchone() is None
            db.executescript(SCHEMA)
            if fresh:
                with db:
                    set_redaction_version(db)
            yield db


def redaction_version(db):
    row = db.execute("SELECT value FROM meta WHERE key='redaction_version'").fetchone()
    return row[0] if row else 0


def set_redaction_version(db):
    db.execute("INSERT OR REPLACE INTO meta(key, value) VALUES ('redaction_version', ?)",
               (REDACTION_VERSION,))


def scrub_turns(db):
    changed = 0
    last_id = -(2 ** 63)
    with db:
        db.execute("BEGIN IMMEDIATE")
        while (rows := db.execute("SELECT id, who, body FROM turns WHERE id >= ? ORDER BY id LIMIT ?",
                                  (last_id, CHECKPOINT_LINES)).fetchall()):
            for row_id, who, body in rows:
                if body is None:
                    continue
                cleaned = redact(body, strict=who == "screenshot")
                if cleaned != body:
                    db.execute("UPDATE turns SET body=? WHERE id=?", (cleaned, row_id))
                    changed += 1
            if len(rows) < CHECKPOINT_LINES or rows[-1][0] == 2 ** 63 - 1:
                break
            last_id = rows[-1][0] + 1
        db.execute("INSERT INTO turn_search(turn_search) VALUES('rebuild')")
    return changed


def rescrub(_args):
    if not DB.is_file():
        raise SystemExit("Recall has no index to rescrub.")
    with writer() as db:
        changed = scrub_turns(db)
        db.execute("VACUUM")
        busy, _, _ = db.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchone()
        if busy:
            raise SystemExit(f"Rescrub changed {changed:,} rows. Close active Recall readers and rerun rescrub to truncate the WAL.")
        with db:
            if redaction_version(db) < REDACTION_VERSION:
                set_redaction_version(db)
    print(f"Rescrub: {changed:,} rows changed")


def in_news_window(now):
    return wall_time(2, 38) <= now.astimezone(FORT_WAYNE).time() < wall_time(8)


def build(args):
    if not args.force and in_news_window(datetime.now(FORT_WAYNE)):
        print("Recall build skipped during the Fort Wayne news window (02:38–08:00). Use --force to override.")
        return
    started = time.monotonic()
    deadline = started + (60 * args.max_minutes if args.max_minutes is not None else math.inf)
    counts = dict.fromkeys(("files", "turns", "seen", "invalid", "queued", "attempted", "unavailable",
                           "failed", "ocr_seconds", "ocr_text", "done"), 0)
    limit = args.ocr_limit if args.ocr_limit is not None else math.inf
    if not args.no_ocr and limit and not TESSERACT.is_file():
        raise SystemExit("Tesseract was not found at the configured Scoop path.")
    if not TRANSCRIPTS.is_dir():
        raise SystemExit("The Claude Code transcript directory was not found.")
    with writer() as db:
        version = redaction_version(db)
        if version < REDACTION_VERSION:
            print(f"Recall redaction version {version} is older than {REDACTION_VERSION}. "
                  "Run recall.py rescrub after this build.", file=sys.stderr)
        try:
            paths = sorted((path for path in TRANSCRIPTS.glob("*.jsonl")
                            if path.is_file() and not path.is_symlink()),
                           key=lambda path: (path != MAIN, path.name))
            for path in paths:
                if time.monotonic() >= deadline:
                    break
                scan_file(db, path, counts, deadline)
            if not args.no_ocr:
                process_images(db, {file_key(path): path for path in paths}, limit, deadline, counts)
        except KeyboardInterrupt:
            db.rollback()
            print("Interrupted. Recall can resume from the last checkpoint.", file=sys.stderr)
        pending, _, _, _ = image_counts(db)
    print(f"Build: {time.monotonic() - started:.2f}s | {counts['files']:,} files scanned | "
          f"{counts['turns']:,} new turns | {counts['seen']:,} image blocks | "
          f"{counts['queued']:,} image records queued | {counts['invalid']:,} invalid image blocks | "
          f"OCR {counts['done']:,}/{counts['attempted']:,} completed in {counts['ocr_seconds']:.2f}s "
          f"({counts['ocr_text']:,} with text, {counts['failed']:,} failed, "
          f"{counts['unavailable']:,} unavailable) | {pending:,} pending")


def import_chatgpt(args):
    path = args.path
    resolved = path.resolve()
    if (resolved.suffix.lower() != ".json"
            or any(Path(part).match(pattern) for part in resolved.parts[1:] for pattern in PRIVATE_PATHS)):
        raise SystemExit("Choose the conversations.json file from a ChatGPT export.")
    with path.open(encoding="utf-8-sig") as stream:
        conversations = json.load(stream)
    if not isinstance(conversations, list):
        raise SystemExit("The ChatGPT export must contain a list of conversations.")
    count = 0
    with writer() as db, db:
        for conversation in conversations:
            session = str(conversation.get("id") or conversation.get("conversation_id") or "unknown")
            for node in (conversation.get("mapping") or {}).values():
                message = node.get("message") or {}
                role = (message.get("author") or {}).get("role")
                if role not in ("user", "assistant") or message.get("recipient") not in (None, "all"):
                    continue
                content = message.get("content") or {}
                if content.get("content_type") != "text":
                    continue
                try:
                    stamp, moment = times(datetime.fromtimestamp(
                        message["create_time"], timezone.utc).isoformat())
                except (KeyError, TypeError, ValueError, OverflowError, OSError):
                    continue
                who = "jaron (chatgpt)" if role == "user" else "chatgpt"
                parts = [(i, part) for i, part in enumerate(content.get("parts") or [])
                         if isinstance(part, str)]
                if any(system_text(part) for _, part in parts):
                    who = "system"
                for index, part in parts:
                    identity = turn_identity(message.get("id") or node.get("id"), index, who,
                                             moment, session, part)
                    count += store_turn(db, "chatgpt", who, stamp, moment, session, part, identity)
    print(f"Import: {count:,} new ChatGPT turns")


def read_db():
    if not DB.is_file():
        raise SystemExit("Recall has no index yet. Run build or import-chatgpt first.")
    db = sqlite3.connect(DB.as_uri() + "?mode=ro", uri=True)
    db.row_factory = sqlite3.Row
    return closing(db)


def prefix(row):
    stamp = redact(row['stamp']).replace('T', ' ')
    return f"{stamp} | {redact(row['who'])} | {redact(row['session'])[:8]}"


def excerpt(body):
    # FTS supplies the matching passage. Keep its first match visible when clipping.
    flat = " ".join(body.split())
    match = flat.find("\x01")
    if match > 140:
        flat = "..." + flat[match - 100:]
    flat = flat.replace("\x01", "[").replace("\x02", "]")
    return flat if len(flat) <= 240 else flat[:237].rstrip() + "..."


def display_body(row):
    return redact(row["body"], strict=row["who"] == "screenshot")


def search_excerpt(row):
    body = display_body(row)
    if body != row["body"]:
        # A legacy row may have a label outside the FTS snippet or a secret
        # split by its highlight markers. Scrub the whole row before clipping.
        return excerpt(body)
    passage = row["excerpt"]
    plain = passage.replace("\x01", "").replace("\x02", "")
    safe = redact(plain, strict=row["who"] == "screenshot")
    return excerpt(passage if safe == plain else safe)


def repo_search(query, limit):
    exclusions = [f":(exclude,glob,icase)**/{pattern}{suffix}"
                  for pattern in PRIVATE_PATHS for suffix in ("", "/**")]
    for repo in REPOS:
        print(f"Repo {repo}:")
        if not (repo / ".git").exists():
            print("  Repository unavailable.")
            continue
        count = 0
        with subprocess.Popen(
            ["git", "-c", f"safe.directory={repo.as_posix()}", "-c", "core.quotePath=false",
             "grep", "-zinIF", "--no-textconv", "-e", query, "--", ".", *exclusions],
            cwd=repo, stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
        ) as proc:
            # -z separates filename and line number from the matched line.
            for raw in proc.stdout:
                fields = raw.split(b"\0", 2)
                if len(fields) != 3 or not fields[1].isdigit():
                    continue
                filename = fields[0].decode("utf-8", "replace")
                print(f"  {redact(filename)}:{fields[1].decode('ascii')}")
                count += 1
                if count >= limit:
                    proc.terminate()
                    break
            status = proc.wait()
        if not count:
            print("  No hits." if status in (0, 1) else "  Git grep failed.")


def search(args):
    query = '"' + args.query.replace('"', '""') + '"'
    sql = """
        SELECT turns.*, snippet(turn_search,0,char(1),char(2),'...',28) AS excerpt
        FROM turn_search JOIN turns ON turns.id=turn_search.rowid
        WHERE turn_search MATCH ?
    """
    values = [query]
    if args.since:
        sql += " AND stamp >= ?"
        values.append(args.since.isoformat())
    if args.who:
        sql += " AND who=?"
        values.append(args.who)
    with read_db() as db:
        hits = db.execute(sql + " ORDER BY rank, moment DESC, id DESC LIMIT ?",
                          (*values, args.limit)).fetchall()
    for row in hits:
        print(f"{prefix(row)} | {search_excerpt(row)}")
    print(f"{len(hits)} conversation hits shown")
    if args.repo:
        repo_search(args.query, args.limit)


def day(args):
    with read_db() as db:
        rows = db.execute("SELECT * FROM turns WHERE stamp >= ? AND stamp < ? ORDER BY moment, id",
                          (args.date.isoformat(), (args.date + timedelta(days=1)).isoformat()))
        for row in rows:
            label = "[screenshot] " if row["who"] == "screenshot" else ""
            print(f"{prefix(row)} | {label}{display_body(row)}")


# ---------------------------------------------------------------------------
# find: search by idea, not exact words.
# Why it exists (Jaron, 12/23): `search` only matches exact words, so a real
# decision (why the daily news got longer) came back empty. His voice-to-text
# wording is not our wording. AN EMPTY SEARCH MUST NEVER BE READ AS "IT ISN'T
# THERE" - it only means "not found yet".
# How: the local Ollama model rewords the idea many ways (nothing leaves this
# machine), every wording is run against the FTS index, and days are ranked by
# how many different wordings land on them, with his own lines counting extra.
# ---------------------------------------------------------------------------
OLLAMA = "http://localhost:11434/api/generate"
FIND_MODELS = ("qwen3.5:9b", "qwen3.5:4b")
STOPWORDS = frozenset(
    "a about after again all also am an and any are as at be because been before being but by can could "
    "did do does doing done for from get got had has have having he her here him his how i if in into is it "
    "its just know like me more much my no not now of off on one only or our out over really said say she so "
    "some such than that the their them then there these they thing this those to too up us very was way we "
    "were what when where which while who why will with would yeah you your gonna wanna kinda im ive dont".split()
)
# Fallback when the model is not reachable, and a small floor when it is.
SYNONYMS = (
    ("long longer length lengthy", "longer show", "more stories", "runs too long", "minutes long"),
    ("news show episode broadcast", "daily show", "episode", "news video"),
    ("missed missing left skipped", "stories left out", "missed stories", "did not cover"),
    ("pick picked choose chose decide decided why", "we went with", "the reason", "i recommend", "upgrade to"),
    ("video clip episode reel", "episode idea", "video idea"),
    ("idea concept plan", "what if we", "that could be"),
    ("cost price pay money", "per month", "subscription", "how much"),
    ("broke broken bug error", "not working", "failed", "crashed"),
    ("phone mobile iphone", "on my phone", "phone width"),
    ("game world", "walk around", "build the world"),
)
GREW = frozenset("long longer big bigger more slow slower longest huge larger".split())
WHO_WEIGHT = {"jaron": 1.6, "jaron (chatgpt)": 1.6, "claude": 1.0, "chatgpt": 1.0, "screenshot": 0.6, "system": 0.25}


def ask_local_model(prompt, model, timeout):
    body = json.dumps({"model": model, "prompt": prompt, "stream": False, "format": "json", "think": False,
                       "keep_alive": "5m", "options": {"temperature": 0, "seed": 7, "num_predict": 900}})
    request = urllib.request.Request(OLLAMA, body.encode("utf-8"), {"Content-Type": "application/json"})
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(request, timeout=timeout) as response:
        data = json.loads(json.loads(response.read())["response"])
    phrases = [item.strip().replace("_", " ") for group in data.values() if isinstance(group, list)
               for item in group if isinstance(item, str) and item.strip()]
    if not phrases:
        raise ValueError("model returned no phrases")
    return phrases


def model_prompt(idea):
    return (
        "You help search one man's private chat history with his AI assistants. He talks by voice-to-text, "
        "casually and loosely; the assistants write in plainer technical wording. He and the AIs build and run "
        "their own things (a daily AI-made news show, games, websites, a TV channel, trading, computers, "
        'subscriptions), so "why is it like this now" nearly always traces back to a change he asked for or a '
        "fix to his own thing, not to outside industry reasons.\n"
        f"He is looking for this: {idea!r}\n"
        "Write search phrases of 1 to 4 words each that would really appear in those old messages. "
        "Return only JSON with these keys, each a list of strings:\n"
        '"owner": 10 ways HE might have said it out loud\n'
        '"assistant": 10 ways an AI would have written it\n'
        '"causes": 10 phrases about what might have LED to it (the complaint, problem, choice or fix that came '
        "before; a result is often discussed under the name of its cause, for example something growing bigger "
        "because someone complained things were missing)\n"
        '"words": 10 single key words or synonyms\n'
    )


def expand_idea(idea, use_model=True):
    words = set(re.findall(r"[a-z0-9]+", idea.lower()))
    built_in = [phrase for triggers, *phrases in SYNONYMS if words & set(triggers.split()) for phrase in phrases]
    if use_model:
        for model in FIND_MODELS:
            try:
                return ask_local_model(model_prompt(idea), model, 120), built_in, model
            except (OSError, http.client.HTTPException, ValueError, KeyError, TypeError, AttributeError):
                continue
    return [], built_in, "built-in synonyms only (local model not used)"


def stem(word):
    if len(word) > 4 and not word.isdigit():
        for ending in ("ing", "ies", "ed", "es", "er", "ly", "s", "y"):
            if word.endswith(ending) and len(word) - len(ending) >= 4:
                return word[:-len(ending)]
    return word


def terms_of(phrase):
    found = re.findall(r"[a-z0-9]+", phrase.lower().replace("'", "").replace("\u2019", ""))
    return tuple(dict.fromkeys(stem(w) for w in found if len(w) > 1 and w not in STOPWORDS))


def term_query(term):
    return f'"{term}"*' if len(term) >= 4 else f'"{term}" OR "{term}s"'


def rank_turns(db, probes):
    """probes: {terms tuple: weight}. Returns ({rowid: (phrase score, wordings hit)},
    {term: rowids}, {term: rarity}). Rare words are worth more than common ones."""
    total = db.execute("SELECT count(*) FROM turns").fetchone()[0]
    rows, idf = {}, {}
    for term in {t for terms in probes for t in terms}:
        rows[term] = {r[0] for r in db.execute("SELECT rowid FROM turn_search WHERE turn_search MATCH ?",
                                                (term_query(term),))}
        idf[term] = math.log((total + 1) / (len(rows[term]) + 1))
    hits = {}
    for terms, weight in probes.items():
        full = sum(idf[t] for t in terms)
        if not full:
            continue
        got = {}
        for term in terms:
            for rowid in rows[term]:
                got.setdefault(rowid, []).append(idf[term])
        for rowid, values in got.items():
            share = sum(values) / full
            # Most of a phrase must be there; one stray common word is not a hit.
            if share < 0.6 or (len(terms) > 1 and len(values) < 2):
                continue
            score, seen = hits.setdefault(rowid, [[], set()])
            score.append(weight * share * share * min(sum(values), 14))
            seen.add(terms)
    # Near-duplicate wordings pile up, so each further one counts for less.
    hits = {rowid: (sum(v / (1 + 0.7 * i) for i, v in enumerate(sorted(score, reverse=True))), seen)
            for rowid, (score, seen) in hits.items()}
    return hits, rows, idf


def best_moments(turns, term_weight):
    """turns: (score, moment, rowid, seen, terms, who weight) for one day. An idea lives in one stretch
    of talk, so each 30 minute stretch is scored by how many DIFFERENT words of the idea
    meet there; a chatty day gets nothing for being long."""
    turns = sorted(turns, key=lambda t: t[1])
    found, low, high = [], 0, 0
    for turn in sorted(turns, key=lambda t: t[0], reverse=True)[:40]:
        moment = turn[1]
        near = [t for t in turns if abs(t[1] - moment) <= 900]
        best = {}
        for _, _, _, _, terms, who in near:
            for term in terms:
                best[term] = max(who, best.get(term, 0))
        value = sum(term_weight[t] * who for t, who in best.items())
        value += sum(v / (1 + 0.5 * i) for i, v in enumerate(sorted((t[0] for t in near), reverse=True)[:5]))
        found.append((value, turn[0], moment, turn[2]))
    anchors = []
    for value, _, moment, rowid in sorted(found, reverse=True):
        if all(abs(moment - a[1]) > 1800 for a in anchors):
            anchors.append((value, moment, rowid))
        if len(anchors) == 2:
            break
    return anchors


def lead_up(db, idea, before):
    """When the idea is that something GREW ("why is X so long"), what led to it was often talk that
    something was MISSING, in words the idea never uses. Returns [(day, [moments])] where his
    subject and "missing" words share a message."""
    words = set(re.findall(r"[a-z0-9]+", idea.lower()))
    subjects = [t for t in terms_of(idea) if t not in {stem(g) for g in GREW}]
    if not words & GREW or not subjects:
        return []
    query = (f"({' OR '.join(term_query(t) for t in subjects)}) AND "
             '("miss"* OR "left out" OR "not covered" OR "gap" OR "gaps")')
    days = {}
    for row in db.execute("SELECT turns.id, who, stamp, moment, length(turns.body) AS size FROM turn_search "
                          "JOIN turns ON turns.id=turn_search.rowid WHERE turn_search MATCH ? AND stamp < ?",
                          (query, before)):
        if row["who"] in ("system", "screenshot"):
            continue
        weight = WHO_WEIGHT.get(row["who"], 0.5) / (1 + 0.35 * max(0.0, math.log(max(row["size"], 1) / 600)))
        days.setdefault(row["stamp"][:10], []).append((weight, row["moment"], row["id"]))
    found = []
    for date_text, turns in sorted(days.items(), key=lambda d: sum(t[0] for t in d[1]), reverse=True):
        anchors = []
        for turn in sorted(turns, reverse=True):
            if all(abs(turn[1] - a[1]) > 1800 for a in anchors):
                anchors.append(turn)
        found.append((date_text, anchors[:2]))
    return found


def clip(row, size=200):
    flat = " ".join(display_body(row).split())
    return flat if len(flat) <= size else flat[:size - 3].rstrip() + "..."


def find(args):
    started = time.monotonic()
    model_phrases, built_in, model = expand_idea(args.idea, not args.no_model)
    probes = {}
    for phrases, weight in ((built_in, 0.6), (model_phrases, 1.0)):
        for phrase in phrases:
            terms = terms_of(phrase)
            if terms:
                probes[terms] = max(weight, probes.get(terms, 0))
    own = terms_of(args.idea)
    if own:
        probes[own] = 3.0
        for term in own:   # his own key words each count on their own too
            probes[(term,)] = max(1.0, probes.get((term,), 0))
    if not probes:
        raise SystemExit("find needs a few real words to work with.")
    # Today's chat is usually the question itself echoing back, so it is left out unless asked for.
    today = datetime.now(FORT_WAYNE).date().isoformat()
    days = {}
    with read_db() as db:
        hits, rows, idf = rank_turns(db, probes)
        # A word's worth: how rare it is, and how central (his own words first, then
        # words many wordings share; one-off guesses by the model count for little).
        term_weight = {}
        for term in idf:
            uses = [weight for terms, weight in probes.items() if term in terms]
            central = 0.6 * idf[term] if term in own else min(1.0, 0.15 * len(uses)) * min(1.0, max(uses))
            term_weight[term] = central * idf[term]
        turn_terms = {}
        for term, ids in rows.items():
            for rowid in ids:
                turn_terms.setdefault(rowid, []).append(term)
        ids = list(turn_terms)
        for start in range(0, len(ids), 900):
            chunk = ids[start:start + 900]
            for row in db.execute("SELECT id, who, stamp, moment, length(body) AS size FROM turns WHERE id IN "
                                  f"({','.join('?' * len(chunk))})", chunk):
                date_text = row["stamp"][:10]
                if date_text >= today and not args.today:
                    continue
                score, seen = hits.get(row["id"], (0, set()))
                # Long pastes contain every word by accident, so they are marked down.
                who = WHO_WEIGHT.get(row["who"], 0.5) / (1 + 0.35 * max(0.0, math.log(max(row["size"], 1) / 600)))
                days.setdefault(date_text, []).append(
                    (score * who, row["moment"], row["id"], seen, turn_terms[row["id"]], who))
        scored = []
        for date_text, turns in days.items():
            anchors = best_moments(turns, term_weight)
            value = anchors[0][0] + sum(0.25 * a[0] for a in anchors[1:])
            covered = set().union(*(t[3] for t in turns))
            scored.append((value, date_text, len(covered), anchors))
        scored.sort(reverse=True)
        direct = [(date_text, f"{ways} of {len(probes)} wordings", anchors)
                  for _, date_text, ways, anchors in scored]
        earlier = [(date_text, "what may have led to it: talk of something missing", anchors)
                   for date_text, anchors in lead_up(db, args.idea, "9999" if args.today else today)]
        # Take turns between the two lists so neither kind of answer buries the other.
        ranked, listed = [], set()
        for place in range(max(len(direct), len(earlier))):
            for lane in (direct, earlier):
                if place < len(lane) and lane[place][0] not in listed:
                    listed.add(lane[place][0])
                    ranked.append(lane[place])
        print(f'Idea: "{args.idea}"')
        for place, (date_text, note, anchors) in enumerate(ranked[:args.days], 1):
            print(f"\n{place}. {date_text}  ({note})")
            shown = set()
            for _, moment, rowid in sorted(anchors, key=lambda a: a[1]):
                best = db.execute("SELECT * FROM turns WHERE id=?", (rowid,)).fetchone()
                near = db.execute("SELECT * FROM turns WHERE who LIKE 'jaron%' AND moment BETWEEN ? AND ? "
                                  "AND body NOT LIKE '<%' AND body NOT LIKE 'Reply with just:%'",
                                  (moment - 1200, moment + 1200)).fetchall()
                # His lines that use the idea's own words first, then whatever was said closest.
                near = sorted(near, key=lambda r: (-len(set(own) & set(turn_terms.get(r["id"], ()))),
                                                   abs(r["moment"] - moment)))[:args.lines]
                for row in sorted([*near, best], key=lambda r: (r["moment"], r["id"])):
                    if row["id"] not in shown:
                        shown.add(row["id"])
                        mark = "*" if row["id"] == rowid else " "
                        print(f"  {mark} {row['stamp'][11:16]} {redact(row['who'])}: {clip(row)}")
        newest = db.execute("SELECT stamp FROM turns ORDER BY moment DESC LIMIT 1").fetchone()
        sources = ", ".join(r[0] for r in db.execute("SELECT DISTINCT source FROM turns ORDER BY 1"))
        count = db.execute("SELECT count(*) FROM turns").fetchone()[0]
    enough = math.ceil(len(own) * 2 / 3)
    strong = ranked and own and any(len(set(own) & set(found)) >= enough for found in turn_terms.values())
    weak = "" if strong else "Weak match - not found yet, try other words. "
    print(f"\n{weak}Searched {count:,} indexed turns ({sources}; up to {newest[0][:16].replace('T', ' ') if newest else 'none'}) "
          f"with {len(probes)} wordings from {model}, {time.monotonic() - started:.0f}s. "
          f"{'' if args.today else 'Left out today (--today adds it). '}"
          "Not searched: chats not imported into this index (other AI apps), X posts, repo files "
          "(use search --repo), and screenshots not read yet. A miss here means not found yet. "
          "Full day: recall.py day <date>.")


def image_counts(db):
    counts = dict(db.execute("SELECT done, count(*) FROM images GROUP BY done"))
    return tuple(counts.get(status, 0) for status in range(4))


def stats(_args):
    with read_db() as db:
        for source, who, count in db.execute(
            "SELECT source, who, count(*) FROM turns GROUP BY source, who ORDER BY source, who"
        ):
            print(f"{redact(source)} / {redact(who)}: {count:,}")
        pending, done, failed, unavailable = image_counts(db)
        print(f"Images: {done:,} OCRed, {pending:,} pending, {failed:,} failed, "
              f"{unavailable:,} unavailable ({pending + done + failed + unavailable:,} records)")
        newest = db.execute("SELECT stamp FROM turns ORDER BY moment DESC LIMIT 1").fetchone()
        print(f"Newest indexed (Fort Wayne): {newest[0].replace('T', ' ') if newest else 'none'}")
        print(f"Database: {DB.stat().st_size:,} bytes")


def iso_date(value):
    return date.fromisoformat(value)


def nonnegative(value):
    number = int(value)
    if number < 0:
        raise argparse.ArgumentTypeError("must be nonnegative")
    return number


def positive(value):
    number = nonnegative(value)
    if number == 0:
        raise argparse.ArgumentTypeError("must be positive")
    return number


def minutes(value):
    number = float(value)
    if not math.isfinite(number) or number < 0:
        raise argparse.ArgumentTypeError("must be finite and nonnegative")
    return number


def main():
    if sys.stdout is not None:   # 12/9: the hourly task runs windowless (pythonw), where stdout is None
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    command = commands.add_parser("build")
    command.add_argument("--no-ocr", action="store_true")
    command.add_argument("--ocr-limit", type=nonnegative)
    command.add_argument("--max-minutes", type=minutes)
    command.add_argument("--force", action="store_true")
    command.set_defaults(run=build)
    commands.add_parser("rescrub").set_defaults(run=rescrub)
    command = commands.add_parser("search")
    command.add_argument("query")
    command.add_argument("--since", type=iso_date)
    command.add_argument("--who", choices=("jaron", "claude", "screenshot", "system", "chatgpt", "jaron (chatgpt)"))
    command.add_argument("--limit", type=positive, default=20)
    command.add_argument("--repo", action="store_true")
    command.set_defaults(run=search)
    command = commands.add_parser("find", help="search by idea; an empty result never means it isn't there")
    command.add_argument("idea")
    command.add_argument("--days", type=positive, default=5)
    command.add_argument("--lines", type=positive, default=3, help="his lines shown around each moment")
    command.add_argument("--today", action="store_true", help="include today's chat")
    command.add_argument("--no-model", action="store_true", help="built-in synonyms only")
    command.set_defaults(run=find)
    command = commands.add_parser("day")
    command.add_argument("date", type=iso_date)
    command.set_defaults(run=day)
    command = commands.add_parser("import-chatgpt")
    command.add_argument("path", type=Path)
    command.set_defaults(run=import_chatgpt)
    commands.add_parser("stats").set_defaults(run=stats)
    args = parser.parse_args()
    if args.command == "search" and not args.query.strip():
        parser.error("search requires a nonempty query")
    try:
        args.run(args)
    except (OSError, sqlite3.Error, ValueError) as exc:
        # Exception messages can contain raw transcript text, file paths, or the query.
        print(f"Recall {args.command} failed ({type(exc).__name__}).", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
