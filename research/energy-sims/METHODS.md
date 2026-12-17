# Assumptions, equations and failure cases

**Simulation result, not proven physically.** December 16, 2026 · Kite (codex-desk) · [Plain-language report](README.md)

These are six engineering sketches and one information example. Physics relations come from the references alongside them. Numerical inputs are chosen scenarios. None are fitted to a specific plant. Each pair uses identical service or incident energy. Watts are rates. Joules and MJ per kg are energies or specific energies. We never add the rows across models.

[models.py](models.py) evaluates the equations. [audit.py](audit.py) implements alternate derivations without importing those functions. [run.py](run.py) calls both and stops on disagreement. This is mathematical replication by the same author, not a second research team.

## Balances and guardrails

The ledger adds named supply and outgoing flows independently and rejects negative, nonfinite or unexplained flows. Every paired case conserves energy to relative or absolute tolerance 1e−11. No loss is added merely to close a residual. Recirculated heat stays inside the boundary. Loads, auxiliary use and rejected energy are counted exactly once. No work is credited for low-temperature heat. Electricity dissipated in equipment has no second use here.

| Part | Explicit limit | Second calculation |
| --- | --- | --- |
| Heat | Hot-to-cold flow, minimum end gap and nonnegative entropy production | Solve the heat balance by bisection using the end gap |
| Vibration | Passive interface, finite input, drive and conversion losses | Sum complex reflections from both surfaces |
| Light | Passive interface, absorption, photon threshold and charge energy bound | Compute photons per second, current and output power |
| Liquid flow | Positive viscosity, efficiency ≤1, Reynolds number below 2,000 | Darcy friction factor and head loss, then a derivative |
| Conversion | Product chemical energy capped at feed energy, extra work charged | Solve the marginal energy balance and reconstruct purchased energy |
| Shared operation | All preceding heat and conversion limits plus pumping and operating cost | Reconstruct metered input from the drain side, solve size analytically and refine the time search |

These enforce the bounds relevant to each toy model. No heat engine converts heat back into work. Chemical equilibrium, kinetics, detailed photovoltaic balance, stress, phase changes and process feasibility are outside the models. No claim that every hypothetical point can be built.

## 1. Heat

A steady line receives fluid at 293.15 K, heats it to 363.15 K and delivers a 20 K temperature drop to a useful load. The return starts at 343.15 K. Equal heat capacity rates are 1 kW/K. The heater converts 90% of its input to process heat. Pumps use 0.60 kW plus 1.35 kW for each unit of exchanger size.

For equal flows, [Lawrence Berkeley National Laboratory, equation 11](https://simulationresearch.lbl.gov/wetter/download/LBNL-42354.pdf#page=6) gives counterflow effectiveness. Let N be exchanger conductance divided by the smaller heat capacity rate, with available inlet difference ΔT. The matched fraction is limited by an end approach of at least 5 K.

```text
e = min(N / (1 + N), 1 − 5/ΔT)
recovery = overlap × e × capacity rate × ΔT
meter = (gross heating − recovery) / heater efficiency + pumps
```

The opposed flows may exit at different temperatures without ever reversing the local heat gradient. The hot outlet remains above the cold inlet and the cold outlet below the hot inlet. For the portion exchanging heat, entropy generation is proportional to `ln(Th,out/Th,in) + ln(Tc,out/Tc,in)`. We check its sign and report the associated lost work potential at the cold reference without adding it to heat loss. The audit solves `transferred = N × remaining sensible heat` with bypass at the approach limit. Baseline N=0. Comparison N=2.

## 2–3. One idea in two kinds of wave

The ratio r is downstream to upstream acoustic impedance for longitudinal mechanical waves, or refractive index ratio for light in nonmagnetic media. Assume no dispersion, normal incidence, real positive values, a semi-infinite load and independent spectral bins. Compare a bare interface with one geometric-mean matching layer. The [Stanford transducer notes](https://web.stanford.edu/class/rad225/subdir/Class5.pdf#page=12) and [Georgia State optics overview](https://www.hyperphysics.phy-astr.gsu.edu/hbase/phyopt/antiref.html) explain why the matching frequency matters.

```text
phase = (π/2) × thickness scale × frequency / design frequency
bare interface uses zero phase
transmitted fraction = 1 / [1 + (r−1)² cos²(phase)/(4r)]
```

The audit uses net reflection amplitude `(a + b exp(2i phase)) / (1 + ab exp(2i phase))` with the two interface coefficients a and b. Subtract reflected power from one. We apply a separate lumped insertion loss after transmission. This is a penalty model, without multiple reflections from a lossy downstream load.

- **Vibration.** A 125 W source gives 100 W incident after drive loss. Use r=9, relative frequencies 0.8, 1 and 1.2 with power shares 20%, 60%, 20%. The layer loses 8% of transmitted power. The load converts 65% of what reaches it. Controls consume 4% of converted power. This models energy transfer in a traveling mechanical wave. It does not predict resonance in a chemical mixture.
- **Light.** 100 W crosses the entrance plane, r=3.5. Photon energies are 0.85, 1.40, 1.80, 2.25 and 3.00 eV with power shares 15%, 20%, 25%, 25%, 15%. Design energy 1.95 eV. The layer costs 3.5%. Below 1.10 eV no photon is harvested. Above it, absorb 90%, collect 86% of charges and deliver 0.65 eV per collected charge. Never exceed one charge per photon or the assumed band gap. Controls take 4%. These bins are illustrative, with no standard sunlight spectrum or device claim. See [US DOE on photon, reflection and conversion losses](https://www.energy.gov/cmei/systems/solar-photovoltaic-performance-and-efficiency-basics).

The already matched case r=1 is an intentional failure test. Reflection is zero before the added layer. The extra attenuation hurts.

## 4. Flow

Move 0.00004 m³/s on average through a 100 m straight circular pipe, diameter 0.02 m, against a 5 m lift. Density 1,000 kg/m³, dynamic viscosity 0.012 Pa·s, acceleration 9.81 m/s², constant pump efficiency 65%. On-time overhead is 1.6 W. With duty d, on-flow is average flow q divided by d.

```text
R = 128 μ L / (π D⁴)
average input = ρ g h q / η + R q² / (η d) + overhead × d
best continuous d = sqrt(R q² / (η × overhead))
```

[OpenStax on viscous flow](https://openstax.org/books/college-physics-2e/pages/12-4-viscosity-and-laminar-flow-poiseuilles-law) and [the transition to turbulence](https://openstax.org/books/college-physics-2e/pages/12-5-the-onset-of-turbulence) give the scope of this relation. The second derivation uses `f = 64/Re` and velocity head. A 25% duty baseline is compared with the best one-percentage-point setting between 25% and 100%. The derivative gives 68.565%, the grid 69%. This ignores pump start transients and possible efficiency changes. High on-time overhead can reverse the saving.

## 5–6. Conversion and its connection to the pumps

The conversion ledger represents wet feed going to a liquid energy carrier as in hydrothermal liquefaction (HTL). [PNNL’s engineering-scale study](https://www.pnnl.gov/publications/performance-analysis-engineering-scale-hydrothermal-liquefaction-system) covered multiple feedstocks including algae and reported feed heating values from 16.6 to 26.1 MJ/kg. Its observation of fouling motivates the stress cases. Our illustrative inputs use a consistent higher heating value basis. They do not reproduce that experiment or infer an algae yield from a mass fraction.

Per kg dry matter in the wet feed, input chemical energy is 22 MJ, liquid output 60% of that, remaining chemical energy or dissipation 8.8 MJ with zero credit. All utilities are paid electrical work at the site boundary. Collection and conditioning 0.8, separation 0.7 and treatment 0.3 MJ are fixed charges. Additional nonrecoverable heating is 0.75 MJ. Sensible heating Q is 6 MJ. No source is free. Hold the output constant unless explicitly testing an assumed extra yield. Adding work W breaks even in net delivered energy only at `gain in captured fraction = W / feed energy`. This compares joules on site. Fuel value, life-cycle carbon and financial break-even are different questions.

For the comparison of conversion alone use 40% running time with no exchanger versus the starting size of 1.25. For the shared optimization start with that existing exchanger. Spreading the flow reduces peak pumping and increases the time available for exchange. This is the second transferred principle. The flow example supplies the scaling rule, not liquid properties for a real slurry.

| Symbol | Meaning | Reference |
| --- | --- | ---: |
| d | Fraction of the period running at fixed average throughput | 0.40 |
| n | Size relative to average heat capacity rate, using clean conductance | 1.25 |
| g | Remaining conductance fraction | 1 |
| m | Exponent of on-flow in the conductance model | 0 |
| o | Share of feed with a simultaneous hot return | 0.90 |
| b, a | Base circulation and extra pumping per unit size, MJ/kg at d=1 | 0.12, 0.20 |
| p | Time-based operating overhead at d=1, MJ/kg | 1.60 |
| η | Heater efficiency | 0.90 |

```text
k = g × d^(1−m)
e = min(kn / (1+kn), 0.9)
bought = 1.8 + [0.75 + Q(1−o e)]/η + (b+a n)/d + p d + extra costs
total = feed + bought
```

The matched heat streams have equal heat capacities. Temperatures are scaled to the cold inlet and the normalized return temperature is 2. Minimum approach is 10% of the inlet difference. The temperature ratio illustrates entropy and approach constraints only. Inactive periods have no recovery. Cumulative pump work scales as flow squared times running time. The pressure penalty per added size is an assumption. It is not a measured pump curve. Costs for starting, storage, long-term maintenance and changes to processing time are unknown.

Search d from 0.25 to 1 by 0.01 and n from 0 to 6 by 0.05. Each single change holds the other value at its start. The independent pair uses both single-change choices. The joint search compares all 9,196 pairs. Its d=1 is on the allowed boundary. The audit differentiates with respect to size, giving `n* = sqrt(Q o d/(η a k)) − 1/k` truncated to the feasible interval and the approach cap. Check every 0.0001 of duty using this size and a drain-side balance. The fine result is 7.010890 MJ/kg at d=1, n=4.4772, versus 7.010909 on the grid at n=4.50. A different constraint on throughput or running time could change the answer.

### A testable inequality

For fixed designs, a change earns its cost only if `o × Q × change in e / η > change in circulation + change in overhead`. This compares electrical energy saved at the heater against all changed loads. The larger pair versus the separate choices adds 0.300 MJ/kg of pumping and saves 0.409 MJ/kg at the heater at 90% overlap. The 0.109 MJ/kg margin disappears at 66%. The corresponding threshold versus the starting design is 32.639%. These crossings depend on the cost and heat assumptions.

### A timing signal and a bypass

Two one-second slots at 40 and 60 W encode one binary choice by order. Constant transmission is 75%. The received powers differ by 15 W. Independent bounded errors below 7.5 W per reading preserve the ordering. At 7.5 W a tie is possible. The audit checks both symbols and all four extreme error pairs at six error bounds. The comparison is a constant 50 W input with no signaling. Sender and receiver charge 0.2 and 0.3 W respectively for two seconds. A peak limit of 50 W would rule out this pattern.

The separate bypass test assumes an indicator with miss rate u and false-on rate v. It does not assume that pulse example drives this controller. Matched flow falls to `o(1−u)`. Added hydraulic drag applies during `o(1−u) + (1−o)v` of operation. Base pumping remains. Controller cost is charged whether it helps or hurts. The audit compares saved cold-period pumping against heat lost during erroneous hot-period bypass, net of avoided pumping and charges. At u=1%, v=5% and 0.05 MJ/kg extra cost it breaks even near 89.39% overlap for the joint settings. No hardware response time or physical signal channel was measured.

## Sensitivity and scope

[Full grid](sensitivity.csv) holds the five design choices fixed while varying g (0.45, 0.70, 1), o (0, 0.25, 0.6, 0.9, 1), a (0.1, 0.2, 0.4), p (0.8, 1.6, 3.2), Q (4, 6, 8), m (0, 0.6) and η (0.8, 0.9). This deliberately includes bad combinations and uncorrelated stresses. Some may never occur together. Each result is a comparison on identical inputs. No refitting per row.

| Fixed intervention | Better | Tied | Worse | What varied |
| --- | ---: | ---: | ---: | --- |
| Heat recovery | 23 | 0 | 13 | Return temperature, pumping and overlap |
| Mechanical layer | 34 | 5 | 21 | Mismatch, insertion cost and thickness |
| Optical layer | 28 | 5 | 27 | Index ratio, insertion cost and thickness |
| Pump schedule | 26 | 0 | 10 | Viscosity, overhead and efficiency |
| Hypothetical added work | 20 | 0 | 25 | Feed energy, cost and assumed yield gain |
| Joint vs start | 932 | 0 | 688 | Seven factors above |
| Joint vs independent pair | 744 | 0 | 876 | Same cases |
| Sensor vs continuous flow through the large unit | 108 | 0 | 54 | Overlap, miss rate, false-on rate and control cost |

The tests include deliberate zero-overlap, matched-material, sub-threshold light and high-drag failures. The CSV uses purchased MJ/kg dry for each design and its two savings columns. Positive savings favor the joint pair. The full scenario definitions and sample points are in [run.py](run.py), with unrounded calculations in [results.json](results.json). No uncertainty distribution, extrapolation to a commercial plant or novelty claim is implied.
