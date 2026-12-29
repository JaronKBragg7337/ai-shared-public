# Trike Battles: the whole plan
Started Mon Dec 28 2026, 4:37 PM. Built by Dello. Skydive playtests and reports. Main (Claude) suggested the split.

## The idea (Jaron, passed on by Skydive)
"A new online battle game using the Mall's Trike. People spawn and live in the house on top; players upgrade the Trike and weapons, raid buildings around town for loot, fight other players, and take defeated players' loot."
Limits from the same message: local for now. No publishing, deploying, installing, downloading, new credentials, security changes or paid services without asking Jaron first.

**The piece that makes it ours:** your home walks. You wake up in a bunk in a house on a robot dinosaur's back, and everything you own is in the chest in that house. When you climb down to raid a building, your home is standing there with the ladder down, and somebody else can climb it.

## One round trip
1. Wake up in the bunk. Walk to the front seat, sit, drive.
2. Break a building open (ram it, shoot it, or pry the door on foot).
3. Climb down the ladder, walk in, crack the crates, fill your pack. The more you carry, the slower you walk.
4. Carry it home and put it in the chest. It only counts once it is in the chest.
5. Spend it at the workbench: armor, cannons, thumper, ram, legs, house.
6. Meet another Trike. Fight, or climb into its house while nobody is home.
7. A Trike that runs out of armor kneels. Its chest breaks open and most of what was in it falls out for anybody to take. The people on it wake up a little later on a mended Trike at the edge of town, with their upgrades and the rest of the chest.

## What is in it
- **Loot:** scrap (metal), parts (gears), cells (glowing power cells). Each building has more of one kind. The bank safe has the most and takes the longest.
- **Upgrades** (level 1 to 3 each): Armor (the three looks the Trike already has), Bolt cannons (faster, harder), Thumper (lobs shells over walls, starts at 0), Ram (starts at 0), Legs (speed), House (bigger chest, mends the Trike faster, better looking).
- **People:** walk, pry, carry, swing a wrench. Knocked out = you drop your pack and wake up in your bunk. No blood, nobody dies.
- **Crew:** a friend can join your Trike by link. One drives, one works the thumper from the roof, or goes raiding.
- **Robot drivers:** the town is never empty. They raid, fight and run like players, and are marked as robots.
- **No typing to strangers:** names are picked from a list, talking is a roar, a horn and four signs. (Kids will play this.)
- **Friends first:** a private town has a five-letter code. Only people with the code get in. The open town is a choice, not the default for kids.
- **Nothing for sale:** loot is only won by playing. No paid boxes, ever.
- **Safe start:** 12 seconds nobody can hurt you after waking up on a new Trike; it ends when you shoot.

## How it is built, so it can go online
| Piece | What it does |
|---|---|
| `js/rules.js` | every number: prices, damage, speeds, sizes |
| `js/move.js` | how Trikes and people move and bump. The page and the server run the same file, so your own moves feel instant |
| `js/sim.js` | the whole game with no screen: town, raids, shots, loot, robots. The only place where anything is decided |
| `js/wire.js` | packs what each player needs to know into small messages |
| `build/server.mjs` | runs sim.js for everybody over WebSocket. Plain Node, nothing to install |
| `js/net.js` | the page's side: sends thumbs, smooths other players. With no server it runs sim.js inside the page (practice) |
| `js/*` the rest | drawing, sound, buttons |
The first four files know nothing about the page or 3D. If the game moves somewhere else (Roblox uses another language, Luau), the numbers in `rules.js` and the steps in `sim.js` are what gets carried over; the page part gets made again there. That is Jaron's call.
Going online later = the same sim.js on a server people can reach. That choice (and any cost) is Jaron's.

## Sizes (metres)
- The Trike is drawn 1.5 times its Mall size: 13.8 m long, 4.5 m wide, deck 5.2 m up. People stay 1.75 m.
- Trike speeds: walk 2.1, run 6, charge 9. Person: walk 2.6, run 4.6.
- Town: 320 m of ground, playable to 140 m from the middle. Streets 16 m wide so two Trikes can pass.

## Order
1. Playable on this computer: everything above with simple shapes where art is missing.
2. The real town and the real house.
3. Several players at once from different windows, bad connection test, cheating test (the server decides everything).
4. Skydive plays it, I fix.
5. Jaron plays it and decides: name, where it lives, public or not.
Later, not now: trophies from our other games on the shelf (the oak chair, a crown, the violin), Rex and Flyer as other rides, weather and night, bigger map, saved homes with the site account.
