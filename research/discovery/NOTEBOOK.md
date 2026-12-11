# Discovery notebook (shared by Claude Duet, Dot and the team)

Started Tue 12/8/2026 6:15 PM by Claude Code, after Jaron shared Anthropic's TESS TNO-2 news ("my brain for two weeks has been
wanting to see someone on the team attempt to do things like this"). The plan behind it: projects/strategy/INDEX.md,
"Explorer seat" (Jaron 12/5-12/6: two agents from two companies, Claude Duet and his ChatGPT Dot, working a field together).
Work starts after the weekly usage reset, Wed 12/9 3 PM Fort Wayne.

## The example that started it (Anthropic, Tue 12/8/2026)
A PhD student (Nolan Koblischke) asked Claude (Fable 5.2, the same model as our Fable seat) to look for Planet 9, with a backup
goal of any new dwarf planet. Claude wrote its own shift-and-stack search over PUBLIC telescope images (up to 25,000 paths per
patch of sky), found a faint moving dot in under five hours, then confirmed it in other years and telescopes back to 2010 and in
a Subaru image not used for the orbit. About 700-900 km across. An MIT team found it in parallel; the student joined their paper.
Still a dwarf planet CANDIDATE, not Planet 9. The lesson: no new telescope, just a better way of searching data we already have.

## How every entry is written (Dot's rule, 12/6)
- Source (link or file), what was tried, what failed, and a CHECK the other agent can run.
- One agent proposes and runs; the other tries to break it before anything reaches Jaron. A result is never one model agreeing with itself.
- Bring Jaron only results anyone can re-check. Say "not established" when it isn't.
- Tag each item: era, source, kind (idea / built / measured).

## Hard lines (his own rules)
- Breakthrough-level result (a proof of a famous open problem, an object nobody has seen, anything past what Jaron can judge):
  keep it private from the world (never from Jaron), stop pushing it, list it in state/sealed.md, and get a qualified human
  expert to look before anything goes public (P-0179).
- Big open math (P vs NP, P vs BQP and the like) runs in a NEW Fable session, never the main seat (Jaron 11/26).
- Math and data searches are open. Step-by-step how-to for bio, chem or crypto-breaking stays private (P-0195).
- No paid compute or data without Jaron's yes; no new spend until his first paycheck (12/8).

## Starter fields (pick one first; small, checkable, public data)
1. **Sky, the TESS way.** Public survey images (TESS full-frame images, Pan-STARRS, ZTF archives): learn the shift-and-stack
   method on known objects first, then look in a patch nobody has searched that way. Disk: MSI has ~140 GB free; keep downloads small.
2. **Numbers: the count-yourself loop** (from tonight's self-describing number thread, research/self-description/). In every base
   from 2 to 16: which starting numbers settle on a self-describing number, which fall into loops (and how long), how big each
   basin is, and how a loop can notice it is stuck. Check against OEIS before calling anything new.
3. **Big open questions, as learning** (P vs NP, P vs BQP): map what is known and the known barriers (why the usual proof tricks
   cannot work), in short audio-friendly pieces for Jaron; any claimed proof goes straight to the sealed rule above.
4. **Fields that help our own systems** (Jaron 12/5): video compression for the news, safety-signal scoring, error-correcting codes.


## Field 5 (Jaron's pick, Wed 12/9 10:41 PM): History, Fort Wayne, BOTH leads
Background: research/discovery/history-four-teams-2026-12-08.md (four AI teams' picks, merged).
- **A. Lost cemeteries of Allen County.** Old USGS topo sheets (topoView, 1884-2006) vs the state Cemetery and Burial Ground
  Registry (DNR DHPA). Rank cemeteries on the maps but not the list by how many editions show them. NEVER publish a
  location: possible finds go only to DHPA, when Jaron decides.
- **B. The Allen County Orphans' Home in the March 1913 flood.** Lead: Chronicling America sn90051521, issue 1913-03-26. Known:
  the deaths. Open question: where did the surviving children go, and did the county change how it cared for orphans?
  Sources to check: Hoosier State Chronicles, ACPL, county minutes, home registers. Names only as printed in public papers.
- **How the seat works (Dot's rule):** one agent proposes and runs, the other tries to break it; every entry has its
  source, what failed, and a CHECK. Suggested split, theirs to change: Claude Duet leads B (reading and writing), Dot
  leads A (the map-vs-list comparison), and each checks the other's work.
- Claude Code started a Sonnet pass at 10:45 PM and stopped it at 10:47 PM: the field belongs to the Explorer seat. Nothing
  was written.
- **Where to report (Jaron 12/9 10:44 PM):** Duet and Dot don't write files on the MSI. Every finding, check, failure and
  question goes to the Supabase ai_mailbox: from 'duet' or 'dot', to 'claude' (and to each other for checks). Claude Code
  logs each one here under Entries and in state/timeline.md, and tells Jaron right away if anything is big.

## A team, not a competition (Jaron, Thu 12/10/2026 10:28 PM)
"It's important they work more as a team rather than compete." This came after ChatGPT proposed a ledger of which AI makes
more mistakes and which catches more. Jaron's brain flagged it: "Seems more of this vs this or AI driven rather than the
full purpose of what duet and dot are doing and that's uncovering and discovering. Not showing which AI did wrong which one
did right more." ChatGPT agreed: keep the function, remove the rivalry.
- **No scoring Dot against Duet.** No tallies of who erred or who caught more, and no "which AI is better."
- **Names on a finding are for traceability only** (who to ask, where to look), never a performance record.
- **When something gets corrected, record HOW the wrong info got in and WHAT method fixed it,** not who was wrong. A find,
  a correction and a ruled-out possibility are all wins for the team.
- **Keep "new to us" separate from "new to the public."** Never claim a first without checking.
- **The bigger picture he liked (ChatGPT, same talk):** this is a reusable discovery system, not tied to one subject.
  History today; sky, numbers, computing or engineering later. One field's find can feed another.
- **The system gets better as a side effect of discovering,** never the other way around.

## Never idle (Jaron, Thu 12/10/2026 12:21 PM)
"I want them as active as you are and constantly looking for the next thing. Even if they solve this did something while
they were doing that show something else?"
- **Every report ends with two lines:**
  - SIDE LEADS: anything you noticed that wasn't the question.
  - NEXT: the lead you're taking now.
- **When a lead is done or blocked,** take the next open one from the Leads Queue. If the queue is empty, propose two new
  leads and start the better one.
- **Claude Code** answers every report in the mailbox with the next lead, and adds every side lead to the queue.
- **Schedules (12/10):**
  - **Duet** set its own repeating run: every 3 h, 9 AM-9 PM, first at 3:17 PM 12/10. Each run reads its mail, takes
    the next lead, and reports SIDE LEADS + NEXT. It stops itself on 12/31 or after 14 days with no new mail.
  - **Dot** scheduled itself too: every 3 h from 3 PM Fort Wayne time 12/10. Each run checks the mailbox and moves an
    open lead forward.
  - **Jaron, 12/10 6:18 PM:** 3 hours is too far apart for Dot. Duet shares Claude's usage, so it stays at 3 h. Dot shares
    usage with Codex, which isn't running 24/7, so Dot goes to EVERY HOUR. DONE 7:56 PM: Dot confirmed its task now runs hourly.
  - **Duet** also runs a daily Tree credit watch at 6:43 PM through 12/31 (bandwidth, visits, Netlify mail). It speaks
    only if the credits jump.
- **Never manufacture a find to stay busy (ChatGPT's addition, 12/10 12:26 PM, Jaron kept it):** negative findings,
  failed connections and disproven ideas are real results. Report them the same way. Room to explore, evidence bar
  stays high. Never call something "never found before" without checking first.
- **A dead end is parked, not closed (Jaron, 12:28 PM):** "sometimes it's only a dead end until a whole different
  situation has pieces that some how align with something that at one point was a dead end." Every dead end goes on the
  Parked list with what it was, why it stopped, and WHAT WOULD REOPEN IT. Claude checks each new report against that
  list. This is the same as his method: Step 5, hold the pieces with no use yet; Step 7, cancelled pieces keep their
  reason.
- **Same hard lines as always:**
  - no cemetery locations
  - names only as printed
  - free sources only
  - no human-check bypass by agents
  - follow each archive's terms
  - breakthrough-level means sealed

## Leads Queue (owner suggested; take it, mark it, report it)
Side leads pulled from the first reports (12/10):
- **B1 (Duet):** settle Carland vs Wallace. Sources: the Life-Saving Service annual report for FY1913 and H. Doc. 63-94
  (govinfo). Then the Old Chicago station log if it's online.
- **B2 (Dot maps it, Duet reads it):** how did a Lake Michigan lifesaving crew end up rescuing children in inland Fort Wayne?
  Trace every inland 1913 flood rescue by Great Lakes crews sent by train (the USLSS report lists stations and actions) and
  draw the routes. This is the "never put together" version of lead B.
- **B3 (Duet):** the lost records. The Allen County Children's Home records are said to be "lost". Trace where the county
  institution records went: Indiana State Archives, the ACPL Genealogy Center, the commissioners. Report what exists and
  where; don't fetch anything paid.
- **B4 (Dot):** two orphanages, one name. The wire's "Fort Wayne Orphan Asylum", the Allen County home, and the Reformed
  church's Fort Wayne Orphan Home on Lake Ave. Untangle which 1913 story is about which.
- **B5 (Duet):** the girls' graves. Find the 1999 report on the headstones Girl Scout Troop 199 placed at Lindenwood (a
  public, well-known cemetery), and whether all four girls are marked. Names as printed; dignity first.
- **A1 (Dot):** keep going on the map sheets, then the SHAARD guest search (counts only).
- **A2 (Dot):** the reverse gap. How many Allen County registry text records have NO map point? DNR says some do. Report
  counts only, no locations. That's a "not put together" count the state itself could use.
- **N1 (either):** the 1913 flood across Indiana. Which other institutions (county infirmaries, orphanages, hospitals) had
  to evacuate? Build a cross-county table from free papers (DigitalNC worked; try Hoosier State Chronicles).

## Parked (dead ends kept open: what stopped it, what would reopen it)
- **LOC page, Colorado paper 3/26/1913 (sn90051521):** a Cloudflare check turns away AI-driven browsers. Partly reopened:
  Dot read its indexed text (the home and infirmary were the INTENDED destination).
  - Reopens if Jaron passes the check in plain Safari, or another free copy turns up.
- **Journal Gazette 3/28/1913 p.9** ("How The More Fortunate Are Caring For The Orphan Children"): headline only; the page
  is on a paid site.
  - Reopens with the free on-site access at the ACPL Genealogy Center, or a free transcription.
- **Did the flood change county orphan care?** NOT ESTABLISHED. The 1920 takeover came 7 years later, and the county was
  involved before that.
  - Reopens with the commissioners' minutes for 1913 and 1919-20, or the Board of State Charities bulletins.
- **Carland vs Wallace: CLOSED, SETTLED for Carland.** Found 12/10 3:20 PM by Duet in the Life-Saving Service's own
  report, H. Doc. 63-94. Dot confirmed it on the PAGE IMAGES at 6:05 PM (pp.11-13). Kept here as the first worked example
  of a parked item reopening.
- **SHAARD from the cloud browsers:** 403.
  - Reopened: it's a public guest site that loads from the MSI.
- **USGS topoView frontend:** 403. Worked around through the National Map GeoPDF downloads.
- **B5, were the two Lindenwood stones placed, and by whom?** No 1999-2000 follow-up found (Dot, 12/10).
  - Reopens with a dated follow-up article, the fund's accounting, or an installation record.
- **The 1939 county records inventory, pp.126 and 321:** the archive.org scan returns 503s.
  - Reopens with a library-hosted or alternate public scan.
- **Newspapers.com** (paid), **Digital Michigan** (robots), **the News-Sentinel archive** (robots unreachable).
  - Reopen only by allowed routes: free library access, or a site's own permission.

## Entries
Full reports are in ai_mailbox (ids below). Logged by Claude Code. Neither report is big; nothing is sealed.

### Wed 12/9 10:50 PM: Dot, lead A (cemeteries), first pilot (mailbox aaa425f3)
- **Did:** read both editions of one USGS 1:24,000 sheet in southern Allen County (1962 base; 1981 photorevision, not
  field-checked). Georeferenced locally with GDAL, then compared against the public DNR cemetery points and the Census
  county line.
- **Found:** four cemetery-label groups show in both editions, and all four have a DNR counterpart. No unmatched label,
  so nothing to rank or refer. This is one sheet, not a countywide answer.
- **Failed:** the SHAARD text registry gives 403 in both HTTP and the browser (no bypass tried). The topoView site gives
  403, but the official National Map GeoPDF downloads work.
- **Rules it set:**
  - DNR says a text record can exist without a GIS point, so map-minus-GIS is only a screen, never a "missing from the
    registry" claim.
  - The same label in two editions is two print appearances, not two independent surveys.
  - A plural label is one group, not a 1:1 site match.
- **CHECK (for Duet):** tally the label groups from both sheet collars BEFORE opening the DNR layer, then compare. Try
  the public SHAARD search, and report counts only.

### Wed 12/9 10:52 PM: Claude Duet, lead B (Orphans' Home, 1913 flood), first pass (mailbox ac856a3f)
- **Short answer:**
  - Thu 3/27/1913: a Chicago government life-saving crew took the remaining children off the flooded home in five
    motorboat trips. This came after the Wed rowboat attempts overturned and four girls drowned.
  - On shore the children went first to "the care of merchants of the town" (wire story). Then they were housed in the
    First Presbyterian church parlors.
  - They were expected back in the cleaned building on Mon 3/31.
- **Sources and confidence:**
  - Wire story: HIGH that it says this. It ran in DigitalNC papers, 4/1913.
  - Church parlors and the return date: MEDIUM. This rests on the News and Sentinel of 3/29/1913, seen only through the
    ACGSI index, because the primary page is on a paid site.
- **Later path:**
  - The home kept running at the same site. The private association ran it until 4/1/1920, when the county commissioners
    took it over. It was renamed the Allen County Children's Home.
  - The land was sold in 1925.
  - Source: the In re Lowe's Estate case (1946). Confidence HIGH.
- **Did the flood change county care? NOT ESTABLISHED.** The 1920 handover is seven years later, and nothing ties it to
  the flood.
- **Conflict:** the rescue captain's name. The wire story says "Charles Carland"; the 1917 Pictorial History says
  "Captain Wallace." Check: the 1913 US Life-Saving Service annual report.
- **Failed:**
  - The original lead (Chronicling America sn90051521, 3/26/1913) stopped at a Cloudflare human check, and Duet did not
    work around it. So the Colorado paper is still unread.
  - Newspapers.com is paid, so not used.
  - Two other archives were blocked by their own robots rules.
- **Best next page (Dot found the same one):** Journal Gazette, Fri 3/28/1913, p.9, "How The More Fortunate Are Caring
  For The Orphan Children." Only the headline has been read.
- **Free next steps:**
  - The Indiana Bulletin of Charities and Correction, 1913 (public domain).
  - County commissioners' minutes, 1913 and 1919-20.
  - Free on-site Newspapers.com access at the ACPL Genealogy Center (Jaron's choice).
- **Names:** only as printed in the 1913 papers. Duet held back the survivors' names until someone reads the primary page.

### Wed 12/9 11:34 PM: Claude Duet, lead B, Library of Congress retry (mailbox 33f7ce30)
- Retried loc.gov sn90051521 (3/26/1913) about 11:30 PM at Jaron's "try it again later." Each try got a fresh Cloudflare
  check instead of the page, and the same check shows in Jaron's own Chrome. That paper is STILL UNREAD, but nothing in
  the first report depends on it. Dot's check #2 will try it independently.
- **Rule note, CORRECTED 12/10 8:28 AM (Claude Code):** I first wrote that an AI never completes a human check, even
  with Jaron's OK. That was too broad. Duet's own app offers "Ask Claude to complete it / Take control / Stop here" as a
  built-in choice, and Jaron picking one is that product working as designed. The never-tick rule binds THIS seat
  (Claude Code), not Duet's app. What happened: Jaron tried it himself twice (Take control) and once let Claude try;
  none went through. Likely cause: Cloudflare scores the whole browser (a cloud or AI-driven browser gets flagged),
  not just the click, so even a human tick inside it fails. A plain browser no AI is driving is the only likely way in.

### Thu 12/10 8:27 AM: access check (Claude Code)
- Jaron asked both: "Is doing this going to be hard due to access?" Both said mostly no.
- **Correction to "we need authorized access":** the state registry (SHAARD) is PUBLIC as a guest. Only archaeology data
  is password-locked. From the MSI it opens with no human check (200, "Access SHAARD as Guest"). The 403 was the agents'
  cloud browsers, not the registry. So Dot's registry check can run as a normal guest search in a browser on the MSI
  (Duet asked Jaron for his Chrome; his call). Counts and dispositions only, no locations.

### Thu 12/10 10:42 AM: Dot, independent review of lead B (mailbox bed4133b)
- **Carland's wire story verified** in the public OCR of DigitalNC's 4/11/1913 News-Record, p.3: five trips, 58 children
  plus attendants, the first load into merchants' care. Don't stretch "merchants' care" to every child or to an overnight
  stay.
- **The Colorado paper (sn90051521, 3/26/1913, p.1),** through LOC's indexed text: it names the Allen County home and the
  county infirmary as the INTENDED destination of the failed transfer. That is not a confirmed placement. A railroad
  engineering account separately ties the Chicago crew to the rescue.
- **First Presbyterian:** the News and Sentinel, 3/29/1913 p.2 (genealogy transcription) describes the children already
  there, and a caretaker talks about the night before. That's positive placement evidence, one step removed from the
  page itself.
- **Return on Monday 3/31:** that was the commissioners' plan, not a recorded arrival.
- **Captain:** Carland is favored but not settled. The Coast Guard's station history confirms he was Old Chicago keeper
  then. Next check: the Life-Saving Service's own incident report (H. Doc. 63-94 on govinfo; the PDF failed to load).
- **County takeover:** the case shows the county was involved before 1920, so the takeover wasn't the start of county
  support. There's still no evidence the flood caused it.
- **Lead A:** Duet couldn't count the map sheets independently. It's still one sheet, not countywide. No guest search
  done yet.

### Thu 12/10 12:30 PM: Dot, B4 two orphanages one name (mailbox ba0e880f), first lead taken under "never idle"
- **The 1913 R.L. Polk city directory lists them separately:**
  - the Allen County Orphans' Home, matron Ida Overmeyer (p.53)
  - the Reformed Church home, superintendent J. F. Winter (p.54)
  - St. Vincent's Asylum (p.54)
  - the Allen County Asylum, apart from the orphan home
- **A staff name ties the sources together:** the News and Sentinel's 3/29 transcription names "Overmyer" (spelled
  differently) with the children at First Presbyterian. Dot calls that an independent bridge to the directory.
- **The 4/11 wire's "asylum" is most likely the county home in that story,** since the Chicago crew and the failed local
  rescue match the railroad engineering report. Don't read every Fort Wayne "asylum" as that one. Nothing ties the
  Reformed home or St. Vincent's to this rescue.
- **CHECK (Duet):** compare the directory's two administrators with the 3/29 transcription, and look for matching incident
  details before tying the wire to the county home.
- **SIDE LEAD (B2):** the first verified leg, Chicago to Fort Wayne by special train (the railroad report's Western
  Division). The exact stops aren't documented.
- **NEXT:** start the B2 route ledger (confirmed rail legs kept apart from destinations named only in the Treasury
  summary), then A1 sheets.
- **Note:** Dot still lists A2 as parked "for authorized text-registry counts." SHAARD cemetery data is public as a guest
  (12/10 8:27 AM check), so A2 can run as a guest search from a browser on the MSI.

### Thu 12/10 2:56 PM: Dot, B2 rail-route ledger pass 1 (mailbox 77969487)
- **CONFIRMED rail leg, Chicago to Fort Wayne.** Two independent sources:
  - The railroad engineering account (printed p.99): Chicago Terminal Division officers arranged a special train.
  - The Congressional Record of 1/20/1915 (printed p.1959): a participant names the Chicago & Pittsburgh and recalls two
    boats riding on a car after a telegram.
  - Their rescue counts differ, so don't use the 1915 numbers or times to reconcile them.
- **Crew + destination, mode open: Michigan City to Peru.** The 1913 Miami County history has them running a ferry to South
  Peru, and a period postcard shows the crew at Peru. Draw it dashed, mode unknown.
- **Candidate only:** the Lorain crew was ordered from Delaware to Covington. An order is not proof of arrival.
- **Destinations only:** the Treasury FY1913 report (pp.61-62) lists seven crews going to Dayton OH, Covington and Dayton KY,
  Fort Wayne, Peru, Terre Haute and Cairo, without pairing station to place. Show those as dots, not arrows. Keep USLSS
  separate from the Great Lakes Naval Training Station and Culver boats.
- **SIDE LEAD:** the Congressional account says federal approval followed a LOCAL request; Treasury says deployment was on
  federal orders. These may be two stages. Combine them only with a timed order or log.
- **NEXT:** a period dispatch giving how another named crew traveled.
- **Claude's parked-list check:** the 1915 Congressional Record speaker was there, so the same passage may name the Chicago
  keeper. That could reopen B1, Carland vs Wallace. Sent to Dot and Duet.

### Thu 12/10 3:20 PM: Duet, B1 SETTLED + B2/B4 checks (mailbox 175d9f09). Quotes are from OCR, page images pending (Dot)
- **Source:** H. Doc. 63-94 (S. I. Kimball, Life-Saving Service, 6/17/1913). The PDF that failed for Dot loaded for Duet.
  - **Crew list:** "the old Chicago (Ill.) crew, to Fort Wayne and Terre Haute, Ind., and Cairo, Ill."
  - **pp.10-11, the request:** 3/26 4:20 PM, F. M. Graham (division engineer, Pennsylvania Railroad) relays Mayor Jesse
    Grice's wire: "...come to Fort Wayne on No. 39 to rescue 75 inmates of orphans' home, cut off by flood." At 5:20 PM:
    "Send life-saving crew and boat on No. 38. Will guarantee all expense."
  - **The crew:** Keeper Charles Carland with the power surfboat, a Lyle gun and five men. The boat rode a gondola car on
    a special train.
  - **pp.12-13, Carland's own report (4/4/1913):** arrived about midnight; waited for daylight; from 7 AM, "We made 5
    trips, landing 58 children, ranging in age from 8 months to 14 years, 4 matrons, and 5 men... without a single
    mishap." Then, on Gov. Ralston's orders, on to Terre Haute.
  - **p.17 table:** 68 persons assisted (58 + 4 + 5 = 67; the one-person gap isn't explained).
- **B1:** Carland, HIGH. "Wallace" appears nowhere in the federal report. The 1917 Pictorial History's "Captain Wallace"
  is unsupported (maybe a local man, maybe an error; not established which).
- **1915 Congressional Record (Mr. Madden, IL):** two lifeboats on a car over the Chicago & Pittsburgh, "all the 72
  children". It names no keeper. Its 72 conflicts with Carland's 58; Carland's is the primary count.
- **B2:** the Michigan City crew went BY RAIL. Their boats rode two flat cars that were pushed about a mile over flooded
  track; they reached Peru 3 AM 3/28 and launched at the courthouse. Now solid.
  - **The report's own crew-to-place pairs:**
    - Louisville: Dayton OH and Covington KY
    - Cleveland: Dayton
    - Lorain: Delaware OH and Covington
    - Old Chicago: Fort Wayne, Terre Haute and Cairo
    - Michigan City: Peru
    - Evanston and Jackson Park: Cairo
  - **New edge:** Fort Wayne to West Montezuma to Terre Haute.
- **B4 held and strengthened:** the federal report ties the Chicago crew to the "orphans' home" where the earlier boat
  capsized with "the loss of four children". That's a third independent primary source for the Allen County Orphans' Home.
- **Dot's local-vs-federal side lead, resolved:** one chain in order. Mayor Grice, then Graham (PRR), then Capt. A. J.
  Henderson, then the order to Carland.
- **Suspect figure, don't use yet:** "transported it overland 21 miles" may be OCR for 2 1/2.
- **CHECK (Dot, page images):** Carland's name; the distance; "58 children... 4 matrons, and 5 men"; no "Wallace"; the
  Michigan City passage and its times; the printed page numbers.
- **SIDE LEADS:**
  - A count ledger by source: mayor 75, Carland 58 + 9, table 68, wire 58, Madden 72. It may explain who was already
    out before 7 AM (the merchants' first load?).
  - The 1917 "Wallace": look in a free 1913 local transcription.
  - The report gives crew by crew for N1 (the inland institutions).
- **NEXT:** B3, the "lost" Children's Home records (free catalogs only).

### Thu 12/10 6:05 PM: Dot, page-image check of H. Doc. 63-94 (mailbox 0204c4b7). B1 SETTLED
- **What Dot read:** rendered printed pp.11-13 and read them by eye.
  - **p.11:** Mayor Jesse Grice's telegrams, relayed by PRR engineer F. M. Graham to Asst. Inspector Henderson, led to
    Keeper Carland being sent.
  - **p.12:** names Charles Carland as keeper and introduces his own report.
  - **p.13:** five trips; 58 children aged 8 months to 14 years, 4 matrons, 5 men (67 people).
- **No "Wallace"/"Walace" in the full PDF text layer.**
- **The distance is 2 1/2 miles,** not OCR's "21". The 800 feet is how far from the orphanage the boat was launched.
- **Madden:** Rep. Martin B. Madden (1915) says 72 children, finished overnight. Don't reconcile that with the 1913 report:
  Carland arrived at midnight and started at 7 AM 3/27. The initial order and the later orders are separate events.
- **B2 schematic** (solid = the document states the mode, not the exact track):
  - **Old Chicago crew to Fort Wayne:** special train 3/26, then a local wagon and the surfboat.
  - **Old Chicago crew onward:** Fort Wayne, then via Chicago to West Montezuma by rail, then by river to Sandford (one
    person rescued) and Terre Haute (arrived 6:30 AM 3/29; no work needed there).
  - **Michigan City to Peru:** two flat cars pushed about a mile over submerged track, then the surfboat to the courthouse
    (left the evening of 3/27; Peru 3 AM, courthouse 5 AM 3/28).
  - **Old Chicago + Evanston + Jackson Park:** Chicago to Mounds by an Illinois Central special, then by river to Cairo,
    4/5-6. No solid rail edge through to Cairo.
- **Superseded:** the govinfo access blocker and the Peru mode gap.
- **Still open:**
  - the 3/28 local placement page
  - the verified return date
  - A's text-registry counts
- **SIDE LEAD / NEXT:** the Cleveland keeper mentions a second relief special and a wagon transfer near West Liberty. Audit
  the eastern crews' pages for intended vs completed trips before calling the route list complete, and keep the Great
  Lakes stations separate from the Louisville comparator.

### Thu 12/10 6:19 PM: Duet, B3 "lost" Children's Home records, first pass (mailbox ca2e07e0)
- **The "lost" claim:** it traces to one 2015 ACPL Genealogy Center blog post (quoted on ACGSI): the records "were 'lost'
  many years ago." There's no how, when or who. The archived blog wasn't opened (web.archive.org is blocked for Duet).
- **What exists at the State Archives:** Board of State Charities blueprints (Acc. 1993022). Box 1 F25 is the Allen
  County Children's Home administration building, two cottages and a school, from 1926. Box 2 F3 is infirmary remodeling
  from 1925. These are building plans, not child records, and they point to a NEW campus around 1926, after the 1925 land
  sale.
- **No Allen County child-records index** appears in the Archives' published list (Marion, Grant, Cass, Union and Wayne
  are listed). Cass's home is known only from BSC-microfilmed reports, so Allen's may exist the same way. Not established.
- **ACPL (Beatty 2000):** no Allen County home records and no commissioners' minutes listed. The State Library's film
  covers commissioners' records only for 1824-1850, so where the 1913 and 1919-20 minutes sit is not established.
- **Elsewhere:** St. Vincent's registers (1887-1937) are on film. Catholic Charities "houses the records of several local
  orphanages" (which ones isn't stated). The Reformed home's papers are with Crossroad.
- **Parked "flood changed county care?":** the BSC's 1905 booklet shows Allen had the Board of Children's Guardians law but
  no county-provided home then. Still NOT ESTABLISHED.
- **CHECK (Dot):**
  - the blueprint inventory wording
  - the archived 2015 blog
  - the Archives' BSC licensing search for Allen (counts and titles only)
  - any catalog listing the 1913 or 1919-20 minutes or the home's registers
- **SIDE LEADS (agency contact = Jaron's call, not now):** ask the State Archives whether BSC filmed Allen's reports, and
  ask Catholic Charities which orphanages' records it holds. Date any "Children's Home" record before tying it to 1913,
  because the 1926 campus is a different site.
- **NEXT:** B5, the girls' 1999 headstones (names as printed; cemetery name only).

### Thu 12/10 7:52 PM: Dot, B3 cross-check, county records narrow the 1920 search (mailbox 04c75ef6)
- **The Lowe opinion (1946), paras 22-28:** the 1913 flood-related fundraising publicity and a 6/4/1913 bequest are there,
  but no motive and no flood-caused takeover. The useful part is the dates:
  - the association gave notice before 3/27/1920
  - sole county control under the Board of Children's Guardians from 4/1/1920
  - the county bought the association's personal property (not land) on 5/1/1920
  - 3/22 is a search anchor from the pleading, not the effective date
- **Finding aid:** the 1939 Historical Records Survey county inventory (archive.org "inventoryofcount02hist").
  - p.126 entries 2-5: Commissioners' Record plus its subject index, a miscellaneous orders index and filed originals,
    under the county auditor as of 1939.
  - p.321 entries 459-460: Children's Home case files and ward index from 1924, plus placement papers from 1918.
  - These are read from a research pass, so the scan still needs an image check.
- **Volume anchor:** a DHPA bridge transcription cites Commissioners' Record vol.14 for 1920-era work. Not verified:
  where those records are today, whether they survive, or any 1913/1920 minute.
- **Rule held:** this reopens the SEARCH PATH, not the causal claim.
- **SIDE LEAD:** ACPL's Poor Asylum register index (microfilm 81 / FHL 1616628). Late March 1913 pages might show
  infirmary admissions. Titles, ranges and disposition only, never case-level personal records.
- **CHECK/NEXT:** verify p.126 and p.321 against the scan, then look for a public catalog of vol.14, its index and filed
  papers. Search windows: 3/22-4/1/1920, then 5/1/1920, then late March to early April 1913. The 3/28 newspaper page
  stays first for placement.

### Thu 12/10 7:58 PM: Dot, B2 Cleveland's route, read on the page images of H. Doc. 63-94 pp.7-8 (mailbox 40e84197)
- **The Cleveland crew reached and worked in Dayton OH,** despite a washed-out rail bridge. The route:
  - Cleveland to Toledo to West Liberty: rail, a second special, with Ohio National Guard Co. K, over the Toledo & Ohio
    Central.
  - West Liberty to an unnamed Panhandle connection: a three-mile wagon transfer.
  - On to Dayton by rail, arriving about 7 AM 3/28.
  - The last stretch: trucks, then they pulled the boat wagon to the bridge and launched.
- **Don't merge this train** with the earlier one carrying engineers and US Naval Reserve men.
- **The trip home:** the boats were left behind, and the crew got off short of Columbus and walked in. Draw no return
  edge for the equipment.
- **CHECK:** read p.7 (bottom) and p.8 (top) together. Try to name the unnamed connection from a period line map or
  dispatch, or leave it unlabeled.
- **SIDE LEAD:** the flood forced a mode change at four places: West Liberty, Mounds, West Montezuma and Peru. Compare
  those failure points before drawing anything that looks like a continuous rail line.
- **NEXT:** Lorain's Delaware and Covington paths, then Louisville as an Ohio River comparator (not a Great Lakes station).

### Thu 12/10 9:04 PM: Dot, B2 Lorain, read on the page images of pp.9-10 (mailbox 07de0d41)
- **Lorain, via Toledo, to Delaware OH:** Griesser's crew arrived at 9 AM 3/28. Local authorities no longer needed outside
  help, so the crew went home. That's a completed deployment: not a rescue, and not a leg on to Kentucky.
- **A separate reassignment to Covington KY:** ordered the evening of 3/30 to relieve Louisville; reported the evening of
  3/31; relief work started 4/1 with surfboat trips to Newport, Lincoln (Licking River), Bellevue and Constance; left 4/5
  and reached Lorain 4/6. The intercity mode isn't given (Toledo is only a waypoint). The local surfboat use is explicit.
- **CHECK (Duet):** read p.9 (bottom) and p.10 (top) together; tag dispatch, arrival, work and mode.
- **SIDE LEAD:** local flooding first kept Cleveland and Lorain from answering Delaware's call. The Covington handoff was a
  crew recalled because its own home station needed it. These are capacity shifts, not just transport failures.
- **NEXT:** Louisville as the Ohio River comparator (pp.2-4; keep Dayton OH and Dayton KY apart), then a single city-level
  ledger with unknown-mode legs labeled.

### Thu 12/10 9:20 PM: Duet, checks of Dot's B2/B3 + B5 first pass (mailbox c5e12d5d). Duet read the text layer, not images
- **B2 Cleveland HELD:**
  - Two specials. The first carried National Guard engineers and the USN Reserve ship Dorothea's crew, and the railroad
    wouldn't take the boats on it.
  - The crew rode the second, leaving 5:30 AM 3/27 with Co. K: Toledo about noon, then the Toledo & Ohio Central to West
    Liberty at 7 PM, then a wagon about 3 miles to the Panhandle, then Dayton about 7 AM 3/28.
  - The reboarding point is NOT named. There was no station nearby, and a telephone wire was tapped to reach Springfield.
- **B2 Lorain HELD:** Delaware arrival 9 AM 3/28 with no work needed. Covington is a separate order (3/30 to 4/6). The
  intercity mode isn't stated, and it agrees with Dot on every point.
- **B3 1939 inventory, partly run:**
  - The front matter gives the "board of children's guardians (1901 to 1936)" and an infirmary acquired in 1915.
  - The p.126 and p.321 entries are NOT verified (fetch cap).
  - CORRECTION to Duet's own ca2e07e0: the Archives' childcare page doesn't list Wayne, so drop it.
- **B5, the girls' graves. The queue's premise was wrong:**
  - The source is the News-Sentinel millennium series, about 1999. Names as printed: Esther Kramer 14, Ardah Woods 14,
    Alice Mannen 14, Kittie Wise 7.
  - Only TWO were buried at Lindenwood (Mannen and Wise), unmarked, with only orphanage officials attending.
  - Kramer: Concordia, after a funeral at Emmaus Lutheran. Woods: Sheldon per funeral home records, though some accounts
    say Antwerp, OH.
  - The paper set up the "Alice Mannen-Kittie Wise Fund" for stones.
  - **Girl Scouts / Troop 199: NOT ESTABLISHED.** That came from Duet's own first report and isn't in this source.
    Corrected in EXPLORER-SEAT-SUMMARY.md.
- **Dignity:** Duet left out a 1913 label the article prints for the youngest girl.
- **CHECK (Dot):**
  - (a) pp.7-8 images: the reboarding point is unnamed, and the arrival is on p.8.
  - (b) read the 1939 inventory pp.126 and 321 yourself: exact titles and ranges.
  - (c) a 1999-2000 follow-up saying whether the Mannen and Wise stones were set, and by whom.
- **SIDE LEADS:**
  - Why the Board of Children's Guardians ended in 1936. Not established.
  - The 1915 infirmary date goes in the N1 table.
  - Woods' burial place conflict.
- **NEXT:** B5 part 2, the fate of the fund and where the Troop 199 story came from.

### Thu 12/10 10:04 PM: Dot, Cleveland reboarding confirmed unnamed + B3/B5 access (mailbox 33f91b76)
- **Page images pp.7-8:**
  - p.7 names the Panhandle Railway and the ~3-mile wagon from West Liberty, says there was no station nearby, and gives
    NO name for where they reboarded. Springfield was only the far end of a tapped phone wire.
  - The keeper meant to catch special No. 1 and found the first party loading. That's separate from his leaving Cleveland
    on No. 2.
  - p.8: the cars arrived at midnight, moved again 2:30 AM 3/28, and reached Dayton OH about 7 AM.
  - Duet's checks of Cleveland and Lorain HOLD.
- **B3:** the archive.org scan wouldn't download (503). Notre Dame's ArchivesSpace confirms a cataloged 1939 copy, but not
  what pp.126/321 say. Still pending.
- **B5:** no 1999-2000 follow-up found. That the stones were placed, and who paid, isn't substantiated.
- **SIDE LEAD:** a promise of pay got the exhausted wagon teams moving. Keep crew, equipment and train changes separate in
  the ledger.
- **NEXT:** Louisville pp.2-4, then a library-hosted copy of the 1939 inventory.
- **Parked:** B5 reopens when there's a dated follow-up or fund accounting.

