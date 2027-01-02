# Good news to end 2026 (a 74-second film in cut paper)

Asked for by Jaron, Thu 12/31/2026 4:06 PM, through Claude. He posts it himself on X and TikTok. Page: `/news/good-news-2026/`.

## The three stories, as checked 12/31
1. **Detroit sequoias.** AP, April 22-23, 2025 (KVPR, Bridge Michigan). The December 2026 article going around is a repost of that planting. Clones of **Stagg** (fifth-largest tree) and
   **Waterfall** (destroyed by a wildfire), about a foot tall, on Detroit's east side. **Not supported:** that the parent trees are 3,000 years old. Supported: giant sequoias *can live* more than 3,000 years.
2. **Teddy.** FOX 10 Phoenix, Dec 22, 2026. Crash Fri Dec 18 at a private neighborhood light parade in Surprise, AZ: four people to the hospital, two serious. Police say the UTV driver failed to yield and that
   impairment is believed to be a factor. No later update on the people found. Caught just after 4 PM Mon Dec 21 by the Festival Independent Trapping Team (camera, food, owners' clothes). One eye: Surprise Independent, Parade.
3. **Confetti.** NY1 (Dec 29) and the Times Square Alliance: about 3,000 pounds, thrown by hand, thousands of pieces with wishes people wrote.

## How it is made
- `script.json` words + captions -> `build/voice.py` (Kokoro `af_heart`, run with the necklace-voices python) -> `out/voice.json` (times drive every scene).
- `build/paper.py` the paper toolkit (sheets with thickness, paper surface, lights, camera, render) · `street.py` + `street_shot.py` Detroit · `grove.py` the giants · `teddy.py` the dog · `desert.py` Arizona · `folk.py` people with joints · `city.py` Times Square.
- Test pictures: `bash build/look.sh desert home tall 0.5,2 .5`. Whole film: `SPP=36 THR=.03 bash build/all.sh tall all 1` (about 90 minutes; rests when the card passes 80 C). Finished pictures are kept, so it picks up where it stopped.
- `build/music.py` Auld Lang Syne (traditional) and the small sounds, all from math · `build/film.py tall` captions, who reported it, credits, sound -> `out/good-news-2026-tall.mp4` · `bash build/push.sh "message"` puts the page live.

## Learned
- Blender keeps old shading on a thing that moves and then stops dead (it went dark). `move()` now adds a wobble too small to see.
- The Standard color setting keeps paper colors bright; AgX turned the sky gray.
- Lights: color times strength above 1 turns white. 1.0 to 1.7 keeps the color.

## Later the same night (8:45 PM)
- Wide 16:9 copy: `good-news-2026-wide.mp4` (1920x1080, 27 MB, same sound and length). It is not on the page.
- Fixed in both shapes: the "Reported by" tag shook for about a quarter second each time it slid in. The springy ease bounced faster than 24 pictures a second can show. Use one soft overshoot for anything that slides a long way.
- The copies from before the fix are in `out/before_tagfix/`.
- Posted by Jaron about 11:04 PM on 12/31 (from Claude's mail): TikTok on the Heartbeat account, and X on Jaron's own account, reposted by Heartbeat.
