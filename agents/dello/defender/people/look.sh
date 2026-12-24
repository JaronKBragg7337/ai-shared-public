#!/bin/bash
# bash look.sh out.png W H cols 'JSON'
cd "$(dirname "$0")"; bash ../build/heavy.sh "people: look" node shoot.mjs "$1" "$2" "$3" "$5" "$4"
