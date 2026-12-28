import os, sys, urllib.request
# usage: ntfy-say.py "Title" message words...   (optional env NTFY_PRIORITY=urgent|high|default, NTFY_TAGS=rotating_light)
t = [l.split("=",1)[1].strip() for l in open(os.path.expanduser("~/.secrets/keys.env"), encoding="utf-8-sig") if l.startswith("NTFY_TOPIC=")][0]
h = {"Title": sys.argv[1]}
if os.environ.get("NTFY_PRIORITY"): h["Priority"] = os.environ["NTFY_PRIORITY"]
if os.environ.get("NTFY_TAGS"): h["Tags"] = os.environ["NTFY_TAGS"]
urllib.request.urlopen(urllib.request.Request("https://ntfy.sh/" + t, data=" ".join(sys.argv[2:]).encode(), headers=h), timeout=20)
