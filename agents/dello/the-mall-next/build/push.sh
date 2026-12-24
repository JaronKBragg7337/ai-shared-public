# puts site/mall live the careful way: push.sh "<message>" [paths to leave out...]   (only after the tests pass)
W=C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/wt-truck; S=/c/Users/lilli/AI-Shared/agents/dello/the-mall/site/mall
MSG="$1"; shift; cd "$W" || exit 1; git fetch -q origin; git checkout -q --detach origin/main; git reset -q --hard origin/main; cp -r "$S/." mall/
for x in "$@"; do git checkout -q -- $x; done
# ONLYNEW=1: just the files the site does not have yet (nothing on the live page changes). Next time without it: the rest, (HOLD since 12/23 10:29 AM, Jaron: nothing is removed from the site until he says)
if [ -n "$ONLYNEW" ]; then git checkout -q -- mall; fi
git -c core.safecrlf=false add -A mall 2>/dev/null; for x in "$@"; do git reset -q -- $x; done
git diff --cached --stat | tail -1; git diff --cached --name-status | cut -f1 | sort | uniq -c | tr '\n' ' '; F=$(git diff --cached --name-only --diff-filter=AM | grep -E "\.(js|css|json|glb|webp)$" | head -1); [ -z "$F" ] && { echo "nothing to push"; exit 0; }
git commit -q -m "$MSG

Co-Authored-By: Claude Opus 5.6 <<email>>" && git fetch -q origin && { [ "$(git merge-base HEAD origin/main)" = "$(git rev-parse origin/main)" ] || git rebase -q origin/main; } && git push origin HEAD:main 2>&1 | tail -1
H=$(sha1sum "$F" | cut -c1-40); for i in $(seq 1 24); do L=$(curl -sL -m 10 "https://www.heartbeatobservatory.com/$F" | sha1sum | cut -c1-40); [ "$L" = "$H" ] && { echo "live after $((i*10)) s ($F)"; exit 0; }; sleep 10; done; echo "NOT LIVE YET: $F"; exit 1
