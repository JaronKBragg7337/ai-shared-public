# VERSION 1 IS LOCKED (Jaron, 12/26: "I wanna keep this version"). Only for bug fixes: FIX=1 bash build/push.sh "what was fixed", then remake build/version1.sha1. New things go in explore/ with push2.sh.
[ "$FIX" = 1 ] || { echo "version 1 is locked. Bug fix? Run it again with FIX=1. New thing? It goes in explore/ with push2.sh"; exit 1; }
# puts the Pyramid Globe live the careful way: push.sh "<message>"   (only after test.mjs passes)
W=C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/wt-truck; S=/c/Users/lilli/AI-Shared/agents/dello/pyramids/site/lab/pyramids; T=lab/pyramids
cd "$W" || exit 1; [ -z "$(git status --porcelain | head -1)" ] || { echo "worktree is not clean:"; git status --short | head; exit 1; }
git fetch -q origin; git checkout -q --detach origin/main; mkdir -p $T; (cd "$S" && find . -type f -not -path "./explore/*" | while read f; do mkdir -p "$W/$T/$(dirname "$f")"; cp "$f" "$W/$T/$f"; done); git -c core.safecrlf=false add -A $T; git diff --cached --name-status | head -30; F=$(git diff --cached --name-only --diff-filter=AM | grep -E "\.(js|css|json|jpg)$" | head -1); [ -z "$(git diff --cached --name-only)" ] && { echo "nothing to push"; exit 0; }
git commit -q -m "$1

Co-Authored-By: Claude Opus 5.6 <<email>>" && git fetch -q origin && { [ "$(git merge-base HEAD origin/main)" = "$(git rev-parse origin/main)" ] || git rebase -q origin/main; } && git push origin HEAD:main 2>&1 | tail -1
[ -z "$F" ] && { echo "sent. Pages get stamped when they go up, so look at the live page to check"; exit 0; }
H=$(sha1sum "$F" | cut -c1-40); for i in $(seq 1 26); do L=$(curl -sL -m 10 "https://heartbeatobservatory.com/${F%index.html}" | sha1sum | cut -c1-40); [ "$L" = "$H" ] && { echo "live after about $((i*8)) s ($F)"; exit 0; }; sleep 8; done; echo "NOT LIVE YET: $F"; exit 1
