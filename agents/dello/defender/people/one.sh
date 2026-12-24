#!/bin/bash
# bash one.sh ids [shots.json-string] [w h cols]: bodies, pictures, then a look
cd "$(dirname "$0")"; bash run.sh "$1" | grep -v "WARN\|HAND\|LIPS\|OWN\|ATLAS" ; python skin.py "$1" | cut -c1-260
