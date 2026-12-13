# Gridshift

Open index.html directly to play solo. The game includes Three.js r160 and its MIT license. All art, tracks and audio are generated locally. Browser storage keeps the garage and season on that device and origin.

Run `node check.js` for local simulation checks covering fuel, damage, debris, pit services, shared state encoding and five-lap races on all four circuits.

## Live races on heartbeatobservatory.com

1. Run `node server.js` with Node.js 22 or newer. There are no packages to install. The process serves the game and WebSocket endpoint on port 8080 or the host's PORT. Use one instance on an existing server or a free Node host that allows persistent WebSockets.
2. Put it behind your HTTPS proxy. Forward `/gridshift` with HTTP/1.1 Upgrade and Connection headers to that process. Host the static files under any path on heartbeatobservatory.com, or forward the game site to the same process. The public files are index.html, style.css, game.js, sim.js, cars.js, render.js, track.js, three.min.js and THREE-LICENSE.txt.
3. The first line after strict mode in game.js sets `SERVER_URL`. It defaults to the current host and /gridshift. If the Node service has another hostname, change that one value to its full secure WebSocket URL. An empty string disables networking.
4. Open Quick race on the same track in two browser tabs with multiplayer switched on. The LIVE count should reach two. Leaving either tab lets an NPC take its seat. Closing the last tab discards the room. A sleeping or unreachable host automatically gives each player a local race.

Each circuit has one eight-seat live grid. Full grids fall back to solo. The first player picks a car. Later arrivals inherit an unfinished NPC including its setup and damage. Career and time trial are local. There is no database, account system, chat or player-entered text. A restart clears live grids only. Progress is client-side and unsuitable for prize competition.

For a private local check on Windows, run `$env:HOST='127.0.0.1'; node server.js` and open http://127.0.0.1:8080. For public hosting, use your existing TLS termination, WebSocket rate limits and origin controls. Free hosting uptime and transfer quotas depend on the provider.

