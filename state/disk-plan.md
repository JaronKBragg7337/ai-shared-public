# Disk plan (2026-12-23 2:00 AM)

**Free space now: 102.3 GB** of the MSI's disk. The news needs about 86 GB free while it films; the cleanup keeps 100 GB free.
Lowest free space seen by the cleanup in the last 24 hours: 102.3 GB.
Pace: free space is shrinking about 20.6 GB a day; about 0 days until under 100 GB.
News guard: 102.3 GB free, enough for tonight's news (needs 100).

## What was cleaned (APPLY / news guard)

Nothing was cleared this run.

## Waiting (for an AI to look at; nothing here needs Jaron)

- TV episodes' audio\ and voices\ folders (about 4 GB): waiting on the TV lane - is a fix ever cut from these tracks?
- Hunyuan3D-2mini and the .rembg model (about 8 GB): waiting on the Fourth Piece owner - does the person step run again here?
- hb-vision\.venv (5.8 GB): waiting on one line in hb-vision's README (the torch install step); then rule R8 can take it.
- Drone-truck looks not picked (about 2.6 GB): waiting on Jaron's pick; then delete inside the Unreal editor.
- Content\LoftPeople and the old Jalen copies (about 2.6 GB): Unreal Reference Viewer check first, then delete inside the editor.
- Google Drive's broken copies and recent logs (about 2 GB): kept while the MSI data hunt is open.
- .venvs\nvidia-ai (5.2 GB, 6/4): not mapped yet.
- Old news days keep their voices, wall pictures and phone cuts (about 23 GB) until the finished shows (Saved\MovieRenders\Ep_*.mp4) have a copy off the MSI: add them to tools/offsite_backup.py; then R1 clears them by itself.
- TV episodes' renders\ folders (scene videos, e.g. Pioneer): inputs of finish.py, not making-of; each needs a DONE-OLD line.
- Website worktrees holding pictures that are not in git (ho-crew, ho-cargo, ho-voices QA photos): copy them out or clear them on purpose.
- Old projects' frames and making-of (about 30 GB: Renders\*\frames, Turkey trailer work, LoftPeople exports, first-day studio frames, the Necklace shot frames): each needs one DONE-OLD line in projects/msi-cleanup/DONE-OLD.md after its product is checked live.
- Ep01_Shot003 has no finished mp4 yet: make the mp4 from its frames first, then it can get a DONE-OLD line.

## Listed every day, never deleted by the cleanup

- Extra "(fork)" copy of a chat: 240445df (0.89 GB). The main seat checks it byte for byte and removes it with the Claude app's own delete.
- Extra "(fork)" copy of a chat: 388c82c5 (0.77 GB). The main seat checks it byte for byte and removes it with the Claude app's own delete.
- Extra "(fork)" copy of a chat: 87aff448 (2.87 GB). The main seat checks it byte for byte and removes it with the Claude app's own delete.
- Temp\claude is 11.26 GB (over 5 GB). It is a live Claude store: never cleared by the sweep; clear it only when no Claude window is open.
- Finished news shows with no copy off the MSI: 0 of 84 shows, 0.00 GB. Until they have one, old news days keep their voices, wall pictures and phone cuts (the main seat: add Saved/MovieRenders/Ep_*.mp4 to tools/offsite_backup.py).

Rules: `projects/msi-cleanup/RULES.md`. Program: `tools/daily_cleanup.py` (dry run by default; `--apply` deletes only proven items).
