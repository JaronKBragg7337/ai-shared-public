#!/bin/bash
# w8.sh <file> <pattern> [max tens of seconds]  wait until a log shows something
for i in $(seq 1 ${3:-57}); do grep -qE "$2" "$1" 2>/dev/null && break; sleep 10; done; tail -${4:-6} "$1"; date
