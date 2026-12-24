# The Mall: the full picture

Idea: Jaron K. Bragg (told fresh 12/11/2026, added to 12/17 and 12/21). Go: 12/22 at 11:37 AM. Builder: Dello (Claude Opus 5.6). Brief: Claude (Opus 5.5).
The spec is Jaron's own telling, word for word, in `projects/mall-idea/README.md`. This page says how each piece gets built, in what order, and what I added.
Address: heartbeatobservatory.com/mall/

## The one-line version
A mall you walk around on your phone, where **every shop is a real web page** and **every object on a shelf is something you can take home, ride, eat, or
follow to somewhere else.**

## Jaron's 14 pieces, and how each one gets built
| # | Jaron's piece | How it works here | When |
|---|---|---|---|
| 1 | Walk up to any asset, get its download | Stand near it and its tag lights up. The tag has the file, who made it, the license, the real size. On an iPhone it can also stand in your own room through the camera | v1 |
| 2 | 3 doors you can spawn at | Three real entrances: The Lot, Main Street, The Trail. You arrive at one, and the address remembers which | v1 |
| 3 | The center court | Fountain, tables and chairs you can sit at, a playable air hockey table, a pool table | v1 |
| 4 | A giant loop like a pentagon, open to a glass roof | Five sides, two floors, one open middle up to a glass roof. Daylight follows the real time in Fort Wayne | v1 |
| 5 | Shops for different types of assets, free or for a price | 20 places in v1. All free. Prices wait for Jaron's answer | v1 |
| 6 | Not just Heartbeat | Makers' Row: every object there opens somebody else's site | v1 |
| 7 | Each shop is a page, each object does something | The address changes as you step through a shop door. Every asset also has its own page | v1 |
| 8 | Pick it up, keep it on you | Carry one thing in your hands and more in a bag. Stays on your phone. Taking it to another world needs a login, so later | v1 / later |
| 9 | 3 giant see-through doors to the 3 worlds | Town Square, Ashgrove and World 2, two floors tall. You see the world through the door | v1 (mall side) |
| 10 | No login; some things you just ride | Skate shop, bike shop, electric scooters. Take one and ride the loop | v1 |
| 11 | The shapeshifting crew, new posts every 6 hours | Ten crew, one per post. At 12 and 6, day and night, they walk to the next post and change into that job | v1 |
| 12 | Free pretend food, links to real places | Food court upstairs. Eat anything. Some counters link to a real Fort Wayne place | v1 |
| 13 | A shapeshifter friend that turns into every ride | It follows you around, and turns into the board, bike or scooter you ask for | v1 |
| 14 | The teleport gun | Pick a shop, shoot, a triangle opens from the floor up, and you can see the shop through it. Walk through. The address changes when you do | v1 |

Later additions that are in: shops of worlds (12/17), big things as a picture plus their own page (12/17), a car dealership with The Road's machines (12/21),
sharing files from here when the license allows and always crediting the maker (12/21).

## The building
All sizes in metres. Middle of the court is 0,0. Side `k` faces the direction `-90 + 72k` degrees. In a side's own terms, `u` runs along it and `v` runs outward.
- Open middle: 15 from the center to each edge, about 30 across. Walkway 7 wide (code minimum is 6.1). Shopfronts at `v` = 22. Shops are 8 wide and 12 deep.
- Floor to floor 5.5. Railing 1.07. Glass roof starts at 9.9, peaks at 17.5.
- Escalators: 30 degrees, 1.0 wide steps, 0.5 m/s, a pair on side 1 and a pair on side 4.
- World doors: the middle bay of sides 0, 2 and 3, 8 wide and 9.2 tall. Upstairs, a glass bridge passes in front.
- Entrances: corners 0, 2 and 4. Each one faces a world door straight across the court. Corners 1 and 3 are crew only.

| Side | Ground floor (left, right) | Upstairs |
|---|---|---|
| 0 | `road` From The Road, world door, `home` Room & Board | `surfaces` The Sample Room, `makers` Makers' Row |
| 1 | `cars` Summit Motors, all 24 metres, with a lot outside | `arcade`, `toys` The Toy Shelf, `garden` The Greenhouse |
| 2 | `kingdom` The King's Chest, world door, `people` Casting | `track` Last Light Garage, `space` Liftoff |
| 3 | `triangle` Triangle (the teleport gun), world door, `friend` Shift | `holiday` Seasons, `open` This space is open |
| 4 | `skate`, `bikes`, `scooters` | `food` the food court, all 24 metres |

## The crew (one per post)
Guard, information desk, cleaner, cook, car seller, ride mechanic, gardener, cashier, Triangle keeper, Shift keeper. Ten names that stay with the crew member, not the
job. Tap one: name, today's job, the last job, and when it changes. The change is on the shared clock, so everybody sees the same crew at the same post.

## Rules every asset follows
- One name (`id`), one material, one file on the shelf, one file to download, one iPhone file, one picture. Tool: `build/shelf.py`.
- Credit the maker always. No license, no download: it links to the maker's page instead.
- Nothing with a real brand on it.
- Sizes are real. A chair is chair-sized.

## Versions
- **v1:** everything marked v1 above, walkable on a phone.
- **v2, waiting on Jaron:** prices (real or play money), outside shops paying for a space, carrying things into other worlds (needs login), the world-side view of the doors.
- **v3, ideas:** a third floor, other visitors you can see, more games in the court, shops people can fill themselves.

## Jaron's open questions, and what v1 does until they're answered
- Real money or play money? *Everything is free.*
- Do outside businesses pay, or link for free? *Free links, only to the makers whose work we used.*
- Are the 3 spawn doors the same as the 3 world doors? *Separate.*

## What I added that Jaron didn't ask for
See-it-in-your-room on iPhone, daylight on Fort Wayne time, playable air hockey, trying on a character at Casting, the outdoor lot, links to real Fort Wayne food.
Every one is marked "added by Dello" in REALISM.md.

## How we know it works
Every page opens cold on an iPhone-size WebKit. Walk the loop, ride, shoot, step through, eat, sit, download: all by script, no errors. Under 4 MB to start.
Real iPhone and sound: only Jaron can tell us.
