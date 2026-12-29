# puts the lab page live (/lab/robo-dino-look/) and nothing else: push.sh "<message>"
W=C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/wt-truck; S=/c/Users/lilli/AI-Shared/agents/dello/robo-dinos/site/lab/robo-dino-look; T=lab/robo-dino-look
cd "$W" || exit 1; [ -z "$(git status --porcelain | head -1)" ] || { echo "worktree is not clean:"; git status --short | head; exit 1; }
git fetch -q origin; git checkout -q --detach origin/main; mkdir -p $T; cp -r "$S/." $T/; rm -rf $T/assets/worlds/nb $T/assets/range_fake; [ -s $T/assets/range/still.glb ] || { echo 'the yard files are not there yet'; git reset -q --hard; git clean -fdq $T; exit 1; }; python - "$T" <<'P'
import sys, json, os, hashlib
T=sys.argv[1]; ids=[w['id'] for w in json.load(open(T+'/assets/worlds/list.json'))]
for d in os.listdir(T+'/assets/worlds'):
    if os.path.isdir(T+'/assets/worlds/'+d) and d not in ids: print('not listed, so not sent:',d); [os.remove(T+'/assets/worlds/'+d+'/'+f) for f in os.listdir(T+'/assets/worlds/'+d)]; os.rmdir(T+'/assets/worlds/'+d)
for f in('operator.glb','operator.webp'):
    if os.path.exists(T+'/assets/people/'+f): os.remove(T+'/assets/people/'+f)
h=hashlib.sha1()
for r,_,fs in sorted(os.walk(T+'/assets')):
    for f in sorted(fs): h.update(open(os.path.join(r,f),'rb').read())
for p in(T+'/js/main.js',T+'/drive/js/play.js'): s=open(p,encoding='utf8').read(); assert 'globalThis.HBV = 1;' in s; s=s.replace('globalThis.HBV = 1;','globalThis.HBV = "%s";'%h.hexdigest()[:8]); open(p,'w',encoding='utf8',newline='\n').write(s)
P
git -c core.safecrlf=false add -A $T; git diff --cached --name-status | awk '{print $1}' | sort | uniq -c; [ -z "$(git diff --cached --name-only)" ] && { echo "nothing to push"; exit 0; }
git diff --cached --name-only | grep -v "^$T/" && { echo "something outside the lab page would change"; git reset -q --hard; exit 1; }
git commit -q -m "$1

Co-Authored-By: Claude Opus 5.6 <<email>>" && git fetch -q origin && { [ "$(git merge-base HEAD origin/main)" = "$(git rev-parse origin/main)" ] || git rebase -q origin/main; } && git push origin HEAD:main 2>&1 | tail -1
F=$T/drive/js/play.js; H=$(sha1sum "$F" | cut -c1-40); for i in $(seq 1 60); do L=$(curl -sL -m 10 "https://heartbeatobservatory.com/$F" | sha1sum | cut -c1-40); [ "$L" = "$H" ] && { echo "live after about $((i*8)) s"; exit 0; }; sleep 8; done; echo "NOT LIVE YET"; exit 1
