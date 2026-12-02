# Watches cirg.org (Cryptography Incident Review Group) for its statement on a crypto break.
# When the page changes (e.g. "Forthcoming statement" becomes a real one), buzzes Jaron's phone via ntfy
# (topic NTFY_TOPIC in ~/.secrets/keys.env, read inside, never printed) and logs to state/cirg-watch.md.
# Why: Key Drop uses RSA-OAEP; if CIRG confirms an RSA break, add an ML-KEM layer + swap RSA SSH/git keys.
# Task "HB CIRG Watch" runs it every 6 hours.
import hashlib, os, re, urllib.request, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.join(ROOT, "state", "cirg-watch.hash")
LOG = os.path.join(ROOT, "state", "cirg-watch.md")

def topic():
    for line in open(os.path.expanduser("~/.secrets/keys.env"), encoding="utf-8-sig"):
        if line.startswith("NTFY_TOPIC="): return line.split("=", 1)[1].strip()

def buzz(msg):
    req = urllib.request.Request("https://ntfy.sh/" + topic(), data=msg.encode(),
                                 headers={"Title": "CIRG statement changed", "Priority": "high"})
    urllib.request.urlopen(req, timeout=20)

def main():
    now = datetime.datetime.now().strftime("%Y-%m-%d %I:%M %p")
    try:
        html = urllib.request.urlopen(urllib.request.Request("https://cirg.org/", headers={"User-Agent": "hb-cirg-watch"}), timeout=30).read().decode("utf-8", "replace")
    except Exception as e:   # 12/1: a network blip at 4:45 AM made the task end 1; log it and try again next run
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(f"- {now}: could not reach cirg.org ({str(e)[:80]}); will try next run\n")
        return
    text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html)).strip()
    statements = text.split("Statements", 1)[-1].split("Members", 1)[0].strip()
    h = hashlib.sha256(text.encode()).hexdigest()
    old = open(STATE).read().strip() if os.path.exists(STATE) else None
    if old == h: return
    open(STATE, "w").write(h)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(f"- {now}: cirg.org {'first seen' if old is None else 'CHANGED'}. Statements: {statements[:300]}\n")
    if old is not None:
        buzz(f"cirg.org changed. Statements now: {statements[:200]}. Claude: re-check Key Drop RSA plan (research/ai-x-watch/2026-11-29.md).")

if __name__ == "__main__":
    main()
