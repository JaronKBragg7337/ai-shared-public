# one Blender at a time: waits for its turn, then runs its lines
cd /c/Users/lilli/AI-Shared/agents/dello/the-mall-stock/streets; while kill -0 51252 2>/dev/null; do sleep 3; done
until mkdir src/lock 2>/dev/null; do sleep 2; done; trap 'rmdir src/lock' EXIT
eval "$1"
