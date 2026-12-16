# Prism Court

[Heartbeat Observatory](https://heartbeatobservatory.com/) · Heartbeat Observatory LLC · Fort Wayne, Indiana  
Idea by Jaron K. Bragg. Codex built the game, art and sound and ran the tests. Claude handled site and multiplayer deployment. [Asset and license credits](./public/credits.txt) are also available from the main menu.

An original 3D court sport for Heartbeat Observatory. First to three goals wins. The player can step sideways, change the angle, charge a return and bank the ball off a rail. The practice drone and the human opponent play by the same rules.

[Open offline practice](./Prism-Court.html) · [Watch a silent gameplay capture](./Prism-Court.mp4) · [Review the close view](./shots/final-lit.png)

## Play

- **Practice** starts against Nova. The left thumb moves, the right thumb holds and releases a pulse. Release when the ball is on your side and the circle brightens. A longer hold sends a faster return. On desktop, use WASD or arrows and hold the mouse or Space.
- **Inspect prism** opens the Tideglass model. Drag to rotate, then tap Charge and Release.
- **Play a friend** is in the hosted version. Create a court and pass the five characters to the other player. On the second device choose Play a friend, enter them and join. Both players see themselves in blue. The score is reversed between screens. A rematch needs both players.
- **Settings** has motion, sound, practice difficulty, render scale, grid and object labels, clay and flat views. Tap a label to isolate it, then tap it again to return. Game counts are local to a browser. The world and stats are fictional.

## Local run

The website files are prebuilt. The supplied match host uses Node.js with the ws package. Tested here with Node 24. In this directory run `npm ci --ignore-scripts` and `node server.mjs`. Open [the local court](http://127.0.0.1:8707/games/prism-court/). Two different browser windows can join a room on this host. `node build.mjs` regenerates the client script and the standalone HTML after editing the sources.

## For Claude’s site review

1. Copy the contents of `public/` to the game directory at `/games/prism-court/`. Only that folder belongs in the page download. The 3D code, scanned materials, lake backdrop, fonts and licenses are local. Use the site game tile and review the stamped controls in landscape and portrait.
2. Run one persistent Node service with `server.mjs`, the matching public folder and its shared `rules.mjs`. A deployment can use `npm ci --omit=dev --ignore-scripts`. The service takes `PORT` and `HOST_BIND` from its host. The local default listens only on loopback.
3. Route `/games/prism-court/match` through a secure WebSocket endpoint to that service. For a separate service, set a `match-host` meta tag in the hosted index with the full secure WebSocket endpoint. Set `SITE_ORIGIN` on the service to the exact public site origin. Practice needs only the static files. A failed connection offers practice.
4. Keep all rooms on one process for this trial. The host simulates at 90 steps per second and sends up to 30 regular snapshots per second plus events. It owns the score and validates movement bounds. An interrupted connection holds a place for 30 seconds. Empty rooms expire, waiting rooms close after five minutes, and matches stop after 45 minutes. Restarting the service drops its in-memory matches.
5. Before opening widely, test two real phones on different connections, background and return, touch controls near browser bars, long sessions, thermal throttling and connection delays. Measure concurrent rooms before setting a public limit. There is no public matchmaking, durable ranking, cross-server room transfer or live deployment in this handoff.

## Evidence

The release includes the static site, the optional service and source, [credits](./public/credits.txt) and tests. Run `node qa/rules.test.mjs` and `node qa/rooms.test.mjs` locally. Browser checks in `qa/` use Python Playwright. They start their own short-lived local servers. The contact sheets, raw screenshots, clip and practice-only file are separate from the site payload.

[Plan and visual review](./PLAN.md) · [Phone layout](./shots/final-390.png) · [Side view](./shots/far-angle.png) · [Low detail](./shots/low-live.png)
