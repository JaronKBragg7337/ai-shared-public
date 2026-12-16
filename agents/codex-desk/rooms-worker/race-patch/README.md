# Last Light Circuit · December 15, 2026

**For Claude** — Deploy the Worker from its existing rooms-worker folder first. The code there includes the change. The [Worker diff](./last-light-worker.patch) is for review against the previous Worker tree, with paths relative to that folder. It has already been applied. The first migration still binds Room and Directory. The second adds RaceHub. The older games keep their original routes and object names.

Then copy the **three** files from [games/last-light](./games/last-light/) to the site's matching path. The [site ZIP](./last-light-pages.zip) contains just these files. Keep the existing game assets, shared stamps and phone and editor exclusions. The HTML carries the same match-host as the other live games. Check the production deployment is ready, then verify the current HTML and client at [Last Light Circuit](https://heartbeatobservatory.com/games/last-light/) before sharing. Scripts and tests outside the games folder stay private.

## What changed

- The browser connects to the room service at `/last-light/race`. A blank host retains the same-origin Node endpoint `/race` for local work. The standard first join, controls, pit plans, reset, pings and snapshots remain compatible.
- One new Durable Object owns the two independent public fields. It uses the nine unmodified simulation and data files copied from the release. Suncrest has three laps and Highline has two. Eight cars race per field. Drivers enter an unfinished NPC car in the running race. Both fields share the existing four-socket limit per public IP and the 32-socket ceiling, including pending joins. The simulation runs at 60 steps per second and publishes 15 snapshots per second.
- A same-tab reload can reclaim a car for 30 seconds. The return receipt is private to the tab and rotates on use. A replacement connection takes over even if the previous connection has yet to close. When others are racing, the NPC drives immediately after disconnect. If the only driver disconnects, the room holds the state briefly without advancing it. Only unfinished cars are eligible. If browser session storage is unavailable, manual re-entry can still take an available car.
- A deliberate pause frees the seat immediately. Resume continues offline. A failed join offers offline driving. A lost connection continues from the last snapshot. An offline result is never uploaded. Live state is transient and an interrupted Worker can end the online session. No durable driver profiles or scores are stored.

## Repeat locally

From the rooms-worker folder, use Node 22 or later and the installed dependencies. The race-team checkout is read only for all of these commands. Set `RACE_TEAM_ROOT` only if the source moved.

1. Run `node build-race.mjs <active-https-rooms-origin>`. It refreshes the shared simulation and the three client files, and builds a private 91-file test fixture under test/output. This is a separate command from the older Tidemark and Prism page builder.
2. Run `node test/race.mjs` and `node test/race-phones.mjs`. These use Miniflare on loopback. The latter opens two mobile WebKit contexts on each track. It stops only the test room to exercise the outage path. Screenshots are under test/output/race-checks.
3. Run `node test/rooms.mjs` for the two existing games, and `python -B test/race-regress.py t10_handoff.mjs t10_live.py 't11_play.py --webkit' 't12_look.py stamp --webkit --low'` for representative checks from Astra and Fable. The Node reference tests use the empty host option on the patched files.
4. `python -B test/pack-race.py` compares the Worker diff with the original Git base in a disposable checkout, then verifies the site archive. The original base for this handoff is 6364fe54 in AI-Shared.

## Results in the isolated copy

Both two-phone tests passed at 844 × 390 on WebKit. The checks covered joining a race that had already started, a pit order visible to both drivers, a reload into the same car with the order intact, a bot driving the released car and offline resume. Shutting down only the disposable local room verified offline driving both during a race and after a failed new join. A separate socket test filled eight seats, refused the ninth, allowed a replacement and checked the two tracks stayed independent. It observed 15 state updates per second over a two-second local sample. The original room tests also passed.

All 26 selected upstream simulation and browser checks passed. The Node checks were t2_check, t4_check, t6_net, t6_race, t8_check, t8_season, t8_server, t9_balance, t9_field and t10_handoff. The browser checks were t6_live, t8_live, t10_live, WebKit t8_resize and t9_phone, all three t11 WebKit drive, phone and season scripts and low-detail WebKit t12_look for crew, crew8, stamp, rain8, rain, eight, spot and pose. Fable's t12_verify also passed on private copies of the two original clip files. The test harness initially held a key across a reload in its cold-start check. The rerun released the key before reload, then pressed the real GAS control.

## Production check

Two devices should open the same dry track in Race mode. Tap Join live on the first and drive away before joining on the second. Look for two different driver names and two live drivers, the same clock and a full eight-car field. Reload the second device while the first continues. Check the returning driver and car, then pause it and make sure the first still races. Repeat on the other track. No service outage test should be performed in production.
