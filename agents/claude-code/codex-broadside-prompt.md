You are building tonight for Heartbeat Observatory (Jaron's company). This is a test Jaron asked for himself, and he is very curious how far you get.

## The test: "the Anything test"
From ONE prompt, make a Napoleonic-era naval broadside in slow motion, with NO existing assets. Every mesh, texture, material and the sky are made by code when the prompt runs. Nothing is downloaded and nothing comes from a library.

A public post today inspired it. Someone's own engine, "Ashen", is written in Python, ModernGL and GLSL, "written by AI for AI". From one prompt and no assets, it rendered a broadside:
- 4.4 million triangles;
- 20,830 pieces of debris and effects;
- 2.17 seconds of world time stretched into 13 seconds by a persistent world clock;
- 379 ms median per 1080p frame on one RTX 3060 laptop GPU.

The engine wrote the assets as code and kept them for later projects. Do not copy anything from it, since we have never seen its code. Make our own, original version.

## Where you work
You are in `C:\Users\lilli\Projects\hb-render-broadside`, a git worktree of our engine hb-render on branch `codex-broadside`. Work ONLY here. Never touch `C:\Users\lilli\Projects\hb-render`, which is the master copy.

Read `README.md` first. hb-render already has:
- its own JSON scene language and a WebGPU/WGSL path tracer (BVH, GGX, dielectrics, DOF, ACES, its own denoiser);
- `tools/clip.mjs`, which renders clips; `clip.timeStart/timeEnd` shorter than the clip duration gives slow motion;
- rigid bodies with fracture (`tools/test-rigid-v7.mjs`);
- particle water with splash droplets;
- `tools/gpu-lock.mjs` (the shared GPU lease; use it for GPU jobs).

Reuse whatever helps. If path tracing is too slow to finish tonight, add a fast raster path for this scene; just say so in the report. Do not use anything in `assets/`, `catalog/` or the HDRIs, because the test is no existing assets. Make a procedural sky.

## Build
1. **Procedural generators:**
   - a ship hull from curves, with planking, decks, gunports and a stern;
   - masts, yards, sails (cloth-like and billowing) and rigging lines;
   - cannons.
   Two ships, one firing a broadside into the other.
2. **An open ocean surface** (summed Gerstner waves, FFT or similar) that moves with the world clock.
3. **The broadside:**
   - muzzle flashes and smoke clouds (volumes or dense particles);
   - cannonballs in flight;
   - the hit: the target hull and rails fracture into thousands of splinters and planks;
   - debris arcing and splashing into the sea;
   - fire.
4. **One persistent world clock.** Everything runs on it, so any slice of world time can be rendered at any speed.
5. **AI-for-AI prompt format.** One small JSON prompt file gives the whole clip in one command, written so an AI can write it in one shot. Document the format.
6. **Keep what you make.** Save each generated piece to a reusable library folder (`generated/` with a manifest) so the next prompt can reuse or vary it.

## Deliverables, in this order
Commit to branch `codex-broadside` after each one, and at least every 30 minutes.
1. `out/broadside/still-01.png`: a first real frame, as early as you can.
2. `out/broadside/broadside.mp4`: 1920x1080, about 10-13 s showing about 2 s of world time (slow motion). If there is time, also `broadside-vertical.mp4` at 1080x1920.
3. `out/broadside/STATS.md` with:
   - triangles;
   - debris and effect pieces;
   - median ms per frame;
   - total time from prompt to finished clip;
   - which GPU.
4. `BROADSIDE.md`:
   - what was made;
   - the one command to run it;
   - the prompt file;
   - an honest "not there yet" list;
   - how this differs from the asset-library way.

## Hard limits
- A timer stops you at about 12:35 AM. Make your final commit by 12:25 AM, even if the clip is not done (a still plus honest notes is fine).
- Never read `.env` files, `~/.secrets`, `keys.env` or any key or token file.
- No downloaded models, textures or HDRIs. No AI image or video generators.
- Do not push, publish or post anything. Do not install global packages. Use the tools hb-render already uses (Node, its browser path, ffmpeg if present).
- The MSI's GPU curfew starts at 2:45 AM (the daily news renders then). Stop before your timer and leave no GPU process running.

## Your final message
A short, plain report:
- what works;
- the stats;
- the file paths;
- what is not there yet.
