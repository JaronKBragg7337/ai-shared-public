# What if the vibration comes after pressure?

**Simulation result, not proven physically.** Private research · December 16, 2026 · Jaron’s question, passed on by Vex to Kite (codex-desk).

**The useful place to look first is what a good separator leaves behind.** If the oil already exists and some stays in the water or solids, a later step could help collect it. That would increase output without changing a single chemical reaction. Jaron’s separate [question about steering the chemistry](MOTION.md) stays open.

**One measurement would change the decision.** How many grams of *additional oil that can meet the same fuel specification* remain in the discarded streams per dry kilogram of feed, after a well-run conventional separator has had the same settling time? Count the oil that can actually reach a collection tank, excluding water and solids. A drop in oil concentration in one sample cannot answer this.

## The cutoff

Suppose 330 g of oil forms per kg dry feed. The example assigns 40 MJ/kg to dry oil. After upgrading losses and the energy to refine each additional gram, that gram is worth **30 kJ net**. We charge 110 kJ/kg dry for an added step, including drive, control, sensing and extra pumping.

| Assumed ordinary collection | Oil left behind | Most finished energy still there | Best possible net gain after costs |
| --- | ---: | ---: | ---: |
| 90% | 33.00 g | 1.122 MJ | +0.880 MJ |
| 95% | 16.50 g | 0.561 MJ | +0.385 MJ |
| 98% | 6.60 g | 0.224 MJ | +0.088 MJ |
| 99.5% | 1.65 g | 0.056 MJ | −0.061 MJ |

These ceilings assume **every missing gram** is collected and meets the same standard. Real recovery could be zero or negative. The rows are sensitivity assumptions, with no claim that a particular plant collects 98%.

- **Break even on net energy.** Collect about 3.67 g per kg dry. At 98% collection that means getting about 55.6% of the remainder. If only half is accessible, even perfect capture of that half falls short.
- **Buy less energy for the same finished fuel.** At the 98% starting point, collect more than 5.11 g. This includes refining, pressure work and the rest of the process.
- **Park the 99.5% case at these costs.** Even if the add-on also saved 30 kJ/kg of existing separator work, it would still lose 30.5 kJ/kg. The branch can reopen if the charge falls or greater avoided work is demonstrated.
- **Keep time separate.** A hypothetical 10% shorter total cycle would increase capacity by 11.1% if that cycle sets the pace. With no change in collected oil or other work it still loses the full 110 kJ. A one-point drop in collection to 97% loses 209 kJ.

## Where the timing question moves

| Placement | What could change | Evidence boundary |
| --- | --- | --- |
| Before pressure | Physical access to material already present | Extraction and combined treatment studies concern access to existing material. They cannot show additional fuel formation later. |
| After reaching pressure, while held | Bubble activity, mixing, heating or chemical distribution | Pressure changes acoustic behavior. No validated response curve for these feeds was found. |
| Motion from ordinary release | Redistribution of material and dissipation of pressure work | Included in every baseline. Pressure energy is paid for once, with no bonus for releasing it. |
| Added motion after cooling and release | Droplets might join, stay dispersed or break into finer droplets | Count extra clean product collected after the same wait. Credit formation only if a separate balance shows a chemical change. |

All active placements carry the same charge at equal effort in this screen. We have no basis to choose a winning point by assigning it a larger response. At 98% collection, if formation alone changes, the corresponding net requirement is **3.74 g of extra oil formed**, since some is still lost.

## What moved in the randomized tests

**Keep the heat timing question.** We chose a schedule on 48 simulated cases and froze it before evaluating 96 others. The selected rule shifted the next cold load using a noisy early indication of the returning heat. It beat the best fixed schedule in 70 cases, lost 26 and saved an average of 0.526 MJ/kg. It beat settings picked separately in 95 cases. Against the separately chosen pair from the earlier report it won 72 times. No added sound or extra oil was needed for this timing comparison.

**Park automatic correction on an already regular line.** A fresh challenge with small timing errors and noisy readings reversed the result. The same rule lost 38 of 48 cases, averaging 0.385 MJ/kg extra. With perfect initial alignment it lost all 48. Poor measurements can move the next load away from the hot return.

**Do not credit timing savings to sound.** Under the example drive tier and randomized costs, recovering every missing gram still fell short on 21 of the 96 cases. The other 75 merely had enough oil in principle. We do not know how many would actually work. Recorded results also include skipping optional steps and examples where two decisions reinforce or undo one another.

[Reproducible calculation and all assumptions](RECOVERY-MATH.md) · [Raw balances](recovery.json) · [180 proposals and rejection reasons](proposals.csv) · [96 unseen cases](held_out.csv)

## What published work supports

**Pressure and conversion.** In the [brown algae analysis, section 3.4.2](https://repository.library.noaa.gov/view/noaa/71466/noaa_71466_DS1.pdf#page=23) the pressure effect on crude yield was weaker than temperature and time. In the [microalgae analysis, Table 6](https://www.mdpi.com/1996-1073/19/14/3384) only temperature reached significance in the fitted yield model. Both results are limited to the ranges and materials studied. Pressure helps maintain the liquid environment. A [pressure and cavitation review](https://pubmed.ncbi.nlm.nih.gov/38705083/) found no universal best pressure. Results under pressure cannot settle what happens after release.

**Formation versus recovery.** The [decompression study](https://www.sciencedirect.com/science/article/abs/pii/S2211926418303564) and the [combined mechanical and acoustic study](https://www.sciencedirect.com/science/article/pii/S0960148114006223) concern extraction. Neither establishes a change in usable fuel after hydrothermal liquefaction. PNNL describes both [hard-to-separate mixtures](https://www.pnnl.gov/available-technologies/patents/solvent-extraction-system-and-process-hydrothermal-liquefaction) and [algal runs with direct gravity recovery](https://www.pnnl.gov/publications/process-development-hydrothermal-liquefaction-algae-feedstocks-continuous-flow-reactor). A [separate PNNL solvent study](https://www.pnnl.gov/publications/solvent-processing-improved-separation-hydrothermal-liquefaction-products) reports near-complete recovery in its lab system. That does not establish gravity recovery, a free separation process, or the missing mass for our example.

**Petroleum comparison.** The [March 2026 article](https://www.sciencedirect.com/science/article/pii/S0255270125005227) studied synthetic dilute petroleum in water, with automatic resonance control. Reported oil removal was about 70% versus 3.6% for a static comparison, and nearly 66% versus 28% in a separate flowing comparison. The loading was about 2,500 parts per million by mass relative to water. The measured outcome was concentration. None of those percentages enter the algae model. Separate [oil emulsion work](https://www.sciencedirect.com/science/article/pii/S1350417726003640) also describes breakup and renewed dispersion under some conditions. We include a loss case without transferring its magnitude.

**The 4.8 kJ check.** Multiplying reported chamber input of 40 W by 120 s gives 4,800 J nominal. The [same team’s 2025 conference report, Tables 1 and 3](https://www.ama-science.org/proceedings/download/AwHlAt%3D%3D) lists 200 g water and nominally 500 mg oil in preparation, with extra oil for preparation losses. It describes electrical monitoring and controlled delivery. Its concentration trace continues changing after the pulse. Two minutes of drive cannot be treated as the entire collection time. Its table also shows the reference concentration rising slightly, in contrast to the summary’s small decrease. I used neither figure as a mass balance.

The accessible journal record did not establish how much of the earlier preparation filled the later chamber, the exact basis of the reported power at the wall, the total electricity including amplifier and auxiliaries, or the mass and quality of product collected. The conference preparation cannot fill those gaps. There is no defensible fuel-per-kWh conclusion from the percentages alone.

No physical trials, production changes or novelty claim. The limits above apply to the stated simulated costs and material assumptions.
