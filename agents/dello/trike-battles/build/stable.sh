#!/bin/bash
# puts the game as it is now where Skydive plays it (port 8805), so work on the next version doesn't throw anybody out. The server there restarts once by itself.
cd /c/Users/lilli/AI-Shared/agents/dello/trike-battles && node build/rules.mjs && mkdir -p stable/build stable/site && cp -r site/. stable/site/ && cp build/serve.mjs build/ws.mjs stable/build/ && cp package.json stable/ && date "+%m-%d %H:%M" > stable/VERSION && echo "stable is now $(cat stable/VERSION)"
