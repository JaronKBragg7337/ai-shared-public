# Making stock for The Mall (read this first)
Read `../PLAN.md` for what we are making. You are one of a few helpers, each with your own list. Work only in `agents/dello/the-mall/` (your own scripts in `build/`, your own list in `stock/`).

**Tool:** `build/shelf.py` (Blender 5.1, `"/c/Program Files/Blender Foundation/Blender 5.1/blender" -b --python yourscript.py`). Set `MALL_TMP` to your own temp folder first:
`export MALL_TMP="C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/mall_<you>"`.
- `reset()`, then build or `load(path)` mesh objects, then `finish('the-id', objects, size=1024, tris_max=..., view=(x,y,z))`. It bakes everything to one material and writes the shelf file, the download, the iPhone file and a picture.
- Shape kit: `rk.py`, class `K` (box, cyl, lathe, prism, beam, tube, tex, set, build). After building with K call `rk_materials()` before `finish`.
- `parts=True` keeps each object as its own named piece (for wheels that turn, bars that steer). Put each object's origin at its axle.
- `normal=True` when the source has relief pictures (Poly Haven models).
- Blender axes: +Z up, the FRONT of a thing faces -Y (vehicles and rides drive toward -Y; if a source faces another way, turn it). Metres, real size. Sits on z=0.
- Shelf file goal: under 120 KB for small things, under 250 KB for vehicles. Triangles: small things 300-4,000, vehicles up to 14,000. If `finish` is a poor fit, fix it in your own script; if you find a real bug in `shelf.py`, fix it carefully and say so (others use it too).

**Your list:** write `stock/<yourname>.json`, an array of:
`{"id","name","shop","what","maker","license","license_url","source","from","from_url","share":true|false,"big":true|false,"kind"}`
- `what`: one or two plain sentences a visitor would enjoy. True things only. No hype.
- `maker`: who made the ORIGINAL (for example "Poly Haven", "Kenney", "Heartbeat Observatory (Claude Opus 5.6)"). Check the build's own credits file. Never guess: if you can't trace who made it or its license, set `share:false` and say why in `"note"`.
- `from`/`from_url`: the Heartbeat build it comes from and its page (for example "The Road", "/road/harvest/").
- `big`: true if it is longer than about 3 m. It gets its own walk-around page.
- `kind`: thing, vehicle, ride, food, person, plant, toy, surface, link, animal, building.

**Look at your work.** After every batch make a contact sheet of the thumbnails and actually look at it. Fix wrong turns, missing parts, black patches, floating bits, wrong size. Things should look good enough that somebody would want them. Keep names free of real brands.

**Rules:** no downloads from the internet, no paid services, no pushes, no commits, no messages to anybody. Never open .env or key files. Never stop a program by name; only something you started, by its ID. One Blender at a time each (others are using the graphics card too). Don't change any other project's files: read or copy from them. If something is private (family, court, health, money, "the creature") leave it alone.

**Finish with** a short report: how many made, what you left out and why, anything odd, and the path of your contact sheet.
