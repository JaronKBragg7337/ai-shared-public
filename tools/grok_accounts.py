"""Two Grok sign-ins on the MSI, swappable without Jaron (Claude Code, 12/30/2026).

Jaron 12/30 4:58 AM: "We need a way both can be accessed and logged into and swapped at any point without me."

The Grok CLI keeps ONE sign-in in ~/.grok/auth.json. This keeps a saved copy per account in ~/.grok/accounts/<name>.json
(acs, heartbeat), knows which one is live, swaps them, and keeps each copy fresh (the CLI refreshes the live one as it
is used, so we save it back after every swap and every run). Never prints tokens: only the account email.

  python tools/grok_accounts.py status          -> which account is live + which copies exist
  python tools/grok_accounts.py save            -> save the live sign-in into its own copy (after a fresh login)
  python tools/grok_accounts.py use acs|heartbeat
  python tools/grok_accounts.py other           -> swap to the account that is NOT live (used by the desk script on a limit error)
  python tools/grok_accounts.py current         -> print the live account name (desk script swaps back to it if the other one fails)

12/31: the heartbeat copy (saved 12/27) answered "Not signed in" - its sign-in expired; it needs a fresh grok login before it can be used again.
"""
import json, os, shutil, sys, time

G = os.path.expanduser("~/.grok")
LIVE = os.path.join(G, "auth.json")
DIR = os.path.join(G, "accounts")
NAMES = {"<email>": "acs"}   # any other email is saved as "heartbeat" unless named here


def email_of(path):
    try:
        d = json.load(open(path, encoding="utf-8"))
        for v in d.values():
            if isinstance(v, dict) and v.get("email"):
                return v["email"]
    except Exception:
        pass
    return None


def name_of(email):
    return NAMES.get(email, "heartbeat") if email else None


def save():
    os.makedirs(DIR, exist_ok=True)
    e = email_of(LIVE)
    if not e:
        print("no live Grok sign-in found"); return None
    n = name_of(e)
    shutil.copy2(LIVE, os.path.join(DIR, n + ".json"))
    print(f"saved live sign-in as '{n}' ({e})"); return n


def use(n):
    src = os.path.join(DIR, n + ".json")
    if not os.path.exists(src):
        print(f"no saved copy for '{n}'"); return False
    save()                                   # keep the outgoing account's freshest tokens
    shutil.copy2(src, LIVE)
    print(f"now live: '{n}' ({email_of(LIVE)})"); return True


def status():
    e = email_of(LIVE)
    print(f"live: '{name_of(e)}' ({e})")
    if os.path.isdir(DIR):
        for f in sorted(os.listdir(DIR)):
            p = os.path.join(DIR, f)
            print(f"  saved: {f[:-5]:10s} {email_of(p)}  (saved {time.strftime('%Y-%m-%d %H:%M', time.localtime(os.path.getmtime(p)))})")


def other():
    cur = name_of(email_of(LIVE))
    for n in ("acs", "heartbeat"):
        if n != cur and os.path.exists(os.path.join(DIR, n + ".json")):
            return use(n)
    print("no other saved account to swap to"); return False


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "status": status()
    elif cmd == "save": save()
    elif cmd == "use" and len(sys.argv) > 2: use(sys.argv[2])
    elif cmd == "other": sys.exit(0 if other() else 1)
    elif cmd == "current": print(name_of(email_of(LIVE)) or "")
    else: print(__doc__)
