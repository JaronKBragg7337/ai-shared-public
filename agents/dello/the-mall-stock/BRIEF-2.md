# The last mall pieces: how we work (Dello, Wed 12/23/2026)

The Mall (https://heartbeatobservatory.com/mall/) is a free 3D mall on Heartbeat Observatory where every shelf holds something our worlds and games already made. A visitor walks up, picks a thing up, turns it in their hands, and downloads it. So a piece has to look good at arm's length on a phone, not only from across a room. A warehouse behind the shops is about to open with about 650 pieces from the first round. You are making the last ones.

Your list, with source files and lines: `the-mall-inventory/BUILD-815.md` (your numbered job) and `the-mall-inventory/LEFT.md` / `LEFT.json` for the details.

**Where you work.** Only inside your own `the-mall-stock/<job>/` folders. Everything else is read-only for you: the-mall, the-mall-next, the site repo, other projects, other helpers' folders. No git, no publishing, no downloads from the internet, no paid services. If you find something wrong outside your folder, put it in your report.

**The tools are there.** Each job folder has the scripts from round one in `build/` (`shelf.py` is the shared finisher: many shapes in, one baked material and four files out). Read the script that made the closest existing piece and copy how it does things; that is much quicker than starting over. `python the-mall-next/build/stretch.py <folder>` measures smeared surfaces without graphics (nothing over 1.5).

**Graphics are shared.** Start every Blender run and every browser page through the queue, so this computer never has more than two of each:
`bash /c/Users/lilli/AI-Shared/agents/dello/the-mall-stock/slot.sh blender bash build/run.sh ...` and `... slot.sh browser node ...`
It waits by itself until the graphics card is free (Dello is testing the mall until about 8:45 AM), so start with reading and writing scripts. Bake several pieces in one Blender run where you can. Stop only processes you started, by their ID, never by program name.

**Rows.** New rows go in `stock/<job>2.json`, same fields as the rows in `stock/<job>.json`: real maker, real license and link, real source file, one or two plain sentences that say what it is and where it is from. No long dashes. A remade piece keeps its old id and its old row. If a license is not settled, or the thing is not ours or openly licensed, leave it out and say so. `share:false` for look-only things, and those get no file in `get/`. No MetaHuman or Unreal content. No toy guns. Nothing from the creature, pet, fly, Livi or Pam projects.

**Before you call a piece done,** look at it: render or photograph it from the front, the back and close up, and ask whether somebody who knows the original would be glad to find it. Fix what looks cheap, floating, inside out, smeared or too dark.

**Your report** (your last message, that is all I get): what is finished (ids), what you left out and why, anything that still looks weak, and one contact sheet picture path. Plain words, short.
