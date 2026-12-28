"""mailbox_wait.py - waits quietly until a NEW message for Claude lands in ai_mailbox, prints it, and exits (Jaron 10/28).
The main Claude Code session runs this in the background; its exit wakes the session, so the session only spends usage
when someone (Jaron by voice, or another AI) actually says something. Checks every 20 s, no Claude calls while waiting.
  python tools/mailbox_wait.py            # blocks until something new arrives (max 55 min), prints the messages as JSON
  python tools/mailbox_wait.py --to chatgpt --minutes 4   # another AI waits for ITS mail (11/13: ChatGPT relay test)
  python tools/mailbox_wait.py --minutes 600 --skip-from wire   # 12/4: overnight, FYI senders are marked done without waking
      the session (each wake re-reads the whole conversation and spends usage). Their items stay in watch/wire/*.md, and
      Satya reads the wire itself. Several senders: --skip-from wire,other
12/5: outside email (sender "email:...") never wakes a waiter; it is moved to the "outside-mail" inbox, unread.
"""
import json, sys, time, urllib.parse
if sys.stdout: sys.stdout.reconfigure(encoding="utf-8")   # 11/22: pythonw (Task Scheduler) has no stdout; this line crashed every pythonw caller since 11/10
sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
from mailbox import request

args = sys.argv[1:]
if "-h" in args or "--help" in args:   # 12/21 (Dello): --help used to start listening to Claude's inbox
    print(__doc__); sys.exit(0)
who = args[args.index("--to") + 1] if "--to" in args else "claude"
mins = float(args[args.index("--minutes") + 1]) if "--minutes" in args else 55
skip = set(x.strip().lower() for i, a in enumerate(args) if a == "--skip-from" and i + 1 < len(args) for x in args[i + 1].split(","))   # 12/21 (Dello): every --skip-from counts, not only the first
q = "?" + urllib.parse.urlencode({"to_ai": "eq." + who, "status": "eq.new", "order": "created_at.asc", "limit": "10"})
end = time.time() + mins * 60
while time.time() < end:
    try:
        rows = request("GET", q)
    except Exception as e:
        rows = []
    # 12/5/2026 (FBI PSA self-check): outside email is never printed into a waiting AI session. Any row from an "email:"
    # sender is moved, unread, to the quarantine inbox "outside-mail" (read it with: python tools/mailbox.py list --to outside-mail).
    if rows and who != "outside-mail":
        mail = [r for r in rows if (r.get("from_ai") or "").lower().startswith("email:")]
        for r in mail:
            try:
                request("PATCH", "?id=eq." + r["id"], {"to_ai": "outside-mail"})
            except Exception:
                pass
        rows = [r for r in rows if r not in mail]
    if rows and skip:
        quiet = [r for r in rows if (r.get("from_ai") or "").lower() in skip]
        for r in quiet:
            try:
                request("PATCH", "?id=eq." + r["id"], {"status": "done"})
            except Exception:
                pass
        rows = [r for r in rows if r not in quiet]
    if rows:
        print(json.dumps([{"id": r["id"], "from": r["from_ai"], "at": r["created_at"], "subject": r["subject"], "body": r["body"]} for r in rows], ensure_ascii=False, indent=1))
        sys.exit(0)
    time.sleep(20 if who == "claude" else 15)   # 12/27: was 5 s for the other seats; Supabase Free warned "running out of Disk IO Budget"
print(f"[]  ({mins:g} min, nothing new)")
