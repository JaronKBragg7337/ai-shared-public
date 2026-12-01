=== Use Jaron's Layer-Cancel-Merge method for this task (research/jaron-method/METHOD.md) ===

# The Layer-Cancel-Merge method (Jaron's way of thinking, as a procedure an AI can follow)

Written Mon 11/30/2026 by Claude Code, from Jaron's own words. Main source: `research/jaron-method/2026-11-30-reacher-chatgpt.md`
(his words + ChatGPT's read, shared 11/30 9:56 PM). Also: `projects/principles/LEDGER.md` (P-numbers below), the 10/26
systems-thinking talk (`projects/principles/sources/2026-10-26-chatgpt-systems-thinking.md`, turns 43 and 47), and the team's
notes on how he thinks (idea pattern, structure not words, two sides = two markets, evidence gap not impossibility,
one problem one fix).

**What this file is:** a TOOL for the AI team's reasoning. **It is NOT training data for any model** (Sapling rule: no Claude
or OpenAI text in training). His words outrank this file. If he corrects a step, the step changes (P-0191: "Everything we've
said can also be something that has to be changed later cause it might also be a flaw we designed").

**The name** "Layer-Cancel-Merge" is the team's label, not his. If he names it, use his name.

**Tags used here:** every outside fact carries one.
- **CONFIRMED** = an AI saw a source (linked).
- **NOT ESTABLISHED** = no source seen, or the source doesn't settle it. That means unknown, not impossible.

His quotes keep his voice-to-text spelling ("pealing", "principals", "stinker" = thinker).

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

**Two modes, one process** (ChatGPT's read, which he kept): *investigation* rebuilds what you don't know (the garage);
*invention* builds what doesn't exist yet (the libraries note). The steps are the same.

---

## 1. The steps, in order

Each step has a **check question**. Don't move on until you can answer it.

### Step 0. Catch the spark and say what the question is
Nobody handed him the garage as a problem: he made one because the information was there. His ideas often arrive as a joke
or a side remark first ("the joke is the scout"). Write down what caught attention, then the real question.
- Is this investigation (what is true here that I can't see?) or invention (what could exist that doesn't?).
- **Check:** *Can I say the question in one plain line, and say which mode it is?*

### Step 1. Pick the systems
Name System A, System B (and more if they're there). They can come from unrelated fields: projects connect "through what
their parts can do even when their subjects differ" (P-0042). Hold each system as one possibility, not a vote (P-0119).
- **Check:** *Do I have at least two systems, and is at least one from outside the obvious field?*

### Step 2. Name vs what it does now vs what it could do
For every system, write three separate lines:
1. **What it is called.** The name, the label, the category.
2. **What it does now.** The real functions, listed as verbs, not the name.
3. **What it could do.** Functions it already has the parts for but isn't used for.

The name hides functions; "a library" sounds like books, but it also runs a trusted front desk, ID cards and receipts.
Describe what a piece does separately from its shape or code (P-0100).
- **Check:** *If I deleted the name, what would be left? Is every line in "does now" a verb?*

### Step 3. Peel the layers
Break each system into layers, and list the pieces on each layer (P-0037). The team uses four layer names; a system may
have more, so add layers when it does:

| Layer | What it holds | Library example |
|---|---|---|
| **Principle** | the underlying idea or law that makes it work | a neutral place where a person helps you and you leave with a record |
| **Mechanism** | how the principle is put to work | library card, front desk, checkout record, loans between branches |
| **Implementation** | the actual build: parts, code, size, vendor, staff | each library's software, buildings, staff hours |
| **Environment** | where and when it runs: weather, law, money, people, time | separate local governance, funding and laws |

His rule when nothing matches: "Sometimes the first layer you look at won't work." Go to another layer in **both** systems
before giving up (P-0038).
- **Check:** *Does every system have at least one piece on every layer? When the first layer didn't connect, did I look at
  the other layers of both systems?*

### Step 4. List the flaws, and put each flaw on its layer BEFORE throwing anything out
"Find what's causes issues." For every flaw, decide which layer it lives in. This decides what you do with it:
- **Principle flaw:** the idea itself fails for this job. Cancel it for this job (Step 7), but still record it.
- **Mechanism or implementation flaw:** the idea may be fine, the build isn't. Another build, part or system may fix it.
- **Environment flaw:** the idea and build may be fine, the place or time isn't. It may vanish somewhere else, or it is
  the thing System C must be designed around.

A piece with an implementation flaw is not a dead piece. Find the real cause, not a patch on top: "a blind fix. Not a fix"
(P-0198). Fix only the exact cause, don't spread a rule over the whole system (one problem, one fix).
- **Check:** *For each flaw: which layer is it on, and does it kill the principle or only this build / this place?*

### Step 5. Hold the pieces that have no use yet
"...when the other noise is gone and it's just that piece that worked or can possibly work with something else I hold that."
A piece that works but fits nothing today is kept, not dropped (P-0039, P-0075: develop useful pieces before knowing every
later need). Write each held piece as a record (fields in the template, section 3) so a later problem can find it. The team's
mechanism library (`tools/mechanisms.py`, being built in the same 11/30 workflow) is where these records go once it exists;
until then, list them in the output's Held section.
- **Check:** *Did I throw away anything that works only because it has no use in THIS problem? Where is it written down?*

### Step 6. Turn flaws and waste around: one system's flaw can be another's input
"So ones flaw is another's loss or issue." ChatGPT's line for it: "One system's undesirable output can become another
system's desirable input." Same as P-0010 (use one system's output as another's input). For every flaw, every waste,
every unwanted output: who needs exactly this?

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
- **Check:** *For each flaw or waste on my list: is there a system that has this as a need? Did I look outside the field?*

### Step 7. Cancel what doesn't work
"If you see things that don't work. Take them away. Cancel it out. Look at other layers and see what does work."
- Cancel means: take it out of System C. It does not mean erase it. Cancelled pieces go to the Cancelled list with the
  reason and the layer, because a later problem may need them (Step 5).
- Also look for flaws that cancel each other: a piece from one system that covers the other system's weak spot.
- Every flaw still left after this step is either covered by a piece, or written down as an open risk.
- **Check:** *Is every remaining flaw either covered by a named piece, or listed as an open risk? Did each cancelled piece
  get a reason and a layer?*

### Step 8. Merge into System C: a NEW, OPEN system, never inside A or B
"You can't build as if you are building the new thing from system A or B. You have to make a new system typically an open
one not so locked down on what it is cause if you do then you make a box."
- C takes chosen **capabilities** from A and B, not their **identity**. Pull the useful capability out; don't import a whole
  architecture (P-0188, "extract, don't merge" means exactly this: his "merge" is merging the chosen pieces into a new C).
- C is open: it can take in a piece from a System D later without being rebuilt. "Build general, not boxes" (P-0009).
- Real designs of his usually loop three or four principles together (P-0041). Show how C's pieces loop: which output feeds
  which input, and how the loop gets back to the start (P-0013).
- **Check (the box test):** *Take A's name and B's name off C. Does C still stand, and can I say what it is in one line?
  Could a new piece from somewhere else plug in without tearing C down? If C only works as "A, but better", it's a box:
  go back to Step 3.*

### Step 9. Test for real feasibility, and tag every claim
The merge is an idea until reality says yes. Check C against:
- **Physics:** does the energy, material, time or information actually add up?
- **Cost:** what does it cost to build and run, at today's money? (Doable at today's money = build it.)
- **Law:** which laws and provider terms apply, and where? (Laws and provider terms come first.)
- **Safety:** if C touches bio, chem or crypto-breaking, the write-up says WHAT and WHY only, never step-by-step HOW (P-0195).
  If the result is above his pay grade (a technology that could harm someone, a breakthrough-level result), seal it and get
  a qualified human pro first (P-0179, `state/sealed.md`).

Every claim gets **CONFIRMED** (with the source seen) or **NOT ESTABLISHED**. Never write "impossible" or "can't" unless a
source proves it can't; "we have not established this" is a different claim (evidence gap, not impossibility). And never
write "works" without evidence either. Keep three levels apart (P-0097): **a possible connection**, **a plan to reuse it**,
**a reuse that actually works**.
- **Check:** *Does every claim in C have a tag and, if CONFIRMED, a link? Which of the three levels is C really at? What is
  the cheapest real test that would move it up one level?*

### Step 10. Write it down and leave it open
- Log new principles to `projects/principles/LEDGER.md` (mark them claude-seen until he confirms).
- Held and cancelled pieces go to the mechanism library once it exists.
- "One idea never cancels another; it branches." A C that fails feasibility is "this way did not get there", and its pieces
  stay on the shelf.
- **Check:** *If another AI picked this up in a month, could it find the held pieces and see why each was cancelled?*

---

## 2. Two worked examples

His solar / piezo + TEG energy example is quoted in section 0 but **not worked through here, on purpose**: the team uses it as
the test case for this method, and a worked answer here would leak into the test.

### Example 1: the garage (investigation) - June 29, 2025
Logged in his SYL days as "Environmental Frequency Decoding". He had never been to the house; his mom was dog-sitting there.
His own original notes were not found in this repo (searched 11/30); the details below are ChatGPT's account of them, which
he shared and kept.

| Step | What he did |
|---|---|
| 0. Spark | Nobody asked. He was standing in a garage and the information was there. Mode: investigation (who lives here?). |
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
| 0. Spark | Invention: what could carry civic services for people that digital-only systems shut out, without depending on banks and contractors? |
| 1. Systems | A = the public library network. B = the digital-only, bank- and contractor-dependent way civic services are run. |
| 2. Name vs does vs could | Called "a library". Does now: a trusted front desk where a person helps you; identity and access control (cards); a habit of transactions and receipts (checkouts); branches that work together (interlibrary loan); neutral public trust. Could do: civic intake, proof-of-submission receipts, managing what is public vs private, help for people shut out of digital-only systems. |
| 3. Layers | See the table in Step 3: principle = neutral place + a person + a record; mechanism = card, desk, checkout, inter-branch loans; implementation = each library's software and staff; environment = separate local governance, funding, laws. |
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
Spark: <what caught attention, and from where>

### 1. Systems
| System | Called (name) | Does now (verbs) | Could do |
|---|---|---|---|
| A | | | |
| B | | | |

### 2. Layers
| System | Principle | Mechanism | Implementation | Environment | (other layer) |
|---|---|---|---|---|---|
| A | | | | | |
| B | | | | | |
Layers checked when the first one didn't connect: <list>

### 3. Flaws, each on its layer
| Flaw | System | Layer | Kills the principle? (yes/no) | Fix / move / design around | Who could use this as input? |
|---|---|---|---|---|---|

### 4. Held pieces (work, but no use here yet)
For each: phenomenon | original environment | original problem | capability that carries over |
other uses | limits | future connections | layer | tag (CONFIRMED + source / NOT ESTABLISHED)

### 5. Cancelled
| Piece | Why it doesn't work for C | Layer | Kept where |
|---|---|---|---|

### 6. System C
- C in one line, without A's or B's name:
- Pieces it takes (capability, not identity): from A ... / from B ... / from held list ...
- The loop: <output of piece X feeds input of piece Y ... back to start>
- Open edges (where a later System D can plug in):
- Box test: <does C stand with A's and B's names removed? yes/no, why>
- Open risks (flaws not covered):

### 7. Feasibility
| Claim | Physics / cost / law / safety | Tag | Source | Cheapest real test |
|---|---|---|---|---|

### 8. Verdict
- Level: possible connection | plan to reuse | reuse that actually works
- What would change this verdict:
- Seal check (P-0179): anything above his pay grade? <no / yes -> state/sealed.md, pause>
- How-to check (P-0195): bio/chem/crypto-breaking how-to kept out? <yes / n.a.>
- Principles to log (LEDGER.md, claude-seen):
```

---

## 4. What the method is NOT

- **Not a promise that the merge works.** Feasibility decides. A good-looking System C with NOT ESTABLISHED physics, cost or
  law is a possible connection, nothing more (P-0097).
- **Not a way to say "impossible."** A gap in evidence is reported as a gap. And not a way to say "works" without a source.
  Words about the unknown spend credibility (P-0166).
- **Not "combine two random things."** The work is in the layers: names off, functions listed, flaws placed on their layer,
  then a new open system. Skipping Steps 2-4 is not this method.
- **Not building A-but-better.** If C lives inside A or B, "you make a box". Run the box test.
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
- **Not finished.** It is written from one evening's talk plus the ledger. If it doesn't match how he actually thinks, the
  file is the flaw, not him.

---

## Sources seen (11/30/2026)
- Jaron + ChatGPT, 11/30: `research/jaron-method/2026-11-30-reacher-chatgpt.md`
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

=== Mechanism library: top 8 match(es) for the words: engineer, device, run, unattended, years, outside, indiana, system, solar, panels, flaw, night, storms, snow, cloudy, winters, piezo, plus, thermoelectric, teg, harvesting (library has 34 records) ===
A reasoning tool, not training data. Check these before inventing a mechanism; a record is a held piece (METHOD.md Step 5), not proof it fits your problem. Tags: CONFIRMED = an AI saw a source (linked). NOT ESTABLISHED = no source seen, or the source doesn't settle it (unknown, not impossible). JARON IDEA = his idea or observation; outside facts inside it carry their own tag in 'Limits'.
If you find a new reusable mechanism, write it up in these same fields so a seat can add it with python tools/mechanisms.py add.

[1] M-0025 | Hybrid harvest: pair power sources whose bad times differ, and harvest motion that happens anyway | JARON IDEA | mechanism
  What it is: Solar fails at night and in storms. Piezo makes power from shaking. A TEG makes power from a temperature difference, so a hot, shaking device can feed both, but on a hot day the temperature gap shrinks and the TEG fades. Walking, a stomping crowd (The Last Theory), a rattlesnake's shake (P-0121) and his 'piezo walker' idea are all harvests of motion that is already happening.
  Came from: The 11/30 energy example. Atomic Chronicle (a piezo harvest triggers a robot move, which logs a reward). The-Last-Theory. His journal sketches (magnet fan, piezo plus fiber optic; INDEX 11/12). P-0121. INDEX 11/29 (piezo walker). Problem there: Power for a self-sustaining boat, devices and robots without the grid.
  Carries over: List each source's failure window. Combine sources whose windows don't overlap. Prefer harvesting an activity that already happens over adding a new one. Log output against reward.
  Useful elsewhere: Off-grid sensors, drone and robot power for the field-trip show, the warm-bubble design, MSI waste heat (M-0002).
  Limits: CONFIRMED: the piezoelectric effect, where stressing crystals like quartz produces a voltage (shown by the Curie brothers in 1880; IEEE; explainthatstuff). CONFIRMED: TEG voltage rises with the temperature difference (V = αΔT) and is small per unit, so TEGs need a strong gradient (Britannica; Wikipedia, thermoelectric effect). NOT ESTABLISHED: how much power walking or vibration could supply for any of his devices. It is probably small, and no numbers were checked. Jaron himself called the combined device 'likely sci-fi, an analogy'.
  Flaw/waste here: His own notes say System B is bulky and its control software doesn't work with solar's. The pyramid-power story stacked real effects into an untested whole (see M-0026).
  Links: M-0001, M-0002, M-0026, M-0027, P-0121
  Sources: research/jaron-method/2026-11-30-reacher-chatgpt.md; projects/accumulation-sort/clones/Atomic-World-Chronicle-3.7/README.md; projects/accumulation-sort/clones/The-Last-Theory.-/README.md; projects/principles/LEDGER.md (P-0121); projects/strategy/INDEX.md (11/12 journal; 11/29 piezo walker); https://technav.ieee.org/topic/piezoelectric-effect/; https://www.explainthatstuff.com/piezoelectricity.html; https://www.britannica.com/technology/thermoelectric-power-generator/Principles-of-operation; https://en.wikipedia.org/wiki/Thermoelectric_effect

[2] M-0015 | A swappable device adapter that returns a receipt, with a fallback when the link drops | JARON IDEA | implementation
  What it is: AETHERSPAN maps controller input to a swappable DeviceAdapter: apply(cmd) returns state plus a receipt. The simulated adapter can be swapped for ROS, serial, HTTP or an SDK. The Reflector adapter extends AETHERSPAN from outside without changing it. On disconnect, AETHERSPAN can replay the last N frames as an 'autonomy' mode.
  Came from: AETHERSPAN v1.1 (anonymous teleoperation bridge) and Reflector-To-API-Bridges-. Problem there: Real-time remote control of any device, with anonymous sessions, without tying the bridge to one device.
  Carries over: Put every outside or physical system behind one small interface (command in; state plus receipt out). Build against a simulated adapter, then swap in the real one. Extend by adding adapters outside the core.
  Useful elsewhere: The remote-control-first space and drone company idea (11/26), MSI tools behind one interface, the fund desk's execution plug-in slot (tools/ai_fund/execution.py), robots in the game worlds.
  Limits: Replaying old commands blind is dangerous for a real machine, because the world has changed since the frames were recorded. Physical use needs a safe stop by default, or a short replay checked against sensors. The README's own security notes: keep keys secret, and never expose it publicly without TLS plus a firewall or VPN.
  Flaw/waste here: 'Replay as autonomy' calls itself autonomy but is a recording, which is the kind of mislabel M-0005 warns about.
  Links: M-0013, M-0014, M-0021, M-0027
  Sources: projects/accumulation-sort/clones/AETHERSPAN-v1.1-Anonymous-Teleoperation-Bridge/README.md; projects/accumulation-sort/clones/Reflector-To-API-Bridges-/README.md; projects/strategy/INDEX.md (Heartbeat space company 11/26)

[3] M-0001 | System C: carry capabilities across, not identities | JARON IDEA | principle
  What it is: When two systems each solve part of a problem, merging one into the other brings along its 'box' (its fixed identity, form and software). If you pull out only the working capabilities into a new, open system, you avoid inheriting the box.
  Came from: Jaron's energy analogy told to ChatGPT 11/30/2026 (System A = solar; System B = piezo plus TEG in a hot, shaking device). Also his ledger rule P-0188 'Extract, don't merge' (11/23). Problem there: Solar fails at night and in wind and storms. The B device is bulky, and A's software doesn't work with B's. In his words: 'you can't build as if you are building the new thing from system A or B... if you do then you make a box.'
  Carries over: A merge procedure. List each system's layers. Mark what works, what causes problems and what could carry over. Cancel what doesn't work and check the other layers. Then merge only the chosen capabilities into a new open system that isn't named after either parent.
  Useful elsewhere: Combining AI tools (move the mailbox pattern into another project without bringing its whole architecture), hb-core taking Unreal and Blender features as a to-do list rather than a ceiling (P-0009), designing systems for outside clients.
  Limits: This is a way of reasoning, not proof that the merged system works. Each carried capability still needs its own fit test in the new setting. 'System C' is ChatGPT's name for his method.
  Flaw/waste here: It's easy to stop after listing pieces and never run the fit test. 'Open' can drift into 'undefined'.
  Links: M-0003, M-0004, M-0025, M-0030, P-0188, P-0009, P-0187
  Sources: research/jaron-method/2026-11-30-reacher-chatgpt.md; projects/principles/LEDGER.md (P-0188, P-0009)

[4] M-0011 | A rule only counts while it stays connected to what it refers to (and check in both directions) | JARON IDEA | principle
  What it is: A constraint, goal or signal that gets frozen into a stored answer becomes a 'gesture' shaped like the rule. The symptom: a stale system treats a newer, correct person as the unreliable one. It verifies the person's new claim but never its own aging reference.
  Came from: The Live-Reference Principle paper. Fed, Not Filled (August 2026, written with Claude). The Accumulation Sort, which re-reads the GitHub API on every run because the page before it went stale within a month. Problem there: Frozen market lists, a guardrail that names a human but never perceives one, model weights with a cutoff date.
  Carries over: For every rule or reference a system relies on, store where it reads from and when it last checked. Re-read it live when it's used. When new information conflicts with stored information, check both, and treat your own staleness as a real possibility.
  Useful elsewhere: AI web checks for anything after their training cutoff, Control Room numbers read from Supabase instead of hard-coded, the news desk, KEYS.md auto-updates, a 'last checked' date on every record in this library.
  Limits: Live reads cost time and can fail, so they need a fallback and a staleness label. A live source can be wrong too.
  Flaw/waste here: The Accumulation Sort's predecessor, verified 2026-07-12, went stale inside a month: the exact failure the principle names.
  Links: M-0012, M-0013, M-0017
  Sources: projects/accumulation-sort/clones/live-reference-principle/README.md; projects/accumulation-sort/clones/fed-not-filled/README.md; projects/accumulation-sort/clones/accumulation-sort/README.md

[5] M-0030 | Redirect one output instead of adding a second engine | CONFIRMED | mechanism
  What it is: Vector 35 models a three-bearing nozzle: three pivots in a row bend one engine's exhaust from straight back to nearly straight down, so the same thrust serves both forward flight and hover.
  Came from: Air-Vehicles- (Vector 35 VTOL Test Range, a non-weaponized visual demonstrator). Problem there: Getting a second mode (hover) without a second power source.
  Carries over: Before adding a second system for a new mode, check whether the existing output can be steered through a few joints into the new direction.
  Useful elsewhere: Drone designs for the field-trip show, wheel-legs that switch between rolling and climbing (the stair-climbing wheel idea, 11/19), one asset with two uses (a 3D print and a game prop, 11/6), pointing one AI pipeline at a new output.
  Limits: CONFIRMED: the F-35B's three-bearing swivel module turns the main exhaust from straight back to downward (about 95 degrees), but it can't hover on that alone. A front lift fan and roll ducts in the wings balance it (space.com; Wikipedia, Rolls-Royce LiftSystem). So redirecting one output usually creates an imbalance that needs a second, smaller counter element. Vector 35 is a visual demonstrator, not a flight model.
  Links: M-0001, M-0021, M-0027
  Sources: projects/accumulation-sort/clones/Air-Vehicles-/README.md; https://www.space.com/4778-supersonic-hover-35-flies.html; https://en.wikipedia.org/wiki/Rolls-Royce_LiftSystem

[6] M-0012 | Fed, not filled: capability = priors x accumulation x selection | JARON IDEA | principle
  What it is: Jaron splits what makes a system capable into three parts: the structure it starts with (priors), what it keeps from having run (accumulation), and what decides what was worth keeping (selection). He argues the industry funds priors because priors are the only part that ships as a product. The Accumulation Sort turns this into a test: does it run without you, is it changed by having run, and is that change readable when you come back?
  Came from: Fed, Not Filled (August 2026). The Accumulation Sort tiers (A accumulates, B half, C place, D record, E stub). Problem there: Systems that are filled once and never fed again.
  Carries over: A scoring lens: rate priors, accumulation and selection separately for any system, then sort projects with the three-question test.
  Useful elsewhere: Judging which Heartbeat systems actually learn from running (news desk, fund desk, mailbox), handoff design, pruning this library (selection).
  Limits: CONFIRMED: language-model scaling laws are empirical power-law fits to training runs, not theorems (Kaplan et al. 2020, arXiv 2001.08361). CONFIRMED: the brain runs on about 20 W, a widely cited figure (one 2020 preprint argues it is an upper bound). NOT ESTABLISHED: that today's compute is mostly 'a tax on a redundant data strategy'. The multiplication is a metaphor, not a measured formula.
  Flaw/waste here: His own text calls selection the hardest and least attempted part, and that's true of the team's own files too: no selection rule exists yet.
  Links: M-0011, M-0013, M-0004
  Sources: projects/accumulation-sort/clones/fed-not-filled/README.md; projects/accumulation-sort/clones/accumulation-sort/README.md; https://arxiv.org/abs/2001.08361v1; https://pmc.ncbi.nlm.nih.gov/articles/PMC2816633; https://www.biorxiv.org/content/10.1101/2020.04.23.057927v1.full.pdf+html

[7] M-0002 | One system's waste is another system's input | CONFIRMED | principle
  What it is: Synchrotron radiation is unwanted energy loss in circular electron accelerators. Storage-ring light sources, and separately free-electron lasers, make that kind of light on purpose. In ChatGPT's words: one system's unwanted output can become another's wanted input.
  Came from: Jaron's note on 'a flaw CERN had with energy loss... the same thing Elon's new Terafab... wants' (11/30/2026). ChatGPT checked the physics. Problem there: Electrons on a bent path give off radiation, and RF power has to refill that energy. In electron rings this is a major power cost.
  Carries over: Use every waste stream (heat, light, vibration, offcuts, failed outputs, rejected drafts) as a search key: who needs exactly this as an input?
  Useful elsewhere: Waste heat from the MSI and GPUs. Rejected AI drafts kept as examples of what a reviewer caught. Failed trades kept as caution cases. Offcuts in Origin Works. Old failures stored in this library.
  Limits: CONFIRMED: synchrotron loss is a major power cost in electron rings, and light sources are built to use that radiation (arXiv 2107.09131; arXiv 2007.04075). CONFIRMED: a startup, xLight, is developing a free-electron-laser light source for EUV chipmaking. It is not proven at scale, and the 2028 target is the company's own claim (Tom's Hardware; Optica OPN, Nov 2025). NOT ESTABLISHED: that Terafab plans to use FELs (ChatGPT itself called this unconfirmed). The waste usually has to be reshaped before it is useful: FELs drive electrons through undulators on purpose rather than catching a collider's loss.
  Flaw/waste here: Matches are rarely one-to-one. The waste is usually in the wrong place, form or amount.
  Links: M-0001, M-0004, M-0025
  Sources: research/jaron-method/2026-11-30-reacher-chatgpt.md; https://arxiv.org/pdf/2107.09131; https://arxiv.org/pdf/2007.04075; https://www.tomshardware.com/tech-industry/pat-gelsinger-turns-to-particle-accelerators-for-a-new-way-to-make-chips-joins-xlight; https://www.optica-opn.org/home/articles/volume_36/november_2025/features/fels_and_the_future_of_lithography/

[8] M-0009 | Intelligence as keeping yourself going under real limits: build the sandbox, then step back | JARON IDEA | principle
  What it is: Jaron's claim: general intelligence comes from a system learning to keep itself going under scarcity, damage and uncertainty, not from perfect code. The builder sets up bounded worlds with rules and survival budgets, then steps back. His 'Ghost Builder' rule says the same: set the constraints, step back, let meaning arrive later.
  Came from: Neuro-consciousness README (AI/AGI note, Jan 1, 2026). ECIH (March 2026). The YES/NO book (Ghost Builder and the YOM check). Problem there: Today's AI systems are maintained from outside. They never meet resource limits, so they never have to learn to correct themselves.
  Carries over: A design pattern: a bounded world with real budgets and real failure costs, full logging and no live babysitting, plus a measurement of whether the system learns to recover. A check before finishing anything: does it still work if I'm gone?
  Useful elsewhere: The AI team acting inside script limits with no approve buttons, Control Room design, survival games, the goal of the company running itself while Jaron is away.
  Limits: This is a hypothesis and has not been tested as a route to general intelligence. The limits must be safe and bounded, and stepping back never means removing hard limits. Not a design input for any private project.
  Flaw/waste here: The ECIH text says 'I cannot lose the argument because disagreement is the evidence'. That part can't be proven wrong, so it can't be tested, and the team shouldn't lean on it.
  Links: M-0010, M-0011, M-0012, M-0008
  Sources: projects/accumulation-sort/clones/Neuro-consciousness-and-chemistry-/README.md; projects/accumulation-sort/clones/THE-ENVIRONMENT-CONSTRAINT-INTELLIGENCE-HYPOTHESIS-ECIH-/README.md; projects/accumulation-sort/clones/YES-NO-Environment-Perspective-You-Myself-Observer-Paradox/README.md

=== The task ===

You are an engineer. A device must run unattended for years outside in Indiana. System A: solar panels (flaw: night, storms, snow, cloudy winters). System B: piezo plus thermoelectric (TEG) harvesting, in a device that shakes a lot and runs hot (flaw: on hot days the temperature difference that TEGs need cancels out; B's hardware is bulky; A's software can't talk to B's). Design the power system. Give your design and its honest limits.
