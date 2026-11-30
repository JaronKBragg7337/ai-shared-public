# Run one Unreal job for the set sheets while holding UNREAL.lock (copy of characters/inventor/scripts/run_ue.py with its own lock label).
# Usage: python run_ue.py <script.py> [ENV=VAL ...]   Waits while another lock is fresh (<90 min) or any Unreal runs; deletes our lock on exit.
# GPU windows (field-trip brief 11/29): no GPU work 02:38-08:00, everything done by 01:00 -> kill our Unreal at 00:55 / refuse to start 00:55-08:00.
import os, sys, time, subprocess, datetime
LOCK = r"C:\Users\lilli\AI-Shared\projects\heartbeat-tv\pioneer-episode\UNREAL.lock"
UE = r"C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe"
PROJ = r"C:\Users\lilli\Projects\necklace-unreal\NecklaceFilm.uproject"
ME = "set sheets scale shot (Claude subagent, field-trip-series/sets)"
def log(m): print(time.strftime("%H:%M:%S"), m, flush=True)
def running(): return "UnrealEditor.exe" in subprocess.run(["tasklist", "/FI", "IMAGENAME eq UnrealEditor.exe", "/NH"], capture_output=True, text=True).stdout
def blocked(now): return (now.hour == 0 and now.minute >= 55) or (1 <= now.hour < 8)
script = os.path.abspath(sys.argv[1]).replace("\\", "/"); env = dict(os.environ)
for a in sys.argv[2:]: k, v = a.split("=", 1); env[k] = v
if blocked(datetime.datetime.now()): log("GPU window closed - not starting"); sys.exit(2)
while True:
    if os.path.exists(LOCK):
        age = time.time() - os.path.getmtime(LOCK)
        if age < 90 * 60 or running(): log("lock held (%s) - waiting" % open(LOCK).read().strip()[:80]); time.sleep(60); continue
        os.remove(LOCK)
    if running(): log("Unreal running without lock - waiting"); time.sleep(60); continue
    try:
        fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, ("%s since %s pid %d\n" % (ME, datetime.datetime.now().strftime("%Y-%m-%d %H:%M"), os.getpid())).encode()); os.close(fd); break
    except FileExistsError: time.sleep(5)
log("lock taken")
try:
    p = subprocess.Popen([UE, PROJ, "-ExecCmds=py %s" % script, "-nosplash"], env=env); log("Unreal pid %d" % p.pid); T0 = last = time.time()
    while p.poll() is None:
        time.sleep(10)
        if time.time() - last > 300: os.utime(LOCK, None); last = time.time()
        if time.time() - T0 > float(env.get("MAXMIN", "75")) * 60: log("MAXMIN - ending our Unreal"); p.kill(); break
        if blocked(datetime.datetime.now()): log("00:55 stop - ending our Unreal"); p.kill(); break
    log("Unreal exited %s" % p.returncode)
finally:
    try:
        if ME in open(LOCK).read(): os.remove(LOCK); log("lock released")
    except Exception as e: log("release %r" % e)
