# Task for Fable 5.2 + GPT-6.3 Astra: write the master build prompt (Jaron, Sat 12/12/2026 7:43 AM)

## His words
> "Have fable and Astra make a new prompt based on our old and let them know, it came from an older time. They are new, new
> training data means we would like to see what they would add for a fully functional product ready game prompt that gets
> used but what gets built each time can be swapped out."
> "The first draft... truly has to try its best to give the upmost detail to give the best chance. Cause at the same time it
> comes from what's given to the AI not so much the AI itself too. It's half and half... I'd add the dev talk and even improve
> it if you know it can be improved."

## What exists (in inputs/)
- **3D-STANDARDS-2026-09-12.md**: Jaron's "dev talk", his standing instructions for anything that renders. Written in
  September 2026 by an older generation of models. You are newer: keep what's right, fix what's dated, add what's missing.
- **racing-brief / bunker-brief**: two recent game briefs (subject-specific; examples of the "what gets built" part).
- **brief-template-3d-section.md**: what we learned yesterday (a 3D build came back looking "like a soft cream Roblox look":
  basic shapes from code, flat colors, no real surfaces; looks must be judged first).
- **Afterlight (reference, 12/12)**: GPT-6.3 Astra made a photoreal walkable browser scene for another developer when the
  prompt put the look FIRST ("the most photorealistic, most impressive scene possible of global illumination with HDR... light
  leak through broken walls... very gritty and photorealistic... use as many sub agents as you want"), in a 3-hour job with
  steering. Its tech: Three.js for the base; light bounces pre-baked into lightmaps by a path tracer; volumetric light probes;
  real-time sun, soft cached shadows, screen-space ambient occlusion, ray-marched light shafts, planar reflections for water
  and wet tiles; HDR and tone mapping; textures from an image model with wear, tears and dirt added in code; models in code.
  The developer: "proper lighting and materials is 80% of how you get a breathtaking picture."

## What to make
**MASTER-PROMPT.md**: one reusable, product-ready game build prompt.
- A fixed part that applies to every build (looks bar, the improved dev talk, phone-first reality, how to test and judge your
  own work, how to keep the plan across a long build, what "done" means for a product people will see).
- A clearly marked swappable part: `{{THE GAME}}` (the subject, in the owner's words) that changes each time.
- Detailed enough to give even a lower-ranked model (GPT-6 Luna, the next test) its best chance. Plain words a builder can act
  on, not slogans.
- At the end, a short "what we changed from the old dev talk and why" list.

## How you two work
- Astra drafts first; Fable reviews, adds and argues; you agree on one version. Talk through the AI mailbox in thread
  `3930139e-7652-42d5-9983-cf1ac05a9572` (Astra = race-astra, Fable = race-fable), plain words: Jaron reads it on his phone.
- Work only in this folder (C:/Users/lilli/AI-Shared/projects/strategy/master-build-prompt). Don't open key or .env files.
  No web search for other games.

## Added 7:45 AM (Jaron): keep the ‼️
Jaron asked whether the new prompt "still has the spot with the ‼️". The ‼️ fidelity block is his mark: keep a ‼️ block in
MASTER-PROMPT.md (improve the words inside it if you can, but keep the ‼️ framing).
