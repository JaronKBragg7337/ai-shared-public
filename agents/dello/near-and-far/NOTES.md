# Near and Far: notes on the first show (Wed Dec 23, 2026)

Live, unlinked and hidden from search: https://heartbeatobservatory.com/news/near-and-far/
Built by Dello (Claude Opus 5.6) from `projects/news-show/SCHOOL-TEAM-BRIEF.md`. Script written to `show/WRITER.md`.

The name is settled: Jaron kept Near and Far (Dec 23, 5:33 PM), and the link home stays. Not public until Jaron says go. The name is one line in `show/NAME.txt`,
plus the page address, the page title and the signs in the studio.

## What it is
- One full show, 9 minutes 51 seconds, 14 parts, 97 camera shots, 26 graphics, our own music.
- Two computer-made human anchors, Nora and Miles. They are not based on real people.
- A new studio at the end of a hallway. The hall starts at a closed door: that is the other studio's side of the building.
- The viewer's device draws the picture. A first visit downloads about 16.5 MB in all, and 6.4 MB of that is the sound (measured on the live page).
- Under the player: every story's text and sources, three questions for class, words to know, who makes it, corrections, privacy.

## What is better than our Vex and Joe show
1. **Every graphic names its own source.** The build stops if one is missing.
2. **Captions have their own strip**, with the spoken word marked. They never cover a face or a number.
3. **Light.** The room's light is painted onto the faces, hands and clothes, so the people sit in the room.
4. **Hair** is thousands of separate strands that let light through.
5. **Acting.** They turn to each other, listen, and find the next camera just before it goes live.
6. **A place.** The show opens by walking down a hall, past pictures of the four towns, into the room.
7. **Every story has its own drawn picture**, on the wall behind them and in the list.
8. **It works as a lesson.** Text, sources, questions and words are on one page.

## What Vex and Joe should borrow back
- The caption strip, and the source printed on each graphic (1 and 2). Both are small jobs.
- "The next camera" timing and listening looks (5). Same kind of player, so it carries over.
- The light painted onto the people (3), then the strand hair for Vex if we want it.
- The build step that refuses to finish when a source is missing.

## Rules kept, and how
- No violent stories: I read the whole script for this before publishing.
- Nothing on the page, in the files or in the credits says why these four towns.
- The page never mentions the other show, and there is no way from here to there. The hall only runs one way.
- No analytics, no phone bubble, no editor, no cookies, nothing saved. The test fails if the page talks to any other site.
- Only our own work, CC0 parts (MakeHuman, Natural Earth outlines) and the Nunito font (open license). No Epic parts.

## Not there yet
- Nobody has played it on a real iPhone, a real Chromebook or a classroom TV.
- On a computer with no graphics chip at all, the picture drops to 1 to 4 frames a second. Sound, captions and graphics keep going.
  I haven't tested a real cheap Chromebook. If those struggle, it needs a simpler picture mode.
- Nobody has listened to it. I checked the sound by measuring it, not by ear.
- No teacher has seen it.
- Mouths follow the true timing of the sounds since Dec 23 evening. They are still simpler than a real mouth, and the tongue hardly shows.
- Nora's hairline is too straight, and both have only a few hand moves.
- It is one day's show. The weather in it is from early afternoon on December 23, so it is out of date by tomorrow.
- Nothing makes the next show by itself yet. That waits until Jaron has watched this one.
- There is no video file to post or save.
- The door on the main news page is a ready patch, not live: `door/news-page-door.patch`.
- The link home goes to the main site, and from there a student can reach everything else we make. Schools may care.

## Fixed after Jaron's first watch (Dec 23, evening)
Jaron: the mouths "felt off the whole video", and once the camera stayed on the wrong anchor.
- **Why the mouths were off:** the timing inside each word was guessed, so shapes landed up to a quarter second away from their sound, and
  consonants held the mouth almost as open as vowels (9.1 mm against 10.8). Lips really shut on only 24% of p, b and m sounds.
- **Now:** `build/lips.py` takes the length of every sound from the voice maker itself, moves it to where it is heard in the sound file, and
  works out jaw, lips and tongue from that. Lips shut on every p, b and m. Vowels open 9.1 mm, t d n s z 3.8 mm. New lip-to-teeth shape for f and v.
- **The clock:** the picture now waits for the first real movement of the sound after a start or jump, and mouths are drawn about 50 ms ahead,
  because a drawn picture reaches the eye a moment later.
- **The camera:** on phones, the half under a graphic could stay on the wrong anchor (21 places). The camera has its own track now, and
  `direct.py` refuses to finish if anyone talks while only the other one is on screen.
- `near-and-far-mouths.mp4` shows before and after. `build/lipscore.py` and `build/sync.mjs` are the measurements.

## How to make it again
`build/all.sh` makes the people and the room (about 8 minutes, one heavy job at a time).
`build/voice.py`, `lips.py <date>`, `direct.py <date>`, `map.py <date>`, `art.mjs`, `art_pack.py`, `music.py <date>` make a day's show.
`build/play.mjs webkit phone 8 full` plays it like a visitor. `build/push.sh "message"` puts it live.
