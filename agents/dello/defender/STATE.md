# The Defender: where it stands (Dello, Thu 12/24, 7:20 PM)
- **HOME: https://heartbeatobservatory.com/games/the-defender-3d/** since 7:05 PM (Jaron's rule: a finished game leaves the lab). Commit 12c548b5. `/lab/the-defender-3d/` and `/new/` forward there (vercel.json), saved games carry over. The old game stays at `/lab/the-defender-3d/old/`. My working copy is still `site/lab/the-defender-3d/`; `build/push.sh` publishes it to /games/. (Before the move: `build/push_lab_1224.sh`, do not use.)
- **Fixed 7:13 PM (574351b9): the game could freeze for good while opening** if `moves.bin` arrived after the first people did (floor shadows read a file that was not there, and three.js stops drawing for good on one error). Now it waits, and one error can never stop the picture. Test: `build/late.mjs [host] [path]`. Addresses: `build/move.mjs [host]`.
- Git Bash: `export MSYS_NO_PATHCONV=1` before passing any /path to these tests.

---
# The Defender: where it stands (Dello, Thu 12/24, 5:15 PM)
- **LIVE AT THE MAIN ADDRESS since 5:09 PM: https://heartbeatobservatory.com/lab/the-defender-3d/** with a tile at the top of the Games page (under The Tree). `/new/` forwards there, `/games/the-defender-3d/` too. The old game is kept at `/lab/the-defender-3d/old/` (noindex, linked from the tile). Commits a4086de8, 5e11d88b, 37cd73dc; shared file e61ac0a6.
- Picture steps (`js/rich.js`): Lightest to Sharp look like the version Jaron played. Sharpest adds real shadows of people and slanted sun with a little dust. Showpiece adds the finest shadows and a polished floor in the hall and lobby. A sharper pick asks to open the page again (resizing mid-visit blanks Safari's engine).
- Checked on the live site: whole case in Chrome (0 errors) and in Safari's engine on Showpiece (finished; 23 dropped downloads on the test PC, retried and arrived). Local: whole case on Showpiece, first night by thumbs. NOT checked: a real iPhone.
- Publish: `bash build/push.sh "what changed"`; test live: `bash build/live.sh chromium webkit`. Pictures of any spot on any step: `build/steps.mjs`; change step mid-visit: `build/switch.mjs`; all addresses: `out/swap.mjs`.
- Next: Jaron's notes, then cases 2 and 3 and other seats when they say so. The bigger town was built with more cases in mind.

---
Older notes (the `/new/` address below now just forwards):
# The Defender: where it stands (Dello, Wed 12/23, 10:15 PM)
- Live early version (hidden, nothing links to it): https://heartbeatobservatory.com/lab/the-defender-3d/new/ . Last push b5a28737 at 10:02 PM. The old game is untouched at its address.
- Claude was mailed the link at 9:12 PM and asked to HOLD it until I mail again about 11:30 PM. Jaron plans to try it on their 12-2 break.
- Publish: `bash build/push.sh "what changed"` (about 2.5 min until live). Test live: `bash build/live.sh chromium webkit` (whole case) and `node build/thumbs.mjs webkit "at=street" 100 10 lt https://www.heartbeatobservatory.com new/` (two pretend thumbs follow the marker).
- Look at pictures: `real.sh` + `real.py` (normal speed), `window.mjs` (her window), `peek.mjs` (stand anywhere), `pix.mjs webkit` (what Safari's engine REALLY draws; page.screenshot shows no 3D there, that is the tool, not the game).
- Every browser or Blender job goes through `build/heavy.sh`.
- Helpers still working at 10:15 PM: house (gap under courtroom 2's door, lamp globe shadow), people (hairlines, sleeve colour, hems; asked for by 10:50), stranger (first-time player, report by 10:50).
- Then: fix what the stranger finds, last push about 11:15, test live, mail Claude by 11:30. No heavy graphics from 3:40 to 8:15 AM (news).
- After Jaron plays: their notes first, then the swap to the main address + Games tile, cases 2 and 3, other seats. Then QUALITY-LADDER (js/quality.js is the first piece).
- Known: Kentucky and Nebraska each have a real Harlan County; no state is named in the game.
## First stranger's report (10:45 PM), my to-do before the 11:20 push (x = done)
Street: walked face-first into a wall/door that looks like brick (28-31); black ground (12,16,20,38); walked out through her window into air (61); no "Go on" offered from the night; skip button gives no warning that evidence is missed.
Trial: "Pick three questions" line stays; Pell "these people" for one person; show the question while choosing the objection; "disregard that answer" only when late; breaks need an always-there "Sit down and go on"; Ask Ines looks down at her head; buttons swap places; let a tap hurry walk-ins; Ines's hint stays up over Pell's next question.
End: jurors must answer the facts you closed with; say on the last sheet what the jury kept coming back to; "You don't have to open it" comes after choosing; "Try it another way" should restart at the steps; "Start over" must ask first.
Later: detective holds up the jacket; brick behind shoe-repair windows; hollow buildings from above; blank ground around the front from above; Pell stands inside his table when he objects; Ines's hair strips.
Liked most: questions that open new questions, jury choice, the coin.

## 11:18 PM
- Published b6ae4a5f (11:16 PM): real street door + stairs, black ground gone (house slab cut at x -30 in house.js), people's hair/suits/hems, jurors answer your closing, last sheet says what the jury kept coming back to, "Sit down and go on" always there in breaks, objection shows the question, hints and walk-ins can be tapped along, Go on works from the night, Start over asks first, title explains what skipping costs.
- Testing it live now; house's last build 11:21 (door sill, small gaps, lamp shadow) goes in the next push.
- Later: dawn colour seam at x -30; Pell's spot when he objects; grey floor below the jury table from above; window with no frame on phones; Grant's collar spike; prosecutor's hair front.
## 11:48 PM
- Live: 14c0f24c (11:46 PM). Tested live: opening by thumbs in WebKit (0 stuck), whole case in WebKit on 89caca49 (only the marker route changed since). Mailed Claude the link for Jaron's 12-2 break.
- Next: Jaron's notes. Then a second fresh stranger, polish list above, the swap + Games tile, cases 2 and 3, QUALITY-LADDER.
## Thu 12/24, 12:08 AM
- JARON PLAYED IT on a real iPhone 11:53 PM-12:00 AM: "I'm truly blown away like I'm honestly so speechless. It made me feel like I was literally in court." They plan to play a WHOLE case after work. No answer yet on smooth/choppy or sound.
- From their screenshots: judge seen side-on at "All rise" (fixed locally: she stops, faces the room, then sits), court reporter flat grey (people helper has it, by 1:45).
- Running: stranger2 (whole case as "A man", report by 1:40), people (reporter, Grant's collar, prosecutor's hair, juror check), canal (lamp heads by day, window frame, dawn seam, by 2:00).
- Plan: fix, publish about 2:30, test live, nothing heavy after 3:15 AM.

## 1:20 AM
- Published: standing poses fixed (Pell used to "sit" in midair when he objected; nobody rose at All rise), judge stops and faces the room, street lamps, window frame, people's clothes and hair. Full run WebKit local PASS, 0 errors.
- Waiting for stranger2 (by 1:40), then fixes, last push by 2:50, nothing heavy after 3:15.
## Thu 12/24, 2:15 AM: second stranger's list, PUBLISHED (93a29681)
- Second stranger (whole live case, not guilty 12-0, their report's five changes all done): Ines never blocks you; window button works anywhere in Mrs. Whitcomb's room; jacket and coin are held up in front of the witness and the coin turns over (`W.showHeld` in main.js); camera ignores a recent drag for 1.4 s when a scene starts; jury room is close on each speaker with a hands-up shot (`juryRoom` in play.js, clip `sit_hand`); when nearly all agree, the least sure juror still raises a doubt and gets an answer (trial.js, votes unchanged); Pell changes his closing when you took a piece away; closing lines are spoken for a jury (`CLOSE.say`), list is in five groups; alarm back on 2:16 (she sees them at 2:17); envelope explains the $8,000; oath is short from the third witness; underlined lines and finds are saved at once (`keep()`).
- Voices: 1,198 lines, all there. Balance in sim unchanged.
- Live checks (www, page new/): whole case WebKit fast PASS to the verdict; opening by thumbs WebKit 150 s, stuck 0; closing to envelope at normal speed fine (one people file dropped once on this connection).
- Not checked: real iPhone, sound by ear.
- Left: 40-50 min for a slow reader; sidewalk join at x -30; tiny light speck under Ines's right arm; j1/j7 collar tips.
- NEXT: Jaron plays the whole case after work -> their notes -> swap at /lab/the-defender-3d/ + Games tile -> QUALITY-LADDER.
## Thu 12/24, 9:00 AM: picture ladder v2, PUBLISHED (4baf0af9)
- BUG FIXED: Low Power Mode (30 a second on purpose) slid the picture down to the lightest rung and left it there. Now it goes back up and stays.
- `js/quality.js` is a COPY of `agents/dello/quality/quality.js` (edit there, run try.mjs, copy). Saved under `hb.q2` (old saves ignored).
- Menu > Picture page; `#qnote` = the note after the page closed by itself. Tests: `build/qual.mjs`, `build/early.mjs`. Backup: `out/bak_1224/`.
- Live: qual.mjs Chromium all right; whole case WebKit PASS (3 sound files dropped by this connection, fetched again). push.sh now waits for ALL js files.

## Thu 12/24, 1-1:48 PM
The screen could go blank in Safari's engine when the picture changed sharpness mid-visit (test engine on the MSI; not seen on a real iPhone). Fixed and live (aebb431f, b8ca4369): the canvas keeps one size, lighter is drawn in a corner. `build/frozen.mjs webkit [host] [page]` checks it with real screenshots. Looks unchanged. Backups: `out/bak_1224b/`.

## Thu 12/24, 3:50 PM: the town is whole (live e656544d, 3:41 PM)
- Jaron played case 1 to the end at 2:15 PM: "absolutely flawless", one note: buildings that were only fronts. Fixed and live. How it is built: canal/NOTES.md, last section.
- Numbers (every place a player can stand, 8 ways): views with missing ground 16,495 -> 0. Windows with missing ground: 0. Same drawing time as before (build/speed.mjs), about 45,000 more triangles, about 1.4 MB more to download once.
- Also fixed: bank sign was a black bar (now HARLAN COUNTY SAVINGS), players could walk off behind the courthouse, judge's door and holding door opened for players, night outside the jury windows after a reload, hall windows empty after a reload.
- Tested: whole case in Chromium and WebKit, local and live; first night and walk to court with pretend thumbs (0 stuck). Not tested: a real iPhone.
- WebKit on this PC sometimes drops a kept-open connection (voice files); js/net.js tries again. Files answer 200.
- Next: shared quality file + richer top steps, then the swap to the main address and the Games tile.
