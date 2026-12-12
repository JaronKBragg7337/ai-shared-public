# Review of deephaven-trailer-v1.mp4 (stranger on X, sound off)
Checked from frames: every 0.25 s for 0-3 s, every 0.5 s after (in review-frames/), plus ffprobe and volume checks. Not watched moving.

## Required arc (in order) - all six steps are present and in order
1. Small base at start: 0-2.6 s, one room, 3 people. OK.
2. Visibly growing: 3-11.4 s (Day 1 -> 6 -> 12 -> 19). OK, but see problem 3 (the + menu).
3. Raid as tower defense above ground: 11.4-15.6 s, three lanes. OK.
4. Line failing / gate breaks: 15.6-18 s, gate bar 137 -> 89, "Gate breached!" at about 18 s. OK, but weak (problem 5).
5. Bunker attacked inside: 18-23 s, ladder fight, "Falling back to level 02/03/04". OK.
6. Big packed base only at the END: first seen at 24.3 s (Day 38). Not shown earlier. OK. But the reveal under-delivers (problem 2).
No step is missing or out of order. The top problems are about impact, not order.

## Ranked problems
1. **Hook (0-2.6 s) is weak.** The first frame is a sunset sky, a UFO and a base that is tiny and cut off at the left edge. Nothing moves except a slow pull-back, and the caption box covers the lower-middle. A scroller sees a calm pixel landscape. Fix: open on action (UFO beam hitting, alien on the ladder, or the "Gate breached" flash for 0.5 s) then cut to Day 1, or start with the caption at the top and zoom so the whole 1-room base is centered and larger. Keep a clear movement in the first second.
2. **The payoff reveal is muddy (24.3-30.3 s).** The pan down is a fast time-lapse of dense floors: the text on rooms is unreadable and the floating "+3 Food/Water" numbers are clutter. The final pull-back shows the base as thin stripes filling the top 60% with a big empty dark band below, so it reads as "a lot of lines", not "a huge packed base". Fix: end the pull-back with the whole base centered and filling the frame; slow the pan (it is over in a blink); hold the final wide shot about 1.5 s with no popup; add a side-by-side beat of Day 1 vs Day 38 if room.
3. **Full-screen menus kill momentum.** 3.0-4.0 s: the Build list covers the whole game with small text. 23-24.3 s: the Kei crew card covers the whole screen, and the caption sits on top of it. Both are the "menu" look a stranger scrolls past. Fix: cut straight from the tap to the new room; drop the crew card or show it as a small corner card (as the notes say, about 1 s is already tight).
4. **Slow stretch, 3.5-7.5 s.** Day 1 to Day 6 is rooms appearing with little change; two near-identical frames in a row at 7-8 s (Day 6 merge, same view for 1.5 s). The merge "+25%" badge is tiny. Fix: trim 1.5-2 s, zoom into the merge, cut earlier to Day 12.
5. **The raid failing is hard to read (15.6-18 s).** Aliens and defenders are tiny sprites; at phone size you cannot tell who is losing. The gate count 137 stays high while the caption already says "Too many. The line breaks." (about 16.5 s), so words and picture disagree for a second. Fix: delay the caption until the gate bar visibly drops, or crop in 1.5x on a lane where defenders fall; add a red screen flash when the gate breaks.
6. **Repetitive, 11.4-15.6 s and 18-23 s.** Each is about 4-5 s of nearly the same view (lanes; then the same ladder fight with the sentence "Now fight floor by floor" unchanged for 4 s). Fix: trim each by about 1 s, or change the caption mid-way ("Level 04...").
7. **Story / why play.** The sequence (build down, grow, raid, fall back, rebuild bigger) is clear. What is missing is the genre label: nothing says "survival base builder" or what the player does beyond tapping. Fix: one short line on the end card, e.g. "Build. Defend. Survive.", or a caption at the Day 19 baby beat. "Made with GPT-6.3 Astra" is fine but small.
8. **End card link (30.3-33.3 s).** Readable, cyan on dark, big enough. But the URL touches both left and right edges (about 0 margin at 1080 px), so a phone crop, X's rounded corners or the player's controls could clip the "h" or "n". It also sits over a still-moving base with floating numbers behind it (dimmed, acceptable). Fix: shrink the URL font about 12% so it has 40+ px margin each side; keep it up for the full 3 s (it is already 3 s; okay).
9. **Small stuff.**
   - The game's own top bar (DAY / wave / convoy chips) and the bottom nav show nearly the whole video; they add clutter and the bottom nav sits where X puts its own controls. Keep captions in the 15%-85% band (the notes say captions already respect this; the bottom row of the game itself does not, but that is not fixable except by cropping).
   - "Day 12" shows 4x speed and "Day 38" 4x; fine.
   - Day 19 base (6 floors, packed halls) already looks fairly dense, which slightly steals from the final reveal. Fix: the final base needs a clear size jump (more floors visible, more width).

## Black / blur / cut-off check
- No black frames found (ffmpeg blackdetect: none). No blur seen; pixel art is crisp.
- Cut-off: the left edge of the base in the first frames; room labels clipped on the far left and right edges throughout (that is the game's own scroll, harmless).
- No popups over the key moments except the two menus in problem 3.

## Audio
- Length: video 33.300 s, audio 33.297 s. Match.
- Level: mean -16.6 dB, max -0.6 dB overall (loud but the Abs Peak count is 1; no real clipping). The music is at about -34 dB for the first second (fade-in), so it is nearly silent as the hook plays; with sound on, the start feels quiet. Fix: start the music at full level on the first beat or cut the fade-in to 0.2 s.
- Ending: it fades out over the last second (-14 dB at 31 s, -25 dB at 32.5 s). Not abrupt. No silence gaps (silencedetect: none).
- Music is an older Beat Lab beat; it has no hits synced to the gate breach (18 s) or the reveal (24 s). Fix: cut the video to land the breach and reveal on beat drops, or add one boom sound at 18 s.

## Top three fixes for v2, in order
1. Move a bit of action to the first second.
2. Rebuild the reveal: slower pan, a clean wide shot filling the frame, no empty band.
3. Remove the two full-screen menus and trim the slow/repeat stretches (about 4 s saved) so the raid and reveal get more time.
