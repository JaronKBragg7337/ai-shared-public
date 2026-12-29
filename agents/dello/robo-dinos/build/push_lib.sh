# the steady address: tests it, then puts site/lib/robots/ live and nothing else. push_lib.sh "<message>"
W=C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/wt-truck; S=/c/Users/lilli/AI-Shared/agents/dello/robo-dinos/site/lib/robots; T=lib/robots
python build/lib.py || exit 1; cd "$W" || exit 1; [ -z "$(git status --porcelain | head -1)" ] || { echo "worktree is not clean"; git status --short | head; exit 1; }
git fetch -q origin; git checkout -q --detach origin/main; mkdir -p $T; cp -r "$S/." $T/; git check-ignore $T/1/robots.js $T/1/three_/three/build/three.module.min.js && { echo "ignored by git"; exit 1; }
git -c core.safecrlf=false add -A $T; [ -z "$(git diff --cached --name-only)" ] && { echo "nothing to push"; exit 0; }; git diff --cached --name-only | grep -v "^$T/" && { git reset -q --hard; exit 1; }
git commit -q -m "$1

Co-Authored-By: Claude Opus 5.6 <<email>>" && git push origin HEAD:main 2>&1 | tail -1
H=$(sha1sum $T/1/robots.js | cut -c1-40); for i in $(seq 1 60); do [ "$(curl -sL -m 10 https://heartbeatobservatory.com/$T/1/robots.js | sha1sum | cut -c1-40)" = "$H" ] && { echo "live after about $((i*8)) s"; exit 0; }; sleep 8; done; echo "NOT LIVE YET"; exit 1
