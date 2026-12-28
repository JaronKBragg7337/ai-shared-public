# puts one day up the careful way: push_day.sh <date> "<message>"   (its own small copy of the site; nothing outside /news/near-and-far/ is touched, nothing is removed)
D=$1; W=/c/Users/lilli/Projects/hb-site-near-and-far; N=news/near-and-far; S=/c/Users/lilli/AI-Shared/agents/dello/near-and-far/site/$N
cd "$W" || exit 1; for try in 1 2 3; do git fetch -q origin main && break; sleep 15; done; git checkout -q --detach origin/main || exit 1; mkdir -p $N; cp -r "$S/." $N/; git -c core.safecrlf=false add $N 2>/dev/null; git reset -q -- $N/try.html $N/try-cards.html 2>/dev/null
git diff --cached --name-only | grep -v "^$N/" && { echo "STOP: a file outside the show"; exit 1; }
git diff --cached --name-only --diff-filter=D | grep . && { echo "STOP: this would remove a file"; exit 1; }
git diff --cached --quiet || git commit -q -m "$2

Co-Authored-By: Claude Opus 5.6 <<email>>"; git diff --stat origin/main HEAD | tail -1
for try in 1 2 3 4; do git push -q origin HEAD:main 2>/dev/null && break; sleep 10; git fetch -q origin main && git rebase -q origin/main; done; git fetch -q origin main; [ -z "$(git diff --name-only origin/main HEAD -- $N)" ] || { echo "the push did not land"; exit 1; }
F=$N/shows/$D/day.json; H=$(git show HEAD:$F | sha1sum | cut -c1-40); for i in $(seq 1 45); do [ "$(curl -sL -m 12 "https://www.heartbeatobservatory.com/$F" | sha1sum | cut -c1-40)" = "$H" ] && { echo "live after $((i*10)) s"; exit 0; }; sleep 10; done; echo "NOT LIVE after 8 minutes: $F"; exit 1
