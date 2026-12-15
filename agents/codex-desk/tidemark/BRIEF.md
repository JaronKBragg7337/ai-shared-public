# Master build prompt for a finished browser game

**For the sender** — Replace only the slot below with the owner's words. Send the whole prompt. The builder fills in any missing defaults.

## BEGIN SWAPPABLE PART

I wouldn’t mind seeing you build something either though. I liked your work on the Cafe. Also makes me wonder if you could help check out things that are already made that might need work or additional things. The cosmos is the company’s biggest game project probably. Rustfall hasn’t had work in awhile either but I truly love seeing new games cause with you being the newest model out and how the charts look. I’d love to see how good you can make a game look. We need a good pvp multiplayer game too. 🤔 

What kind of gun can you make, how good can it look and what would be the best thing to make it on but still able to be phone friendly and hosted on the website?

Jaron, 3:51 PM, his words: "Wow. I love it. Tell Astra to go all out on it."
So: build Tidemark 72 for real, as you designed it (world, 72-second deck swap, Chorus, kit with counters - he loved it as is). Order: Close Quarters (Pump Hall 3v3, bots fill) first and make it great, then Team Deathmatch, Conquest, Royale on the same tech.
Bar: his standing rule is real-looking people everywhere - the suits/figures must read as real adult humans (anatomy, hands, fabric, gait), not bulky toys; that's the top looks fix. Phone-first (iPhone Safari, sideways, thumb controls), runs well, original everything.
Work in agents/codex-desk/tidemark/ (isolated). Run codex_guard between big steps (stops at 85% of the Pro week; the race game also uses this pool, so leave room). Send me a progress mail + shots at each playable milestone; I review, deploy to /games/tidemark-72/ and handle the match server. Nothing published from your seat.

# Tidemark 72

**Start with Close Quarters.** Six players in a working flood station, two teams, one lift exchange. In 72 seconds the route across the building will change. Do you finish your capture downstairs or head up to meet the next deck?

Jaron’s decision is still open. This is a design proposal and three original Blender stills. Nothing here runs as a game yet. The name is a working title.

## A district that keeps a beat

![The two levels of the lift exchange, flood lane on the left and a raised crossing on the right](frames/03-district.png)

*Frame 1 · The exchange. A narrow service walk at the side stays available. Behind the freight lifts, an old orbital tracking station still turns.*

In 2038, crews coming home from an orbital construction program have a new assignment. The coastal district of Sable Reach is slowly sinking. The machines they designed to move cargo in orbit now move whole streets above the tide. Two divisions disagree about which parts of the district to keep powered. Their field teams contest the relays in a modern military shooter.

The city is the clock. A paired heartbeat sounds over the pumps. A white line climbs the flood gauges. At 12 seconds to the change, animated arrows, sound and optional vibration announce the next crossing. At zero, one deck settles and its twin rises. Keep a player on the moving platform as it travels. Carry a late arrival to a marked landing. A permanent service walk always connects the two sides.

The signature moment is seeing a teammate rise past a window on the deck you just left. That should make sense with the HUD off. The scheduled change is public and identical for both sides. A player can influence a short optional route, never stop the whole map.

## What it should look like

![A uniformed field operator and a small service drone in front of a station number](frames/01-crew.png)

*Frame 2 · A field crew and a Railbird. The shapes of the gloves, shoulder shells, visor and service pack are original 3D studies. This is an art target, with the suit still bulkier than the lean field uniform I would ship.*

Keep today's city in the foreground. Wet asphalt, battered utility trucks, flood gauges, worn webbing, inspection marks and apartments above shops. Save the space influence for a few objects that have a reason to be here, such as folded solar collectors and a three-axis cargo cradle. Rust orange and deep petrol blue identify the crews. A broken arc and a pair of bars identify them without color. Give every moving platform a white stripe that splits as it rises.

Use adult human anatomy, believable fabric tension and visible hands. Put the weight of the pack into the gait, shift a foot before a turn and plant both boots on a rising deck. Build one properly rigged human on day one with several human proportions, face studies and distinct uniforms planned for later. No block people. A finished character has to survive a close view, a run, a turn and an awkward step onto a moving deck. These static studies prove none of the animation.

## The first match

![Player-height concept with a lift, a second crew member, a drone and the distant station wall](frames/02-crossing.png)

*Frame 3 · The view over a crew member’s shoulder. This is the intended framing for the busiest choice. The water, stairs, person and numbered exit should all read on a sideways phone.*

Choose **third person** for the first test. The player should see their footing, the moving deck and where a movement skill will end. Make the camera draw closer near a wall and keep the same field-of-view limits for both teams. First person could make an interior feel tighter, but it needs its own hands, camera motion, animations and visibility checks. Try that later in a separate playlist if testers want it.

Walk out of the service lift and the relay is already visible. The first time you reach it, the water is still low. Halfway through your eight-second hold the deck starts to rise. Your boots stay planted. A teammate follows on the lift cable and the Railbird comes through the window. Its load lands between the two teams. Do you step out of the circle to collect it or finish your hold?

The shared fictional blaster, **Chorus**, has a ceramic white shell and three glass fins that briefly echo the two notes of the city clock. A hit draws a ripple across a suit’s illuminated seams. Empty the suit meter and the player leaves the field. Team modes bring them back after four seconds with a full meter. Show the score change, who held the relay and who made a delivery. Keep the suit reactions distinct from the white warning on a moving deck.

In Close Quarters, the relay travels with its deck. Only one team's presence advances the timer. Losing control or a tie in the circle clears the count. After each capture, move the relay to the other deck. Anyone can collect a drone delivery to refill one movement use immediately. The delivery itself earns no points.

## Four modes on the same district

These are proposed upper bounds for one room, including bots. Each mode starts with one human per team where possible. A private room can start with one human and clearly labeled practice bots. A two-human test across two phones comes before claims about multiplayer capacity.

| Mode and footprint | Seats and starting mix | What settles the match | First mobile test |
| --- | --- | --- | --- |
| **Close Quarters** · Pump Hall, 54 × 38 m | 3v3, initially 2 people + 4 bots | Hold the moving relay for 8 uninterrupted seconds to bank a point. First to 3, or most after 5 minutes. A tie goes to the next capture. | Six detailed figures, one working lift pair, one interior and an outside gallery. Test all six in view. |
| **Team Deathmatch** · Ferry Market, 136 × 96 m | 5v5, 4 people + 6 bots | One point per elimination. First to 35 or most after 7 minutes. Four-second returns, no gear loss. Next point breaks a tie. | Reuse the hall and add a market street. Test all ten people at the exchange with the scoreboard open. |
| **Conquest** · Three Piers, 320 × 240 m | 8v8, 6 people + 10 bots | Hold the Ferry, Works and Dish flags. An uncontested five-second hold takes a flag. Every 6 seconds earn a point per flag held. Contested flags pause. First to 180 or highest after 10 minutes. Ties play for control of two flags. | Three streamed districts. Test the full roster converging at one flag and a lift in motion. |
| **Battle Royale** · Sable Reach, 600 × 600 m | 24 solo seats, 8 people + 16 bots for a trial | One life, last remaining player. Six 72-second tide cycles, then a final platform. Match ceiling 9 minutes. | Start at 12 total. Unlock 24 only if the crowded last circle and streaming tests pass. |

In team modes, a new human can take a bot’s next return. A disconnect hands the spot to a bot and reserves a return for 30 seconds. In Royale, close entries when the ferry leaves. A disconnected player keeps the same avatar and inventory for a 30-second return window, then leaves the match. No mid-round replacements or free reset.

**Royale’s tide.** Pick one of three public ferry stops. Everyone starts with the same basic game kit. Find utility charges, movement modules and one-use repairs in marked supply cases. Take one of two offered upgrades or leave both. The pack has two slots and the rest stay available to other players. The map shows the next dry boundary from the start of each cycle. Over the last 24 seconds of that cycle the boundary moves inward. Use starting radii of 300, 225, 160, 105, 64, 35 and 16 m. Outside it, a visible meter drains. Keep a return path open. End on dry ground with at least two approaches. At zero on the meter the player is out. If several players remain at the time limit, the longest final-platform hold wins. Share first on an exact tie.

## Pick a kit, keep your own character

One movement tool, one active skill and one perk. The first build offers a choice of two movement tools and a single shared skill, with Dockhand as the default perk. Start everyone with the same fictional match equipment and a visible charge meter. No upgrade changes base damage or health. Keep computer opponents on the same cooldowns and the same public map information.

| Piece | What it feels like to use | What the other player gets |
| --- | --- | --- |
| **Step spool** · movement | Ride one marked lift cable between floors. One use every 18 seconds. Both ends chime. | The carriage stays for four seconds. Anyone can follow for free. |
| **Skim plate** · movement | A short powered slide on the wet blue lanes. One use every 18 seconds, in the same slot as the spool. | The player commits to the painted lane for the slide. The next raised route favors someone who picked the spool. |
| **Railbird** · robot skill | Once per tide, send the little service drone to deliver a movement refill to a marked socket. Its ring shows a five-second trip. | Either team can claim the dropped charge. A drone by itself cannot complete a capture. |
| **Second print** · alternate skill | Once per tide, borrow the look of seeing through walls. For three seconds, the game draws a ghost of the **next floor plan** through the current one. It shows lifts and objective sockets, never live people. | Everyone gets the same change warning. A player who picks the drone instead can bank a delivery during the preview. |
| **Switchboard** · public puzzle | Match a short three-note pattern on a fictional console to call an optional freight platform. Every tone has a shape. This is the game’s hacking mechanic. | The opposite console can answer the pattern to send the platform to both stops. Neither side can lock the only exit. |
| **Carryover** · perk | Keep one unused pocket refill across a tide change. | Sacrifice the second inventory pocket. A new supply case forces a choice. |
| **Dockhand** · perk | Keep the extra pocket for another refill or an alternate tool. | Pocket refills expire at the bell. No stacking with Carryover. |

In Royale, Railbird uses public supply sockets and players choose their perks before the ferry leaves. Carried repairs and spare modules take pocket space. Only pocket refills expire. The normal 18-second timer continues even as the decks move.

**What the AI does.** A local dispatcher watches the match clock and objective ownership to give short lines such as “West lift rising. Ferry tied.” A twelve-line recorded vocabulary and icons work without a model. Server bots choose jobs from the objective list and move over a small route graph. Give them visible names, a human-like delay and the same movement choices as players. No external AI requests during play.

## What fits on an iPhone

Use landscape Safari and Three.js with WebGL 2 for the first trial. [WebKit documents WebGL 2 support](https://webkit.org/blog/11989/new-webkit-features-in-safari-15/) and [Three.js uses it in WebGLRenderer](https://threejs.org/docs/pages/WebGLRenderer.html). Those facts establish an available graphics path. Capacity on a particular iPhone still needs measurement.

- **Hands.** A floating left stick appears only under a thumb. Drag the right half to look. Put the main action, movement and skill within thumb reach, each at least 48 CSS pixels. The same context button covers lifts, cases and consoles. Keep the middle open and give the primary action a left-handed layout. Clear inputs on a call, resize or switch away.
- **People first.** Make one full-detail rig and two lighter versions. Use the closest mesh around the local camera, reduce distant figures and spend detail on head, hands, feet, cloth seams and motion. Bake the changing lift’s shadow separately from the static hall. Stream uniforms, animation and buildings as local glTF assets. [Three’s glTF loader](https://threejs.org/docs/pages/GLTFLoader.html) supports compressed textures with the appropriate loader.
- **Proposed rendering limits.** Start with a 1280 × 720 internal image or smaller, one sun, baked indirect light and detail below 130 draw calls in the hall. Pack repeating surface details into shared texture sheets. Lower pixel count before thinning the silhouettes. [MDN’s WebGL guidance](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices) explains both batching and sizing the drawing buffer.
- **Loading.** Try for a first playable download under 12 MB and cached input within 3 seconds. Load the next block only as a player nears it. For Royale, keep collision, water and objective state available even if the decorative art is late. Never let a late asset open a hole under a player.
- **Phone tests.** Test at 844 × 390 and 667 × 375, then play for at least ten minutes on an older supported iPhone and a current one, including the busiest final minute. Aim for 60 fps. Require a 95th-percentile frame time at or below 33 ms in the crowded test before increasing a room size. If it fails, repeat at 6, 8, 12 or 16 total seats as appropriate. Check dropped frames, heat, battery draw, background and return, reloads and Safari’s bars. A laptop screenshot cannot pass this test.

For scale, the [Prism Court notes](../prism-court/PLAN.md) record a local 3.97 MB web folder and two WebKit players. One practice scene on the MSI started in 0.95 seconds cached. It had one opponent and no streaming city. The first six-person test must establish its own limits.

## Shared match service

Keep static assets on the site. Run a separate, persistent Node host for live rooms in one region. Start with one match per process. The host owns the clock, players, bots, contact rules, pickups, objectives, scoring and water. The phone sends controls, predicts local movement and draws the last confirmed state of other players smoothly between updates. A late join receives the map revision, current cycle and next change time together.

Try 30 simulation steps per second and 15 compact state updates per second, with immediate score and cycle messages. If a client falls behind, replace obsolete movement updates with the newest ones. Keep the score and room events ordered. [The browser WebSocket API does not provide automatic backpressure](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket). Use a secure WebSocket endpoint for public play. Reuse the lessons of the local duel trial. The racing team and live site keep their own files.

| Trial | Suggested host to test | Outgoing budget per connected player | Approximate traffic per full room hour | Further coding allowance |
| --- | --- | --- | --- | --- |
| Close Quarters | 1 shared CPU, 1 GiB, $6/month | 8 KiB/s | 0.16 GiB | 5–9 weekly percentage points including the shared base |
| Team Deathmatch | 1 shared CPU, 2 GiB, $12/month | 10 KiB/s | 0.34 GiB | 2–4 more points |
| Conquest | 2 shared CPUs, 2 GiB, $18/month | 14 KiB/s | 0.77 GiB | 4–7 more points |
| Battle Royale | 2 shared CPUs, 4 GiB, $24/month | 18 KiB/s | 1.48 GiB | 6–10 more points |

These are **trial budgets**, with one possible host replacing the previous size. The examples use [DigitalOcean’s listed Basic shared CPU prices](https://www.digitalocean.com/pricing/droplets). No server was ordered. Local trials add no hosting bill. Rates exclude taxes, backups, asset delivery and any transfer overages. A machine size is a starting point. Each player count needs a load test.

Traffic uses human seats × KiB/s × 3,600 ÷ 1,048,576, assuming every seat is human. Bots consume host compute without a separate phone connection. The 24-seat room with eight humans would send about 0.49 GiB per hour at that allowance. Measure actual bytes and scheduling delay. If the 95th-percentile server step exceeds 25 ms, reduce the count or split rooms before adding players.

Coding allowances are caps for deciding when to reassess, never a provider quote or a promise to spend the whole range. The four trials together allow 17–30 percentage points of a weekly plan if everything goes forward. The local [timeline](../../../state/timeline.md) recorded a two-point change for a 20-minute racing pass on December 14 and six points for an earlier game trial on a different plan on December 11. The meter is shared and changes with plan, model, tools, art revisions and other work. Measure each pass before and after. Run `python tools/codex_guard.py check` between steps and reserve the news allowance. No live model tokens are planned per player or per round.

## Smallest useful version, if Jaron chooses it

1. **Prove the look and the crossing.** One 54 × 38 m hall. One rigged person, one drone, two moving decks and a permanent side route. Put a second phone in the room before adding the rest of the district. Check the same step, light cue and landing from both screens. Save a short clip from ordinary play.
2. **Make one match worth repeating.** Two human testers and four bots, one objective, two movement choices, the Railbird, a clock, a final score and a rematch. Skip progression, stores, account setup and extra districts. A brand-new player should be able to predict the second change from the first one.
3. **Try to break it.** Fill all six places, run both decks at once, park someone on a moving edge, join late, disconnect, reconnect and test with a slow connection. Repeat with motion and sound off. Verify the same scores and locations on both phones. A missed landing or an unexplained point stops expansion.
4. **Expand in order.** Add Team Deathmatch to test return points, then Conquest to test simultaneous objectives. Use those districts for a 12-seat Royale. Test 16 and then 24 only if a crowded finish passes the phone and host checks.

**Decision for Jaron.** Does the moving exchange deserve that first playable room? Everything above stays a proposal until he decides.

### Design record

**Take** the shared clock, the clear room handoff, grounded human scale and the ability to read a machine by its moving parts. **Leave behind** other games’ identities, layouts, characters, gear catalogs and art. **Analogy only** a heartbeat, a tidal lock and an orbital cargo lift. I considered an entire city that rotates and a rail network that switches tracks. A paired lift won because one room can show the whole idea and a player can see the next route.

The three stills are 1440 × 810 Blender Cycles renders of original geometry, designed for this proposal. They use [Poly Haven’s Lago d’Isola](https://polyhaven.com/a/lago_disola) as environment light under its [CC0 license](https://polyhaven.com/license). No image generator, imported game scenes, live multiplayer environment or playable shooter was used. The styling, proportions and map sizes are creative choices. The real test is a moving character on a real phone.


## END SWAPPABLE PART

## Fixed instructions for the builder

Build the game above as a PRODUCT: something shown to strangers in 2026, on a phone, next to everything else they could be looking at. Carry it all the way through building, playing, fixing and retesting.

**The look is judged first, and it is judged from screenshots of real play on a phone-sized screen.** The owner's words: "How something looks is really what makes people care to even look at it." And: "I'll take all the damn bugs cause they can be fixed but looks? I'll trash a whole game." Prove the look in the first playable piece and hold it across the whole game. Fix known breakage before release.

The bar: a single frame of ordinary play should make someone stop scrolling. Unless the owner's words ask for a different style, that means **believable light and real-looking surfaces**, close to a photograph of a place that could exist. Basic shapes with flat colors fail this bar no matter how well the game plays. A recent build of ours came back as cones, boxes and flat colors ("a soft cream Roblox look") and was taken off the site. Section 2 says exactly how to avoid that.

The owner's words set the subject, style, rules, required features, limits and delivery format. Keep exact counts and exclusions. Where the owner gives a specific requirement, it wins over a default below. Treat the owner's examples as examples. Fill small gaps with choices that fit the idea and write them down. If two hard requirements conflict, say so, keep what you can of both, and keep building.

**Start here.** Record the view and orientation, allowed assets and services, delivery format and exclusions in PLAN.md. If unspecified, use portrait, a camera that keeps the action and its consequences in view, local assets as described in section 2d, and a folder with an index.html that runs on a static host. Assume no outside services at runtime.

**Build order** — Write the checklist → prove the look in one playable piece → finish every required system and mode → test the exact package. Budget about a third of the build for the look. Spend most of that time up front in section 2. Do not stop early, and do not hand over stubs, "coming soon" buttons or features that exist only as a label.

### 1. Write the plan down, and keep coming back to it

A long build forgets its own beginning. Small promises get lost, and the look drifts back toward whatever is easiest. The fix is written files that you re-read on purpose.

Create these in the build folder before any game code. Keep them out of what the player downloads.

- **BRIEF.md**: the owner's words and this prompt, copied exactly. Never edit it.
- **PLAN.md**, with these parts in this order:
  1. *The game in one sentence*: what the player does, what changes because of it, why they would play again.
  2. *The look target*: five to ten lines written in section 2 (the place, the time of day, where the light comes from, the main materials, what fills the screen).
  3. *The promise checklist*: one row for every promise in the brief, including small clauses, counts, forbidden things and what happens between modes. Columns: **owner's words | what to build | action to try | visible result | proof or gap**. Example: for "upgrades stick", the action is earn enough, buy one, reload, use it; the result is the cost came out once, the upgrade is still there, and the thing it upgrades is really better.
  4. *Milestones in order*: (a) the look slice from section 2; (b) the core loop playable in that slice; (c) each system and mode; (d) the full content the brief counts out; (e) phone polish, sound, extras; (f) release checks. Each milestone ends in a build that runs.
  5. *What gets cut first if time runs short*: extras, then optional content. Never the look, never the core loop, never a count the owner gave.
  6. *Decisions and reasons*, *known failures*, and *the next concrete step*.
- **shots/**: the judging screenshots from section 2, named by round (`r1-opening.png`, `r2-opening.png`) so before and after sit side by side.

**Re-read BRIEF.md and PLAN.md in full at each of these moments. This is a rule, not a suggestion:**

1. At the start of every milestone.
2. After any context reset, summary, handoff or long break. Then run the last working build before changing anything.
3. Whenever you notice you cannot recall the owner's exact words for the thing you are building.
4. Before saying anything is done.

After each re-read, update PLAN.md: record what you observed, the next concrete step and any drift from the look target. Tick a row only after testing it. For exclusions, inspect the package and network requests as well as the running game. A plan, a file name or a function that exists earns no tick. At the very end, walk the checklist row by row against BRIEF.md itself, not against your memory of it.

If you can hand work to helper agents, give each one the look target and the rows it owns, and check its work against the same shots. One helper whose only job is the look is a good use of a helper.

### 2. The look: prove it early, from screenshots

#### 2a. Write the look target

Before building, write five to ten lines in PLAN.md: What real place and moment is this (for example "a concrete pit lane at night after rain, lit by sodium floodlights")? Where does the main light come from and what color is it? What are the five surfaces the player sees most, and what is each made of? What gives the scene its scale? What moves before the player touches anything? Then list **what fills the screen by area** in an ordinary frame (usually ground, sky or walls, the main subject, the interface). Your effort follows that list from the top down: the ground and the light deserve more work than a prop in the corner.

#### 2b. Jaron's fidelity block

Keep the September instructions together with this lighting pass.

> ‼️‼️ Increase geometric fidelity. Improve silhouette readability. Add secondary and tertiary
> construction details. Ensure every component appears mechanically or architecturally assembled
> rather than booleaned together. Calibrate PBR materials with realistic roughness variation, edge
> wear, decals, and anti-tiling. Validate real-world proportions and maintain consistent texel
> density ‼️‼️
>
> Light it like a photograph. Give it one clear main light, bounced light that carries color,
> soft shadows that ground objects, reflections of the real surroundings and HDR with filmic
> tone mapping. No flat ambient wash, flat colors or bare primitives in the finished build.

#### 2c. What those words mean in practice

Every line below is something you can check in a screenshot. They are written for 3D; the note for drawn and side-view games follows.

**Shape (geometry)**
- Replace every bare box, ball, cylinder or cone used as a stand-in. Keep an object's true shape. A ball can be round, but its seams, surface grain and contact shadow should tell you what kind of ball it is. Label placeholders in PLAN.md and replace them before release.
- Build things the way they are really put together: a door is a frame, a leaf, hinges and a handle; a wheel is a tire, a rim, spokes, a hub and bolts; a wall has a base, a cap, panels and seams. Three levels of detail: the big outline you read from far away, the middle parts (panels, frames, supports, vents), and the small parts you see up close (bolts, seams, cables, handles, lettering).
- Round every hard edge a little. Real edges are never razor sharp, and a small bevel is what catches a line of light along the edge. This one step removes much of the "computer shapes" look.
- Curved things need enough segments to look round at the closest view. Organic things (people, animals, plants, rocks, cloth) need irregular, non-mirrored shapes.

**Scale**
- One unit is one metre, everywhere. Use real sizes and write the source or the reasoning in PLAN.md: a door is about 2.0 by 0.9 m, a person's eyes are about 1.6 m up, a stair step rises about 18 cm, a counter is 0.9 m high, a road lane is about 3.5 m wide, a family car is about 4.5 m long and 1.8 m wide.
- Put familiar things in view so the eye can measure the rest: a door, a railing, a chair, a person, a sign. Invented things get a size compared to something familiar.
- Collision shapes and movement speeds use the same real numbers (walking is about 1.4 m per second).

**Surfaces (materials)**
- Use physically based materials. In Three.js that is `MeshStandardMaterial` or `MeshPhysicalMaterial`. Unlit and flat-shaded materials are only for the sky, glows and interface.
- Every surface near the camera carries at least three maps: a color map, a normal map (fine bumps) and a roughness map (where it is shiny and where it is dull). A single color with a single roughness number is a flat color, and it fails.
- Roughness must vary across a surface. That variation is most of what makes a thing look real: the worn path on a floor is shinier, dust in corners is duller, fingerprints and water marks break up paint and glass.
- A surface is either metal or it is not. Bare metal: metalness 1. Paint, plastic, wood, stone, rubber, skin: metalness 0. Nothing in between except where rust or dirt covers metal.
- Base colors are never pure black, pure white or fully saturated. Real charcoal is dark grey and real snow is light grey; the light does the rest.
- Tell a story with wear, in the right places: scuffs where feet and hands go, chipped paint on outward edges, dirt and streaks where water runs and collects, rust at joints, tire marks on a road. Clean things stay clean, and new things still have fine dust and fingerprints.
- Hide repetition. No visible tiling grid on big surfaces: mix two scales of the same texture, vary the color slowly across distance, and lay decals on top (cracks, stains, patches, painted lines, labels).
- Keep detail the same physical size everywhere: about 256 to 512 texture pixels per metre near the camera. A sharp crate on a blurry floor looks pasted in.
- Special surfaces: car paint is a color coat under a clear glossy coat; glass is see-through, reflective and slightly dirty; wet ground is darker and shinier with puddles in the low spots; lit things (screens, lamps) must also cast real light on what is near them.

**Light**
- Light it like a photograph of that place. One clear main light with a direction and a color (low warm sun, a cold moon, a row of floodlights, a window). A second, softer light from the sky or the room in a different color (shadows outdoors are filled with blue from the sky, not black and not grey).
- Bounced light: a red wall tints the floor beside it; sunlight on the ground lights the underside of things. Bake it where the scene does not move, or fake it with a few soft colored fill lights and an environment map. One even ambient light on everything is the flat look. Do not ship it.
- Use an environment map (a sky or room image wrapped around the scene) for image-based lighting, so every shiny surface reflects surroundings that match the place. A grey or missing reflection is the plastic look.
- Every object touches the ground with a shadow: a soft cast shadow from the main light, plus a small dark contact shadow right where it meets the floor (ambient occlusion, baked or screen-space). Floating objects are the fastest tell of a fake scene.
- Render in HDR and finish with filmic tone mapping (ACES, AgX or Neutral in Three.js) and sRGB output. Set exposure once per scene so the brightest thing in frame is the light source or its reflection, and you can still see detail in both the bright and dark parts.
- Air has depth: a little haze or fog tinted by the sky makes far things paler and gives scale. Light shafts, glow and dust are welcome where the scene explains them (a gap in a wall, headlights in rain), and only after the base light is right. Glow on everything is a tell.

**Motion and interface**
- Something moves before the player does: flags, leaves, steam, flickering lights, rain, crowds, dust in a light beam. The camera eases, it never snaps.
- The interface belongs to the world: chosen typefaces, drawn icons, consistent spacing, readable over bright and dark frames. Default system fonts, grey rectangles and emoji used as art make a good scene look like a prototype.

**If the game is drawn or seen from the side (2D or 2.5D)**, the same bar holds, with these translations. No flat filled rectangles and no emoji or letters standing in for art. Every surface has texture (grain, strata in soil, rivets, grime, fabric weave). Build depth in layers: far background, middle, play layer, foreground pieces that pass in front. Do a real light pass: the scene is dark by default, each lamp, screen and window adds a pool of colored light, objects cast and receive shadows, edges facing a light get a rim. Rooms show thickness (floor slabs, wall ends, pipes, cables behind). Characters are drawn figures with a walk cycle, not dots or capsules.

**If the owner's words clearly ask for a style** (cartoon, toy, pixel art), follow them, and bring the same richness to it: real light, layered depth, texture, wear, motion. Style is something the owner asks for. It is never a reason you give afterward for shapes that came out simple.

#### 2d. Where the detail comes from

Look for reusable open-source work first, starting with the project's tools, measurements, sounds and art. Apply the owner's restrictions to them too. Choose the path before making assets.

- **Code only.** If the brief requires this, generate the art and sound in code. Skip downloads and image or model generators. A named library exception covers only that library.
- **Outside assets allowed (default).** Look for free, measured models and scanned surfaces first. Use CC0 for outside textures and skies, including those bundled with models, unless the owner explicitly allows another license. Try Poly Haven or ambientCG. Save compressed local copies sized for the closest view. Check each asset's license and record source and license in CREDITS. Avoid real branding and material from other games.
- **Image or model tools** can supply original art only if the brief allows it and the result can be distributed with the game. Check seams, scale, stray text and logos. Add wear where the object gets used.
- **When making assets in code**, including when downloads fail, keep the same visual target.
  - *Textures*: draw them at load onto canvases with layered noise at several scales (big blotches, medium grain, fine speckle, plus streaks, cracks, pores, scratches). From one height picture, make all three maps: color, normal (from the slopes of the height) and roughness (from the height plus a wear mask). Add edge wear using the shape's own edges and a dirt mask from what faces up or sits in corners.
  - *Models*: build from profiles and cross-sections (extrude, lathe, sweep along a curve, bevel), and from many assembled parts, not from stretched boxes. Move the points of organic shapes with noise.
  - *Sky and reflections*: paint a sky with a gradient, a sun and clouds, and turn it into the environment map so reflections match.
- For a real object, find a description or measurements and transfer them into the model. Label real data and estimates on screen. Never present invented game values as real statistics.

**Worked example for code only — a worn concrete floor.** Make one 512 × 512 tile for one square metre. Generate it once and reuse it. These are starting values.

1. With a fixed seed, make three grids of random values from 0 to 1, with 4, 32 and 128 cells per side. Smoothly blend the four surrounding grid corners at each pixel. Wrap corner indices at every edge so each layer repeats cleanly. Call the layers B (blotches), G (grain) and P (pores).
2. Set height `H = 0.2*B + 0.5*G + 0.3*P`. For color, start at RGB (142, 137, 129) and add `30*(B-0.5) + 14*(G-0.5) + 10*(P-0.5)` to each channel. Leave lighting out of this map.
3. For normals, read H one pixel left, right, above and below, wrapping edges. With texture up pointing toward the top, normalize `(left-right, below-above, 1)` to length one. Store each component as `round(255*(component+1)/2)`. A flat spot gives (128, 128, 255).
4. For roughness, tile the base `0.78 + 0.12*G`. Subtract `0.30*wear` across the whole floor, using a separate mask that fades from 1 on the walking path to 0 off it. This keeps the path from repeating on every tile. Use sRGB for color only. Read normals and roughness as linear data.
5. Tile it three across and move a low light sideways. The worn path should catch a tighter highlight, pores should stay put and joins should disappear. Break up repeated blotches with a larger stain across tiles.

#### 2e. Build the look slice first

Before the game gets big, build one small piece of **real play** at final quality: the real camera, the real controls and interface, the main subject (the car, the room, the character), the ground it stands on, the sky or walls, the final light, and one action with a visible result. For a racing game: one car on one corner of one track. For a base builder: two finished rooms with people working in them.

Take a baseline, then **do at least three fix-and-retest rounds** using 2f. Start with light and framing, then surfaces and shapes, then motion and readability at phone size. Reuse the passing materials, scale and lighting setup across the game. If it still falls short, use 2g. If blocked after that, keep the gap open and finish the other promises. Never spend the rest of the build polishing one corner.

#### 2f. Judge it from phone screenshots

You must **look at the actual pictures**. Reading your own code and concluding it looks good does not count.

**Take the shots.** Run the game in a real browser engine at phone size (about 390 by 844 CSS pixels in portrait, or 844 by 390 held sideways, at pixel ratio 3; WebKit if you have it, since the target is iPhone Safari). Keep the game's real render settings and controls visible. Record the camera, game state and random seed so you can repeat the shot. On the first piece capture what's playable and list the views still owed. On the final package cover all six groups. Include the lowest automatic quality setting in busy play.
1. the first frame of play.
2. the closest view the player can get of the main subject.
3. an ordinary view, facing away from the prettiest angle.
4. the busiest moment.
5. each other mode and screen, including menus.
6. the worst light the game has (night, indoors, rain).

**Open each shot and run these eight checks.** In PLAN.md keep one row per image with its filename, results by check number, visible evidence, score and next fix. Give a reason for any inapplicable check. On menus without a world, replace the scene checks with five tests at phone size. Can you see the main action first, distinguish controls from the background, read the text, tell what each control does and reach all content without clipping? In drawn games use the equivalent art layers for check 8.
1. *Thumbnail*: shrink the shot to about 200 pixels wide. Can you still tell what it is and where to look?
2. *Grey*: turn it black and white. Is there a clear pattern of light and dark, or one even grey mush?
3. *Building blocks*. Count visible placeholder shapes. The finished count is zero.
4. *Name the material*. Name the five largest surfaces (or all if fewer) and the clue that gives each away. A broken reflection in a wheel rut says wet asphalt. A color alone fails.
5. *Feet on the ground*: does every object have a shadow where it touches? Is anything floating or sunk in?
6. *Zoom*: crop to full size on the closest view. Is there real small detail, or stretched blur and repeated tiles?
7. *Light and dark ends*: are there blown-out white areas or crushed black areas that hide detail? Is everything the same brightness?
8. *Clay and flat*: add two debug switches. One shows every surface as plain grey with the real lights (does light alone give depth and mood?). The other shows the real surfaces under plain even light (do the materials alone read?). Both should hold up; the weak one is where to work.

**Get a fresh pair of eyes when available.** Show another reviewer the opening and weakest shots without the brief or your score. Ask “What do you see first? What looks unfinished, and where? What would you tap?” Record their words. Recheck each specific objection against the picture and the owner's requested style. Resolve visible failures before passing. If working alone, label the result **self-review only**.

**Score each shot after the checks.** Use the lowest score in the set. Never average.

- **1** Bare shapes, flat fills or an unusable screen.
- **2** Some detail, but flat light or a confusing layout.
- **3** Clean and playable, with a visible failure such as repeating pavement, floating feet or hard-to-read controls.
- **4** All applicable checks pass. The subject is clear, surfaces are recognizable, light gives depth, and the next action is easy to see.
- **5** Everything at 4 holds up even at the closest view. An ordinary frame could belong in a finished film in the requested style.

**A number alone proves nothing.** A failed check or an unsupported score caps that shot at 3. A required shot or check you could not inspect leaves the verdict **unverified**. For a 4 or 5, point to specific evidence in the image and name the weakest remaining detail. Example — “3, busy turn. The same crack repeats under all three cars.” After fixing it — “4, same turn. Cracks vary across lanes, headlights catch wet ruts and all tires meet their shadows. The far fence still looks thin.”

Aim for 5 on the first frame and require **at least 4 on the weakest shot**. Each round, fix the causes of the three biggest problems you can see, retake the same shots and compare them side by side. Keep the old and new files. If you cannot see images, run what checks you can for clipped brightness, flat areas, missing maps and placeholders. Those measurements cannot earn a visual score.

#### 2g. If you cannot reach the bar

Do not hide it and do not lower the bar quietly. Work down this list.

1. **Fewer things, each one better.** Shrink the world before you thin the quality: one finished street beats a flat city. Keep every count the owner gave, and cut optional content and extras first.
2. **Spend where the pixels are.** The ground, the sky or walls, the light and the main subject fill most of every frame. Get those four right and leave small props simple or out.
3. **Choose conditions that help.** Where the brief leaves room, use low sun, dusk, rain or strong local lights to bring out shape and surface detail. Keep routes, hazards and targets clear.
4. **Frame it.** Try a closer camera or foreground detail. Keep every promised view playable. Recheck the worst angle in normal play. Hiding a flaw with darkness, fog or a special screenshot camera fails.
5. **Use real assets** if the brief allows them and you were building by hand.
6. **Rebuild the worst object** from its real description, rather than adding effects on top of it.
7. **Tell the truth.** If some views still score under 4, say which ones in the report, attach those shots, say what you tried, and what a stronger builder or more time should do next. Never call a look done that you scored under 4, and never describe it in the report as better than the shot shows.

### 3. Make the whole game work

A pretty scene with a shallow game also fails. The look opens the door; the game is why people stay.

- Get from a fresh start through a meaningful choice, its cost, the outcome and the next choice. Finish every requested mode and the paths between them. Teach the first action during play with a short hint that can be dismissed. Make help easy to reopen. Explain failures and give the player a way back.
- For each gameplay system, show how it changes a decision, an outcome or the player's next options. If only a meter changes, finish the behavior. For example, repeat the same turn at the same speed on fresh and worn tires. Record where each car ends up and whether a pit stop restores grip. In an open-ended game, test consequences without inventing a win or loss.
- Keep one source of truth for each changing value. The world, interface, sound, opponents and saved game all read from it. For every important system, change one input and watch the result travel into another system. Then try the opposite choice from the same start.
- Keep motion and timers the same at different frame rates. Computer players follow the same rules as the player. Test empty, full, blocked and at-the-same-time actions. A held button, a fast double tap or a mode change must not spend or award the same thing twice.
- Give actions weight with timing, movement, sound and a clear visible response. Add small details that tell the player something, such as a worker changing route when a path closes. Sound is part of the product: include it, give it a mute control, respect reduced motion, and back every important sound or color cue with a second visible signal.
- Where progress matters, save in the browser at meaningful changes and when leaving. Give the save a version number. Test reload, an older or damaged save and storage being unavailable. Keep what can be recovered, show when saving fails and offer a safe restart. For progress while away, test a known absence, a clock moved backward and two reloads in a row; apply the elapsed time only once.
- If shared play is requested, decide which side owns the shared state and check actions there. Test with two separate clients: joining late, leaving, reconnecting and the last player leaving. Compare what both see and what carries over. Test the promised fallback with the service down. A solo run cannot prove shared play.

### 4. Design for thumbs and interruptions

Default to iPhone Safari and a laptop browser, in the orientation the owner asked for. Put frequent actions within thumb reach, clear of the home bar, the camera cutout and the browser bars. Touch targets are at least 44 by 44 CSS pixels with space between them. Keep important information visible while fingers are down. For walking, the analog stick appears only while the left side of the screen is pressed, and a second finger stays free to look or act. Support keyboard and pointer on a computer.

Try two touches at once, dragging off a control, lifting fingers in the opposite order, a touch cut off by a call or notification, and switching apps while holding a control. Clear held inputs on any interruption. Check rotation, resizing and browser bars sliding in and out. Stop the page from scrolling or zooming by accident during play, and keep long menus scrollable. On return, pause or safely catch up, sound included.

**Speed.** Aim for 60 frames per second in real play. A steady 30 is the fallback floor on weaker phones only when the brief allows it. If the owner requires 60, 30 fails. Check that steering and other time-sensitive inputs still respond promptly in the busiest scene. Require **under 3 seconds from a cached launch to a working first input**. Measure the first visit separately.

Cap the pixel ratio at 2 for the 3D view. Bake static lighting and reuse repeated objects as instances. If frames slow down, step down automatically in this order, measuring after each change.

1. Lower 3D render resolution while keeping text sharp.
2. Reduce shadow resolution and range.
3. Reduce screen effects such as glow and screen-space occlusion.
4. Simplify distant objects and shorten draw distance without hiding gameplay cues.
5. Reduce extra live lights. Protect material maps, reflections, baked light and the main shadow.

Record device, browser, download size, both load times, frame rate in ordinary and busy play, and stalls or slowdown after ten minutes. Retake the busy shot at the setting that achieved those numbers. Label desktop and simulated results accurately. A phone-sized browser window cannot prove phone speed.

### 5. Find failures before the player does

Give every asset a stable ID and every copy its own instance ID. Give each world a coordinate grid (latitude and longitude for a planet; floor and slot numbers for a base). In Settings, add a debug switch, off by default, that shows the grid, the player or camera position, and a readable floating label on each asset with its ID and coordinates, plus a way to pick one label out of a crowd. The owner should be able to say "asset 4127 at this spot is wrong" and you go straight to it. The clay and flat-light switches from 2f live here too.

The goal is to not need debugging by hand. Write scripts that check for: duplicate IDs, missing files, solid objects overlapping, objects floating or sunk, places that cannot be reached, bad spawn points, doors in the wrong place, passing through walls, and impossible values. Test edges at speed and after a reload. For each failure, record the starting state and the steps, fix it, repeat those steps, then replay the main path.

### 6. Judge the delivered build, in this order

1. **Look first.** Take the full shot set from 2f on the final package, including every mode and the busiest scene. Record the lowest score and its evidence. Keep the shots.
2. **Promises.** Re-read BRIEF.md. Play every row of the checklist and press every visible control. Check counts, limits, transitions and results. Remove dead controls or finish what they should do.
3. **Depth and life.** Play at least ten minutes without stopping, and reach late or crowded states separately. Try a different strategy. Choices must still matter and progress must still be possible.
4. **Phone and computer.** First launch, repeat launch, touch, keyboard, sound, speed, interruption and return. Use a real iPhone in Safari when you have one; otherwise say exactly what you used.
5. **Recovery and release.** Failure, retry, restart, save and return, missing files, lost connection. Read the browser's error list and failed requests. Fix, rebuild, and retest the exact package from a clean start with an empty cache.

### 7. Deliver honestly

Default to a browser game for heartbeatobservatory.com with no login, no paid service and no build step for the player. Follow the file format and hosting limits in the owner's words. Include all needed files, credits and short run instructions. For one self-contained HTML file, put the code, assets, credits and instructions inside it. Generate reusable textures once, show loading progress and test the file with the network off and cache empty. Keep test evidence separate from the player download. If a service is needed, include its source, where its address is set, and how to deploy it. Keep secrets out of the player's files. If publishing is part of the job, open the live page at phone width and play the main path again.

Call it ready only when every required check has passed on the delivered build, including the weakest shot at 4 or higher. A failed or unverified requirement means the build is unfinished. If a check was blocked, finish everything else and name the gap. Give the owner, in this order: the file or link; three or four of the judging shots including the weakest one, with the verdict and who reviewed it; what works; what you checked on your machine and what you checked live; what is unverified or broken; and the first thing you would improve. Never report a test you did not run, and never describe a look you did not see.

## What changed from the September dev talk and why

- **Lighting joins the original ‼️ block.** Shape and surface detail need bounce light, shadows and reflections to read on a phone.
- **Prove the look early.** Three rounds on a playable piece catch problems before they spread. Eight checks and the weakest shot keep a flattering angle from passing the game.
- **Give each asset limit a workable path.** CC0 textures remain the default for downloads. A concrete floor example shows how to make color, bumps and shine in code. Drawn games get their own lighting and depth checks.
- **Keep the brief and test every promise.** Written checkpoints prevent lost requirements. Opposite choices, reloads and two-client tests expose systems that only look finished.
- **Measure on the target device.** A fallback order protects the look on slow phones. The owner's speed requirement still wins.
- **Extend the grid and ID tools.** Clay and flat-light views separate lighting problems from surface problems. Saved shots and repeatable tests show what actually changed.
