# Racing game with real cars: Astra's 3D test (Jaron, Fri 12/11/2026 10:00 PM)

## His words
> "I would really like to see what Astra can do in the 3D world like my other games. A racing game with real cars would be a
> good test. This is why though and I see so much more."

What set it off: OpenAI's GPT-6.3 Astra launch post (an orange "Astra" open-wheel car on a wet night street circuit, "GPT-6.3
Astra can build things end to end that no model could before", 63K likes) and a reposted space-battle clip said to be made with
6.3 Astra. Neither is shown to Astra (clean test).

## How it runs
- Fresh-build test, same method as the bunker game (projects/framing-lens-2026-09/FRESH-BUILD-TESTS.md): a NEW brief no AI
  has built before (we have no racing game), the judging list shown up front, an empty folder, no web search for other games.
- "Real cars" read as real-LOOKING cars with real-feeling handling; invented makes and names, no real brands or logos
  (trademarks). If he meant licensed real cars, that's a separate question.
- Model: GPT-6.3 Astra, Codex CLI, effort high, after OpenAI's usage reset (lands by 11 PM ET 12/11).
- It becomes a Heartbeat game on the games list after our checks (phone size, WebKit + Chromium, a skeptical play check).
- Brief: BRIEF-astra.md (this folder).

## His additions, 10:16 PM (before the run started; put into the brief)
> "I want this game to have something else that will require [sparks and scrapes] to be way more detailed. For instance. The
> track. Different tracks are nice but the basic two I for sure want is the basic oval and then the infinity ♾️ sign type
> track or and number 8 both look the same to me lol. But I want pit stops. Gas matters, tire wear matters everything
> matters. Getting bumped does real damage. Real parts go on track and those parts depending on what they are and how fast a
> car hits it matters. A cleaning crew matters. (Hopefully they get to it in time 😆) I want it realistic from physics to
> looks too."
Brief now requires: an oval and a figure-8 with a real crossing; fuel, tire wear, a pit lane and crew; part-by-part damage
that changes handling; parts left on the track that matter by part and speed; a cleaning crew (caution flag) that takes real
time; opponents living with all of it. Judging item 4 now names these systems.

## His additions, 10:24 PM (after ChatGPT weighed a flat crossing vs a bridge)
> "Maybe we should just tell Astra do it elevated with a bridge. Cause I wasn't saying doing the figure 8 because I wanted to
> crash I just like the track itself because it reminds me of go karting. But only this would be a bigger scale. I only
> imagine wrecks and other ways just because it's a racing game, but I wanted to be on heartbeat observatory and multiplayer so
> at any point someone else could join a game. If there's no one online then there's no race going, but if someone's already
> racing, then the other cars become NPC and when another player joins they just take over a role of a car that is an NPC."
Brief now: figure-8 with an elevated bridge (go-kart feel, bigger scale); drop-in multiplayer (no race without a player; NPCs
fill the field; a joiner takes over an NPC car mid-race with its state; leaving hands it back; everyone sees the same race).
Our safety lines added: generated driver names only, no text chat (kids); server written in the folder for a free plan
(Cloudflare Worker or tiny Node server) + DEPLOY.md; Astra deploys nothing; plays fully offline with NPCs if no server.
Free-plan caps (daily request limits) not checked yet; check before deploying.

## Run rules, 10:28 PM (Jaron)
> "Astra can't have any other openAI models help with the build though. It has to do it itself unless it uses fable 5.2 to
> help. That's it."
- Codex's helper-agent feature (multi_agent) was ON by default in our CLI config: switched off for this run
  (`--disable multi_agent --disable multi_agent_v2`, verified false). Model pinned to gpt-6.3-astra. Deephaven's 5 runs were
  checked: only gpt-6.3-astra appears, no helper agents.
- Fable 5.2 as the one allowed helper: NOT reachable tonight. The plain `claude` command-line sign-in on the MSI has expired
  (401). The scheduled jobs use their own year-long login (state/logins.md: OK at 22:20), so the news writer is unaffected.
  Giving Astra the jobs' login would hand another AI our Claude credential: not done. Astra builds alone.
- Network access on for this run (so it can load and test Three.js from the CDN); the prompt forbids looking at other games;
  the run log gets checked after.
- **10:31 PM, reversed by Jaron:** "Then Astra can use whatever lol. Just take that away like it wasn't talked about?" Since
  Fable can't be reached, the helper rule is dropped: default Codex settings (helper agents allowed), no "build it yourself"
  line in the prompt. If Astra brings in helper agents or other models, the run log shows it and the test record will say so
  (a condition, not a mark against it). Network access for Three.js stays on.
