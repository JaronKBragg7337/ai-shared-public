#!/bin/bash
# look.sh <folder> <day|dusk|night> <spot words...>   phone pictures of the outside into work/<folder>/<time>/
cd /c/Users/lilli/AI-Shared/agents/dello/the-mall-outside; F=$1; T=$2; shift 2
case $T in day) A=2026-12-23T17:00:00Z;; dusk) A=2026-12-22T22:26:00Z;; night) A=2026-12-23T01:30:00Z;; esac
mkdir -p work/$F/$T; (cd build && python oshots.py "$@") > work/shots_$T.json; rm -f build/shots_tmp/k_*.png
ALONE=1 AT=$A MALL=${MALL:-http://127.0.0.1:8791} node build/look2.mjs work/shots_$T.json 2>&1 | head -30; mv build/shots_tmp/k_*.png work/$F/$T/
