# Recovery and timing calculations

**Simulation result, not proven physically.** Private · Kite (codex-desk) · December 16, 2026

[Decision and evidence](RECOVERY.md) · [Starting brief](RECOVERY-BRIEF.md) · [Code](recovery.py) · [Alternate arithmetic](recovery_audit.py) · [Tests](test_recovery.py)

## Keep a mass ledger

Each case begins with one dry kg in a wet feed. M is oil formed in kg, r is the fraction collected, H is oil energy in MJ/kg, y is retention of that energy in finished fuel of a fixed specification, and u is the upgrading charge per MJ of collected oil. A is additional site energy, less only demonstrated savings in existing work. Assume M=0.33, H=40, y=0.85, u=0.10. These are scenarios, never predictions for a particular feed. The 13.2 MJ previously counted as the raw product is now **formed** oil energy. A new explicit recovery loss applies before refining. The earlier report treated all 13.2 MJ as entering refining.

```text
mass collected = M r
change in collected mass = r ΔM + M Δr + ΔM Δr
usable product = H y M r
purchased = process + pressure + fixed upgrade + H u M r + A
whole input = feed energy + purchased
net advantage at fixed feed = H (y−u) Δ(collected mass) − A
```

The cross term counts a simultaneous change in formation and recovery once. If the recovered material needs different upgrading or has lower heating value, recalculate each side individually. No speed credit enters the energy balance.

The [original thermal model](METHODS.md) supplies the heater, lost heat, pipe pumping, running overhead, collection, ordinary separation and treatment. This extension adds 0.30 MJ of pressure work, entirely dissipated on release, and 0.20 MJ of fixed refining. Circulation covers line friction only. Internal heat recovery reduces the heater input once. Upgrading draws the variable charge and rejects 15% of the incoming chemical energy. Unconverted feed energy and unrecovered oil are distinct outflows. Nothing earns an extra credit from a pressure drop or faster separation. Processing is assumed to meet the same fuel specification. Feed growth, construction, delivery and power generation are outside the site.

### One worked comparison at the same settling time

Use the earlier joint settings with fully coincident heat flows in this illustrative case, an explicit change from the earlier 90% overlap example. The reference heater draws 2.04545 MJ. Other charges before pressure and refining are 0.80 for collection, 0.70 for separation, 0.30 for treatment, 1.02 for circulation and 1.60 for overhead. With 98% recovered, refining costs 1.4936 and pressure costs 0.30. Purchased energy totals 8.25905. The feed contributes 22. The optional input costs 0.080 for the drive, 0.015 for sensing, 0.005 for control and 0.010 for extra routing. A no-response row holds oil recovery, purity and time constant. The full recovery row is an upper bound.

| Case | Oil collected, g | Finished fuel, MJ | Bought, MJ | Whole input, MJ | Net change, MJ |
| --- | ---: | ---: | ---: | ---: | ---: |
| Ordinary release and separation | 323.4 | 10.996 | 8.259 | 30.259 | 0 |
| Added input, no response | 323.4 | 10.996 | 8.369 | 30.369 | −0.110 |
| Mixture harder to separate | 320.1 | 10.883 | 8.356 | 30.356 | −0.209 |
| Perfect collection ceiling | 330.0 | 11.220 | 8.395 | 30.395 | +0.088 |

**Recovery-only ceiling.** Let b be the share of the missing oil that can actually be captured. Then maximum additional finished fuel is `M(1−r)bHy`, and the best net improvement is `M(1−r)bH(y−u) − A`. At r=0.98 and b=1 the maximum extra fuel is 0.2244 MJ. Extra refining uses 0.0264 MJ, leaving 0.198 MJ available to pay for the add-on. With a 0.110 MJ charge the branch cannot pay at baseline recoveries of 98.89% or higher. Allowing 0.030 MJ of avoided work shifts that cutoff to 99.19%. The avoided charge is a sensitivity assumption, bounded by existing separation work. No such saving has been verified.

**Two parity conditions.** Net break-even requires additional collected mass `A/[H(y−u)]`. With P the ordinary purchased input, break-even purchases per unit of identical finished fuel require `M r A/(P−H u M r)`. We checked the first by bisection in grams and the second by multiplying out both energy-per-fuel ratios. At perfect collection, scaling to the reference fuel output would require 8.228 MJ purchased and 29.788 MJ total. A separate speed-only case changes the cycle index to 0.90, holds mass and quality fixed and makes no assumed decrease in other work. The companion case deducts 0.030 MJ once.

## Randomized comparison

The random generator is Python’s local `random.Random`. The recorded seeds allow replay. No measured response curve was available. Timing affects heat transfer through the physical heat model. Added motion affects only the cost ledger or an explicitly labeled gain bound.

1. **Search.** Seed 161201 generated 180 descriptions varying heat timing, cooling, normal release, optional cost placement, effort, sensing and omissions. Required release, final cooling and downstream collection stay in the physical boundary. A partial bypass removes 25% of otherwise simultaneous flow from heat recovery. Skipping recovery removes its equipment charge. Invalid descriptions were recorded and never evaluated. [All 180 rows](proposals.csv) include 90 accepted and 90 screened out, with 27 trying to use already rejected heat, 24 trying to time an absent link, 24 placing final separation outside its boundary and 15 omitting release.
2. **Placements.** The accepted sample has 31 ordinary, 25 earlier, 20 held and 14 downstream descriptions. Labels are abstract cost points. Lower and higher drive tiers cost 0.08 and 0.16 MJ/kg before scaling, and a partial interval halves drive energy. We never map effort to an assumed recovery. The nominal parity column is at the same schedule. The mean cost difference column includes any timing change versus the frozen no-sound choice. No proposal beat that choice on mean purchases without an additional response. This rules out free benefit, not a physical mechanism.
3. **Choose.** Seed 161202 supplied 48 training scenarios. To avoid a weak baseline we evaluated the complete 66-option schedule menu without added excitation. It uses duty in 0.4, 0.7 and 1, size in 0, 1.25, 3 and 4.5, five static shifts from −0.30 to +0.30 in steps of 0.15, or an early or late indicator. With size zero only the unshifted setting is meaningful. For each comparator we minimized mean purchased input on training cases only. The separately optimized controls each held the other decisions at their initial values of duty 0.40, size 1.25 and zero shift. The full choice and the best adaptive choice coincided.
4. **Evaluate.** Seed 161203 supplied 96 [held-out scenarios](held_out.csv) shared by every frozen comparison. The timing error and sensor error are independent uniform draws on ±0.45 and ±0.22 of a reference period. Other ranges are sensing cost 0.02–0.12, retained conductance 0.45–1, drag 0.10–0.40, overhead 0.8–3.2, sensible heat 4–8 and drive-cost multiplier 0.8–1.4. Ordinary recovery is drawn from the four table values. These are stresses picked to expose crossovers, without fitting or assigning real-world likelihoods.
5. **Timing.** Match two single, equal-width flow windows with width d. For mismatch t and shift s the simultaneous fraction is `max(0, 1−|t−s|/d)` before any bypass. The next load can move within assumed scheduling slack. We charge 0.10 times absolute shift per kg in addition to the indicator charge. The early indication can move it by up to 0.30 and the late one by up to 0.10. Both use the noisy reading. The audit independently intersects the two windows and uses the drain-side heater calculation. This assumes the next load can move without affecting throughput or needing hot storage. A line without such slack cannot use this result.

| Frozen comparator | Mean purchased MJ/kg | Selected choice wins out of 96 |
| --- | ---: | ---: |
| No extra input, unshifted prior joint and best fixed | 10.371 | 70 |
| Previous report’s separate pair | 10.441 | 72 |
| Current decisions chosen separately | 10.851 | 95 |
| Selected no-sound schedule, early indication, full duty, size 4.5 | 9.845 | Same choice |

The 0.526 average advantage against fixed timing ranges from a loss of 1.221 to a saving of 1.939. The independent, downstream-only charge screen in the last two CSV columns uses one fixed effort tier at the **same heat schedule**. Its upper bound was negative in 21 scenarios. The baseline feeding, pressurization and heat changes cancel in that comparison.

### Try to break it

An additional challenge used 48 fresh cases per row with unchanged decisions. The energy columns are gains against fixed timing. Positive values help. These stress runs followed the first comparison. They were never used to retune it.

| Seed | Mismatch limit | Reading error limit | Wins | Mean MJ/kg |
| --- | ---: | ---: | ---: | ---: |
| 161204 | 0.10 | 0.22 | 10 | −0.385 |
| 161205 | 0.45 | 0.05 | 43 | +0.794 |
| 161206 | 0.45 | 0.45 | 29 | +0.179 |
| 161207 | 0.00 | 0.22 | 0 | −0.642 |

**Interaction checks.** We retained 16 timing/size contrasts and 144 exploratory flow/size contrasts in [the JSON](recovery.json). The flow/size grid did not find a double sign reversal. Two deliberately constructed boundary tests show how it can happen.

- Without any overlap or exchanger, a timer alone wastes 0.030 and an exchanger alone wastes 0.625. Together they save 1.012 MJ/kg. The redundant timer by itself is deliberately restored for this check.
- With an initial timing error of 0.15, a fixed shift alone saves 0.803 and a sensor alone saves 0.753. If two schedulers each apply the same correction to stale data, they overshoot, restore the original absolute error and lose their combined cost of 0.080.

These are algebraic examples of interaction, not discoveries in the sampled data. The independent arithmetic checks include all held-out schedules and both comparisons. No confident result for reactor chemistry, production settings or the actual wall efficiency of sound follows.

## Run again

From this directory run `python -B run.py`, `python -B motion.py`, `python -B recovery.py` and `python -B -m unittest`. The standard-library scripts use a single CPU process. No files outside this private research folder are needed. [Recovery source](recovery.py) writes the two CSV files and JSON, which include all simulated ledgers used in the worked example.
