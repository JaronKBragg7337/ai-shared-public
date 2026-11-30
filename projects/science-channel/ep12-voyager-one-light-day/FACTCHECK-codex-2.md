# Science 8.12 - Codex fact check of the lines changed by the cross-check (read-only, Sun 11/29/2026)

Prompt: factcheck-prompt-2.txt (changed lines: changed-lines.txt). Raw: codex-factcheck-2.out. (A first run hung waiting on stdin and was killed; re-run with stdin closed.)

- **n02.screen — OK.** NASA confirms that the twin spacecraft launched on August 20 and September 5, 1977. [NASA spacecraft page](https://science.nasa.gov/mission/voyager/spacecraft/)

- **n04.text — OK.** NASA confirms the record’s material, size and listed contents. [NASA Voyager 1 page](https://science.nasa.gov/mission/voyager/voyager-1/)

- **n04.screen — OK.** The four number cards match NASA’s description. [NASA Voyager 1 page](https://science.nasa.gov/mission/voyager/voyager-1/)

- **n08.text — OK.** NASA confirms the 2023 data loss, command reception, repeating pattern and unsuccessful attempt to restart the flight data system. [JPL repair update](https://www.jpl.nasa.gov/news/nasas-voyager-1-resumes-sending-engineering-updates-to-earth/); [NASA December 2023 update](https://science.nasa.gov/blogs/voyager/2023/12/12/engineers-working-to-resolve-issue-with-voyager-1-computer-2/)

- **n11.text — UNSURE.** NASA confirms the thruster swap and revival, but describes the misplaced heater switch as a suspicion and does not explicitly confirm that it returned to its original position. [NASA 2024 update](https://www.jpl.nasa.gov/news/voyager-1-team-accomplishes-tricky-thruster-swap/); [NASA 2025 update](https://science.nasa.gov/blogs/voyager/2025/05/14/nasas-voyager-1-revives-backup-thrusters-before-command-pause/)  
  **Speech fix:** “In twenty twenty-five, they brought back roll thrusters that had been considered dead since two thousand four, by sending commands that brought their heaters back to life.”

- **n15.text — OK.** NASA supports the dated carrier-and-data account and the possible weeks-long investigation; my search also found no newer status update, though a search cannot prove none exists anywhere. [NASA November 18 update](https://science.nasa.gov/blogs/voyager/2026/11/18/voyager-1-engineers-analyze-data-issue-ready-to-confirm-light-day/); [NASA November 19 release](https://www.nasa.gov/news-release/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/)

- **n15.screen — OK.** The dated cards match NASA’s reports and do not suggest a cause. [NASA November 18 update](https://science.nasa.gov/blogs/voyager/2026/11/18/voyager-1-engineers-analyze-data-issue-ready-to-confirm-light-day/); [NASA November 19 release](https://www.nasa.gov/news-release/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/)

- **n15.source — UNSURE.** The NASA Voyager archive lists November 18 as its latest blog entry, but I could not verify a complete search of the JavaScript-dependent JPL news listing. [NASA Voyager archive](https://science.nasa.gov/blogs/voyager/); [JPL news](https://www.jpl.nasa.gov/news/)  
  **Speech fix:** “We checked NASA’s Voyager updates on November twenty-ninth, twenty twenty-six, and found no newer status update.”

- **n16.text — OK.** NASA supports the light-day and speed, and JPL has said engineering data could continue after the last science instrument is turned off; that was an older forecast, not a guarantee. [NASA milestone release](https://www.nasa.gov/news-release/nasas-voyager-1-makes-history-reaching-one-light-day-from-earth/); [JPL’s 2013 assessment](https://www.jpl.nasa.gov/news/how-do-we-know-when-voyager-reaches-interstellar-space/)

The **hard rules pass** for the new lines: every stated date includes its year; no cause is proposed for the 2026 data loss; the repeating pattern is confined to 2023; and Voyager 1’s distance is called a light-day. In the full script, Voyager 2 is named once in narration; source-credit titles also reference both spacecraft by number, which matters if those credits are shown verbatim.

**Verdict: Two lines need tighter support; next thing: replace the n11 thruster sentence and narrow the n15 source-check claim.**

## Applied (Claude Code, 11/29/2026 8:20 AM)
- n11 UNSURE -> FIXED: now "In twenty twenty-five, they brought back roll thrusters that had been out of use since two thousand four, by getting power back to their heaters." (NASA 5/14/2025: the heaters had lost power in 2004; power to them was restored.) Board card matches. n11 re-voiced; later shots re-timed.
- n15.source UNSURE -> FIXED: "Checked NASA's Voyager blog and NASA news releases on Nov 29, 2026: no newer status update found." (spoken line already said "we found no newer NASA status update").
- Note kept: NASA source titles on screen ('Where are Voyager 1 and 2 now') name Voyager 2 inside a quoted page title; spoken narration names Voyager 2 once.
- Not re-run a third time: both fixes take Codex's own narrower wording or NASA's.
