# Netlify Unwrapped: paste-ready submit answers for The Tree (Mon 12/7, checked again about 5:20 PM Fort Wayne)

Made from read-only checks today: the live rules and the live submit form re-read, the Netlify account check, and the code audit. A second reader then checked every answer against the code. Nothing was deployed.

**Submit by:** Tue Dec 8, 2:59 AM Fort Wayne (Mon Dec 7, 11:59 PM Pacific). The form turns week 1 themes off at 3:00 AM Fort Wayne. Netlify's clock is the official one. Plan: submit right after tonight's one production deploy (about 9:30 PM).

**What you do (on your phone):**
1. Wait for the team's "it's live" note.
2. Do the checks in "Before you press Submit" below.
3. Open https://www.netlify.com/unwrapped/submit/ and sign in to Netlify.
4. Name, Email and Netlify team fill in by themselves from your sign-in. Check that they are yours (your name and email are not written here on purpose).
5. Go down the form and paste each block below into its field. They are in the form's order.
6. Pick the Theme before the primitive: the primitive menu stays empty until a theme is picked.
7. Tick the box yourself (you are 18 or older and eligible, you agree to the rules and acknowledge the privacy policy).
8. Press Submit once. If Games gets two entries, only the first counts, so if you spot a mistake afterward, don't submit again.

## The answers (in the form's order)

Name and Email: filled in from your sign-in. Check them.

Teammate name and Teammate email: leave both blank (solo). Filling in one makes the other required.

Social handles (X, LinkedIn, Bluesky): optional, your call. Netlify uses them only to tag you if they share the app.

App name
```text
The Tree
```

Describe your app in one line (149 of 160 characters)
```text
One snowy night where everyone online stands around the same big tree. Each present opens a world you haven't found yet, until you've found all five.
```

Theme: pick from the menu
```text
Games
```

Netlify primitive used: pick from the menu
```text
Netlify Server
```

Live site URL
```text
https://heartbeat-tree.netlify.app
```

Test username and Test password: leave both blank (no login needed).

Code repo URL: leave blank (optional). If Netlify asks for code later: we have a dated git history from Fri Dec 4, 6:11 AM on. It is on the MSI, not on GitHub, and we send it within the 5 business days they give.

Netlify team (it should fill in by itself; if not, paste this)
```text
heartbeat-observatory
```

How does your app use the primitive?
```text
One Netlify Server holds every player's WebSocket, so everyone online stands at the same tree and sees each other move live, 10 updates a second. Only the server knows what is inside each present; the page learns it only when the present opens, and the server picks a world that player hasn't found yet.
It also runs Santa's one-at-a-time line and the clocks (Santa's 8-minute night, the workshop's shared 3-minute shift, the snowman's visit), and it is the only thing that can write a score: it replays each sled run on the same simulation before the distance counts. The boards and every world in progress are saved in Netlify Blobs, so they survive server restarts.
```

Screenshot (optional, but this box asks for one): a phone screenshot at the tree with two or more people and the "people here now" pill shows the live room. PNG, JPG, GIF or WebP, under 6 MB. Skipping it is allowed.

## Before you press Submit
- [ ] https://heartbeat-tree.netlify.app opens on your phone in a private tab with no login: the tree loads, not a 404 and not "you don't have access".
- [ ] The last production deploy was before Tue 2:59 AM Fort Wayne (tonight's, by 9 PM).
- [x] The name line and the Draco licence (items 1 and 2 below) are in the build (Claude, Mon 12/7 8:55 PM: commits fe46d82, 9056fef, d188975).

## Rules that changed since 12/3
None found. No rule, date or judging change, and no extension.
- The rules footer still says "Last updated December 1, 2026", and the form's hidden rules date (2026-12-01) matches.
- The "changed 12/3" worry in TECH.md section 4 was a false alarm: that time was our own fetch time. Today's page shows no other date.
- New to our notes, not changes: the 160-character description limit, Gifting and Games as two separate themes, the required checkbox, name, email and team filled in from the sign-in, and the optional social handles, test login and screenshot (under 6 MB). No video is needed.
- Judging: first a pass/fail check (fits the theme, meaningfully uses the primitive, follows the rules), then the CEO and CPO score creativity, use of the primitive and polish, equal weight, Dec 15-17. Winners Fri Dec 18 or soon after.

## Rules risks

**1. DONE (8:55 PM): the name is explained.** The name box now says "Your nickname at the tree" with a line under it covering every place the name is kept. Original finding: Rule: no collecting personal data without telling users how it's used. The optional name shows over your head and in live lines, and it is kept on the Boards and with long sled runs (their ghosts show it again). The page also keeps a random code on the phone, and the Boards store it with each score so the score stays yours. Nothing in the game says any of this, and the game is made for kids.
- Fix: add one line under "Your name at the tree" in the name box (`public/index.html`, lines 28-34): "Pick a nickname, not your real name. Everyone here sees it, and it stays on the Boards and with your sled runs. No email, no login: just a random code on this phone so your scores stay yours."
- There is no "How it works" card in the game yet (checked master, found and the trial; TECH.md only suggested one). The name box is the only place the game asks for a name, so the line there is enough for the rule.

**2. DONE: Draco's Apache 2.0 LICENSE now ships in public/vendor/draco/.** Original finding: It is Google's Apache 2.0 code, and that licence asks for a copy to ship with it. `public/vendor/draco/` has only `draco_decoder.wasm` and `draco_wasm_wrapper.js`, and neither has licence text.
- Fix: add Draco's Apache 2.0 LICENSE text file to `public/vendor/draco/`. It is a text file; no game code changes. (three.js's MIT licence already ships; nothing else is vendored.)

**3. DONE (credit line in the gear's "Made with"); licence detail still not verified: the seven people are Epic MetaHuman presets** (homes/people/people.json says so), not our own models as ROOM.md says. Epic now allows MetaHumans in any engine; serving the models in a browser game could not be confirmed (the licence page needs a sign-in).
- Fix: add a credit line in tonight's deploy, since nothing can change after the deadline: "People: Epic MetaHuman presets, used under Epic's licence." Check Epic's MetaHuman FAQ when there is time.

**4. OK: the app must be public.** The project was made after the team was set to Public, and drafts open with no login. Confirmed only after the deploy.
- Fix if it shows "you don't have access": Project configuration > General > Visitor access > Project visibility > Public, then Save. (Or the Make public button; keep the name `heartbeat-tree`.)

**5. OK: the deploy freeze.** One production deploy tonight. No production deploy after Tue 2:59 AM Fort Wayne until winners are named, or the judges use the deploy history or disqualify. Free drafts are not production deploys. Taking a bad name off a board is a Blobs edit, not a deploy.

**6. OK: free through Dec 31.** Nothing in the code expires. A pause from running out of free credits does not make the app ineligible, and Netlify judges the last production deploy before the deadline, but players would see a paused page. The API credit counter looks stuck and about 120 credits may already be used. Fix: read Team > Usage & billing > Credit balance before the deploy. If about 165 are left after the deploy, that is roughly 8 GB, or about 800 full visits (our estimate: one visit to the tree and a few worlds is about 10 MB).

**7. OK: kid safety and content.** No chat, no messages, no uploads; the workshop's wish letters are written by us. Every name is filtered on the server (and again before a board), and blocked names become friendly ones. Nothing adult found. No brands: our own reindeer names, no Rudolph, folk Santa. Sounds are made in code (short chimes and bells, no songs), system fonts, CC0 skies and textures. Gap: no report button. If a bad name reaches an all-time board, remove it from its Blobs record (no deploy needed).

**8. OK: no paid luck, shop, coins, ads or prizes.** A present is a free pick of which world you visit, and the Boards say "No prizes, just the boards." The code calls them "mystery boxes" in comments only; in public words always say "presents" (the answers above do).

**9. OK: nothing misleading.** TECH.md's old sample answer says "gift links". There are none, so use the answer above, not that one.

**10. OK: eligibility and AI.** It counts as your own work: your idea and design, and you directed and reviewed the build. Built on our own machine and accounts, not an employer's. One Netlify account. Indiana is eligible.

**11. OK: code on request.** Keep the git history as it is (first commit Fri Dec 4, 6:11 AM); don't rewrite it.

Not a rule, one check right after the deploy: https://heartbeat-tree.netlify.app/api/room should say deployContext "production". If it says anything else ("dev" or null), the test shortcuts are open. Also open the real address with `?test=1` and check that no present labels show.

For the score: DONE. The loading screen now says "Powered by Netlify Server", and the gear has a "How it works" part in plain words.
