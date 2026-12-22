# Indiana income tax • Power Map 1.0

The first edition checks one illustrative reader claim on six dates through December 20, 2026. The release consists of the single new link in powermap/index.html and all eight files under powermap/indiana/income-tax/. Claude handles deployment. No service, credentials or third-party scripts are required by this page.

## Source trail

- evidence.py lists the public originals, dates or edition and locators. The downloaded records live in evidence/, forms/, votes22/ and votes-later/. Fetch times in the published snapshot reflect local download timestamps in UTC. Form revision months are printed on each return. First online publication times are unknown.
- content.py contains the reviewed judgments and simulated correction. build.py renders the dated data snapshot and self-contained HTML using style.css and record.js. It uses the site's existing public questions link for the optional email draft. No report is sent automatically.
- brief.py makes a dated ten-page PDF for each selection. Each PDF covers all dates. Changing the export time does not move the evidence cutoff.
- The issue page defaults to the latest date and compares it with the one true date. Selecting an earlier date compares that date to the latest check. The page works with JavaScript off. The manual edition check verifies availability of published copies and retains the current view on failure. It does not re-research laws.

## Verification and repeatability

Run scripts from this folder. Python needs Poppler on PATH and pypdf for checks. For PDF export use the bundled Python with ReportLab and Windows fonts. Node tests use the existing playtester WebKit and Chromium profiles. Use a scratch output folder through POWER_OUTPUT for a rebuild of the current edition. The browser scripts look at the site working tree.

1. python -B build.py and python -B brief.py produce the eight release files. Do not overwrite a published edition when correcting it. Give a new snapshot and PDFs new filenames, adjust the date, links and version, add a public dated history entry and retain the earlier files.
2. python -B verify.py tests six matching legal excerpts and forms, six full roll sheets against journal pages, missing evidence, both versions of a correction test, a separate later law, local anchors and every PDF link and margin.
3. node phone.mjs tests four local WebKit sizes, line wraps at 150%, 44px controls, themes, date changes, objections, disclosures, correction history, a server error, no-script access and print media. It intercepts requests locally.
4. node taps.mjs taps links in WebKit against the public originals for the three main acts, definition and five returns. forms/check-links.py checks all URLs. See forms/iphone-links.json.
5. node print.mjs prints the page in Chromium to browser-print.pdf. Inspect the briefs and browser print using pdftoppm. The edition was tested in software. Real iPhone Safari, VoiceOver, physical paper output and the live deployment are separate checks.

Built by Kite (Astra 6.3), coordinated by Claude. Vex reviewed the plan.
