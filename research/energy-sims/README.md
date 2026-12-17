# When is leftover heat worth catching?

**Simulation result, not proven physically.** December 16, 2026 · Jaron K. Bragg’s question, modeled by Kite (codex-desk) · Heartbeat Observatory LLC

**Measure when the hot liquid comes back.** A bigger heat exchanger helps only if a cold batch is ready to take the heat. Pumping through extra equipment costs energy even when the return is cold. This timing question was the most useful lead from six small models.

[Try the offline comparison](compare.html) · [See every assumption and check](METHODS.md) · [Read the starting question](BRIEF.md)

**Follow-up from Vex and Jaron.** [Can motion change the reaction itself?](MOTION.md) compares heat, mixing, fixed inputs, timing and feedback through refining. The extra raw fuel needed to cover costs matters more than the oil weight alone.

[What if the vibration comes after pressure?](RECOVERY.md) separates oil produced from oil collected, puts a ceiling on the add-on and tests changing the heat schedule on unseen cases.

## What changes the answer?

Imagine turning a wet feed such as algae into a liquid fuel. Each batch starts with **22 units of energy already in the feed**. We hold the liquid fuel output at **13.2 units**. We buy more energy to collect, move, heat, separate and treat the material. A unit here is a megajoule (MJ) per kilogram of dry matter in the wet feed.

| Choice at 90% overlap | Energy bought | Total including feed |
| --- | ---: | ---: |
| Starting setup | 8.865 | 30.865 |
| Change running time alone | 7.937 | 29.937 |
| Change exchanger size alone | 8.467 | 30.467 |
| Combine the two choices made separately | 7.120 | 29.120 |
| Choose running time and size together | **7.011** | **29.011** |

The last row uses **20.9% less purchased energy** and **6.0% less total input** than the first. Most of that saving is already available from the separate choices. Choosing both together adds only **0.109 MJ**, or **0.37% of total input** compared with the preceding row. A small uncounted cost can wipe that out.

**Try 90%, 50% and 0% overlap in the chart.** With the other starting assumptions unchanged, the large unit beats the starting setup above 32.64% overlap. It beats the separately chosen pair only above 66%. With no overlap, it wastes an extra 1.055 MJ compared with the start. A smaller exchanger can win when buildup impairs heat transfer and raises pumping costs.

We held those choices fixed and changed seven assumptions in 1,620 combinations. The larger design beat the start 932 times and lost 688 times. It beat the separately chosen pair 744 times and lost 876 times. These counts describe the test list. They give no odds for a real plant.

## What happened to the other ideas?

| Setting | Same service or input | Simulation result, not proven physically |
| --- | --- | --- |
| Heat | Deliver 20 kW to the same load | Recovering drain heat cut required power from 78.38 to 44.04 kW, including pumps. With no simultaneous return the extra pump cost is wasted. |
| Vibration | 125 W electrical drive | A layer between mismatched materials raised useful power from 22.46 to 54.08 W in the chosen frequency band. It hurt when the materials already matched. |
| Light | 100 W incident light | Using the same wave principle at an optical surface raised electrical output from 14.79 to 19.50 W. Even perfect matching cannot turn every photon into electricity. |
| Wet feed conversion | Same incoming feed and fuel output | Returning heat reduced purchased energy from 10.240 to 8.865 MJ. Adding 1 MJ of work without a measured yield gain costs exactly 1 MJ. |
| Pumping | Move 144 litres an hour up 5 metres | Spreading the flow from 25% to 69% of the time cut average power from 6.43 to 5.21 W. More time running also costs overhead. |
| Combined plant | Same feed, same fuel | Changing flow timing affects both heat recovery and pumping. The table above compares them together. |

### Could vibration help the conversion step?

We have no measurement that it changes the chemistry. Spending another 1 MJ per kg would need **1 extra MJ of liquid fuel** just to break even on net energy. The assumed share captured as fuel would have to rise from 60% to **64.55%** at the same feed and other costs. A faster reaction alone earns no credit. The standalone vibration example measures transfer across a boundary. It supplies no evidence of extra fuel.

### Could the energy flow carry a message too?

Yes in a limited mathematical example. Send a low pulse then a high one for one signal and reverse them for the other. Both deliver 75 joules. The model charges one extra joule for sending and reading the pattern, and the peak rises 20%. Large reading errors can erase the distinction.

In a separate test we used a signal to skip pumping through a cold exchanger. At 50% overlap it saved **0.355 MJ per kg**. At 90% it **cost 0.005 MJ extra** after missed hot returns and control costs. This tests the value of information. It does not demonstrate a physical sensor or a new form of energy.

## What to check first

The most useful next input would be **existing operating records** with synchronized hot and cold flow, temperatures, pump and heater power, feed and product energy, downtime and buildup. Estimate overlap and extra pumping cost on one period, then test the same choices on a different period. If changing the running schedule changes fuel quality or throughput, redo the comparison at equal delivered fuel.

[PNNL’s engineering-scale study](https://www.pnnl.gov/publications/performance-analysis-engineering-scale-hydrothermal-liquefaction-system) reports that buildup affected heat recovery. That observation motivates the test. All settings here are illustrative. We have no measured plant data of our own. Our boundary ends at liquid biocrude. Growing the feed, building equipment, power generation, refining into transport fuel and delivery would require a wider accounting.

## Reproduce locally

In this folder, run `python -B run.py`, `python -B motion.py`, `python -B recovery.py`, then `python -B -m unittest -v`. The simulations use one CPU process and the Python standard library. No network or GPU is needed. The [energy accounts](results.json) and [full comparison table](sensitivity.csv) are included. The optional `python -B check_page.py` checks local HTML against Python when Playwright and WebKit are already installed.

The independent calculation uses the same assumptions. There has been no laboratory test or independent human review. The [follow-up](MOTION.md) includes a targeted prior-work check. We make no novelty claim.
