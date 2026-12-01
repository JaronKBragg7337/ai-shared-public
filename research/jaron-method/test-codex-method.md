## Layer-Cancel-Merge run — How can an outdoor device run unattended for years in Indiana?

Monday, November 30, 2026 · 10:20 p.m. EST · Codex · Invention

**Design a winter-sized battery reserve, recharge it with solar, and give piezo and thermoelectric harvesters independent inputs they can earn their way onto.** Size the first version for zero contribution from either auxiliary harvester. For an illustrative **100 mW average load at the battery**, start with a **25 W panel and a 12 V, 34 Ah deep-cycle AGM battery**. That gives a path to a **21-day zero-harvest test**. The actual load and installation site still determine the final sizes.

### 1. Systems

The spark was the chance that existing heat and vibration could supply power during some of the hours when the panel cannot.

| System | Called | Does now | Could do here |
|---|---|---|---|
| A | Solar panel | Converts available light to DC power | Run the load and refill the reserve when light returns |
| B | Piezo plus thermoelectric generator (TEG) | Converts vibration to electrical pulses and a temperature difference across the TEG to DC | Offset part of the battery draw while the equipment is already shaking or shedding heat |
| D | Uninterruptible power supply (UPS), from IT | Stores energy, protects loads, and restarts after power returns | Supply the reserve, load-priority, and automatic-restart logic for the outdoor device. [Eaton UPS manual](https://www.eaton.com/content/dam/eaton/products/backup-power-ups-surge-it-power-distribution/backup-power-ups/eaton-5p-ups/user-guides/eaton-5p-ups-installation-user-manual.pdf#page=13) |

### 2. Layers

| System | Principle | Mechanism | Implementation | Environment |
|---|---|---|---|---|
| A | Light supplies energy | Convert light and regulate output | Rigid panel, mount, charge controller | Night, shade, clouds, snow, ice, and wind |
| B | Existing motion and heat flow can supply energy | Rectify piezo pulses and boost low TEG voltage | Separate transducers, converters, and mounts | Vibration spectrum, equipment duty cycle, and temperature across the TEG faces |
| D | Stored energy bridges a supply gap | Reserve, load priority, and restart threshold | Battery, power switches, and supervisor | Indoor precedent adapted to cold, heat, moisture, and years without service |

The software layer had no useful connection between A and B. At the electrical layer, each can deliver conditioned DC through its own interface. At the timing layer, the reserve covers periods when their outages overlap.

### 3. Flaws and what they can feed

| Flaw | Layer | Kills the principle? | Design response and useful output |
|---|---|---|---|
| Night, storms, and snow cut solar yield | A · environment | No | Mount steeply, above likely drifts and in open sun. Use low-solar stretches as test inputs for reserve sizing. |
| Both TEG faces approach the same temperature | B · mechanism and environment | Yes for that interval | Use an existing hot surface and a shaded passive heat sink, with the equipment’s normal cooling path preserved. Log the actual face-to-face temperature difference. Near-zero readings identify when the branch contributes nothing. |
| Shaking varies or stops, and the hardware adds bulk | B · environment and implementation | No | Measure vibration at the mount before selecting a transducer. Mount only the pieces needed for each branch. Existing vibration can also feed equipment health monitoring. |
| A and B use incompatible software | A/B · implementation | No | Use hardware power switching and a common electrical interface. The same interface gives future sources a place to plug in. |

### 4. Held pieces

- **Vibration as a wake signal.** In the shaking equipment, motion could trigger a diagnostic sample even if its energy yield is too small to justify harvesting. Mechanism layer. Actual detection reliability and standby savings are **NOT ESTABLISHED**. [Piezoelectric vibration study](https://iss.mech.utah.edu/wp-content/uploads/sites/103/2012/10/ComputerCommunications-Roundy-2003.pdf)
- **A second, near-vertical panel.** Hold it as an alternate mounting geometry if the first panel stays snow-covered. Implementation layer. Its value depends on shade, drift height, and how often the two panels clear at different times. Site benefit is **NOT ESTABLISHED**. [National Laboratory of the Rockies snow model](https://samrepo.nlr.gov/help/pvwatts_system_design.html)

### 5. Cancelled

| Piece | Why it drops out | Layer | Kept where |
|---|---|---|---|
| Bulky combined harvester and shared vendor software | Each source needs different conditioning. A single package ties their installation and failure together. | Implementation | M-0025 and this run |
| Credit for heat or vibration during every solar outage | The equipment may be off, or the temperature difference may collapse. Producing extra motion or heat from the same battery spends the reserve. | Principle and environment | M-0025 and this run |
| Sizing from average winter solar yield alone | Averages hide consecutive deficits and how much charge the battery had at the start. | Mechanism | This run’s test plan |

### 6. System C

**A protected DC supply stores energy when it is available, keeps essential loads running through shortages, and restarts itself after a deep outage.**

- **Main path.** Start with a rigid, south-facing panel at roughly 60° from horizontal. Feed a low-standby controller matched to the battery’s charge profile, with temperature measured at the battery. Put a fuse at the battery and feed the device through an efficient DC regulator sized for its startup peaks. Mount the battery off the shaking, hot chassis in a shaded, weather-protected, vented compartment. Size the controller input for cold panel voltage. The example panel calculates to about **27.5 V open circuit at −35 °C**, before tolerance, so I’d specify a **40 V-rated PV input**. [Panel specifications](https://mo.eco-worthy.com/catalog/worthy-polycrystalline-solar-panel-module-charging-boat-p-455.html) · [Battery technical manual](https://sunxtender.com/pdfs/Sun_Xtender_Battery_Technical_Manual.pdf)
- **Auxiliary inputs.** Give piezo a rectifier and clamp, and TEG a low-voltage boost converter that can handle polarity reversal if measured. Give each a small buffer and a current-limited, reverse-blocked route to a low-power load rail. Connect a branch only when its buffer can sustain the rail. The battery regulator takes over as the buffer falls. Put any future battery charging source through a charger matched to the pack. [Analog Devices piezo front end](https://www.analog.com/en/products/LTC3588-1.html) · [Analog Devices TEG front end](https://www.analog.com/en/products/ltc3109.html)
- **The loop.** Incoming energy refills the reserve. As reserve falls, the supervisor drops optional work, then shuts down at the battery protection floor if necessary. The charge path stays active. When enough charge returns for a full boot and run cycle, the supervisor restarts automatically. Log source watt-hours, battery temperature, and cutoff events locally. A new conditioned DC source can join through a protected input without changing the load logic. The design still stands with every source name removed.

### 7. Feasibility

| Claim | Tag | Evidence or cheapest real test |
|---|---|---|
| Fort Wayne is a reasonable cold-weather design reference | **CONFIRMED** | The airport record low is **−24 °F**, and annual normal snowfall is **33.6 inches**. Replay several years of hourly site irradiance with snow cover and charging limits. Track the lowest battery charge across consecutive storms. [NWS Fort Wayne climate report](https://forecast.weather.gov/product.php?format=CI&glossary=0&issuedby=FWA&product=CLA&site=CRH&version=1) · [National Solar Radiation Database](https://developer.nlr.gov/docs/solar/nsrdb/) |
| The example has enough reserve for the 21-day design test | **CONFIRMED** as arithmetic. Hardware performance **NOT ESTABLISHED**. | **100 mW × 24 h = 2.4 Wh/day**, including conversion losses, standby draw, and self-discharge allowance. **21 days need 50.4 Wh.** A 408 Wh nominal pack, budgeted at 80% aged capacity, 50% cold capacity, and 50% use of that cold capacity, gives **81.6 Wh**, or **34 days on paper** from full. Check those factors against the selected pack at the actual temperature and load. A cold or partly charged pack can run out sooner. The manufacturer also documents freezing risk at low charge. [Battery datasheet](https://sunxtender.com/datasheet/PVX-340T.pdf) · [Battery technical manual](https://sunxtender.com/pdfs/Sun_Xtender_Battery_Technical_Manual.pdf) |
| The example panel can refill the reserve between storms | **NOT ESTABLISHED** at the site | At an assumed one equivalent full-sun hour and 65% net yield, **25 W gives 16.25 Wh/day**. After the load, **13.85 Wh/day** is available to rebuild reserve. That repays a 21-day draw in about **four such days** on paper. Actual recovery depends on snow clearance, battery temperature, and charge taper. Verify that the battery periodically reaches full charge. |
| Either auxiliary branch earns its hardware | **NOT ESTABLISHED** | Measure battery watt-hours with each branch enabled and disabled for the same useful workload while solar is poor. Count converter losses, leakage, and any extra draw from the host equipment. For scale, **10 mW delivered for four hours is 0.04 Wh**, under 2% of this example’s daily demand. Keep a branch if it measurably extends reserve or powers a useful dedicated load and survives temperature and vibration cycling. |
| Cost and installation | **CONFIRMED** for price references. Installed cost and site requirements **NOT ESTABLISHED**. | Published panel, battery, and low-standby controller examples put the core parts around **$285–$310** before enclosure, mount, protection, shipping, and labor. Confirm a compatible parts list and the rules for the actual mount and location. [Panel pricing](https://mo.eco-worthy.com/catalog/polycrystalline-solar-panel-c-71_63.html) · [Battery pricing](https://www.solar-electric.com/concorde-sunxtender-pvx-340t.html) · [Controller pricing](https://sunforgellc.com/shop/product-list/) · [Indiana DHS rules](https://www.in.gov/dhs/boards-and-commissions/fpbsc-rules/) |

### 8. Verdict

**Plan to reuse.** At **1 W** instead of 100 mW, the same modeled reserve lasts **3.4 days**. Load measurement comes before hardware selection. Multi-year uptime also depends on battery aging, heat, water ingress, and whether the system can refill after back-to-back storms. If the device must keep operating through outages beyond the qualified reserve, it needs more storage or a separately sized source.

I checked the calculations and public references. The site, actual load, and hardware are unverified. No seal trigger surfaced for this design, and the how-to check is inapplicable. The design applies existing principles P-0010, P-0013, P-0097, and P-0188. The workspace was read-only, so the held pieces and design decision are recorded here.

**Next thing**  
Put a watt-hour logger at the device’s battery input and record seven days of normal operation, including idle draw and startup peaks.