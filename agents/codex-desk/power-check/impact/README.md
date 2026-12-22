# Power Map 1.1 • Income and budget effects

Jaron asked what the Indiana rate changes for a person and for the state. The source is the first release from origin/main at 84563f40 plus the records listed in ripple.py. The earlier version matched the source from git before editing. A live check also confirmed Claude’s redirect for URLs without the last slash. Ignore the unused slash-fix.patch.

Publish the eight files inside release-1.1/powermap/indiana/income-tax/ relative to the site root. Overlay these files only. Preserve all 1.0 files and the existing subdomain routing. The original shared checkout has unrelated local edits and was left alone. The six answers and 450 roll positions are unchanged.

The estimate is elementary arithmetic on a constant annual taxable amount. The reference is the 2022 calendar year. Per-check values spread a rounded annual difference evenly across the selected number of paychecks, rounded to cents. No query, storage, network function or third-party library handles the entered value. The separate PDF exports always illustrate $40,000 and 26 checks. The legislature’s annual loss estimates compare different schedules and are not additive. The budget agency estimates are also shown. No equivalent change in a named service is established by these records.

Run python -B build.py, then brief.py with ReportLab. Keep previous dated editions when updating. python -B verify.py checks dated clauses, IT-40 forms, votes, correction examples, figures and links and all six fourteen-page briefs. node phone.mjs covers calculator examples and invalid input, pay frequencies, switchable dates, WebKit display, controls and failed refresh. node print.mjs exports the page including the open calculation and fiscal data. python -B check-links.py checks source destinations separately. Its output is iphone-links.json. New source PDFs are saved under ../votes22/fiscal/, ../votes-later/fiscal23/, ../forms/fiscal25/ and ../evidence/.

Reviewed in software. No test on physical Safari or VoiceOver, printed paper, or actual payroll system. Publication and public route belong to Claude.
