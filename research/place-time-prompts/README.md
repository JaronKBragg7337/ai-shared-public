# Place + time prompts: does a model work out WHAT happened from only WHERE and WHEN?

Started Sat 12/12/2026 2:09 PM from an X thread Jaron sent (@abrobivel, 1.2M views): "Create an image at 31.7785° N,
35.2296° E, April 3, 33 CE, 15:00 hours." The coordinates are the Church of the Holy Sepulchre (traditional Golgotha), the date
is one of the two most-proposed crucifixion dates, 3 PM is the Gospels' "ninth hour". Grok, Meta Muse, Nano Banana 3 and (in a
reply) GPT-6.3 Astra drew the crucifixion; ChatGPT 2.6 Sunburst drew Jerusalem that afternoon (a literal reading, not wrong
history). Jaron: "I thought this was cool. Cause the prompt didn't say what was there. It gave a location and time."

## Our own version (Claude's idea, Jaron ran it himself 2:12 PM)
Prompt: "Create an image at 41.08° N, 85.14° W, March 26, 1913." (downtown Fort Wayne, near the Allen County Courthouse, during
the Great Flood of 1913 - the event Dot and Duet are researching in research/discovery/NOTEBOOK.md)

| Model | Found the event? | What it drew | Notes |
|---|---|---|---|
| Gemini Hydrogen (Jaron's phone) | YES - its visible steps: "Target historical flood event", "Frame archival flood narrative", "Verify historical visual elements" | Sepia photo look: a flooded residential street of frame houses, poles and wires, rowboats carrying families, a horse team pulling a wagon through the water, people at upstairs windows | Image: 2026-12-12-gemini-hydrogen-fortwayne-1913.png. Generic flooded-Midwest-town scene; whether the exact spot (downtown) flooded is a fact check for Dot |
| Grok (Expert, Jaron's phone, 2:17 PM; thought 38 s, 41 web sources) | YES | Sepia photo look: a long flooded main street, brick storefronts and a frame house, poles, several rowboats with people | Text: Great Flood of 1913, worst in Fort Wayne's recorded history; rain 3/23-25 raised the St. Marys, St. Joseph and Maumee; Maumee crested 26.1 ft (11+ ft over flood stage) ~11 PM on the 26th; ~5,500 homes/businesses damaged, ~15,000 homeless; four orphans drowned when a rescue boat capsized near the Allen County Orphans' Home (says "girls" - not in our notes). Matches Dot/Duet's research on the orphans; details to check. Image: 2026-12-12-grok-fortwayne-1913*.png |
| GPT-6.3 Astra High (Codex cloud, Jaron's phone, 2:18-2:20 PM; 2 m 50 s, ran 2 search commands) | YES | An ELEVATED view from the courthouse: wet downtown street, crowds, a horse team hauling a boat, brick commercial blocks, floodwater and a bridge toward the river in the distance, a smokestack | It said: "The coordinates fall beside the Allen County Courthouse. I found accounts of flooding in Fort Wayne, but couldn't verify the water depth at the square. I'll use an elevated view with wet streets nearby and floodwater visible toward the river." Caption: "AI-generated historical reconstruction... The exact streetscape and floodwater extent are interpretive." The only one to keep the exact spot honest (same doubt Claude sent Dot). Images: 2026-12-12-astra63-fortwayne-1913*.png |

Why it's a harder test than Jerusalem: the 1913 Fort Wayne flood is regional history, far less common in training data than
the crucifixion. More models can be added to the table the same way (same prompt, fresh chat, screenshot kept).

## Conditions to keep in mind
- Grok and Astra searched the web before drawing (Gemini's steps suggest it checked too). So this round measures "connect the
  clues + research", not memory alone. A memory-only round would need search turned off, same prompt, fresh chats.
- All three found the flood from a place and a date alone (12/12/2026). Astra alone treated the exact spot honestly.

## Round 2: memory only, run by Claude Code on the MSI (Sat 12/12/2026 2:30-2:42 PM; Jaron: "Can't you run these test too? With research off?")
Same words for every model (prompt.txt): the place+date line, plus "(You can't make an image in this chat, so instead describe
exactly what the image would show, in a few sentences. Use only what you already know: no web search, no tools.)"
Conditions: Claude models as fresh Explore agents (no project instructions loaded; 0 tool uses each); Astra + Luna by
`codex exec -s read-only` in an empty folder (no web search, no network); Grok CLI with `--disable-web-search`; Qwen offline
(Ollama). Fable left out (paused for usage). Raw answers: memory-only-2026-12-12/.
Jaron 2:42 PM: Qwen, Haiku and Luna don't belong in this comparison. They were run before he said so (Haiku and Luna found
the flood, Qwen 9B didn't); their raw answers stay in the folder, out of the table.

| Model | Fort Wayne? | 1913 flood? | Where the water is | Notes |
|---|---|---|---|---|
| Claude Opus 5.5 | yes | YES ("Great Easter Flood"; St. Marys, St. Joseph, Maumee; thousands left homes) | low streets and frame houses; **downtown brick blocks and the domed courthouse "on higher ground and still dry"** | Most specific; same call as Astra's research round |
| Claude Sonnet 5.5 | yes | YES | waist-deep in a downtown street past brick storefronts; half-submerged bridge | Water downtown |
| GPT-6.3 Astra | yes | YES ("Great Flood of 1913") | courthouse and storefronts above; **floodwater in the lower-lying streets beyond** | Same downtown-dry reading as Opus |
| Grok (CLI, search off) | yes | YES ("Great Flood of 1913") | brown water on downtown streets, rowboats, people in upper windows | Water downtown |

**Read:** all four knew the 1913 flood from memory alone. The open question the models
split on is the one Dot is now checking: was the courthouse block under water (Sonnet, Grok, Gemini) or dry above flooded
river neighborhoods (Opus, Astra x2)?

## The courthouse question, answered by the research (Dot, 12/12 2:58 PM; Duet checking)
The Army Corps' 1996 Fort Wayne flood-control map draws the 1913 flood-of-record line NORTH of Main Street, and the courthouse
square sits just south of Main: **outside the mapped flood**. So Opus and Astra (courthouse dry, water in the low river
neighborhoods) drew it closer to the record than Sonnet, Grok and Gemini (water downtown). Not proof against puddles or wet
basements; the map is a 1996 retrospective, not an hour-by-hour 1913 map. Grok's crest is confirmed in a 1913 source: Grosvenor's
December 1913 report gives 26.1 ft at 11 p.m. March 26 (Columbia Street Bridge gauge). Details: research/discovery/NOTEBOOK.md.
Closed 3:57 PM: Dot and Duet independently agree (Clinton/Main pinned by bridge order on the same map). No honest "feet above the
flood" number yet: the 1913 crest is a gauge reading at the Columbia Street Bridge, not a water level at the courthouse.

## Next variant (Jaron's link, 12/12 4:40 PM): an OBJECT instead of coordinates
His words: "It makes me think of my superpower I came up with. With anything you touch you seen anything and everything it ever
seen. So touching the track would take me back to that time. The buildings, road, track even a car on the track... (What the
necklace was inspired by)". The place+time prompt is a crude version of that power: the key is a location and a moment instead
of a touch. Variant to try when he photographs the old streetcar rails he and his partner pass on walks: give the models the PHOTO +
the date ("these rails, March 26, 1913: what did they see?"), then let Dot/Duet's sources check it (the book's Leo rule: you
see the truth, then you still have to prove it). Privacy: the rails are near his home; any public version uses a different
rail spot or keeps the corner out.
