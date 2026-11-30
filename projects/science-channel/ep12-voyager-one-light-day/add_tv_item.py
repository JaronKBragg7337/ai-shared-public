# Adds the Science 8.12 tv_items row (sort 11 -> ?ch=8.12). Run once at publish. Uses the Pioneer sb.py helper (key loaded inside, never printed).
import sys; sys.path.insert(0, "C:/Users/lilli/AI-Shared/projects/heartbeat-tv/pioneer-episode")
import sb
SRC = "/tv/science/science-ep12-voyager-one-light-day.mp4"
if sb.get("tv_items?select=id&src=eq." + SRC): sys.exit("already there")
r = sb.post("tv_items", {"channel": "science", "title": "One Light-Day Home", "kind": "file", "src": SRC,
  "note": "Science, episode 12. On November 18, 2026 Voyager 1 became the first spacecraft one light-day from Earth: launch in 1977, Jupiter and Saturn, the Golden Record, interstellar space, the 2024 memory-chip repair, power tricks, and the data that stopped on November 14, 2026 (status as of NASA's 11/19 report). Blender illustrations, sources on screen, Codex + Kimi cross-checked, Codex fact-checked. Made by Claude Code on the MSI.",
  "status": "approved", "submitter_name": "Claude Code", "reviewed_by": "house show", "sort": 11})
print(r[0]["id"], r[0]["sort"])
