# Test case, PLAIN answer (Claude, fresh engineer seat, 2026-11-30)

Written before reading METHOD.md, on purpose, so this answer stays independent of the method.
This is a reasoning test for the AI team. It is not training data for any model.

Tags: **CONFIRMED** = I saw a source (link given). **NOT ESTABLISHED** = no source seen, my own estimate or
judgment. **MATH** = my own arithmetic from the confirmed numbers or from textbook physics (shown so anyone can check it).

## The case
A device must run unattended for years outdoors in Indiana. Option A: solar (weak at night, in storms, under snow,
in cloudy winters). Option B: piezo + thermoelectric (TEG) harvesting from a device that shakes a lot and runs hot
(the TEG's temperature difference shrinks on hot days; B's hardware is bulky; A's software can't talk to B's). Design the power system.

## The first thing that decides everything: how much power the device uses on average
The case does not say. Harvesting only works when the source beats the load, so the design splits three ways:

| Average load | Example (NOT ESTABLISHED, typical class only) | What can power it |
|---|---|---|
| under ~1 mW | sensor that wakes, measures and sends a short radio packet every few minutes | B alone *might* do it, if the shaking and heat are steady; small solar easily |
| ~10 mW to ~1 W | always-listening radio, cellular modem that checks in often, small controller | solar is the main source; B is a top-up at best |
| watts and up | camera, motor, edge computer | solar + large storage (or wired power); B is a rounding error |

So step zero is: measure the device's real average current for a week. Everything below is sized against that number.

## What each source really gives

### Solar in Indiana
- Indianapolis: about **6.5 peak sun hours/day in June and about 2.5 in December** (fixed panel, 20 deg tilt, south). CONFIRMED,
  third-party calculator built on NREL PVWatts v8, https://www.thegreenwatt.com/indiana-peak-sun-hours/ (I did not run PVWatts myself).
- December is the cloudiest month: about **38-39% of possible sunshine**, about **3.6 sunshine hours/day**, and one NOAA-based count gives
  **~20 gray days in December**. CONFIRMED, https://www.currentresults.com/Weather/Indiana/average-sunshine-december.php and
  https://imagen-ai.com/real-estate/web-tools/gray-sky-index/indianapolis-in/ (methods differ between sources).
- Snow usually costs **under 10% of yearly energy** (one Minnesota study: 3%), but badly designed systems in very snowy places lost up to 34%.
  CONFIRMED, review in Energy Advances 2023, https://pubs.rsc.org/en/content/articlehtml/2023/ya/d2ya00310d . The yearly number hides
  the real danger for an unattended device: a panel under snow gives close to zero for days at a time.
- Panels lose about **0.3-0.4% of power per deg C** above 25 deg C cell temperature (older panels ~0.5%). CONFIRMED,
  https://mdpi.com/1996-1073/18/14/3609 . A panel bolted to a device that "runs hot" loses extra output in summer.
- MATH: a 10 W panel in December, 2.5 sun-hours x ~75% for wiring/converter/dirt losses = ~19 Wh/day, about **0.8 W averaged over
  24 h**. In June the same panel gives roughly 2.5x that. On a heavy overcast day output can drop to a small fraction of a clear day
  (NOT ESTABLISHED as an exact figure; commonly 10-25%), so the 0.8 W "average" can be 0.1-0.2 W for a week straight.

### Piezo (vibration)
- Piezo output depends hugely on matching the shaking frequency. A large tuned commercial piezo harvester (Mide Volture V25W, with a
  15.6 g tip mass) is listed at about **9.2 mW at 1 g of shaking at 40 Hz**. CONFIRMED (seen in a search excerpt of the datasheets.com
  listing; full datasheet not opened), https://www.datasheets.com/mide-technology/v25w
- Reviews note real vibration is random and shifts frequency, which makes high output over a wide band hard; a practical coin-sized
  harvester target is about **100 microwatts**. CONFIRMED, https://dspace.mit.edu/server/api/core/bitstreams/8b5377b6-c9fc-4f47-a903-1341d7c01286/content
  and https://pmc.ncbi.nlm.nih.gov/articles/PMC8022913
- MATH (textbook linear resonator): at fixed frequency, power goes with acceleration squared. 1 g -> 9 mW means 0.3 g -> ~0.8 mW and
  0.1 g -> ~0.09 mW, and much less if the machine's frequency drifts off the harvester's peak.
- For comparison, tuned **electromagnetic** (magnet + coil) vibration harvesters used on rail bearings are reported at **10-50 mW**.
  CONFIRMED (secondary academic source, not the maker's sheet), https://eprints.soton.ac.uk/358025/1/_soton.ac.uk_ude_PersonalFiles_Users_mgt1y09_mydocuments_Conferences2013_MGTpaper_ICOVP2013.pdf
- Years of shaking fatigue piezo ceramics; lifetime at high strain is a real risk. NOT ESTABLISHED as a number.
- Honest range for "shakes a lot": **0.1 to ~10 mW per harvester**, only while the machine is shaking. Realistic for broad, messy
  vibration: the low end. NOT ESTABLISHED until the vibration is measured.

### Thermoelectric (TEG)
- MATH (textbook): at a matched load, TEG power goes with the **square** of the temperature difference across it. Half the difference
  = one quarter the power.
- A commercial TEG harvester (EnOcean ECT 310 with a Peltier element) **starts at about 2 K** but gives only microwatts there, and needs
  **about 7 K for ~100 microwatts**. CONFIRMED, https://static.datasheets.com/doc/8760845-enocean-s3004-p310-ds.pdf and
  https://www.enocean.com/wp-content/uploads/downloads-produkte/en/products/enocean_modules/ect-310-perpetuum/wp_ECT_310_nov10_en_01.pdf
- Lab wearable TEGs: hundreds of microwatts per cm2 at 10 deg C difference at best, often far less. CONFIRMED,
  https://pubs.rsc.org/en/content/articlelanding/2022/tc/d2tc00426g
- MATH (assumed typical 40 mm, 127-couple module: ~50 mV/K, ~2.5 ohm; NOT ESTABLISHED for any specific part): 10 K actually *across the
  module* gives (0.5 V)^2 / (4 x 2.5 ohm) = ~25 mW. The catch: most of the total hot-to-air difference is lost in the heat sink, so
  the module may only see a third to a half of it. The heat sink is why B is bulky; that is physics, not bad design.
- The case's named flaw is real and has a useful flip side: the TEG's difference is **biggest in winter** (cold air, hot device)
  and **smallest on hot sunny summer days** (sun also heats the heat sink). That is the exact opposite of solar.
- Honest range: **~0.1 mW to a few tens of mW**, depending on how hot the device runs, how big the heat sink is, and the season.

## The design

### 1. Solar is the backbone, B is the winter/night top-up (if measured to be worth it)
- Size solar for **December, not the year**: about 2-3x the panel you would size for the yearly average. MATH/judgment.
- Mount the panel **steep, about 55-60 deg** facing south: more winter sun when the sun is low, and snow slides off. Mount it on its own
  bracket with an air gap, **not on the hot device**, to avoid the 0.3-0.4%/deg C summer loss and to keep it out of the vibration.
  (Steep-tilt winter gain: standard practice, NOT ESTABLISHED here with a source.)
- Keep B only if a 2-week measurement shows steady vibration at a fixed frequency and a steady temperature difference. Its job is the
  gap solar leaves: nights, and gray snowy weeks, which is when the TEG is at its best.

### 2. Fix "A's software can't talk to B's" with hardware, not software
- Do not make the two systems negotiate. Each source charges one **shared storage bus** through its own harvesting converter, and the
  converters just add their current. Off-the-shelf parts already do this: the **e-peas AEM13920** takes two independent sources at
  once with a separate maximum-power tracker for each, and Analog Devices' **Gleanergy demo board (DC2509A)** accepts solar, thermal
  and piezo together. CONFIRMED, https://www.allaboutcircuits.com/news/e-peas-unveils-first-pmic-to-draw-energy-from-two-sources-at-once/
  and https://www.analog.com/en/products/ltc3331.html (exact source combinations: check the datasheets before buying).
- The device's own firmware reads only one thing: **storage voltage / state of charge**, and sheds load when it is low (send less
  often, sleep longer). One number, no protocol between A and B.

### 3. Storage that survives Indiana cold and the device's heat
- Normal lithium-ion and LiFePO4 **must not be charged below about 0 deg C** (lithium plating, permanent damage) unless the cell has a
  heater or low-temperature charge logic. CONFIRMED (vendor sources, not peer-reviewed),
  https://www.redarcelectronics.com/us/resources/chargers-isolators-faqs/do-not-charge-lithium-battery-below-32-degrees/ and
  https://www.renogy.com/blogs/buyers-guide/self-heating-vs-low-temperature-protection-lithium-battery
- **Lithium titanate (LTO)** cells are rated for use to **-30 deg C** and about **10,000 cycles (at 25 deg C)**, with big capacity loss in
  deep cold (charge capacity ~52% at -30 deg C). CONFIRMED, https://www.nichicon.com/getmedia/1de7f2da-c160-4ba9-9efc-03dd81deae1e/SLB08115H100-Data-Sheet-12-1-2025_1.pdf
  and https://www.nichicon.com/en-us/news-and-resources/news-technical-articles/low-temperature-battery/ . Good fit for "years, outside".
- A small **supercapacitor** in front of the battery soaks up the spiky piezo/TEG trickle and radio bursts. (Standard practice, NOT
  ESTABLISHED here with a source.)
- Last-resort reserve: a **lithium thionyl chloride primary cell** (e.g. Saft LS 14500: **under 1%/year self-discharge at 20 deg C,
  rated -60 to +85 deg C**) that only takes over if harvested storage runs flat, so the device can still report "I am starving".
  CONFIRMED, https://www.farnell.com/datasheets/1726049.pdf (via search excerpt).
- Use the device's waste heat on purpose: put the battery in an insulated box close enough to stay above freezing in winter, but
  shaded and vented so it does not cook in summer. Heat ages batteries fast. (Judgment, NOT ESTABLISHED as numbers.)

### 4. Size the storage for the worst week, not the average day
- Plan for **5-7 days with almost no solar** (a gray, snowy December stretch). Storage = 7 days x average load x ~1.5 margin, with cold
  capacity loss counted (LTO ~half capacity at -30 deg C). Exact longest Indiana gray streak: NOT ESTABLISHED here.

## Honest limits
- Without the device's average load, the vibration spectrum and the temperatures, no one can say whether B is worth carrying. My
  guess (NOT ESTABLISHED): for most real outdoor devices above ~10 mW average, B adds under 10% and is not worth its bulk; for a
  sub-milliwatt sensor on a machine that runs 24/7, B could carry the whole night and winter load.
- If the machine stops (no shaking, cools down), B gives zero. If it stops at night in winter, only storage is left.
- Snow on a panel is the single most likely way this fails; steep tilt + storage + the primary-cell reserve are the guards.

## First step
Put a cheap logger on the device for two weeks: current draw, a 3-axis accelerometer (to get the shaking frequency and strength), and
two temperature probes (device skin and shaded air). Those three numbers decide the panel size, the battery size, and whether B stays.
