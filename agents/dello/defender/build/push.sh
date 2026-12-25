#!/bin/bash
# Puts the current game live at /games/the-defender-3d/ (its home since 12/24; the lab address forwards there, vercel.json).   bash build/push.sh "what changed"
# The working copy stays in site/lab/the-defender-3d; only the published address is /games/.
set -e; W=/c/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/wt-def; S=/c/Users/lilli/AI-Shared/agents/dello/defender/site/lab/the-defender-3d; G=games/the-defender-3d; D=$W/$G; U=https://heartbeatobservatory.com/$G; cd $W; git fetch -q origin main; git rebase -q origin/main
mkdir -p $D/js $D/a; for f in $S/js/*.js; do b=$(basename $f); case $b in try*) ;; *) tr -d '\r' < $f > $D/js/$b;; esac; done; cp $S/defender.css $D/; cp -r $S/a/. $D/a/
OG='<link rel="canonical" href="'$U'/"><meta property="og:title" content="The Defender: try the case"><meta property="og:description" content="Walk into the courthouse, sit down next to your client, and try the case. A free courtroom game you play on your phone."><meta property="og:image" content="'$U'/a/cover.jpg"><meta property="og:type" content="website"><meta name="twitter:card" content="summary_large_image">'
sed -e "s#<head>#<head><base href=\"/$G/\">#" -e "s#<meta name=\"robots\" content=\"noindex\">#$OG#" $S/index.html | tr -d '\r' > $D/index.html
git -c core.safecrlf=false add $G; git diff --cached --stat | tail -1; git commit -q -m "The Defender: $1

Co-Authored-By: Claude Opus 5.6 <<email>>" || { echo "nothing new"; exit 0; }
git push -q origin HEAD:main && git log --oneline -1
v=$(for f in $(cd $D/js && ls *.js); do cat $D/js/$f; done | sha1sum | cut -c1-12); for i in $(seq 1 30); do sleep 8; l=$(for f in $(cd $D/js && ls *.js); do curl -sL -m 15 $U/js/$f; done | sha1sum | cut -c1-12); g=$(curl -sL -m 15 $U/defender.css | sha1sum | cut -c1-12); [ "$l" = "$v" ] && [ "$g" = "$(sha1sum < $D/defender.css | cut -c1-12)" ] && curl -sL -m 15 $U/ | grep -q "a/cover.jpg" && { echo "live after about $((i*8)) s"; exit 0; }; done; echo "NOT LIVE YET after 4 minutes"
