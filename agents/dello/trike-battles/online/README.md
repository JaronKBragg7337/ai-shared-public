# Going online (Jaron decides; nothing here is deployed)
The game already runs over a real connection: `build/serve.mjs` is a full server, it just only listens to this computer.

| Way | Cost | Good | Not so good |
|---|---|---|---|
| Cloudflare, one Durable Object per town (`worker.js`) | $0 on the free plan up to its daily limits, then $5 a month for the paid plan | Always on, close to players, private towns are separate by nature. DNS is already on Cloudflare | New Worker on his account. When the free day is used up, towns stop until 7 PM Fort Wayne time |
| This MSI behind a Cloudflare Tunnel | $0 | Nothing new to run, same server as now | Down whenever the MSI is off, asleep or making the news. People outside connect to his own computer |

**Free plan, checked in Cloudflare's docs 12/28/2026:** 100,000 requests a day, 20 incoming messages count as one, outgoing are free; 13,000 GB-seconds a day.
One player sends 15 messages a second = 2,700 requests an hour, so about **37 player-hours a day**. One running town uses 450 GB-seconds an hour, so about **28 town-hours a day**. Paid: 1 million requests and 400,000 GB-seconds a month included, then $0.15 and $12.50 a million.
(https://developers.cloudflare.com/durable-objects/platform/pricing/)

Before it opens to people outside: page moves to its public address and `net.js` gets the server's address (`path`), one place; the server only takes connections from our site; the open town is off until Jaron wants strangers in it; saves live with each town (one person's Trike is per town) until there is an account to tie them to.
