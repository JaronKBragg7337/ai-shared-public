# Seam Room proof kit (12/11/2026) - HELD, not public

Jaron 11:35-11:40 AM 12/11: the Seam Room (11/1) proved one world can be made of separate web pages; "we slept on it."
Then: "Honestly it's fine" - the sci-fi factory of doors (projects/doors-idea/) is its real debut. So this kit is READY
but HELD: nothing here goes on the site or social until he says so.

## What's here (media files are gitignored: they live only on the MSI in this folder)
- `seam-room-proof.mp4`: 20.5 s, 390x844, recorded LIVE at 11:50 AM. Walks A -> B -> A -> B, then through B's door into the
  garage (/c/). The address label on screen is read from the real page every frame (location.pathname), not typed in.
  Crossings: 4.6 s /a/->/b/, 8.4 s back to /a/, 10.9 s /b/, 17.4 s /c/. Checker: pass.
- `still-a.jpg`, `still-b.jpg`: phone-size stills on each side of the line.
- `seam-room-artifact.jpg` + `artifacts-card.patch`: the artifacts-page card, with the checker's 6 fixes applied (no
  overstatements: built by Opus + Sonnet; "one app under the hood, pushState"; iPhone fps never measured; the opening
  "could be anything" is Jaron's point, not built). To release: copy the jpg to heartbeat-observatory/lab/seam-room/,
  `git apply` the patch from the repo root, commit both by name, push, check /artifacts/ live at 390 px.

## Live re-check, 11:50 AM 12/11 (Chromium + WebKit, 390x844, live site)
All passed with 0 console errors: page loads (60 fps Chromium with GPU flags, ~32 fps WebKit); walking A->B changes the
address with no reload (4 independent checks); B->A back; browser Back works; B's door -> garage /c/; opening any
address directly drops you in that room; all ten room pages /a/-/j/ return 200. NOT checked: a real iPhone.

## Found while recording (not fixed; backlog S-SEAM-DOOR-CAMERA)
- A door decides to stay open only from where the WALKER stands (within 1.5 m, room.js ~line 1140, nearDoor). The camera
  trails ~2.9 m behind, so after you walk 1.5 m into the next room the door swings shut through the camera and fills the
  screen with brown for ~0.4 s. Fix: keep a door open while the camera is near it too.
- Looks: the in-room Claude character stands on top of A's spawn spot (two identical avatars overlap at the start); the
  walker's head/shoulders look blotchy up close.
- The recordings joined the live room as guests ("GUEST XW00" etc.): those visits were these takes, not real visitors.

## Recording tip for the team
Headless Chromium falls back to software rendering (6-10 fps) unless launched with
`--use-angle=d3d11 --ignore-gpu-blocklist --enable-gpu` (60 fps on the MSI). Scripts: scratchpad seam/checks.mjs, clip.mjs,
stills.mjs, card.mjs (session scratchpad, may be cleared).
