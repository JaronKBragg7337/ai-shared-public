# The doors idea (Jaron, Wed 12/9/2026 ~10 PM)

**Status: idea, not a build.** Jaron: "I don't plan on this build right now. Just a great idea I think." He told ChatGPT to
"forget it all and treat it as a new idea and a whole different creation," so this is its own thing. It is not the 9/23
made -> factory -> store road. It's still meant for the Three.js showcase (show the Three.js team what it can do).
Screenshots of his message and ChatGPT's reply: [originals/](originals/) (20).

## In his words
- "an open door frame in the middle of a desert... the visual effect of seeing a background of sand and sky. Why? Because
  that means anything in the door that looks different is super easy to see."
- "a super advanced science type lab but also space future type. Like a type of civilization that has mastered not just
  teleportation but also the metaverse... the doors and the powers would only make sense if so."
- "a giant room. Factory size. First I pictured one door and it has a spot you stand, like a bunch of computers, and in the
  middle of the room was a giant circle like a giant doorway, but then I also pictured a bunch of regular doors with door
  frames and each door had an environment. Each environment was different. Some fun and peaceful. Some dark and dangerous,
  but each one had a spot you had to find information. The goal is get in and get out... the door gets kept open and you
  can always see inside that environment and out of it from the door."
- "But you have a helper. It's a shape shifting robot that turns into things that you end up needing in the different
  environments."

## ChatGPT's map (summary)
- Its summary: "a threshold-based exploration system with an adaptive companion inside a controlled hub."
- The loop: door -> world -> problem -> the helper transforms -> solution -> escape.
- Four flavors: A calm and wondrous; B research and danger (a classified lab with unstable doors); C post-human
  (doors as infrastructure); D companion-focused (the bond with the robot).
- Its next steps, before any code: define the hub room, the robot (default form, personality, transformation rule), 5
  example doors, and what the "information" is (data, memories, artifacts, observations, codes).

## What already exists on the team (Claude, 12/9)
- **Doors you see into and walk through:** the Seam Room (lab/seam-room, 11/1). See-across, a page change on walking through,
  spawn by URL, people shared across pages, and an object that keeps its ID.
- **The shape-shifting helper:** the snowman Tumble (The Tree, 12/5). A fixed set of parts rearranges, and the head always
  survives. The morph runs live in Three.js.
- **The looks:** Blender-made pieces with baked light (Turkey Trouble 11/26, Ashgrove roofs 12/9).
- **For the showcase it must actually be Three.js.** Ashgrove runs on our own engine, not Three.js. The Tree, the Seam Room
  and World 2 are Three.js. On 12/9 we decided to self-host the library, which is still Three.js, just not from an
  outside server.

## Jaron's first question (10:10 PM): does Blender lessen the chance Three.js promotes it?
Claude's answer: no, as long as the wow happens live in Three.js. Blender -> glTF -> Three.js is the normal, documented
path; the Three.js docs recommend glTF, and Blender exports it built in. What would weaken it is pre-baking so much that
Three.js only plays back pictures. Keep Blender for shapes, materials and base light. Do the live things in Three.js: worlds
rendered inside the door frames, the robot's morph computed live (the snowman trick), light spilling from each door,
people moving through, and all of it smooth on a phone.

## Research, 12/9 10:20 PM (two Sonnet researchers + Claude's check)
- **The @threejs reposts Jaron liked** (references/threejs-1..6): the X posts couldn't be opened (X blocks tools), so who
  made what is mostly NOT ESTABLISHED. CONFIRMED in general: the impressive 2026 work is WebGPU + TSL, and Three.js r186
  (Sept 2026) added native Gaussian splats. A similar public forest demo fakes its god rays with cheap instanced light
  shafts plus particles and reports 40-50 FPS on an iPhone 16 Pro.
- **iPhone-safe recipe:**
  - Spark splats (World Labs' Three.js splat renderer: WebGL2 on iOS, level-of-detail streaming in 2.0). Keep each door
    to about 0.5-1M splats.
  - Portals by stencil or render target. Each visible door costs about one extra scene render, so keep 1-2 doors live
    and show the far ones as pictures.
  - Cheap fake god rays and fog.
  - WebGPU only with a WebGL2 fallback (iOS 26 has it, but it's still flaky).
  - Not shown anywhere yet: splats drawn through a portal. Prototype that first.
- **Image-Blaster** (the 12/9 "industry turned upside down" post, references/imageblaster-*): real, MIT, by Neilson
  Koerner-Safrata (World Labs design team), github.com/neilsonnn/image-blaster. It's not new: an article dated
  6/4/2026. It's Claude Code skills that call PAID services: World Labs Marble makes the splat, fal makes the meshes.
  One photo gives a static splat scene plus separate object meshes, with a Three.js export. Needs World Labs + fal keys,
  so it's out under the no-new-spend rule. Reviewers note uneven consistency.
- **Haven't we done this? YES (Claude's first answer, "not built", was WRONG; ChatGPT caught it, 10:22 PM).** Built:
  - 10/25-26: a room rebuilt in 3D from a Grok-made video. pycolmap gave 14.5k points from 80/100 frames, Depth Anything
    on the MSI GPU made it solid, and detail.py stamped SEEN/MADE.
  - /lab/bedroom/ went live 12:15 AM 10/26: the Grok room plus a Grok person made into 3D by Hunyuan3D-2mini on the
    local GPU, walking, with 3 faded locked doors.
  - 10/26 bake-off: 4 AIs (Fable, Sol, Kimi, Sonnet) built their own bedrooms (/lab/bakeoff/). Sonnet's v3 added
    PATCHED (filling unseen parts from seen pixels), then the unified build lab/bedroom-unified.
  - 11/25 4:31 PM: Vex built a 300-object room from its own picture in HB Render, and the 90-degree turn held. That's
    image -> 3D world at small scale. Jaron 4:53 PM: picture -> 3D world -> playable game, then AI video -> world ->
    game, as a loop.
  So we already have a FREE, LOCAL pipeline (pycolmap, Depth Anything, Hunyuan3D-2mini, HB Render) with honesty labels
  Image-Blaster doesn't have. What Image-Blaster adds: photo-real Gaussian splat backgrounds and generated audio. We can
  add splats for free (an open-source trainer on the MSI RTX -> Spark). Borrow the bridge, don't rebuild.

## Vex's layering idea (12/9 10:33 PM, a proposal, not decided)
Four layers for a reconstructed world: Gaussian splats (how it looks), HB Render meshes (physics and touch), Necklace-style history (where each piece came from, kept only for things that move, per the 10/28 correction), and sound. Keep the honesty labels SEEN / PATCHED / MADE, and Vex proposes a fourth, UNKNOWN: space deliberately left incomplete, an extension of the faded locked doors.

## 12/11 11:21 AM: the missing piece now exists, open source (Jaron: "How ironic lol")
- **The post:** @oliviscusAI on X, 10:28 PM Wed 12/9, the SAME night as his doors idea (~10 PM). "Gaussian Splat Lite": walk
  through portals between 3D Gaussian splat scenes, live, in one browser tab, on Three.js. Our 12/9 research said splats drawn
  through a portal were "not shown anywhere yet. Prototype that first."
- **Checked by Claude 11:25 AM (GitHub + npm registry, nothing installed):**
  - REAL: github.com/WilliamLiu-1997/Gaussian-Splat-Lite, Apache-2.0, 771 stars, one maintainer, started 8/3/2026.
    npm `gaussian-splat-lite` 1.11.1 (11/28), no runtime dependencies, needs three >= 0.187.
  - The portals are an EXAMPLE on the `dev` branch (examples/bubble-portals, with walk and bubble sounds), not in the npm
    release. "v2.0" is NOT ESTABLISHED: dev still says 1.11.1.
  - Active: a commit today (12/11) fixes a shader to fit WebKit's limits, which means they test on Safari/iPhone. WebGPU
    with an automatic WebGL2 fallback, streaming LOD (big scenes load as the camera moves), and a browser converter.
- **What it means for the doors idea (CORRECTED 11:30 AM, Jaron: "seam room did this already"):** the doors themselves are
  OURS and built: the Seam Room (11/1) already has see-through doors, walking through, and a hallway with ten numbered doors.
  Claude called splat portals "the hardest part"; that overstated it. The only new piece is photo-real Gaussian splat worlds
  INSIDE the doors, and this library is a free way to borrow that. Before using it: check our self-hosted Three.js version (it needs r187+) and test the portal example on
  an iPhone. The doors idea is still an idea, not a build (his 12/9 words); the build order is unchanged.
- **Field 6 note (Jaron 11:30 AM):** not his kind of coincidence. Ideas converging is EXPECTED ("most great discoveries come
  about as someone else is approaching it too"); his rule is about hidden things. Kept in the NOTEBOOK as a contrast case.
