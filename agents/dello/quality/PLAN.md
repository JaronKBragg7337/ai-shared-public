# The quality ladder (backlog QUALITY-LADDER)
Jaron, Wed 12/23 7:47 PM: "maybe something that doesn't base it off my phone or my kids but something that can go by per device
and even options to choose other settings. If it crashes it tells them to lower something?" They said they have more to add.

## Where it stands (Thu 12/24, 9 AM)
- `quality.js` = the shared piece. One file, no other files needed. `node try.mjs` = pretend devices (Low Power Mode, old, middling, hot,
  120 a second, slow main chip, loading hitches, closed by itself). All right.
- Live in The Defender only. Menu > Picture. A note appears if the page closed by itself last time, or your own choice runs slow.
- Only sharpness moves so far. A rung does not yet look *richer*, only sharper.

## How it decides
1. It never asks what phone it is. It counts pictures a second, leaving out the slowest fifth (loading hitches).
2. Too slow: one step down, look again. No help after two steps: the picture was never the reason (Low Power Mode holds 30 on purpose), so put it back.
3. Steady at the top speed for 12 s: try one step up. Not smooth there: back down, and don't try again for 3 days. If it ran fine there before, it is
   only hot: try again after a few minutes.
4. The page writes "I'm open" every 5 s and wipes it when it closes normally. Still there next time = the phone closed it. Start one step lower and say so.
5. Your own choice always wins. It asks once if that runs slow, and never changes it for you.

## What the checking turned up
- WebGPU runs in Safari 26, Chrome on Windows, Mac and Android 12+, and Firefox on Windows and newer Macs (web.dev). Our own October test ran on a real iPhone.
- **Our finished pages can't just switch to the newer engine.** They have 65 spots of custom drawing code (Defender 15, mall 45, Road 5) and three's
  WebGPU build has no `onBeforeCompile` at all. The site also uses three r170; the newer build on the MSI is r180.
- So for existing pages the top rung adds things to the picture we have. Cloth and dust can also be worked out on the chip with WebGL2, which older phones have
  too (my reasoning, not measured yet). WebGPU makes sense for new pages built for it from the start.
- A page can't ask Safari how much memory is left, and Safari can close a page without any warning (WebKit bug 300782). That is why rule 4 exists.
- The graphics-chip timer reads too high in Chrome, so it is only trusted when it says "idle".

## The blank screen (found Thu 12/24, 1 PM)
- In Safari's engine on the MSI, the 3D picture vanished for good after the canvas changed size mid-visit. The Defender and Near and Far both did that when they
  went softer. My earlier tests copied the canvas, not the screen, so they missed it. Rule now: test with real screenshots (`defender/build/frozen.mjs`).
- Fix, live in both: the canvas keeps the size it opened with (`steady()` + `still: true`). Nothing I tried brings a blank screen back (`defender/build/revive.mjs`).
- Not known: whether a real iPhone does it too. Turning the phone sideways, or picking a sharper picture than the page opened with, still resizes.
- Safe already: the mall and The Road (12/22), the daily news (it builds a fresh canvas).

## Next, in order
1. Make rungs look different in The Defender: shadows, people up close, dust in the window light, shine on wood and floor. After Jaron's full play, not before.
2. DONE 9:10 AM 12/24 (Claude's yes 9:01 AM): the file is live at `/lib/quality/1/quality.js` (`bash push.sh "what changed"`, `node livetest.mjs`). No page uses that
   address yet; The Defender still has its own copy and moves over after Jaron's full play.
3. The Road is on the shared file since 12/24 1:45 PM: Menu > Picture, crash note, shadows and sharpness, and its sky light is made again if the phone wipes the
   graphics (`the-road/build/qual.mjs`). The mall is done too (12/24 7:04 PM). Next: the news.
4. Showpiece: the thing people pull their phone out to show. Ask Jaron what they picture before building it.
5. Learn from real visitors: count which rung devices end on (no names, nothing personal). Needs Claude's word, it touches the site's counting.

## Thu 12/24, 5:15 PM
- Item 1 is DONE and live: The Defender runs on the shared file with its own richer steps (`defender/site/lab/the-defender-3d/js/rich.js`).
- Shared file changed (e61ac0a6): picking a step sharper than the page opened with changes everything but the sharpness at once, then a note offers to open the page again. The Road was retested on it, local and live, both fine.
- Mall: live 12/24 7:04 PM (`the-mall/build/qual.mjs webkit|chromium [host] menu|steps|notes|half`). Next page: the news.
