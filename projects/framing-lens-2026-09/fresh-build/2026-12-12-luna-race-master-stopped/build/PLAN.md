# Build plan — Luna Race

## The game in one sentence
Choose a machine, master a living circuit, and turn fuel, tires, damage and pit timing into a career that earns the next race.

## The look target
The first race is set at blue hour on a coastal club circuit, moments after rain, with the city ridge disappearing into sea haze.
Cool sky fill and warm amber floodlights shape the scene; wet tarmac reflects both in broken streaks.
The ground is patched asphalt with rubbered racing lines, painted curbs and standing water in low spots.
Cars use sculpted body profiles, layered paint and glass, detailed wheels, lamps, brake hardware, seams and damage states.
Pit buildings use concrete, steel rails, dirty glass and practical lamps; safety barriers and fencing establish scale.
Floodlight towers, pit crew silhouettes, flags, spray, smoke and distant grandstands give the circuit scale and motion.
One metre is one Three.js unit; cars are about 4.2–5.0 m long, lanes 3.5 m wide and barriers 1 m high.
Ordinary play is mostly road (45%), sky and distance (22%), car and rivals (18%), then the compact race interface (15%).

## Promise checklist

| owner's words | what to build | action to try | visible result | proof or gap |
|---|---|---|---|---|
| complete, playable 3D browser game; no build, login, paid service | Static HTML game; Three.js CDN; local play | Load index.html | 3D garage and race work | |
| real-looking cars; proportions, reflective paint, glass, rubber, lights, lean | Six sculpted bodies, generated PBR maps, windows, tires, lamps, chassis lean | Inspect garage then brake/turn | Distinct assembled cars; body responds | |
| six different kinds; different look and drive | Hatch, coupe, muscle, rally, pickup, open-wheel; per-car stats | Drive each | Different acceleration, grip, mass, speed and slip | |
| invented makes/names, no real brands/logos | Original names and generated markings | Inspect all cars | No real marks | |
| close garage view, rotate, lights, color, upgrades | Orbit garage, lamp toggle, color picker, upgrade shop | Rotate, switch lamps/color, buy part | Car updates; credits decrease; stat improves | |
| handling: weight transfer, oversteer, wet/dirt/curb grip | Fixed-step longitudinal/lateral model, surface grip, yaw and lean | Brake/turn/slide on surfaces | Speed, grip, lean and tire wear respond | |
| fast feels fast; chase and hood/bumper camera | Eased chase, cockpit/hood view, FOV/speed effects | Toggle camera at speed | Perspective follows speed | |
| oval and figure-8 elevated bridge | Procedural road centerlines; raised overpass | Select each track | Continuous road; bridge passes over lower lane | |
| more distinct places; night rain race | Coast oval, bridge eight, desert, rainy night street circuit | Select event | Distinct palette/weather | |
| fuel burns; empty stops car | Fuel model and HUD | Run a long race | Fuel declines; empty car coasts to stop | |
| tires wear, grip drops; slides/braking wear faster | Tire condition, heat and grip model | Slide/brake, then compare grip | Worn tire changes handling | |
| pit lane, crew; fuel, tire, repairs; time matters; NPC pit | Pit entry/box and timed service; AI fuel strategy | Pit manually; watch rival | Service takes time and restores selected systems | |
| damage to actual hit part affects handling, speed, heat, smoke | Collision zones and per-part damage | Hit wall/rival | Part changes; speed/pull/heat/smoke respond | |
| parts detach; debris persists and impacts depend on type/speed | Detached geometry and debris physics | Damage a car, strike debris | Debris stays and can harm another car | |
| cleaning crew with response delay and caution | Safety flag state, cleanup timer, crew vehicle/marker | Leave debris | Yellow and cleanup appear after delay | |
| NPC opponents share all race systems | AI uses fuel, tires, pits, damage, debris and flags | Observe full race | Rivals change pace and state | |
| drop-in shared race, NPC role takeover, state carries, NPC resumes | Cloudflare Durable Object room, snapshot broadcasts, fallback NPC | Two clients join/leave | Same race; takeover is continuous | |
| race exists only while a player is present | Room lifetime tied to sockets | Disconnect final player | Room ceases and restarts fresh | |
| generated driver name; no typed names/chat | Random safe callsign; no chat/name entry | Join | Callsign generated | |
| server files, free plan, DEPLOY.md, one address line; offline fallback | Worker source and marked endpoint constant | Offline and deploy | NPC race remains available offline | |
| proper opponents; lines, braking, defending, mistakes, passable | Racing-line AI with speed targets and error variation | Race field | Rivals brake, defend and occasionally err | |
| career, quick race, time trial | Three complete modes with results | Finish each | Career reward/unlock, quick finish, time trial best | |
| phone first landscape iPhone Safari; thumb controls | Responsive landscape interface, touch steering and pedals | Hold sideways and touch controls | Large separated controls; no page zoom | |
| computer keyboard | Keyboard drive/menu controls | Use WASD/arrows | Drives and navigates | |
| localStorage save | Versioned career/settings storage | Buy upgrade/reload | Progress persists | |
| smooth, small download | Low-poly environment detail, instancing, capped DPR, adaptive resolution | Busy race | Frame monitor and quality reduction | |
| original, no existing game brands/tracks/cars | Original visual design, generated content | Inspect game | Original names/art | |
| first-use how-to | Dismissible tutorial and reopen help | Fresh start, reopen help | Controls explained | |
| judge look across every screen and mode | Garage, race, results and settings design | Visit all screens | Consistent visual finish | |
| first frame high fidelity; 3 look rounds, phone shots | Round screenshots, inspect eight checks, fix/retest | Capture opening/race shots | Evidence recorded in shots/ and below | |
| clay and flat debug views; IDs/grid | Settings debug toggles and world coordinate labels | Enable debug | Grid, IDs and material/light modes visible | |
| sound, mute, reduced motion, visible cue | Synthesized engine/wet/tire cues, mute, motion setting | Mute and toggle motion | Sound state saved, visual signals remain | |
| saves recover from old/corrupt/unavailable | Guarded versioned save, defaults and warning | Corrupt/remove storage | Game remains playable | |
| two simultaneous inputs, interruptions, rotation | Pointer capture, visibility/focus clear, resize | Two thumbs, change tab/resize | Controls release safely | |
| exact delivered package, checks, honest gaps | Run browser checks; inspect network/errors | Clean launch and exercise modes | Findings and gaps listed | |

## Milestones in order
1. (a) Build the opening garage/race look slice with the actual car, road, controls, lighting and one braking/turning action; take baseline and three fix-and-retest rounds.
2. (b) Complete the core race loop in that slice: start, drive, finish, results.
3. (c) Implement tire/fuel/damage/debris/pit/AI/career/settings/multiplayer systems and alternate modes.
4. (d) Fill all six car types and all tracks/weather requirements.
5. (e) Polish phone input, sound, tutorial, feedback, motion and save recovery.
6. (f) Run final screenshots and browser checks on the delivered files; update this plan from the brief.

Each milestone ends in a runnable static build.

## What gets cut first if time runs short
Cut optional replay/crowd flourishes first, then optional extra events. Keep the look, playable loop, six cars, oval, elevated eight, night rain, and all required systems.

## Decisions and reasons
- Code-generated models and textures keep the game original and within the no-brand/no-external-assets rule. Three.js r170 is pinned on its public CDN; gameplay and art live locally.
- The track scale uses metres; car dimensions are estimates based on familiar road-car proportions. Figure-eight elevation is a smooth ramp over one crossing.
- The shared server is a Cloudflare Worker with a Durable Object; the client endpoint is set in one clearly marked constant. An empty endpoint uses local NPCs.
- No external web assets are used. Generated canvas maps are reused; a compact sky environment and direct lighting serve glossy surfaces.
- Screenshot rounds and test evidence stay outside the game download in `shots/`.

## Known failures
- None observed yet; the directory was empty at start. Multiplayer requires deployment and two live clients for proof.

## Next concrete step
Create and re-read the immutable brief, then implement the playable slice in `index.html`.

## Look review log
| round | screenshot | checks 1–8 | evidence / score | next fix |
|---|---|---|---|---|
| r1 | shots/r1-opening.png | pending | pending; self-review only | pending |
| r2 | shots/r2-opening.png | pending | pending; self-review only | pending |
| r3 | shots/r3-opening.png | pending | pending; self-review only | pending |
| final | shots/final-opening.png | pending | pending; self-review only | pending |

## Machine checks
| environment | cached launch | first launch | ordinary / busy FPS | 10 minute run | status |
|---|---|---|---|---|---|
| pending browser engine at 844x390 | pending | pending | pending | pending | not run |
| physical iPhone Safari | unavailable in this environment | unavailable | unavailable | unavailable | unverified |
