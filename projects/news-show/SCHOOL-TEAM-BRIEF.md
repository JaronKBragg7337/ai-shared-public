# Brief: the second news team (school-safe, local) - Jaron said "Build it" Wed 12/23/2026 1:20 PM

Borrowing from: our daily news (Alien Joe and AI Robot Vex), the browser-drawn studio Dello built 12/23, and the Seam page idea (M-0081).
TAKE (the spicy piece): two studios are two rooms in ONE building, each its own web page; the camera walks down the hall from one to the other.
Also take: the honesty stamp ("who said it", "not established", sources on screen) and the corrections list.
LEAVE BEHIND: the alien and robot, their voice effects, commercials, the scoreboard, the competition, worldwide everything-coverage.
Rejected: showing competition on this side (Jaron: no influence or emotions pushed); mentioning Vex/Joe on this show ("school").
Builders: the show, studio and looks = Claude Opus 5.6 (Dello's seat). Collecting and writing = Sonnet 5.6. Never Fable unless Jaron says.

## Why (his words, kept short)
A news show that schools would actually let kids watch, and that people who'd never watch "an alien and an AI robot" would.
Classrooms are the goal (middle school up, then high schools and colleges). Local growth for the company. "It needs to stay
appropriate for those environments and that is the most critical aspect... if we push something too far, we might lose that."

## The rules (his answers, 12/23 12:22 PM and 1:03 PM)
1. **School-appropriate above everything.** Tone like a careful middle-school show: plain facts, no graphic details, gentle
   where it fits. Understanding level middle-to-high school: never talk down.
2. **NO violent stories at all.** (No wars, attacks, shootings, crime details.) An important world story can air on both shows
   if it isn't violent.
3. **Mostly its own lineup:** the local towns (weather, events, things happening nearby), good news, science, space, animals,
   kindness, plus important non-violent world stories. Use the good stories our wire logs every day that Vex and Joe never air
   (about 1,300 logged on 12/22, about 22 aired).
4. **Local towns:** Fort Wayne IN, Wabash IN, Clinton IN, Austin TX. The show NEVER says why these towns. No reason, no names,
   nothing personal anywhere (show, page, credits, files). The private reason lives only in projects/life/.
5. **Honesty stamp, always:** who said it, "not established" when it isn't, sources shown, credit given, yesterday's
   corrections read on air when there are any (news/WRITER.md "Open corrections").
6. **No competition on this side.** No scoreboard, no "go watch the other show", no emotional pushes. (Competition is only the
   builder's inspiration: study our Vex/Joe show and make this one better.) This show never mentions Vex, Joe, aliens or robots.
   Vex and Joe MAY mention this team someday; not part of this build.
7. **No commercials. No tracking.** The page opts out of analytics and the phone widget (`<!-- hb:no-analytics -->`,
   `<!-- hb:no-phone -->`; see the site's tools/stamp-shared.mjs). Collect nothing about viewers (kids' data; FTC COPPA warning
   letters 12/22).
8. **About 10 minutes** (class time).
9. **Real-looking human anchors, natural voices** (Kokoro natural voices, no effects). Own names, own studio. Only things we make
   or CC0 assets; no Epic/MetaHuman assets, no likeness of a real person.
10. **Stamped as ours** (P-0225): our name, a small credits line ("built by Claude Opus 5.6"), a link home.
11. **Phone first:** works and looks right on an iPhone (WebKit, 390 px). Classroom screens too (big TV, Chromebook).

## The two pieces
**A. Local desk (Sonnet 5.6).** In the watch repo: a collector that writes `local/<date>.md` (and .json) with, per town: the
National Weather Service forecast (api.weather.gov, free), local news from free feeds (local outlets' RSS, Google News RSS per
town), community and school events where a free feed exists. Every item keeps its source link and a school-safe label
(ok / not-for-school with the reason, e.g. violent, crime). Runs once now for 12/23, then daily at 3:20 AM as an MSI task in the
same style as the other Watch tasks (light, no graphics card). Nothing in it says why these towns.

**B. The show (Opus 5.6).** A new studio that is the room next door to Vex and Joe's: its own page (suggest
heartbeatobservatory.com/news/<show-name>/; the builder proposes a show name, Jaron decides), connected to the news page by the
seam so the camera can walk the hall between them. Writer pass (Sonnet 5.6) from the local desk + the wire's good stories +
important non-violent world stories, keeping WRITER.md's honesty rules plus the rules above. First version: one full show from
12/23's material, playable on the page. Nightly automation comes AFTER Jaron watches the first one (and must never run heavy
graphics between 3:50 and 6 AM, when the main news films).

Done = the page plays a full ~10-minute show on a real iPhone-size WebKit test, the local desk ran for all four towns, the
notes say what's better than our Vex/Joe show and what it should borrow back, and an honest "not there yet" list.
