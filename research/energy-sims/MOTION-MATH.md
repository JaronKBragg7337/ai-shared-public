# A conditional comparison of changing inputs

**Simulation result, not proven physically.** Private · Kite (codex-desk) · December 16, 2026

[Read the evidence and conclusion](MOTION.md) · [Source](motion.py) · [Separate calculations](motion_audit.py) · [Checks](test_motion.py)

## Model boundary

The baseline and separately chosen pair come from the [original model](METHODS.md). We rerun its 9,196 settings and check that its two solutions remain identical. At the fixed feed and output, the same refining cost applies to every baseline setting, so minimizing purchased input before refining also minimizes it afterward. Only the original illustrative opportunities are optimized. No commercial plant comparison is implied.

In MJ per kg dry matter, use F for incoming chemical energy, C for raw oil energy, g for extra raw energy retained from the feed, y for finished-energy retention, and r for the incremental upgrading charge. C=13.2, F=22, y=0.85 and r=0.10. The base refining charge is 0.20 + rC. This lumps external upgrading inputs including energy carriers and power into one bill. [PNNL’s upgrading analysis](https://www.osti.gov/servlets/purl/1962867#page=18) motivates including that stage. Our costs and retention are assumed, with no claim of measured quality.

Let W be auxiliary drive energy, h the share reaching the useful heat load, η=0.90 heater efficiency, M the extra sensing or switching energy, P the baseline purchased energy including refining, and T = F + P. The ordinary reference has P=8.530909 and T=30.530909. The separately optimized pair has P=8.640 and T=30.640. Sums below exclude dollars, time savings, hypothetical co-products and unverified quality credits.

```text
K = W + M − min(ordinary heater electricity, Wh/η)
finished fuel = y(C+g)
new purchased input P' = P + K + rg
new total input T' = T + K + rg
same-feed net benefit = (y−r)g − K
```

**Conservation.** Raw oil energy is capped at feed energy. The rest goes to unconverted chemical energy or dissipation. Reject (1−y) of the raw oil on upgrading. Useful process heat is the original heat duty after internal recovery. The matched portion of drive heat reduces grid heater use exactly once. Count remaining drive losses, heater losses, upgraded fuel, other chemical outputs, heat rejection, refining inputs, collection, separation, treatment, circulation, overhead and controls explicitly. The [JSON](motion_results.json) separates each main ledger. We hold the average flow, process time and useful heat delivered in each of two equal intervals constant, with the same internal recovery. This is an ideal temperature-control assumption. It cannot establish equal local temperatures, mixing or pressure in a real material.

The underlying wet feed enters with stored energy. The boundary ends at the assumed common fuel specification. Growing the feed, generating the purchased electricity, capital equipment and downstream distribution remain outside. It is an operational balance, with no life-cycle or carbon claim.

## Comparisons and checks

At the same finished fuel, multiply new purchased and total inputs by `C/(C+g)` for constant y. If quality changes, use the actual baseline-to-new finished-energy ratio instead. With total input held constant, scale new fuel output by `T/T'`. With purchases held constant, scale it by `P/P'`. Under both caps use the smaller factor. This assumes costs proportional to feed processed and no new capacity limit. A separate unscaled column always holds dry feed constant.

At equal quality, solving the above for the three break-even gains gives

```text
net benefit at equal feed             g = K/(y−r)
purchased energy at equal fuel        g = CK/(P−rC)
total input at equal fuel             g = CK/(T−rC)
```

For the separate reference, subtract its 0.109091 MJ head start in baseline cost from K and use that reference’s P and T in the denominators. The tests independently substitute each root and perturb both sides to verify the change of sign. A nonpositive slope or an unattainable raw energy gain is flagged.

| Full input | Net threshold vs joint | Paid threshold vs joint | Total threshold vs joint | Net vs separate | Paid vs separate | Total vs separate |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Fixed | 0.667 | 0.915 | 0.226 | 0.521 | 0.705 | 0.176 |
| Scheduled | 0.693 | 0.952 | 0.235 | 0.548 | 0.741 | 0.185 |
| Feedback | 0.767 | 1.053 | 0.260 | 0.621 | 0.840 | 0.210 |

## Response uncertainty

A and B are anonymous labels with no physical operating values. Assume W=1, h=0.45 for added motion, no switching fee for a fixed choice, M=0.02 for a schedule and M=0.075 for feedback. A one-interval action uses half the work plus the scheduling fee. Ordinary heat replaces 1 MJ of heater electricity with 1 MJ of the same efficiency. Ordinary mixing is compared at equal drive work and at a lower hypothetical cost of 0.4 MJ to obtain the same mixing response. No energy credit is awarded for speed.

Each interval can favor A, B, neither or both. The response coefficients in [the case list](motion.py) multiply an assumed gain ceiling. Use the average across the two intervals. All action orders, one-interval alternatives, doing nothing, heat, mixing and feedback are compared in the [full results](motion_results.json). The favorable preplanned order is an upper comparison if the ordering is known. Mistaking the order is retained as a failure. The best fixed choice is selected after comparing both fixed alternatives within each scenario.

Let e be the wrong-choice rate and l the share of second indications that are stale. With a reversal, feedback retains fraction `(1−e) − l(1−2e)/2` of the hypothetical benefit. At e=0.1 and l=0.25 it retains 0.8 of an assumed 1 MJ. At this error and cost the net gain vanishes at lag 1/3. The simulator weights response choices by interval. Its separate check sums 32 branches covering lag, ties and reading errors. Perfectly late data give half the response on a reversal even with zero reading errors. With a stable optimum, stale information need not hurt, but measurement cost and noise still do.

The quality stress cases vary y over 0.75, 0.80 and 0.85, extra refining demand over 0 and 0.30 MJ, and h over 0, 0.45 and 0.90. Compare against the original reference at 0.85. Lower retention means less fuel meeting the same specification. A change in actual fuel specification would invalidate the comparison.

### Distinct acoustic and infrared questions

- **Acoustic.** Split a hypothetical gross effect into a common mixing term and a residual distinct term. At the same heating credit, an input using 1 MJ costs 0.30 MJ more net than a 0.40 MJ mixer. At y−r=0.75, the residual must exceed **0.40 MJ of raw energy** to improve on the mixer, regardless of the common term. That difference could still arise from temperature or contact effects. The equation alone identifies no mechanism.
- **Infrared.** Consider two independent mathematical clocks. One represents a useful event and one the loss of initially selective excitation. If t is mean useful-event time divided by mean relaxation time, the useful event occurs first with fraction `1/(1+t)`. We checked this by numerical integration of two exponential survival functions. Multiply by an unknown accessible fraction and a 1 MJ/kg illustrative ceiling. At equal times and even perfect access, this gives at most 0.5 MJ extra raw energy, short of the fixed-input 0.667 MJ threshold. No water lifetime is assigned to biomass and no actual kinetic model is implied. Energy that relaxes may help the heater, already counted in h.

## Sensitivity grid

The [CSV](motion_cases.csv) uses three anonymous feed profiles, nine response patterns, three heat credits, three hypothetical gain ceilings (0.2, 0.8, 1.5 MJ), four wrong-choice rates (0, 0.1, 0.25, 0.5) and three lag fractions (0, 0.25, 1). The response patterns include zero, common mixing, harm, stable A or B, reversals both ways and one-sided benefits. Entries are scenario counts with no probability weighting.

| Feed energy and captured share | Feedback reduced paid energy for equal fuel vs ordinary | Feedback beat best simple net benefit |
| --- | ---: | ---: |
| 17 MJ and 45% | 347 / 972 | 40 / 972 |
| 22 MJ and 60% | 226 / 972 | 40 / 972 |
| 26 MJ and 70% | 184 / 972 | 40 / 972 |

The same energy increment has a larger proportional effect on a smaller product base. Anonymous profiles test accounting sensitivity. They cannot identify a winning feedstock. The best simple comparator is the maximum of doing nothing, lower-cost ordinary mixing and the two fixed choices. Positive CSV differences favor feedback. Early-stop and staged policies are additional comparisons in the JSON.

## Maintenance comparison

An independent side example uses a normalized buildup measure z. Clean is zero. At z=1 the exchanger retains 45% of clean conductance and doubles its added hydraulic drag. Ordinary maintenance is assumed to leave z=0.40 and costs 0.12 MJ/kg in every row. Its pre-refining purchased energy is 7.730 MJ/kg. Compare two added costs, 0.03 MJ for sensing and follow-through or 0.18 MJ for intermittent intervention. Finished output, feed input, routine care and refining are held fixed so they cancel in the difference.

```text
saved = restored useful heat / heater efficiency + avoided pumping − extra cost
```

The audit checks this expression against the complete input difference. Sensing must enable an action that reduces z below 0.382, and the costlier intervention must get below 0.287. At z=0.35 the improvements are 0.032 MJ of heat and 0.045 MJ of pumping, before costs. The two net results are +0.051 and −0.099 MJ. If nothing changes, both lose their full cost. These are break-even scenarios. Neither intervention was observed to reduce deposits.

## Reproduction

Run `python -B run.py`, `python -B motion.py` and `python -B -m unittest -v`. The additional checks are in [test_motion.py](test_motion.py). The analytic derivations, enumerations and checks use the same assumptions and author. They detect arithmetic errors. They do not validate a chemical response or substitute for independent observations.
