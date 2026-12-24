# Build brief template: dissect first (Jaron 12/10/2026)

Use this for any build that starts from one of Jaron's ideas or one of his older projects. Fill in the "take, leave,
analogy" block BEFORE writing the job.

## The rule, in his words
> "There's layers in each system and each layer has pieces in it... figure out what to extract from that to carry forward
> and what to dismiss... I'd only take about what really worked and what mattered and principal focused."
> "Some things only need pieces of it with a new thing. Not the whole thing because then that whole thing may carry so much
> weight it adds fog to what something can become so really it's adding the spicy things."
> "The team... they still take the whole ideas and they don't dissect the same way I dissected... the necklace and it story
> got carried over too much. There was just small principles that I think could've been useful. I'm more of used as an
> analogy rather than let's use this whole thing."

**Short form:** take the spicy piece (the unique, rarely seen thing that could solve something else because of how it
works). Leave the rest behind. A past story, book, or project is an analogy, not the core.

## Step 1: which layer do you actually need? (ChatGPT's table, 12/10)
| Layer | What you'd be taking |
|---|---|
| Identity | what the thing is (its name, its story) |
| Appearance | how it looks |
| Behavior | what it does |
| Mechanism | how it does it |
| Principle | why the mechanism works |
| Relationship | how its parts interact |
| Possibility | what else the mechanism could enable |

Usually you need ONE row, often Principle or Relationship. If you're taking Identity (the name, the story), say why.

## Step 2: fill this in (it goes at the top of the brief)
```
Borrowing from: <which idea or project>
TAKE (the spicy piece, one line): ...
LEAVE BEHIND (the weight): name / story / whole structure / ...
ANALOGY ONLY (used to explain, not built): ...
Rejected: <what we chose not to carry, and why>   <- World 3's DECISIONS.md style
Look-alikes tried (things from anywhere that could fill the same slot, "just to know what's possible"): ...
```

## Step 3: when you're done, check
- Is the new thing named for what IT does, not for where the idea came from?
- Could you delete the borrowed story from the docs and still explain the build in one line?
- Does the borrowed piece limit what the new thing could become later ("overshine so much that advancing later would be hard")?
- Don't overcorrect. A piece that came from another project and earns its keep in the new place stays. Judge each piece
  on its merits where it now lives.

## Named examples (12/10 audit, workflow wf_9a6d5583)
- **Wrong way:** HB Render. The 10/26 bake-off brief listed the Necklace as "the core - read first". The engine got the
  Necklace name in about 15 places, a "life story" for every 1 mm water particle, a tap-a-drop page, and per-particle rows
  plus a family tree for every water blob. Those rows are about half of each history file and caused the v6 crash.
  - **The spicy piece it needed:** things that move keep a log of what happened to them and why, so a problem can be
    measured instead of guessed. That log found the 8 ms soak bug.
- **Right way:** World 3 (Ashgrove) took one bond number from Livi and wrote down what it rejected.

## Any brief for something 3D or realistic (added 12/12/2026 after GRIDSHIFT; split into TEST vs PRODUCT at 7:00 AM, P-0222)
- **First decide: is this a TEST or a PRODUCT?** Jaron 12/12 7:00 AM: for a TEST, leaving the dev talk out can be the right
  call, to learn "what point does AI not need [dev talk] and what point do they do it naturally" (like the city build on
  the AI Tests page). For a PRODUCT meant to be shown to others, everything below is required. Record which it is, and
  the exact wording, as test conditions: the words play a part in the result.
- For PRODUCT briefs (and for a test's second, coached run):
- **Paste the fidelity block from decisions/3D-STANDARDS.md word for word** (the "dev talk" file), plus its lines on CC0
  textures and "primitives are placeholders and must be labelled". This is Jaron's standing instruction for every 3D build,
  so it goes in even a "clean" fresh-build test brief.
- **Say outright that free real-world assets are allowed and expected:** CC0 textures, models and skies saved into the build
  folder (Poly Haven, ambientCG, Kenney only for props that are meant to look like toys).
- **Make looks the first thing judged, not one item of six.** Jaron 12/12: "looks are the biggest thing for me. I'll take all
  the damn bugs cause they can be fixed but looks?... I'll trash a whole game." A game's look can't be patched in later: it
  has to be right across the whole game from the start.
- Why: GRIDSHIFT (GPT-6.3 Astra, 12/11) was built from a brief that left this file out and said assets had to be "made in
  code or written as files in this folder". It came back all cones, boxes and flat colors; Jaron saw "a soft cream Roblox
  look" and it was taken off the site.

## The master build prompt (v1, 12/12/2026 7:55 AM, written by Fable 5.2 + GPT-6.3 Astra from the September dev talk)
- For PRODUCT builds: start from projects/strategy/master-build-prompt/MASTER-PROMPT.md and put the game, in Jaron's words,
  into the single {{THE GAME}} slot. It carries the ‼️ block, the looks-first judging, the fallback, and the plan-keeping rules.
- For TESTS: decide on purpose whether to use it (P-0222) and record the choice.

## Name the look in craft words (Claude, 12/23/2026, from a post Jaron flagged)
A vague "make it look good" gets the model's plain default. Naming the layers gets them built. In every looks brief, say what you want for each:
- **Materials:** what surfaces are made of and how they wear (procedural sand, wood grain, worn paint, wet stone).
- **Light:** sun angle, haze/fog, shadows, glow, time of day.
- **Motion and physics:** cloth, hair, dust, water, crowds, how things settle.
- **Camera:** framing, lens feel, slow push-ins, follow shots.
Match the target: a rendered video (TV episodes, films) can use the real thing (volumetric light, cloth simulation). A live phone/browser world must FAKE the expensive ones (baked light, fog cards, simple cloth sway) and still hold 60 fps on an iPhone.
