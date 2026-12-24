# Joe's mouth (Wed 12/23/2026)
Jaron's OK 6:16 PM through Claude, after the Near and Far before/after clip: "holy crap that's so accurate it's awesome!" On since 6:44 PM; first real night Thu Dec 24.

- **On / off:** `python agents/dello/joe-mouth/switch.py on | off | state`. Off = the next show uses the older guessed mouth. Refuses 3:40 to 8:15 AM.
- **What changed:** `pipeline/drawn/day.py` + new `mouth.py` (commit 5fffcf20), site `news/drawn/` player.js, room.js, people.js (8117b4ff). The page code sleeps unless a day's file has `mouth` in it.
- **Fallbacks:** builder fails -> the file comes out exactly as before (tested). Mouth data broken -> the page uses the older mouth (tested). Drawn show fails -> Unreal's video, as before (not touched).
- **Measured on the 12/23 show, 51 lines:** lips shut on p b m 7% -> 100% of 356. t d n s z gap 9.3 -> 4.7 mm. Picture clock 0 ms from the sound (WebKit), 0 ms (Chromium; first second up to 60 ms).
- **Rehearsal** (Windows scheduler, 6:26 to 6:39 PM): show ready 11.5 min after the plan, card 62 C and 24.6 W at most.
- **Live after the switch:** news page in WebKit and Chromium at 390 wide, TV channel, film step using the live files. Not checked: a real iPhone, a person listening, a real night.
- Joe's times match the finished voice within a few ms on 49 of 51 lines; the other two are lined up again by `mouth.py`.
- `build/` = measuring tools; `joe-mouth-before-and-now.mp4` = the clip. `build/mk.py` and `mkday.py` made `night/` once; `mkday.py` stops now that the new day.py is installed.
