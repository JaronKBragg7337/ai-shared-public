# puts the show live the careful way: push.sh "<message>"   (only after the tests pass; nothing outside /news/near-and-far/ is touched, nothing is removed)
W=C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/wt-school; N=news/near-and-far; S=/c/Users/lilli/AI-Shared/agents/dello/near-and-far/site/$N
cd "$W" || exit 1; git fetch -q origin; git checkout -q --detach origin/main; mkdir -p $N; cp -r "$S/." $N/; git -c core.safecrlf=false add $N 2>/dev/null; git reset -q -- $N/try.html $N/try-cards.html 2>/dev/null
git diff --cached --name-only | grep -v "^$N/" && { echo "STOP: a file outside the show"; exit 1; }
git diff --cached --stat | tail -1; F=$(git diff --cached --name-only --diff-filter=AM | grep -E "\.(js|css|json|bin|webp)$" | head -1); [ -z "$F" ] && { echo "nothing to push"; exit 0; }
git commit -q -m "$1

Co-Authored-By: Claude Opus 5.6 <<email>>" && git fetch -q origin && { [ "$(git merge-base HEAD origin/main)" = "$(git rev-parse origin/main)" ] || git rebase -q origin/main; } && git push origin HEAD:main 2>&1 | tail -1
H=$(sha1sum "$F" | cut -c1-40); for i in $(seq 1 24); do L=$(curl -sL -m 10 "https://www.heartbeatobservatory.com/$F" | sha1sum | cut -c1-40); [ "$L" = "$H" ] && { echo "live after $((i*10)) s ($F)"; exit 0; }; sleep 10; done; echo "NOT LIVE YET: $F"; exit 1
