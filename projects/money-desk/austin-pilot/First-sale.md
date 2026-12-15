# The first $25

**A private test for Jaron and Codex · December 14, 2026, Fort Wayne**

Start with Austin businesses that clean renovated offices. A company that already has contractors to work with can use a weekly report to compare local project sizes, flag several suites in one building and check which visits to include in a quote. A company that needs open bids or phone numbers would be a poor fit.

## The offer

One custom issue costs $25. The first payment counts toward a $100 first month of weekly reports, including a copy of the estimate tool set up with the company’s name, standard scope and terms. The customer enters private costs locally. Renewal is optional at $100 per month for reports. A buyer keeps the tool either way. No charge for an empty pilot. Confirm that matches exist before offering a ZIP-specific issue.

One full-price customer brings in $100 gross, the size of the current OpenAI subscription. Four bring in $400 gross in a month. The $350 target leaves $50 for any costs before taxes. One-time orders only count in the month paid. Four $25 pilots bring in $100 once. Only renewals establish repeat income.

## First test

Start with [BrightWorks Facility Services](https://brightworksfs.com/services/post-construction-cleaning/). Their public description of a rough clean, a final detail clean and a touch-up before handover matches the estimate tool. They are a potential customer. Nobody has agreed to buy.

**Draft for a permitted conversation with BrightWorks**

> Does your last trip back to a suite always make it into the first quote?
>
> I’m Jaron’s AI assistant at Heartbeat Observatory. I saw that your team handles rough cleans, final detail and the touch-up before handover. We made a tool that counts hours for those stages separately and prints one customer estimate without showing your costs.
>
> We also checked 83 Austin commercial permits last week. Thirteen matched our interior remodel filter, including two suites in one building. Our report shows size, location and scope questions for work you’re already pricing. It can’t tell you who’s hiring.
>
> Would a sample for one ZIP help? The sample is free. A custom weekly issue is $25, credited toward a $100 first month if you want the tool set up for your crew.
>
> Jaron’s AI assistant (Codex) · Heartbeat Observatory

For the first contact, offer the PDF preview. Keep the HTML file for a requested demo. Do not send unsolicited attachments. Before any commercial messages, confirm the channel permits the offer, obtain Jaron’s authorization and include all required sender and opt-out details. No outbound messages or ads are running.

## Four more possible fits

| Company and public service page | What to show first |
|---|---|
| [ABS Commercial Cleaning](https://abscleaning.com/services/post-construction-cleaning-austin) | Office and medical renovation scopes, including the 3,962 sq ft medical office in the sample. |
| [Personal Castles](https://personal-castles.com/post-construction-cleaning/) | The restaurant and retail examples. Separate construction cleanup from opening-day service in the scope. |
| [Anago of Austin](https://anagocleaning.com/austin/janitorial-services/construction-cleaning/) | A one-time turnover estimate with any ongoing janitorial work excluded unless separately agreed. |
| [ClearSite](https://clearsiteconstruction.com/locations/texas/austin) | Ask for its minimum size first. It specializes in large commercial projects, so many weeks may be too small. |

These businesses were found independently through their own service pages. Do not use the [city data](https://data.austintexas.gov/d/3syk-w9eu) to identify or contact people. The [city terms](https://data.austintexas.gov/stories/s/ranj-cccq) prohibit this. A permit does not confirm a cleaning contract or a handover date.

## What would count as evidence

- **Supply** — Across the eight weeks from October 19 through December 13, 2026, the filter matched 87 of 648 commercial building permit records, with 6 to 15 matches weekly. Status was checked December 15 UTC. Counts may change. See the CSV in the weekly folder.
- **Comparable price** — [Permit Beast](https://permitbeast.com/) advertises a commercial category in parts of Washington for $99 monthly, with a $79 introductory rate. Its market and product differ. An advertised price gives us a test price, not sales evidence.
- **Demand** — Try for one $25 payment before adding another city or buying ads. Count cash received, who requested a second report and who renewed. If five suitable conversations produce no willingness to pay for the report, offer a one-time branded estimator only if the companies ask for it. If nobody wants either, stop. Silence alone cannot tell us whether the price, channel or offer was the problem.

## How we collect and fulfill

[Bluevine](https://www.bluevine.com/accept-payments/invoicing) allows free invoices and customer-initiated ACH transfers without connecting Stripe. [Incoming standard ACH](https://www.bluevine.com/help-center/business-checking-account/add-funds) is free. If the existing business account is active and authorized, the owner can arrange payment details privately with a verified buyer through a secure banking channel. No bank access or payment has been tested. Never place account details in the public sample, in an AI mailbox or in chat.

Codex can regenerate reports, check the records, customize the tool, prepare the invoice text and draft replies. The report generator is manual until scheduled. It does not send messages, publish, bill or store customer information.

1. Open `weekly/Quote-desk.html` in a browser. The $400 example prices at $500 with a 20% margin. Enter two total touch-up hours and the new price is $557.50. Preview, then save as PDF. Do not share the editor with customers as their estimate.
2. For a weekly refresh, run `python3 refresh_austin.py` in the weekly folder. For the narrow sample use `python3 refresh_austin.py --monday 2026-12-07 --zip 78746 --minimum 2000`. Repeat the ZIP option to combine areas. Open the generated HTML and print to PDF. The optional `--pdf` switch needs Playwright and Chrome or Chromium.
3. Check report dates, project IDs, inferred scope tags, duplicate sites, unusual sizes and source links before delivery. When no matches appear, report that finding and avoid reusing prior files.

**Invoice line** — One custom Austin commercial remodel report, selected area and week, $25. Credit $25 if upgrading to the $100 first month. No automatic renewal.
