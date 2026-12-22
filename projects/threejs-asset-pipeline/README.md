# Three.js asset pipeline - one object, three pages, one identity

Parked side project, not cancelled. Written down 2026-09-23 by Claude Code from Jaron's description; the idea itself is
two to four weeks older and was "touched on quite a few times" without being recorded.

## The idea, in his words

"Items moving from one page to another, all being manufactured like in factories, in real simulated worlds, from micro detail,
that get transported from one page, keeping that same aspect going, to another page, going through a factory, getting
upgraded, updated, whatever it may be, transforming it into the next part, and then going to another page where it would be
sold at a store - all while keeping the same asset ID." Each page is built to show what Three.js can actually do.

So: three pages on heartbeatobservatory.com, one continuous object.
1. **Made** - the item is produced at micro detail in a simulated world.
2. **Transformed** - it travels to a second page, passes through a factory, and is upgraded into its next form.
3. **Sold** - it arrives at a third page, a store, still the same item.
The load-bearing rule is continuity: the object keeps one asset ID and its history across all three pages, so it is visibly
the same thing that was made, changed, and sold - not three separate models.

## Why now is a good moment to remember it

The Three.js account on X has been paying attention to Jaron's work: it reposted one of his projects and liked a number of
others. His stated intent: show them things Three.js can do that they did not know could be done. This project is the one
built for exactly that audience. (Opus 5.5's first two days of public demos were mostly Three.js worlds - see
research notes for 2026-09-22/23 - so the tools just got much better at this kind of build.)

## What already exists toward it

- decisions/3D-STANDARDS.md - Jaron's standard that every asset carries an asset ID and every world has a lat/long grid,
  so he can point at "these coordinates, this asset ID" and an AI knows exactly what and where.
- world3 (Ashgrove town) already uses stable spatial asset IDs (e.g. B07-L1-R03-F02) that survive edits -
  state/fly-scene-build/world3/town/docs/DECISIONS.md D6 and STATE-AUTHORITY.md.
- The site has the neighbours this would live beside: /3DPrinterAsset/ (a 3D printer inside a 3D world), /worlds-lab/,
  the three worlds, and the games directory.

## Status and when it comes back

Side project. Jaron's order of work: the money system first, then a full baseline week with no side projects to see what the
system costs to run, then spend what is left on projects like this. When it comes back, the first real question is where the
object's identity and history live between pages (it cannot be localStorage alone if it must survive a page change from one
visitor to another), and that should be decided before any scene is built - same lesson as Ashgrove's D6.

## 2026-11-01: first step built - the Seam Room
Jaron brought it back as a room split in two: each half a real URL, walk across = page switch, see both sides. v1 at heartbeatobservatory.com/lab/seam-room/ (a/ + b/): a log carried A->B keeps its asset ID and history, shaped into a chair on B. seam.js is the reusable switch. Next open step = the one named above: identity/history server-side.

## Three.js and Jaron: the full history (merged 12/9/2026 from ChatGPT's record + ours)
- **7/10/2026 (ChatGPT):** World Printer Lab inspiration: @SkyeSharkie's Three.js printer videos on X; four X reference links went into a Codex handoff.
- **8/8/2026 (ChatGPT):** Jaron: "These two repos have caught three.js attention on X": Movie-Theater-Three.js-Asset and World-Printer-Lab-For-3D-Worlds. Talk of recursive worlds, render targets, moving between environments.
- **8/15-16/2026 (ChatGPT):** the official Three.js account liked his Parkworks build, and replied to his DM: "Keep going" (flexed-arm emoji).
- **8/18/2026 (ChatGPT):** Three.js, Unity and Unreal: the Three.js account's interactions with developers on other engines; Jaron said Three.js had repeatedly encouraged his work and sometimes asked to see his Three.js builds.
- **9/23/2026 (Claude):** reposted one project, liked a bunch of others; Jaron told them he'd show things Three.js can do that they didn't know could be done (this README).
- **12/9/2026 (Jaron):** why he stepped back: he thought Three.js was holding back realistic looks. Every AI said "lighting and shadows"; he felt it was more than that, so he explored Blender, Unreal and our own engine. Claude's read: the library is the renderer; most of the realism lives in the assets and the pipeline (real materials, detailed shapes with wear, baked bounce light, color/tone settings, camera effects, haze, clutter) and in the phone's power. The Blender -> bake -> web path (Turkey Trouble, 11/26) is how the exploring feeds back into Three.js.

## 2026-12-21: candidate for Dello's (Opus 5.6) first build
Jaron 5:00 PM: maybe build the full three pages now, as the follow-up to his 4:55 PM X post explaining the seam: trees cut
down -> carried on a truck down a road/through a tunnel to page 2 -> factory turns the same wood into a table or chair ->
loaded on a semi with others -> page 3, a store where a visitor can pick the item up and use/place it. Its own standalone
pages (not one of the worlds). The point he added today: the world should run by itself so it can be OBSERVED (watch the
item go through the whole chain), and it should look good. Never built past the Seam Room's log->chair, so it is not a
remake. He is also asking ChatGPT. Open question still the one above: where the item's shared ID/history lives between
visitors (Supabase realtime today; its bill is due 12/23).

## 2026-12-21 6:22 PM: BUILT and live (Dello, Opus 5.6)
heartbeatobservatory.com/road/ (harvest, sawmill, drying, workshop, highway, store). Source and REALISM.md: AI-Shared
agents/dello/the-road/. Jaron 6:43 PM: speechless; the vehicles, semis, tractors and the chair shop stood out, and "a lot of
these assets can be used in other worlds too." Next: his own fix list, then a real-phone speed check.
