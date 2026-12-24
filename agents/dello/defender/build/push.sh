#!/bin/bash
# Puts the current game live at /lab/the-defender-3d/new/ (the old page stays until the swap).   bash build/push.sh "what changed"
set -e; W=/c/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/wt-def; S=/c/Users/lilli/AI-Shared/agents/dello/defender/site/lab/the-defender-3d; D=$W/lab/the-defender-3d; cd $W; git fetch -q origin main; git rebase -q origin/main
mkdir -p $D/new $D/js $D/a; for f in $S/js/*.js; do b=$(basename $f); case $b in try*) ;; *) tr -d '\r' < $f > $D/js/$b;; esac; done; cp $S/defender.css $D/; cp -r $S/a/. $D/a/
sed 's#<head>#<head><base href="/lab/the-defender-3d/">#' $S/index.html | tr -d '\r' > $D/new/index.html
git -c core.safecrlf=false add lab/the-defender-3d; git diff --cached --stat | tail -1; git commit -q -m "The Defender: $1

Co-Authored-By: Claude Opus 5.6 <<email>>" || { echo "nothing new"; exit 0; }
git push -q origin HEAD:main && git log --oneline -1
v=$(sha1sum $D/js/play.js | cut -c1-12); for i in $(seq 1 30); do sleep 8; l=$(curl -sL -m 15 https://heartbeatobservatory.com/lab/the-defender-3d/js/play.js | sha1sum | cut -c1-12); [ "$l" = "$v" ] && { echo "live after about $((i*8)) s"; exit 0; }; done; echo "NOT LIVE YET after 4 minutes"
