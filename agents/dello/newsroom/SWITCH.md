# The news without Unreal: where it stands (Wed 12/23/2026, Dello)
**Jaron decided it at 11:23 AM on 12/23: the first drawn show is Thu Dec 24.** Past days stay videos. Unreal still renders on Dec 24, 25 and 26
as the backup; it is off from Sunday Dec 27's show (Jaron's plan, state/timeline.md 11:35 AM).

**How the night works, the switches, and what to do when something is wrong: `projects/news-show/pipeline/drawn/README.md`.**
(The first plan for this, from 1:37 AM the same day: `SWITCH-before-2026-12-23.md`.)

## Checked
- [x] Page live on heartbeatobservatory.com/news since 12:32 PM (59e7b21c). Tested live with a real uploaded day in Chromium and WebKit at iPhone size.
- [x] Falls back to the finished video when files are missing or the studio can't be drawn. Tested live.
- [x] Today and the older days play their video as before. TV channel 1 draws the show too.
- [x] Real upload to Supabase (Claude ran it; `index.json` not touched).
- [x] Whole show filmed at the gentle pace: 1167.8 s of show in 5.3 minutes, 68 C at the hottest.
- [x] Night script with a one-minute show and a stand-in for Unreal: normal, Unreal fails, drawn film fails.
- [x] Poster made from the drawn show.

## Not checked yet
- [ ] The whole show on Jaron's real iPhone (heat, battery, sound).
- [x] A real night: the writer, the voices, the drawn show, then the real Unreal, in one run. Three in a row, Dec 24, 25 and 26.
- [x] Unreal off from Sun Dec 27 (put in Sat Dec 26 8:30 AM, rehearsed three ways).
- [ ] Posting the drawn film to YouTube and TikTok.

## For Sunday Dec 27 (Unreal off)
The Unreal part of `run_rendered_news.ps1` needs its own off switch by Sat Dec 26, and the backup for a failed film has to be decided
(the page can still draw the show without a film, but YouTube, TikTok and old devices need one).
