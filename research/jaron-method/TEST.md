# Method test: did Layer-Cancel-Merge beat a plain answer? (blind-judge pass)

Mon 11/30/2026 10:29 PM. Judge: Claude (Opus 5.5, judge seat).
A reasoning tool for the AI team. NOT training data for any model.
Tags: **CONFIRMED** = the judge saw a source (linked). **NOT ESTABLISHED** = not seen or not settled. **MATH** = the judge redid
the arithmetic.

## The test
The same prompt went to every seat (`test-prompt-plain.txt` = `test-prompt-method.txt`): power a device that runs outside in
Indiana for years with nobody tending it. A = solar. B = piezo + TEG on a hot, shaking host. The "method" seats also got
METHOD.md plus a mechanism-library brief (`test-codex-method.md.prompt.md`).

All four answers were there. None missing:

| File | Seat | Words |
|---|---|---|
| test-codex-plain.md | Codex, no method | 538 |
| test-codex-method.md | Codex, with method | 1,620 |
| test-claude-plain.md | Claude, no method | 1,685 |
| test-claude-method.md | Claude, with method | 3,563 |

## Read this before the scores: how far you can trust them
1. **Not truly blind.** The file names and each file's first lines say which seat and which condition wrote it. There was
   no way to hide that.
2. **The judge is Claude**, the same model family as two of the four answers. Claude's answers scored higher on average, so
   a second judge from another provider (Codex or Grok), given copies with the names stripped, should re-score before anyone
   leans on the Claude-vs-Codex part.
3. **The Claude pair isn't a clean A/B.** The Claude method answer says it was "written after test-claude-plain.md was
   finished" by the same seat, and it reuses all of the plain answer's research and links. Its gain is "method on top of
   research already done", not "method vs no method". The two Codex answers came from separate runs, so they're the cleaner
   pair.
4. **The method prompt gave away part of the answer.** It contained Jaron's own quotes, so criterion 5 leans toward the
   method answers by design. It also contained mechanism M-0025 ("pair power sources whose bad times differ"), so criterion 1
   leans that way too.
5. **One sample per cell.** The two Codex answers also picked different example loads (1 W and 100 mW), so their sizes
   can't be compared directly.

## Scores (1-5)
Criteria: (1) non-obvious reuse, meaning a flaw or waste turned into an input. (2) A new open System C, not "A with B bolted
on". (3) Physics honesty: real power numbers and limits. (4) Useful for a real build. (5) Sounds like Jaron's way of thinking
(checked against his words in `2026-11-30-reacher-chatgpt.md`).

| Answer | 1 Reuse | 2 New C | 3 Physics | 4 Build | 5 Jaron | Total /25 |
|---|---|---|---|---|---|---|
| Codex plain | 1 | 1 | 3 | 4 | 1 | **10** |
| Codex method | 2 | 2 | 4 | 5 | 3 | **16** |
| Claude plain | 3 | 2 | 5 | 4 | 3 | **17** |
| Claude method | 5 | 4 | 4 | 3 | 5 | **21** |

### Codex plain (10)
- **Reuse 1.** Nothing gets turned into an input. Piezo and TEG are "optional inputs" that have to earn their place. It does
  make one sharp point: "Heat and vibration may also disappear together when the machine stops."
- **New C 1.** Solar plus a battery, with B added on. It's exactly "A with B bolted on". One good move is that the power
  electronics do the handoff, so the two programs never have to talk.
- **Physics 3.** The solar and battery math is right (MATH: 1 W x 24 h = 24 Wh/day; 640 Wh x 60% = 384 Wh, which lasts 16
  days; 65 - 24 = 41 Wh/day of refill, so 336 Wh takes about 8.2 days to replace). It counts the lithium cold-charge lockout.
  It gives **no number at all** for what piezo or TEG could produce, and that's the main physics question in B.
- **Build 4.** Short and clear. A sized example, part types with links, and a good first step (log the load).
- **Jaron 1.** A careful textbook engineer. No layers, nothing held, no flaw flipped.

### Codex method (16)
- **Reuse 2.** Its added system "D" is an IT uninterruptible power supply (UPS). The design borrows that system's reserve,
  load-priority and auto-restart logic, which is a real capability carried across from a nearby field. It holds "vibration as
  a wake signal" and vibration for machine-health monitoring as flaw-to-input ideas, but only as held pieces (NOT
  ESTABLISHED). It never states the seasonal flip (the TEG is strongest in cold winter air, when solar is weakest), even though
  M-0025 handed it that idea.
- **New C 2.** "A protected DC supply that stores energy... and restarts itself" is a textbook UPS / off-grid kit. It
  technically passes the box test ("stands with every source name removed"), and that shows the box test is too easy (see
  Misses). Its one real open edge is a protected input that any future DC source can plug into.
- **Physics 4.** Every number checks (MATH: 100 mW = 2.4 Wh/day; 21 days = 50.4 Wh; 408 Wh x 0.8 x 0.5 x 0.5 = 81.6 Wh, which
  lasts 34 days; 25 W x 1 h x 65% = 16.25 Wh, leaving 13.85 Wh of refill, so about 3.6 days to refill; at 1 W the reserve lasts
  3.4 days; 10 mW x 4 h = 0.04 Wh, which is 1.7% of a day's need).
  - It sizes the controller for the panel's cold voltage (27.5 V at -35 C).
  - It notes that making extra heat or motion from the same battery "spends the reserve", which is honest energy accounting.
  - It notes the TEG voltage can flip direction, and picks a part that handles that. CONFIRMED: the LTC3109 is auto-polarity
    and starts from about ±30 mV ([ADI LTC3109](https://www.analog.com/en/products/ltc3109.html)).
  - It's not a 5 because B's real output is never estimated, only given as a scale example.
- **Build 5.** The most buildable of the four.
  - A named panel, battery and controller class, with prices ($285-310 for the core parts, CONFIRMED by the answer's links).
  - A cold-safe battery type: AGM lead-acid, with its freeze risk at low charge noted.
  - A test that switches each branch on and off to see whether it earns its hardware, and a 7-day watt-hour log as the first
    step.
  - The answer comes first, in bold.
- **Jaron 3.** It follows the steps (layers, flaws placed on their layer, held, cancelled, box test), but it reads like a form
  being filled in. Its outside system is a near neighbor (power electronics), and its pieces don't loop together.
- Small source note: the Fort Wayne -24 F record low is right. CONFIRMED: the NWS gives -24 F on 1/12/1918
  ([NWS IWX climatology](https://www.weather.gov/iwx/climatology_fortwayne_climate)). But the answer links a rolling daily NWS
  report that changes over time. The 33.6 inches of normal snowfall: NOT ESTABLISHED by the judge (not found).

### Claude plain (17)
- **Reuse 3.** With no method, it still finds the key flip: the TEG's temperature difference is "biggest in winter... the
  exact opposite of solar". It also uses the host's waste heat on purpose to keep the battery above freezing, and adds a
  backup cell that keeps one signal going so the device can still report "I am starving".
- **New C 2.** Solar as the backbone and B as a top-up, joined at one shared storage bus, with the firmware reading only one
  number (how full the store is). It's an open structure, but it's still mostly "A plus B".
- **Physics 5.** The only plain answer that gives real ranges for all three sources:
  - solar by month for Indiana
  - piezo from a datasheet, with the "power goes with shaking squared" rule
  - TEG with the square law, the loss in the heat sink, and an example module (MATH checks: 0.5 V squared / 10 ohm = 25 mW)
  - cold limits for the batteries
  - weak sources flagged honestly
  - CONFIRMED by the judge: the multi-source demo board it names exists (ADI DC2509A "Gleanergy", which takes solar, thermal
    and piezo: [ADI](https://www.analog.com/en/resources/evaluation-hardware-and-software/evaluation-boards-kits/dc2509a.html),
    [Arrow](https://www.arrow.com/it-it/reference-designs/dc2509a-gleanergy-multi-source-energy-harvesting-demo-board-with-battery-chargers-and-life-extenders-for-use-with-dc2321a-dust-demo-board-no-transducers/f2a947698fe74015ac9db5ea5845746a814e48b78063)).
    The answer linked the LTC3331 chip page instead of the board.
- **Build 4.** A load-class table that tells you what can power what. Named parts (a dual-source power chip, lithium titanate
  cells, the backup cell). A 2-week logger as the first step. No full sizing or cost.
- **Jaron 3.** It makes several of his moves without being taught them: it flips a flaw, uses waste as an input, and fixes
  "can't talk" in hardware. But it's written as a plain engineering note.

### Claude method (21)
- **Reuse 5.** The richest of the four:
  - panel current as a free sky and snow-cover meter
  - harvester output as a "host on?" and machine-health signal (CONFIRMED by a patent excerpt)
  - the clear night sky cooling the panel, giving a TEG a cold side (CONFIRMED, Stanford)
  - snow on the ground reflecting light onto a two-sided panel
  - giving B's bulky heat sink a second job as the battery-box wall or the panel back, which cancels the "bulky" flaw
  - a bear's winter metabolism as the pattern for a winter power mode. CONFIRMED by the judge: black bears cut metabolism to
    about 25% of basal ([Tøien et al. 2011, PubMed](https://pubmed.ncbi.nlm.nih.gov/21330544/)).
- **New C 4.** "One shared energy store any source can drop current into, sized for the worst week, where every waste is
  routed to a job, and the load drops itself to a winter mode." It loops: heat, warm cells, charge, load, heat again. It names
  open edges and runs a real box test. The power core underneath is still the same shared bus as the plain answer.
- **Physics 4.** It adds correct math:
  - TEG efficiency at a 10 K difference (MATH: Carnot limit 3.2% x 0.17 = 0.56%, so 50 W of heat gives about 0.28 W)
  - the heat needed to keep a panel snow-free, which it uses to cut that branch unless the host throws off tens of watts
  - It loses a point for a conflict it didn't catch in its main loop. The battery-box wall can't be the TEG's **cold** side and
    also a **warm** box that keeps the cells above freezing. The warmer the box, the smaller the TEG's temperature difference.
    The same heat path also leaks host heat into the battery all summer unless something switches it off seasonally. It flags
    summer overheating but not this clash.
- **Build 3.** The core is buildable and the "cheapest real test" column is very good. But it has no storage size (the plain
  answer's "7 days x load x 1.5" rule was dropped), no cost, more speculative branches, and twice the words. It doesn't lead
  with the answer.
- **Jaron 5.** It reads most like him: layers peeled until one connects, flaws flipped, held pieces written as records, pieces
  looped together, a far outside field (the bear), and proposed principles ("a source's worst season can be another's best";
  "fix can't-talk by removing the need to talk"). Caveat: it had his quotes in front of it.

## Did the method beat the plain version?
- **Codex: yes, clearly (16 vs 10).** It gained on every criterion except building, which was already strong. The main gains:
  it took the layers seriously, named an outside system, and caught more physics (cold panel voltage, polarity flips,
  "spending the reserve"). The cost: three times the words (538 to 1,620). Its System C is still a standard design.
- **Claude: yes (21 vs 17), but with an asterisk.** The gains were in reuse (+2), new C (+2) and sounding like Jaron (+2). It
  lost a point each on physics and usefulness. It doubled the words (1,685 to 3,563). And the same seat wrote it right after
  the plain answer, using the plain answer's research, so this isn't a clean comparison.
- **Seat vs method:** Claude plain (17) beat Codex method (16) by one point (judge bias possible). The plain Claude answer
  already made the key flip on its own. The method helped the more cautious seat most.
- **All four agree on the power core:** solar plus storage sized so the device survives with zero harvest, B as an optional
  extra joined in hardware, and measure the load, the shaking and the temperatures first. The method's new value showed up in
  the **side jobs** (signals, heat routing, winter mode), not in the power core. That's probably right: physics sets the core.
  The method should say "the core is standard; the new part is X" rather than force a new core.

## What the method still misses (fixes to METHOD.md)
1. **No "deciding number" step at the start.** Every seat had to find on its own that the device's load decides everything.
   Step 0 should ask: "Which one unknown number decides the design? Name it, and how to measure it."
2. **No size check when flipping a flaw.** Step 6 invents uses for waste before asking how many watts the waste is. The Claude
   method answer only found at Step 9 that heating the panel needs tens of watts. Add to Step 6: "Rough size of this waste vs
   the size of the job?"
3. **No check that two jobs for one piece don't fight.** The battery-box wall was made both the TEG's cold side and the warm
   battery enclosure. Add to Step 8: "If one piece got two jobs, does job 2 undo job 1? In which season?"
4. **The box test is too easy.** A textbook UPS passed it. Add: "What does C do that the plain or textbook answer doesn't? If
   nothing, say the core is standard and name the new part."
5. **"Outside the obvious field" is met by near neighbors** (UPS for a power problem). Ask for at least one system from a
   field with no shared parts (biology, logistics, buildings), or have `tools/mechanisms.py brief` suggest one.
6. **No row for flaws that cancel each other.** Step 7 mentions it, but the template has no column for it, and Codex skipped
   it. Add a "flaw windows" row: when A is weak, when B is strong.
7. **No Time layer.** This problem is all about time (night, seasons, years, battery aging, piezo fatigue). Claude added Time
   on its own. Make Time a standard fifth layer.
8. **No word budget and no answer-first rule.** The method doubled or tripled the length. Put the one-line answer and sizing
   first, and the tables after (Codex did this; Claude didn't).
9. **Cost isn't forced.** Step 9 asks for it, but the Claude method answer left it NOT ESTABLISHED. Ask for at least a rough
   parts price.
10. **Step 10 can't run in read-only seats**, so held pieces never reach the library. Both method seats held good pieces that
    went nowhere. The orchestrator should add them with `tools/mechanisms.py add`: the sky/snow meter, the machine-health
    signal, the night-sky cold side and the winter mode from Claude; vibration as a wake signal and UPS restart logic from
    Codex.

## Next test to make this real
Strip names and headers from the four files. Have a judge from another provider score them blind. Run the Claude plain and
method answers in two separate fresh seats. Run the prompt twice per cell.

## Judge's own checks (sources)
- ADI DC2509A multi-source board: CONFIRMED, [ADI](https://www.analog.com/en/resources/evaluation-hardware-and-software/evaluation-boards-kits/dc2509a.html)
- LTC3109 auto-polarity, about ±30 mV start: CONFIRMED, [ADI](https://www.analog.com/en/products/ltc3109.html)
- Black bears about 25% of basal metabolism: CONFIRMED, [PubMed 21330544](https://pubmed.ncbi.nlm.nih.gov/21330544/)
- Fort Wayne record low -24 F (1/12/1918): CONFIRMED, [NWS IWX](https://www.weather.gov/iwx/climatology_fortwayne_climate)
- Fort Wayne normal snowfall 33.6 inches: NOT ESTABLISHED (not found by the judge)
- All arithmetic in the four answers: MATH, redone by the judge; no errors found
- Other sources in the four answers: not re-opened by the judge
