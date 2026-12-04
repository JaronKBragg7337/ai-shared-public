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
