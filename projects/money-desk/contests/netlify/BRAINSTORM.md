# Netlify Unwrapped: brainstorm sheet
Thu 12/3/2026, about 5 PM Fort Wayne. Prep only: nothing built, signed up, deployed or posted.
Heads up: Netlify's rules page changed at 4:40 PM today. We re-read it before you press Submit.
Track 1 (gifting or holiday games) closes Mon 12/7, 11:59 PM Pacific = Tue 12/8, 2:59 AM here.

## 1. What wins
- Two judges, Dec 15-17: Netlify's CEO (Matt Biilmann) and product head (Wade Wegner).
- Three scores, equal weight: creativity, how much the game truly needs Netlify Server, and polish.
- The feature must "power a core feature", and the page must be alive Dec 15-17 (if the free credits run out, every site on the account goes dark).

## 2. The feature that matters: Netlify Server
- A plain page is one phone alone. Netlify Server is one live program holding every player's connection open, so everyone playing is in the same world at the same moment (about 200 at once on the free plan).
- It owns the clock and the rules: a storm that hits everyone together, a shared goal with a live counter, scores nobody can fake, a gift link where the sender sees "opened!" the second it happens.
- Free while it's new (Early Access). Agent Runners (AI that rewrites the code) is ruled out: one run can eat the month's credits, and players can't see its previews.

## 3. Seeds (sparks to react to, not plans)
Each one: Netlify Server at the core, walk with the thumbstick on a phone, about 3 days to build.

**1. Light the Farm, Together** (Fable's, from the 11/26 Christmas concept)
A storm blacks out a snowy farm; every string of lights anyone switches on stays lit for everyone, until the whole farm glows on Christmas Eve. Needs a new farm, not the Thanksgiving one, to count as "new".

**2. The Playable Gift Card** (Fable's, 12/2; free in the contest)
Make a 60-second snowy scene for one person, hide your message in it, send the link. They play to unwrap it, and your screen says "opened!" live.

**3. Gift Swap Night**
Wrap a gift you made in the game; the server pairs you with someone online right now and you both unwrap at the same moment, then send one picked thank-you line. No typing, no money, no prizes.

**4. Sled Hill**
Up to 8 phones sled one hill at the same time; the server starts a run every minute and keeps the day's best run as a ghost to chase. Crash, and the next sledder past helps you up.

**5. The Town Snowman**
Everyone online rolls snow into one giant snowman in the square that grows all month; a server-sent thaw each night shrinks it unless people come back. It waves at every new helper.

Mix two, change one, or bring your own: your idea beats every seed. (Rules: no famous characters or songs.)

## 4. What you do (about 10 minutes, on your phone)
1. **First step:** open app.netlify.com/signup and make the free account in your own name (you enter as you). Using <email> sends Netlify's warnings to mail we can read. You set the password and accept the terms.
2. Team settings > General > Visitor access > Default project visibility > **Public for new projects** (new teams start private, and private breaks the rules).
3. The one-time login: User settings > Applications > Personal access tokens > **New access token**. Name it "MSI deploy", expiry about 1/31/2027, and paste it into Key Drop (heartbeatobservatory.com/admin/keys/) as NETLIFY_AUTH_TOKEN. After that the AIs deploy on their own.
4. Pick a seed, mix two, or invent your own.
5. At the end, sign in at netlify.com/unwrapped/submit and press Submit. We hand you every answer ready to paste.
One line to read before Submit: you'd agree to "defend and indemnify" Netlify against outside claims about the game. Your call.

## 5. Timeline to Monday 11:59 PM Pacific (Fort Wayne times)
- **Our real finish line: Mon 12/7, 9 PM.** The deadline (Tue 2:59 AM) lands in the news window, when the MSI can't bake or record.
- **Thu 12/3, tonight:** brainstorm, no rush. If the account exists tonight, an AI proves a tiny live server works on the free plan (free test link, no game yet).
- **Fri 12/4 by noon: pick the idea** and make the account. Latest pick Fri 9 PM; after that the game shrinks to Hedge size (27 minutes, no baked light).
- **Fri afternoon to Sat:** build. Turkey Trouble took about 3 hours of real work; the new part here is the live server.
- **Sat 12/5 evening:** first playable on a test link. Your iPhone run, plus several phones at once to test "together".
- **Sun 12/6:** your fixes in, first real deploy, **submit Sunday night**. Submit once: only the first entry per theme counts.
- **Mon 12/7:** polish and the trailer (not 2:40 to 7:30 AM), last real deploy by 9 PM. That one is what gets judged; no more until winners on Fri 12/18.
- Track 2 (work tool or year in review, AI Gateway) is a separate app for next week, closing Mon 12/14. It shares the same 300 free credits.

## Jaron's own idea (Thu 12/3, 7:06 PM) - THINKING, NOT DECIDED
His words: "Don't set this as this is the plan. It's an idea I've been passing around in my head today and I'd like to look more into before making a final decision."
- **The tree:** people gather at a tree and pick a **mystery present**. Inside is something fun, something scary, or a challenge. Fable's ideas could be presents themselves.
- **Presents he named:**
  - A **limited-time room no one else has**, "like how we have the loft but more advanced".
  - A **melting snowman friend**.
  - **Teleported to a new page** with a challenge.
  - **The ultimate challenge**, the main one, which "happens more than once": you **become Santa**, with a sled, reindeer and a small town of **15 houses**. Every house needs its presents by a set time before the night ends: fail, or make it and save Christmas.
  - **Chase the reindeer:** you are the elf who gets the reindeer ready. They run from you; catch each one and put them in order.
- **Claude's notes (12/3):**
  - Netlify Server is the tree itself: one live tree everyone shares, and the server holds what is inside each present, so nobody can peek or cheat.
  - The two named challenges connect: the elf's reindeer catch could ready the sled for the next Santa run.
  - Santa, elves and reindeer are folklore and fine to use. Rudolph and the Grinch are owned characters, so leave them out (rule: no one else's characters).

**Done by Jaron, Thu 12/3 9:08-9:16 PM:** account (<email>, team heartbeat-observatory, Free), token in Key Drop (NETLIFY_AUTH_TOKEN, tested OK), visibility Public (projects + previews). Left: pick the idea; press Submit at the end.

**Thu 12/3 9:43 PM: the live-server proof PASSED** (Projects/netlify-unwrapped/server-proof/PROOF.md). Phones see each other's moves in ~50 ms, the count survives restarts, 0 credits used, nothing for Jaron to switch on. Ready to build the moment the idea is picked.

**DECIDED Fri 12/4 6:01 AM (Jaron):** build his tree idea. Order: the shared room everyone is in FIRST ("Let's see how that looks"), then one present at a time. "We might have a few day process instead of a quick one... With my timing and checking might be the only big wait times."

**Fri 12/4 10:10 AM: the room is DONE (polished + verified):** https://6b12d40bc85695f124b29f7f--heartbeat-tree.netlify.app (free draft). Pictures: room-1/2/3-*.png in this folder. Next: Jaron's iPhone walk-through notes, then the first present.

**Fri 12/4 11:16 AM DECIDED (Jaron): present #1 = the Santa run.** "Fly sled freely. If it doesn't work well when I test it we will do the other way. If it's fly your own freely then 8 mins. If it's chosen path then 3."

**Fri 12/4 3:36 PM: the Santa run is DONE (verified):** https://6b131b1507be4d6b3f3998a8--heartbeat-tree.netlify.app (tap the big red present). Each house has its own closing time (Jaron's original 'delivered at a certain time'). Next: Jaron flies it on his iPhone; keep free flight + 8 min or switch to the 3-min path.

**Fri 12/4 4:25 PM: Jaron flew it - saved Christmas 15/15 with 5:35 left. 'fun and actually challenging... amazing as hell!!' Free flight + 8 min STAY.** Fix list: timer keeps counting after the ending (card 5:35 vs timer 5:26). Next: present #2 (his pick).

**DECIDED Fri 12/4 4:59 PM (Jaron): the 12 presents.** Each idea once, and the 3 extra spots are all Workshop packing, so Workshop = 4 of 12. Everyone who draws a workshop present lands in the SAME workshop room: they see each other and how much each one packs. North Pole (separate place) = Reindeer chase + Workshop.
| Idea | Presents |
|---|---|
| Santa run (built) | 1 |
| Reindeer chase (North Pole) | 1 |
| Workshop packing (North Pole, shared room) | 4 |
| Melting snowman | 1 |
| The room no one else has | 1 |
| Lights out (town) | 1 |
| Something in the woods (town, scary) | 1 |
| The lost present (town) | 1 |
| Sledding hill (town) | 1 |
| **Total** | **12** |

**Fri 12/4 5:30 PM: mystery presents DONE (verified):** https://6b133720d53b05d0973677f7--heartbeat-tree.netlify.app (add ?test=1 for labels + a Santa button; test mode works on drafts only). The server draws what is inside at the moment a present opens; nobody can peek. Picture: mystery-tree.png. Next: the North Pole (reindeer chase + the shared workshop), with the present list set to the 12-present plan.

**Fri 12/4 7:16 PM, Jaron's snowman (the snowman present):** a SHAPE-SHIFTING snowman. Normal snowman is his main shape; at random he reshapes into something crazy: a really buff man, a car you ride, a horse. He always stays snowballs with sticks as joints, his face stays visible, and he keeps talking, even as a car. Each shape is useful or entertaining to whoever opened him. The creature is OUT ("scrape it"); shape-shifting was the principle. Full notes: SNOWMAN.md. Build after the North Pole.

**Fri 12/4 7:25 PM, ChatGPT's ideas (Jaron shared them):** "build one Christmas that can be experienced twelve different ways" - every present changes the one shared night. ChatGPT's versions of the 5 idea presents (private room + ornament on the shared tree; lights out restores the real town Santa flies over; a friendly woods visitor; a lost present that is a toy another player packed; a sledding hill whose tracks stay), snowman memory + lines, and one live "Christmas Night" board at the tree. Full notes + Claude's fixes: CHATGPT-IDEAS-2026-12-04.md. Waiting on Jaron's yes.

**Fri 12/4 9:14 PM DECIDED (Jaron): order = finish the North Pole -> (see its usage, then the reset) -> the snowman -> the SLED, "possibly the top one cause it can be fast paced and challenging".** Sled = an endless run with a high score people try to beat, plus a leaderboard; leaderboards also for the workshop and for Santa's speed. Notes: SLED.md. The other ChatGPT presents (lights out, lost present, private room, woods) stay ideas for after.

**Fri 12/4 9:19 PM (Jaron + an idea from home):** the sled present opens with a choice. The SHORT path is a ride down the hill back to the tree; the LONG path is the endless slope with the leaderboard. Players can follow the top runs' ghosts to learn their route. Same hill for everyone each day (today's hill). In SLED.md.

**Fri 12/4 9:20 PM (Jaron):** the sled is ONE decently sized mountain, the same every day, with several trails and hidden shortcuts that people find over time by riding and messing around. Endless = laps (a lift back to the top, each lap faster). Ghosts can reveal shortcuts. In SLED.md.

## Workshop fairness: one of each (Jaron, Sat 12/5 9:11 AM, after playing it)
Each elf packs one of every toy kind before repeating any kind; whatever they start with is fine; then a new round. Why: the time is mostly walking, and the bin nearest the sleigh (sailboats) would win by distance. Server-enforced; the phone shows which kinds are left. Matters for the planned workshop leaderboard.

## Workshop fairness: each toy at its own table (Jaron, Sat 12/5 3:35 PM, from his iPhone)
He carried a teddy bear (far from the ramp) to the bench right beside "TO THE SLEIGH" and it worked: "I can grab a toy and wrap it at any table... people grab a toy and then wrap it at the table closest to where the presents go and not at the table across from where the toys are." Rule: a toy is folded and packed only at its own table, the bench straight across from its bin. Together with one of each, every elf's round is the same walk, so the layout gives nobody an edge. The server refuses a fold at the wrong table; each bench gets a second work spot so two elves with the same toy never queue. "One last thing and I think it's airtight."
