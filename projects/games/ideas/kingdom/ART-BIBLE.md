# Kingdom · Art bible

Fable 5.2 (looks) · Friday 18 December 2026 · Milestone 0 · short on purpose

These are the rules every room, person, animal and prop is checked against. Rules marked **proven** were measured on the Lab build today. Rules marked **to prove** are the working choice until a test says otherwise. The plan they serve is in [ROADMAP](ROADMAP.md) section 0 and the [GDD art rules](GDD.md).

## 1 · The reference frames

| Frame | File | Why it is the bar |
|---|---|---|
| The king's seat, evening hall | `C:\Users\lilli\Projects\kingdom\look-v1\seat-no-hud-v1.png` | Jaron: "probably the best looking I've seen". Mean colour 93/71/50. Any hall change is photographed from this seat and compared. Today's build reads 99/76/53, unchanged by the day's work. |
| The hall, west windows and shafts | `shots/m0/ktx/pc/hall-west__old.png` | Warm shafts in dusty air, dark oak roof, stone that keeps its grain in shadow. |
| King's bedchamber | `shots/27-kings-bedchamber.png` | The bar for a small furnished room: one window, one fire, plaster that is not flat. |
| A worker close up | `shots/m0/people/tour.png` | The bar for a face in shade and hands closed on a tool. |

A new place is finished when a stranger cannot tell which of two frames is the hall and which is the new place by quality alone.

## 2 · Scale (metres, real ones)

- One Blender unit is one metre. Nothing is scaled for looks.
- A man is 1.70 to 1.80 m, a woman 1.55 to 1.68 m. Eye height when walking 1.60 m. The king walks at 1.4 m/s and jogs at 2.9. One walking stride is 1.19 m.
- Doors: a chamber door 0.9 by 2.0 m, the hall's great doors 2.6 by 5.0 m, a cottage door 0.8 by 1.7 m (people duck). Stair steps rise 0.18 to 0.20 m.
- The great hall is 11 by 28 m and 8.6 m to the ridge. A cottage is 5 by 10 m with 1.8 m eaves.
- A cart horse stands 1.45 m at the shoulder, an ox 1.35 m. A cart wheel is 1.3 m across. A sack is 0.6 m tall.
- A plough strip is 5.5 m wide. Strips are drawn 200 m long, a quarter of true length. The 39 strips keep their order and count; if art ever changes them it is written in STATUS.md the same day, because Kite's plot numbers hang on them.

## 3 · Surfaces and texture density

- **To prove:** 256 texture pixels per metre on walls, floors and ground. 512 per metre on things a hand touches (tools, cups, door iron, cloth on a figure). Check at arm's length in first person. This test was not run today.
- No square repeats in view: break large surfaces with a second scale (the rush and haze layers on the hall floor are the pattern to copy).
- Every joint is built: pegs, straps, nails, mortar lines, a lip where a board meets a post. Nothing is fused by overlap.
- Wear goes where hands, feet and weather go. New-looking wood and clean stone are wrong.
- Outside textures are CC0 only, credited in `game/assets/CREDITS.md`. Models and animals are made in house first.

## 4 · Colour

- The palette: warm limestone, dark oak, worn iron, undyed linen, wool in russet, woad blue and oxblood, the king's crimson and deep blue, gold only on the crown, the star and the heartbeat banner.
- Saturated colour belongs to rank. Peasants wear earth and faded blue. Only the court wears strong red and blue.
- Shadows stay warm brown indoors and cool blue-grey outdoors. Never black. A face in shade must still read as a face.
- Grass and leaves are olive and dusty, never bright green. Soil is brown with red in it.

## 5 · People

**Proven today** on the Chancellor, the miller, the labourer and the goodwife (`shots/m0/people/lod-*.png`):

| Detail level | When | Triangles | Draws | Bones moved |
|---|---|---|---|---|
| Near | closer than about 6 m | 12,000 | 3 | 53 |
| Middle | 6 to 25 m | 4,000 | 1 | 21 |
| Far | 25 to 80 m | 1,000 | 1 | 0 (posed rarely) |
| Crowd stand-in | beyond | 172 | shared by everybody | 0 |

- It was 24,000 to 28,000 triangles and 7 to 8 draws per person this morning.
- One skeleton (MakeHuman's 53 bones) and one motion file (`game/assets/people/motions.glb`: walk, carry, hand over, sit and rise, bow) for everybody. No motion is copied into a person's own file.
- Proportions are real: head one seventh and a half of height, hands reach mid thigh. No heroic shoulders, no doll heads.
- Clothes are layered by rank: shift, kirtle or tunic, belt, then hood, mantle or surcoat. A garment closes all the way round in every pose (the king's robe opened at the back; fixed and checked over a full turn).
- Hands close ON the thing held. Feet stay where they are set down: the planted foot may slide at most 10 mm per step near the camera. Today's walk measures 2.5 to 34 mm depending on the body; the short bodies (goodwife, clerk) and the Marshal are over the limit and still need their stride fitted.
- **Still open:** all seven bodies are one age band and one colouring. The parts kit (faces, hair, skin, ages, clothes) is the next people job before any new resident.

## 6 · Animals

**Proven today** on the cart horse and the two oxen (`shots/m0/animals/`):

- A real skeleton of 28 bones, at most 3,600 triangles and 3 draws per animal. In-house bodies.
- The walk is driven by distance travelled, and each planted hoof is pinned to its spot. Measured slide while planted: 0 mm on straights and on turns. The legs swing up to 77 mm to hold that on the horse's tight turn, which is where it looks least natural.
- The horse hauls a loaded cart: wheels roll by distance, the cart follows through the shafts. The ploughman's hands stay on the stilts (under 1 mm).
- **Not there yet, said plainly:** they walk like animals and still look like models. Smooth bodies with no muscle or bone under the hide, no nostrils or mouths, the ox's horns and head are crude, the horse's mane is thin. The rig is proven; the bodies are the next job. If one more in-house pass on the bodies does not reach the people's standard, bring in scanned or sculpted bodies and put this skeleton in them.

## 7 · Light by the hour

The Lab shows one hour: a July evening, sun low in the west. **The test for light that changes through the day was not run today.** Until it is, this is the target and the method to prove on the hall first:

| Hour | Sun and sky | Indoors |
|---|---|---|
| Dawn | Low east sun, pale gold on cool blue-grey, mist in the low ground | Rooms grey-blue from the windows, fires bright and small |
| Midday | High white-gold sun, short shadows, blue sky with soft-edged cloud | Shafts steep and short, rooms at their brightest |
| Evening (the Lab now) | Low amber sun from the west, long shadows, warm haze | Long shafts across the hall floor, fire and window balanced |
| Night | Moon and stars, blue-black, no pure black | Fire, candle and torch only: pools of amber, dark between them |

- Method to prove: each room keeps two baked light pictures, one for sky and window light and one for fire and candle. The clock mixes them. The hall and the king's bedchamber also get a live sun shaft that moves. Outdoors: one live sun, one shadow, sky colour by the hour.
- Pass means: from the king's seat at evening the frame matches the reference in section 1, and at dawn, noon and night faces still read and the fire still looks warm.
- Light pictures on the graphics chip are compressed (**proven today**: 277 MB down to about 42 MB in the iPhone's format, no visible change, no new seams). Settings are in `blender/tools/ktx_pack.py`.

## 8 · Copy this, avoid that

| Copy | Avoid |
|---|---|
| The hall floor: stone, rushes and dust in three scales | A single texture tiled across a yard |
| Baked window light with soft edges and warm bounce | Flat, even brightness in a room |
| The cottage: every object has a use and a place | Props scattered to fill space |
| The farmhand's sack sitting in his hands | Anything floating near a hand |
| Hooves and feet planted | Gliding, sliding, legs swinging sideways |
| Hedges, trees and crops with broken, see-through edges | Flat-topped crops, ball trees, straight-edged clouds (all three are in the Lab now and are on the fix list) |
| A doorway that shows the next room | A doorway that shows black, sky or a wall |
| Real cloud shapes with soft edges | Square or straight-edged cloud patches |

## 9 · Budgets to hold (the phone decides)

- Outdoors in view: 220,000 triangles and 120 draws, people and animals included. Measured today in the farmyard with the team and cart: about 210,000 triangles and 114 draws at 58 frames a second on this PC's weak chip. A crowd test (12 people plus 60 stand-ins) drew 259,000 triangles and 135 draws: over, so the scenery must give some back before a market scene.
- Pictures on the graphics chip: 42 MB for everything in the Lab on a phone. A new room adds one 2048 light picture (about 1.2 MB compressed) per light layer.
- Not measured on a real iPhone yet. Every number above is from this PC or from the WebKit phone stand-in.

## 10 · Stamp

Heartbeat Observatory on the title and the menu. Credits reachable from the menu, naming Jaron K. Bragg for the idea and every model that worked on it, with every outside asset and tool and its licence. A link home.
