# Netlify Unwrapped: the Netlify side (read live from netlify.com and docs.netlify.com, Thu 12/3/2026 ~4:45 PM Fort Wayne)

Prep only. Nothing was signed up, deployed or posted. The rules summary lives next door in `../netlify-unwrapped.md`.

## The short answer

- **For Track 1 (holiday game), use Netlify Server.** During Early Access its compute is free. It holds live WebSocket connections, and it is the newest thing Netlify is showing off. A live, shared multiplayer game is what it was built for.
- **Skip Agent Runners as the game's core feature on the Free plan.** The Free plan allows 1 run at a time. One run "can use most of your available credits". Previews are private by default. The API can't publish to production yet. Every change would wait for Jaron to press Publish, which is an approve button.
- **The real limit is credits, not features.** The Free plan has 300 credits a month with a hard stop. If they run out, **every site on the account shows "Site not available"** until the month resets. The rules say a credit pause doesn't disqualify the app, but judges (Dec 15-17) would see a dead page.
- **What Jaron does:** (1) make a free account, (2) turn on public-by-default, (3) make one access token and paste it into Key Drop, (4) press Submit at the end. After that, an AI can deploy from the MSI without him.

---

## 1. What each product is, what it costs on Free, its limits, and quickstarts

### Credits on the Free plan (applies to everything below)
- **300 credits a month, hard limit, no top-up.** The month starts on the day the team account opens. If he signs up 12/3 or 12/4, those 300 credits must last the whole contest through 12/31.
- **When credits run out, every site on the team pauses** and shows "Site not available". No new production deploys are possible until the reset. Netlify emails at 50%, 75%, 90% and 100%.
- Costs:
  - Production deploy: **15 credits each**, so 20 production deploys use the whole month.
  - Deploy Previews and branch deploys: free. Failed deploys and rollbacks: free.
  - Bandwidth: **20 credits per GB**.
  - Web requests: 2 credits per 10,000.
  - Compute (functions, Agent Runners, database): 10 credits per GB-hour.
  - AI use (Agent Runners and AI Gateway): **180 credits per $1** of model cost. All 300 credits is about $1.67 of AI.
  - Forms: free.
- Hackathon entrants get no extra credits. Credits are only a prize (they go to the submitting team and expire 1/31/2027).

### Netlify Server (Track 1)
**What it is:** a long-running Node.js backend for the project. Netlify starts it, scales it and stops it. Unlike a function, it stays alive between requests. It handles many requests at once, keeps state in memory (caches, game rooms) and **holds WebSocket and Server-Sent Events (live stream) connections open**. It is in **Early Access**, which covers credit-based plans, the Free plan included. The docs list no opt-in step. That isn't verified until our first deploy.

**Cost:** "Netlify Server is free to use during Early Access." The two future meters (memory GB-hours and CPU vCPU-hours) aren't charged yet. Requests to it still count as web requests (2 credits per 10k), and bandwidth still counts.

**Limits on Free:**
| Item | Free plan |
|---|---|
| Instances | **1** (Pro: up to 3) |
| Instance size | `small` only: 1 GB memory, 1 shared vCPU, 512 MB temp disk |
| Requests at once | 32 per small instance; more get a 429 error |
| WebSockets | "a couple of hundred per instance", counted apart from requests. With 1 instance that is about **200 players connected at once**. |
| Longest request or connection | **30 minutes** (2 hours on Pro). WebSockets and live streams are cut at 30 min, so the client must reconnect. |
| Time to first byte | 20 seconds, including a cold start |
| Idle stop | Stops after **5 minutes with no requests**. Open WebSockets keep it awake. |
| Instance lifetime | Replaced every **8 hours** even when busy |
| Shutdown | Open work gets up to 90 s to finish |
| Outbound idle connection | Closed after 60 s with no data |
| Regions | `cmh` (Ohio, the default, close to Fort Wayne) or `fra` |
| Node.js | **24 or newer**, or the deploy fails |
| Frameworks | Next.js, Astro, Nuxt, SvelteKit and similar **don't run on Server yet**. Use a plain static frontend (vanilla or Vite) plus the server. |

**What this means for a game:**
- With 1 instance, every player really is in the same room. No syncing between servers is needed.
- Memory is wiped on every idle stop, deploy, or 8-hour swap. Save anything that matters, like gifts, scores and the town state, to **Netlify Blobs**: key/value storage, `npm install @netlify/blobs`, `getStore({ name, consistency: "strong" })`. Blobs isn't listed as a separate credit meter. Load the saved state back in `onStart`.
- **Don't** use Netlify Database as the game's store on Free (see the Database section for the cost).
- Static files are served before the server. Keep the game files in the publish folder and put the server on `/api/*` and `/ws`. Don't add a catch-all `/* /index.html 200` rewrite, because it would swallow the server's paths.

**Quickstart (from docs.netlify.com/build/server/get-started):**
1. `npm install @netlify/server` (plus `@netlify/blobs`).
2. Create **one** entry file: `netlify/server/index.ts` (or `.mts`, `.js`, `.mjs`). A second one fails the build.
3. WebSocket handler pattern (from the docs):
   ```ts
   import { upgradeWebSocket, getWebSockets, onShutdown } from "@netlify/server";
   export default async (req: Request) => {
     if (req.headers.get("upgrade") === "websocket") {
       const { socket, response } = upgradeWebSocket(req);
       socket.onmessage = (e) => { /* game logic; broadcast with getWebSockets() */ };
       return response;
     }
     return new Response("Not found", { status: 404 });
   };
   onShutdown(() => { for (const s of getWebSockets()) s.close(1012, "Server restarting"); });
   ```
   The client should reconnect on close: right away on code 1012, otherwise after 1 s.
4. Optional config, either in the entry file (`export const config = { path: ["/api/*", "/ws"], region: "cmh" }`) or in `netlify.toml` under `[server]`.
5. Test locally with `netlify dev` (CLI 27.17.0 or later). It runs the server next to the frontend and restarts it when files change.
6. Deploy with `netlify deploy` (CLI 27.17.0 or later). Netlify finds `netlify/server/` and bundles it. Every Deploy Preview gets its own copy of the server.
7. To send work after a response, use `context.waitUntil(promise)`. A bare `setInterval` does **not** keep the instance awake.

### Netlify Agent Runners (Track 1's other choice)
**What it is:** AI coding agents that edit **your Netlify project's code** in Netlify's cloud. The agents are Claude Code, OpenAI Codex, Google Antigravity, Meta Muse and OpenCode. Each run is either **Build** (changes code and makes a Deploy Preview) or **Ask** (read-only answers). You start a run from the dashboard, the CLI (`netlify agents:create "prompt"`, plus `agents:list`, `agents:show` and `agents:stop`) or, since Nov 2026, the public API (`POST /sites/{site_id}/agent_runners`, with follow-up prompts, answers and a preview URL). It is a tool for building the site, not something that runs inside it.

**Cost on Free:** included, but every run burns AI credits (180 per $1) plus compute (10 per GB-hour). Netlify's own warning: "especially on a free plan, a single prompt can use most of your available credits." Publishing a run's result to production costs the usual 15 credits.

**Limits on Free:**
- **1 active run at a time** for the whole team (Personal 3, Pro 10).
- Runs that run out of credits are cancelled.
- The API **can't yet** open pull requests, commit, or publish to production. A person presses **Publish** or merges the pull request.
- Deploy Previews from runs are **private by default**, so players couldn't see them unless preview visibility is turned public.
- Git-connected projects must use GitHub.

**Quickstart:** project dashboard > "Build with an AI agent" > pick an agent > type a prompt > Build mode > **Run task**. Review the inline preview, then **Publish**, or open a PR if GitHub is connected. CLI: `netlify agents:create --prompt "..." --agent claude --project <name>` (the `--auth <token>` flag works without a browser login).

### AI Gateway (Track 2 backup)
**What it is:** call AI models (Anthropic, OpenAI, Gemini, Meta, TypeSafe, and many more through OpenRouter) from your Netlify code with **no API keys of your own**. Netlify fills in `OPENAI_API_KEY` / `OPENAI_BASE_URL`, `ANTHROPIC_API_KEY` / `ANTHROPIC_BASE_URL`, `GEMINI_API_KEY` / `GOOGLE_GEMINI_BASE_URL`, `OPENROUTER_*` and `NETLIFY_AI_GATEWAY_KEY` / `NETLIFY_AI_GATEWAY_URL`, so the official SDKs work as they are. This works in functions, edge functions, and Netlify Server too (the Server docs list it as "no setup").

**Cost on Free:** model cost × 180 credits per $1. Cheap models: `gpt-6-luna` and `claude-haiku-5-5` cost $0.10 per million input tokens and $0.50 per million output tokens. 1,000 short replies (about 300 in / 150 out) is roughly $0.10, or about 19 credits. Big models drain 300 credits fast.

**Limits:**
- Rate limit on Free: **90 credits per minute**.
- Input up to 200k tokens.
- **Needs at least one production deploy before it switches on.**
- No batch inference.
- Netlify's AI usage cap covers Agent Runners only, **not** AI Gateway. Our own server code has to cap calls, for example a daily counter in Blobs with a canned fallback line.

**Quickstart (docs "dad jokes" example):**
1. Run `npm install -g netlify-cli@latest`, then `netlify login` (or use a token).
2. Run `npm create vite@latest app -- --template react --no-interactive`, then `cd app` and `npm install`.
3. Run `netlify init`, then `netlify deploy --prod`. The first production deploy is required.
4. Run `npm install openai`. Create `netlify/functions/joke.js` using `new OpenAI()` and `client.responses.create({ model: "gpt-6-luna", ... })`, with `config = { path: "/api/joke" }`.
5. Test with `netlify dev`, then deploy again.

### Netlify Database (Track 2 backup)
**What it is:** a managed Postgres database built into Netlify. Every Deploy Preview and agent run gets its own copy (branch) of the data. Schema changes (migrations) live in `netlify/database/migrations/` and are applied on deploy.

**Cost on Free:** compute is **10 credits per compute-unit hour** (minimum 1 unit, and on Free also maximum 1). Bandwidth out is 20 credits per GB. Storage is free for now.
- The database sleeps after 5 minutes idle, and that 5-minute timer is fixed on Free.
- Free caps it at **48 compute units per database per month**, which is 480 credits and more than the whole 300.
- **Every hour the database is awake costs about 10 credits.** A busy public app that keeps it awake 30 hours uses all 300 credits and pauses every site.
- Other limits: 3 databases, 20 branches, 5 GB storage, 5 GB written and 5 GB out per month, and 3-day backups.

**Quickstart:**
1. `netlify database init`. It installs `@netlify/database`, lets you pick Drizzle or plain SQL, and writes a starter migration and sample data.
2. `netlify dev` runs a local Postgres.
3. Deploy. Netlify creates the database and runs the migration.

Or set it up by hand: run `npm install @netlify/database`, write a migration, then query it from a function. You can also start in the UI: Data & Storage > Database > "Create a database manually".

**Track 2 note:** both entries would share the **same 300 credits** if they come from the same team. For Track 2 on Free, AI Gateway with a cheap model and a hard cap is far safer on credits than Database.

---

## 2. What judges would notice: which primitive powers the game best

The rules say the primitive must "power a core feature, not just appear in the code". Judging gives equal weight to creativity, "how meaningfully and effectively the app uses its track's featured primitive", and polish. The judges are Matt Biilmann (CEO) and Wade Wegner (SVP Product).

**Pick: Netlify Server.** It is the Early Access thing Netlify most wants seen working, it is free to run during the contest, and a live multiplayer feature can't be faked without it. Ideas that use it, most visible first:

1. **One live shared world over WebSockets.** Everyone playing is in the same snowy place at the same moment and sees other players' sleighs, elves or snowballs move live. A corner tag shows "14 people here right now". On Free this is literally one server process with everyone in it, up to about 200 at once. Above that, show a "watch mode" that reads a CDN-cached state snapshot over plain HTTP, so nobody sees an error.
2. **The server as game master.** The server owns the clock and the rules: a storm that hits everyone at once every 10 minutes, a world goal ("everyone together wraps 10,000 gifts before Christmas Eve") with a live counter, and server-checked scores, so leaderboards can't be faked from the browser. State is saved to Blobs, so the world survives idle stops and deploys.
3. **Gift links (fits "Gifting" and the name "Unwrapped").** A player makes or wraps a gift in the game. The server saves it and gives back a short link. A friend opens the link and unwraps it, and the sender sees "opened!" live over the socket. Gifts are things players make. They are **never random paid prizes** (no loot boxes, P-0112). If names are asked for, add one line saying how they're used (a rules requirement) and keep them optional, first names only.
4. **Live leaderboard and ticker.** Server-Sent Events (or the same socket) push "Sam just delivered gift #4,812" to everyone.
5. **Optional extra: an AI voice for a game character,** called from the server through AI Gateway with a cheap model, a hard daily cap kept in Blobs, and canned lines when the cap is hit. It adds delight but isn't required. Track 1's primitive is Server, so the game must stand without it.

**Make the use obvious to judges:**
- Show live presence on screen.
- Add a small "How it works: powered by Netlify Server" card in the game.
- Put a plain one-liner in the form's "how you used it" box (for example: "Netlify Server holds every player's WebSocket in one shared live world and runs the game clock, gift links and server-checked scores").

**Why not Agent Runners as the core feature:**
- An "AI that rebuilds the game when players ask" sounds creative, but on Free there is 1 run at a time and one run can eat most of the month's credits.
- The previews are private, so players couldn't see the result.
- The API can't publish, so Jaron would have to press Publish every time.
- Running out of credits would pause the entry during judging.
- It would also only change code, not run inside the live game. Ruled out for Free.

**Budget sketch for a Track 1 game (300 credits, until about 1/3):**
- 6 production deploys: 90 credits
- 5 GB bandwidth: 100 credits
- 200k requests: 40 credits
- Total: about 230 credits, which leaves around 70 spare.

To stay safe:
- **Keep the whole game download small**, around 2 MB or less (procedural or compressed art, no big 3D files). 2,500 plays × 2 MB is about 5 GB, which is 100 credits.
- Test on **free draft deploys** (`netlify deploy` without `--prod`) and save production deploys for real releases.
- Use no Database and no Agent Runners. Cap any AI Gateway calls.
- Watch Usage & billing daily, especially Dec 14-17.

---

## 3. Deploying from the MSI

**Checked on the MSI just now:**
- Node **v24.16.0**: good, Server needs 24 or newer.
- npm 11.13.0.
- The Netlify CLI is **not installed**. The latest on npm is **27.23.0**, and Server needs 27.17.0 or later.
- There's no CLI login file yet (`%APPDATA%\netlify\Config\config.json`).
- `state/KEYS.md` lists no Netlify key.

**What Jaron does once (about 10 minutes, all from his phone):**
1. **Create the free account** at app.netlify.com/signup, in his own name (he is the entrant, and the submit form ties to this account). He sets his own password and accepts Netlify's terms himself.
2. **Turn on public by default.** Teams created after 7/28/2026 start "Private for new projects", and a private project fails the "publicly accessible" rule. Path: Team settings > General > Visitor access > Default project visibility > **Public for new projects**. The alternative is to press "Make public" on the project after its first production deploy. The docs only show that as a button, so it isn't verified that an AI can flip it by API.
3. **Make one personal access token:** User settings > Applications > Personal access tokens > **New access token**. Name it "MSI deploy" and set the expiry to about Jan 31, 2027. Paste it into Key Drop (heartbeatobservatory.com/admin/keys/) as `NETLIFY_AUTH_TOKEN`.
   - The other way is `netlify login` on the MSI, which opens a browser where he clicks Authorize. That needs a trip to the MSI, so the token is the better fit.
   - Resetting his Netlify password kills every token, so a new one would be needed after that.
4. **At the end, submit.** netlify.com/unwrapped/submit requires signing in to his Netlify account. An AI can prepare every answer as a paste-ready block.

**After that, an AI deploys with no help from him.** The CLI reads `NETLIFY_AUTH_TOKEN` from the environment, and every `agents` command also takes `--auth`. Never print the value.
```powershell
npm install -g netlify-cli@latest          # 27.17.0+ needed for Server
# token loaded from ~/.secrets/keys.env into $env:NETLIFY_AUTH_TOKEN by our script (value never shown)
netlify sites:create --name <game-name>    # or the first `netlify deploy` offers to create one
netlify link --id <site-id>                # writes .netlify/state.json
netlify dev                                # local test: game + server together
netlify deploy                             # draft URL, free, for testing
netlify deploy --prod                      # live URL, 15 credits each
```
- Suggested `netlify.toml`: `[build] publish = "public"`, `[build.environment] NODE_VERSION = "24"`, `[server] region = "cmh"`. The build fails on any `[server]` key the docs don't list.
- API rate limits: 500 requests a minute, and deploys at most 3 a minute and 100 a day.
- The team slug for the form can be read with the token (`GET https://api.netlify.com/api/v1/accounts`), so he doesn't have to look it up.
- Keep the code in a git repo with dated commits from 12/3 onward. Netlify may ask for "code or commit history" and gives 5 business days to answer, or the entry may be disqualified.

---

## 4. Submit form and rules beyond our rules file

- **We couldn't read the form itself.** netlify.com/unwrapped/submit shows "Sign in to submit. Your submission is tied to your Netlify account" and loads the form only after sign-in.
- **Fields** (from the contest page and rules section 4): name and email, app name and a one-line description, the live Netlify URL, **Netlify team slug**, theme, which primitive and one line on how it's used, any teammate's name and email, and a **code link (optional)**.
- **Points our rules file doesn't have yet:**
  - **One app per theme**, up to 2 per week and 4 in total. Each must be a separate Netlify project. If a theme gets two submissions, **only the first one counts**.
  - **Submit early, keep improving.** Production deploys may continue until the Monday deadline, and the **last production deploy before the deadline is what gets judged**. **No new production deploys after the deadline until winners are announced Fri 12/18.** Track 1 closes Mon 12/7 at 11:59 PM PT, which is Tue 12/8 at 2:59 AM Fort Wayne.
  - **A credit pause doesn't disqualify the app** ("won't make your app ineligible"), but it still hurts polish if judges see it.
  - You "never need to buy a paid plan ... and doing so won't improve your chances". Legacy-plan teams must enter from a credit-based team. That doesn't apply to a new account.
  - **Content:** no one else's trademarks, characters, music or other content without permission. That means no famous branded holiday characters or copyrighted songs. Folk Santa and generic elves are fine. Nothing harmful, offensive, adult or misleading. **No collecting personal data without telling users how it's used.**
  - **AI:** "You're responsible for anything an AI tool produced for your app as if you'd written it yourself."
  - **Netlify may make screenshots and short demo videos** of the app. No video is required from us.
  - **Teams:** a team's representative needs their teammate's consent to submit. Netlify employees can build but can't win.
  - Everyone who ships appears on a public showcase. Hashtag **#NetlifyUnwrapped**.
- **Possible rules change today:** the rules page's metadata says it was modified **2026-12-03 21:40 UTC (4:40 PM Fort Wayne)**, after our 8:45 AM read, while its footer still says "Last updated: December 1, 2026". The points above come from the page as read at about 4:45 PM. Re-read the rules once more right before submitting.

## Not verified (check on the first deploy)
- Whether Netlify Server needs any Early Access opt-in on a Free team. The docs list none.
- Whether each WebSocket message counts as a web request or only the connection does. The second is likely.
- Whether CLI draft deploys are free like Deploy Previews. Check Usage & billing after the first one.
- Whether an AI can make the project public by API or CLI. Only the UI path is documented, so step 2 avoids the question.
- Exact cold-start time after an idle stop. Not published, only the 20-second limit.

## Sources (read 12/3/2026)
- Contest page: https://www.netlify.com/unwrapped/
- Rules: https://www.netlify.com/unwrapped/rules/
- Submit: https://www.netlify.com/unwrapped/submit/
- Netlify Server: https://docs.netlify.com/build/server/ (and /get-started/, /limits/, /real-time/, /configuration/, /lifecycle/, /api/)
- Agent Runners: https://docs.netlify.com/build/build-with-ai/agent-runners/overview/ and .../make-changes-with-agent-runners/
- Agent Runners API changelog: https://www.netlify.com/changelog/2026-11-05-agent-runners-api/
- CLI agents commands: https://cli.netlify.com/commands/agents/
- AI Gateway: https://docs.netlify.com/build/ai-gateway/overview/ and /quickstart-for-ai-gateway/
- Netlify Database: https://docs.netlify.com/build/data-and-storage/netlify-database/ (and /getting-started/, /billing-and-usage/)
- Netlify Blobs: https://docs.netlify.com/build/data-and-storage/netlify-blobs/
- Pricing for AI features: https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/pricing-for-ai-features/
- Plans and credits: https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/credit-based-pricing-plans/ and /how-credits-work/ and /billing-faq-for-credit-based-plans/
- Project visibility: https://docs.netlify.com/manage/security/secure-access-to-sites/project-visibility/
- CLI start and auth: https://docs.netlify.com/api-and-cli-guides/cli-guides/get-started-with-cli/
- API auth and limits: https://docs.netlify.com/api-and-cli-guides/api-guides/get-started-with-api/
