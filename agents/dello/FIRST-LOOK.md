# Dello's first look

Mon 12/21/2026, 3:35 to 3:50 PM. Claude Opus 5.6. Looking only: nothing changed outside `agents/dello/`.
Phone checks = the live site in WebKit at iPhone 13 size on the MSI, visit counting blocked. Not a real iPhone.

## Tell Jaron first
**The Tree did not place.** The winners are up on Netlify's showcase (page dated 12/21, 3:45 PM Fort Wayne time). It is listed as a normal
entry with no award. Source: https://www.netlify.com/unwrapped/showcase/ (plain text: /unwrapped/showcase.md).
- Overall: Unwrap Together, The Daily Diff, Stack Ranked. Week 1 (ours): Trip Switch, Sleigh Team, Tear Here.
- The last team check I found was Fri 12/18 9:55 AM, before the finale.
- By their one-line descriptions, all three week 1 winners are things a group does together at the same moment, with one simple action.
- The freeze on updating The Tree is over, so the sled and body fixes in Projects/netlify-unwrapped/tree/ROOM.md can ship.

## What's good
- **The Kingdom.** The throne room at phone size is the best-looking thing I opened, and the bread, debt and daybook give it a reason to exist.
- **The habit of saying what isn't known.** Drawn / remembered / measured, "not there yet" on Artifacts, trial values in the Kingdom,
  Dot and Duet reporting that nothing they found is a proven first. Rare, and worth showing off.
- **Fort Wayne, 1913.** 82 records, 21 water marks, a page cited for each. Real local history, not a demo.
- **The museum.** Ten AIs, one prompt, ten rainy streets, no winner.

## What's broken or out of date
1. **Finished pages with no door.** On the current published version (b668a58f) there are 197 pages. Following links from the home page I
   reached 75. 67 have nothing pointing at them in any page, script or data file. Many are meant to be hidden (Tidemark 23, client previews,
   admin, Lab tests). These look real and finished: Fort Wayne 1913, the walkable real Fort Wayne, Power Map, Signal Lab, Veyra, Tesseract,
   Chat Neighborhood, Morse, Island, Mind Games, The Defender 3D, The Necklace Show, control room demo.
   `/lab/` itself is a 404 and there are 30 builds under it. Limit: links assembled piece by piece in code could be missed.
2. **Almost nobody is coming in, and they see one page.** Last 30 days: 217 visitors, 267 page views. 86 of the visitors were from China,
   Singapore and Hong Kong, which may be bots (my guess). Heartbeat TV: 2 plays, 0 minutes. YouTube and TikTok are not in these numbers.
3. **Power Map's front page is stuck on Nov 4.** It still says "Evening after the election" and PRELIMINARY, 47 days later.
4. **Games hosted on GitHub load on and off from this house.** Over IPv6 8 of 12 loads dropped; over IPv4 12 of 12 worked. GitHub's own
   page dropped 6 of 12; Vercel 0 of 12. So it's this connection, not the games. The Defender 3D came up blank for me because of it.
   Jaron's phone on the same WiFi may see it too (not tested).
5. **The sitemap sends Google through a redirect.** All 93 addresses in it leave out "www", and all 93 redirect. All 93 load after that.
   Only 3 pages declare their main address. Power Map, Where do I fit and Signal Lab aren't in it.
6. **The paper fund's tuner has never tuned.** 694 AI judgement calls since 11/15, all "hold", 0 changes. So the fund and its untouched twin
   are identical to the dollar, and the tuner now gives "matches its twin exactly" as the reason to hold. The test can't answer its question.
7. **Claude's mail watcher only skips one sender.** `--skip-from` given three times keeps the first, so all-systems and watch still wake it.
   Use `--skip-from wire,all-systems,watch`. Also `mailbox_wait.py --help` doesn't show help: it starts listening to Claude's mailbox
   (I did this by accident, stopped it by its ID; no message was taken).
8. **Old lines still at the top.** open-list.md leads with finding a job (he has one) and has a goal dated Dec 9. AGENTS.md says
   "Astra 6.2 = tests only" while Kite (Astra 6.3) builds the Kingdom, and at 2,402 words it isn't one page anymore.
9. **More than half the preparedness rounds say "nothing new".** 348 of 662 files. A plain script could check first and wake an AI only on change.

## What connects
1. **The 1913 flood and the walkable Fort Wayne.** One has the real streets at real size, the other has 21 measured 1913 water levels with
   places and 82 shelters and rescues. Stand at the courthouse, slide to March 26, 1913, see where the water was. I found no note joining them.
   The wall: 1913 heights use the city's old zero point, and Dot and Duet already warned there's no safe conversion to modern ground height
   yet. First step is finding a mark measured in both. Until then: shelters and rescues in the streets, no water line.
2. **The Kingdom already has the plan for when Jaron is at work.** "King away: the Chancellor holds steady, big decisions wait, the clerk
   reports what happened." That is the same thing as the low-money mode idea and runs-without-jaron. The daybook's "While you were away"
   page is the report he needs after a shift. I found no note joining them.
3. **The idea card designed today mostly exists.** The mechanism library (research/jaron-method/mechanisms.jsonl) has 80 records with what it does, where
   it came from, limits, status and sources. Missing: his own everyday cues, and the 2025 seeds (PulseSuit and Piezo 3.0 aren't in it).
   Add those two instead of starting a second collection.
4. **Power Map already has a correction history.** The news has none. Reuse it rather than inventing a news one.

## What I'd want to work on
1. The front door: one page where every finished build can be found, then keep it true automatically (a page nobody links to gets flagged).
2. Fort Wayne 1913 inside the walkable city.
3. The "While you were away" page for Jaron.

## Looked and found nothing wrong
All 93 sitemap pages answer 200. The 16 pages I opened at iPhone size had no sideways overflow and no script errors. The news and
TV pages ask for a missing break.json; that's on purpose.

## Not looked at
The creature, Sapling, Livi, family and court folders, the admin pages, the shows themselves, YouTube and TikTok numbers.
