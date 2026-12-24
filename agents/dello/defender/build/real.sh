# real.sh <query> <seconds> <every> <tag>  : watch at normal speed, then one contact sheet out/<tag>.jpg
cd "$(dirname "$0")/.."; rm -f out/$4[0-9]*.png; timeout $(($2+40)) node build/play.mjs chromium "$1" ${H:-http://127.0.0.1:8798} $2 $3 $4 2>&1 | cut -c1-220 | tail -40
