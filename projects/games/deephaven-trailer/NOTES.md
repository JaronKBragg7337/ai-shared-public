# Deephaven ad, version 1 (made 12/11/2026, night)

**File:** `deephaven-trailer-v1.mp4` - upright 1080x1920, 30 frames a second, 33.3 seconds, with music.
**Contact sheet:** `contact-v1.jpg` (one picture every half second, 12 per row = 6 seconds per row).
Nothing was posted. The live game and the website were not touched.

## What each beat shows (in order, Jaron's arc from 10:09 PM)

| Time | Beat | What is on screen | Save used |
|---|---|---|---|
| 0-2.6 s | Hook, Day 1 | Starts close on the UFO and the sunset, pulls back to one room and three people. Words: "Aliens came. So we built down." | fresh game (1 room, 3 people) |
| 2.6-5.4 s | Growing: tap + | A finger taps the gold +, picks Water plant, then taps Dig. Real taps, real results. | same game, played live |
| 5.4-7.4 s | Day 6: merge | Finger taps Merge on two farms; the +25% badge and the game's own "Grow beds x2 +25% food" note show. Pip the robot is on the floor. | 3 floors, 8 people, 1 robot |
| 7.4-9.5 s | Day 12: robots + scout | Rain, three robots hauling with "+3 Alloy" numbers floating up, and a scout comes home: "Kit returned with 26 alloy - Arc tower blueprint". | 4 floors, 15 people, 3 robots |
| 9.5-11.4 s | Day 19: baby | Six floors, merged halls; the game's "A baby! Lumi will grow up in the shelter." | "mid" save: 6 floors, 22 people |
| 11.4-15.6 s | RAID 1: tower defense | Three lanes, gold crown on the next boss lane, two arc towers at the back, crew with pulse carbines, robots in front, gold shots crossing lanes. Finger taps Start wave. | mid save, wave 16 |
| 15.6-18 s | RAID 2: the line fails | Defenders drop one by one, aliens reach the gate. "Too many. The line breaks." | same fight, 4x speed |
| 18-23 s | RAID 3: bunker attacked | The game's "Gate breached! Defend the shelter.", then the side view: aliens on the ladder, armed crew firing, "Falling back to level 02 / 03 / 04". | same fight, carried inside |
| 23-24.3 s | One crew card | Kei, level 3, Sharpshooter, Pulse carbine. "Everyone has a name and a job." | mid save |
| 24.3-30.3 s | PAYOFF, Day 38 | Pan down the packed floors, then pull all the way back: 12 floors, 96 rooms, merged halls on every floor, 80/131 people, wave 21, six robots. "We rebuilt. Bigger." then "80 survivors. Every floor packed." | "big" save, built to match Jaron's own base |
| 30.3-33.3 s | End card | DEEPHAVEN / Free. Plays on your phone. / heartbeatobservatory.com/games/deephaven / Made with GPT-6.3 Astra | over the big base |

The big base is never seen before 24 seconds. The size is the reveal.

## Answer to "are the other details important to show?" (Explore, Workshop, robots, crew cards)
Yes, but as things happening in the world, not as menus. In the ad: robots carry supplies and their numbers float up; the scout
returns with a blueprint (Explore); the arc towers and carbines made in the Workshop are standing and firing in the raid; and one
crew card flashes for about a second. The only menu on screen longer than that is the build list after tapping + (under a second).

## What is honest and what is staged
- Everything on screen is the real game drawing itself. The bases are **seeded saves** (built by script, not played for 38 days).
- The words in pill boxes and the "DAY n" tag are added by the recording; the smaller notes ("Gate breached!", "A baby!", "+25% food") are the game's own.
- The raid is one real fight run at the game's own speed setting (2.5x, then 4x; the game offers up to 4x). The gate was held up for
  about two seconds so the breach lands on its cue; the fight would have breached on its own a moment later anyway.
- The convoy drive is not in this cut (no room). The "How to play" box and zoom buttons are hidden so the picture is clear.

## Music
A Beat Lab beat from our own studio (tools/site-reel/out/merge-beat.wav, saved 10/24), from its 8 second mark, faded in and out.
Tonight's fresh grab did not work: the studio's Save button now opens a "which format" sheet and `grab-beat.mjs` waits forever.
The grabber needs a small fix (tap the WAV choice); I tried once, it still timed out, so I put the file back as it was.

## How it was made (to redo or change it)
- Shot list builder: `tools/site-reel/shots/deephaven-trailer.build.mjs` (plain steps, top to bottom) + helpers in
  `shots/deephaven-trailer.lib.js` (seed a base from a few letters, move the camera, show a caption). It writes `shots/deephaven-trailer.json`.
- The game is recorded from a clean local copy of the live file so no site buttons show and no visit is counted:
  put the game's index.html in a `www` folder, run `node shots/deephaven-serve.mjs` beside it (port 8847), then
  `node shots/deephaven-trailer.build.mjs && node reel.mjs shots/deephaven-trailer.json`. Stop the server by its own PID (server.pid).
- **Found and fixed in the recorder:** the page clock kept running while each picture was taken, so the game played 2-7 times too fast
  and camera moves were over in a blink. New switch `"freeze": true` in a shot list makes the clock move only when a frame is saved
  (README updated). Old shot lists behave as before.
- `tools/site-reel/contact.sh video.mp4 prefix` makes the half-second contact sheets.

## What I checked, and what I did not
- Checked by eye: three drafts on contact sheets, then the 30 fps cut's sheet (no black frames, no popups, captions clear of the top 10% and bottom 15%).
- Checked by file: 1080x1920, 30 fps, 33.3 s, sound track present, 37.6 MB.
- **Not checked:** nobody has watched it moving or listened to it. Grok is good at spotting flaws in video; worth one pass before posting.

## What I would improve in version 2
1. Hook: the first half second is a close shot of the sky; a UFO beam sweep or a quick alien flash might grab harder.
2. The build list after tapping + is small text for about a second; could cut straight from the tap to the new room.
3. Breach: the fighters are small; a closer zoom on the ladder fight would hit harder (the game locks zoom during a raid, so it needs a crop in editing).
4. A 2 second convoy/rover clip and a fresh beat made for this ad (after the grabber fix).
5. A shorter 15-20 second cut for TikTok, and the file could be squeezed to about 15 MB with no visible loss.
