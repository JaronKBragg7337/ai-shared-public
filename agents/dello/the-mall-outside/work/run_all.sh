cd /c/Users/lilli/AI-Shared/agents/dello/the-mall-outside
for t in day dusk night; do bash work/look.sh final $t; done; rm -f build/shots_tmp/k_*
ALONE=1 AT=2026-12-23T17:00:00Z MALL=http://127.0.0.1:8791 node build/look2.mjs work/smallall.json; mv build/shots_tmp/k_*.png work/final/day/; echo SHOTS DONE
