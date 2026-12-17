# Could the motion that helps make fuel change halfway through?

**Simulation result, not proven physically.** Private research · December 16, 2026 · Jaron’s question, relayed by Vex and checked by Kite (codex-desk).

**The kind of motion can matter to chemistry. We do not know whether the best kind changes as wet material turns into fuel.** The most valuable missing evidence is a reversal. Does one input produce more usable fuel early, while another wins later, after accounting for temperature, mixing and energy? None of the papers I checked established that result for wet algae.

[What we tested](MOTION-BRIEF.md) · [Math and counterexamples](MOTION-MATH.md) · [All comparisons](motion_results.json) · [Stress cases](motion_cases.csv)

## What other researchers actually observed

| Evidence | Finding and its limit |
| --- | --- |
| [Juurlink and colleagues, 2005](https://pubmed.ncbi.nlm.nih.gov/16090294/) | On nickel, stretching a methane bond promoted reaction more effectively than a bend containing **30% more vibration energy**. The study did not measure a 30% process saving. |
| [Chen and colleagues, 2012](https://graphsearch.epfl.ch/en/publication/0ef4556a-1af3-4c0b-bb79-1df7f5649b2d) | Infrared light excited a particular stretch in isotopically modified methane. The preferred bond breaking on platinum changed. Light supplied energy, molecular motion was the response, and the interaction occurred at a surface. |
| [Liquid water relaxation](https://www.nature.com/articles/ncomms9384) and [condensed-phase molecular dissociation](https://www.nature.com/articles/s41467-019-11902-6) | Some excited water vibrations dissipated in hundreds of femtoseconds. Another study showed selective excitation can affect a particular molecule in a specialized liquid environment. Neither supplies a lifetime or a reaction advantage for hot wet biomass. |
| [Kurokawa and colleagues, 2016](https://pubmed.ncbi.nlm.nih.gov/26964936/) | Three algae had different responses to sound. The outcome was physical disruption. The authors pointed to physical effects involving bubbles. There was no measurement of preferred chemical products or finished fuel. |
| [Borazjani and colleagues, 2025](https://pubmed.ncbi.nlm.nih.gov/40199780/) and [related Caulerpa work](https://doi.org/10.1016/j.biombioe.2025.107635) | The reported response to treatment **before** conversion differed by feed. Oil mass rose with pretreatment power in Sargassum. Pretreated Caulerpa fell short of ordinary conversion. These related reports do not give an independent in-process timing test or a finished-fuel energy balance. |
| [2026 Cladophora study, section 2.2](https://www.sciencedirect.com/science/article/pii/S2590123026042908/pdf#page=2) | This study also describes pretreatment. Its optimization does not answer the question about a changing choice during conversion. |

**Acoustic motion** can change mixing, how materials come into contact, heat distribution or physical access. Each could change a product measurement. A change in the chemical split remains a separate hypothesis. **Infrared motion** could lose its initial selectivity as energy spreads into the surroundings. The question is whether a useful chemical event happens before that loss. “Spins” remains open. These results identify no rotation mechanism.

There is also [patent literature on staged ultrasound for fuel production](https://patents.google.com/patent/JP5587982B2/en). It concerns a different process and supplies no performance validation here. The search covered the supplied studies, liquid relaxation, conversion, upgrading, exchanger monitoring and related patent records. It was a targeted check. No claim of novelty or patent clearance.

## What the arithmetic says

We reused the [heat and pump model](README.md), then extended its boundary through refining. A sample starts with 22 megajoules (MJ) in the feed per kg dry matter. After conversion, 13.2 MJ is in the raw oil. After assumed upgrading losses, 11.22 MJ reaches the same finished-fuel specification. Collection, separation, treatment, pumping, overhead, heat and refining together cost 8.531 MJ. Total input is **30.531 MJ**. These are scenario numbers.

The calculations below use two equal time intervals with the same useful heat delivered in each. A or B means an unnamed input. We have **no measured gain for either one**. We try opposite responses, unchanged responses, losses and no benefit. No operating frequency or substance-specific setting is inferred.

### How much more oil energy would cover the extra cost?

Each full extra input uses 1 MJ of purchased energy. We assume 0.45 MJ reaches the heat load, displacing 0.50 MJ of normal heater electricity. We charge the rest, the controls, losses during refining and the energy required to refine extra oil.

| Compared with the best ordinary setup | Extra raw oil energy needed for the same net output after energy costs | Extra raw oil energy needed to reduce purchased energy for the same finished fuel |
| --- | ---: | ---: |
| One fixed input | 0.667 MJ | 0.915 MJ |
| Timed switch | 0.693 MJ | 0.952 MJ |
| Feedback | **0.767 MJ** | **1.053 MJ** |

All amounts are per kg dry feed. Without any useful heating credit, feedback needs 1.433 MJ extra raw energy for net break-even. These numbers differ from the first report because the boundary now includes refining and a possible heater credit. A rise in oil weight alone proves neither threshold.

### Give the changing-setting idea a favorable case

Suppose A helps in the first half and B in the second. An exactly aligned choice would preserve an extra 1 MJ of the feed in raw oil. The correct order is supplied as a hypothesis. The context stays hidden from feedback except through an imperfect signal. We also tested the reverse order.

| Choice | Finished fuel, same feed | Fuel within both original energy limits¹ | Energy bought for the same 11.22 MJ of fuel | Total input for that same fuel |
| --- | ---: | ---: | ---: | ---: |
| Ordinary optimized heat and flow | 11.220 | 11.220 | 8.531 | 30.531 |
| Best fixed setting | 11.645 | 10.940 | 8.750 | 29.947 |
| Correct preplanned change | 12.070 | 11.252 | 8.506 | 28.957 |
| Feedback with mistakes and lag | 11.900 | 11.052 | 8.661 | 29.404 |
| Stop after the helpful first half | 11.645 | 11.224 | 8.528 | 29.725 |

¹ The same purchased and total energy budgets, allowing feed quantity to scale. The first column holds feed quantity fixed. All entries are MJ. Rounding is for display.

**Why the winner changes.** The feedback case gets 0.680 MJ more finished fuel from the same feed but spends another 0.655 MJ, leaving **0.025 MJ**. It saves total input for a given fuel output while requiring *more* purchased energy to deliver that output. Even the correct preplanned switch saves only about 0.024 MJ of purchases at equal output. More demanding refining can erase it.

The earlier choices made separately cost 8.640 MJ after refining. Feedback still needs 8.661 MJ for equal fuel. Its apparent net gain of 0.134 MJ at fixed feed includes **0.109 MJ that heat and flow optimization already saved**. Crediting that to motion would be a mistake.

## What failed

- When only heat changed, ordinary heating tied the reference. Adding feedback lost 0.575 MJ. When ordinary mixing produced the same improvement at lower power, mixing won.
- When the best setting stayed fixed, leaving it there gained 0.250 MJ net against ordinary operation. Feedback gained only 0.100 MJ. If the useful order reversed, the previously successful A-then-B schedule lost 0.520 MJ.
- Even perfectly accurate information that arrived one interval late lost 0.200 MJ in the changing case. Lowering the assumed finished-energy retention from 85% to 80% erased the small feedback gain, leaving a loss of 0.675 MJ.
- Feedback beat the best of ordinary operation, cheaper mixing and either fixed setting in **120 of 2,916** constructed cases. It tied six and lost 2,790. Every win required the assumption that the preferred input changed. The count describes the test design and cannot estimate the likelihood of a real benefit.

## A separate use for vibration

[Heat exchanger vibration monitoring](https://eudl.eu/doi/10.1109/chinacom.2013.6694649) has been studied for faults. It does not establish that ordinary pump motion alone identifies deposits. [Thermal and hydraulic monitoring](https://www.sciencedirect.com/science/article/abs/pii/S0263876222000958) is an important competing baseline. [A vibration-assisted cleaning study](https://www.sciencedirect.com/science/article/pii/S0894177712003354) used painted surfaces to mimic deposits. Real process deposits may behave differently.

Against ordinary care, a sensor that merely reports buildup costs energy. With our assumed costs and normal care already included, a small reduction in remaining buildup saved 0.051 MJ after sensing costs but **lost 0.099 MJ** with the costlier intermittent intervention. Only a larger improvement paid for the latter. [Calculation](MOTION-MATH.md#maintenance-comparison)

## What would change the conclusion?

Look for time-resolved records on the **same material during conversion**, including runs using only temperature control or ordinary mixing. The crucial comparison is whether the ordering of the effects reverses after accounting for temperature history, mixing, composition, source-to-material losses and measurement uncertainty. Compare the best simple alternative on held-out data. Include return heat, pumping, processing time, product composition, energy per mass, upgrading inputs and finished fuel meeting the same specification.

Until that evidence exists, the strongest lead is **learning when to stop paying for an input**. No plant test, physical recommendation, public release or claim of a breakthrough follows from this work.
