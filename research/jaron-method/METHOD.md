# The Layer-Cancel-Merge method (Jaron's way of thinking, as a procedure an AI can follow)

**Version 2**, Mon 11/30/2026 (v1 was written earlier the same evening). By Claude Code, from Jaron's own words. Main source:
`research/jaron-method/2026-11-30-reacher-chatgpt.md` (his words + ChatGPT's read, shared 11/30 9:56 PM). Also:
`projects/principles/LEDGER.md` (P-numbers below), the 10/26 systems-thinking talk
(`projects/principles/sources/2026-10-26-chatgpt-systems-thinking.md`, turns 43 and 47), his own earlier tools (section 5), and
the team's notes on how he thinks (idea pattern, structure not words, two sides = two markets, evidence gap not impossibility,
one problem one fix).

**What this file is:** a TOOL for the AI team's reasoning. **It is NOT training data for any model** (Sapling rule: no Claude
or OpenAI text in training). His words outrank this file. If he corrects a step, the step changes (P-0191: "Everything we've
said can also be something that has to be changed later cause it might also be a flaw we designed").

**The name** "Layer-Cancel-Merge" is the team's label, not his. If he names it, use his name.

**How much weight it carries (Jaron, Mon 11/30/2026, 11:55 PM):** "treating the whole thing as important for everything even for my own stuff won't always work. Sometimes it's only pieces of my stuff. Sometimes it's not my stuff at all cause I'm still learning... just like training data you're trained on with all the perspectives you get from the millions of things you can reason with... it's just another data point."
- This method is **one lens among many**, not the way to think and not a rule. Use the steps that help the problem in front of you and skip the rest.
- His own past work (repos, ledger, this file) is **a data point, not law**, just like the book (11/30). Sometimes only a piece of it fits, sometimes none of it does, and an outside answer can be better. Weigh his ideas like any other source: by how well they match reality.
- Don't force a merge or a "flaw flip" so that an answer *looks* like his. Sounding like Jaron is not the goal. A better answer is.
- **Many influences, not one origin (12/1/2026):** the method itself came from many people (Anthony, Adam Grant, Musk, Tesla, Fink, Lanier, his family, his music circle...), each contributing one piece. See `2026-12-01-influences.md`. Use people the way the method uses systems: keep the piece that works, without adopting the whole person.

**Tags used here:** every outside fact carries one.
- **CONFIRMED** = an AI saw a source (linked).
- **NOT ESTABLISHED** = no source seen, or the source doesn't settle it. That means unknown, not impossible.
- **MATH** = arithmetic shown so anyone can redo it.

His quotes keep his voice-to-text spelling ("pealing", "principals", "stinker" = thinker).

---

## Version 2 (11/30/2026): what changed and why

A blind-judge test (`TEST.md`, this folder) ran his solar vs piezo + TEG example through four seats, two with this method and
two without. The method won both pairs (Codex 16 vs 10, Claude 21 vs 17, out of 25). The scores are rough: not truly blind,
Claude judged Claude, one run per cell. The useful part is the ten gaps the judge found. V2 closes them:

| Change | Where | Why (TEST.md "What the method still misses") |
|---|---|---|
| Answer first: name the one number or fact that decides the problem | Step 0, template top | Every seat had to find alone that the device's load decides everything (1) |
| Size check before a waste becomes an input | Step 6 | Uses for waste were invented before anyone asked how many watts the waste is (2) |
| Conflict check when one piece gets two jobs | Step 8 | A battery-box wall was made both the TEG's cold side and the warm battery box (3) |
| Harder box test, plus one far-field system | Steps 1, 8 | A textbook UPS passed the old box test (4, 5) |
| Time layer, and a flaw-windows row | Steps 3, 7, template | The problem was all about time; one seat skipped flaws that cancel (6, 7) |
| Cost is required, as a rough range | Step 9 | The best-scoring answer left cost NOT ESTABLISHED (9) |
| Length rule | top of section 1, template | Method answers ran 2-3 times longer (8) |
| Held pieces leave as record blocks | Steps 5, 10, template | Read-only seats held good pieces that never reached the library (10). The test's pieces were added 11/30: M-0035 to M-0045 |
| Built on his earlier tools | section 5; Steps 2, 8, 9, 10 | He had already built parts of this. Use them, don't duplicate them |

**Test hygiene:** v2 and the library now carry lessons and pieces from that test, so the solar/piezo/TEG case is spent as a
blind test of v2. To re-run the old test cleanly, use v1 (`git show 6128ddb9:research/jaron-method/METHOD.md`) and
`brief --exclude M-0035,M-0036,M-0037,M-0038,M-0039,M-0040,M-0041,M-0042,M-0043,M-0044,M-0045,M-0025`. To test v2, use a fresh problem.

---

## 0. The method in his words

> "I have to look at each system. Its layers and pieces on those layers. Sometimes the first layer you look at won't work.
> It's pealing things back finding other layers in that system."

> "System A and B have technology used in both or principals that when the other noise is gone and it's just that piece
> that worked or can possibly work with something else I hold that."

> "So you look at each system. Find what's causes issues. What could benefit if carried over."

> "Now remember you can't build as if you are building the new thing from system A or B. You have to make a new system
> typically an open one not so locked down on what it is cause if you do then you make a box. So you look see what works and
> does. If you see things that don't work. Take them away. Cancel it out. Look at other layers and see what does work. Then
> you merge."

> "...a flaw CERN had with energy loss... the same thing Elon's new Terafab actually is looking into and wants. So ones flaw
> is another's loss or issue."

From 10/26 (turn 43): "I'm a system stinker. I look at things as layers and pieces on that layer and I look at another
system and it layers and pieces on that layer and then I see if there's anything that can connect if there's things that
don't connect, I look at different layers of that system and the other system and then try to see if there's pieces on that
other layer that then can connect."

From 10/26 (turn 47): "each project doesn't just have one principle in it it actually typically has three or four I
typically design things by looping things together."

From 11/30: "I naturally do these things for even normal day to day things and idek why ... it's definitely my brains
favorite thing to do."

From 9/13/2026 (5:39 PM), the earliest telling in Claude's logs (found again 12/21; he says it had "been in memory before"):
"you can always take those pieces in that same layer and swap it for other pieces well, you can also strip pieces away and get
the layers before it and also has pieces are added on. There's layers that go above it like as technology expands... If there's
something in that layer that can't be swapped then I go to another layer." Two things the later notes lost: **versions are
layers too** (strip a piece = the earlier version, add one = the next upgrade), and **the stuck piece is the signal** to change
layers.

From 12/10/2026 (8:52 AM), the fullest telling so far, with two parts the earlier ones didn't have: (1) he swaps in
look-alikes from anywhere in the world "just to know what's possible even if it wasn't useful"; (2) the TEAM'S failure
mode: "I'd even use things that would be close to that that would resemble that about other things in the world that
could swap in that place just to know what's possible even if it wasn't useful. I do it anyways and then I'd start
structuring this new system with all these puzzle pieces even ones that aren't even a part of the system... when it
comes to the team trying to replicate that and they see my ideas they still take the whole ideas and they don't dissect
the same way I dissected... when we're making the HB render [engine] I feel like the necklace and it story got carried
over too much. There was just small principles that I think could've been useful. I'm more of used as an analogy rather
than let's use this whole thing." Also: some pieces "would conflict with it or would overshine so much that advancing
later would be hard."

**Two modes, one process** (ChatGPT's read, which he kept): *investigation* rebuilds what you don't know (the garage);
*invention* builds what doesn't exist yet (the libraries note). The steps are the same.

### Where the sparks come from: how he wanders (12/10/2026, ChatGPT + Jaron)
ChatGPT: "We've been studying the products of your thinking more than the origins of your thinking... We've been teaching
the team how you build. Perhaps we also need to understand how you wander." Jaron: when a build is running, or he needs to
wonder, or doesn't want to sit in one spot, "my brain loses focus for a second and then I'm scrolling on social media or
I'm on Perplexity and I'm in the new section... X is one of the new things now... it's about finding what is Jaron
currently using as an information source, what is keeping him occupied when he's not building."
- **The loop:** inputs (social media, news/research, the physical world, AI talks, past knowledge, random curiosity),
  then attention (something catches), then question, dissect, compare across systems and layers, then new knowledge,
  new questions, or a new creation, which feeds back in.
- **The piezo trail (ChatGPT's recovered checkpoints, Jaron's 2025 chats):**
  - The spark: Japan's sidewalks that make power from footsteps (date unknown).
  - May 11, 2025: piezo in the SYL Lava Core.
  - May 13-21: granite, quartz, copper, vibration, gravity, pressure, heat.
  - May 26: Perplexity on tourmaline.
  - May 30: DeepSeek on batteries, then resonance.
  - June 3: Mentos + Coca-Cola pressure, then piezo + TEG + PV together.
  - June 24: crystal geometry.
  - June 29: piezo in homes, for power AND movement sensing.
  - July 13: nickel-titanium, RF harvesting, Morse code.
- **What the sidewalk gave him (capabilities, not the sidewalk):**
  - pressure as an input
  - ordinary activity as a resource
  - old infrastructure doing a second job
  - movement making information, not just power
  - parts spread through a space
  "You didn't have to build a sidewalk to use what you learned from one."
- **Care (ChatGPT):** don't monitor every moment or turn every curiosity into work, because that kills the freedom that
  makes it useful. Keeping some discovery paths, by choice, can show patterns the project histories miss.
- Originals: `originals/2026-12-10-wander/` (24 screenshots).
- **Second trail, same evening (ChatGPT's relay, 12/10 11 PM):** a fun fact (Japan's 1,000-year-old Shinise businesses).
  - He saw his own principles in it, then corrected the AI's too-recent framing ("long before heartbeat too").
  - He supplied LoopLedger, which led to his libraries note: use the institution that already exists.
  - He corrected a second reading (it's not the monument that survives, it's history, memory and knowledge).
  - It ended on respect for the next generation.
  - The pattern: compare across unrelated systems, pull out the piece that travels, and correct the AI along the way.
    Principle P-0216.

---

### The theater: one "speculative" thing working told him there was more (12/11/2026, Jaron)
"When the theater thing was being made... I remember the AI saying it was possibly possible but it's speculative and then
getting it to work was so mind blowing. It was such a big excitement, but in that moment, I knew there was more to it.
That's actually when I started using pictures of real world concrete and then started asking AI to put that picture on walls
to make walls look like they had more of a realistic texture and then it just kept going on from there."
- **The record (site git history):** site started 6/6/2026. Theater v1 6/9 (a walk-in room with an empty screen, three days
  in). Video on a screen inside a walkable world 6/10-6/11 (World 2's Marquee Row). Real films on the theater 7/4. The
  stand-alone Three.js theater repo 8/8 (one of the two repos the Three.js account noticed). The Grand Palace in Ashgrove
  with one shared screen for everyone 9/24. Then the Town Square theater he showed 12/11.
- **The pattern:** an AI's "speculative" is not a no (memory: evidence gap, not impossibility). One proof that a hard thing
  works becomes the reason to push the next thing (real photo textures -> realism -> his whole look). Same as the Seam Room
  (P-0219): prove the hard part once, and the rest is possible.

### Say it fresh, every time (12/11/2026, Jaron)
"My goal with this too is not me say 'tell the team to go look at this build and take this from it.' My goal is to recreate
all my ideas from scratch as if it's the first time saying it and doing it. Cause if I can't repeat ideas and need to go back
to builds, then communication with others on what I did may look weak."
- **What it means:** he rebuilds an idea out loud from nothing. That proves he holds it in his head, and it's practice for
  explaining his work to anyone (a partner, a funder, the Three.js team) without pointing at old files.
- **For the AIs:** while he's telling an idea, don't pre-map it onto old builds ("this is the 9/23 idea + the Seam Room").
  Listen to the end. A team brief starts from his fresh telling, never "go look at build X and take Y." Old code can still be
  reused under the hood, and history still gets checked for FACTS (what exists, what was decided). The SPEC is the new telling.
- **Kin:** P-0188 (extract the piece, don't merge the whole), BRIEF-TEMPLATE.md, P-0220.
- **Phase 2, AFTER the fresh telling (12/11 12:51 PM, the mall):** then he goes back to the old builds himself: "What did I
  pull out? How did it link to this?" ChatGPT's diagram: DURING = experiences -> extract functions -> formulate a new idea on
  your own; AFTER = revisit the old experiments -> find connections, influences and differences -> understand how the idea
  emerged. Phase 2 isn't about improving the idea; it's about seeing how his own thinking made it. The old builds "shown me
  enough back then that things built now I knew were possible; it was about how to make them possible." Worked example and
  the full lineage: projects/mall-idea/README.md. ChatGPT's line: "A finished build gives you a product. An understood build
  gives you possibilities beyond that product."

## 1. The steps, in order

Each step has a **check question**. Don't move on until you can answer it.

**How long (v2).** The answer comes first: one line, the deciding number, the sizing, the cost range, the first real test.
The method notes come after it and stay short: tables keep only the rows that change the design or get held, one line per
cancelled piece. Aim for no more than about 1.5 times a plain answer (in the 11/30 test the method answers ran 2-3 times
longer: 538 -> 1,620 and 1,685 -> 3,563 words). His Rabbit Hole rule: "Do not confuse greater complexity with greater depth."
A reader who stops after the answer block should still have what they need to act.

### Step 0. Catch the spark, then answer first
Nobody handed him the garage as a problem: he made one because the information was there. His ideas often arrive as a joke
or a side remark first ("the joke is the scout"; his Perspective exercise began as "A joke told at a Subway in December 2024").
Write down what caught attention, then the real question.
- Is this investigation (what is true here that I can't see?) or invention (what could exist that doesn't?).
- **Name the deciding number or fact before peeling any layer:** the one unknown that decides the design, how to measure it,
  and what each likely value would mean. In the 11/30 test it was the device's load: at about a milliwatt, the heat and
  shaking might carry nights; at watts they are a rounding error and the answer is panel + storage (TEST.md).
- **Write a one-line answer now,** even a rough one, and say which deciding number it rests on. The steps then test it. If
  they change it, the line changes.
- **Check:** *Can I say the question in one plain line, the mode, the deciding number (and how to measure it), and a one-line
  answer?*

### Step 1. Pick the systems
Name System A, System B (and more if they're there). They can come from unrelated fields: projects connect "through what
their parts can do even when their subjects differ" (P-0042). Hold each system as one possibility, not a vote (P-0119).
- **At least one far system:** from a field that shares no parts with the problem (biology, buildings, logistics, telecom).
  A near neighbor (a UPS for a power problem) is fine as an extra, but it is not the far one (TEST.md).
- Check his shelf first: `python tools/mechanisms.py brief <words>`, and his repo map (Summary-Of-repos-Memory-linker,
  section 5) for a system he already built.
- **Check:** *Do I have at least two systems, and is one from a field with no shared parts?*

### Step 2. Name vs what it does now vs what it could do
For every system, write three separate lines:
1. **What it is called.** The name, the label, the category.
2. **What it does now.** The real functions, listed as verbs, not the name.
3. **What it could do.** Functions it already has the parts for but isn't used for.

The name hides functions; "a library" sounds like books, but it also runs a trusted front desk, ID cards and receipts.
Describe what a piece does separately from its shape or code (P-0100). His Framing Lens and Perspective exercise (section 5)
were built on this split. The pan joke: a false bottom is a working insert, "It's not fake. The name is the interesting part."
When a name hides the job, use the exercise's move: ask what the piece would say to the piece it works with ("What did the
flashlight say to the battery?"). That reads it by its job and its relationship, not its label.
- **Check:** *If I deleted the name, what would be left? Is every line in "does now" a verb?*

### Step 3. Peel the layers
Break each system into layers, and list the pieces on each layer (P-0037). V2 uses five layer names; add more when a system
has them:

| Layer | What it holds | Library example |
|---|---|---|
| **Principle** | the underlying idea or law that makes it work | a neutral place where a person helps you and you leave with a record |
| **Mechanism** | how the principle is put to work | library card, front desk, checkout record, loans between branches |
| **Implementation** | the actual build: parts, code, size, vendor, staff | each library's software, buildings, staff hours |
| **Environment** | where it runs: weather, law, money, people | separate local governance, funding and laws |
| **Time** (v2) | when it gives and when it fails: day and night, seasons, wear and aging over years | open hours; budgets set year by year |

His rule when nothing matches: "Sometimes the first layer you look at won't work." Go to another layer in **both** systems
before giving up (P-0038). His Rabbit Hole exercise is the peel: keep asking what supports the current answer, and "Stop only
at a justified boundary."
- **Check:** *Does every system have at least one piece on every layer, Time included? When the first layer didn't connect,
  did I look at the other layers of both systems?*

### Step 4. List the flaws, and put each flaw on its layer BEFORE throwing anything out
"Find what's causes issues." For every flaw, decide which layer it lives in. This decides what you do with it:
- **Principle flaw:** the idea itself fails for this job. Cancel it for this job (Step 7), but still record it.
- **Mechanism or implementation flaw:** the idea may be fine, the build isn't. Another build, part or system may fix it.
- **Environment flaw:** the idea and build may be fine, the place isn't. It may vanish somewhere else, or it is the thing
  System C must be designed around.
- **Time flaw:** it works, but not now (at night, in winter, after years of wear). A piece whose good time is this one's bad
  time may cover it (Step 7).

A piece with an implementation flaw is not a dead piece. Find the real cause, not a patch on top: "a blind fix. Not a fix"
(P-0198). Fix only the exact cause, don't spread a rule over the whole system (one problem, one fix).
- **Check:** *For each flaw: which layer is it on, and does it kill the principle or only this build, place or time?*

### Step 5. Hold the pieces that have no use yet
"...when the other noise is gone and it's just that piece that worked or can possibly work with something else I hold that."
A piece that works but fits nothing today is kept, not dropped (P-0039, P-0075: develop useful pieces before knowing every
later need).
- **Write each held piece as a record block** (template, section 4), even in a read-only seat, so it reaches the library
  (`research/jaron-method/MECHANISMS.md`). Search first so it isn't already there: `python tools/mechanisms.py search <words>`.
- **Check:** *Did I throw away anything that works only because it has no use in THIS problem? Is each held piece written
  as a record block?*

### Step 6. Turn flaws and waste around: one system's flaw can be another's input
"So ones flaw is another's loss or issue." ChatGPT's line for it: "One system's undesirable output can become another
system's desirable input." Same as P-0010 (use one system's output as another's input). For every flaw, every waste,
every unwanted output: who needs exactly this? (His Invent a Civilization exercise asks the same: record "one apparent
disadvantage that produced an advantage.")

His example, checked:
- In circular electron accelerators, synchrotron radiation is energy the machine loses and has to keep putting back with
  RF power; it sets technical and money limits on those machines. **CONFIRMED** (search excerpts 11/30:
  [Introduction to Particle Accelerators and their Limitations, arXiv 2007.04075](https://arxiv.org/pdf/2007.04075);
  [Synchrotron radiation, Wikipedia](https://en.wikipedia.org/wiki/Synchrotron_radiation)).
- From the 1980s, "light source" machines were built to make that same radiation on purpose for research. **CONFIRMED**
  ([Wikipedia, Synchrotron radiation](https://en.wikipedia.org/wiki/Synchrotron_radiation)).
- Free-electron lasers send electrons through an undulator; the radiation they give off is synchrotron-type radiation, and
  in an FEL it acts back on the electrons so they bunch up and the light grows strong and coherent. **CONFIRMED**, with one
  nuance: the FEL's strength comes from the bunching, not the plain radiation alone
  ([CERN Accelerator School FEL handout](https://indico.cern.ch/event/279729/contributions/1626355/attachments/512319/707050/FreeElectronLasers-Handouts.pdf);
  [Wikipedia, Free-electron laser](https://en.wikipedia.org/wiki/Free-electron_laser)).
- That Terafab will use FEL light for chip lithography: **NOT ESTABLISHED.** Secondary coverage reports Musk reacting
  approvingly on X to a post claiming it; no primary Terafab document was found
  ([TrendForce](https://www.trendforce.com/news/?p=62430); [Asia Economy](https://view.asiae.co.kr/en/article/2026082810515650436)).

**Size check (v2), before you flip it:** is the waste big enough to matter for the new job? Write both as orders of
magnitude, in the same unit: how much waste there is (watts, kilograms, hours, people) and how much the new job needs. If
the waste is 10-100 times too small, the flip is a held piece, not part of C. In the 11/30 test: a TEG at a 10 K difference
turns only about 0.5% of the heat into power (MATH, TEST.md: 50 W of host heat gives about 0.28 W), and keeping a panel
snow-free takes roughly 50-150 W per square meter (MATH in the test answer; its air-loss figure NOT ESTABLISHED). So "host
heat melts the panel snow" only stands if the host throws off tens of watts. The seat found that at Step 9; it belongs here.
- **Check:** *For each flaw or waste on my list: is there a system that needs it? Did I look outside the field? Did I write
  the size of the waste and the size of the job, in the same unit?*

### Step 7. Cancel what doesn't work
"If you see things that don't work. Take them away. Cancel it out. Look at other layers and see what does work."
- Cancel means: take it out of System C. It does not mean erase it. Cancelled pieces go to the Cancelled list with the
  reason and the layer, because a later problem may need them (Step 5).
- **Flaws that cancel each other, over time (v2):** line the flaws up on the Time layer. When is A weak, and is B strong
  then? Fill the flaw-windows rows in the template (day/night, summer/winter, year 1/year 5). His energy example: solar is
  weakest at night and in winter, and his notes say the TEG's difference cancels out on a hot day. Flip it: a TEG on a host
  that runs hot sees a bigger difference as the air gets colder, so it is strongest in winter and at night, exactly when
  solar is weakest. Tag it right: for a running hot host this is basic TEG physics (M-0025); for passive TEGs the field
  evidence is mixed, so check the actual install (M-0043).
- Every flaw still left after this step is either covered by a piece, or written down as an open risk.
- **Check:** *Is every remaining flaw either covered by a named piece, or listed as an open risk? Is there a flaw-windows
  row for each main flaw? Did each cancelled piece get a reason and a layer?*

### Step 8. Merge into System C: a NEW, OPEN system, never inside A or B
"You can't build as if you are building the new thing from system A or B. You have to make a new system typically an open
one not so locked down on what it is cause if you do then you make a box."
- C takes chosen **capabilities** from A and B, not their **identity**. Pull the useful capability out; don't import a whole
  architecture (P-0188, "extract, don't merge" means exactly this: his "merge" is merging the chosen pieces into a new C).
- **His words for it, 12/10/2026:** "Some things only need pieces of it with a new thing. Not the whole thing because then
  that whole thing may carry so much weight it adds fog to what something can become so really it's adding the spicy
  things. What is in this that was unique or typically not seen, but it could solve something else because of how it's
  done." The question to ask of every old idea: what did it do that's rarely seen, and what else could that solve?
- **Analogy, not core (12/10):** a past story, book or project used to explain a new build stays an analogy. Named example:
  the HB Render engine took the whole Necklace (name, a life story for every particle, the viewer). The spicy piece was
  only "moving things log what happened to them and why." Template: `projects/strategy/BRIEF-TEMPLATE.md`.
- C is open: it can take in a piece from a System D later without being rebuilt. "Build general, not boxes" (P-0009). His
  Framing Lens rule fits here: "Defaults are not limits" (M-0049).
- Real designs of his usually loop three or four principles together (P-0041). Show how C's pieces loop: which output feeds
  which input, and how the loop gets back to the start (P-0013).
- **Conflict check (v2): one piece, two jobs.** Looping means one piece often gets two jobs. For each one ask: does job 2
  undo job 1, and in which season? In the 11/30 test a battery-box wall was made both the TEG's **cold** side and the
  **warm** box that keeps the cells above freezing. The warmer the box, the smaller the TEG's difference, and the same heat
  path leaks host heat into the battery all summer (M-0042). Fix it by splitting the jobs, switching one by season, or
  saying which job wins.
- **Box test (harder in v2).** First the old test: take A's and B's names off C. Does it still stand, in one line? Could a
  new piece plug in without tearing C down? Then name the **obvious neighbor design**, the textbook answer from the nearest
  field (for a power problem: a UPS or a stock off-grid solar kit). **What does C do that neither A, nor B, nor that
  neighbor can do?** If nothing, C is the neighbor with its parts renamed: a box. Say "the core is standard" plainly, name
  the core, and name the new part, if there is one. In the 11/30 test a standard UPS passed the old test and shouldn't have.
  All four seats agreed on a standard power core; the method's new value was in the side jobs (signals, heat routing, a
  winter mode). That is fine: physics sets the core.
- **Break it before you accept it.** Run his Break the Invention exercise (Thinking Gym, section 5) on C: attack it from
  technical, human, economic, operational, legal, environmental and misuse sides; try normal use, edge cases, neglect,
  scaling and hostile conditions; rank the failures, fatal vs repairable; "convert important failures into design
  requirements"; and "Preserve the original goal even when the implementation must change" (M-0047). A seat breaking its own
  design misses things (M-0010): in the test the judge, not the builder, caught the clash.
- **Check:** *Does every two-job piece pass the conflict check? What does C do that A, B and the neighbor can't, or did I
  say the core is standard and name the new part? Did Break the Invention leave a ranked failure map?*

### Step 9. Test for real feasibility, and tag every claim
The merge is an idea until reality says yes. This is his Live-Reference Principle (section 5): a number is only valid while
it stays connected to the real condition it points at. "The test of a system is not whether the rule is present but whether
it is still connected." Every number in C comes from a live read: a source opened, a measurement, or MATH shown, with when it
was read. A remembered figure is a frozen reference. Check C against:
- **Physics:** does the energy, material, time or information actually add up?
- **Cost (required in v2):** a rough range at today's money, e.g. "core parts about $285-310 (prices seen 11/30)" or "about
  $100-1,000". If no price was seen, give an order-of-magnitude estimate, tag it NOT ESTABLISHED, and name the one price to
  check. "Cost: NOT ESTABLISHED" with no range is not allowed. (Doable at today's money = build it.)
- **Law:** which laws and provider terms apply, and where? (Laws and provider terms come first.)
- **Safety:** if C touches bio, chem or crypto-breaking, the write-up says WHAT and WHY only, never step-by-step HOW (P-0195).
  If the result is above his pay grade (a technology that could harm someone, a breakthrough-level result), seal it and get
  a qualified human pro first (P-0179, `state/sealed.md`).

Every claim gets **CONFIRMED** (with the source seen) or **NOT ESTABLISHED**. Never write "impossible" or "can't" unless a
source proves it can't; "we have not established this" is a different claim (evidence gap, not impossibility). And never
write "works" without evidence either. Keep three levels apart (P-0097): **a possible connection**, **a plan to reuse it**,
**a reuse that actually works**. Until a real test moves it, C is a conjecture (his Emergence Forge rule, M-0048): it leaves
that state only by a counterexample, by turning out trivial or already known, or by surviving enough real tests.
- **Check:** *Does every claim have a tag and, if CONFIRMED, a link and a read date? Is there a cost range? Which of the three
  levels is C at? What is the cheapest real test that would move it up one level?*

### Step 10. Write it down, close it, and leave it open
- **Held pieces go into the library.** The output carries them as record blocks (template, section 4). A seat with write
  access adds them the same day: `python tools/mechanisms.py add --file <blocks.json> --by <seat>` (or `--json '<block>'`;
  a JSON list adds many). Status: JARON IDEA (his), CONFIRMED (needs a link you saw), or NOT ESTABLISHED. A read-only seat
  says "record blocks for the orchestrator", and the orchestrator adds them. (Until `tools/mechanisms.py` lists `time` as a
  layer, a Time-layer record needs `--allow-new-layer`.)
- Log new principles to `projects/principles/LEDGER.md` (mark them claude-seen until he confirms).
- **Close with "What changed?"** (his Thinking Gym, M-0046): one sentence on what this run changed from the starting view,
  with confidence before and after. "The goal is not to become right. The goal is to become harder to fool." Keep the run
  even when it is inconclusive.
- "One idea never cancels another; it branches." A C that fails feasibility is "this way did not get there", and its pieces
  stay on the shelf.
- **Check:** *If another AI picked this up in a month, could it find the held pieces in the library and see why each was
  cancelled?*

---

## 2. Two worked examples

His solar / piezo + TEG energy example is quoted in section 0 and was the blind test case (`TEST.md`). It is still not worked
through here; the v2 steps quote only the lessons the judge drew from it.

### Example 1: the garage (investigation) - June 29, 2025
Logged in his SYL days as "Environmental Frequency Decoding". He had never been to the house; his mom was dog-sitting there.
His own original notes were not found in this repo (searched 11/30); the details below are ChatGPT's account of them, which
he shared and kept.

| Step | What he did |
|---|---|
| 0. Spark | Nobody asked. He was standing in a garage and the information was there. Mode: investigation (who lives here?). Deciding fact: one household style or two? The two sides answered it. |
| 1. Systems | Side one of the garage; side two; the middle; the security cameras. Each is its own small system. |
| 2. Name vs does vs could | Called "a garage". Does now: stores things. Could do (the part he read): the arrangement records how the people live. Memory can live in arrangement, not just in items (P-0025); a still scene is the middle of an event with a history behind it (P-0103). |
| 3. Layers | Principle: habits leave patterns in how people keep things. Mechanism: each person puts their own things away their own way. Implementation: the actual objects (tools, a grill and heavy gear on one side; neatly labeled cleaning supplies on the other; cameras). Environment: one shared space, two people. |
| 4. Flaws on their layer | The "flaw" was the mixed middle: it looks like plain mess (an implementation-level untidiness). Placed on its layer, it is where the two styles meet. Not discarded. |
| 5. Hold | The cameras didn't fit the two-styles picture at first. Held as their own piece: a protective person. |
| 6. Flip | The mess became the evidence: the mixed middle = some friction over organizing. |
| 7. Cancel | One-person explanations don't fit two clearly different styles, so they are cancelled. |
| 8. System C | A new picture of the household that is neither side alone: someone mechanical and protective, a very organized second person, two distinct personalities, some friction where their spaces meet. |
| 9. Test | His mom knew the homeowners and confirmed it: a police officer and a partner who labels everything; they sometimes clash over organizing; both travel. (An inside fact, as reported in the 11/30 file. One confirmed case shows the method can land; it does not prove it always does.) |

### Example 2: the libraries note (invention) - Jan 17, 2026
His note, titled "Most Important Message You Can Ever Say". His point, quoted in the 11/30 file: libraries "can remain
libraries" while also serving as continuity infrastructure.

| Step | What he did |
|---|---|
| 0. Spark | Invention: what could carry civic services for people that digital-only systems shut out, without depending on banks and contractors? Deciding fact: who governs and pays for each library (mostly local, see below). It decides whether C can start national or must start one county at a time. |
| 1. Systems | A = the public library network. B = the digital-only, bank- and contractor-dependent way civic services are run. |
| 2. Name vs does vs could | Called "a library". Does now: a trusted front desk where a person helps you; identity and access control (cards); a habit of transactions and receipts (checkouts); branches that work together (interlibrary loan); neutral public trust. Could do: civic intake, proof-of-submission receipts, managing what is public vs private, help for people shut out of digital-only systems. |
| 3. Layers | See the table in Step 3: principle = neutral place + a person + a record; mechanism = card, desk, checkout, inter-branch loans; implementation = each library's software and staff; environment = separate local governance, funding, laws; time = open hours, yearly budgets. |
| 4. Flaws on their layer | "US libraries have separate governance, funding and laws" (ChatGPT's complication). That is an **environment** flaw, not a principle flaw, so the idea is not thrown out; it is what C has to be built around. B's flaw (digital-only shuts people out) is on B's mechanism layer. |
| 5. Hold | Interlibrary loan: branches already pass things and records between separate owners. Held as a working piece for "many separate owners, one network". |
| 6. Flip | The people B's flaw shuts out are exactly who libraries already serve in person. B's flaw is A's input. |
| 7. Cancel | Turning libraries into banks or agencies is cancelled: that would build C inside A or B (a box). |
| 8. System C | A continuity layer that rides on library pieces (desk, card, receipt, inter-branch passing) without replacing what a library is, and stays open to other front desks. "Can remain libraries." |
| 9. Test | See below. Verdict: **a possible connection with real precedents**; the full C is NOT ESTABLISHED. |

Feasibility checks for the libraries note (11/30):
- Miami-Dade Public Library System accepts US passport applications (program started Sept 2015; NACo award 2017).
  **CONFIRMED** ([NACo](https://www.naco.org/resources/award-programs/mdpls-passport-application-acceptance-program)).
- LA County libraries hosted FEMA staff at eight sites so wildfire-hit residents could apply for disaster aid (Jan 12, 2025).
  **CONFIRMED** ([LA County Recovery](https://recovery.lacounty.gov/2025/01/12/updated-eight-local-library-sites-to-host-fema-staff-to-assist-residents/)).
- Local government gave 86% of US public library revenue in 2018 (up from 78% in 1995), so the money layer really is local.
  **CONFIRMED** ([American Academy of Arts and Sciences, from IMLS data](https://www.amacad.org/humanities-indicators/public-life/public-library-revenue-expenditures-and-funding-sources)).
- "Dallas accepts alternative proof of residency" (ChatGPT's claim): **NOT ESTABLISHED.** The Dallas library card page that
  was readable did not list the documents; press headlines about Dallas library cards as ID exist but their text was not
  read ([Dallas Public Library](https://www.dallaslibrary.org/services/library-card)).
- That a national library continuity layer is legal, funded and workable across separate library systems: **NOT
  ESTABLISHED.** Cheapest real test: one county library system, one civic service, one receipt flow.

---

## 3. Output template (fill this in every time the method is used)

```
## Layer-Cancel-Merge run: <the question, one line>
Date: <day + date + time>   AI: <which AI>   Mode: investigation | invention

### Answer (read this first)
- Answer: <one line>
- Deciding number/fact: <what> | how to measure it | <likely values -> what the answer becomes>
- Sizing: <the main numbers, with units>
- Cost: <rough range at today's money, tagged>
- Core: standard (<the neighbor design>) | new.  New part: <one line, or "none">
- First real test: <the cheapest step that would change the answer>

--- Method notes (short: only rows that change the design or get held) ---
Spark: <what caught attention, and from where>

### 1. Systems
| System | Field | Called (name) | Does now (verbs) | Could do |
|---|---|---|---|---|
| A | | | | |
| B | | | | |
| Far (shares no parts with the problem) | | | | |
| Neighbor (the textbook design, for the box test) | | | | |

### 2. Layers
| System | Principle | Mechanism | Implementation | Environment | Time | (other layer) |
|---|---|---|---|---|---|---|
Layers checked when the first one didn't connect: <list>

### 3. Flaws, each on its layer
| Flaw | System | Layer | Kills the principle? | Fix / move / design around | Who could use it as input? | Size: waste vs job |
|---|---|---|---|---|---|---|

Flaw windows (flaws that cancel over time):
| When | A is | B is | Covered by |
|---|---|---|---|
| day / night | | | |
| summer / winter | | | |
| year 1 / year 5 (wear) | | | |

### 4. Held pieces, as record blocks (one per piece; search the library first)
{"name": "", "status": "JARON IDEA | CONFIRMED | NOT ESTABLISHED", "layer": "principle | mechanism | implementation | environment | time",
 "phenomenon": "", "origin_system": "", "origin_problem_or_role": "", "transferable_capability": "",
 "useful_elsewhere": "", "constraints": "<limits, each outside fact tagged>", "flaw_or_waste_here": "", "waste_to_input": false,
 "links_to": ["M-...."], "sources": ["https://... (CONFIRMED needs at least one link you saw)"]}
Added with: python tools/mechanisms.py add --file <blocks.json> --by <seat>   (read-only seat: "for the orchestrator")

### 5. Cancelled
| Piece | Why it doesn't work for C | Layer | Kept where |
|---|---|---|---|

### 6. System C
- C in one line, without A's or B's name:
- Pieces it takes (capability, not identity): from A ... / from B ... / from Far ... / from held list ...
- The loop: <output of piece X feeds input of piece Y ... back to start>
- Two-job pieces: <piece: job 1 / job 2 / do they fight, in which season? / fix>
- Open edges (where a later System D can plug in; which settings are defaults):
- Box test: <names off, still stands? What does C do that A, B and the neighbor can't? Or: "core is standard; new part is X">
- Break the Invention: <top failures, ranked; fatal or repairable; the design requirement each became>
- Open risks (flaws not covered):

### 7. Feasibility (live reads only)
| Claim | Physics / cost / law / safety | Tag | Source + date read | Cheapest real test |
|---|---|---|---|---|
| Cost | cost | <tag> | | (required: a rough range) |

### 8. Verdict
- Level: possible connection | plan to reuse | reuse that actually works (a conjecture until a real test moves it)
- What would change this verdict:
- Seal check (P-0179): anything above his pay grade? <no / yes -> state/sealed.md, pause>
- How-to check (P-0195): bio/chem/crypto-breaking how-to kept out? <yes / n.a.>
- Principles to log (LEDGER.md, claude-seen):
- What changed? <one sentence: what this run changed from the starting view; confidence before -> after>
```

---

## 4. What the method is NOT

- **Not a promise that the merge works.** Feasibility decides. A good-looking System C with NOT ESTABLISHED physics, cost or
  law is a possible connection, nothing more (P-0097).
- **Not a way to say "impossible."** A gap in evidence is reported as a gap. And not a way to say "works" without a source.
  Words about the unknown spend credibility (P-0166).
- **Not "combine two random things."** The work is in the layers: names off, functions listed, flaws placed on their layer,
  then a new open system. Skipping Steps 2-4 is not this method.
- **Not building A-but-better,** and not a textbook design with its parts renamed. If C lives inside A, B or the obvious
  neighbor, "you make a box". Run the box test.
- **Not a reason to force a new core.** When physics makes the core standard, say so and name the new part.
- **Not longer than it needs to be.** The answer first; the notes short.
- **Not merging whole projects.** Pull capabilities out; keep independent experiments independent (P-0188).
- **Not deleting what failed.** Cancelled and held pieces are kept with their reason and layer.
- **Not one voice's verdict.** Each system and each AI's read is one possibility, not a vote to average (P-0119); Jaron
  decides what's his.
- **Not a rulebook.** Keep philosophy out of system and bot instructions; this is a reasoning tool an AI picks up when asked,
  not caution text to paste into prompts.
- **Not a correction of his lenses.** He holds things like energy and frequency together on purpose to find connections.
  Separate the terms only where a calculation or mechanism actually depends on it, and say why that once.
- **Not a license to publish how-to** for bio, chem or crypto-breaking (P-0195), and not a reason to skip sealing something
  above his pay grade (P-0179).
- **Not training data** for Sapling, the creature, Tessa or any model.
- **Not finished.** It is written from one evening's talk, the ledger, one test and his earlier tools. If it doesn't match how
  he actually thinks, the file is the flaw, not him.

---

## 5. Built on Jaron's earlier tools

He built parts of this method months before it had a name. Use his tools at these steps; don't rebuild them. Repos are public
under github.com/JaronKBragg7337 (local clones: `projects/accumulation-sort/clones/`).

| His tool (repo) | When | What it is | Where it plugs in |
|---|---|---|---|
| The Thinking Gym (`JaronKBragg7337/The-Thinking-Gym`) | began 7/30/2026 | Named thinking exercises (Convince Me, Rabbit Hole, Invent a Civilization, Break the Invention, Future Headlines...). Each leaves an artifact that ends "What changed?". "The goal is not to become right. The goal is to become harder to fool." | **Break the Invention** is the adversarial check before System C is accepted (Step 8; M-0047). **"What changed?"** closes every method output (Step 10, template; M-0046). Rabbit Hole is the peel (Step 3). Invent a Civilization's "apparent disadvantage that produced an advantage" is the flip (Step 6). Its knowledge-boundaries rule is our tag rule: "A lack of evidence is not proof of impossibility." |
| Framing Lens (`JaronKBragg7337/Framing-Lens`) | 1/2026 | A mobile-first app that reads how people respond to ambiguous prompts; "Defaults are not limits." | **Step 2**, name vs does now vs could do: read a piece by its job and its relationship, not its label. Its defaults rule keeps C open (Step 8; M-0049). |
| Perspective / Framing exercise (`JaronKBragg7337/Perspective-Environmental-framework-Exercise`) | v3.1, 2/2026 (began as a December 2024 joke) | How someone reasons when there's no right answer. The pan joke: "It's not fake. The name is the interesting part." Answers in five parts: choice, reason, first step, blind spot, rewrite. | **Step 2** (the false bottom is the name-vs-job split; M-0005). **Step 0**, the joke as the scout. Its five parts are the shape of the Answer block and Verdict (M-0028). |
| The Live-Reference Principle (`JaronKBragg7337/live-reference-principle`) | 5/28/2026 | A constraint is only valid while it stays connected to the real conditions it points at; a frozen one becomes "a gesture shaped like the rule". | **Step 9**, the feasibility and reality check: every number is a live read with a date (M-0011). |
| Summary-Of-repos-Memory-linker (`JaronKBragg7337/Summary-Of-repos-Memory-linker`) | 7/12/2026 | A verified map of all his repos for AIs (`repos.json`, `summaries/`), checked "from fresh clones and direct live-system checks... not by trusting READMEs". | **Steps 1 and 5:** look for a system or a piece he already built before inventing one. It is a 7/12 snapshot, so by Live-Reference re-read the live repo before leaning on it. |
| Emergence Forge (`JaronKBragg7337/Emergence-Forge-By-GPT-5.6-Luna`) | 7/22/2026 | A discovery lab for patterns that are measurable and reproducible; "The lab never treats an unobserved result as impossible." | **Steps 9-10:** C and every held piece stay a conjecture until a counterexample, redundancy, a known result, or enough real tests (M-0048). "Numerical values may not be invented as if they were measurements." Earn complexity only after the measurements work. |

**Inside AI-Shared (what the team already built for this; use these, don't duplicate them):**

| File | What it holds | How it joins the method |
|---|---|---|
| `projects/principles/LEDGER.md` | about 200 principles (P-numbers), each with the moment it came from | The main record of what he has worked out. A mechanism record that comes from a principle cites its P-number. A new principle goes in the ledger, not here. |
| `research/how-ideas-form/LOG.md` (since 11/16) | the spark log: what came right BEFORE each idea connected (frost, the tri-star cart wheel, the GPS drift under a bridge...) | Same purpose as this method: teach the WAY ideas connect, not his conclusions. When the method produces a real connection, log the spark there too. |
| `projects/principles/sources/2026-10-26-chatgpt-systems-thinking.md` | his 10/26 systems-thinking talk with ChatGPT | An earlier, longer source for the same way of thinking. |
| `research/FOG-AND-CREATIVITY.md` (11/6) | his idea that stress "fogs" creativity, with a test | When the method gets used matters too: clear weeks produce more. |
| `research/connections-desk/` | the design for a desk that analyzes how world events connect | The same connect-the-pieces process, applied to the news. |
| `projects/strategy/SYSTEM-FOR-OTHERS.md` | the kit for other people's AI teams, including the spark catcher | Where this method would ship to others someday. |
| `research/jaron-calls.md` | his calls on world events, with dates | Real examples of him weighing claims, kept so they can be checked later. |

Library records drawn from these tools on 11/30: M-0046 ("What changed?"), M-0047 (Break the Invention), M-0048 (the four
exits), M-0049 (defaults are not limits). Already in the library before v2: M-0005 (false bottom), M-0010 (maker + breaker),
M-0011 (Live-Reference), M-0017 (how-sure tiers), M-0028 (stay open, then commit with reasons).

---

## Sources seen (11/30/2026)
- Jaron + ChatGPT, 11/30: `research/jaron-method/2026-11-30-reacher-chatgpt.md`
- The 11/30 blind test and its four answers: `research/jaron-method/TEST.md`, `test-*.md` (same folder)
- His earlier tools (READMEs and exercise files read 11/30 from the local clones): The-Thinking-Gym (README,
  `exercises/break-the-invention.md`, `exercises/rabbit-hole.md`, `exercises/invent-a-civilization.md`,
  `principles/knowledge-boundaries.md`, `templates/session-template.md`), Framing-Lens, Perspective-Environmental-framework-Exercise,
  live-reference-principle (README and paper opening), Summary-Of-repos-Memory-linker, Emergence-Forge-By-GPT-5.6-Luna
- Principle ledger: `projects/principles/LEDGER.md` (P-0009, P-0010, P-0013, P-0025, P-0037, P-0038, P-0039, P-0041, P-0042,
  P-0075, P-0097, P-0100, P-0103, P-0119, P-0166, P-0179, P-0188, P-0191, P-0195, P-0198)
- 10/26 talk: `projects/principles/sources/2026-10-26-chatgpt-systems-thinking.md` (turns 43, 47)
- Synchrotron radiation as energy loss: [arXiv 2007.04075](https://arxiv.org/pdf/2007.04075),
  [Wikipedia](https://en.wikipedia.org/wiki/Synchrotron_radiation)
- Free-electron lasers: [CERN Accelerator School handout](https://indico.cern.ch/event/279729/contributions/1626355/attachments/512319/707050/FreeElectronLasers-Handouts.pdf),
  [Wikipedia](https://en.wikipedia.org/wiki/Free-electron_laser)
- Terafab / FEL (secondary only): [TrendForce](https://www.trendforce.com/news/?p=62430),
  [Asia Economy](https://view.asiae.co.kr/en/article/2026082810515650436)
- Miami-Dade passports: [NACo](https://www.naco.org/resources/award-programs/mdpls-passport-application-acceptance-program)
- LA County FEMA at libraries: [LA County Recovery](https://recovery.lacounty.gov/2025/01/12/updated-eight-local-library-sites-to-host-fema-staff-to-assist-residents/)
- Library funding: [American Academy of Arts and Sciences](https://www.amacad.org/humanities-indicators/public-life/public-library-revenue-expenditures-and-funding-sources)
- Dallas library card page (did not settle the claim): [Dallas Public Library](https://www.dallaslibrary.org/services/library-card)
- TEG seasons (mixed): [MIT thermal harvest model](https://dspace.mit.edu/bitstream/1721.1/112117/1/ThermalHarvest.pdf),
  [building-mounted field study, ZHAW](https://srv-clst-301-data66.zhaw.ch/bitstream/11475/26937/3/2022_Meli-Maij_EH-bridges-4-seasons_WirelessCongress.pdf)
  (search excerpts; sources for the test's other pieces are in records M-0035 to M-0045)
