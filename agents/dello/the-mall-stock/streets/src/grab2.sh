# serves the site folder (reading only) on a port of its own, takes the four houses out, stops its own server by its ID
export MSYS_NO_PATHCONV=1; cd /c/Users/lilli/AI-Shared/agents/dello/the-mall-stock/streets
python -m http.server 8931 --bind 127.0.0.1 --directory C:/Users/lilli/Projects/heartbeat-observatory > /dev/null 2>&1 & SV=$!
trap 'kill $SV' EXIT; sleep 2; TOWN=1 WAIT=14000 AT=http://127.0.0.1:8931 node build/s_grab.mjs many /world3/town/ src/ash2.json
