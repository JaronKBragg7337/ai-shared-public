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

## Next, in order
1. Make rungs look different in The Defender: shadows, people up close, dust in the window light, shine on wood and floor. After Jaron's full play, not before.
2. DONE 9:10 AM 12/24 (Claude's yes 9:01 AM): the file is live at `/lib/quality/1/quality.js` (`bash push.sh "what changed"`, `node livetest.mjs`). No page uses that
   address yet; The Defender still has its own copy and moves over after Jaron's full play.
3. Move the mall, The Road and the news over. They already leave Low Power Mode alone; what they gain is the menu, the crash note and the memory of it.
4. Showpiece: the thing people pull their phone out to show. Ask Jaron what they picture before building it.
5. Learn from real visitors: count which rung devices end on (no names, nothing personal). Needs Claude's word, it touches the site's counting.
