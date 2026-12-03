# Doors: the adversarial check of PLAN.md
Wed 12/2/2026, about 7:25 PM Fort Wayne. Claude Code (Opus 5.5), doors workflow, "check" piece.
Research only. No account, sign-in, entry, post or message. No key file opened.

How I checked: I tried to prove each claim in PLAN.md wrong. I re-read the pages live tonight myself, or our own files.
I did not trust the finder files. Each line: **CONFIRMED**, **WRONG** (with the right fact and a source), or **NOT ESTABLISHED**.

## Count
- **CONFIRMED: 55** (72 claims checked)
- **WRONG: 7** (all fixed in PLAN.md, marked "(fixed by check)")
- **NOT ESTABLISHED: 10**
- **The pick does not change.** Move 1 (the Rocket page on itch.io) still leads. One part of it changes: tips need the
  tax form first (see W4). So the page can go live on Jaron's yes alone, but with payments off until his tax step.

## The 7 wrong ones
- **W1. "Slapjam #2 had 211 entries."** It had **213**. 211 of them got ratings. itch.io/jam/slapjam-ai-2/results: "213 entries were submitted ... 792 ratings were given to 211 entries (99.1%)".
- **W2. "Slapjam #4: $625 cash."** It is **$500 in all**. itch.io/jam/slapjam-ai-4: "$500 USD cash prize pool". The 5 places pay $150 + $100 + $60 + $40 + $25 = $375. Add the $125 theme prize and you get $500. So the $125 is inside the $500, not on top. (jams.md and source line S3 carry the same mistake.)
- **W3. "Chroma: prize per category not established."** It is on the prizes page. chromaawards.com/prizes: Game division "$20,500"; Arcade & Party, Experimental & Open Format, Interactive Narrative, Music & Rhythm, and Puzzle & Strategy each "$3,500". Meshy Game of the Year says "See Details". (By subtraction that one would be $3,000; not confirmed.) How a category splits by place: not on the page.
- **W4. "The tax form can wait until there is $5 to pay out."** itch says do it first. itch.io/docs/creators/payments: "Before your account can collect any payments you should complete the tax interview. After completing the tax interview your information will be on file and your account will ready to accept payments." So the EIN step comes before the first tip. A page with payments off needs no tax form. (One-time $3 ID-check fee, same page.)
- **W5. "Idea-board row B2-rocket in state/money-ledger.md shows ... Today it is 0."** There is no such row. The Idea board in state/money-ledger.md is empty (rebuilt 12/2 7:14 PM). B2 is the ID in projects/money-desk/CHECK.md. The row has to be added when the page goes live. (The visitor count from itch.io is 0; that part is right.)
- **W6. "Remove Rocket's two site-only lines."** There are **six** site-only links on the live page. heartbeatobservatory.com/games/rocket/ (read 7:20 PM): the 2 scripts (/_vercel/insights/script.js, /hb-editor.js), plus 3 icon links under /brand/ and /manifest.webmanifest. On itch those 4 extra links point at nothing. The page also loads three.js from cdn.jsdelivr.net and fonts from Google Fonts, so it needs those outside sites either way.
- **W7. "Chroma's payment timing: not established."** It is in the rules. chromaawards.com/terms: ElevenLabs will use "commercially reasonable efforts to deliver prizes within 60 days of the receipt of the completed Required Forms." Winners are named about 2/11/2027, so cash would come by about mid-April 2027 if the forms go in fast.

## Every claim, one line each

### Section 1: Is it a lottery?
1. CONFIRMED. Entry is free. chromaawards.com/faq: "There is no entry fee to participate." Terms: "NO PURCHASE OR PAYMENT OF ANY KIND IS NECESSARY". The Slapjam #4 and AI Jam 6 pages list no fee.
2. **WRONG.** Slapjam #2 had 211 entries. See W1: 213 entries, 211 rated.
3. CONFIRMED. Slapjam #4 pays 6 cash prizes: $150, $100, $60, $40, $25, and $125 "Best use of the theme". The theme prize "can be won alongside a placement prize", so 5 or 6 winners. (itch.io/jam/slapjam-ai-4)
4. CONFIRMED. Judges pick, not chance. Slapjam: "Only jam hosts and approved judges can rate Fun, Visual Appeal and Theme Following." Chroma has a judging period (terms). AI Jam 6 is a vote. None is a random draw.
5. NOT ESTABLISHED. "Every entry gets a public page, players, ratings." A page: yes. Ratings: nearly (Slapjam #2 rated 211 of 213, by judges only). Players: no page promises any.
6. CONFIRMED. A browser game on itch can only take tips. itch.io/docs/creators/html5: "Currently all HTML5 games on itch.io are set up to only take payments as donations."
7. CONFIRMED. 2,559 new games in one day. The count moves: itch.io/games/last-day read 2,575 at 7:19 PM.
8. CONFIRMED. About 6 in 10 new games carry the AI tag. itch.io/games/ai-assisted/last-7-days 11,706, out of itch.io/games/last-7-days 19,821 = 59%.
9. CONFIRMED. Players can hide AI with one click. itch.io/games/html5 sidebar: "AI Assistance: No AI, AI Assisted, AI Graphics ...".
10. CONFIRMED. Our site: about 105 visitors in 30 days, 5 from search. I re-ran `python tools/site_visits.py 30` at 7:20 PM: 103 visitors (the window moved a day); google.com 3 + bing.com 2 = 5.
11. CONFIRMED. itch bans paid contest entries. itch.io/docs/creators/quality-guidelines: "Do not create paid content to enter a contest, anything that resembles real money gambling". Also banned: "Contests that include a cash prize for buyers of your page." (It is a page rule. No itch page says "jam fees" in those words.)
12. CONFIRMED. A gambling-themed jam is on. itch.io/jams: "The MFG Gambler's Jam ... Starts 2026-12-05T23:00:00Z ... 3,548 joined."
13. NOT ESTABLISHED. "P-0112 doesn't apply to free contests." This is a reading of Jaron's rule, not a fact. AGENTS.md words P-0112 as not earning "from someone else's loss, mostly addiction-driven loss". Only he can settle it.

### Section 2: Doors, not a new home
14. CONFIRMED. No tags on shared links. AGENTS.md: "never ?c=2 or any tag."
15. CONFIRMED. Each game is on our site first. projects/games/README.md line 14: "a game is not published until it has a page on the site".
16. CONFIRMED. itch needs the files on itch. quality-guidelines: "Prefer uploading your files directly to itch.io". Slapjam #4: "No zip-only submissions or externally hosted playable builds."
17. CONFIRMED. Chroma takes a web link to our own page. chromaawards.com/faq: a "publicly viewable, web-hosted link" embedded in the Project Gallery, plus a download link and a thumbnail. Our Rocket page sends no frame-blocking header (checked 7:20 PM), so it can be embedded.
18. CONFIRMED. Our Stripe is not finished. projects/money-desk/MAP.md: "Stripe not finished."
19. CONFIRMED. `python tools/site_visits.py 7` scores the doors. It ran tonight and prints a "Came from" list.

### Section 3, Move 1: the Rocket page
20. CONFIRMED. "$0 or donate" with a suggested amount exists. itch.io/docs/creators/pricing: "$0 or Donate ... a payment of the suggested donation amount is requested."
21. CONFIRMED. The Mobile Friendly switch exists. html5 doc: "select the Mobile Friendly option in the embed settings".
22. CONFIRMED. The AI disclosure exists. quality-guidelines: "the AI Disclosure section on your project's edit page."
23. NOT ESTABLISHED. "AI time: 1-2 hours." An estimate (ready-to-list.md), never measured.
24. CONFIRMED. Rocket worked on Jaron's iPhone 11/1. state/timeline.md: 11/1 1:10 AM, orbit "on his iPhone"; 11/1 9:01 PM, "Rocket goal fix confirmed on Jaron's iPhone".
25. NOT ESTABLISHED. How itch's player acts on today's iPhone. The plan says so too. itch's only iPhone note is a 2018 post.
26. CONFIRMED. A tip waits for $5 and a tax form, then about 3 weeks. itch.io/docs/creators/payments: "at least $5.00 USD available"; "available 7 days after the purchase date"; then "a minimum of 7 days", "typically ... within 10 to 14 days".
27. CONFIRMED. A site with about 1.87 million games. The count moves: itch.io/games read 1,894,858 at 7:19 PM (about 1.9 million).
28. CONFIRMED. Devlogs go out in email digests. itch.io/docs/creators/getting-indexed: "Devlog posts are distributed to our users through email digests and more."
29. CONFIRMED. The same itch account is what both jams need. Both are itch jams; Slapjam needs the game "playable in the browser on itch.io".
30. CONFIRMED. AI Browser Game Jam 6: Fri 12/18 11 PM to Sun 1/3 11 PM. itch.io/jam/ai-jam-6 page data: 2026-12-19 04:00 to 2027-01-04 04:00 UTC.
31. CONFIRMED. 317 entries last round, in the host's own words: "then the fifth had 317 entries!" Note: itch's own count on itch.io/jam/ai-jam-5/entries reads 308 tonight.
32. CONFIRMED. Slapjam #4: Tue 12/29 10 AM to Thu 12/31 10 AM. The page: "December 29 at 15:00 UTC" to "December 31 at 15:00 UTC".
33. **WRONG.** Slapjam #4 pays $625. See W2: $500 in all.
34. CONFIRMED. Slapjam: "Yes, autonomous AIs are fully allowed!"
35. CONFIRMED. The itch account is free. itch.io/docs/creators/getting-started: "All you need to create a page ... is a free itch.io account."
36. NOT ESTABLISHED. "An AI makes the account with the business email." itch's sign-up page blocked automated readers tonight (403). An itch forum post (itch.io/post/5828601, via search) says a captcha can show at login. If sign-up shows a robot check, an AI may not solve it, and that one click is Jaron's.
37. **WRONG.** "The tax form can wait until there is $5 to pay out." See W4.
38. CONFIRMED. The tax form takes the EIN. payments page: "Tax Identification Number (eg. Social Security Number, EIN, ITIN ...)". Without one: "the default 30% withholding rate".
39. NOT ESTABLISHED. "$0-2 this week." The plan labels it a guess with no data.
40. **WRONG.** Row B2-rocket in state/money-ledger.md. See W5: the Idea board is empty.
41. CONFIRMED. Visitors "from itch.io" today: 0. site_visits.py 30 has no itch.io line.

### Section 3, Move 2: Chroma
42. CONFIRMED. Game division, $20,500. chromaawards.com/prizes: "$20,500".
43. CONFIRMED. Older games are OK. FAQ: "projects created before the Submission Period are accepted", if never sent to a past Chroma season or Project Odyssey.
44. NOT ESTABLISHED. "AI time: 1-2 hours" for Chroma. An estimate. jams.md only says "mostly writing, a thumbnail and a zip file".
45. **WRONG.** "Prize per category: not established." See W3: $3,500 each for five categories.
46. CONFIRMED. Winners about Thu 2/11/2027. FAQ: "on or around Thursday, February 11th, 2027 (10:00pm Pacific Time)".
47. CONFIRMED. Run by ElevenLabs. chromaawards.com/terms: "This Competition is administered by Eleven Labs Inc."
48. CONFIRMED. Closes Fri 1/8, 2:45 AM Fort Wayne. FAQ: "January 7th, 2027 (11:45pm Pacific Time)". That is 2:45 AM Eastern on Fri 1/8/2027.
49. CONFIRMED. The entrant is a person, not the LLC, 18+. Terms: "in your individual capacity"; "may not make Submissions on behalf of any company"; "be at least 18 years old".
50. CONFIRMED. Indemnify. Terms: "agree to indemnify and hold the Released Parties harmless from any and all third-party claims".
51. CONFIRMED. A lasting license with name and likeness; New York courts. Terms: "a perpetual, irrevocable, royalty-free, worldwide, nonexclusive license"; "(including your name and likeness as shown and conveyed in the Submission)"; "GOVERNED BY THE LAWS OF THE STATE OF NEW YORK"; federal court in the Eastern District of New York or a New York City state court. (Side note: the terms list a judging date of "February 10th 2025", a typo on their side.)
52. CONFIRMED. Our funding notes skip such terms, and the rule is not in AGENTS.md. C:\Users\lilli\Projects\watch\offers\agent-funding\PROSPECTS.md says "the no-lawsuit rule" (rows P128, P153, P186). AGENTS.md has no "lawsuit" or "indemn". Where the rule came from: not established (the plan says so too).
53. CONFIRMED. E15 is free to use. projects/money-desk/CHECK.md ends the E list at E14 (Slapjam).

### "Not this week": Dot's picture pack
54. CONFIRMED. Dot's $5 pack is a real desk item. projects/money-desk/PLAN.md: "$5 picture pack (Dot #3, your pick; checked as B3)".
55. CONFIRMED. Payhip after $10 in sales. help.payhip.com/article/307-marketplace: "Have made at least $10 (USD) in total sales."
56. NOT ESTABLISHED. Stripe setup "about 20-30 min". An estimate from facts-stores.md.

### Section 4: Watch-outs
57. CONFIRMED. Untagged AI pages may be delisted. quality-guidelines, for asset, soundtrack, physical game, comic and book pages: "Failure to tag these pages may result in delisting." For any page that breaks the guidelines: "may choose to remove your page from itch.io's discovery index."
58. CONFIRMED. Mass-made near-copies are spam: "Multiple iterations of essentially the same content that are generated by AI or algorithms." Same list also names "Games or projects that are predominantly created by algorithms or AI with minimal human intervention." Where our games fall on that line is itch's call.
59. CONFIRMED (spot check). Most big jams ban AI. itch.io/jam/pixel-forge-mega-jam: "All generative AI technologies are banned from use in this jam." itch.io/jam/godot-wild-jam-100: "Do NOT use AI-generated content."
60. CONFIRMED. Any itch jam host can require "no AI". itch.io/docs/creators/game-jams: "No generative AI only accepts projects whose disclosure states no generative AI was used."
61. NOT ESTABLISHED. "...since 9/14/2026." The cited post, itch.io/t/6943956, returns 404 tonight. No other dated source found.
62. CONFIRMED. Entering a jam "merely to increase exposure" can cost jam rights. quality-guidelines: "your account will lose jam submission privileges, and we may even disable your account."
63. CONFIRMED. Rift Clash uses League of Legends names. The live game bundle (rift-clash.vercel.app, framed by our /games/rift-clash/) has "Baron Nashor", "Summoner's Rift", and teams "Order" and "Chaos".
64. CONFIRMED. President Sim uses real CEOs. The live /games/president-sim/assets/app.js has "Sam Altman" and "Jensen Huang".
65. CONFIRMED. Indiana Code 32-36-1. IC 32-36-1-8 bars use of a personality's name "for a commercial purpose" without "previous written consent" (law.justia.com, older text; dmlp.org summary). It has a newsworthy/political exception. Whether it reaches a game is a lawyer's question.
66. **WRONG.** "Rocket's two site-only lines." See W6: six site-only links.
67. CONFIRMED. itch: "Recently released is a very bad place to launch your project!" (getting-indexed).
68. NOT ESTABLISHED. "Pages rise from outside visits, devlogs and real jam entries." Outside visits: confirmed ("Getting real people to visit your page ... can help your page rise"). Devlogs: confirmed ("may contribute to how your page is ranked"). Jam entries: not on that page or any itch page I found.
69. CONFIRMED. itch pays about 3 weeks after a sale. Same as line 26.
70. CONFIRMED. Gumroad holds money until $100. gumroad.com/help/article/13-getting-paid: "minimum balance of $100 USD to receive a payout."
71. **WRONG.** "Chroma's payment timing: not established." See W7: within 60 days of the forms.
72. CONFIRMED. The build order is World 2 remake, then Ashgrove, then The Cosmos. AGENTS.md "Current focus".

(Lines 2, 33, 37, 40, 45, 66 and 71 are the 7 wrong ones. Counted once each.)

## Errors in the finder files (not fixed there; PLAN.md is fixed)
- jams.md says Slapjam #4 pays "$500 cash pool ... plus $125". The $125 is part of the $500.
- jams.md says Slapjam #2 had 211 entries. It had 213 (211 rated).
- jams.md says Chroma's per-category amounts are not established. They are on chromaawards.com/prizes.
- ready-to-list.md says Rocket has two site-only lines. It has six site-only links.

## Pages read live tonight (12/2/2026)
itch.io/jam/slapjam-ai-4, itch.io/jam/slapjam-ai-2/results, itch.io/jam/ai-jam-6, itch.io/jam/ai-jam-5/entries,
itch.io/jam/pixel-forge-mega-jam, itch.io/jam/godot-wild-jam-100, itch.io/jams, itch.io/games (and /last-day, /last-7-days,
/ai-assisted/last-7-days, /html5), itch.io/docs/creators/payments, /html5, /pricing, /quality-guidelines, /getting-indexed,
/getting-started, /game-jams, /faq, itch.io/docs/legal/terms, itch.io/t/6943956 (404), itch.io/register (403),
chromaawards.com/faq, chromaawards.com/terms, chromaawards.com/prizes, gumroad.com/help/article/13-getting-paid,
help.payhip.com/article/307-marketplace, law.justia.com (IC 32-36-1, via search), heartbeatobservatory.com/games/rocket/,
/games/president-sim/, /games/rift-clash/ and rift-clash.vercel.app. Our files: state/money-ledger.md, state/timeline.md,
projects/money-desk/MAP.md, PLAN.md, CHECK.md, projects/games/README.md, AGENTS.md, PROSPECTS.md, tools/site_visits.py (run).
