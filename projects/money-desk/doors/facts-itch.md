# Doors fact check: itch.io as it is today

Wed 12/2/2026, about 7 PM Fort Wayne time. Claude Code (money-desk "doors" workflow, itch.io piece).
Research only. Nothing was signed up for, signed into, submitted, entered or bought.
**CONFIRMED** means I read it today on itch.io's own page (URL given). **REPORTED** means news sites say it and I did not
see itch.io's own words. **NOT ESTABLISHED** means I could not confirm it.
Not tax advice. Tax rules for us are in `projects/money-desk/CHECK.md` (L1, L2).

---

## The short answer (read this first)

1. **Browser games on itch.io can only take tips.** itch.io's own HTML5 page says so (CONFIRMED). So a playable game page
   earns $0 unless someone chooses to tip. Paid items have to be downloads: picture packs, asset packs, a downloadable build.
2. **The cut can be 0%.** itch.io takes 10% by default. We can slide it anywhere from 0% to 100% (CONFIRMED).
   The card or PayPal fee (30c + 2.9%) is still taken on every sale. A $5 sale keeps about **$4.55 at 0%**, **$4.05 at 10%**.
3. **Getting paid as a US LLC works, but it is slow and needs Jaron's identity step once.** A tax form on itch.io with the
   LLC's EIN, typed only on itch.io's own page. Then: $5 minimum, a 7-day hold on each sale, then a 10 to 14 day staff review,
   paid to PayPal or Payoneer. A one-time $3 ID-check fee. (CONFIRMED)
4. **It is very crowded, and itch.io itself says new pages do not get found by waiting.** About 2,559 new games went up in
   the last day alone. itch.io's own guide says: "Recently released is a very bad place to launch your project!" Pages rise
   when real people visit from outside. Jams and devlogs are the real ways in (CONFIRMED).
5. **AI is allowed, but must be tagged, and many buyers now filter it out.** Since 11/3/2026 there is a "No AI" filter in
   search and browse (REPORTED, and I saw the filter live). Our work is AI-made, so every page gets the "AI" tag and is hidden
   from anyone using that filter. Untagged AI asset pages "may result in delisting" (CONFIRMED).
6. **Biggest rule risk for "repeat the pattern everywhere":** itch.io calls mass-made AI pages spam. No near-copies of one
   page. A few real, different pages only (CONFIRMED).
7. **The 2025 payment trouble was about adult content.** It does not touch what we would sell. What it shows: itch.io's
   rules can change overnight, with no warning, when its card companies push. Paid adult content status today: NOT ESTABLISHED.

---

## 1. The cut (revenue share)

**CONFIRMED, https://itch.io/docs/creators/payments:**
- "You (the seller) can decide what percentage of your sales will go towards itch.io, from 0% to 100%."
- The worked example uses "the default rate, 10%."
- "Why does itch.io pass fees on to me? ... we pass any operating costs directly onto the seller. This includes payment
  processor fees, and any of the fees listed above."

**CONFIRMED, https://itch.io/updates/open-revenue-sharing (2015 launch post, still live):** the slider is on the
"seller settings tab in your account settings page." It is set for the whole account.
Can it be set per project instead? NOT ESTABLISHED.

## 2. Fees, and what we keep

**CONFIRMED, https://itch.io/docs/creators/payments:**
- PayPal: "a fee of $0.30 + 2.9% is applied per transaction."
- Stripe: "Stripe takes a fee of $0.30 + 2.9%."
- Their own example: "$10 - ($10 * 0.1) - $0.30 - ($10 * 0.029) = $8.41"
- "we recommend people minimally sell their work at $2 to avoid giving up a large percentage of their earnings."

**What a sale keeps (my math, using their formula):**

| Price | Cut set to 0% | Cut left at 10% |
|---|---|---|
| $1 | $0.67 | $0.57 |
| $2 | $1.64 | $1.44 |
| $5 | **$4.55** | **$4.05** |
| $10 | $9.41 | $8.41 |
| $15 | $14.26 | $12.76 |

Then, one time and per payout:
- **$3 one-time fee** for the tax ID check. Payments page: "A flat fee of $3.00 will be applied to your account once." (CONFIRMED)
- **PayPal payout fee:** itch.io says "the processor may charge a fee for the money transfer" and gives no number.
  The exact amount: NOT ESTABLISHED. (One old forum post says up to 25 cents inside the US. Not official.)
- **Money left over a year:** "we may charge a maintenance fee proportional to any unclaimed money." (CONFIRMED)

## 3. Getting paid as a US LLC

**Two modes. CONFIRMED, https://itch.io/docs/creators/payments:**

| | Direct to you | Collected by itch.io (Payouts) |
|---|---|---|
| Who is the seller of record | We are | itch.io is |
| Money goes to | Our own PayPal or Stripe, each sale | itch.io first; we ask for it later |
| Paid out to | (already ours) | "PayPal or Payoneer" |
| Tax forms | "Each payment provider will generate tax forms for you" | "itch.io will generate tax forms for you" |
| Chargebacks | "You are liable" | "itch.io is liable" |
| EU VAT | We handle it | Automatic |

- Direct mode note: "in some regions a business PayPal account may be required."
- Direct mode needs our own PayPal or Stripe already working. Where our Stripe stands: see `doors/facts-stores.md`.
- Payouts mode is the one that needs no Stripe of our own.

**Payouts mode rules (CONFIRMED, same page). To ask for a payout we need all five:**
1. Tax interview done ("You must complete the tax identity verification form").
2. "at least $5.00 USD available."
3. A payout method set (PayPal or Payoneer).
4. Hold: "Revenue from transactions becomes available 7 days after the purchase date." Sometimes "up to 30 days"
   (mostly when closing an account).
5. "at most 3 payouts in progress."

Then: "Staff review all payouts before payment. We require a minimum of 7 days after you create a payout and typically
complete reviews within 10 to 14 days." They suggest one payout "about once a month."
So the first $5 sale reaches us in roughly **3 weeks or more** after the sale.

**Tax interview (CONFIRMED, same page):**
- "you must provide a Tax Identification Number (eg. Social Security Number, EIN, ITIN, local Tax Number, etc.)."
- Without a valid one: "the default 30% withholding rate, even if you are located in the United States."
- "We are unable to process any payouts unless your tax information validates."
- A third-party service holds it and "will also mail your tax forms at the end of the year."
- The page never names the W-9. For a US seller this is the same info a W-9 asks for. Whether the form is literally a W-9:
  NOT ESTABLISHED.
- Forum users say the name and tax number must match IRS records, or it will not go through. Not official.
- **This is Jaron's step.** It needs the LLC's legal name and EIN, typed only on itch.io's own page, never in chat.

**US sales tax:** itch.io is the seller of record in Payouts mode. Whether it collects Indiana sales tax on downloads for
us: NOT ESTABLISHED (no itch.io page says). The 1099-K federal line is $20,000 and 200 sales (IRS, see CHECK.md L1),
so a form is unlikely, but all of it is still taxable.

## 4. Browser (HTML5) games

**CONFIRMED, https://itch.io/docs/creators/html5:**
- **Size:** "not contain more than 1,000 individual files," "not be greater than 500MB" in total, any single file
  "not be greater than 200MB." Limits can be raised: "contact us if you need lifted limits."
- The zip "must contain a file called index.html."
- **Phones:** "you can select the Mobile Friendly option in the embed settings." On a phone the page "will use Click to
  launch in fullscreen mode regardless of how you've configured your embed." Without the box ticked, "a warning will be
  displayed to the viewer that the game may not work, but they can still attempt to start it."
- **Fullscreen button:** "We can automatically generate a fullscreen button for your project if the engine you are using
  doesn't automatically provide one. This button will be overlayed on the bottom right of your page."
- **Money:** "Currently all HTML5 games on itch.io are set up to only take payments as donations. However, it's possible
  to sell access to your game by setting its 'Kind of Game' to 'Downloadable'."

**iPhone (CONFIRMED, https://itch.io/updates/more-embed-options-for-html5-games, a 2018 post):**
- "The browser fullscreen API does not exist on iOS devices so now we fallback to maximized mode."
- Maximized "does not cover up the browser's UI like fullscreen mode."
- Orientation: staff reply on that post says "the aspect ratio of your embed is used to set the orientation of the device."
- This is 8 years old. How it acts on today's iPhone Safari: NOT ESTABLISHED. Our own phone test would settle it.

**Other rules that touch our games (CONFIRMED, https://itch.io/docs/creators/quality-guidelines):**
- "Please avoid putting third-party login walls in front of your game unless necessary."
- "Avoid using third-party download services or links to other platforms that the end-user must go through." The files
  must live on itch.io, not just a link to our site.

## 5. Picture packs, asset packs, pay-what-you-want, tips

**CONFIRMED, https://itch.io/docs/creators/pricing:**
- Three modes:
  - **No payments:** "All payments are disabled on the project. All files are freely downloadable."
  - **$0 or Donate:** "a payment of the suggested donation amount is requested. The viewer can click 'No thanks, just take
    me to the downloads' to skip payment."
  - **Paid:** "Customers will have to pay the minimum price or above."
- Pay what you want is built in: "On itch.io, any price you set is the minimum price. Even if you're giving your content
  away for free, downloaders will still have the opportunity to send you money before they download."
- Old number on that page, from a 2015 itch.io blog: "The average purchase on itch.io is about 1.50 more than the minimum."
  Whether that still holds today: NOT ESTABLISHED.
- Bonus files: "itch.io lets you set minimum prices on individual files" (example: a free game plus a $2 level pack).

**CONFIRMED, https://itch.io/docs/creators/faq:** "We have classifications for tools, comics, books, soundtracks, assets,
and physical games." Picture packs fit "assets" (or "Everything else" on the browse menu).

**Selling assets means AI tagging is strictly checked (see section 6).**

## 6. AI rules, in itch.io's exact words today

**CONFIRMED, https://itch.io/docs/creators/quality-guidelines (read word for word today):**
- "We ask that you accurately tag your project if it contains materials produced by generative AI by utilizing the AI
  Disclosure section on your project's edit page."
- "Projects that indicate that they use generative AI will appear on the AI Assisted browse page."
- "We are strictly enforcing disclosure for all game asset, soundtrack, physical game, comic, and book pages due to legal
  ambiguity around rights associated with Generative AI content. Failure to tag these pages may result in delisting."
- Not AI for this rule: "traditional game AI like NPC pathfinding, enemy behavior patterns, procedural level generation ...
  are not considered generative AI and don't need to be disclosed."
- **The mass-made rule:** "do not use automated systems to mass produce product pages. We will consider this spam and may
  remove your pages from our browse and search pages." Named examples:
  - "Games or projects that are predominantly created by algorithms or AI with minimal human intervention."
  - "Content that is randomly generated with no or minimal curated design."
  - "Multiple iterations of essentially the same content that are generated by AI or algorithms."
  - If AI is used, "make sure it's clearly stated in your project description and that it adds substantial value."

**The tags (CONFIRMED, itch.io staff post "Generative AI Disclosure tagging", 11/20/2024, https://itch.io/t/4309690):**
- "If you select 'yes,' then your page will automatically receive the AI Generated tag."
- Sub-tags: "AI Generated Graphics," "AI Generated Sound," "AI Generated Text & Dialog," "AI Generated Code."
- "For projects that select 'no,' they will receive the tag No AI."
- "Assets comprised of generative AI (even if modified afterwards) that are not tagged will no longer be eligible for
  indexing on our browse pages."

**Bans (CONFIRMED, https://itch.io/docs/creators/faq):** "AI-generated imagery that is designed to resemble photographic
content of real people is not allowed." (This sits in the adult-content answer.) No outright ban on AI games or assets.

**Players filtering us out:**
- CONFIRMED live today: the browse sidebar has an "AI Assistance" box with "No AI," "AI Assisted," "AI Graphics,"
  "AI Audio," "AI Text," "AI Code" (https://itch.io/games/html5, https://itch.io/game-assets).
- REPORTED: Shacknews (11/3/2026, https://www.shacknews.com/article/151254/itch-io-deletes-10-terabytes-gen-ai-slop-models)
  quotes itch.io on X: "we're adding Generative AI disclosure filtering to few more places on the site." FRVR (11/3/2026,
  https://frvr.com/blog/news/indie-storefront-itch-io-deletes-a-couple-terabytes-of-ai-slop-as-the-marketplace-is-spammed-with-ai-games-and-assets/)
  quotes "Just deleted a couple terabytes of AI slop," and that new game pages per day "doubled in the past two months"
  while "purchases and downloads have not doubled." I did not see the X posts myself.
- CONFIRMED (https://itch.io/blog/1572473/itchio-changelog-sale-explorer-bundle-hosting-revamp-jam-theme-editor-patreon-integration-more,
  7/2/2026): during site sales, the Sale Explorer lets players
  "exclude tags and classifications from your results."
- Since 9/14/2026, jam hosts can "only accept projects that disclose no generative AI was used" (CONFIRMED,
  https://itch.io/t/6943956). Some jams will be closed to us.

## 7. How new pages actually get seen, and how crowded it is

**itch.io's own guide (CONFIRMED, https://itch.io/docs/creators/getting-indexed):**
- New sellers wait first: "your published page is placed in a queue for review. We generally review these within a few
  business days." The page still works by its link meanwhile.
- "Recently released is a very bad place to launch your project! We sometimes get hundreds of games added per day."
- "Getting real people to visit your page and interact with it can help your page rise up on our browse pages."
- Search is "optimized for Direct title search." Tags feed browse pages only. "Abusing the tagging system may result in
  your page being deindexed entirely."
- Devlogs: "Devlog posts are distributed to our users through email digests," and devlogs are indexed "even if no files
  are uploaded."
- How "New & Popular" ranks pages: not written down anywhere I found. NOT ESTABLISHED.

**Big 2026 change (CONFIRMED, staff post "October updates on indexing", 10/19/2026, https://itch.io/t/7172464):**
- The review gate was made "much less strict." About 215,000 stuck pages were released. "Total number of indexed pages
  well over 2 million." Over 10,000 spam and malware accounts banned in the same week.
- "We will not be doing this" about charging to publish (like Steam). Publishing stays free.

**Account limits (CONFIRMED, FAQ):** "The number of project pages an account can create is limited." The number is not
published. "Limits are only raised for accounts that can show there is interest in the work they've already published."

**Jams (CONFIRMED):**
- https://itch.io/jams shows 632,469 games made for jams. Jams starting this week: PROCJAM (procedural generation, starts
  12/4, 467 joined) and 7dfps (starts 12/4, 287 joined). The biggest this week is a gambling-themed jam (3,545 joined):
  skip it under P-0112.
- Rule: "Please do not submit your project to a jam without consideration, merely to increase exposure ... your account
  will lose jam submission privileges." Many jams also only accept projects made after the jam starts.

**How crowded, counted live today (CONFIRMED, browse page counts):**

| What | Count | Page |
|---|---|---|
| All games | 1,870,999 | https://itch.io/games |
| Browser (HTML5) games | 912,488 | https://itch.io/games/html5 |
| New games, last day | 2,559 (1,602 HTML5) | https://itch.io/games/last-day |
| New games, last 7 days | 19,491 (12,299 HTML5) | https://itch.io/games/last-7-days |
| ...of those, tagged AI | 11,706 | https://itch.io/games/ai-assisted/last-7-days |
| ...of those, tagged No AI | 4,843 | https://itch.io/games/last-7-days/tag-no-ai |
| All game assets | 167,544 (96,433 paid, 71,111 free) | https://itch.io/game-assets |
| New assets, last 7 days | 5,848 | https://itch.io/game-assets/last-7-days |
| ...of those, tagged AI | 3,912 | https://itch.io/game-assets/ai-assisted/last-7-days |
| Pixel art assets | 53,880 (1,813 new this week) | https://itch.io/game-assets/tag-pixel-art |

Plain read: about 6 in 10 new games this week carry the AI tag. An AI-tagged page from a new account starts at the
bottom of a very full pile, and buyers can hide that whole pile with one click.

## 8. The 2025 payment-processor trouble, and where it stands

**CONFIRMED, https://itch.io/updates/update-on-nsfw-content (7/24/2025):** itch.io "deindexed" adult NSFW content from
browse and search after its payment processors raised concerns, with no warning to creators. It "suspended the ability to
pay with Stripe for 18+ content." It said losing PayPal "would prevent us from sending payouts to many people."

**CONFIRMED, https://itch.io/t/5149036 (7/31/2025):** "Today, we are re-indexing free adult NSFW content." Paid content
would come back "slowly." "Stripe is currently unable to support sexually explicit content."

**Today:** I found no itch.io post from 2026 on paid adult content. Whether it is back, and through which processor:
NOT ESTABLISHED. The newest itch.io update list shows nothing on it after 7/24/2025 (https://itch.io/updates).

**Why it matters to us:** we sell no adult content, so the rule itself does not touch us. The lesson does: card companies
can make itch.io change its rules in a day. Keeping heartbeatobservatory.com as home, with itch.io as one more door, fits that.

## 9. Our own hard limits, checked against itch.io

- P-0112: itch.io's own rules already ban "anything that resembles real money gambling" and paid contest entries. No conflict.
- Private things (the creature, Tessa, Sapling, creature minds): never listed. Nothing here needs them.
- Accounts: none made. Making one, and the tax interview, are separate steps for later.

## Still NOT ESTABLISHED (could be checked next)
1. PayPal's exact payout fee on an itch.io payout to a US account.
2. Whether itch.io collects Indiana sales tax on our downloads in Payouts mode.
3. How a "Mobile Friendly" itch.io embed acts on today's iPhone Safari (our own test would settle it).
4. Whether a browser-game page can also carry a paid download file on the same page.
5. How "New & Popular" picks pages.
6. Whether itch.io staff would treat an AI-team-made game as "minimal human intervention." The rule is about mass-made pages,
   but the line is their call.
