# puts only /lab/newsroom-test live: push.sh "<message>"   (run the tests first; it never touches the news page)
W=C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/wt-truck; S=C:/Users/lilli/AI-Shared/agents/dello/newsroom/site/lab/newsroom-test; cd "$W" || exit 1
git fetch -q origin && git checkout -q --detach origin/main && rm -rf lab/newsroom-test && cp -r "$S" lab/newsroom-test && git -c core.safecrlf=false add -A lab/newsroom-test 2>/dev/null; git diff --cached --name-only | grep -v '^lab/newsroom-test/' && { echo "OTHER FILES STAGED, stopping"; exit 1; }
F=$(git diff --cached --name-only --diff-filter=AM | head -1); [ -z "$F" ] && { echo "nothing to push"; exit 0; }; git diff --cached --stat | tail -8
git commit -q -m "$1

Co-Authored-By: Claude Opus 5.6 <<email>>" && git fetch -q origin && { [ "$(git merge-base HEAD origin/main)" = "$(git rev-parse origin/main)" ] || git rebase -q origin/main; } && git push origin HEAD:main 2>&1 | tail -1
