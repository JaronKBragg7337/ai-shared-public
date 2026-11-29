# Voyager 1 mission-control game: fact sheet

Checked Saturday 11/28/2026 (web research, NASA/JPL pages first). Each fact lists the date, what happened, the source and how sure we are.

**How sure each fact is:**
- **NASA** = confirmed on a NASA or JPL page.
- **PRESS** = reported by press only.
- **UNVERIFIED** = conflicting or not found.

**Main warning for the game:** the 2026 data loss (11/14/2026) is still NOT fixed as of 11/28/2026. NASA has named no cause yet. Don't write any "fix" for it as fact.

---

## 1. Launch and basics (short)

| Date | Fact | Source | Sure? |
|---|---|---|---|
| 9/5/1977, 12:56:01 UT | Voyager 1 launches (Voyager 2 launched first, 8/20/1977) | https://science.nasa.gov/mission/voyager/voyager-1/ | NASA (V2 launch date: from general knowledge, not re-checked) |
| 3/5/1979, 12:05 UT | Jupiter closest approach, ~174,000 mi (280,000 km) | same | NASA |
| 11/12/1980, 23:46 UT | Saturn closest approach, ~78,000 mi (126,000 km) | same | NASA |
| 8/25/2012 | First spacecraft to leave the heliosphere (interstellar space) | same; https://www.nasa.gov/news-release/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/ | NASA |
| - | Golden Record: 30 cm gold-plated copper disc; greetings in 55 languages, 35 natural sounds, 90 min of music, 115 images | https://science.nasa.gov/mission/voyager/voyager-1/ | NASA |
| - | Built to last 5 years; it turns 50 in 2027 | https://www.space.com/space-exploration/voyager/voyager-1-team-unbowed-by-communications-glitch-celebrates-epic-1-light-day-distance-milestone | PRESS |
| - | Launched with 10 science instruments | https://science.nasa.gov/blogs/voyager/2026/10/29/nasas-voyager-1-conserves-power-resolves-brief-communications-pause/ | NASA |

## 2. Distance and signal

| Date | Fact | Source | Sure? |
|---|---|---|---|
| **11/18/2026, 2:16:07 a.m. PST** (5:16 a.m. EST, 10:16 UTC) | **Voyager 1 reached one light-day from Earth: 16.094 billion mi (25.902 billion km).** First spacecraft ever to get that far. | https://www.nasa.gov/news-release/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/ ; https://science.nasa.gov/mission/voyager/where-are-voyager-1-and-voyager-2-now/ | NASA |
| 11/19/2026 (early Thursday) | NASA confirmed the milestone when the signal from 11/18 arrived 24 h later. It used the **carrier signal + trajectory math**, because no data is coming down. JPL held a press event in the Von Karman auditorium, the first Voyager event there since 1989. | NASA release above; https://science.nasa.gov/blogs/voyager/2026/11/18/voyager-1-engineers-analyze-data-issue-ready-to-confirm-light-day/ ; Space.com above | NASA (the auditorium detail is PRESS) |
| 11/17/2026 | Empire State Building lit gold (Nicky Fox, Ann Druyan) | Space.com above | PRESS |
| now (11/28/2026) | Distance from Earth: about 16.1 billion mi / 25.9 billion km. One-way light time: about 24 h (a few minutes over by now). Round trip: about 2 days. | computed from the NASA 11/18 figure | ESTIMATE. For an exact number, use JPL Horizons or the NASA "cosmic odometer". |
| 2026 | Speed: about 38,000 mph (61,155 km/h), about 17 km/s, relative to the Sun | NASA release above; Oct 29 2026 blog | NASA |
| 2026 | Distance from the Sun: one light-day around 2/3-4/2027 | https://orbitalradar.com/deep-space/voyager-1/one-light-day | UNVERIFIED (one fan site) |
| 2026 | The team listens to Voyager 1 every day and sends commands once a week (Suzanne Dodd) | NASA release above | NASA |
| 2013 page | Main transmitter puts out about **22 W** (X-band) | https://www.jpl.nasa.gov/images/pia17047-voyager-signal-spotted-by-earth-radio-telescopes/ | NASA |
| - | Normal downlink: **160 bits per second**. Dropped to 40 bps at times in Dec 2023. During the planet flybys it was up to 115,200 bps. | https://archive.seti.org/detecting-voyager-1-ata ; https://hackaday.com/2022/06/08/how-is-voyager-still-talking-after-all-these-years | PRESS. We found no current NASA page that states 160 bps. |
| - | S-band backup transmitter is much weaker. Before 10/2024 it had not been used to talk to Earth since 1981. | https://science.nasa.gov/blogs/voyager/2024/10/28/after-pause-nasas-voyager-1-communicating-with-mission-team/ | NASA |
| - | Deep Space Network (DSN): three sites about 120 degrees apart (Goldstone CA, Madrid, Canberra). Each has one 70 m dish and several 34 m dishes. | DSN pages; https://maketecheasier.com/how-deep-space-network-hears-voyager/ | NASA/PRESS |
| 11/14/2026 | It was a **Canberra** DSN antenna that locked on and got carrier-only. NASA did not name which dish. | Nov 18 2026 blog | NASA |
| 5/14/2025 | NASA said DSS-43 (70 m, Canberra) "is the only DSN dish with enough signal power to send commands to the Voyagers". It was down for upgrades 5/4/2025 to 2/2026, with short work windows in Aug and Dec 2025. | https://science.nasa.gov/blogs/voyager/2025/05/14/nasas-voyager-1-revives-backup-thrusters-before-command-pause/ | NASA |
| 2020 | NASA (2020): DSS-43 is the only dish that can command **Voyager 2**, because V2 is below Earth's orbital plane. Voyager 1 can be reached from the northern-hemisphere sites. | https://www.jpl.nasa.gov/news/nasas-deep-space-antenna-upgrades-to-affect-voyager-communications/ | NASA. **Conflict:** the 2025 wording says DSS-43 is needed for both. **Game-safe line:** "DSS-43 is the only dish strong enough to command Voyager 2. NASA said in 2025 it was also needed for Voyager 1." We did not confirm that the upgrade finished in Feb 2026. |

## 3. Faults and fixes, in order (keep them separate)

### A. 2022: AACS sends garbage attitude data
- **Early 2022:** The attitude control computer (AACS) worked fine, but its health data came down garbled. Science data was NOT affected.
- **Cause:** The AACS was sending its data through an onboard computer that had died years before.
- **Fix:** Engineers told it to use the right computer again. Announced **8/30/2022**. Nobody knows why the routing flipped.
- Source: https://www.jpl.nasa.gov/news/engineers-solve-data-glitch-on-nasas-voyager-1/ (NASA)

### B. 11/14/2023 to 2024: FDS sends gibberish (the famous fix)
- **11/14/2023:** Voyager 1 stopped sending readable science and engineering data. It still took commands. The TMU (the radio data unit) sent a **repeating pattern of ones and zeros**, as if stuck. NASA source: https://www.jpl.nasa.gov/news/nasas-voyager-1-resumes-sending-engineering-updates-to-earth (the "repeating pattern" wording is from NASA's 12/12/2023 post, copied at https://science.nasa.gov/blogs/voyager/2024/03/15/engineers-working-to-resolve-issue-with-voyager-1-computer).
- **12/2023:** Engineers restarted the FDS (flight data subsystem). It did not help. The data rate was switched between 160 and 40 bps (PRESS).
- **3/1/2024:** A "poke" command was sent. **3/3:** an odd new signal came back. **3/7:** decoding began. **3/10:** it turned out to be a readout of the whole FDS memory. https://science.nasa.gov/blogs/voyager/2024/03/13/nasa-engineers-make-progress-toward-understanding-voyager-1-issue-2/ (NASA)
- **Cause:** One failed memory chip in the FDS. Press says about 3% of FDS memory was lost (PRESS only).
- **4/18/2024:** Engineers moved the engineering-data code to a new spot in memory, split into pieces that still work together. **4/20/2024:** first readable engineering data in 5 months. One-way signal time then: about 22.5 h. (NASA)
- **5/19/2024:** Command sent to restart science data. Two instruments came back right away: **plasma wave and magnetometer**. NASA's 5/22/2024 post, https://science.nasa.gov/blogs/voyager/2024/05/22/voyager-1-resumes-sending-science-data-from-two-instruments. Some press says 5/17; NASA's 6/13 post says 5/19.
- **By 6/13/2024:** all **four** instruments working again (plasma wave, magnetometer, cosmic ray, low-energy charged particles). NASA did not give the exact day. Cleanup still to do: re-sync the clocks of the 3 onboard computers, and maintain the tape recorder. https://science.nasa.gov/blogs/voyager/2024/06/13/voyager-1-returning-science-data-from-all-four-instruments/ (NASA; the instrument names come from NASA's instrument table)

### C. 2024: thruster switch (clogged fuel tubes)
- **Problem:** Thruster fuel tubes clogged with silicon dioxide, which comes off the aging rubber diaphragm in the fuel tank. One tube narrowed from 0.25 mm to 0.035 mm.
- **8/27/2024:** Engineers confirmed the switch to the other thruster branch worked. To warm that branch, they turned off a main heater for up to an hour to free up power. Announced **9/10/2024**.
- Source: https://www.jpl.nasa.gov/news/voyager-1-team-accomplishes-tricky-thruster-swap/ (NASA)

### D. 10/16 to 11/2024: radio switches itself to S-band
- **10/16/2024:** A heater command trips fault protection.
- **10/18:** The signal is lost, then found later that day at a lower data rate.
- **10/19:** Contact stops. The X-band radio has turned off and the weaker S-band one is on.
- **10/22:** Command sent to check the S-band.
- **10/24:** Back in touch.
- **Early 11/2024:** X-band back on.
- **Week of 11/18/2024:** All 4 instruments sending data again.
- Sources: https://science.nasa.gov/blogs/voyager/2024/10/28/after-pause-nasas-voyager-1-communicating-with-mission-team/ ; https://science.nasa.gov/blogs/voyager/2024/11/26/nasas-voyager-1-resumes-regular-operations-after-communications-pause/ (NASA)

### E. 2/25/2025: cosmic ray instrument turned off
- Voyager 1's cosmic ray subsystem (CRS) was turned off to save power.
- On the same plan, Voyager 2's LECP went off on 3/24/2025.
- Source: https://science.nasa.gov/blogs/voyager/2025/03/05/nasa-turns-off-2-voyager-science-instruments-to-extend-mission/ (NASA)

### F. 2025: dead roll thrusters revived
- The primary roll thrusters had been dead since **2004** (two small heaters lost power).
- The team flipped what they believed was a stuck heater circuit switch. Success was seen on **3/20/2025**: the heater got warm within 20 min. The firing itself happened about a day earlier.
- This was done before the DSS-43 shutdown (from 5/4/2025). The backup roll thrusters might clog as soon as fall 2025.
- Source: https://science.nasa.gov/blogs/voyager/2025/05/14/nasas-voyager-1-revives-backup-thrusters-before-command-pause/ (NASA)
- **Date warning:** the post is dated 5/14/2025, and 3/20 is read as 2025 from that. The page text says "March 20" with no year.

### G. 2/27/2026 and 4/17/2026: power dip, then LECP off
- **2/27/2026:** Power dropped unexpectedly during a planned roll. Another drop could have tripped the low-voltage fault protection.
- **4/17/2026:** Commands sent to turn off the **Low-Energy Charged Particles (LECP)** instrument. Shutdown took about 3 h 15 min after arrival. Its small motor (0.5 W) was left on so it might restart later. Expected to add about 1 year.
- Source: https://science.nasa.gov/blogs/voyager/2026/04/17/nasa-shuts-off-instrument-on-voyager-1-to-keep-spacecraft-operating/ (NASA)

### H. 7 to 9/2026: the "Big Bang" power swap
- **What it is:** turn off 3 devices and turn on 3 lower-power ones, all at once. All three swaps have to happen together to keep the spacecraft warm in the right places.
- **Voyager 2:** done first, by about mid-July 2026 (SciAm). NASA posted about it 8/4/2026.
- **Voyager 1:** done in **early September 2026**, about 6 weeks after Voyager 2. Without it, Voyager 1 would have had to turn off another instrument as early as summer 2027. https://science.nasa.gov/blogs/voyager/2026/10/29/nasas-voyager-1-conserves-power-resolves-brief-communications-pause/ (NASA)
- **Which devices:** off went an old tape recorder and two heaters; on went two other heaters and a propulsion item. https://www.scientificamerican.com/article/nasas-voyager-2-survives-daring-big-bang-maneuver/ (PRESS)
- **Is LECP coming back?** NASA said in April it might restart LECP if the swap worked. We found no NASA statement that LECP is back on. **Treat it as still off.**

### I. 10/18 to 10/20/2026: 48-hour silence
- **What happened:** The DSN heard nothing at two planned contacts, 24 h apart, on **10/18 and 10/19/2026**. The signal came back **by itself on 10/20**, before any fix was sent.
- **What was found:** one group of thrusters went offline and fault protection switched to the backups. The root cause is still being studied.
- **Quote (Kareem Badaruddin, mission manager):** "This is the first time we've seen the spacecraft do something like this."
- Source: https://science.nasa.gov/blogs/voyager/2026/10/29/nasas-voyager-1-conserves-power-resolves-brief-communications-pause/ (NASA)
- **Press errors:** some press says 24 h. Universe Today says it "began 10/20". **NASA says 48 h, 10/18 to 10/19, back 10/20.**

### J. 11/14/2026 to now: carrier signal but no data (STILL OPEN)
- **11/14/2026 (a Saturday):** The team learned Voyager 1 had stopped sending science AND engineering data. A Canberra DSN antenna locked onto a **carrier signal with no data**. (NASA)
- **What the carrier tells us:**
  - The AACS is still pointing the spacecraft at Earth.
  - The antenna and radio still work.
  - The fault likely lies with the computer that gathers and formats the data. That is the FDS's job, but **NASA's 11/18 post does not name the FDS**. (NASA)
- **11/19/2026, Suzanne Dodd (project manager):**
  - "very strong carrier signal"
  - "We currently don't have a frame sync, so we're not getting the science or engineering data"
  - The anomaly is "not something unseen before"
  - She is confident it will be back "not too long" from now
  - Source: Space.com above (PRESS, quotes from a NASA event)
- **NASA's other points:**
  - The team is checking whether the October silence and this fault are linked.
  - The 2023 experience is guiding the response.
  - Diagnosis may take "weeks or longer" because each command and reply takes about 24 h each way.
  - Source: https://science.nasa.gov/blogs/voyager/2026/11/18/voyager-1-engineers-analyze-data-issue-ready-to-confirm-light-day/ (NASA)
- **11/24/2026:** NASA/JPL told CNN the problem is still going on. https://www.cnn.com/2026/11/24/science/voyager-1-nasa-communication-breakdown-data-glitch (PRESS; the page was blocked for us, so we know this second-hand from https://theaceofspace.substack.com/p/voyager-1-crossed-one-light-day-it)
- **Status 11/28/2026:**
  - No new NASA post after 11/18 (the Voyager blog list was checked today).
  - **No cause has been announced, no fix has been announced, and data has not come back.** About 14 days without data.
- **NOT supported:**
  - "Repeating pattern" in 2026. That was the **2023** symptom. The 2026 reports say carrier only, no frame sync.
  - "A memory chip failed" in 2026. Only one weak site (asiadaily.org) says this, and that is likely mixed up with 2023.
  - "Engineers hope to keep it running until Sept 2027." From a minor outlet only.

## 4. Power

| Fact | Source | Sure? |
|---|---|---|
| Three MHW-RTGs (plutonium-238 generators). Each made about 158 W at launch, about 470 W total. | https://science.nasa.gov/mission/voyager/voyager-1/ | NASA (the 470 W total is PRESS) |
| They lose **about 4 W per year** | every recent NASA post | NASA |
| Output today: "a little over 200 W" (Universe Today), about 220 W (early 2026), about 230 W (July 2026) | https://universetoday.com/articles/big-bang-fix-puts-voyager-across-the-one-light-day-mark | PRESS. **NASA gives no current figure.** The game should say "a little over 200 watts". |
| The Big Bang swap cut power demand by "nearly 10 W". The team hopes it adds about 2 years per spacecraft. | SciAm above | PRESS |
| **Instruments ON now (Voyager 1): magnetometer (MAG) and plasma wave subsystem (PWS).** That is only 2. They are not sending data at the moment because of the 11/14 fault. | https://science.nasa.gov/mission/voyager/where-are-voyager-1-and-voyager-2-now/ (table updated 4/17/2026) | NASA |
| Turned OFF on Voyager 1: photopolarimeter (1/29/1980, degraded); cameras (2/14/1990, which came after the "Pale Blue Dot", taken that same day); infrared spectrometer (6/3/1998); plasma science (2/1/2007, degraded); planetary radio astronomy (1/15/2008); UV spectrometer (4/19/2016); cosmic ray (2/25/2025); LECP (4/17/2026) | same table | NASA (the Pale Blue Dot date link is general knowledge) |
| **Plan:** The Big Bang should keep current instruments on until at least the 50th launch anniversaries (summer 2027). Engineers hope at least one instrument runs into the 2030s. After the last instrument, the spacecraft keeps only its basics until power runs out. | NASA 11/2026 release; https://science.nasa.gov/blogs/voyager/2025/03/05/nasa-turns-off-2-voyager-science-instruments-to-extend-mission/ | NASA for "at least 2027" and "into the 2030s". **No NASA date for when the last instrument goes off.** |
| Low power still trips fault protection (the 2/27/2026 dip, the 10/2024 S-band switch) | above | NASA |

## 5. Voyager 2 (don't confuse it with Voyager 1)

- **Path:** launched 8/20/1977, before Voyager 1, on a slower path. It is the only spacecraft to have visited Uranus (1986) and Neptune (1989). It crossed into interstellar space in **11/2018**, six years after Voyager 1.
- **Where it is:** below Earth's orbital plane, so only Canberra's DSS-43 can send it commands. It is about 13.3 billion mi (about 21.4 billion km) from Earth (Aug 2026, PRESS). One-way light time is about 19.5 h.
- **Instruments:** it still runs **three**: magnetometer, plasma wave, and **cosmic ray**. Its plasma science was turned off 9/26/2024 and its LECP on 3/24/2025. A plan to turn off its cosmic ray instrument in 2026 was put off by its own Big Bang swap (about mid-July 2026; NASA post 8/4/2026).
- **Health:** healthy as of 11/19/2026, and it is NOT part of the November data problem.
- Sources: NASA where-are-they-now table; https://science.nasa.gov/blogs/voyager/2026/08/04/nasa-engineers-help-prolong-voyager-2s-science-mission/ ; Space.com 11/2026.
- **Sure?** Mostly NASA. The launch, Uranus/Neptune and 2018 dates are general knowledge plus the NASA release.

## 6. Common mix-ups found in the coverage

1. **Same dates, different years.**
   - **11/14/2023:** FDS gibberish began.
   - **11/14/2026:** carrier-only fault began.
   - **10/18 to 10/19/2024:** the S-band switch.
   - **10/18 to 10/19/2026:** the 48-hour silence.
   - Always write the year.
2. **Light-day vs light-year.** A light-day is about 16.1 billion mi. A light-year is 5.88 trillion mi, 365 times farther. Voyager 1 is about 1/365 of a light-year out.
3. **One light-day from Earth vs from the Sun.** NASA's milestone is from **Earth**. One light-day from the Sun comes around early Feb 2027 (unverified).
4. **When it happened vs when it was confirmed.** It reached the distance 11/18 (2:16 a.m. PST). NASA confirmed it 11/19, when the signal arrived. One press summary even put the milestone on 11/14, which is wrong. The time zones also differ: 2:16 PST = 5:16 EST = 10:16 UTC = 9:16 p.m. AEDT.
5. **The 2024 fix vs the 2026 failure.** The famous "moved code around a dead chip" fix was **April 2024**. The 2026 fault has no announced cause or fix. Headlines like "NASA restores Voyager 1" from Oct/Nov 2026 mean the **October** silence ending on its own, not the November data loss.
6. **"Repeating pattern" belongs to 2023.** The 2026 symptom is a clean carrier with no frame sync.
7. **Voyager 1 vs Voyager 2.**
   - **Instruments:** V1 has 2 on (MAG, PWS). V2 has 3 (MAG, PWS, cosmic ray).
   - **Cosmic ray:** it is OFF on V1 (2025) but ON on V2.
   - **LECP:** V1's went off 4/17/2026, V2's on 3/24/2025.
   - **Interstellar crossing:** V1 in 2012, V2 in 2018.
   - **DSS-43:** it is a must for V2 only.
8. **The Big Bang order.** V2 went first (about July 2026), V1 second (early Sept 2026). Some press says V2 was "in August", which is the date of NASA's post.
9. **Length of the October 2026 silence.** NASA says 48 h. Some press says 24 h.
10. **How long a signal takes.** 22.5 h (2023-24) and "over 23 h" (2025) are older figures. It is about 24 h now. Round trip is about 2 days, about 48 h.
11. **Job titles.** Suzanne Dodd = project manager. Kareem Badaruddin = mission manager. One summary of the 4/2026 post called Badaruddin "project manager". Use the 10/2026 NASA titles.
12. **Data rate.** 160 bps is the common figure, but sources disagree about whether it is science or engineering data, and NASA's status page is offline. Present it as "about 160 bits per second".

## Still unconfirmed (re-check before the game ships)

- Whether the 11/14/2026 fault is in the FDS, its cause, any commands sent, and any recovery. Check https://science.nasa.gov/blogs/voyager/ for posts after 11/18/2026.
- Whether the October and November 2026 events are linked.
- Whether LECP was turned back on after the Big Bang (assume no).
- The exact RTG output today (press says 200-230 W).
- Whether DSS-43's 2025-26 upgrade finished, and which dishes can command Voyager 1 today.
- The exact current distance and light time (use JPL Horizons).
- 160 bps on a primary NASA page.
- The date Voyager 1 reaches one light-day from the Sun.

## Re-check before recording (Sat 11/28/2026, ~6:10 PM ET, Claude Code for the episode)
- science.nasa.gov/blogs/voyager/: newest post is still 11/18/2026 ("Voyager 1 Engineers Analyze Data Issue, Ready to Confirm Light-day"). **No post after 11/18.**
- jpl.nasa.gov/news: newest Voyager item is the 11/19/2026 release ("NASA's Voyager 1 Makes History Reaching One Light-Day from Earth"), already used above. Its data wording: NASA "has not received science and engineering data from Voyager 1 since Nov. 14"; engineers "continue to analyze the issue". No cause, no commands, no recovery named.
- Press search (sciencedaily 11/20, nashaniva 11/27): still carrier only, no data. Nothing new from NASA.
- **Result: Part 4 unchanged.** Still: no cause, no fix, no data as of 11/28/2026.
