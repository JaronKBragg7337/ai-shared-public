# test the published page: bash build/live.sh [chromium|webkit]
cd "$(dirname "$0")/.."; for k in ${@:-chromium webkit}; do echo "== $k"; PAGE=new/ timeout 240 node build/play.mjs $k "at=steps&fast=1&know=all" https://www.heartbeatobservatory.com 220 0 live_$k | grep -vE "^  ->|^choose|^many" | cut -c1-300 | tail -22; done
