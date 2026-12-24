#!/bin/bash
# bash slot.sh blender|browser <command...>   Waits for a free place, then runs the command. Two Blender jobs and two browser pages at most on this computer, across ALL helpers.
# Nothing starts before 8:15 AM or while slots/HOLD exists (Dello is testing the mall). A place whose owner is gone is taken back.
S="$(cd "$(dirname "$0")" && pwd)/slots"; K=$1; shift; case $K in blender|browser) ;; *) echo "say blender or browser"; exit 2;; esac
got=""; n=0
while [ -z "$got" ]; do
  if [ $((10#$(date +%H%M))) -ge 815 ] && [ ! -e "$S/HOLD" ]; then
    for i in 1 2; do d="$S/$K$i"
      if mkdir "$d" 2>/dev/null; then echo $$ > "$d/pid"; got=$d; break; fi
      p=$(cat "$d/pid" 2>/dev/null); if [ -n "$p" ] && ! kill -0 "$p" 2>/dev/null; then rm -f "$d/pid"; rmdir "$d" 2>/dev/null; fi
    done; fi
  [ -z "$got" ] && { [ $((n%30)) = 0 ] && echo "waiting for a free $K place $(date +%H:%M)"; n=$((n+1)); sleep 2; }
done
trap 'rm -f "$got/pid"; rmdir "$got" 2>/dev/null' EXIT; "$@"; exit $?
