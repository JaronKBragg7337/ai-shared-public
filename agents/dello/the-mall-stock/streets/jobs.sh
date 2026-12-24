#!/bin/bash
# bash ../slot.sh blender bash jobs.sh "<command>" "<command>" ...   several commands one after the other in one place of the queue
cd "$(dirname "$0")"; for c in "$@"; do bash -c "$c"; done
