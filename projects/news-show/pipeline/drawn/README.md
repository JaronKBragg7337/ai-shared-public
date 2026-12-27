# The drawn news show (from Thu Dec 24, 2026)

The news page draws the studio, AI Robot Vex and Alien Joe on the visitor's own device. It gets the voices, the wall
pictures and a timing file for the day (about 11 MB with the sound on) instead of a video. Decided by Jaron 12/23/2026 11:23 AM; built by Dello.
Past days are not converted.

## What happens each morning (`../run_rendered_news.ps1`)
1. Episode, voices and plan: exactly as before.
2. `day.py` makes the day folder: `day.json`, `voices.m4a`, `walls/NN.webp`. About 1 minute. `mouth.py` (used by it) makes Joe's mouth
   from the true time of every sound he says; `day.json` carries it as `mouth`, and still has the older guessed `lips` as the way back.
3. `film.mjs` films the drawn show as a plain video (same shape as Unreal's: 1920x1080, 24 a second, no words). About 6 minutes,
   slowed down on purpose, then it checks its own film (length, sound, black or frozen pictures).
4. Poster, the short phone cut, then `publish_video.py ... --drawn <day folder>`. **The show is live here, about 12-15 minutes after the plan.**
5. **From Sun Dec 27: no Unreal.** The film is also copied to `Ep_<date>.mp4`, the name the off-PC backup and the clean-up look for.
   (Dec 24, 25 and 26 Unreal still rendered as the backup; all three nights were fine.)
6. The long phone cut and the YouTube file, from the drawn film. Then the log says PUBLISHED, usually about 4:30 AM.

If step 2-4 fails, the log says why and all of it is tried once more. Only if that fails too does Unreal make the video, like before (about an hour more).
Rehearsed Sat Dec 26 on a one-minute day: works / fails then recovers / fails for good. If only the film failed, the page still draws the show
and Unreal's video is the way back. Everything made here is in `NewsAudio/<date>/drawn/`, with a log for each step.

## What the page does
`news-video/index.json` has `"drawn": "<address of the day folder>/"` for a drawn day. No `drawn` = the video plays.
Also the video: a device that can't draw, missing files, or a studio that fails three times. The studio itself is `/news/drawn/` on the site.

## When something is wrong
| | |
|---|---|
| The drawn show looks bad, go back to the video now | `python publish_video.py --undraw 2026-12-24` |
| Use Unreal's video for the day | the line above, then `python publish_video.py <date> <Ep_date.mp4> <NewsAudio/date>/drawn/poster.jpg <NewsAudio/date>/plan.json` |
| Only make the drawn show (voices and plan exist) | `powershell -File run_rendered_news.ps1 -Date <date> -DrawnOnly` |
| Joe's mouth looks wrong | `python agents/dello/joe-mouth/switch.py off` (the next show uses the older guessed mouth). For a show already up: `day.py <NewsAudio/date> <new folder> --old-mouth` with the voices Python, then `python publish_video.py --drawn-only <new folder>` |
| Unreal every night again, as the backup | make an empty file `projects/news-show/UNREAL-ON` |
| Old night, no drawn show at all | make an empty file `projects/news-show/DRAWN-OFF` |
| See what publishing would do | add `--dry` |

The word PUBLISHED comes only when the whole night is over: `tools/prep_watch.py` waits for it before it uses the graphics card.

## The MSI and power
The MSI lost power on Mon 12/21 (during the Unreal render) and Wed 12/23 11:41 AM (during a flat-out test of `film.mjs` beside other jobs).
No error code either time; the cause is not proven. So `film.mjs` is held to 90 pictures a second and the night rests between heavy steps.
Don't run anything else heavy beside them.

Off-PC backup: the drawn film is in it from Dec 27, as `Ep_<date>.mp4`. For Dec 24-26 the backup holds Unreal's video under that name, not the drawn film.
Day folders on Supabase (about 11 MB a day) are not removed when a day rolls off the list; that waits until Jaron's hold on clean-ups ends.

## Joe's mouth (12/23/2026, Jaron's OK 6:16 PM after the Near and Far clip)
Before: the timing inside each word was guessed; his lips shut on 7% of p, b and m sounds. Now: the voice maker's own time for each
sound, moved to where it is heard in the finished voice; lips shut on all of them (measured on the 12/23 show, 356 sounds).
The last line of `drawn/day.log` says how it went. If making it fails, the show goes on with the older mouth and that line says FAILED and why.
Vex has no lips; his mouth light follows how loud he is, as before. Workshop and tests: `agents/dello/joe-mouth/`.
