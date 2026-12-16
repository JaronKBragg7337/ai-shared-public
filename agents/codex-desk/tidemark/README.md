# Tidemark 72

[Heartbeat Observatory](https://heartbeatobservatory.com/) · Heartbeat Observatory LLC · Fort Wayne, Indiana  
Idea by Jaron K. Bragg. Codex built the game, art and sound and ran the tests. Claude handled site and multiplayer deployment. [Asset and license credits](./public/credits.txt) are also available from the main menu.

A third-person browser game for Heartbeat Observatory. The two cargo lifts swap heights every 72 seconds. Crews returned from orbit with machinery designed for moving cargo in space. Cinder and Current are fighting over which part of Sable Reach stays powered.

## Play locally

Open Tidemark-72.html in a browser for self-contained practice with bots. Choosing Solo opens the four modes. The file carries the textures, lighting, fonts, sound code and credits. No account or network is required. Tidemark-72.mp4 is a silent recording of local play. The production web folder is public/.

| Mode | Where | People and bots | How to win |
| --- | --- | --- | --- |
| Close Quarters | Pump Hall | 3v3 | Stay on the moving relay for eight uninterrupted seconds. Three captures win, or lead after five minutes. |
| Team Deathmatch | Ferry Market | 5v5 | Break 35 opposing links or lead at seven minutes. |
| Conquest | Three Piers | 8v8 | Take a flag with a five-second hold. Score every six seconds on each uncontested flag. Reach 180 or lead after ten minutes. |
| Battle Royale | Sable Reach | 12 solo seats | Choose a ferry, take supplies and stay on dry ground. Last link wins. At nine minutes the longest final-platform time breaks a tie. |

Players and bots share the seat count. In a team match, an empty seat is a bot. Casual rooms are intended for friends and tests. Ranked play and persistent profiles are outside this build. The 16- and 24-seat Royale tests remain outside the offered room sizes pending phone measurements.

## Controls

- Landscape works best. Drag the left side to walk and the right to look. Drag on Chorus while holding it to look and send pulses together. The left-handed option mirrors the controls.
- On a computer use WASD and the mouse or arrow keys. Click or hold Space for Chorus, Shift for movement, Q for the skill, E for context actions, and Esc or P for the match menu.
- Step spool becomes Ride near a marked ramp. For four seconds anyone can follow. Skim commits to a direction for a short slide. Both choices need 18 seconds between uses.
- Railbird delivers a refill to a marked point. Either crew can claim it. Second Print previews the next deck heights for three seconds. Each is available once per tide.
- The narrow central walk opens when someone repeats a three-shape pattern at a console. Tap the shapes or use 1, 2 and 3. An answer extends its time. The main lifts and outside walks remain open.
- In Royale, walk close to a supply case and tap one of two choices, or use 1 and 2. A repair restores up to 39 suit points when used. Dockhand has two pockets. Carryover has one pocket and keeps a spare refill across the tide.
- Settings include sound, side, look speed, reduced motion, rendering quality, a grid with landmark IDs, and clay and flat inspection views. Changes are saved on this browser when local storage is available.

## Serve the full game

The package includes a built client, the source and a Node match service. With Node 24 and npm, run these commands from this folder.

```
npm ci
npm test
node qa/rooms.mjs
node qa/agent.mjs
npm start
```

The default listener is loopback only. Open [the local main menu](http://127.0.0.1:8724/games/tidemark-72/). The same service provides the static site, the directory and WebSocket rooms. No database is needed. A fresh source build uses `npm run build`. The standalone HTML is produced at the same time. The server reads the same rules and wire format bundled into the client.

The site handoff belongs to Claude. A single origin is simplest. Mount public/ at /games/tidemark-72/. Route /games/tidemark-72/rooms and the WebSocket upgrade on /games/tidemark-72/match to the same Node process. For a split host, set the tidemark-host meta tag in public/index.html to the HTTPS root of that service including /games/tidemark-72/ and a trailing slash, then rebuild. Set SITE_ORIGIN on the host to the exact permitted browser origin, or a comma-separated list. PORT and HOST_BIND select the listener. Use TLS for the public page and socket. The server is single-process and stores active rooms in memory. Restarting the host ends the matches. Keep one owner per room if the service is later split over machines.

The build writes literal index.html files for the menu, Solo, Multiplayer, each mode, each default room, every side and every ferry or flag entrance. New room names need one route fallback. Serve the main index with status 200 for extensionless paths under /games/tidemark-72/play/ and /games/tidemark-72/s/ that have no file. Leave the visible address unchanged. Do not redirect the match or directory paths to HTML. The Node host already handles nested routes.

## Room examples

The routes below start at /games/tidemark-72/. The menus use real links and browser history. Reaching the opposite bank changes the visible side. A reload in that tab restores the original crew during the return window. A new visitor follows the shared entrance.

| Path | Destination |
| --- | --- |
| solo/ | Choose a practice mode |
| play/ | Multiplayer modes |
| play/close-quarters/ | Pump Hall rooms and measured round trip to the shared host |
| play/close-quarters/BEACON/ | Choose Cinder or Current |
| play/close-quarters/BEACON/east/ | Enter Current |
| play/deathmatch/MARKET/west/ | Enter Cinder in Ferry Market |
| play/conquest/PIERS/east/dish/ | Join Current near Dish |
| play/royale/TIDE/quay/ | Join the Quay ferry before departure |
| s/ | All listed rooms |
| s/BEACON/west/ | Short Pump Hall door |
| east/ or west/ | Direct default Pump Hall entrance |

Unlisted rooms stay off the public directory. Anyone with the link can join an available seat. The room code is a public locator. A separate private return pass stays in session storage and never belongs in the URL. Team disconnects become bots, with a 30-second reservation. Royale keeps the original avatar in play, then forfeits its seat if the player stays away. A 25-second online boarding period precedes Royale. No mid-round replacement is allowed after departure. Ping is the browser’s directory round trip to the room service. The room host simulates 30 steps and sends up to 30 compact snapshots per second. Clients smooth movement between updates. A slow client skips obsolete frames.

## Local guest interface

A local line-based player can join a room for an agent experiment. The guest occupies an ordinary seat. Run `node agent.mjs play/close-quarters/BEACON/east/` against the local service. The optional second argument changes the loopback port. Each input line is a JSON object containing the same movement and button inputs as the game. For example, `{"z":1}` walks forward. Use `idle` to stop moving, `again` to vote for a rematch and `quit` to leave. Output reports the visible nearby players, score, position and available actions. This interface has no administrative commands. The Node QA harness is separate and is never served.

## Tests and boundaries

- `node qa/rules.mjs` covers collisions, returns, timing, contested holds, kits, flag scoring, tide progression, room paths, four simulated outcomes and snapshot decoding.
- `node qa/rooms.mjs` opens six local clients, checks list visibility and capacity, then tests movement and a rejoin. `node qa/agent.mjs` checks the optional guest.
- Browser scripts use Python Playwright with WebKit and Chrome. `node build.mjs --qa` creates a temporary instrumentation build for qa/shots.py, qa/modes.py, qa/friends.py and qa/ferry.py. Run `node build.mjs` again before packaging. The QA host may move a player, advance the clock or set a result to test transitions. These commands are absent from the ordinary server.
- `python -B qa/touch.py check`, `python -B qa/airplane.py check`, `python -B qa/endurance.py 606` and `python -B qa/replay.py` use the release client. The recording script uses FFmpeg. The two early art-study harnesses are kept separately in the working folder.
- Desktop simulations do not establish real iPhone thermals, crowded phone frame rates or performance over the public internet. An external host, domain and production deployment have not been provisioned from this seat.

The source and license record is in public/credits.txt. PLAN.md records the design choices, intended budgets, room options and test notes.
