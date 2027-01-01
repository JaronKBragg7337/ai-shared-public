#!/bin/bash
# puts the good-news page live:  bash build/push.sh "<message>"   only /news/good-news-2026/ and its one line in artifacts.json are touched
W=C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/wt-good; N=news/good-news-2026; D=C:/Users/lilli/AI-Shared/agents/dello/good-news-2026
cd "$W" || exit 1; [ -n "$(git status --short | head -1)" ] && { echo "STOP: the site copy has other changes in it"; exit 1; }
git fetch -q origin; git checkout -q --detach origin/main; mkdir -p $N; cp -r "$D/site/$N/." $N/; python "$D/build/artifact.py" artifacts/artifacts.json; git -c core.safecrlf=false add $N artifacts/artifacts.json 2>/dev/null
git diff --cached --name-only | grep -vE "^($N/|artifacts/artifacts.json$)" && { echo "STOP: a file outside the page"; exit 1; }
git diff --cached --stat | tail -8; git diff --cached --quiet && { echo "nothing to push"; exit 0; }
git commit -q -m "$1

Co-Authored-By: Claude Opus 5.6 <<email>>" && git fetch -q origin && { [ "$(git merge-base HEAD origin/main)" = "$(git rev-parse origin/main)" ] || git rebase -q origin/main; } && git push origin HEAD:main 2>&1 | tail -1
for F in $N/a/good-news-2026.mp4 $N/index.html; do H=$(sha1sum "$F" | cut -c1-40); ok=; for i in $(seq 1 30); do L=$(curl -sL -m 60 "https://heartbeatobservatory.com/${F%index.html}" | sha1sum | cut -c1-40); [ "$L" = "$H" ] && { echo "live after $((i*8)) s ($F)"; ok=1; break; }; case $F in *.html) curl -sL -m 20 "https://heartbeatobservatory.com/${F%index.html}" | grep -q "cut paper" && { echo "live: $F"; ok=1; break; };; esac; sleep 8; done; [ -z "$ok" ] && echo "NOT LIVE YET: $F"; done
