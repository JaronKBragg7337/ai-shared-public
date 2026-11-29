# Codex fact check: Science, "One Light-Day Home" (Voyager 1)

Run 2026-11-28 ~6:20 PM ET by Claude Code (Opus 5.5) with: codex exec -s read-only --skip-git-repo-check -C <this folder> "$(cat factcheck-prompt.txt)" (web search on). Checked script.json against RESEARCH.md (copied here from outlines/voyager/) and NASA/JPL pages, plus the 6 hard rules. Raw output below, then what was applied.

The main fixes are in **s12**: remove the suggested location of the 2026 fault and the October connection discussion. Several present-tense status claims also need to be tied to NASA’s latest report. No files were edited.

All existing `say` fields match their corresponding `text` in meaning. If a line with a `say` field changes, update both.

- **s01, UNSURE:** “Since November 14, 2026, Voyager 1 has not sent its data home” presents the status through the broadcast date as confirmed. NASA’s November 19 release establishes what had been received **as of that report**; no later public update found does not prove the status on November 28. **Fix:** “On November 19, 2026, NASA reported that it had received no science or engineering data from Voyager 1 since November 14, 2026.” Update `say` to match. [NASA release](https://www.nasa.gov/news-release/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/); [NASA November Voyager archive](https://science.nasa.gov/blogs/voyager/2026/11/).

- **s02, OK:** Fictional staging and jokes only. **Fix:** None.

- **s03, UNSURE:** Voyager 2’s launch date and dish size are supported, but the cited NASA release does not establish its broad current health. **Fix:** “Quick note so nobody mixes them up. Voyager 1 has a twin, Voyager 2. It launched first, on August 20, 1977. Tonight’s data issue concerns Voyager 1.” Update `say` to match. [NASA Voyager facts](https://science.nasa.gov/mission/voyager/fact-sheet/); [NASA release](https://www.nasa.gov/news-release/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/).

- **s04, OK:** The flybys, 2012 crossing and roughly fourteen years outside the heliosphere are supported. **Fix:** None. [NASA Voyager 1 mission page](https://science.nasa.gov/mission/voyager/voyager-1/).

- **s05, WRONG:** The spoken lines are supported, but the board calls all 35 recorded sounds “natural sounds”; NASA describes sounds of life on Earth, including laughter. **Fix:** See the board replacement below. [NASA Voyager 1 mission page](https://science.nasa.gov/mission/voyager/voyager-1/).

- **s06, UNSURE:** The milestone, confirmation and comparison are supported. “No data is coming down right now” extends NASA’s last reported status to November 28 without a current NASA confirmation. **Fix:** “NASA confirmed it the next day, November 19, 2026, when that signal arrived. They used its plain radio tone and the math of its path; NASA reported that it was not receiving science or engineering data.” Update `say` to match. [NASA release](https://www.nasa.gov/news-release/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/).

- **s07, UNSURE:** The travel times are supported, but “it says good morning back on Wednesday” can imply that Voyager can currently return a data reply. **Fix:** “A reply, if sent, would take about another day to come back.” Then: “So a reply to Monday’s good morning could arrive around Wednesday.” The 22-watt figure comes from a **2013** NASA description; its current value was not separately confirmed. [NASA release](https://www.nasa.gov/news-release/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/); [JPL transmitter description](https://www.jpl.nasa.gov/images/pia17047-voyager-signal-spotted-by-earth-radio-telescopes/).

- **s08, OK:** The repeating pattern, unsuccessful restart and memory readout are clearly assigned to the 2023–2024 story. **Fix:** None. [NASA, December 2023](https://science.nasa.gov/blogs/voyager/2023/12/12/engineers-working-to-resolve-issue-with-voyager-1-computer-2/); [NASA, March 2024](https://science.nasa.gov/blogs/voyager/2024/03/13/nasa-engineers-make-progress-toward-understanding-voyager-1-issue-2/).

- **s09, UNSURE:** The spoken repair account is supported, but two board dates need more precise wording. NASA’s May and June reports also disagree on the date the science-data command was sent. **Fix:** See the board replacements below. [JPL, April 2024](https://www.jpl.nasa.gov/news/nasas-voyager-1-resumes-sending-engineering-updates-to-earth/); [NASA, May 2024](https://science.nasa.gov/blogs/voyager/2024/05/22/voyager-1-resumes-sending-science-data-from-two-instruments/); [NASA, June 2024](https://science.nasa.gov/blogs/voyager/2024/06/13/voyager-1-returning-science-data-from-all-four-instruments/).

- **s10, OK:** The old problem and the new story are separated by year. **Fix:** None. [NASA’s 2024 repair report](https://science.nasa.gov/blogs/voyager/2024/06/13/voyager-1-returning-science-data-from-all-four-instruments/); [NASA’s 2026 update](https://science.nasa.gov/blogs/voyager/2026/11/18/voyager-1-engineers-analyze-data-issue-ready-to-confirm-light-day/).

- **s11, OK:** The two attempted contacts, return of the signal and attribution are supported. **Fix:** None for the spoken lines; the board quotation needs an ellipsis, below. [NASA October 2026 update](https://science.nasa.gov/blogs/voyager/2026/10/29/nasas-voyager-1-conserves-power-resolves-brief-communications-pause/).

- **s12, WRONG:** “The trouble is likely in the computer” suggests a possible source for the November fault. NASA did suggest that location, and the approved plan permits saying it, but the producer’s stricter rule here says not to hint at a cause or rule anything in. “October’s quiet days” also omits the year; discussing a possible connection conflicts with the plan’s instruction to leave links unspoken, even though it does **not** claim a connection exists. “Every test” overstates the round-trip delay, and the November 28 data status is not established by a NASA report from that date. **Fix:** Replace the computer line with “NASA is investigating the data loss. It has not announced a cause.” Delete the October-connection sentence. Replace the test line with “A command takes about a day to get there, and a reply takes about a day to come back. NASA says diagnosing the issue may take weeks or longer.” Replace the final status line with “On November 19, 2026, NASA reported that it had received no science or engineering data since November 14, 2026. NASA has not announced a cause or a fix.” Update `say` to match. [NASA November 18 update](https://science.nasa.gov/blogs/voyager/2026/11/18/voyager-1-engineers-analyze-data-issue-ready-to-confirm-light-day/); [NASA November 19 release](https://www.nasa.gov/news-release/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/).

- **s13, UNSURE:** NASA last identified the magnetometer and plasma-wave instrument as operating, but the November data loss prevents confirming their present condition from engineering data. **Fix:** “The two instruments NASA last reported operating are the magnetometer, which measures magnetic fields, and the plasma wave instrument. On November 19, 2026, NASA reported that it was not receiving their data.” The power-saving forecast is NASA’s expectation, not a guarantee. [NASA instrument status](https://science.nasa.gov/mission/voyager/interstellar-science/); [NASA release](https://www.nasa.gov/news-release/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/).

- **s14, OK:** NASA expects communication to end eventually, while the spacecraft continues its journey. **Fix:** None. [NASA release](https://www.nasa.gov/news-release/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/).

- **s15, UNSURE:** The distance and farthest-object claims are supported, but the present-tense data status needs the same qualification as s01. **Fix:** “On November 19, 2026, NASA reported that it had received no science or engineering data since November 14, 2026. NASA has not announced a cause or a fix.” Update `say` to match. [NASA release](https://www.nasa.gov/news-release/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/).

## Board lines

- **s01, UNSURE — “No data from it since November 14, 2026”:** This reads as a confirmed current status. **Fix:** “On November 19, 2026, NASA reported no science or engineering data received since November 14, 2026.” [NASA release](https://www.nasa.gov/news-release/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/).

- **s03, UNSURE — “Voyager 2 is healthy and not part of tonight’s problem”:** The cited release does not establish broad current health. **Fix:** “The November 2026 data issue concerns Voyager 1.” [NASA release](https://www.nasa.gov/news-release/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/).

- **s05, WRONG — “35 natural sounds, 115 images”:** NASA describes 35 sounds of life on Earth. **Fix:** “35 sounds of life on Earth, 115 images.” [NASA mission page](https://science.nasa.gov/mission/voyager/voyager-1/).

- **s09, UNSURE — “April 18, 2024: code moved around the bad chip”:** April 18 was when the team **sent** the engineering-data code; confirmation arrived April 20. **Fix:** “April 18, 2024: engineers sent relocated engineering-data code.” [JPL](https://www.jpl.nasa.gov/news/nasas-voyager-1-resumes-sending-engineering-updates-to-earth/).

- **s09, UNSURE — “May 19, 2024: two instruments back”:** NASA’s May report says the command was sent May 17; its June report says May 19. Neither resolves the precise board date cleanly. **Fix:** “By May 22, 2024: two instruments returning science data.” [NASA May report](https://science.nasa.gov/blogs/voyager/2024/05/22/voyager-1-resumes-sending-science-data-from-two-instruments/); [NASA June report](https://science.nasa.gov/blogs/voyager/2024/06/13/voyager-1-returning-science-data-from-all-four-instruments/).

- **s11, UNSURE — Badaruddin quotation:** The board closes the quotation with a period where NASA’s sentence continues. **Fix:** “This is the first time we’ve seen the spacecraft do something like this …” — Kareem Badaruddin, mission manager. [NASA](https://science.nasa.gov/blogs/voyager/2026/10/29/nasas-voyager-1-conserves-power-resolves-brief-communications-pause/).

- **s12, WRONG — “NASA: the trouble is likely in the computer that gathers the data”:** It suggests a possible fault location under the producer’s strict no-cause rule. **Fix:** “NASA is investigating; no cause has been announced.” [NASA](https://science.nasa.gov/blogs/voyager/2026/11/18/voyager-1-engineers-analyze-data-issue-ready-to-confirm-light-day/).

- **s12, UNSURE — “Cause: not known (as of November 28, 2026)”:** The public reporting supports that NASA had not **announced** a cause; it does not establish everything NASA knew internally on November 28. **Fix:** “As of November 28, 2026: NASA has announced no cause.” [NASA November archive](https://science.nasa.gov/blogs/voyager/2026/11/).

- **s13, UNSURE — “Turned off to save power: cosmic ray (Feb 25, 2025), LECP (Apr 17, 2026)”:** NASA’s April article says commands were sent April 17 and would take roughly a day to arrive, although its caption also describes the shutdown as April 17. **Fix:** “Cosmic ray off: February 25, 2025; LECP shutdown commanded: April 17, 2026.” [NASA April report](https://science.nasa.gov/blogs/voyager/2026/04/17/nasa-shuts-off-instrument-on-voyager-1-to-keep-spacecraft-operating/).

- **s13, UNSURE — “Still on: magnetometer and plasma wave”:** Their current state cannot be confirmed from the missing engineering data. **Fix:** “Last reported operating: magnetometer and plasma wave.” [NASA instrument status](https://science.nasa.gov/mission/voyager/interstellar-science/).

- **s15, UNSURE — “No data since November 14, 2026; the cause is not known yet”:** The current data status needs attribution and a reporting date. **Fix:** “November 19, 2026: NASA reported no science or engineering data received since November 14, 2026; no cause announced.” [NASA release](https://www.nasa.gov/news-release/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/).

- **s15, UNSURE — “NASA is still working on it (as of November 28, 2026)”:** The cited November 19 release establishes that engineers were analyzing it then, not their activity on November 28. **Fix:** “November 19, 2026: NASA reported that engineers were analyzing the issue.” [NASA release](https://www.nasa.gov/news-release/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/).

## Rule check

1. **FAIL — s12:** The spoken line and board suggest a possible fault location. NASA’s own hypothesis is less restrictive than the producer’s rule.
2. **FAIL — s12:** “October’s quiet days” omits 2026. Delete the sentence under the approved plan.
3. **FAIL — s03, s01, s06, s12, s13, s15:** Voyager 2’s broad current health and several current-status assertions are not established by the cited NASA reports. The s09 and s13 boards also need the date qualifications above.
4. **PASS — s01, s06, s15:** Voyager’s distance is called a light-day. The light-year references are clearly comparisons, not claims that Voyager is a light-year away.
5. **PASS — s08:** The repeating pattern appears only in the clearly labeled 2023 story, separated from the 2026 account.
6. **PASS, with a plan violation — s12:** The script says NASA is checking for a connection; it does **not** claim one exists. The approved plan is stricter and says to leave the connection discussion out.

**Next thing:** Before recording, apply the s12 replacements first, then update each affected `say` field to match its caption.

## Applied (Claude Code, Opus, 11/28)

Result of pass 1: 2 WRONG scenes (s05, s12), 9 UNSURE, 4 OK; rules 4, 5 PASS; rules 1, 2, 3 FAIL (all in s12 plus status wording); rule 6 PASS with a plan note. Every item was fixed in make_script.py (the script source) and script.json rebuilt:

- s12 fault location WRONG (rule 1): FIXED. Removed "NASA says the trouble is likely in the computer that gathers and packs up the data" and the "where is not why" line, and the board line too. NASA did say this on 11/18/2026 and the plan allowed it, but Jaron's rule is stricter ("never say or hint why"), and after the 2023 data-computer story it would read as a hint. Kept: the tone means it is still pointed at Earth and its radio works (what still WORKS, not why it stopped).
- s12 October link (rules 2, 6): FIXED. Removed the "checking whether October's quiet days and this one are connected" sentence (it also had no year).
- s12 "every test" round trip: FIXED. Now "Each command takes about a day to get there, and any answer takes about a day to come back."
- Current-status wording (s01, s06, s12, s13, s15; rule 3): FIXED. Now said as what NASA has reported: "NASA says it has had no data from Voyager 1 since November 14, 2026"; "As of November 28, 2026, NASA has not announced a cause or a fix, or reported any data coming back." (Our 11/28 re-check found no NASA post after 11/18-19; RESEARCH.md has the note.)
- s03 Voyager 2 "healthy" UNSURE: FIXED. Dropped "and it is healthy"; board now "The November 2026 data problem is Voyager 1 only".
- s05 "35 natural sounds" WRONG: FIXED. Board now "35 sounds of Earth, 115 images".
- s07 good-morning joke implied a reply is coming now: FIXED. "So say good morning on Monday, and the earliest answer comes back on Wednesday." 22 W now "main radio ... about twenty-two watts" (2013 NASA figure, said as "about").
- s09 board dates: FIXED. "April 18, 2024: moved code sent up, around the bad chip"; "May 2024: two instruments back" (NASA's May and June 2024 posts disagree, 5/17 vs 5/19).
- s11 quote: FIXED. Board quote ends with "..." because NASA's sentence goes on.
- s13 instruments: FIXED. "NASA's last report lists two still on"; board "Last reported on"; LECP "shutdown sent Apr 17, 2026"; "NASA expects that to keep both instruments running until at least summer 2027."
- s15: FIXED as for s01; board "As of November 28, 2026: no cause or fix announced".

## Pass 2 (Codex, same command with factcheck-prompt-2.txt, 11/28 ~6:45 PM ET)

**No: most fixes were applied, but a few remain incomplete.**

- **s01, s15 — text, `say`, and boards:** “NASA says no data since November 14” still reads as the status on November 28. Date the report to **November 19, 2026**, and specify *science and engineering data*. The [NASA release](https://www.nasa.gov/news-release/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/) establishes the status as of that report.
- **s13 — text and shot note:** “Right now, their data isn’t reaching us” still asserts a current status. Attribute it to the November 19 report.
- **s12 board; s15 text and `say`:** “NASA is working on it” implies confirmed activity on November 28. The cited release reports engineers were analyzing it on November 19.
- **s07 — text and board:** The Monday–Wednesday line still assumes an answer arrives; make it conditional. The 22-watt figure remains presented as current, although the cited [JPL description](https://www.jpl.nasa.gov/images/pia17047-voyager-signal-spotted-by-earth-radio-telescopes/) is from 2013; “about” does not establish its 2026 value.

**Six rules**

1. **PASS — s12:** No cause or hint of a cause for the November 2026 data loss.
2. **PASS — all scenes:** Audience-facing dates include the year.
3. **FAIL — s01, s07, s12, s13, s15:** The claims above extend beyond what the cited NASA reports establish.
4. **PASS — s01, s06, s15:** The milestone is a light-day; light-years are clearly a comparison.
5. **PASS — s08:** The ones-and-zeros pattern is confined to the 2023 account.
6. **PASS — s11–s12:** No October–November 2026 connection is stated or discussed.

**New issue:** In **s12**, “nobody knows yet” claims knowledge of what everyone, including NASA, knows. Say “NASA has not announced a cause.” NASA’s [November 18 report](https://science.nasa.gov/blogs/voyager/2026/11/18/voyager-1-engineers-analyze-data-issue-ready-to-confirm-light-day/) says engineers were investigating. I found no other clearly new factual error.

No files were edited.

**Next thing:** Before recording, date the s01 and s15 status statements to NASA’s November 19 report.

## Applied after pass 2 (Claude Code, Opus, 11/28)

- Rules 1, 2, 4, 5, 6: PASS in pass 2. Rule 3 (status claims) tightened as below.
- s01 / s15 status: FIXED. Dated to the report: "On November 19, 2026, NASA said it had received no science or engineering data from Voyager 1 since November 14, 2026." Boards: "Nov 19, 2026: NASA reports no data since Nov 14, 2026". s01 "what nobody knows yet" -> "what it does not know yet".
- s13: FIXED. "But NASA's latest report, on November 19, 2026, says no science data is reaching Earth." Shot note changed to match.
- s12 board / s15 "NASA is working on it": FIXED. Board "Nov 18, 2026: NASA says it may take weeks or longer"; s15 "Engineers were working on it, one day out and one day back."
- s07: FIXED. "the earliest an answer could come back is Wednesday"; "NASA says its main radio sends with about twenty-two watts"; board "(NASA, 2013)".
- s12 "nobody knows yet" NEW: FIXED. "Why the data stopped, NASA has not said."
- Kept on purpose: s12 last line "As of November 28, 2026, NASA has not announced a cause or a fix, or reported any data coming back." (true from our own 11/28 check of the NASA blog and JPL news; Codex did not flag it in pass 2).
- The six changed lines were re-voiced (00_05_vex, 06_01_vex, 06_04_joe, 11_02_joe, 12_02_joe, 14_01_vex); timeline.json and dialogue.wav rebuilt.
