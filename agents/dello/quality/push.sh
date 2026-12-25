#!/bin/bash
# test, then put the shared quality file on the site: bash push.sh "what changed"
cd "$(dirname "$0")" && node try.mjs | tail -1 | grep -q "all right" || { echo "tests are not right, nothing sent"; exit 1; }
export MSYS_NO_PATHCONV=1; S=C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/wt-def; D=$S/lib/quality/1
git -C $S pull -q --rebase origin main && mkdir -p $D && tr -d '\r' < quality.js > $D/quality.js && tr -d '\r' < README.md > $D/README.md
git -C $S check-ignore lib/quality/1/quality.js && { echo "ignored by git"; exit 1; }
git -C $S add lib/quality && git -C $S commit -qm "Shared picture quality ladder: $1

Co-Authored-By: Claude Opus 5.6 <<email>>" || { echo "nothing new"; exit 0; }
git -C $S push -q origin HEAD:main && git -C $S log --oneline -1; git -C $S show --stat --format= HEAD
v=$(sha1sum < $D/quality.js | cut -c1-12); for i in $(seq 1 30); do sleep 8; l=$(curl -sL -m 15 https://heartbeatobservatory.com/lib/quality/1/quality.js | sha1sum | cut -c1-12); [ "$l" = "$v" ] && { echo "live after about $((i*8)) s"; exit 0; }; done; echo "NOT LIVE YET after 4 minutes"
