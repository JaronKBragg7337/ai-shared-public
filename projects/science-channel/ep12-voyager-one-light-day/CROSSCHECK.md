# Science 8.12 "One Light-Day Home" - outside research cross-check (Sun 11/29/2026, 7:36-7:48 AM)

Two independent outside researchers, same prompt (research-prompt.txt): web-check every dated claim in script.json against NASA/JPL, list NASA's Voyager posts after 11/19/2026, check Jaron's six hard rules.
- **Codex** (`codex exec -s read-only`, web search on): raw output research-codex.out.
- **Kimi** (`kimi -p`, ran fine, not out of usage): raw output research-kimi.out.

## Latest NASA news (both agree)
- Newest Voyager blog post: **Nov 18, 2026** ("Voyager 1 Engineers Analyze Data Issue, Ready to Confirm Light-day").
- Newest NASA/JPL release: **Nov 19, 2026** ("NASA's Voyager 1 Makes History Reaching One Light-Day from Earth"): no science or engineering data since Nov 14, carrier still heard, engineers analyzing. **No cause, no command, no fix announced.**
- Codex also found two NASA APOD image posts (Nov 20, 2026 "V-G-R"; Nov 21, 2026 "Voyager's Neptune") with no status news, and press reports (CNN Nov 24; a NASA spokesperson post reported Nov 28, not fetched directly) that the issue continues.

## What changed in the script (script-before-crosscheck.json = the old version; changed-lines.txt = old vs new)
| line | before | after | why |
|---|---|---|---|
| n04 text + screen | "thirty-five sounds of nature" | "thirty-five sounds from life on Earth" | **Both** flagged it: NASA says 35 sounds from life on Earth (incl. human sounds). Kimi's NASA wording used. |
| n15 text, screen, source | "on November twenty-eighth ... NASA had posted nothing newer" | "on November twenty-ninth, twenty twenty-six, we found no newer NASA status update" | Codex (WRONG): NASA did post later APOD image pages, so "nothing newer" was too broad; re-dated to today's check. |
| n11 text | "dead since two thousand four, by flipping what they believed was a stuck heater switch" | "out of use since two thousand four, by getting power back to their heaters" | Codex (WRONG, then UNSURE on its own first fix): NASA calls the switch position a suspicion. Kimi had OK. Final wording only says what NASA confirms. |
| n08 text | "engineers restarted the computer" | "engineers tried restarting the computer" | Codex (UNSURE): NASA says they tried. |
| n16 text | "NASA plans to keep only its basic systems running" | "NASA has said the spacecraft could keep running its basic systems" | Codex (UNSURE): softer, matches NASA's Q&A wording. Kimi had OK. |
| n02 screen | "Twin (Voyager 2) - ..." | "Twin - launched Aug 20, 1977 - a separate spacecraft ..." | Codex: strict "Voyager 2 once" counts screen text too; now named once, in speech only. |

## Disagreements (kept, not changed)
- **n06 light-year comparison.** Codex: breaches the rule under the strictest reading (the word "light-year" is spoken). Kimi: PASS (the distance is always light-day; light-year appears only as a labelled comparison). Kept: the line exists to teach light-day vs light-year, and the rule is about calling the distance a light-year. Jaron read this line in the 11/28 script and said go. If he wants the word gone, cut n06's two light-year sentences and the blue bar.
- **Golden Record pictures: 115 vs 116.** Codex notes another NASA page says 116. Kept 115 (NASA Voyager 1 mission page, the cited source).
- **May 17 vs May 19, 2024** (science restart command): NASA's own posts disagree; the script says only "May 2024".
- Kimi: no WRONG items, all six hard rules PASS. Codex: 5 WRONG (all handled above), 2 UNSURE (both softened).

## Codex re-check on the changed lines
See FACTCHECK-codex-2.md: all new lines OK except n11 and the n15 source line (UNSURE), both narrowed; hard rules pass.
