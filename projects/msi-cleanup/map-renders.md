# MSI disk map: video and 3D work (Mon 11/30/2026, 9:36 AM)

I only looked. Nothing was deleted, moved or changed. Free space on C: right now is 111.3 GB.

Areas covered: `C:\Users\lilli\Projects\necklace-unreal` (the Unreal news studio and film project, about 64 GB),
`AI-Shared\projects\heartbeat-tv` (2.1 GB), `AI-Shared\projects\news-show` (0.06 GB),
`Projects\heartbeat-observatory\tv` (1.6 GB).

**Short answer:** about **40 GB can go safely**. About 32 GB of that is plain files that Unreal never touches.
None of it is a finished show. Every finished news episode (the `Ep_*.mp4` files) stays, because for most older days
the MSI holds the only full-quality copy.

## The table (biggest first)

| # | Path | Size | Last changed | What it is, in plain words | Category | Evidence |
|---|---|---|---|---|---|---|
| 1 | `necklace-unreal\NewsAudio\<date>\*.wav` + `dry\`, days 9/27-11/16 | 15.0 GB | 9/27-11/16 | The voice recordings for each old show: every Vex and Joe line, plus the full show soundtrack (`episode.wav`, ~115 MB a day). They are only used to film that one day in Unreal. | CLEAN | The finished show (`Ep_<date>.mp4`, kept) already has the sound mixed in. Only `episode_render.py` and `run_rendered_news.ps1` read these, and only for **today's** date. No other tool, queue or Sapling script reads NewsAudio (searched tools, projects, the site's news tools, sapling, necklace-voices; `state/social-queue.json` has 0 mentions). The voices can be made again from `script.json` if a re-film is ever wanted. |
| 2 | `necklace-unreal\Content\NewsAudio\E<date>`, 48 days 9/27-11/16 (+ the matching `Content\Cinematics\Ep_<date>.uasset`) | 7.97 GB | 9/27-11/16 | Unreal's own copy of each old day's Joe voices plus his lip-sync animation. Unreal only needs them while it films that day. | CLEAN, with one rule | `episode_render.py` rebuilds this folder fresh every night (`replace_existing`, then deletes and remakes the animations) under that day's name only. **Rule:** Unreal must be closed, and each day's folder goes together with its `Cinematics\Ep_<date>` sequence so nothing is left pointing at missing files. Safest of all: Unreal deletes them itself at the start of a run (see note C). |
| 3 | `necklace-unreal\NewsAudio\2026-11-17` ... `2026-11-30` (everything except `.chrome`) | 6.95 GB | 11/17-11/30 | The last 14 days of ingredients. | KEEP (rolling 14 days) | This matches what the website holds (Supabase keeps 14 days; `publish_video.py` line 62). It lets a show from the last two weeks be fixed or cut again. Today's `vertical\youtube.mp4` is what `social_daily.py` uploads to YouTube. |
| 4 | `necklace-unreal\Saved\MovieRenders\Ep_2026*.mp4` (63 files, 9/27-11/30) | 5.88 GB | 11/30 4:45 AM | **The finished news shows, one per day. This is the archive.** | KEEP | See the answer to the key question below. 9/27-10/16 (18 shows, 0.7 GB): **this is the only copy anywhere.** 10/17-11/16 (31 shows, 3.73 GB): this is the only full-quality copy (YouTube has a re-packed copy, see below). 11/17-11/30 (14 shows): the website also has them. |
| 5 | `necklace-unreal\NewsAudio\<every date>\.chrome\` | 5.87 GB | newest 11/30 | A throwaway Chrome browser profile that the voice maker opens once a night to make Vex's voice. It holds browser caches and Chrome's own built-in models. | CLEAN | `render-voices.mjs` line 36 starts Chrome with `--user-data-dir=<day folder>\.chrome`, a new one every night. Nothing reads it afterwards. About 90 MB a day. |
| 6 | `necklace-unreal\NewsAudio\<date>\vertical\` (`youtube.mp4`, `vertical.mp4`, `short.mp4`), days 10/17-11/16 | 5.22 GB | 10/17-11/16 | The phone and YouTube versions of each old show. They are cut from the finished show; nothing was filmed again. | CLEAN | `make_vertical.py` makes all three from just `Ep_<date>.mp4` + `plan.json` + `script.json` (all three are kept). They were already posted. `social_daily.py` only ever reads **today's** `youtube.mp4`. |
| 7 | Drone-truck series test looks: `Content\MetaHumansSM6\Inventor_A/B/B4/C` + `Lead_W1/W2/W3`, `Content\Characters\Inventor_*.uasset` + `Lead_W*.uasset`, `Content\Inventor` | ~4.0 GB | 11/29 10:13 PM | The 3D candidate people for the new drone-truck series (field-trip PLAN.md: pick one look for each lead). | KEEP (work in progress) | Made yesterday, and nothing has been picked yet. **Plan-as-we-go:** once Jaron picks, the looks he didn't pick (~2.6 GB) become CLEAN. Delete them inside the Unreal editor. |
| 8 | `necklace-unreal\Content\NewsAudio\E20261117` ... `E20261130` | 2.48 GB | 11/17-11/30 | Unreal's copy of the last 14 days of voices and lip-sync. | KEEP (rolling 14 days) | Same window as #3. |
| 9 | `necklace-unreal\Content\LoftPeople` | 1.96 GB | 9/27 10:34 PM | The Unreal versions of the 7 people in the Homes loft (Ada, Aoi, Isaiah, Jorge, Sunita, Walter, Zuri). | NOT SURE | The finished phone models are live on the site (`homes/people/ada.glb` etc., checked live: 200). `loft_people.py` can rebuild these from MetaHuman's built-in presets. **What settles it:** does Homes ever need new poses or outfits for these 7 from Unreal? If not, delete them inside the Unreal editor, not in File Explorer. |
| 10 | `necklace-unreal\Saved\Autosaves` | 1.71 GB | 9/27 10:18 AM | Unreal's crash backup copies from the first morning of building the "Jalen" test person. | CLEAN | All 195 files are from 9/27 10:00-10:18 AM. The real assets were saved later in `Content` (Jalen 10:40 AM and after). Unreal only uses an autosave to offer a restore after a crash in that same session. |
| 11 | `Projects\heartbeat-observatory\tv` (all channels; science 520 MB is the biggest) | 1.6 GB | 11/29 9:07 AM | The finished TV episodes on the live website. | KEEP | Live product. 78 videos are in git and pushed to GitHub. 3 are **not** in git (`tv/shows/keepers-light-ep1/2/3-social-vertical.mp4`) and may be the only copy. |
| 12 | `necklace-unreal\Saved\LoftPeople` | 1.39 GB | 9/27 11:58 PM | Exported model files and textures for those same 7 loft people: the raw material Blender used to make the phone models. | CLEAN | The finished models are live: `heartbeat-observatory\homes\people\*.glb`, all 7 present, made 9/27 11:57-11:58 PM, live URL 200. `loft_people.py` (in git) can export them again. |
| 13 | `necklace-unreal\NewsAudio\<date>\walls\`, days 9/27-11/16 | 1.35 GB | 9/27-11/16 | The pictures that went on the studio's LED wall for each old show. | CLEAN | They only feed that day's Unreal filming (`NEWS_WALL_ATLAS`). The finished show already contains them. |
| 14 | News studio: `Content\MetaHumansSM6\Joe` + `Vex`, `Content\Characters\Joe/Vex.uasset`, `Content\MetaHumans\Common`, `Content\Sets`, `Content\Maps`, `Content\Cinematics` | ~1.2 GB | 11/30 4:04 AM | Joe, Vex, the newsroom set and the studio materials: **the studio itself.** | KEEP (live system, only copy) | `news_studio.py` and `episode_render.py` load these every night. **This is not in git and not backed up anywhere** (the project's git only tracks 57 scripts). |
| 15 | Necklace film cast: `Content\MetaHumansSM6\Jalen` + `Mateo`, `Content\Characters\Jalen/Mateo.uasset` | 1.06 GB | 9/28 2:33 PM | The two actors in the test shots for the Necklace film (Jaron's book). | KEEP | `shot_ep1_001.py` and `shot_ep1_003.py` load `MetaHumansSM6/Jalen` and `MetaHumansSM6/Mateo`. The film isn't finished. |
| 16 | `AI-Shared\projects\heartbeat-tv\field-trip-series\characters` | 0.82 GB | 11/29 10:14 PM | Blender and model files for the drone-truck series candidate people. | KEEP (work in progress) | Changed last night. Same rule as #7: once a look is picked, the others (and the `.blend1` backup copies, ~96 MB) can go. |
| 17 | Older Jalen copies: `Content\MetaHumans\Jalen` (327 MB) + `Content\Characters\Unpacked\Jalen` (326 MB) | 0.65 GB | 9/27 10:04-10:40 AM | Earlier tries at the same Jalen person, made before the version the film uses. | NOT SURE | The film shots load `MetaHumansSM6/Jalen`, not these. But `MetaHumans\Common` (which the news needs) sits next to them, and Unreal files can point at each other. **What settles it:** Unreal's Reference Viewer shows nothing uses these two folders. Then delete inside the editor. |
| 18 | `AI-Shared\projects\heartbeat-tv\pioneer-episode` (`voices`, `work`, `renders`, `movement`, `space`) | 0.43 GB of 0.51 | 11/15 4:39 PM | The ingredients of the Pioneer anomaly episode: voices, sound mix, scene clips, the walking test, the space scene data. | CLEAN (keep `out\`, `qa\`, `studio\`, the 2 movement-test mp4s and the text files) | Finished and live: `tv/science/science-ep11-pioneer-anomaly.mp4` is in git and the live URL is 200. The 55 MB master in `pioneer-episode\out\` is better quality than the site copy (30.9 MB, a different file), so it stays. |
| 19 | `necklace-unreal\Saved\MovieRenders\News` (235 PNGs) | 0.45 GB | 9/27 4:27 PM | Still frames from the very first studio test on day one (`studio_joe_*`, `studio_vex_*`). | CLEAN | They were turned into `joe_lipsync_test.mp4` (4:17 PM) and `vex_talk_test.mp4` (4:25 PM), which stay. The news has filmed into `Ep_<date>` folders ever since. |
| 20 | `necklace-unreal\Saved\MovieRenders\Ep01_Shot001` + `Ep01_Shot003` | 0.34 GB | 9/27 12:13 PM / 9/28 2:36 PM | Still frames of the two Necklace film test shots. | CLEAN | Both shots were made into videos: `tv/drafts/necklace-ep1-shot001.mp4` and `-shot003.mp4` on the site, plus `Ep01_Shot001.mp4` here. `shot_ep1_001/003.py` (in git) can film them again. |
| 21 | `necklace-unreal\SetSource` | 0.30 GB | 9/27 2:58 PM | The original source files for the Newsroom set, the Vex robot and the Rusty Anchor set. | KEEP | Source for the live studio. Not in git. |

**CLEAN total: about 39.7 GB.** That is #1, 2, 5, 6, 10, 12, 13, 18, 19 and 20. About 31.8 GB of it is ordinary files that need no Unreal care
(everything except #2). Freeing it would take C: from about 111 GB free to about 150 GB, well above the ~86 GB the nightly render needs at its peak.

**ASK-OWNER-SEAT: none in this area.** No Sapling (Kimi) or creature (Fable) files live here. The news script only pauses Sapling's
use of the graphics card while it films.

## The key question: is the MSI the only copy of older news shows?

**Yes, for many of them.** Here is what I checked:
- **Website / Supabase:** `news-video/index.json` lists exactly 14 shows, 11/17 to 11/30. Older files are gone: `2026-11-16.mp4`,
  `11-10`, `10-20` and `09-27` all came back 400, while `11-17` came back 200. `publish_video.py` line 62 deletes anything past 14 days, every day.
- **YouTube:** `state/social-posts.log` shows a "youtube FULL OK" line (the whole show as a normal YouTube video) for almost every day from 10/17
  on. There are **no full-show uploads** for 9/27-10/16 (YouTube posting started 10/17), and none for **10/18, 10/27, 11/1** (hit the
  upload cap twice) or **11/12**. Two more limits:
  - "OK" means Postiz accepted the upload. Nobody checked it on YouTube itself, and on 10/17 Postiz said "published" when YouTube had actually refused it.
  - The YouTube copy is the re-packed version (logo, show, end card), not the original.
- **Anywhere else:** no backup or archive copy exists (searched tools, news-show and state for archive.org, R2, Backblaze and archive scripts).
  The site keeps every episode's **script** (`/news/episodes/<date>.json`, e.g. 9/27 and 10/1 are live), but not the video.
- So `Saved\MovieRenders\Ep_*.mp4` is the **only copy** of 9/27-10/16 (18 shows) and of 10/18, 10/27, 11/1 and 11/12. It is the **only
  full-quality copy** of everything before 11/17. KEEP all 63. (No show file exists for 10/1, 10/12 or 10/13. Those days only have voice folders.)

## Notes

**A. Why this keeps happening.** Every day the news adds about **0.7 GB that stays forever**: ~0.5 GB of ingredients in `NewsAudio\<date>`, ~0.15 GB in
Unreal's `Content\NewsAudio`, and ~0.08 GB for the finished show. That is about 21 GB a month. Only the ~50-60 GB of frames was
being cleaned (by `run_rendered_news.ps1`, line 220). If the ingredients follow the rule in B, the kept part drops to ~0.08 GB a day
(~2.5 GB a month: just the finished shows).

**B. The plan-as-we-go rule (Jaron: "wouldn't it be easier to just plan as we go?" Yes.)** Built into the news script itself, so nobody has to remember it:
1. Right after the voices are done: delete that day's `.chrome` folder. It is never used again.
2. After the show is published and the extras are posted, for any `NewsAudio\<date>` folder **older than 14 days**: delete the
   `.wav` files, `dry\`, `walls\`, `vertical\` and `.chrome\`.
   - **Keep** `script.json`, `plan.json`, `manifest_*.json`, `settings.json`, `poster.jpg` and the logs. They add up to about 0.3 MB a day, and with them the phone and YouTube cuts and the ad clips can be made again from the finished show.
   - **Never** touch `Saved\MovieRenders\Ep_*.mp4`.
3. Safe time: not between 3:50 AM and about 9 AM (filming, publishing, the 7:15 and 8:45 social posts), and not while Unreal is open.

**C. The Unreal part (#2) needs Unreal's own delete.** The cleanest way is for `episode_render.py` to remove `/Game/NewsAudio/E<old date>` and
`/Game/Cinematics/Ep_<old date>` with Unreal's asset tools at the start of a run, older than 14 days only. That way Unreal keeps its own records straight.
If it is done by hand instead: Unreal closed, delete one old day first (folder + its `Cinematics\Ep_` file), and let the next
night's run prove it. The render already falls back to fast mode if anything is off.

**D. Biggest risk found (not a cleanup item):** the news studio (Joe, Vex, the newsroom set, #14 and #21) and the 18 earliest
shows exist **only on this one disk**. Nothing in `necklace-unreal` except 57 scripts is in git. If the disk failed, the studio would
have to be rebuilt from scratch. One idea: a second copy of `Content\MetaHumansSM6\Joe`, `Vex`, `Content\Sets`, `Content\Maps`, `SetSource` (~1.5 GB) and
the `Ep_*.mp4` archive (5.9 GB, growing ~2.5 GB a month) somewhere off the MSI.

**E. Smaller things (under 300 MB, for the record):**
- `heartbeat-tv\mirror-post` (289 MB, 11/12; `build\` 153 MB is ingredients, the 3 finished mp4s stay)
- `voyager-episode` (177 MB, 11/28; finished and on the site as `science-ep12-voyager-one-light-day.mp4`, so its ingredients are CLEAN-able later)
- `shorts` (151 MB), `heartbeat-tv\shows` (45 MB)
- `news-show\vertical-test` (59 MB, a 10/17 test)
- `NewsAudio\sample` (34 MB, the 9/27 voice tryouts)

`news-show` has **no dated output folders**. Each day's output lives in `necklace-unreal\NewsAudio\<date>`.

**F. What was checked, and how:**
- **On the MSI:** sizes and dates with PowerShell. Which script reads which folder, by searching the code. Pioneer site copy vs master by file hash.
- **Live:** the Supabase index and old file links. Site links for Pioneer, Voyager, `homes/people/ada.glb` and old episode scripts (all 200).
- **Not checked:** the YouTube channel itself (whether each "OK" upload is really there). Unreal's Reference Viewer for the two NOT SURE Unreal items. Whether
  Unreal opens cleanly after #2 is removed (not tried; that would be deleting).
