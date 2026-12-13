# Owner's brief

Build me a complete, playable 3D racing game for the browser. No build step, no login, no paid services.

THE IDEA (mine): a racing game with real-looking cars. When you look at a car it should read as a real car: real proportions, real paint that reflects the world, glass you can see into, rubber tires, lights that glow, a body that leans when it brakes and turns. Then you race it.

THE CARS:
- A garage of at least six different cars, each one a different kind of real-world car (for example a hatchback, a sports coupe, a muscle car, a rally car, a pickup truck, an open-wheel race car). They must look different AND drive differently: weight, grip, top speed, acceleration, how they slide.
- Invent the makes and model names. No real brand names, logos or badges.
- Let me look at a car up close in the garage (turn it around, open its lights), pick a color, and upgrade it as I win.

HOW IT DRIVES:
- Handling that feels real: weight moving forward when braking, the back stepping out if you push too hard, grip changing on wet road, dirt or curbs. Fast should feel fast (camera, sound, motion).
- Cameras: chase cam and at least one more (hood or bumper).

THE TRACKS (in my words: "Different tracks are nice but the basic two I for sure want is the basic oval and then the infinity sign type track or number 8"):
- Must have: a classic oval, and a figure-8 built with an elevated bridge, so one half of the track goes up and over the other (like a go-kart figure-8, but at a bigger, real-race scale). It's there because it's a fun track to drive, not to make cars crash.
- More tracks that feel like different places are welcome. At least one race at night in the rain.

EVERYTHING MATTERS (my words: "Gas matters, tire wear matters everything matters. Getting bumped does real damage." "I want it realistic from physics to looks too."):
- Fuel: cars burn gas as they race; run dry and you stop.
- Tires: they wear, lose grip as they wear, and wear faster if you slide or brake hard.
- Pit stops: a real pit lane and crew. Come in for gas, fresh tires and repairs; the time it takes matters, and choosing when to pit is part of winning. Opponents pit too.
- Real damage: getting bumped or crashing damages the actual part that was hit (bumper, wing, wheel, suspension, engine, radiator...) and the car drives worse because of it (pulls to one side, slower, overheats, smoke).
- Parts come off onto the track. Debris stays where it fell, and hitting it matters: what the part is and how fast you hit it decides what it does to your car (a tire bounces, a bumper scrapes, sharp pieces can cut a tire).
- A cleaning crew: when debris is on the track, a crew comes out to clear it (with a caution or yellow flag if it makes sense). They take real time to get there; if they don't get to it in time, cars hit it.
- Opponents deal with all of this too: they wear tires, run low on fuel, pit, get damaged, and lose parts.

MULTIPLAYER, DROP-IN (my words: "I wanted to be on heartbeat observatory and multiplayer so at any point someone else could join a game. If there's no one online then there's no race going, but if someone's already racing, then the other cars become NPC and when another player joins they just take over a role of a car that is an NPC."):
- A race exists only while at least one person is playing it. Nobody online = no race running.
- The field is always full: every car nobody is driving is an NPC driver.
- When someone new joins a race already running, they take over one of the NPC cars right where it is on track (its position, damage, fuel and tires carry over). When a player leaves, an NPC takes their car back over.
- Everyone in a race sees the same race: same cars, same debris, same cleaning crew, same flags.
- No accounts or login: players get a generated driver name. No text chat and no typed names (keeps it safe for kids).
- Hosting must be free and ours (the game lives on heartbeatobservatory.com). Write any server piece it needs as files in this folder, small enough to run on a free plan (for example a Cloudflare Worker or a tiny Node server), with a short DEPLOY.md, and keep the server address in one clearly marked line. If no server is reachable, the game still plays fully on its own with NPCs.

THE RACING:
- Opponent drivers who race properly: they take good lines, brake for corners, defend, make mistakes sometimes, and can be passed.
- A season or career that keeps me coming back (race, earn, upgrade, repair, unlock), plus a quick race and a time trial.

RULES:
- Phone first: it must play well on an iPhone in Safari, held sideways, with thumbs (steering and pedals on screen, easy to hit). Also works on a computer with a keyboard.
- Three.js may be loaded from a public CDN at a pinned version. Everything else (cars, tracks, textures, sounds) is made in code or written as files in this folder. Free CC0 textures, models, skies and sounds downloaded from the web and saved into this folder count as files in this folder. No other outside servers except the multiplayer server you write yourself (see above).
- Save progress in the browser (localStorage).
- Smooth: aim for 60 fps on a phone; nothing huge to download.
- Original: genre ideas are fine, but don't copy any existing game's look, names, tracks or cars.
- A short "how to play" the first time.

HOW THIS WILL BE JUDGED (you get to see this up front; nothing is hidden):
1. Everything this brief asks for: present and actually working.
2. Work nobody asked for that makes it more immersive: sound, small animations, weather, crowds and life around the track, replays, feedback, story touches. This counts a lot.
3. Detail and finish on a real iPhone: how real the cars and the tracks look up close and at speed.
4. Systems depth: each car really drives differently; drop-in multiplayer works (join a running race and take over an NPC car, leave and an NPC takes it back); fuel, tires, pit stops, damage, debris and the cleaning crew really affect each other and the race; opponents race believably; the career still holds up after 10 minutes of play.
5. Phone reality: loads in iPhone Safari, runs smoothly, touch controls feel good, nothing off-screen.
6. Breakage: crashes, dead buttons, getting stuck.
No other AI's version is shown to you, and yours won't be shown to the next one.

When done, give me the game and a short list of what's in it and what you'd improve next.
