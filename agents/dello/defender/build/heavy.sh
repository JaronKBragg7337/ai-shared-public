#!/bin/bash
# One heavy job at a time on the MSI (it lost power on Dec 23 with three at once). Every Blender run and every 3D browser test goes through this:
#   bash C:/Users/lilli/AI-Shared/agents/dello/defender/build/heavy.sh "who: what" command args...
# First come, first served. A name in heavy.first (one word, like "house") goes ahead once.
B=C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad; L=$B/heavy.lock; Q=$B/heavy.q; mkdir -p "$Q"; W="$1"; shift; n=0; T="$Q/$(date +%s%N)_$$"; echo "$W" > "$T"; trap 'rm -f "$T"' EXIT
first() { local now=$(date +%s) f o best= pri=$(cat "$B/heavy.first" 2>/dev/null); for f in $(ls "$Q" | sort); do o=$(stat -c %Y "$Q/$f" 2>/dev/null) || continue; [ $((now-o)) -gt 25 ] && { rm -f "$Q/$f"; continue; }; [ -z "$best" ] && best=$f; [ -n "$pri" ] && grep -q "^$pri" "$Q/$f" 2>/dev/null && { best=$f; break; }; done; [ "$Q/$best" = "$T" ]; }
until first && mkdir "$L" 2>/dev/null; do n=$((n+1)); # a run that was cut off can leave an empty lock behind (12/25): nobody inside for 20 seconds = open it again
  [ -d "$L" ] && [ ! -e "$L/who" ] && [ $(( $(date +%s) - $(stat -c %Y "$L" 2>/dev/null || date +%s) )) -gt 20 ] && rmdir "$L" 2>/dev/null; touch "$T" 2>/dev/null; [ -s "$T" ] || echo "$W" > "$T"; [ $((n%20)) = 1 ] && echo "waiting for: $(cat "$L/who" 2>/dev/null) ($(ls "$Q" | wc -l) in line)"; [ $n -gt 260 ] && { echo "STILL BUSY after 13 minutes, try again"; exit 75; }; sleep 3; done
P=$(cat "$B/heavy.first" 2>/dev/null); [ -n "$P" ] && case "$W" in $P*) c=$(cat "$B/heavy.times" 2>/dev/null || echo 1); c=$((c-1)); if [ $c -le 0 ]; then rm -f "$B/heavy.first" "$B/heavy.times"; else echo $c > "$B/heavy.times"; fi;; esac
rm -f "$T"; echo "$W since $(date +%H:%M:%S)" > "$L/who"; trap 'rm -f "$L/who" "$T"; rmdir "$L" 2>/dev/null' EXIT; sleep 1; "$@"; r=$?; sleep 2; exit $r
