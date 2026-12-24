cd "$(dirname "$0")/.."; H=${H:-http://127.0.0.1:8798}
for q in "$@"; do echo "== $q"; timeout 100 node build/play.mjs chromium "$q" $H 80 | grep -vE "^choose|^  ->|^many" | cut -c1-600 | tail -${T:-22}; done
