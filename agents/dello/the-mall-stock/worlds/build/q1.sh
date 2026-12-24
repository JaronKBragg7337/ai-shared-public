cd /c/Users/lilli/AI-Shared/agents/dello/the-mall-stock/worlds/build; W=C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/wpics
bash ../../slot.sh browser node tree.mjs $W/tree both
bash ../../slot.sh browser node phone.mjs $W/phone first.json
bash ../../slot.sh browser node places.mjs $W/places callisto phobos eight eight.json
node serve.mjs 8990 & SP=$!; sleep 1; cd ../../ships; AT=http://127.0.0.1:8990 WAIT=9000 bash ../slot.sh browser node build/sgrab.mjs "/games/the-cosmos/?dev=1&solo=1&opening=off&tier=low" build/jobs_cabin.mjs; kill $SP
