Test case, METHOD answer (Claude, fresh engineer seat). Written after test-claude-plain.md was finished, by following
METHOD.md section 3 exactly, after running `python tools/mechanisms.py brief "solar piezo thermoelectric vibration heat"`
(matches: M-0025 hybrid harvest, M-0002 waste is input, M-0026 era's units, M-0027 change the interface).
A reasoning tool for the AI team. NOT training data for any model.
Tags: CONFIRMED = I saw a source (linked). NOT ESTABLISHED = no source seen. MATH = my own arithmetic, shown so it can be checked.

## Layer-Cancel-Merge run: how does a device stay powered for years outdoors in Indiana with nobody tending it?
Date: Mon 11/30/2026 10:23 PM   AI: Claude (Opus 5.5, fresh engineer seat)   Mode: invention
Spark: Jaron's 11/30 energy example (solar vs piezo + TEG), handed to this seat as the method's test case. What caught
attention: B's named flaw (TEG fades on hot days) lands in summer, and A's named flaws (night, cloudy winter, snow) land in
winter and at night. Their bad times look like they point opposite ways.

### 1. Systems
| System | Called (name) | Does now (verbs) | Could do |
|---|---|---|---|
| A | solar panels | turns daylight into DC current; faces the sky; sheds rain | read the sky (its current is a free light/cloud/snow-cover meter); shade and roof the hot device or battery box; radiate heat to a clear night sky (it runs below air temperature then); catch snow-reflected light on its back side if bifacial |
| B-piezo | piezo vibration harvester | bends a tuned beam with the host's shaking; turns strain into AC voltage | report machine health (its output changes when a bearing goes bad); report "machine on / off" to the power manager; soak up a little shaking at its tuned frequency |
| B-TEG | thermoelectric generator | passes the host's waste heat from a hot plate to a heat sink; turns that heat flow into DC voltage | cool the host (its heat sink is a cooling path even when it makes little power); read heat flow / temperature difference; run backwards as a small heater or cooler (costs power) |
| H (the host) | "the device that shakes a lot and runs hot" | does its job; throws off waste heat and vibration | supply heat to keep a battery above freezing; supply heat to a panel to help shed snow; supply a steady cold-weather temperature difference |
| X (outside field) | a hibernating black bear | stores energy in the good season; drops its energy use to about a quarter of normal through the lean season; wakes on a signal | (as a pattern) a device that cuts its own load hard when its store runs low, and comes back on its own |

### 2. Layers
| System | Principle | Mechanism | Implementation | Environment | Time (added layer: when it gives) |
|---|---|---|---|---|---|
| A | photovoltaic effect: light frees charge in silicon | panel + max-power tracking charger + storage | silicon modules, bracket, tilt angle, A's own controller firmware | Indiana sky: ~2.5 sun-hours/day in Dec, ~6.5 in June; ~38-39% of possible sunshine in Dec; snow; summer heat cuts output 0.3-0.4%/deg C | daytime only; strong summer, weak Dec; zero under snow |
| B-piezo | piezoelectric effect: strain on a crystal makes voltage | resonant beam + tip mass tuned to the host's shaking frequency + rectifier/boost | ceramic beam, tip mass, B's own controller | depends on the host shaking steadily at one frequency | only while the host runs |
| B-TEG | Seebeck effect: heat flowing across a junction makes voltage; efficiency capped by Carnot (temperature difference / hot temperature) | module between hot plate and heat sink + ultra-low-voltage boost | Bi2Te3 module, heat sink (the bulky part), B's controller | host temperature minus air temperature: big on cold days, small on hot sunny days | only while the host runs hot; best in winter and at night |
| H | the host loses energy as heat and motion | conduction through its case, shaking of its frame | unknown: how many watts of heat, what frequency and strength of shaking | outdoors, Indiana | when it runs (unknown schedule) |
| X | keep an energy store and spend it slower than it refills over a year | store in fall, cut use to a fraction in winter, wake on a cue | fat, lowered metabolism | cold, food-poor winter | seasonal |

Layers checked when the first one didn't connect: Implementation did not connect (A's software and B's software can't talk;
B's heat sink and tuned mass are bulky). Went to Mechanism: every source ends as DC current, so they connect at one electrical
store, with no software between them. Went to Time: A's weak windows (night, Dec, snow) are B-TEG's strong windows (cold air,
night) whenever the host runs. Went to Environment: Indiana winter cold, a flaw for A and for lithium batteries, is the input
B-TEG wants.

### 3. Flaws, each on its layer
| Flaw | System | Layer | Kills the principle? (yes/no) | Fix / move / design around | Who could use this as input? |
|---|---|---|---|---|---|
| no power at night | A | Time / Environment | no | storage; B covers nights when the host runs | the clear night sky cools the panel below air temperature: a cold side for a TEG |
| weak cloudy winters, gray streaks | A | Environment | no | size the panel for December, not the year; size storage for the worst week | cold winter air = biggest TEG temperature difference |
| snow covers the panel | A | Environment + Implementation (tilt) | no | steep or vertical mount; bifacial panel; host waste heat routed into the panel | snow on the ground reflects light onto a bifacial panel's back |
| summer heat cuts panel output | A | Environment + Implementation (mounted on a hot device) | no | separate bracket with air gap | none needed |
| on hot days the TEG temperature difference collapses | B-TEG | Environment | no (the place/time fails, not the idea) | let A carry summer, it is A's best season | hot sunny day = A's peak |
| TEG efficiency is tiny at small temperature differences (~0.5% at 10 K, see Feasibility) | B-TEG | Principle | yes, for "TEG as the main source" of anything above a small load; no, for "TEG as a top-up" | use it only as night/winter top-up; size it from the host's real heat watts | the 99.5% heat that passes through still exists: it can warm a battery or a panel |
| B is bulky | B | Implementation (heat sink, tuned mass) | no | let a part C already has be the heat sink (battery box wall, panel back, enclosure); make B small and top-up sized | none needed |
| A's software can't talk to B's | A + B | Implementation (control) | no | remove the need to talk: each source feeds one shared store through its own converter; the host reads one number (store charge) | none needed |
| piezo works only near one shaking frequency; output falls with the square of shaking strength | B-piezo | Mechanism | no | measure the host's vibration first; tune to it, or use a magnet-and-coil type | its output is a machine-health signal |
| piezo ceramic fatigue over years | B-piezo | Implementation | no | low-strain design; treat piezo as replaceable | none needed |
| host stops: B gives zero | B | Environment / Time | no | storage + reserve cell | none needed |
| normal lithium cells must not charge below ~0 deg C | shared store | Implementation | no | lithium titanate cells, or keep cells warm with host waste heat | host waste heat is exactly this input |
| the case gives no load size | all | Environment (requirement) | unknown | measure it; it decides whether B is worth keeping | none |

### 4. Held pieces (work, but no use here yet)
For each: phenomenon | original environment | original problem | capability that carries over | other uses | limits | future connections | layer | tag (CONFIRMED + source / NOT ESTABLISHED)

1. Panel current as a sky meter | outdoor solar | power | a free light / cloud / snow-cover sensor; "panel current near zero at noon" = snow on panel | weather logging, snow alarms, sun-hours data for any site | needs a reference (time of day, season) | could drive a snow-shed heater only when needed | Mechanism | NOT ESTABLISHED (basic physics, no source seen)
2. Harvester output as machine-health signal | rail bearing monitors | power for sensors | a change in harvested power can flag bearing damage (a rail patent says a rise of ~1-3 mW may indicate it) | machine monitoring for the host, "host running?" signal | patent claim, not a field-proven rule | the host's own condition report for free | Mechanism | CONFIRMED (patent text seen in a search excerpt) https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11320446
3. Night-sky cooling of panels | clear-night radiative cooling | (research on making power at night) | panels run several deg C below air on clear nights; clouds stop it | cold side for a TEG at night; frost/dew prediction | clear nights only; a few degrees | a TEG between host heat and panel back would gain a little on clear nights | Environment | CONFIRMED https://ee.stanford.edu/shanhui-fans-nighttime-solar-panels and https://web.stanford.edu/~llfan/projects/acsphotonics_lingling.pdf
4. TEG run backwards as a heater | thermoelectric modules | power | can warm a battery in cold | battery warming in other cold devices | costs far more power than this system harvests in winter | only if a wired or large source joins later | Mechanism | NOT ESTABLISHED (well-known Peltier use; no source seen this run)
5. Hibernation-style load cut | black bears | surviving winter | cut use to ~25% of normal while keeping core functions | any battery device: a "winter mode" that stretches the store | a bear cuts metabolism, a device must still do its core job | the host's firmware power modes | Principle | CONFIRMED https://pubmed.ncbi.nlm.nih.gov/21330544/

(Not added to tools/mechanisms.py: this seat was told only to run `brief`. A seat cleared to write the library can add 1, 2 and 3.)

### 5. Cancelled
| Piece | Why it doesn't work for C | Layer | Kept where |
|---|---|---|---|
| B as the only or main source | at ~0.5% TEG efficiency and 0.1-10 mW piezo, B only carries loads around a milliwatt, and gives zero when the host stops | Principle (TEG Carnot cap) + Environment | this file, Flaws row 6; M-0025 |
| two controllers negotiating in software | the can't-talk flaw has no fix needed once the sources share one store | Implementation | this file |
| normal Li-ion / LiFePO4 with no cold protection | charging below ~0 deg C damages it | Implementation | this file; reusable if kept warm by host heat |
| a separate bulky finned TEG heat sink | C already has big cold surfaces (box wall, panel back) | Implementation | this file |
| panel bolted onto the hot, shaking host | heat loss and vibration | Implementation | this file |
| TEG-as-heater for the battery | costs more than the winter harvest | Mechanism | Held piece 4 |
| storing summer surplus for winter in a battery | MATH: bridging a whole weak month needs a battery many times larger than the worst-week size; oversizing the panel is cheaper | Implementation | this file |

### 6. System C
- C in one line, without A's or B's name: **one shared energy store that any source can drop current into through its own
  converter, sized for Indiana's worst week, where every waste the host throws off (heat, shaking) and every bad-weather
  condition (cold air, snow light) is routed to a job, and the load drops itself to a winter mode when the store runs low.**
- Pieces it takes (capability, not identity):
  - from A: daytime light-to-current, oversized for December, mounted steep or vertical (bifacial), on its own bracket.
  - from B: heat-flow-to-current at night and in winter (only while the host runs hot); motion-to-current while the host shakes,
    only if measurement shows steady shaking at one frequency.
  - from held list: panel current as a snow/sky meter (piece 1); harvester output as host-running and host-health signal (piece 2);
    winter-mode load cut (piece 5).
  - storage: a supercapacitor buffer for spiky trickles, lithium titanate cells (cold-tolerant) or normal lithium kept warm by
    host heat, and a non-rechargeable lithium thionyl chloride reserve cell, isolated by a diode so nothing can charge it, that only
    keeps a "low power" heartbeat alive.
- The loop: host waste heat -> TEG hot side -> TEG cold side is the battery box wall (or panel back) -> that heat keeps the cells
  above freezing (and on a panel, helps shed snow) -> warm cells can take charge -> panel current (plus TEG and piezo trickle)
  fills the store -> the store powers the host -> the host makes waste heat again. Second loop: store charge -> host firmware
  picks normal or winter mode -> less draw -> store recovers -> back to normal mode.
- Open edges (where a later System D can plug in): any DC source with its own converter can join the store (small wind turbine,
  magnet-and-coil vibration harvester, a later wired drop, a bigger panel) with no software change; any new sensor can read the
  store charge; harvester outputs are open data feeds (sky, snow, host health).
- Box test: yes, C stands with A's and B's names removed. It is "a shared store with any-source inputs, worst-week sizing,
  waste-to-job routing and self-cutting load". Solar can be swapped for wind, the TEG for anything else, and C does not change.
  It is not "solar, but better".
- Open risks (flaws not covered):
  - load size unknown; if it is watts, B is a rounding error and C is mostly panel + storage.
  - host heat watts and vibration spectrum unknown, so B's real output is unknown.
  - the heat-into-panel snow loop only works if the host throws off tens of watts (see Feasibility MATH); otherwise drop that
    branch and keep only "heat keeps the battery warm".
  - a thermal link from a shaking host to a still panel needs a flexible heat strap or heat pipe; reliability over years NOT ESTABLISHED.
  - battery near a hot host can overheat in summer: needs shading and venting.
  - piezo fatigue over years.

### 7. Feasibility
| Claim | Physics / cost / law / safety | Tag | Source | Cheapest real test |
|---|---|---|---|---|
| Indianapolis ~2.5 sun-hours/day in Dec, ~6.5 in June (20 deg tilt) | physics | CONFIRMED (third-party tool built on NREL PVWatts v8; PVWatts not run myself) | https://www.thegreenwatt.com/indiana-peak-sun-hours/ | run PVWatts for the real site and tilt |
| Dec ~38-39% of possible sunshine, ~20 gray days | physics | CONFIRMED (methods differ) | https://www.currentresults.com/Weather/Indiana/average-sunshine-december.php ; https://imagen-ai.com/real-estate/web-tools/gray-sky-index/indianapolis-in/ | none needed |
| a 10 W panel gives ~19 Wh/day (~0.8 W average) in Dec, far less in a gray week | physics | MATH (2.5 h x 10 W x ~75% losses; losses NOT ESTABLISHED) | from rows above | log a 10 W panel on site for one December week |
| snow usually costs <10% of yearly energy, up to 34% for bad designs; a covered panel gives ~0 for days | physics | CONFIRMED | https://pubs.rsc.org/en/content/articlehtml/2023/ya/d2ya00310d | camera + panel current log through one snow |
| bifacial modules shed snow faster and gain in winter; vertical bifacial survived >1 m snow but lost ~17% to partial snow shading | physics | CONFIRMED (vertical evidence from few sites) | https://www.osti.gov/servlets/purl/1640786 ; https://www.epj-pv.org/10.1051/epjpv/2024029 | two small panels side by side, tilted vs vertical bifacial |
| panel output falls 0.3-0.4%/deg C | physics | CONFIRMED | https://mdpi.com/1996-1073/18/14/3609 | none needed |
| tuned piezo: ~9.2 mW at 1 g, 40 Hz (Mide V25W with tip mass); 0.3 g -> ~0.8 mW, 0.1 g -> ~0.09 mW | physics | CONFIRMED for 9.2 mW (search excerpt; datasheet not opened); MATH for the scaling (power ~ shaking squared, linear resonator) | https://www.datasheets.com/mide-technology/v25w | 2-week accelerometer log on the host |
| magnet-and-coil tuned harvesters on rail: 10-50 mW | physics | CONFIRMED (secondary academic source) | https://eprints.soton.ac.uk/358025/1/_soton.ac.uk_ude_PersonalFiles_Users_mgt1y09_mydocuments_Conferences2013_MGTpaper_ICOVP2013.pdf | same accelerometer log |
| TEG harvester starts at ~2 K, needs ~7 K for ~100 microwatts | physics | CONFIRMED | https://static.datasheets.com/doc/8760845-enocean-s3004-p310-ds.pdf | 2-week log of host skin vs shaded air temperature |
| TEG efficiency at 10 K, ZT=1, 310/300 K: Carnot 3.2% x 0.17 = ~0.56%; so 50 W of host heat through the module -> ~0.28 W at best, less in practice | physics | MATH from the formula; formula CONFIRMED | https://arxiv.org/pdf/1704.07742 | measure the host's heat watts (temperature rise of a known heat sink) |
| TEG power goes with the square of the temperature difference; most of the difference is lost in the heat sink | physics | MATH (textbook; heat-sink share NOT ESTABLISHED) | n/a | bench one module on the host with two thermocouples |
| keeping a panel snow-free at -5 deg C air needs roughly 50-150 W per m2 (6 K x ~10-25 W/m2K air loss, plus melting) | physics | MATH; the air-loss coefficient is NOT ESTABLISHED | n/a | only test if the host throws off tens of watts |
| one chip can take two independent harvested sources with separate max-power tracking (e-peas AEM13920); ADI demo board takes solar + thermal + piezo | physics / cost | CONFIRMED (vendor news; exact combos: check datasheet) | https://www.allaboutcircuits.com/news/e-peas-unveils-first-pmic-to-draw-energy-from-two-sources-at-once/ ; https://www.analog.com/en/products/ltc3331.html | buy one eval board |
| normal lithium must not charge below ~0 deg C without heating or cold logic | safety / physics | CONFIRMED (vendor sources, not peer-reviewed) | https://www.redarcelectronics.com/us/resources/chargers-isolators-faqs/do-not-charge-lithium-battery-below-32-degrees/ ; https://www.renogy.com/blogs/buyers-guide/self-heating-vs-low-temperature-protection-lithium-battery | none needed |
| lithium titanate: usable to -30 deg C, ~10,000 cycles at 25 deg C, ~half capacity at -30 deg C | physics | CONFIRMED | https://www.nichicon.com/getmedia/1de7f2da-c160-4ba9-9efc-03dd81deae1e/SLB08115H100-Data-Sheet-12-1-2025_1.pdf ; https://www.nichicon.com/en-us/news-and-resources/news-technical-articles/low-temperature-battery/ | freezer test of one cell |
| reserve cell (Saft LS 14500): <1%/year self-discharge at 20 deg C, rated -60 to +85 deg C | physics | CONFIRMED (search excerpt) | https://www.farnell.com/datasheets/1726049.pdf | none needed |
| the reserve cell must never be charged, so it sits behind a diode | safety | NOT ESTABLISHED here (standard rule for primary lithium cells; datasheet warning not read this run) | n/a | read the cell's safety sheet before building |
| bears cut metabolism to ~25% of basal (pattern for winter mode) | n/a (pattern only) | CONFIRMED | https://pubmed.ncbi.nlm.nih.gov/21330544/ | firmware winter mode measured on the bench |
| cost of C | cost | NOT ESTABLISHED (no prices checked) | n/a | price one eval board + one 10-20 W panel + LTO cells |
| law | law | NOT ESTABLISHED: no permit or rule checked for a small off-grid device on someone's property; lithium cell shipping rules not checked | n/a | ask the site owner; check carrier rules before shipping cells |
| bio / chem / crypto | safety | n.a. | n/a | n/a |

### 8. Verdict
- Level: **plan to reuse** for the core (one shared store with any-source inputs, panel sized for December, storage for the
  worst week, cold-safe cells, winter-mode load cut): every piece is CONFIRMED to exist and work somewhere, but not yet on this
  host. **Possible connection** for the waste-heat loops (heat keeps cells warm; heat helps shed panel snow) and for B being
  worth its bulk at all.
- What would change this verdict: the 2-week log on the host (current draw, 3-axis accelerometer, host-skin and shaded-air
  temperature, host heat watts). If load is under ~1 mW and the host runs 24/7, B may carry nights and winter and moves up. If
  load is above ~10 mW, B drops to a top-up under 10% (NOT ESTABLISHED until measured) and the snow-heat branch is cut unless the
  host throws off tens of watts.
- Seal check (P-0179): no. A small off-grid power design; nothing above his pay grade.
- How-to check (P-0195): n.a. (no bio, chem or crypto content).
- Principles to log (LEDGER.md, claude-seen) - proposed only; this seat was not cleared to write LEDGER.md:
  1. A source's worst season can be another source's best: a TEG's temperature difference peaks in cold winter air and at night,
     exactly when solar is weakest (claude-seen; physics above).
  2. Fix a "can't talk" problem by removing the need to talk: one shared store, one number everyone reads (claude-seen).
  3. Route one waste to several jobs: host heat can make power, keep a battery warm and help shed snow, in that order of
     how cheaply it does each (claude-seen).
- First step: put the 2-week logger on the host.
