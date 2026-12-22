# Mechanism library (for Jaron's Layer-Cancel-Merge method)

Made by `tools/mechanisms.py` from `mechanisms.jsonl` (last written 2026-12-21). **Don't edit this page by hand:** add a record with `python tools/mechanisms.py add --json '<record>'` (or `--file`) and this page rewrites itself.

**What it is:** the shelf for METHOD.md Step 5 (hold pieces that have no use yet) and Step 6 (one system's flaw or waste can be another's input). A TOOL for the AI team's reasoning. **It is NOT training data for any model.**

**Tags:** CONFIRMED = an AI saw a source (linked). NOT ESTABLISHED = no source seen, or the source doesn't settle it (unknown, not impossible). JARON IDEA = his idea or observation; outside facts inside it carry their own tag in 'Limits'.

**Use it:** `python tools/mechanisms.py search <words>` | `brief <words>` (paste-ready for any AI) | `flaws` | `show M-0002` | `list --layer principle`. Old seed ids (JM-02, M-001) still work with `show`.

**81 records.** By layer: principle 29, mechanism 31, implementation 8, environment 8, time 5. By status: CONFIRMED 21, NOT ESTABLISHED 1, JARON IDEA 59.

## Principle (29)

| ID | Mechanism | Status | What carries over | Waste -> input | Old id |
|---|---|---|---|---|---|
| M-0001 | System C: carry capabilities across, not identities | JARON IDEA | A merge procedure. List each system's layers. Mark what works, what causes problems and what could carry over. Cancel what doesn't work and check the other layers. Then merge only the ... |  | JM-01 |
| M-0002 | One system's waste is another system's input | CONFIRMED | Use every waste stream (heat, light, vibration, offcuts, failed outputs, rejected drafts) as a search key: who needs exactly this as an input? | yes | JM-02 |
| M-0003 | Find which layer failed before throwing the idea out | JARON IDEA | A failure-sorting step. Tag each failure with the layer it lives in. If only the build or the setting failed, keep the principle and try a different build or setting. |  | JM-03 |
| M-0005 | A thing's name, its current job and its possible job are three separate facts | JARON IDEA | For any object or system, write three lines: its name, its present function, its possible functions. Judge by function, not by label. |  | JM-05 |
| M-0009 | Intelligence as keeping yourself going under real limits: build the sandbox, then step back | JARON IDEA | A design pattern: a bounded world with real budgets and real failure costs, full logging and no live babysitting, plus a measurement of whether the system learns to recover. A check before ... |  | JM-09 |
| M-0010 | Pair a making force with a testing force | JARON IDEA | Staff every build with a maker and a breaker whose job is to find what's wrong. The tension between them drives the work. |  | JM-10 |
| M-0011 | A rule only counts while it stays connected to what it refers to (and check in both directions) | JARON IDEA | For every rule or reference a system relies on, store where it reads from and when it last checked. Re-read it live when it's used. When new information conflicts with stored information ... |  | JM-11 |
| M-0012 | Fed, not filled: capability = priors x accumulation x selection | JARON IDEA | A scoring lens: rate priors, accumulation and selection separately for any system, then sort projects with the three-question test. |  | JM-12 |
| M-0017 | Keep how-sure tiers apart, and protect the one new piece | JARON IDEA | Tag every claim with its tier and how deep the check went. Name the single new element so summaries can't flatten it. When tiers get blended, separate them again: 're-separating these ... |  | JM-17 |
| M-0018 | Grow the conditions, then study what grew | CONFIRMED | For anything you grow (worlds, agents, simulations), plan from the start how you'll probe and study what forms. Don't assume. |  | JM-18 |
| M-0023 | Forecast in both directions and write down what would prove you wrong | JARON IDEA | For any forecast, write the opposite case beside it and list what would prove each wrong. Watch how usage is spread across users, not just the average. |  | JM-23 |
| M-0024 | Ask who wasn't in the room when the rules were made | JARON IDEA | For any rule or system design, list who it binds, who wrote it and who was absent. Judge it by what it targets and what it does, not by guessed motives. |  | JM-24 |
| M-0026 | Check whether you're forcing your own era's units onto the problem | JARON IDEA | When an explanation keeps needing extra parts, ask whether the frame is just your own era's vocabulary. Restate the problem in the original users' terms before adding pieces. |  | JM-26 |
| M-0027 | Change the interface so the wrong or feared move becomes workable or impossible | CONFIRMED | Redesign who or what touches the risky thing, and through what interface. Make the wrong orientation impossible instead of writing a warning about it. |  | JM-27 |
| M-0028 | Stay open, then commit with reasons | JARON IDEA | Record the reasoning, not just the choice. Allow an open state with an end point, then commit using the exercise's five parts: choice, reason, first step, blind spot, rewrite. |  | JM-28 |
| M-0031 | Synchrotron radiation: the energy a circular electron collider loses | CONFIRMED | A very bright, tunable light source you get by bending or wiggling an electron beam. | yes | M-001 |
| M-0038 | Bear-style winter mode: drop to a planned low mode when the store runs low | CONFIRMED | When the store runs low, drop to a planned low mode that keeps only the core jobs alive, then come back on its own when the store recovers. Store in the good season, spend slowly in the bad ... |  |  |
| M-0047 | Break it before reality does: rank the failures and turn them into design requirements | JARON IDEA | Attack the design on purpose, then keep going: 'Do not stop at criticism; convert important failures into design requirements.' 'Preserve the original goal even when the implementation must ... |  |  |
| M-0048 | Keep it a conjecture until one of four exits | JARON IDEA | Give every held piece and every System C a status with named exits, so nothing gets dropped as 'impossible' or promoted to 'works' without one. Plus its build rule: 'A discovery engine ... |  |  |
| M-0049 | Defaults are not limits: ship a working default and label it as one | JARON IDEA | Ship a default that works as is, say what it was set for, and leave every piece swappable. That keeps a system open without leaving it undefined. |  |  |
| M-0050 | The double-check restarts on any find (the fryer rule) | JARON IDEA | A stopping rule for checking: done = one full pass with zero finds, not "looks fine". Plus telling fresh residue from old (time of arrival), which tells you the cause. |  |  |
| M-0051 | Energy carries more than power (his early hypothesis) | JARON IDEA | Ask what the energy flow itself could carry or keep, not only what the designed circuit computes. | yes |  |
| M-0052 | Test whether our own rule made the problem | JARON IDEA | Find the promise the rule was meant to keep. In a safe example, vary just the rule and test both the original promise and the new problem. | yes |  |
| M-0054 | Let the next builder show a use you missed | JARON IDEA | Share a reusable piece and the steps that got it working. Look for what someone with different means changed, then learn from the difference. | yes |  |
| M-0063 | Keep the cross-check and take out the rivalry | JARON IDEA | Keep a record of each disputed claim, the correction and what remains open. Measure progress by problems resolved or time saved for the team. | yes |  |
| M-0064 | Separate what you know from what you fear | JARON IDEA | Name the uncertainty and the feeling separately. Write what is known, choose a step on that evidence and name the new observation that would change it. | yes |  |
| M-0065 | Walk the road between the endpoints | JARON IDEA | Trace a newcomer through every intermediate step before and after the change. Compare delays, requirements and places where they could get stuck. |  |  |
| M-0073 | Say it fresh, then trace it back | JARON IDEA | Describe the experience so someone without the old work can follow. Save that account. Then reopen the old work to check dates, recover reusable pieces and spot what changed. | yes |  |
| M-0080 | Let the pieces suggest a puzzle of their own | JARON IDEA | Lay out unrelated pieces before naming a project. Find a relationship that raises a new question, try a small version and keep the unused pieces available. Another builder can choose a ... | yes |  |

## Mechanism (31)

| ID | Mechanism | Status | What carries over | Waste -> input | Old id |
|---|---|---|---|---|---|
| M-0004 | Hold pieces that have no use yet, and let them collide | JARON IDEA | A store of orphan capabilities and failures, tagged by what they do rather than the field they came from, searched whenever a new problem arrives. Plus his rule: capture the collision fast ... | yes | JM-04 |
| M-0006 | Give an existing trusted network a new job | CONFIRMED | Before building new infrastructure, look for an existing trusted network whose parts (desk, identity check, receipts, branches) already fit, and add a job without changing what it is. |  | JM-06 |
| M-0007 | Read a system from how its things are arranged | JARON IDEA | Work out the actors and their conflicts from how their environment is arranged: where things cluster, where the style changes, and what sits in the seam between zones. |  | JM-07 |
| M-0013 | Append-only memory: add to the record, never overwrite it | CONFIRMED | Log every action as an appended, hashed record with its inputs, outputs, time and links. Derive the current state from the log. Never edit in place. |  | JM-13 |
| M-0014 | Independent worlds that connect through one shared log, with every feature optional | JARON IDEA | Keep domains independent (their own state and rules) and connect them only through logged cross-domain actions. Make each feature a switch, not a dependency. |  | JM-14 |
| M-0016 | Memory as an arrangement: meaning lives in how pieces relate, not in their order | JARON IDEA | Store items as linked nodes and retrieve them by walking the links. Always test against a plain linear list on recall and on damage. |  | JM-16 |
| M-0019 | Trust a result only after a blind, independent rerun | JARON IDEA | Make the code deterministic (fixed seeds). Run it on two independent executors that can't see each other. Throw out any number that can't be reconciled. 'A confident-looking result is not ... |  | JM-19 |
| M-0020 | Every made thing can answer 'where did this come from?' | JARON IDEA | Give every part a permanent ID that is never reused. Record each operation that changes it. Keep an assembly graph. Check conservation: what went in equals the pieces plus the waste. |  | JM-20 |
| M-0022 | Separate the shape from the skin | JARON IDEA | Keep one underlying model and swap interpretation layers (packs) on top. Or put an object's rules into its visible surface so people and machines can both read them. |  | JM-22 |
| M-0025 | Hybrid harvest: pair power sources whose bad times differ, and harvest motion that happens anyway | JARON IDEA | List each source's failure window. Combine sources whose windows don't overlap. Prefer harvesting an activity that already happens over adding a new one. Log output against reward. | yes | JM-25 |
| M-0029 | Withheld slot: show the shape, hold the content | JARON IDEA | When something can't be public, leave a visible marker that says what kind of thing is held and why, instead of deleting it or pretending it doesn't exist. |  | JM-29 |
| M-0030 | Redirect one output instead of adding a second engine | CONFIRMED | Before adding a second system for a new mode, check whether the existing output can be steered through a few joints into the new direction. |  | JM-30 |
| M-0033 | Free-electron laser (FEL) as an EUV chip-printing light source | CONFIRMED | One big accelerator could feed light to many scanners ('one sun, many tools'). It can also be tuned to shorter wavelengths (beyond-EUV). | yes | M-003 |
| M-0035 | Panel current as a free sky and snow meter | CONFIRMED | Any power source is also a sensor of whatever drives it. Compare its live output to what it should give right now; the gap is a free reading (snow, dirt, shade, cloud, a fault). | yes |  |
| M-0036 | A harvester's output doubles as a machine-health signal | CONFIRMED | Read a harvester's output as data, not only as power: 'is the host running?' and 'is the host changing?' | yes |  |
| M-0039 | Vibration as a near-zero-power wake signal | CONFIRMED | Let the event power its own alarm. A harvester too weak to run anything can still flip a device from asleep to awake, so sleeping costs nearly nothing until the thing you care about happens. | yes |  |
| M-0040 | Reserve, shed, restart: backup-power logic (the textbook neighbor design) | CONFIRMED | Load priority tiers, a protect floor, and an automatic restart with a gap: shed in order, keep the charge path alive, come back only when there is enough for a full boot and run. |  |  |
| M-0044 | Fix 'can't talk' by removing the need to talk: meet at one shared store | CONFIRMED | When two systems can't talk, find a layer below the software where they already speak the same thing (current, a file, a log, a queue) and meet there. Each keeps its own adapter; the shared ... |  |  |
| M-0045 | Last-gasp reserve: a separate store that only powers 'I'm failing' | CONFIRMED | Keep a small reserve that nothing else can drain, used only to report the failure. It is the difference between 'dead and silent' and 'dead, and said why'. |  |  |
| M-0046 | Close every run with 'What changed?' (a before-and-after record) | JARON IDEA | Write the starting view and confidence BEFORE the work, then after, and close with one line on what moved. It makes drift and false certainty visible and builds a calibration record over ... |  |  |
| M-0059 | Check what a disputed word points to | JARON IDEA | Quote the shortest disputed line. Replace the ambiguous word with its intended subject and ask whether the disagreement survives. | yes |  |
| M-0060 | Hide a return journey inside a stretch that matches | JARON IDEA | Join two stretches whose local views match. Preserve motion and direction across the join and let the next stretch lead somewhere different. | yes |  |
| M-0061 | Make a full round fair even when the stops are uneven | JARON IDEA | Require each kind once per round and tie each kind to its corresponding finish. Compare the full trip across players, including any queue. | yes |  |
| M-0066 | Recover the work while leaving the next person free to change | JARON IDEA | Pick a task the next reader should be able to resume. Save its evidence and where to look, then see what a fresh reader can recover. Leave old preferences open to review. | yes |  |
| M-0068 | Try a look-alike in the empty spot | JARON IDEA | Name what the slot needs. Try an analogous part from a distant field, even an impractical one. Record which properties turn out to be optional. | yes |  |
| M-0071 | Count the chances to match before calling it a pattern | JARON IDEA | Define the field, what counts as one event and the time window before looking. Count opportunities for a match and compare with a plausible chance or shared-source explanation. | yes |  |
| M-0072 | The box between two places can change shape | JARON IDEA | Separate the destination and the state carried across from the visible frame. Change the frame and retest the crossing in both directions. |  |  |
| M-0075 | Change only the words on one small task | JARON IDEA | Keep one asset, time allowance and judging list fixed. Vary the wording on fresh runs, then try the same versions on another model. Test longer tasks separately. | yes |  |
| M-0076 | Ask what the object would have seen | JARON IDEA | Use an object as the viewpoint. Establish when and where it existed, then reconstruct only what could have been in view. Mark what has to be imagined. | yes |  |
| M-0077 | Borrow several fields of view for one question | JARON IDEA | Bring together volunteered leads from different specialist feeds. Trace them to originals, remove repeated sources and check for connections that only appear across lists. | yes |  |
| M-0079 | Show the work nobody picked up | JARON IDEA | Record expected work, who actually did it and what remained. Compare the uncovered jobs with the extra work each person absorbed across shifts. | yes |  |

## Implementation (8)

| ID | Mechanism | Status | What carries over | Waste -> input | Old id |
|---|---|---|---|---|---|
| M-0015 | A swappable device adapter that returns a receipt, with a fallback when the link drops | JARON IDEA | Put every outside or physical system behind one small interface (command in; state plus receipt out). Build against a simulated adapter, then swap in the real one. Extend by adding adapters ... |  | JM-15 |
| M-0021 | Check against numbers, not against how it looks | JARON IDEA | Write the measurable facts down next to the thing. Ship a validator that returns the correction. Keep a deterministic test handle. |  | JM-21 |
| M-0034 | Does Terafab plan FEL lithography? (watch item) | NOT ESTABLISHED | Same as M-0033, at a scale where one shared accelerator might pay for itself. |  | M-004 |
| M-0042 | Let a part you already have be the heat sink, then check its two jobs don't fight | CONFIRMED | Before adding a part, see whether an existing part can take the job (cuts bulk). Then run the conflict check: does job 2 undo job 1, and in which season? |  |  |
| M-0062 | Keep showing the idea past the edge of the evidence | JARON IDEA | Mark the transition on the picture itself. Carry the label into later views so someone entering halfway can tell what is imagined. |  |  |
| M-0067 | Start with a picture when the pieces are unfamiliar | JARON IDEA | Show a concrete piece beside its symbol. Let the reader skip the picture or bring it back when a new part appears. |  |  |
| M-0070 | Let an ordinary task demonstrate the route it took | JARON IDEA | Use innocuous, authorized material for a real journey. Check arrival at the destination and show enough of the route for someone else to understand the collaboration. | yes |  |
| M-0081 | One world, many real pages (the seam) | JARON IDEA | Split a walkable world into zones; give each zone its own real web address. As the player moves, check which zone they stand in and quietly swap the address bar (no reload) once they are ... | yes |  |

## Environment (8)

| ID | Mechanism | Status | What carries over | Waste -> input | Old id |
|---|---|---|---|---|---|
| M-0008 | The setting changes how a mind works | CONFIRMED | Pick or design the setting for the kind of thinking a job needs. For AI agents, the setting is the prompt, tools and files around them, so test the same task in different setups. |  | JM-08 |
| M-0032 | Light sources began as 'parasites' on particle-physics rings | CONFIRMED | Use another machine's by-product before building your own. It is a cheap way to prove there is demand. Early users got about a million times more brightness than x-ray tubes gave. | yes | M-002 |
| M-0037 | A clear night sky is a free cold side | CONFIRMED | Anything facing a clear sky is a cold side at night. Pair it with a warm side (soil, a running machine, a building) for a small temperature difference. | yes |  |
| M-0041 | Snow on the ground is a mirror for a two-sided panel | CONFIRMED | Turn a bad-season condition into an input by facing a collector at the reflector, not only at the sky. | yes |  |
| M-0053 | Give experiments a separate place to fail | JARON IDEA | Give the experiment a copy of the starting material, a boundary and a return path for checked results. Keep the working original available. |  |  |
| M-0055 | Give people an outside door to a place they do not know yet | JARON IDEA | Give an existing audience a real piece to try and a clear way home. Look for later direct visits as well as immediate results. |  |  |
| M-0056 | Replace the missing view as well as the missing worker | JARON IDEA | List the inputs unique to the missing contributor. Test the replacement against those inputs, add a second way to collect them and identify remaining gaps. | yes |  |
| M-0074 | Show the judging list and hold back the recipe | JARON IDEA | For an independent test, give the goal, constraints and judging list before the run. Reserve coaching for a labeled later pass. For a product, supply the useful guidance from the start. | yes |  |

## Time (5)

| ID | Mechanism | Status | What carries over | Waste -> input | Old id |
|---|---|---|---|---|---|
| M-0043 | A source's worst season can be another's best (solar vs a TEG on a warm host) | CONFIRMED | Lay each source's good and bad times side by side (day and night, summer and winter, wear over years) and pair sources whose bad windows land on the other's good ones. A source too weak to ... |  |  |
| M-0057 | Put the time span beside the claim | JARON IDEA | Name how long the proposed effect takes. Choose a near-term sign and a later check that could show whether it accumulated. |  |  |
| M-0058 | Carry yesterday’s evidence into today’s story | JARON IDEA | Keep the latest dated finding and its evidence beside each open story. Compare fresh reports with that point. Reopen a quiet story only for a material change. | yes |  |
| M-0069 | Give a dead end a reason to wake up | JARON IDEA | Write the specific obstacle and what would remove it beside each stopped lead. Match incoming findings to those conditions as they arrive. | yes |  |
| M-0078 | Compare one long run with the same work in bursts | JARON IDEA | Track elapsed time, active time, recovered context, accepted findings and corrections for each work pattern. For a fair trial, match the input and budget. | yes |  |

## Links to records that are not in the library yet

These point at OLD seed ids (JM-xx, or M- with 3 digits) whose records were never added, for example because a hand-over was cut off. They are not library ids (M- with 4 digits): M-023 is not M-0023.

- M-0031 links to M-023
- M-0031 links to M-042
- M-0032 links to M-032
