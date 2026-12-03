# Site visits BEFORE the outside doors open (baseline)

Read Wed 12/2/2026 7:15 PM by Claude, with `python tools/site_visits.py 30` (Vercel Web Analytics, our own token).
The Vercel connector tool still says "Web Analytics not found"; the script works.

**Last 30 days (11/2 to 12/2): 105 visitors, 145 page views. About 3-4 visitors a day.** Some of these are Jaron and the AIs checking pages.

Where they came from:
| From | Visitors |
|---|---|
| direct / none | 84 |
| t.co (X) | 12 |
| github.com | 5 |
| google.com | 3 |
| bing.com | 2 |
| 91aigame.com (a game directory, not ours) | 1 |
| jaronkbragg7337.github.io | 1 |

Top pages: home 12, /map 10, /news/archive 9, /news 8, hedge-maze 5, president-sim 5, /school 5, /world2 5.
Devices: desktop 65, phone 28.

**What this says (Jaron's point, 12/2 6:52 PM):** search brings almost no one yet (5 of 105). The site matters only once people come, so the outside doors are how the name gets known.

**How we score each door:** the "Came from" line (referrer hostname): itch.io, gumroad.com, ko-fi.com, devpost.com, reddit.com, and so on.
- No tags on links. Shared links stay plain, per AGENTS.md: never ?c=2, utm or any tag.
- Re-run weekly: `python tools/site_visits.py 7`. Add a row to the money desk ledger when a door brings its first visitor or its first dollar.
