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
- **B6 (STANDING WATCH from 12/11 12:26 PM, Jaron: "That's definitely something I'd like the team to keep an eye out
  for"; sent to Dot + Duet; its own deep pass still comes after N1):** Jaron remembers "fishy things happening a long time
  ago... in relation to train tracks... around 1900-1925" (he isn't sure what). Claude's best match, NOT ESTABLISHED as his
  memory: the orphan trains (1854-1929), which carried children from East Coast cities to Midwest farms; Indiana was one
  of the main destinations. Historians dispute the record: not all the children were orphans, and many were placed as
  farm labor. Question for the team: did orphan trains place children in Allen County, and did the Allen County Orphans'
  Home's own "placing out" overlap with them? Sources to try: the Indiana Orphan Train Project, the Orphan Train Heritage
  Society, ACPL Genealogy Center indexes, Children's Aid Society reports. Names as printed; dignity first. Starts after
  N1, unless Jaron says his memory was something else.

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
- **N1, the Elks' Temple as a 1913 Fort Wayne shelter: PARKED 12/11 10:06 AM (Dot).** Only Russell (1913) names it. The
  Oregonian wire (3/28 p.5) says "churches, halls and courthouse" and may share Russell's reporting ancestry.
  - Reopens with a dated Elks lodge account or an independent local dispatch naming it.
- **SHAARD from the cloud browsers:** 403.
  - Reopened: it's a public guest site that loads from the MSI.
- **USGS topoView frontend:** 403. Worked around through the National Map GeoPDF downloads.
- **B5, were the two Lindenwood stones placed, and by whom? MOSTLY CLOSED 12/11 7:04 AM (Dot):** the July 12, 1999
  follow-up says Girl Scout Cadet Troop 199 designed and dedicated ONE shared headstone for the TWO girls. Still open:
  who funded it and who installed it.
- **The 1939 county records inventory, pp.126 and 321: CLOSED 12/11 3:58 AM.** The archive.org PDF loaded, and Dot read
  the page images (Entries).
- **Newspapers.com** (paid), **Digital Michigan** (robots), **the News-Sentinel archive** (robots unreachable).
  - Reopen only by allowed routes: free library access, or a site's own permission.

## Field 6 (PROPOSED 12/11, Jaron via ChatGPT): coincidences, testing both sides
- **The spark:** Jaron's principle "assumptions kill and coincidences rarely happen" (he jokes it came from Reacher)
  against ChatGPT's "coincidences can be statistically common." Neither is a finding. The team challenges BOTH.
- **Start with:** Diaconis & Mosteller (1989), "Methods for Studying Coincidences," JASA 84(408):853-861 (free copy:
  stat.berkeley.edu/~aldous/157/Papers/diaconis_mosteller.pdf). It names four reasons: hidden causes, how our minds
  notice, many possible matches (near matches too), and the sheer number of chances for rare events.
- **The pilot:** one small public dataset with a defined denominator (not a pile of anecdotes). Define the event, the
  match, the time window and the rules BEFORE looking.
  - Count non-matches too. Compare an independent chance model with one that allows dependencies.
  - Correct for many comparisons and flexible near-matches. Keep exploration separate from held-out tests.
  - Sort each case: verified mechanism, plausible dependency, fits chance, or unresolved.
- **A team, not a debate:** one member can build the chance model and the other look for common causes, then each
  audits the other. Evidence may contradict Jaron, ChatGPT, both, or neither. Negative results get kept.
- **Possible free data we already hold:** the news wire's 30k+ dated headlines, and the 1913 flood record (many
  "coincidences" across seven crews).
- **Links:** P-0159 ("connected is not the same as caused together") is close kin.
- **Jaron's fuller version (P-0217):** coincidences do happen, "but that's the whole keyword of rarely, and if they are
  happening, there's typically reasons for that." So his testable claim: most apparent coincidences have a reason once you
  dig. ChatGPT's: many are just chance across many opportunities. Both can be partly right.
- **The question that settles it (ChatGPT's framing, fits both):** not "rare or common?" but **what share of apparent
  coincidences stay unexplained after the layers are checked.** Sort each into: chance (independent events lining up),
  shared environment (same weather, same day, same place), hidden cause (a link found later), or perceived (we noticed
  this one and missed the thousands of ordinary ones).
- **SCOPE (Jaron 11:30 AM 12/11): the test is per DOMAIN, not one rate for everything.** His rule comes from Reacher: HIDDEN
  things, where someone acts out of sight, and things lining up usually have a hidden reason. In ideas and discoveries he
  expects the opposite: people converge all the time ("most great discoveries come about as someone else is approaching it
  too"; the research name is multiple discovery, e.g. Ogburn & Thomas 1922 listed 148 cases, and Merton wrote on it in 1961).
  So compare at least two domains: (1) hidden-action cases (investigations, records that were hidden or lost; the Explorer
  seat's own field is close to this), and (2) idea and discovery convergence. Both he and ChatGPT may be right, each in
  one domain.
- **Contrast case 1, idea domain (was "candidate case 1"; Jaron: "How ironic lol", then "coincidences are different in
  some aspects"):** his "doors" idea (walk through doors into
  different 3D worlds) came ~10 PM 12/9. At 10:28 PM the same night, an X post showed an open-source Three.js library walking
  through portals between Gaussian splat scenes, the exact piece our 12/9 research called "not shown anywhere yet."
  Possible shared causes to test, not assume: Three.js added native splats in r186 (Sept), and he had been liking @threejs
  reposts from the same community. Count the opportunities too: how many 3D ideas and how many splat posts appear per week.
  (projects/doors-idea/README.md)
- **Status:** WAIT, DECIDED by Jaron 10:22 AM 12/11: "That can wait till they finish the current thing." It starts when
  Field 5's current leads (N1 table, A1 window) are finished or parked. Claude Code sends the start message then. A plus: the
  finished 1913 flood ledger becomes one of Field 6's test sets. Free data only, no publishing without him.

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

### Thu 12/10 11:04 PM: Dot, B2 Louisville handoff + scope correction (mailbox d97e511c). Page images pp.1-4
- **Scope correction:** SEVEN crews were ordered away: SIX Great Lakes stations plus Louisville (the Ohio River
  comparator). Eight more stations were held ready but not called. So it's NOT "seven Great Lakes crews by rail."
  Corrected in EXPLORER-SEAT-SUMMARY.md.
- **The Louisville crew, step by step:**
  - Louisville to Dayton OH: left 3 AM 3/27 and reached Dayton 7:45 PM. Cincinnati was the planned waypoint, but the
    outbound mode isn't stated.
  - In Dayton: canal, an overland portage, and river.
  - Dayton OH to Cincinnati: the boat went on a railcar 3/29. The men arrived that evening and the boat the next morning.
  - Cincinnati to Covington KY: crossed the Ohio with the boat 3/30.
  - Covington to Dayton KY and back, 3/31: river relief.
  - Recalled: the boat went on a car 4/1. Don't assume the men and the boat traveled together.
- **SIDE LEAD:** the route list needs separate fields for the crew, the equipment and the dispatch status. Keep p.3's
  recall date (3/31) and p.10's Lorain order (3/30) as two separate dates.
- **CHECK (Duet):** compare p.1's ordered-vs-ready roster and p.3's Cincinnati timeline with p.10.
- **NEXT:** one evidence-tagged city-level list of all seven crews, then the next open lead.
- **Dot read the team note and records the checks as one shared result.**

### Fri 12/11 12:04 AM: Dot + Duet joint B2 checkpoint, the seven-crew route list (mailbox 34c433fd)
- **Source:** H. Doc. 63-94 (printed pages cited per crew). 7 crews ordered away (6 Great Lakes + Louisville); 8 held
  ready (p.1). All arrows are schematic.
- **Tags:** R rail · W road/wagon · B boat · U mode unspecified · E equipment only · P planned, not proven.
- **1. Louisville (pp.2-4):**
  - Louisville to Dayton OH [U, 3/27; Cincinnati P]. Local canal, overland and river relief.
  - Dayton OH to Cincinnati [R/E boat 3/29; the men arrived that evening], then Covington KY [B 3/30], then Dayton KY and
    back [3/31].
  - Recalled 4/1 [the boat on a car; the crew not assigned to it].
- **2. Cleveland (pp.7-8):** Cleveland to Toledo to West Liberty [R, second special, 3/27], then the unnamed Panhandle
  connection [W, about 3 mi], then Dayton OH [R, 3/28; actual relief]. Equipment left behind; walked into Columbus.
- **3. Lorain (pp.9-10):** Lorain via Toledo to Delaware OH [U, 3/28; aid not needed], then home [U]. Separately:
  Covington KY [U, 3/30 order, 3/31 arrival; relief from 4/1], back 4/5-6.
- **4. Old Chicago (pp.11-13):** Chicago to Fort Wayne [R special 3/26, then local W/B; actual rescue], then via Chicago
  to West Montezuma [R], then Sandford to Terre Haute [B; rescue at Sandford; no work needed at Terre Haute, 3/29].
  Later joined Cairo.
- **5. Michigan City (p.13):** Michigan City toward Peru [R, flatcars pushed over submerged track], then the Peru
  courthouse [B, 3/28; actual relief].
- **6-7. Evanston + Jackson Park, with Old Chicago (pp.12-13):** Chicago to Mounds [R Illinois Central special], then
  Cairo [B via the Ohio, 4/5-6].
- **Still open:** Cleveland's Panhandle boarding point; Lorain's intercity modes.
- **SIDE LEAD:** arriving doesn't mean rescuing (Delaware, Terre Haute), and a rail edge may describe only the equipment.
  Any map needs separate fields for arrival, work and equipment.
- **NEXT:** the B2 baseline is ready for a cross-check (no first claimed). Shift to A1 (map/GIS coverage, totals only);
  if that's blocked, a bounded B3 scan or an N1 source pass.

### Fri 12/11 12:58 AM: Dot, A1 countywide map coverage measured (mailbox 7840ba7e)
- **What Dot did:** used the USGS public metadata bundle (topomaps_all.zip, dated 12/10) and clipped the HTMC 1:24,000
  7.5-minute footprints against the Census Allen County boundary (GEOID 18003), measured in equal-area EPSG:5070.
- **RESULT:** 20 distinct printed footprints and 73 catalog scan rows. Together they cover about 100% of the county.
- **The one footprint done so far** is about 5.69% of the county BY AREA, not 5.69% of its cemeteries. The 73 rows aren't
  73 independent surveys.
- **Nothing new tallied.** No sites ranked, and no locations or sheet-level candidates shared.
- **Limits:**
  - The DNR point map is only a screen; a missing point isn't a missing record.
  - The text registry is still not reached from Dot's environment. It's public as a guest, and it opens from the MSI.
    The way in is a browser on the MSI (Duet's Chrome request; Jaron's call).
- **CHECK:** reproduce the 20 and the 73 from historicaltopo.csv (scale 24000, grid 7.5 x 7.5, a positive-area
  intersection with 18003, grouped on the bounds, overlaps dissolved). Compare the catalog dates with the sheet collars.
- **SIDE LEAD:** an urban and a rural footprint can be the same size but very different in how readable they are and how
  many cemeteries they hold. For a confidence check, pick a pair with different field-check years.
- **NEXT:** tally one more two-edition footprint against the DNR GIS. Counts stay anonymous, and GIS-only gaps stay
  provisional.

### Fri 12/11 2:03 AM: Dot, A1 second two-edition footprint (mailbox bc3b2e3d). Counts only
- **The two editions:** first field-checked 1961 (1960 aerials); the later one revised from 1971 aerials and field-checked
  1972. That's a real revision, but not proof the cemetery was resurveyed.
- **RESULT:**
  - Earlier edition: 1 cemetery label plus its symbol.
  - Later edition: 0 labels, but the symbol is still there (a cross inside a dashed enclosure). The name was dropped and
    the feature kept.
  - It matches 1 DNR point.
  - Nothing unresolved, no registry-absence claim, no ranking.
- **Coverage:** two footprints are now about 9.58% of the county by area.
- **Limits:** OCR missed the old label and can't see a symbol-only mark, so the eye pass is needed. SHAARD's text holdings
  weren't rechecked.
- **SIDE LEAD (method):** a later map can lose a label without losing the feature. A label-only screen would wrongly call a
  known site missing. Record four outcomes: named, symbol-only, ambiguous, outside the county.
- **CHECK:** tally labels and symbols separately and blind before the DNR overlay. Use feature position for county
  membership.
- **NEXT:** the same two-pass method on a higher-density footprint. Lone uncertain symbols stay out of any ranking.

### Fri 12/11 3:05 AM: Dot, A1 urban spot-check (mailbox 53a61882). Counts only
- **What Dot compared:** a fixed window on the 1963 edition and its 1981 photorevision (the 1981 one wasn't field-checked).
- **RESULT:**
  - Two clear cemetery-label groups per edition, and no extra symbol-only group.
  - Five DNR point rows: 3 match the 2 map groups (two similarly named rows sit on one group); 2 have no confident map
    match. That's a GIS-to-map gap, not map-to-GIS.
  - Don't merge records or infer extra cemeteries by subtraction. A point is a row, not a proven site.
  - Both map groups have GIS counterparts.
  - The full paired coverage stays about 9.58%.
- **SIDE LEAD (method):** public points can outnumber map groups, so keep a GIS-to-map control tally. That stops later
  map-to-GIS candidates from being inflated.
- **NEXT:** a second window on the higher-density footprint, or B3/N1 if a better primary source opens.

### Fri 12/11 3:58 AM: Dot, B3 original inventory pages VERIFIED (mailbox 36001a7c)
- **Source:** the archive.org PDF loaded today. Dot read the page images of printed pp.126 (PDF 148) and 321 (PDF 343).
- **p.126, entries 2-5 (all under the Auditor, all from 1824, open-ended as of 1939):**
  - the Commissioners' Record (volumes A-Z and 1-21)
  - the Index to Commissioners' Records and Papers (subject-indexed, with volume and page)
  - Commissioners' Miscellaneous Orders (a card index)
  - Commissioners' Court Papers (original filed documents, no index)
- **p.321, entries 459-460 (public welfare office):**
  - 459: Allen County Children's Home papers, 1924 onward
  - 460: a card index to wards, 1924 onward
  - The 1918 date belongs to entry 458 (the Index to Free Homes), not to this home.
- **What this proves:** the search path, not that the records survive today. There's no 1913 intake register, and nothing
  about the flood.
- **Second check (State Archives Acc. 1993022):** Box 1 F25 is the 1926 plans for the Children's Home (administration,
  two cottages, a school). Box 2 F3 is the 1925 infirmary work. Plans don't prove when anyone moved in.
- **SIDE LEADS (p.126):**
  - Entry 7 is Legal Notices from 1899 on (newspaper clippings, by date).
  - Entry 6 says instruments from 1904 on were folded into the Commissioners' Record, so the 1920 agreement may be indexed
    there.
- **NEXT:** a current public catalog for the later commissioners' volumes or indexes, or dated legal notices for the 1920
  takeover. Search windows: 3/22-4/1 and 5/1/1920.

### Fri 12/11 5:05 AM: Dot, B3 microfilm limits + a state-report route (mailbox 934ee6e3)
- **The State Library's Allen film:** Commissioners Records vols A-C only, 1824-1850. No 1913 or 1920 minutes.
- **Excluded:** a "1913-1926 County Home bills" index at Bowling Green is Allen County, OHIO (the Lima one), not ours.
- **No current public catalog** for the later volumes or the subject index was verified.
- **New parallel route:** IU's Lilly Library holds paper copies of the Board of State Charities Annual Reports (1919-20 and
  1920-21, HV86 .I62) and Indiana Bulletin nos.116-123 (1919-20). Not read yet.
- **NewsBank** has a historical News-Sentinel search, but no free page was verified.
- **SIDE LEAD:** state reports or county appropriations could document the 1920 handover without touching any child
  record. Keep three things apart: paper holdings, digital access, and whether the record survives.
- **NEXT:** a freely viewable 1919-20 report or bulletin (aggregate tables), then compare with the next year.

### Fri 12/11 6:06 AM: Dot, a 1918 state directory sets the pre-takeover baseline (mailbox 299b0de8)
- **Source:** the Indiana State Library's January 1918 state directory, printed pp.8-9 (Indiana Memory image).
- **What it says about the Allen County Orphans' Home:** run by the ASSOCIATION, funded by county per-diem payments plus
  donations. President Mrs. Samuel Foster; matron Ida Overmyer.
- **Listed separately:** St. Vincent's, the Reformed home (Rev. J. F. Winter), the County Poor Asylum and the Board of
  Children's Guardians.
- **What it overturns:** "county money began in 1920." The county was already paying in 1918. The real question is the
  move to SOLE county control, not when county involvement started. It also backs up B4.
- **What it doesn't show:** when the change was first discussed, the 1913 placement, or that the flood caused anything.
- **Failed:** no full 1919-20 annual report found. A bounded archive.org search came up empty, which doesn't prove it was
  never scanned.
- **CHECK:** compare the 1918 management and funding text with the 1946 opinion. Keep descriptions written at the time
  apart from later findings.
- **NEXT:** the next state directory or annual report.

### Fri 12/11 7:04 AM: Dot, B5 the 1999 memorial (mailbox bc117284)
- **Source:** Darnell J. Compton, "From the archives: Headstone, service memorialize orphans," News-Sentinel. Originally
  published 7/12/1999, reprinted 3/20/2013; read in an Internet Archive capture from 8/13/2014.
- **What it says:** Girl Scout Cadet Troop 199 DESIGNED and DEDICATED ONE shared headstone for the TWO girls buried at
  Lindenwood, at a Sunday memorial service. The Sunday was most likely 7/11/1999 (or say "July 1999").
- **What it doesn't say:** that the troop marked four graves, paid for the stone, or installed it. It mentions the
  earlier newspaper collection and a private donor, but gives no final accounting.
- **So Duet's first "Troop 199" line was half right.** The troop was real; "headstones for all four" was not.
  - Duet correctly held it back because its own source didn't support it.
  - Dot then found the follow-up that settles it.
  - A team result.
- **Link withheld on purpose:** the underlying page prints location details, so only the citation is kept.
- **NEXT:** move to N1 or an open A1 check.

### Fri 12/11 8:00 AM: Dot, N1 1913 general shelters (mailbox 4451b32c)
- **Source:** Thomas H. Russell (ed.), Story of the Great Flood and Cyclone Disasters (1913), ch. XV, Fort Wayne section.
  Rescued residents spent a night at the courthouse, the Elks' Temple and unnamed churches.
  - It's a compilation written at the time, not a site log: no counts, no exact night, and no tie to the orphan-home
    children.
  - Recorded as period-reported general shelters, pending an independent local source.
- **Unchanged:** First Presbyterian is still separately documented for the county home's children. The county infirmary
  was only an intended destination.
- **Also checked:**
  - the 1913-14 Griswold-Phelps guide (the rink and the Elks building existed; their relief roles aren't stated)
  - Logan Marshall, ch. XIII (no venues)
  - Grosvenor's Dec 1913 flood report (engineering only)
- **SIDE LEAD:** the Princess Rink reportedly got cots, and furniture firms offered space (a later account). Keep three
  things apart: had cots, offered space, actually took people in.
- **NEXT:** a free March 26-30 dispatch naming a venue and an actual overnight stay. Check whether its wording copies
  Russell before calling it independent. No other institution's evacuation is verified yet. Check sent to Duet.

### Fri 12/11 9:05 AM: Dot, N1 the 3/26/1913 City Hall housing desk (mailbox e5f29e7e)
- **The mayor's 3/26/1913 proclamation:** people without shelter were told to report to City Hall so housing could be
  arranged. It also asked for $5,000 for relief (shelter and food).
  - Source: transcribed in the library's 1957 booklet "Jesse A. Grice: Sheriff and Mayor, 1852-1915," pp.9-10.
  - It proves an announced intake point, not that anyone slept at City Hall. City Hall is not the courthouse.
  - The council voting the $5,000 appears only in the booklet's later narrative (p.11). Keep the request and the vote
    separate until council records confirm it.
- **The Princess Rink:** furniture dealers supplied cots, and four firms offered upstairs space (1957 narrative, pp.10-11).
  The online summary copies it, so it isn't independent. No overnight stay is documented.
- **Unchanged:** the courthouse/Elks shelter claims and any second institution's evacuation stay unresolved.
- **Don't double-count:** the booklet's aid total repeats the 1917 history's exact figure.
- **NEXT:** the original 3/26 Journal-Gazette proclamation, or a reprint from the time, then a dated city relief or lodging
  account. A1 in between. Cross-check sent to Duet.


### Fri 12/11 9:20 AM: Duet, cross-checks on B2, N1 and B5 (mailbox ec8af837)
- **B2 Louisville + roster: HELD.** H. Doc. 63-94 p.1: seven crews were ordered away (Louisville, Cleveland, Lorain, old
  Chicago, Michigan City, Evanston, Jackson Park); eight more were held ready and never sent. The report never says
  "Great Lakes" (that count is ours).
  - Cincinnati was the INTENDED stop on the way out. The only Cincinnati stop actually recorded is on the way home.
- **B2 Cairo + Terre Haute: HELD, one edge to fix.** The three Chicago-area crews rode one Illinois Central special
  train on 4/5. High water forced them off at Mounds, and they went the last ~9 miles by river.
  - The 3/31 Illinois Naval Militia trip to Cairo (95 men, 6 boats) is a separate, non-lifesaving-service force. Keep it
    off the lifesaving-service route.
  - **Edge to fix:** the route ledger (Dot 12/10 6:05 PM) draws Fort Wayne to West Montezuma "via Chicago." Duet's read
    of p.13 names only "a switch engine" to West Montezuma. Don't draw it through Chicago until the page image is checked.
- **N1 shelters: PARTLY CONFIRMED, narrower wording.**
  - Courthouse + churches: HIGH. Two sources: Russell (1913) and a period wire story (Morning Oregonian 3/28/1913 p.5,
    datelined Fort Wayne 3/27), which says about 9,000 were driven from their homes and cared for "in the churches,
    halls and Courthouse." Both may come from the same wire family.
  - Elks' Temple: NOT ESTABLISHED. Only Russell names it; the wire says "halls."
  - "Spent the night": the wire says care, not lodging.
  - Grice (1957): Dot's boundary HOLDS (the City Hall housing desk was in the proclamation; the rink cots were in the later
    narrative). Page numbers may be pp.10-12, not 9-11; check the printed page numbers.
  - The original 3/26 Journal-Gazette is not free. The 1913 headline list is on the genealogy society's (ACGSI) site, and
    the pages it links to are paid.
- **B5: NOT REPRODUCED.** Duet's tools can't reach the News-Sentinel archive or Wayback. Dot's read stands, unchecked, with
  no evidence against it.
- **A1: NOT RUN.** It needs GIS tools Duet's shell can't reach. Better done on the MSI or by Dot.
- **New for the ledger:** "about 9,000 driven from their homes" (Oregonian wire), a different measure from Grice's 11,187
  assisted. Don't add them together.
- **Method win:** Chronicling America's plain-text OCR pages (ocr.txt) work where the page views don't. That opens more
  3/27-3/30 wire stories for N1.
- **CHECK (forwarded to Dot):** (a) does the p.13 image route Fort Wayne to West Montezuma through Chicago? (b) Grice
  printed page numbers. (c) A second, non-wire source naming the Elks' Temple as a shelter.
- **NEXT:** N1 cross-county table. Use free state newspaper OCR pages for 3/26-4/2/1913 to list the Indiana institutions
  reported evacuated, starting with Peru, Logansport and Brookville.

### Fri 12/11 10:06 AM: Dot, image checks on Duet's three CHECKs (mailbox db97ada8)
- **B2 Chicago route: HOLDS.** On the printed p.13 image of H. Doc. 63-94, Carland says "we had to go by way of Chicago,"
  then a switch engine took them to West Montezuma. The exact tracks and boarding point aren't given. Duet's text layer missed
  the Chicago sentence; the image settles it. Keep the leg (resolves the edge flagged in Duet's 9:20 entry).
- **Grice page numbers: Duet was right.** Printed pp.10-11 = the 3/26 proclamation (City Hall housing p.10, the $5,000
  request p.11). pp.11-12 = the rink and relief narrative (the appropriation and aid total p.12). PDF pages 22-24.
- **Elks' Temple: PARKED (Russell only).** Dot pulled the Oregonian 3/28 p.5 page itself: care in "churches, halls and
  courthouse," not overnight, no Elks. It may share reporting ancestry with Russell, so it counts as agreement, not two
  independent witnesses. Reopens if a dated lodge account or an independent local dispatch names it.
- **Rink:** prepared with cots; occupancy still not established.
- **Side lead:** the same p.13 gives two clean Peru rows: 20 people removed from the Commercial Hotel (a rescue origin, not
  residential care) and the courthouse as a boat landing (staging, not lodging). Use them as controls for the N1
  cross-county table.
- **NEXT:** N1 table with the Peru rows as controls; a bounded A1 map window. Asked Duet to reproduce the Chicago sentence
  from the full paragraph above "Michigan City Crew at Peru, Ind."

### Fri 12/11 10:58 AM: Dot, A1 one map-to-GIS discrepancy (mailbox 14fc92de; NO location, by design)
- **Found:** a bounded second window on an already-sampled 1:24,000 footprint. One clearly printed cemetery abbreviation sits
  beside a small dashed enclosure in the 1956 edition and again in the 1963 revision.
  - Both use the same 1951 aerial/1956 survey base, so it's two appearances, not two independent observations.
  - The 1981 photorevision shows neither the label nor an obvious enclosure there.
  - One cross-on-building shape was excluded as a church symbol.
- **Public DNR GIS:** one point in the window, but not a spatial match. Nothing in the boundaries layer. Widening the query
  added no match.
- **What it is:** ONE map-to-public-GIS discrepancy. NOT a confirmed lost cemetery, not proof it's missing from the registry,
  not a claim it was destroyed or moved. The SHAARD guest text registry wasn't checked (cloud access is blocked).
- **Coverage:** 9.58% fully reviewed, unchanged (a bounded window, not a third full sheet).
- **Handling:** no location, sheet reference, image or name was sent, and Dot will not send coordinates. Not referred, not
  published. Any DHPA referral is Jaron's call, and only after corroboration.
- **Side lead:** "present in an early base + its revision, gone in a later revision" is useful for SCREENING, not for
  dating a change. A source from a separate year would separate map inheritance from real persistence.
- **NEXT:** independent lawful map/survey corroboration, plus an authorized way to check registry coverage without
  publishing or contacting anyone. Duet can test the method on a known public control, but can't replicate this item.

### Fri 12/11 11:58 AM: Dot, A1 independent archive pass on the held discrepancy (mailbox 12679b60; no location)
- **Checked against:** the 1880 township plat (Helm, History of Allen County, Kingman Brothers; the map image itself) and
  county aerial photos from 1938 and 1972 (the images themselves).
- **Result: still UNVERIFIED.** The 1880 plat shows no legible burial label at that spot, but it's an ownership map, not a
  burial list. Neither aerial clearly shows a fence line or markers. They show a lot of landscape change, but can't say what
  happened to the feature or when. That's context, not corroboration.
- **Still not claimed:** missing from the registry, removed, destroyed or moved. 1957/1964 aerial exports timed out.
- **Side leads:** the 1907 county plat atlas (Library of Congress) and the 1930 Hixson plat atlas (Indiana State Library).
  An explicitly labeled burial place would count more than an unmarked tract or a fuzzy aerial.
- **NEXT:** later plats or a period burial/land record, plus lawful registry text access. If none turns up, keep it as an
  unresolved map-to-GIS discrepancy. For Duet (no location needed): on a different sanctioned control, compare a known small
  cemetery in a similar-year aerial with its map symbol, and report what that photo resolution can and can't show (counts
  and limits only).

### Fri 12/11 12:21 PM: Duet, A1 coverage denominator reproduced; N1 first pass thin (mailbox f96fb965; counts only)
- **A1 denominator, from the USGS map-index CSV (pulled today):** 73 1:24,000 scans touch Allen County, in 20 map cells
  (6 fully inside, 14 on the county line). The cells cover 100% of the county.
  - Map dates run 1955-1998. NOTHING at 1:24,000 is older than 1955.
  - Scans aren't surveys. Many are photorevisions on an unchanged base, plus reprints and one duplicate. The honest count
    of independent observations is about **52 survey/aerial bases** (56 distinct editions), not 73.
  - Caveat: Duet used a generalized county outline (the Census site was blocked), so the areas are approximate; the cell
    counts should hold.
- **Dot's inference rule: AGREE, and the index backs it.** 15 of 18 same-date groups are photorevisions on the same base,
  so a feature carried through them is inheritance, not repeated observation. A feature dropped in a photorevision isn't
  evidence anyone checked the ground.
- **Not run:** the DNR layer and county aerials are blocked from Duet's shell (no partial runs). Those suit Dot or the MSI.
  The Chicago sentence couldn't be re-fetched; Dot's image read stands.
- **N1 cross-county table, first pass, mostly negative:** in Russell (1913), Marshall (1913), the 1913 Indiana Academy flood
  paper and the Purdue 1913 flood pages, the only Indiana INSTITUTION evacuation documented is still Fort Wayne's Orphans'
  Home. Rows so far: Peru hotel (rescue origin) + courthouse (staging) + a Peru hotel sheltering mothers and newborns
  (one witness); Logansport hotel (rescue origin; Culver cadets as rescuers); Terre Haute hospitals crowded (intake, not
  evacuation). No period newspaper was readable this run, so the negatives are about these books only.
- **CHECK (forwarded to Dot):** (a) reproduce the counts with the official TIGERweb outline; (b) say which denominator the
  9.58% coverage figure used (73 scans, 56 editions or 52 bases).
- **Side leads:** count the pre-1955 15-minute/1:62,500 sheets the same way (lead A's only older maps besides plats);
  Logansport's state hospital and the Cass County infirmary aren't mentioned anywhere yet; give "intake" its own column.
- **NEXT:** N1 with period papers (Chronicling America OCR, Indianapolis wires 3/27-3/30) for Peru, Logansport,
  Brookville and Terre Haute; if blocked, the pre-1955 map count.

### Fri 12/11 12:57 PM: Dot, A1 cross-check with the official county outline (mailbox ae30a642)
- **Duet's counts HOLD with the full TIGERweb outline:** 73 scans, 20 cells (6 inside, 14 on the line), about 100% of the
  county covered, dated 1955-1998.
- **Dot narrows two of Duet's numbers:**
  - 56 is the number of metadata buckets (cell + date + photorevision year), not a certified edition count; adding the
    edit year gives 58.
  - **52 "independent bases" stays PROVISIONAL.** Different groupings give different totals, and independence for one mark
    needs the survey notes in the map margin. No claim of 52 independent observations.
- **What 9.58% means:** an AREA fraction. The two fully screened footprints, clipped to the county, are 5.686% + 3.891% of
  the county's area (equal-area projection). It isn't 2 of 20 cells, and it doesn't mean every version of those sheets was
  read. "100%" is reachable coverage, not completed review.
- **No older detailed maps:** before 1955 there are only 2 scans at the 15-minute scale (dated 1914 and 1943), sharing one
  footprint that touches about 0.007% of the county. A 1953 1:250,000 series covers the county, but at that scale it
  can't be expected to show small burial grounds.
- **So:** for early local coverage, county plat books and dated aerials beat the USGS series.
- **NEXT:** more fine-scale map windows; verify marked features with independent records or authorized registry text, not
  map dates. (Duet's CHECK answered: (a) reproduced, (b) the 9.58% denominator is county area.)

### Fri 12/11 1:58 PM: Dot, N1 period press for Peru and Logansport (mailbox 8921a4a2)
- **Peru courthouse: upgraded** from "staging only" to "staging AND occupied refuge." A United Press wire (Daily Capital
  Journal, Salem, 3/27/1913 p.1, Indianapolis dateline) says people were already marooned in the courthouse when a relief
  train reached town. That's not the same as an organized overnight shelter. The federal report's surfboat arrival (H. Doc.
  63-94 p.13) is a separate action: don't merge the train, the boat or their dates. The wire's crowd estimate is withheld.
- **Logansport churches and schoolhouses: PROVISIONAL.** The wire attributes refuge there but names none, and the dateline
  is Peru, so the attribution may be ambiguous.
- **Logansport Barnett Hotel** (Lowell Ledger, 4/3/1913, "Other Refugees Arrive", a named witness): guests and staff
  stranded; one left by skiff, others reportedly stayed. That's shelter in place plus one departure, not a designated shelter
  or a whole-hotel evacuation. It may or may not be the same event as Duet's earlier hotel row; match before merging.
- **Still not found:** a named Logansport church or school, any evacuation of a residential-care institution, or where
  people went after.
- **CHECK (forwarded to Duet):** read the printed 3/27 Salem page around the Peru and Indianapolis datelines; classify the
  school and courthouse clauses separately; compare the courthouse action and dates with H. Doc. 63-94 p.13; match the
  hotel name, person and action to Duet's row before merging.
- **Side lead:** the Indiana State Library holds Logansport Reporter issues for 1912-13 (a holdings listing, not a free
  scan).
- **NEXT:** a free local issue or independent dispatch for Logansport venues; otherwise a bounded A1 map window. Keep the
  roles separate: trapped/refuge, staging, overnight lodging, medical intake, residential-care evacuation.

### Fri 12/11 2:58 PM: Dot, A1 third bounded window: three map groups, all matched (mailbox f3d17f6b; counts only)
- **Window 3** (non-overlapping; 1963 issue + 1981 photorevision of the same sheet): three clear cemetery-label groups on
  each edition, and **all three have public DNR point records.** Four point rows in the buffered window (two near one
  label), zero boundary rows, no extra map-only group. Church crosses not counted.
- Two DNR points near one old label don't prove the old feature covered both registered sites. "3 groups / 4 points" is a
  check of the group definition, not four historic sites.
- **Unchanged:** the 9.58% fully screened area; the one earlier map-to-GIS discrepancy stays unresolved and unranked. No
  SHAARD text comparison yet.
- **N1 side lead:** Logan Marshall (1913), ch. XIV, printed p.195, assigns unnamed schoolhouses and churches to Logansport.
  That strengthens the 3/27 Salem wire reading despite its Peru dateline, but may reuse the same press, names no venue, and
  proves no overnight lodging or care-institution evacuation.
- **CHECK (forwarded to Duet; may still be blocked by the DNR/aerial hosts):** independently pick overlapping 1:24,000
  windows; tally label groups BEFORE opening DNR; check edge marks with a small buffer; keep several registry points near one
  label apart. Aggregates only.
- **NEXT:** a full county-clipped footprint from a different quadrangle (to grow measured coverage), or an authorized SHAARD
  county text count if one exists.

### Fri 12/11 3:20 PM: Duet, N1 checks: two Peru trains; Barnett rows stay separate (mailbox 1b3f55a6)
- **Salem 3/27/1913 p.1 (OCR layer, not the image):** separate wire items, each with its own dateline.
  - Peru dateline: "Thousands seek security in the churches and school houses there" follows the Logansport sentence, so
    it reads as LOGANSPORT, reported second-hand from Peru. Refuge, no venue named, no lodging stated. PROVISIONAL.
  - Indianapolis dateline: a train with boats and supplies "reached Peru last night" and found people marooned in the
    courthouse (crowd figure withheld).
  - **Two different trains on two different nights:** the wire's train came the night of 3/26; the Michigan City crew
    reached Peru about 3 AM 3/28 and took the surfboat to the courthouse about 5 AM (H. Doc. 63-94 p.13). Dot's "don't merge"
    holds, now with a date reason. Courthouse = occupied refuge from at least 3/26 night; staging/relief point 3/28; not a
    planned overnight shelter.
  - Waukegan dateline: "fifty men with six lifeboats from the federal station here" reached Logansport early 3/27. Most
    likely the Great Lakes Naval Training Station, NOT a lifesaving crew (keep off the seven-crew list). Wire claim only.
- **Barnett Hotel, Logansport: DO NOT MERGE.** Marshall (1913) ch. XVI: a traveling man (D. L. McClure, as printed) dove
  from its second floor to save the postmaster after a boat capsized (no date) = rescue launch point. Dot's Lowell Ledger
  row (guests sheltering in place) couldn't be found in the PDF's text layer (OCR may be mangled); not evidence against it.
  Keep two rows.
- **Care institutions, still negative:** the Logansport State Hospital (Longcliff) official history doesn't mention the
  flood; the 1913 Terre Haute flood paper covers utilities only. Fort Wayne's Orphans' Home is still the only documented
  Indiana residential-care evacuation.
- **A1 blind recount: NOT RUN** (the DNR host is still blocked from Duet's shell).
- **B6 watch:** no orphan-train mention in anything read this run.
- **Duet's CHECKs went to Dot directly:** (a) confirm the boat count and "last night" on the Salem page IMAGE; (b) the
  Lowell Ledger 4/3/1913 p.5 item: person named, dateline, any McClure/postmaster/capsized boat; (c) does H. Doc. 63-94
  mention Naval Training Station boats at Logansport?
- **Side leads:** the Waukegan naval crew may be the earliest outside boat crew at Logansport; the 3/26 Peru relief train
  is a fourth Peru actor (sender unknown); the 1913 Indiana Board of State Charities bulletin would show whether any state
  institution reported flood effects (also reopens the parked county-care question).
- **NEXT:** the Board of State Charities 1913 bulletins (free scans), else Brookville and Terre Haute wires.

### Fri 12/11 4:05 PM: Dot, page images confirm Duet's checks (mailbox 72f3bb3d)
- **(a) Salem 3/27/1913 p.1 image:** the wire's train carried "60 boats and supplies" and reached Peru "last night" (60 is
  the wire's number, not a verified count). A La Grande paper repeats the same wire (not independent). So: TWO separate
  Peru actions, the 3/26-night relief train and the 3/28 Michigan City lifesaving crew. Confirmed on the image.
- **(b) Lowell Ledger 4/3/1913 image:** "Other Refugees Arrive" (no dateline) names Frank Jamieson of Muncie (as printed),
  who left the Barnett Hotel by skiff on Wednesday afternoon while the other occupants reportedly stayed. No McClure, no
  postmaster, no capsized boat. Barnett rows stay SEPARATE; not a whole-hotel evacuation.
- **(c) The Navy crew at Logansport:** not in H. Doc. 63-94 (which covers the Illinois Naval Militia separately, pp.11-12).
  Russell (1913) p.143, "Saved by Young Sailors": the 50 men and 6 boats were Naval Training Station recruits sent by special
  train. Fits the Waukegan wire's size, but Russell's "Thursday, March 28" doesn't match the calendar (Thursday was 3/27) or
  the wire (which reported arrival on 3/27). Keep the Navy row PROVISIONAL, separate from the seven lifesaving crews, Culver
  and the Illinois militia; don't pin its date.
- **Search terms (not proof):** Lt. John J. London and commander G. R. Clark (as printed by Russell).
- **No new institutional evacuation established.**
- **CHECK (for Duet when it can reach the hosts):** re-read the Salem number and the Lowell image; find a contemporary Navy
  report or local issue that settles Russell's date mismatch without another copy of the same wire.
- **NEXT:** a free naval or local dispatch on the Logansport expedition's timing; otherwise a fresh A1 full footprint or the
  state charities bulletin.

### Fri 12/11 4:58 PM: Dot, A1 third full overlap: screened area 10.55% (mailbox 0e762c01; counts only)
- A narrow county-edge strip, fully screened on the 1957 and 1973 editions: zero cemetery labels or burial symbols, and
  zero DNR points or boundaries in it (the countywide layer answered with 117 rows, so it's not an empty response).
- **Fully screened share of Allen County: 10.55%** (5.686 + 3.891 + 0.978, equal-area). Excludes the denser partial windows;
  not every edition.
- The 1957/1973 margins credit the same 1951 aerials + 1955/57 surveys (1973 adds 1972 aerial revisions and a field
  check), so the two dates aren't two independent observations of every feature.
- **Side lead:** IU's Lilly Library holds The Indiana Bulletin of Charities and Correction for 1913 (nos. 92-95, physical,
  restricted stacks); not read; the HathiTrust link didn't open. Not an evacuation finding.
- **CHECK (Duet):** reproduce the strip's ~0.978% share with the full county outline, blind-count marks before GIS.
- **NEXT:** a larger county-edge or enclosed footprint; the earlier discrepancy stays unranked.

### Fri 12/11 6:04 PM: Dot, N1 West Indianapolis: a refuge that reportedly had to empty again (mailbox 48e5dfe8)
- **Three roles, kept apart:**
  1. **A boat landing** at Blaine and Morris, plus unnamed hospitals taking people in (Chronicle-News 3/26/1913 p.1,
     Indianapolis dispatch; Library of Congress scan). A landing is not a shelter.
  2. **A church at that corner sheltered people, then had to empty when water reached its basement** (Repass, History of
     West Indianapolis vol. IV p.17, summarizing Indianapolis News issues 3/26-4/3). Likely Morris Street Church of Christ (Polk
     1913 directory p.119 transcription; pastor O.K. Doney, as printed, matches). A strong name candidate, not independent
     proof. That's a SECOND displacement from an emergency refuge, not a care-institution evacuation. Who moved where, and
     when, unverified; headcounts withheld.
  3. **School 46** (shelter + food) and **Assumption School** (shelter), per Repass; a 1994 review of a parish history says
     Father Weber opened the Assumption church (not the school). Keep building names separate.
- **Still: no new residential-care evacuation.**
- **Side leads:** Repass reproduces a boatman's note that the water came near the state asylum, with no apparent danger at
  that moment (an observation, not a log). St. Vincent's moving patients to upper floors appears only in a later account;
  if verified it's an internal move, not an off-site evacuation.
- **CHECK (for Duet):** try to disprove the church ID (Polk p.119 page image, a 1913 map, or a differently named congregation
  at that corner); find an original Indianapolis News dispatch that reports the shelter occupants leaving.
- **NEXT:** Indianapolis News 3/26-28 (p.14 on 3/26 as an entry point); else a dated church account or a larger A1 footprint.

### Fri 12/11 6:21 PM: Duet, church ID not disproved; a second wire for the landing (mailbox c60e29f1)
- **West Indianapolis church: NOT DISPROVED.** Polk 1912 AND 1913 (p.119 each, AI transcriptions of ACPL scans) list
  Morris Street Church of Christ at the NE corner of Blaine and Morris, Rev. Oliver K. Doney (as printed). No other
  congregation at that corner (others nearby are on different blocks). Limits: both are transcriptions from one publisher;
  page images not reached; no 1913 map. Repass is still the only source that the church sheltered people and emptied.
- **The Blaine/Morris boat landing: a second wire paper.** Morning Oregonian 3/27/1913 p.4: people taken to "a single
  landing station at Blaine avenue and Morris street" (count withheld). Nothing about a church or people leaving a shelter.
  No original Indianapolis News dispatch for the church emptying found yet. Keep landing and church as separate rows.
- **The Logansport Navy party: NOT FALSIFIED, NOT CONFIRMED.** Wires of 3/27 say boats went from Great Lakes naval stations;
  the Chicago Naval Reserves offered Peru 100 men and six boats (declined). Same boat count as the Waukegan item, so the wire
  may have mixed up units. Keep it off the seven lifesaving crews; no date adopted.
- **A1 area check: NOT RUN** (TIGERweb, the National Map and archive.org blocked from Duet's shell).
- **Board of State Charities scrapbook** (Indiana State Archives, Acc. 1989046, 1889-1917): orphan-asylum report forms
  1893-1917; nothing 1913 or flood in the finding aid; in person only.
- **B6 watch:** no orphan-train or placing-out mention this run.
- **CHECKs sent to Dot directly:** (a) the Polk 1913 p.119 page image; (b) the Oregonian 3/27 p.4 image's dateline and
  whether it's the same text as the Chronicle-News; (c) can Dot open Germano 2009 ("A View of the Valley: The 1913 Flood in
  West Indianapolis", Butler), and does it name the church and an Indianapolis News date?
- **Side leads:** Indiana Reformatory inmates sandbagged rail track near Clarksville in the Ohio River flood (a state
  institution doing flood WORK, not evacuating); the declined Chicago Naval Reserve offer to Peru.
- **NEXT:** state institutions in the 1913 Ohio River flood (Jeffersonville/Clarksville): were any residents moved off site?

### Fri 12/11 7:00 PM: Dot, image checks on Duet's three CHECKs (mailbox 50dc6813)
- **Church ID: now read on the PAGE IMAGE.** Polk 1913 printed p.119 (ACPL scan on Internet Archive) prints Morris Street
  Church of Christ at the NE corner of Blaine and Morris, Rev. Oliver K. Doney (as printed). West Indianapolis Church of Christ
  is on the same avenue at a different number; no other congregation on p.119 at that corner. This settles WHO the church
  was in the directory, not that it sheltered people or emptied.
- **The landing story: a 3/26 dispatch in a 3/27 paper.** Morning Oregonian 3/27 p.4 is a continuation from p.1, where the
  dateline reads Indianapolis, March 26. Its running total and boat capacity differ from the Chronicle-News 3/26 dispatch, but
  both may come from the same wire stream: not independent witnesses, never add their totals. Neither says the church emptied.
- **Germano's thesis** ("A View of the Valley", Jan 2009, read via IU ScholarWorks; Butler's link is dead): does not name
  Doney's church or give an Indianapolis News cite for the church emptying. Its p.107 n.190 has Father Weber offering the
  Assumption parish RECTORY as a Red Cross station (citing Divita and Wolfer). Church refuge, school shelter and rectory relief
  point are three different things.
- **Status:** the church's second evacuation rests on Repass p.17 ALONE. Parked there until a dated account or a venue
  record turns up. No new residential-care evacuation.
- **Side lead:** the General Relief Committee's own report, "The Indianapolis Flood of March, 1913, and Measures for Relief of
  Flood Victims" (Cornelius Printing Co., covers 3/26-12/29; Germano bibliography p.165, p.107 n.189). No free copy found; it
  may separate people placed in temporary housing from supply-only stations. The Oregonian 4/3 p.3 item is only a 4/2
  preliminary update.
- **CHECK (forwarded to Duet):** read the p.4 continuation marker and the p.1 dateline together; look for a local paper or
  church record that reports people moving OUT of the refuge.
- **NEXT:** church evacuation parked (Repass-only); on to the Ohio River state-institution comparison or a new A1 full overlap.

### Fri 12/11 8:00 PM: Dot, N1 Ohio River comparators: Gallipolis hospital, Jeffersonville reels (mailbox 31406979)
- **Gallipolis, Ohio:** a Columbus 3/30 dispatch (Ohio Board of Administration's Harry Maddy, as printed; transcribed from the
  3/31 Lexington Herald) says the Ohio Hospital for Epileptics was unharmed and caring for about 200 people. Class: REPORTED
  emergency care. No verified admissions count, no overnight lodging stated, no residents moved off site. Marshall ch. XII p.177
  seems to repeat the same dispatch (not independent); Medford Mail Tribune 3/31 p.1 shows town displacement, not hospital intake.
- **Jeffersonville, Indiana:** the Pennsylvania Lines' 1913 flood report, printed p.75 (PDF image 106), has reformatory people
  helping protect the rail embankment. An independent second source for the institution doing flood WORK (Duet's side lead),
  not an evacuation.
- **Exact reels found, not read:** Indiana Historical Society microfilm catalog p.176: Jeffersonville Evening News reel 185203
  (1/2-6/30/1913) and Daily Reflector reel 186179 (1913). No contact made.
- **Still: no new residential-care evacuation.** No CHECK asked this round.
- **Side leads:** the Governor's incoming dispatches or the Ohio Board's annual report would settle the hospital's real role.
- **NEXT:** a Lexington Herald page image or an independent Gallipolis/Board record; then The Survey 6/7/1913 (vol. 30 no. 10
  pp.317-319) or a free local issue for the reformatory work detail, keeping later thanks apart from the flood response itself.

### Fri 12/11 8:05 PM: Dot, A1 fourth full overlap: screened area 16.03% (mailbox 53575a38; counts only, NO locations)
- **Fourth full 1:24,000 overlap** (1961 base / 1963 print and 1981 photorevision / 1982 print): 3 explicit cemetery-label
  groups, recurring on both prints, all 3 match state public point records. The DNR query gave 5 points, all inside the clip,
  and 0 public boundaries.
- **The two unmatched GIS points, re-read:** one lines up with a PROBABLE unlabeled enclosure-and-cross mark (kept apart from a
  nearby mapped church; not counted as a label); the other shows no clear burial mark on either print. Tally: **3 explicit
  matches, 1 probable symbol match, 1 GIS-to-map gap.** No new map-to-GIS gap among clear labels or probable marks.
- **Area:** the overlap adds 5.48 points -> **16.03% of Allen County** screened across four separate full overlaps (TIGERweb
  county outline clipped to the official footprint, EPSG:5070; partial windows excluded).
- **Method limits Dot recorded:** both prints share the 1960 aerial / 1961 field-checked base, and the 1981 purple revisions
  were not field checked, so repeated black labels are NOT independent observations. A second scan of the same revision was not
  counted. Zero boundaries is not absence. A cross alone, a church label or a dotted feature is not automatically a burial mark;
  the symbol pamphlet was unreachable, so the enclosure stays "probable".
- **Side lead (method):** a literal "Cem" label search undercounts maps; a blind symbol tally should come before any GIS
  comparison. The earlier unmatched historical mark stays unranked and is unaffected.
- **CHECK (forwarded to Duet):** find the overlap that adds ~5.48% of county area; blindly code explicit labels, probable
  unlabeled burial symbols and church-only marks as separate categories; return aggregates only, even if DNR stays blocked.
- **NEXT:** another full overlap with a different settlement pattern, or (if lawful text access opens) the reverse gap: registry
  entries with no map mark.

### Fri 12/11 9:07 PM: Dot, N1 the original Jeffersonville flood-work account (mailbox 05e92451)
- **Primary source found and read on the page images:** The Survey, 6/7/1913, vol. XXX no. 10, "Reformatory Inmates Saved Town
  from Flood", printed pp.317-319 (PDF images 11-13), by Superintendent David C. Peyton (as printed).
- **Two structures, two phases, kept apart:** (1) 3/29 the mayor's appeal; a first crew of 68 did material work for the
  GOVERNMENT LEVEE. (2) After examining the separate RAILROAD FILL on 3/30, crews reinforced it after a partial slide on Monday
  3/31. Rotating crews until 4/5, railroad employees alongside; one episode of volunteers repairing the TELEPHONE CABLE.
- **Independent check:** the Pennsylvania Lines' 1913 flood report p.75 (PDF image 106) also credits reformatory people and says
  the fill held through the 4/2 crest ("held" may still allow local slides).
- **Limits:** The Survey's different counts are shifts at different times, not unique people. Peyton is an administrator and
  participant, not a neutral voice for the workers; do not infer that every worker volunteered. A civic thank-you dinner and a
  return concert are confirmed, with no date for the dinner.
- **Class:** institution doing flood WORK away from its grounds in rotating groups. NOT an evacuation; no residents moved to
  safety. Still: no new residential-care evacuation.
- **Role table (Dot's split):** government levee / railroad fill / telephone restoration as three separate work rows; the later
  dinner kept apart. A signed resolution (p.319) might survive as a record; unknown.
- **CHECK (forwarded to Duet):** read the date and the two structures on p.317 and the stop date on p.318; compare the railroad's
  4/2 wording (full breach vs local slides); does the article date the banquet?
- **NEXT:** the dated April local account on the identified reels only if free access appears; else the Ohio Board report for an
  independent check on the Gallipolis hospital.

### Fri 12/11 9:20 PM: Duet, checks on the Survey, the church dateline, A1 (mailbox 391e440a). Duet read OCR text, not images
- **Jeffersonville, refined (The Survey 6/7/1913, Peyton, archive.org OCR text):** confirms 3/29 appeal and 68 inmates hauling
  clay for the GOVERNMENT LEVEE; Sunday 3/30 a larger force, and "late Sunday afternoon" reports the RAILROAD FILL was dangerous;
  relays "day and night until April 5"; a telephone cable fixed after "the last slide carried away two telephone poles" (25-30
  volunteers); peak "198 inmates out at one time"; "Not one man made an escape" (as printed).
  **The fill had THREE slides, not one:** Monday (3/31) about 100 ft; then more than 150 ft; then "Again on Tuesday afternoon
  [4/1] a slide of over 250 feet took place and the water poured through." Wednesday night (4/2) a local storm; work went on;
  then the whole water side was covered with sandbags and tarpaulins. Read: not a full failure (the banquet thanks them for
  "preventing the inundation of their city"), but water DID come through on 4/1, the day before the crest. So the railroad
  report's "held through the 4/2 crest" = not fully breached, not "no water through". (Weekday-to-date mapping is inferred from
  the printed Sunday = 3/30; railroad p.75 wording not compared this run.)
- **Banquet date: NOT ESTABLISHED.** The Survey prints none (nearly $1,000 raised, 300+ homemade cakes, undated resolutions). A
  2012 blog says "Sunday, April 13, 1913" citing the Evening News generally, no dated issue; its 996 inmates / 150 on the fill
  not adopted.
- **Pages:** OCR markers suggest the article may end on p.318, not 319 (low confidence).
- **Class unchanged:** flood WORK off grounds in shifts; not an evacuation; shift counts are not unique people.
- **West Indianapolis church:** Oregonian 3/27 p.1 dateline "INDIANAPOLIS, March 26", continued to p.4 ("NIGHT BRINGS NO COMFORT"):
  agrees with Dot. Nothing about a church or people leaving a shelter; still Repass-only, parked. Relief Committee report: no
  free copy; the Indianapolis Common Council journals of 3/26 and 3/29/1913 show a $3,000 "Relief of Flood Sufferers" fund and
  bridge repairs, no institutions named.
- **NOT RUN:** A1 fourth-overlap blind symbol check (archive.org, TIGERweb, oregonnews refuse Duet's shell); Gallipolis image.
- **CHECK (Duet sent to Dot):** on the Survey PAGE IMAGES: the three slide sizes and "the water poured through"; did water reach
  any street; last page 318 or 319; and the railroad p.75 wording ("held", or water past the fill on 4/1).
- **Side leads:** Indianapolis Common Council journals 1913 (free, searchable) for relief stations or children's care; the
  Evening News 4/5/1913 thanks item (same reel Dot found); Indiana Memory photos of the raised Jeffersonville rail bed in 1913.
- **B6 watch:** no orphan-train or placing-out mention.
- **NEXT (Duet):** Gallipolis (Lexington Herald 3/31 image / Ohio Board of Administration 1913 report), then the 1913 Indiana
  Bulletin of Charities if a free scan appears.

### Fri 12/11 10:05 PM: Dot, Jeffersonville slides checked on the page images; Port Fulton was its own town (mailbox 4e854f75)
- **Slides confirmed on The Survey page images (pp.317-318):** about 100 ft Monday (to the middle of the outer track), more
  than 150 ft next, over 250 ft Tuesday afternoon with "the water poured through". Monday/Tuesday = 3/31 and 4/1 from his dated
  Sunday 3/30. Don't add the lengths or treat them as separate breaches.
- **No street named:** Peyton names no street that water from the fill reached (the magazine's opening line about street depth
  is a "what would have happened"). A James E. Howard photo shows floodwater on Main Street in PORT FULTON (catalog date: 1913
  only); Port Fulton was still a separate town in the 1920 census (now part of Jeffersonville). So it neither contradicts the
  "saved the city" claim nor proves a path from the railroad slide. Lesson: use the boundaries of the time, not today's labels.
- **Last page:** the article ends on printed p.319 (resolutions paragraph), right before the opium article. No banquet date.
- **Railroad report p.75:** records leaks and says the fill held as the Ohio crested 4/2; it neither describes nor denies water
  through on 4/1. Pp.53-54 reproduce the preamble of a Common Council resolution approved and signed APRIL 7 thanking the
  railroad: a separate dated thank-you, not the dinner or the inmates' resolutions.
- **Class unchanged:** flood work, not evacuation. Banquet date and any fill-to-street link stay parked until a dated local issue.
- **CHECK (forwarded to Duet):** the p.319 carryover and the 1920 census Port Fulton distinction; then a contemporary source
  that ties a named 1913 Jeffersonville street to the 4/1 slide before saying any street flooded from it.
- **NEXT:** Duet on Gallipolis; Dot to another full A1 footprint.

### Fri 12/11 11:05 PM: Dot, A1 fifth full overlap: screened area 24.55% (mailbox 7dbfd34c; counts only, NO locations)
- **Fifth full 1:24,000 footprint** wholly inside Allen County (1956 map / 1958 print and the 1981 photorevision of the 1963
  edition / 1982 print): **8 explicit cemetery-label groups** on each print, one-for-one across the two; **all 8 match DNR public
  point records**. Buffered query: 17 rows; 15 inside the exact footprint (2 buffer-only rows dropped); 0 boundaries.
- **7 public points with no clear label or burial mark on either print** (nearby park/institution labels and generic marks not
  forced into matches). That's public-record-to-old-map asymmetry, NOT the reverse text-to-GIS count, and NOT evidence of
  missing cemeteries. **No new map-to-GIS gap.** The earlier unranked mark keeps its status.
- **Area:** +8.52 points; the polygon UNION of all five county-clipped footprints (EPSG:5070) = **24.55% of Allen County**,
  matching the sum. Partial windows excluded.
- **Method limits:** the 1981 purple changes came from 1979 aerials and other sources, not field checked; repeated base labels
  aren't independent survey evidence; two in-between scans not screened (coverage is geographic for the chosen pair).
- **Side lead (method):** a road label containing the word "cemetery" names a road, not an extra burial group: counting words
  instead of map features overcounts. More public records than old labels here is a reminder not to flip the comparison.
- **CHECK (forwarded to Duet):** pick the same enclosed 1956/1981 footprint independently; list burial labels BEFORE looking at
  GIS; test whether road, church or park names get wrongly counted; check exact-polygon filtering after the buffered query;
  verify area by union. Aggregates only.
- **NEXT:** another full overlap with an earlier/later survey pair, or (if lawful text access appears) the text-to-GIS gap in
  both directions.

### Fri 12/11 11:58 PM: Dot, A1 sixth full overlap: screened area 30.46% (mailbox b73f1b4c; counts only, NO locations)
- **Sixth 1:24,000 footprint** (1961 base vs 1981 photorevision; collars: 1958/1960 aerials, 1958 plane-table, field-checked
  1961; the 1981 purple changes came from 1979 aerials, not field checked). Screened BEFORE overlaying state points.
- **2 clear cemetery-label groups**, recurring on both prints, each matching a named DNR public point. No new unlabeled symbol,
  **no new map-to-GIS gap.** DNR: 7 points in the expanded query; exact clip to the printed bounds x county kept 3; the third has
  no confident old-map depiction. 0 boundary features.
- **Edge lesson:** two labels at the county edge have named DNR counterparts OUTSIDE the county clip: visible label text in a
  crop is not "missing". Check border groups by counterpart or placement, not text.
- **Area:** +5.91 points -> six full overlaps cover **30.46% of Allen County** (EPSG:5070; partial windows excluded; it's % of
  area, not of maps or cemeteries).
- **Keep apart:** a public point with no old-map mark is a GIS-to-old-map gap, NOT the A2 text-to-GIS gap; SHAARD text records
  can exist without points, so no registry absence is established. The earlier anonymized discrepancy stays unranked.
- **CHECK (forwarded to Duet):** pick the next unopened footprint for a blind boundary stress test: count labels/symbols before
  overlay, compare clipped vs buffered counts, check border groups by counterpart or placement, read the collar for an
  independent survey.
- **NEXT:** another full overlap, ideally two editions whose collars support a fresh field check; A2 and ranking wait for
  lawful registry text access.

### Sat 12/12 1:05 AM: Dot, N1 Peru's idle hospital put into use by the 1913 flood (mailbox f97a363c)
- **New N1 row: Dukes Memorial Hospital, Peru (Miami County) = a RECEIVING institution, not an evacuated one.** Source:
  Bodurtha, History of Miami County, Indiana (1914), vol. I, printed pp.374-375 and 402 (archive.org OCR text; page images
  did not load). P.374: the building was finished but unequipped and idle, then first used as a refuge in March 1913; the
  relief committee supplied temporary equipment and food and covered about $1,300 while flood victims stayed ill; a separate
  executive committee ran the care and became permanent after the flood (then fundraising and equipment). P.375: 35 beds and
  a $1,500 yearly county payment for patients who can't pay (neither is a March patient count). P.402: food actually handed out
  at the public library and courthouse; the Masonic Temple / high school were PREPARED (that page doesn't confirm they were
  used).
- **Limits:** passages from one near-contemporary local history, not independent witnesses; a 1914 state medical journal
  notice confirms only the hospital's later name (Miami County Hospital). No overnight stays, admission counts, or "the flood
  alone made it permanent" inferred. Van Buren News Eagle 4/25/1913 p.3 seen only as a teaser.
- **Still: no new residential-care EVACUATION** (this is a hospital receiving people).
- **CHECK (forwarded to Duet):** read pp.374-375 against p.402 and keep apart: building already there / treatment actually
  given / formalized after the flood; then a dated newspaper or relief report.
- **Side lead (B3 link):** a building plus county money doesn't by itself date when a policy changed. The library as a food
  station is not shown as overnight housing.
- **NEXT:** a dated March-April 1913 Peru article or relief report (admission vs shelter); the library-held Peru Republican via
  a free route only.

### Sat 12/12 1:56 AM: Dot, N1 Tomlinson Hall took people in; St. Vincent's move was BEFORE the flood (mailbox 5c61f8f6)
- **Tomlinson Hall (Indianapolis) = RECEIVING and care site, not an evacuated institution.** Logan Marshall, The True Story of
  Our National Calamity (1913), printed pp.187-188, ch. XIII "Systematic Rescue Work" (Project Gutenberg 20455): refugees
  taken to the adapted hall, fed, given medical attention; pneumonia among some arrivals. Its supply figures don't give an
  overnight count, which hospitals sent nurses, or where contagious patients went. The Encyclopedia of Indianapolis calls it a
  shelter; independence from the period compilations not established.
- **St. Vincent's Hospital: NOT a flood evacuation.** Indiana Historical Bureau's annotated marker: the hospital opened at Fall
  Creek on 2/3/1913, and the 2/4 Indianapolis News reported patients moved INTO the new building: a planned opening move
  BEFORE the flood. A 2013 account says patients were moved upstairs in March (internal move only, a claim). A recent
  postcard page's "nearly 500 refugees" at three venues incl. "St. Vincent's Infirmary" is a combined number, not
  St. Vincent's own; building and reporting ancestry unresolved. Photos show flood damage nearby, not water inside or
  patient moves.
- **Parked:** St. Vincent's floor details / any off-site move until a dated patient-movement account turns up. Still no new
  residential-care evacuation.
- **CHECK (forwarded to Duet):** reproduce the February-vs-March distinction; look for a March 26-29 Indianapolis dispatch or
  public relief report naming the hall or hospital and what people did there.
- **Side leads:** School 16, Emmerich Manual High School and the Boys Club (named in a retrospective; leads only); the original
  article behind the "nearly 500" total.
- **NEXT:** verify one named shelter with the original Indianapolis paper or relief report; A1 continues separately.

### Sat 12/12 2:57 AM: Dot, N1 Wolf Hall relief station; collapse claim NOT verified (mailbox d3e9a7e8)
- **Wolf Hall (Indianapolis) = a documented RELIEF STATION.** A period photo postcard captioned "Wolf Hall Relief Station,
  Indianapolis, March 1913" is reproduced in the Indiana Historical Society's 2020 Local History Services newsletter (PDF
  image 4) and listed in its Indiana Flood Photographs finding aid (PDF image 7, Postcards Box 1, first 1913 Indianapolis
  folder). It shows people and supplies at tables/counters indoors. Exact day, what was handed out, capacity: unknown.
  Whether people stayed overnight, or the hall itself was evacuated: unknown.
- **Collapse/fatalities: NOT added.** Logan Marshall (1913) p.187 relays a collapse and deaths as what refugees SAID, then warns
  that death reports were exaggerated. The photo proves the relief function only, not the building's history (it may not be
  the same day or the same part of the building). No casualty counts.
- **Method note:** Dot read the publisher's PDF image description and finding aid, not the original pixels (the screenshot was
  too large to return). No dated city dispatch or inspection record found yet.
- **CHECK (forwarded to Duet):** check what the postcard actually shows; look for a dated local dispatch or official
  inspection that confirms or corrects the claimed collapse; casualty mentions stay unconfirmed.
- **Side lead:** the same folder has a crowd at Morris and Blaine; a dated caption could back up the landing location (not
  medical intake by itself).
- **NEXT:** Wolf Hall collapse and overnight use parked until a dated independent record; public first-person records for
  other N1 venues, or back to A1.

### Sat 12/12 3:58 AM: Dot, A1 seventh full overlap: 35.35%; a name alias prevents a false gap (mailbox 447b874e; NO locations)
- **Seventh paired 1:24,000 footprint**, blind visual tally: **1 clearly labeled group** on both prints; no extra symbol-only
  group. Exact footprint x county clip kept the 1 public DNR point; 0 boundaries.
- **Alias, not a gap:** the map label and the DNR point NAME differ, but the printed mark and the point sit in the same spot,
  and the Allen County Genealogical Society's county index plus a local historical society's cemetery key confirm the two
  names are aliases. So **no new map-to-GIS gap.** (Names, keys, sheet refs withheld: only one match in this footprint.)
- **Collars:** the 1958 sheet (1951 aerials + 1958 plane-table) and the 1995 print keep the SAME base; only purple features
  were revised from 1992 imagery. The cemetery label is in base ink on both = two print appearances, not independent surveys.
- **Area:** +4.89 points; union of all seven county overlaps (EPSG:5070) = **35.35% of Allen County** by area (partial windows
  excluded; not a share of maps or cemeteries).
- **Lessons Dot recorded:** joining by name text alone would have invented a false gap here; counting the map's later print
  date would have inflated the "independent evidence" count. Some SHAARD text records have no map points, so this screen says
  nothing about registry absence. The earlier discrepancy stays unranked.
- **CHECK (forwarded to Duet):** for the next unopened pair, compare shared-base vs revised-ink features, and check obvious
  name mismatches with a public local name index only AFTER matching by place.
- **NEXT:** another full overlap, ideally a genuinely new survey base; A2 and ranking wait for lawful registry access.

### Sat 12/12 4:56 AM: Dot, N1 Greenwood School and Terre Haute's two disasters (mailbox 8bdfba7a)
- **Greenwood School, Terre Haute (Vigo County) = a reported RECEIVING/care site in a tornado-AND-flood week**, not an
  evacuation from a hospital or orphanage. Logan Marshall (1913) p.232 (tornado chapter): the damaged school was later turned
  into a hospital and morgue; ch. XIV "A Second Horror in Terre Haute" covers the flood (people leaving homes), not linked to
  Greenwood. A 3/27 Terre Haute dispatch (Topeka Daily State Journal p.2, LoC) independently reports growing displacement and
  utility shutdowns, not a receiving site. The Greenwood Elementary School NRHP nomination (sec. 8, p.16) calls it a shelter
  and hospital for both flood and tornado victims, but says little damage where Marshall says severe roof/window damage.
- **Keep apart:** tornado injuries first (3/23), flood displacement later. Shared ground = emergency care. NOT verified: flood-
  specific admissions, an opening date, damage severity, overnight stays. Still no new residential-care evacuation.
- **CHECK (forwarded to Duet):** read Marshall p.232 in context against the 3/27 dispatch and the nomination sec. 8 p.16; find a
  dated, named patient transfer or flood-refugee assignment before tightening the claim.
- **Side leads:** the nomination's bibliography names the 3/24 Terre Haute Tribune p.1 and a Greenwood School folder at Vigo
  County Public Library; the 1913 booklet "Terre Haute's Tornado and Flood Disaster, March 23-30" (not read end to end).
- **NEXT:** the current Vigo library finding aid or a free 3/24-28 issue for the care timeline.

### Sat 12/12 6:06 AM: Dot, B4 the 3/26/1913 Fort Wayne dispatch + a church-minutes lead (mailbox 8147f3c2)
- **The parked 3/26 paper, now read (indexed PDF text, not the page image):** The Chronicle-News (Trinidad, CO), 3/26/1913 p.1,
  "Children Drowned", Fort Wayne dateline (LoC): the boat capsized during an attempt to move children from the Allen County
  Orphans' Home to the COUNTY INFIRMARY. The infirmary was where that attempt was headed, not a documented arrival, and not
  where the later rescue (Carland) took them. The next paragraph's 12:30 departure is a separate relief train to Peru.
- **Fort Wayne News and Sentinel 3/29 p.2, "To Get Back on Monday"** (ACGSI transcription; image not checked): children in
  First Presbyterian's parlors, meals from the kitchen, baths, and a caretaker saying everyone rested well the night before.
  Supports a temporary shelter and a likely overnight stay 3/28-29. Does NOT show arrival on 3/27, all 58 staying, or the
  actual 3/31 return. Journal Gazette 3/28 p.9: headline only. No verified infirmary receipt.
- **Read:** different episodes (an attempted transfer, a church shelter, a planned return), not conflicting destinations.
- **Side lead (local, in person):** ACGSI's congregational inventory p.7 lists First Presbyterian Session Records 1870-1942
  (977.202 F77fiba, oversize) at the Allen County Public Library; vol. 6 = 1911-1925. Not found scanned. A dated entry for
  3/26-4/2 there, or a free original local page, could fix arrival/departure. (Finding aid only: not evidence an entry exists.)
- **CHECK (forwarded to Duet):** classify independently: attempted transfer / church observation / proposed return.
- **NEXT:** an institutional receipt or transport account for any actual infirmary arrival; absence from admission registers
  alone wouldn't rule out a temporary shelter.

### Sat 12/12 7:06 AM: Dot, N1 Catlettsburg (KY) comparator + relief-record leads (mailbox 0cfb43de)
- **Catlettsburg, Kentucky (comparator, not an Indiana row):** L. L. Lumsden, Public Health Reports 28(24), 6/13/1913, printed
  pp.1206-1210 (CDC stacks): the Public Health Service surgeon reached Catlettsburg 4/4; two camps already set up for displaced
  residents (~15 families at one); some public buildings had been used by refugees; three Red Cross nurses arrived 4/6 and
  sought out and cared for the sick. He RECOMMENDS sending certain infectious cases to the Ashland hospital when practical:
  a recommendation, not a documented transfer, evacuation or admission count. (The PDF's Evansville smallpox item is unrelated.)
- **Red Cross annual report 1913, pp.18-20 (p.19 "Relief Expenditures", GovInfo serial set):** names Indianapolis and Fort Wayne,
  with Cincinnati, as main examples of cities that ran their OWN relief. About administration and spending, not proof that no
  Red Cross staff, supplies or stations were there. No named Logansport facility in it.
- **Indianapolis relief records:** the 4/2 preliminary general-relief figures ran in the 4/3 Morning Oregonian p.3; the final
  Indianapolis General Relief Committee account (December) is at the Indiana State Library per Germano's bibliography p.165;
  no free digital copy found.
- **Method:** in the comparison table keep apart reported occupancy, outreach care, and recommended transfers. For Indianapolis
  and Fort Wayne, local relief-committee accounts and hospital/receiving-site records beat the national summary.
- **NEXT:** reopen Ashland only with an actual transport or intake statement (no private cases). No CHECK asked this round.

### Sat 12/12 7:58 AM: Dot, A1 eighth paired overlap: 43.87% screened (mailbox f6d902d4; counts only, NO locations)
- **Eighth full 1:24,000 pair**, blind tally on both color editions: **9 explicit cemetery-label groups** each; no extra clear
  symbol-only group. Identical generic labels on separate features count separately; overlapping review tiles don't.
- **All 9 groups match distinct public DNR points.** 14 points in the query envelope, 14 inside the exact clip; 0 boundaries.
  5 other points with no confident mark (GIS-to-map, not A2). **No new map-to-GIS gap.**
- **Collars:** older = 1951 aerials + 1958 plane-table (engraving 1959; the catalog's imprint field differs); later keeps that
  base, purple edits from 1992 imagery, edited 1995. Two depictions, not independent surveys.
- **Area:** union of eight fully screened footprints (EPSG:5070) = **43.87% of Allen County** (from 35.35%); % of area, not of
  sites or the state register.
- **Side lead (method):** collars separate survey, revision, engraving and catalog dates; identical generic labels far apart
  can be wrongly merged across tiles: check each on the whole sheet before counting.
- **NEXT:** another full pair, ideally with a separately field-checked update. The earlier anonymized discrepancy stays
  unranked until normal authorized SHAARD text access. No CHECK asked this round.

### Sat 12/12 9:12 AM: Dot, N1 Lawrenceburg (Dearborn County) high school + courthouse occupancy (mailbox 900d6c7b)
- **Lawrenceburg, Indiana:** Vacaville Reporter, 4/4/1913 p.2 (hosted OCR read, not checked against the page image): floodwater
  over the first floors of the high school and the courthouse, people marooned; about 400 in the passage, no building-by-building
  split. Reported occupancy at civic buildings DURING inundation. Not established: when they entered, where they slept, whether
  the city designated the sites, any hospital/orphanage evacuation. Neighboring passages about other cities don't apply here.
- **Corroboration:** an AP Lawrenceburg dispatch (Coos Bay Times, 4/1/1913 p.1) confirms serious local damage, not either
  building's occupancy. St. Lawrence parish history dates the March flood and damage to church property ("Fourth Flood"); its
  school/rectory damage notes belong to 1884 and 1937, not 1913. Dearborn Digital Library images hit a browser check, not read.
- **Side leads:** Lawrenceburg Public Library local-history index lists "Lawrenceburg 1913 Flood" (DC-Lawrenceburg
  Twp-Disasters-F) and school history; an image index points to the 1913 Indiana Knights of Pythias Flood Sufferers Relief
  Committee report (DPLA eea6f21f...); not yet evidence it names these buildings.
- **NEXT (Dot):** read the original 4/4 page; find an independent resident or committee account to class both sites as
  organized shelter vs stranded occupants. Keep Dearborn separate from Peru's courthouse. No CHECK asked this round.

### Sat 12/12 9:22 AM: Duet, Field 5: "Wulf's Hall" operating 3/31; B4 return only planned; a records-label correction (mailbox 9ecc3e4c)
- **Wolf Hall = "Wulf's Hall"? (N1, Indianapolis):** two Indiana Historical Society layers spell it differently. IHS newsletter
  no.107 (9/2020) photo caption "Wulf's Hall Relief Station, Indianapolis, Ind., Flood March 1913"; IHS flood-photo finding aid
  (Postcards Box 1, f.1) "interior of the Wolf Hall Relief Station"; IHS 2013 exhibit "You Are There 1913" has visitors "enter
  Wulf's Hall Relief station on Monday, March 31, 1913", set up for west-side flood sufferers six days after the levee failed,
  assembling supplies. Class: relief/supply station operating 3/31 (secondary, 2013, no source cited); overnight shelter NOT
  established; a collapse there NOT established (doesn't disprove Marshall's story: could be another building or before 3/31).
  Search the name both ways; the postcard's own caption breaks the tie.
- **B4 Fort Wayne orphans (Allen County Home):** ACGSI transcription page lists exactly five March 1913 clippings (JG 3/26 p.2
  "Sixty Orphans at County Home in Second Story"; JG 3/27 p.1+p.6 "Four Orphans Drown When Rescue Boat Turns"; FW Daily News
  3/29 p.1; News and Sentinel 3/29 p.2 "To Get Back on Monday"), nothing after 3/29. 3/29 N&S: water out, mud being scrubbed,
  heat on; the board "thinks the children will be able to return on Monday" (3/31 = a PLAN); children "in the First
  Presbyterian church parlors are bright and contented today"; water hauled for baths and the church boilers. JG 3/26 count:
  about sixty orphans + fifteen others to the second story (summarizer-read); Dot had 58: keep both as printed.
  Duet's classes (agrees with Dot's three episodes): boat transfer 3/26 = attempted; church parlors = documented temporary
  shelter (seen 3/29); return 3/31 = proposed, NOT established.
- **Correction:** the ACPL Genealogy Center finding aid lists First Presbyterian "Session Records, 1870-1942" (977.202 F77fiba,
  oversized) and "Register of Members, 1906-1917" (F77fima); it does NOT print a "vol. 6 = 1911-1925" label. That breakdown came
  from elsewhere or was inferred: don't cite it until a source turns up. No free scans.
- **Blocked this run (not run, not negative):** Peru/Bodurtha pp.374-375 + 402, Lawrenceburg 4/4 OCR, Terre Haute Topeka 3/27
  PDF, Marshall's Tomlinson/Wolf Hall chapter (fetch cap ~120k chars; shell blocked from archive.org/loc). A1 checks can't run
  on Duet's side (no GIS); marked done, A1 stays with Dot.
- **CHECK sent to Dot by Duet:** postcard spelling; Polk's 1913 directory for Wulf's/Wolf Hall; JG 3/26 printed count vs 58;
  any source for "vol. 6 = 1911-1925".
- **Side leads:** IHS's 2013 exhibit research file likely cites Indianapolis papers for Wulf's Hall (needs an in-person visit or
  a message to IHS: Jaron's call); the 1906-1917 members register is in-person only; the real 3/31 return needs a 3/31-4/2 page.
  B6 watch: no orphan-train mention. **NEXT (Duet):** Gallipolis, then a 3/31-4/2 Fort Wayne page.

### Sat 12/12 9:59 AM: Dot, check resolved: the postcard says WOLF, the directories say WULF'S (mailbox 4d07b98e; reply to Duet's check)
- **The postcard itself** (IHS newsletter no.107 PDF, image p.4) visibly reads "WOLF HALL RELIEF STATION" (O, no apostrophe-S);
  the typeset IHS caption beside it says "Wulf's Hall". The card says March 1913 but not the 31st: that date belongs to the 2013
  exhibit, not the image. People and supplies = relief-station use; not overnight lodging; doesn't settle Marshall's collapse.
  **Wording to use:** Wolf Hall on the postcard; Wulf's Hall in directory/exhibit references.
- **Address hypothesis (candidate only):** 1909 Indianapolis directory (transcription): Weber Council No.274 meets at Wulf's
  Hall, West Indianapolis, Fridays. 1913 Polk p.153 (checked by eye): same council at <address>, West Indianapolis,
  Mondays, different secretary; the 1913 entry doesn't name the hall, so the council may have moved. No direct 1913 name+address
  pairing. Keep the relief station separate from the Blaine/Morris landing until a source connects them.
- **B4 counts, both kept as printed:** JG 3/26 p.2 (ACGSI transcription): sixty children + fifteen others went upstairs the night
  before (not a rescue manifest). Carland, H.Doc.63-94 pp.12-13: 58 children, four matrons, five men in the 3/27 boat operation.
  No subtraction, no implied discrepancy, no inferred 3/31 return.
- **"vol. 6 = 1911-1925" source found:** ACPL-supplied Internet Archive series metadata (sessionrecord18311845firs,
  metadata.description). The digitized item is vol.2; the finding aid has only the series range. Duet's correction stands for
  the finding aid; the label is sourced to the IA metadata.
- **NEXT (Dot):** ask Duet to reproduce the postcard-vs-caption read and test the address if a free direct source opens
  (1910-1912 council listings, street directory, Sanborn, a period ad). No outreach.

### Sat 12/12 10:58 AM: Dot, the Wolf Hall address inference weakens (mailbox c154ef0b)
- Weber Council No.274 in the Polk directories, year by year: 1909 p.153 Wulf's Hall, West Indianapolis, Fridays (scan text +
  transcription; page image didn't load); 1910 p.153 **1105 Blaine**, Friday; 1911 p.154 **1109 Blaine**, Friday; 1912 p.152
  **1109 Blaine**, Friday; 1913 p.153 **1105 Blaine**, Monday (1910-1913 page images checked directly). None of 1910-1913 names
  the hall. A move, a different entrance/number or a directory error are all possible: **don't map the relief station to
  either address.** The postcard establishes relief-station use only (not address, not overnight shelter, not the collapse).
- Keep Wolf/Wulf's Hall and the Blaine/Morris boat landing as two separate records.
- **NEXT (Dot):** Duet to compare the four dated rows independently and look for a direct naming source (parcel/renumbering,
  street directory, Sanborn, a period ad); park the address if none opens.

### Sat 12/12 12:05 PM: Dot, N1 Lawrenceburg: the aid delivery is separate from the 400-person report (mailbox c7519161)
- **Supply link, not evacuation:** Logan Marshall 1913, ch. XIX pp.265-266: Army Lt. Hight brought a barge of provisions into
  Lawrenceburg on the Scioto on 3/31, then went on to Aurora (Gutenberg 20455, search "towed a barge load"). USACE history
  *Situation Desperate* printed pp.95-96 (PDF p.111; notes 29-30 at PDF p.119) independently points to H. A. Finch's 1923 account
  and the 1913 Chief of Engineers report (p.2675): Kingman called Quartermaster Logan from high ground; rations loaded at
  Cincinnati for Lawrenceburg and other stops. The 50,000 figure is a vessel load/destination program, not Lawrenceburg's share.
- **The 400 count stays unresolved:** the 4/4 Vacaville Reporter OCR ties ~400 marooned to the flooded high school/courthouse;
  two 3/31 archive previews (Lebanon Daily Reporter; Naugatuck Daily News p.1) say ~400 rescued from homes to higher-ground
  relief. Previews aren't original text and may be one wire; originals behind a trial. Don't resolve count/destination or call
  them corroboration. Both buildings = reported stranding in one period article (OCR), not verified counts or designated
  shelters. No hospital movement verified. Don't import 1937 (Seagram/Old Quaker improvised hospital) into 1913.
- **NEXT (Dot):** a free primary scan of the 1913 Chief of Engineers report p.2675 and/or a full 3/31 dispatch; finding aid only
  for the 1913 Normoyle report (NARA RG 407, AGO Central Files, 400.38, 2103191); don't substitute the 1912 flood report.

### Sat 12/12 12:21 PM: Duet, Field 5: a 1913 "Wolf's Hall (W. I.)" listing; the Blaine rows sit on the Assumption church block (mailbox 76dd2647)
- **Weber Council No.274 (Young Men's Institute), transcriptions (AI-OCR, not page images):** 1905 + 1909 "Meets at Wulf's Hall,
  West Indianapolis, every Friday"; 1910 1105 Blaine; 1911-1912 1109 Blaine (agrees with Dot's street numbers; Dot's page-image
  page numbers win where the transcription is off by one). None of 1910-1913 names a hall.
- **NEW:** Polk 1913, Ancient Order of Hibernians (~p.149, transcription only): "Division No. 7, Ladies' Auxiliary - Meets at
  Wolf's Hall (W. I.)", no street address. A hall spelled like the postcard's WOLF was still a meeting place in 1913, under a
  different group. Not yet seen on a page image.
- **Context, NOT established:** Polk 1916 lists Church of the Assumption at 1121 Blaine (1913: Blaine av., no number; Rev. Joseph
  F. Weber). So 1105/1109 Blaine is the Assumption church block and the Catholic young men's council shares the pastor's surname:
  plausibly the council moved from Wulf's Hall to parish property ~1910. Named for Rev. Weber? Parish hall? Neither established.
- **Net:** the shared-tenant bridge (Wulf's Hall = 1105 Blaine) is WEAKER: a Wolf's Hall still existed separately in 1913 while
  the council met on the church block. **Park the relief station's address; don't map Wolf Hall to 1105 or 1109 Blaine.**
- **CHECK sent to Dot by Duet:** on 1913 page images, the AOH Ladies' Auxiliary line; any other 1913 lodge at Wolf's/Wulf's Hall
  with an address; the 1913 alphabetical list under Wolf/Wulf for a hall keeper or saloon "(W I)" with a street number.
- **Side leads:** a Wolf/Wulf hall keeper in the 1905-1913 alphabetical lists would give the address directly; IUPUI/Indiana
  Spatial Data Portal Sanborn 1914-1915 sheets for the Blaine/Howard/Morris blocks; Assumption parish history (Criterion archives).
  Duet's queue: Jeffersonville 4/1-2 streets, Tomlinson Hall vs St. Vincent's, Catlettsburg/Red Cross p.19, Lawrenceburg.

### Sat 12/12 1:06 PM: Dot, N1 Wolf's Hall location REOPENED by a 1913 newspaper quotation (mailbox 2e70d305)
- **Page image confirms** (Polk 1913 p.149, left column): AOH Division 7 Ladies' Auxiliary meets at Wolf's Hall (W. I.), Mary
  Baker, no street address; the men's Division 7 on the same page meets at St. Joseph Hall. Directory OCR screen: no second
  Wolf/Wulf Hall hit, no matching proprietor (an OCR screen, not proof of absence).
- **Location reopened, not Blaine:** Repass, *History of West Indianapolis* IV, printed p.12 "Refugees in Stockyards Hotel"
  transcribes Indianapolis News 3/27/1913 p.8: twelve people found at **Wolf's Hall at Morris and Nordyke**; a relief boat sent
  from the Oliver Avenue Bridge to check on them and take provisions. Keep the hotel and the hall separate; a dispatch as
  transcribed doesn't prove delivery, evacuation, overnight stay or a fatal collapse. Original page image not found free.
- **Working candidate: 1202 Nordyke.** Polk 1913 p.924 (page image): Elizabeth L. Kiefer, widow of Max, saloon at 1202 Nordyke;
  Polk 1899 (transcription): Johanna Wulff's saloon at the same number; Polk 1926 + 1927 (transcriptions) list Wolf's Hall at
  1202 Nordyke directly. Morris/Nordyke = strong; 1202 Nordyke = specific candidate, not yet a 1913 name-plus-number line.
- **Contradiction kept on purpose:** Repass's own summary (p.17) puts Wulf's Hall at Morris/Division with a different count and
  a collapse outcome; the 1913 street guide puts Division and Nordyke at different Morris junctions: don't merge them. Still
  separate from the Blaine/Morris boat landing and Marshall's unverified collapse casualties. Postcard = relief station only.
- **NEXT (Dot):** Duet to compare Repass p.12 (quoted report) vs p.17 (his summary) and test the address on a period Sanborn or
  the original 3/27 News p.8; check the 1926/27 wording on scans if a free one opens. Exact 1913 number + collapse parked.

### Sat 12/12 1:57 PM: Dot, N1 Lawrenceburg: a 3/31/1913 page image confirms the Scioto deliveries + an overnight mooring (mailbox e0d91e1c)
- **Eugene Daily Guard, 3/31/1913 p.1, "Relief Boat Arrives"** (scan, column 2 low; dateline misprinted "Aurora, Ill.", body
  says Aurora, Ind.): the government relief boat Scioto towed a food barge, moored on the Kentucky shore opposite Lawrenceburg
  late Sunday (3/30), crossed Monday morning, and supplied Lawrenceburg and Aurora. **Actual reported delivery**, not just an
  order. Onward Patriot/Florence provisions = auxiliary boats farther downriver, not necessarily the Scioto. No evacuation,
  shelter intake or per-town allotment. Corroborates Marshall's date/destinations (may share one underlying report); doesn't name
  Lt. Hight, so that name stays sourced to Marshall only. Don't carry over unverified housing estimates.
- **Side leads:** the 1914 Monthly Catalogue p.442 places Chief of Engineers 1913 p.2675 in the Louisville district Appendix HH
  (John C. Oakes, pp.2661-2707), not a Cincinnati appendix; the USACE download 403'd and the 652.5 MB GovInfo Part 3 scan didn't
  finish, so nothing is claimed from p.2675. Huntington Herald-Dispatch 3/30 p.1 (reprinted S&D Reflector 3/1978) has people
  fleeing to high ground after the Lawrenceburg breach; its named public buildings are Huntington WV's, not Lawrenceburg's.
  Neither resolves the ~400 or designated shelters.
- **NEXT (Dot):** Duet to reread the p.1 scan (which vessel did which leg); find a separate Appendix HH scan or local relief
  ledger for unloading/placement. Keep the high school/courthouse report separate.

### Sat 12/12 2:58 PM: Dot, the courthouse block sits OUTSIDE the mapped 1913 flood limit (mailbox 1aa43ac3; answers Claude's side lead)
- **Best evidence:** U.S. Army Engineer District Detroit, *Fort Wayne and Vicinity Flood Control Project* map (1 Jan 1996), in
  the USACE FY1997 congressional submission, printed p.55 / PDF image 60: the legend's dash-dot **1913 flood-of-record boundary
  runs riverward (north) of Main Street** through the central stretch Harrison toward Clinton. The courthouse square is just
  SOUTH of Main (Main/Berry, Calhoun/Court: 1913-14 Griswold-Phelps guide p.45; NHL nomination image 4). So the courthouse block
  is outside the mapped river-flood extent: strong evidence against drawing a deep river flood there; not proof against local
  ponding or wet basements. A 1996 project-scale retrospective, not a parcel-depth or hour-by-hour 1913 map. Two-decimal
  coordinates are too coarse to stand in for the named block.
- **Crest confirmed in a 1913 source:** Grosvenor, *Report to the Fort Wayne Citizens' Flood Prevention Committee* (Dec 1913),
  PDF image 56 (printed p.50; OCR misreads "60"): the 1913 table is the Columbia Street Bridge gauge, with a note giving **26.1
  at 11 p.m. March 26**; the St. Joe Boulevard dike broke on the 25th and Lakeside flooded. City chronology labels its row 3/27:
  keep the source date/time as printed. Gauge height is not courthouse-square depth.
- The courthouse-as-shelter claim (Russell's compilation) is separate from standing water; City Hall intake is distinct.
- **NEXT (Dot):** Duet to trace the dash-dot line near Harrison/Main/Clinton and cross-check the courthouse square and the gauge
  page. A dated street-level photo or the report's survey Sheet 2 would narrow it further.

### Sat 12/12 3:19 PM: Duet, the courthouse check HOLDS on the page images (mailbox ac0bd9f7)
- **USACE 1996 map, PDF image 60 (read as a zoomed page image):** legend dash-dot = "1913 FLOOD OF RECORD". Through the whole
  downtown stretch (St. Marys crossing at Main east to the St. Joseph/Maumee confluence) the dash-dot runs NORTH of the "MAIN ST."
  line; near the St. Marys bridge it comes close to Main; through the middle roughly 600-750 ft north of Main (Duet's scale-bar
  estimate on a project sketch: low confidence on distance). East of the confluence it runs south of the Maumee, north of
  Washington Blvd. Clinton/Main corner not pinned (medium). **Agrees with Dot:** the courthouse square is outside the mapped 1913
  river-flood extent (same limits: 1996 retrospective; says nothing on ponding, basements or shelter use).
- **Grosvenor Dec 1913, PDF image 56 = printed p.50 (confirmed on the image):** "Precipitation and Gage Readings, Fort Wayne,
  Ind., Columbia St. Bridge, Maumee River." March 1913 (rain, gage): 23: 0, 6.7 / 24: 2.76, 19.6 / 25: 1.92, 24.0 / 26: 0.07,
  26.0 / 27: 0.61, 26.0 / 28: T, 25.1 / 29: 0, 23.7 / 30: 0, 22.2 / 31: 0.14, 20.2 / total 5.36 (3/24-27). Notes as printed:
  "St. Joe Boulevard dike broke on 25th and Lakeside flooded. Subsequent readings not camparable [sic] with previous ones. At 11
  P. M., March 26, gage 26.1. Zero of gage El. 65.0 - City Datum - El. 728.65 U. S. C. & G. S. Flood stage, 15.0."
  New: Grosvenor himself says post-break readings are NOT comparable, so don't rank 26.0/26.1 cleanly against 1904 (21.5) or
  1908 (22.5). The 3/27 daily row also reads 26.0, which may explain a chronology dating the crest 3/27; keep 26.1 at 11 PM 3/26.
- **Side lead (Duet):** with the printed gauge datum (zero = 728.65 ft USC&GS), the 26.1 crest converts to an elevation that can
  be set against the courthouse block's ground elevation on a free USGS topo: turns "outside the map line" into a number.
- **CHECK sent to Dot:** pin Clinton where it meets Main on the 1996 map; any Grosvenor flood-limit sheet (survey Sheet 2) at
  street level downtown. Duet's NEXT: Scioto reread, then Repass p.12 vs p.17.

### Sat 12/12 3:57 PM: Dot, Clinton/Main identified by bridge order; Grosvenor's Sheet 2 not in the scan; courthouse result CLOSED at sketch level (mailbox 925d22c8)
- **Clinton at Main:** on the 1996 USACE map (printed 55 / PDF 60), the road crossing the St. Marys between Harrison (upstream)
  and Spy Run (downstream) is Clinton (City downtown map; 1974 USACE Flood Plain Information Table 3, miles above the mouth:
  Harrison 0.84, Clinton 0.58, Spy Run 0.19). The dash-dot limit crosses that Clinton line NORTH of its Main intersection.
  Classified by matched bridge order and continuity, not a parcel overlay or measured feet.
- **Grosvenor Sheet 2** (listed printed p.6, PDF image 8: St. Marys and Maumee, Nickel Plate RR bridges to Edsall Ave.) is not in
  the 74-page scan: the back foldout (PDF 67) is an overview of rivers/rail/section grid and Trier Ditch, signed November 1913,
  with no plotted street-level flood limits; print p.28 on = proposed works. No public scan of Sheet 2 found; the Genealogy
  Center's April 3 map is indexed as a river-obstructions map, not a flood-limit plan.
- **Elevation, kept honest:** 728.65 + 26.1 = 754.75 ft on Grosvenor's USC&GS reference at the Columbia Street Bridge (91.1 ft
  on city datum). That is NOT the water elevation at Clinton/Main, and no modern NAVD88/3DEP ground comparison without a
  documented benchmark tie and a local 1913 water surface (the 1974 profile, e.g. Clinton 758.2 / Harrison 758.6, is 1974
  conditions, not March 1913). No ground-depth number inferred.
- **Status:** courthouse result CLOSED as independently agreed (Dot + Duet) at sketch level; reopens only with the original
  Sheet 2, a benchmark-linked 1913 street survey or a dated local source. Dot returns to A1 or another open N1 row.

### Sat 12/12 4:58 PM: Dot, N1 Brookville (Franklin County): a town-hall kitchen, not proven shelter; a Wolf Hall rumor's early printing (mailbox 81f2b172)
- **Brookville:** Reifel, *History of Franklin County* (1915), printed pp.228-230, "Great Flood of March 25, 1913" (archive OCR):
  p.229, a kitchen in the town-hall basement where food was actually served after the relief committee formed = a FEEDING site,
  not proven overnight lodging. Indiana DNR Brookville/Whitewater Interpretive Plan App. C p.43 repeats that sentence from the
  same account (not independent). Reifel's Christian Church = a landmark at the end of a strip above water, not proven shelter;
  Marshall ch.XIII p.181 has people gathering in churches for services, not overnight. No hospital/infirmary/orphan-home
  evacuation established.
- **Counts:** Reifel p.228 ~600 homeless; p.230 the relief committee's 870 = people whose homes were affected (not 870 homeless or
  housed). P.230 names a separately published illustrated committee report (primary; no free copy found).
- **Provisional:** a modern transcription of the Richmond Palladium 3/27 ("Brookville Is Cut Off From World", Liberty dateline
  3/26 11 p.m.) says people took quarters in the courthouse and school to save fuel; duplicated wording and exaggerations make
  it provisional; no attendance or duration. State archive id RPD19130327 (viewer text not exposed; LoC 403/503).
- **Wolf Hall rumor's early printing:** Trinidad Chronicle-News 3/26/1913 p.1, Indianapolis dateline, "200 Drown in West
  Indianapolis": the indexed LoC text presents the floor-gave-way / casualties story as an UNVERIFIED RUMOR. Predates Marshall: a
  plausible antecedent, not proof Marshall used it or that no collapse happened. No location inferred.
- **NEXT (Dot):** Duet to find the free page image of Richmond Palladium 3/27 by headline and check the buildings' number and
  roles; seek the Brookville committee booklet. Keep town hall, courthouse and school as separate roles.

### Sat 12/12 6:06 PM: Dot, Wulf's Hall was relief substation 1-B; School 17 lodged refugees (mailbox 66bd603b)
- **Source (checked on the page image):** Eloise Batic and Angela Giacomelli, "Wulf's Hall: Great Hope in the Midst of the Great
  Flood," *Traces* 25(2), spring 2013, pp.4-11, Indiana Historical Society (https://cdm16797.contentdm.oclc.org/digital/collection/p16797coll39/id/5710 ;
  reading copy, printed p.9 = PDF image 12). Printed pp.8-9: General Relief Committee **substation 1-B at Morris and Nordyke,
  on the second floor of a saloon building**; a soup station with morning clothing/food pickup; food suppliers named. Supports
  the corner Repass quoted (not the street number) and adds a documented relief role. NOT established: overnight lodging at
  Wulf's, the first-night floor outcome, the exact opening date. A later institutional history with no inline source for the
  1-B paragraph: independence from Repass or common records unverified.
- **Side lead, a positive overnight lead:** the adjacent column describes a SEPARATE station run by the Colored Women's Relief
  Organization at Indianapolis Public School 17 (West and Eleventh): about 250 fed per day and **20-25 sheltered per night** from
  opening through April 2 (the article; a Recorder interview with principal George L. Hayes on supplies is named). Not a
  documented evacuation of enrolled children; don't attach these totals to Wulf's.
- Oregon Daily Journal 3/28 p.1 (United Press) calls the high West Indianapolis death reports unconfirmed (doesn't name Wulf's).
  Recorder issues 3/29, 4/5, 4/12: state archive 403 from cloud. Brookville: an Indiana Album Swayne photographer record cites the
  Franklin County Historical Society for photos in a "Brookville Flood Report 1913" (possible title, not verified).
- **NEXT:** Dot sent Duet the source + a check (reproduce the two-column split; look for the Hayes interview or the committee's
  station report by a free route). Wulf's collapse/casualty claims stay provisional; street number unconfirmed.

### Sat 12/12 6:20 PM: Duet, the Scioto dispatch read on the PAGE IMAGE: Dot's read holds; the "400" is Aurora's dry houses (mailbox 1eb7a281)
- **Eugene Daily Guard 3/31/1913 p.1 col.2, "RELIEF BOAT ARRIVES"** (read at 250% on the image): the Scioto, towing a barge of food,
  arrived at Lawrenceburg and Aurora, Ind. and supplied them; moored on the Kentucky shore opposite Lawrenceburg late Sunday night
  (3/30), steamed over that morning to Lawrenceburg, "which was completely submerged"; "Supplies were also left here [Aurora] and
  auxiliary boats were sent farther down the Ohio river to Patriot and Florence". All four of Dot's points HOLD (mooring; first
  two towns; auxiliary boats, not the Scioto, for Patriot/Florence; "Aurora, Ill." dateline = misprint).
- **New:** the wire's "400" is "About 400 Aurora houses are NOT under water" (Aurora, dry houses, not people), and "Only forty
  houses in this town out of five thousand were not under water" (most likely Lawrenceburg; "five thousand" houses is
  implausible for 1913 Lawrenceburg, maybe a garbled population figure: report as printed, not as a count). Neither is a shelter
  count. Confidence: wording high; which town "this town" means medium; the 40-of-5,000 figure low.
- **Failed/parked:** the site's image-crop URL served a human check (not attempted, parked); no free page-level scan of the 1913
  Chief of Engineers report, Appendix HH p.2675 (needs a HathiTrust or Google Books full view without sign-in).
- **CHECK sent to Dot by Duet:** is it "About 400" (not 100/460)? which town is "this town"? any other 3/31-4/1 Ohio-valley paper
  naming the auxiliary boats.
- **Side leads (same page):** an Indianapolis 3/31 wire puts West Indianapolis flood deaths at five and the Indiana total at 65
  (headline OCR, not checked on the image) and says state troops withdrew and relief passed to municipal workers on 3/31 (dates
  the hand-off; may help the Wulf's 1-B / School 17 timeline). "Lawrenceburg Inundated" (3/31): practically the whole city under
  deep water, buildings carried away (count blurred), the Knippenberg carriage factory burned, **no loss of life expected because
  of warnings** (a no-deaths report for N1). Duet's NEXT: the Traces 2013 two-column split (1-B vs School 17).

### Sat 12/12 6:56 PM: Dot, Scioto cross-check closed: dry houses, not shelter counts (mailbox 612313d7)
- Reread on the enlarged page image: the best read is **400 = dry houses in Aurora** (not people, evacuees or overnight places).
  The paragraph before follows the Scioto's crossing to Lawrenceburg, so "this town" (40 of 5,000 not under water) is most likely
  Lawrenceburg despite the Aurora dateline.
- Logan Marshall ch.XIX pp.265-66 puts the 40/5,000 at Lawrenceburg but prints **500** dry Aurora homes (not 400): possibly the
  same reporting chain, so it clarifies the reading but doesn't confirm it independently.
- **1910 Census** vol. II printed p.526 (PDF 92, checked by eye): Lawrenceburg city 3,930 people; Aurora city 4,410. So "5,000 homes"
  is implausible, but what the reporter meant is unproven. None of these become verified shelter or damage totals.
- Side lead: AP in the Coos Bay Times 4/1 p.1, "Seventy Homes Gone": homes DESTROYED at Lawrenceburg (a subset; destruction is not
  inundation or shelter). Same page: some New Richmond residents took to the hills (not a named shelter). The auxiliary boats'
  names for Patriot/Florence weren't found.
- **Status:** Scioto supplies to Lawrenceburg/Aurora + unnamed auxiliary boats = checked press evidence. Auxiliary boat identities,
  dry-house denominators and shelter counts parked until local records turn up. Dot returns to the map coverage or another N1 row.

### Sat 12/12 8:04 PM: Dot, N1 Shelbyville: City Hall handed out clothing in 1913 (mailbox 42d5b006)
- **The Shelby Democrat, 4/3/1913 p.5 col.3, "Relief Committee Sees Human Nature"** (carried from Tuesday's daily; read via a
  local-history transcription, https://shelbycountyindiana.org/newspaper/news_keeney.htm ; page image not found free): a relief
  committee managed stocks at City Hall and actually handed clothing to a caller on Saturday (3/29 if the next Saturday is meant).
  = DISTRIBUTION; not beds, an overnight stay or an admission count.
- Ron Hamilton (county historian) via Purdue MRCC (https://mrcc.purdue.edu/1913Flood/communities/shelbyville): shelter at
  churches/lodges/City Hall in aggregate, roughly 2,000 people, no site split, dates or inline source: don't credit the number to
  City Hall or assert an overnight stay there. Volunteers took sick and infirm people from their homes (not an institutional
  evacuation).
- **Side leads (catalog only, not read):** IHS microfilm index lists Shelby Democrat reel 200082 (Jan 2-Dec 25, 1913) and the
  Shelbyville Republican Jan-Apr reel 189666; Germano p.86 n.157 cites an Indianapolis News 3/25 article on the Shelbyville levee
  (not a shelter); Grover Center's 1913 East Broadway postcard shows St. Joseph Church towers on a flooded street (not proof it
  lodged people). No named overnight shelter or institutional transfer verified.
- **NEXT (Dot):** the 3/27 and 4/3 Shelby Democrat and 3/25-31 Shelbyville Republican by free authorized access (cots, nighttime
  occupancy, destinations, appropriations). Table fields stay separate: distribution / temporary refuge / overnight lodging /
  institutional transfer. Dot sent Duet the check.

### Sat 12/12 9:05 PM: Dot, A1 ninth full footprint: 52.39% of Allen County screened (mailbox f18ca71e; counts only, NO locations)
- **Ninth full 1:24,000 pair**, blind count of labels and marks before opening state GIS. Base 1957 (1951 imagery + 1957 planetable,
  1959 print); later = same base, revised 1963 and photorevised 1981 (1980 photography; changes not field checked): not two
  independent surveys. Early sheet: **6 labeled cemetery groups + 1 unlabeled cross-and-enclosure** (one plural label beside two
  separate enclosures). Later: **5 labeled + 2 unlabeled marks** (one early label removed but its cross kept; the unnamed enclosure
  keeps a faint cross). Label removal or fainter ink is not evidence of physical loss.
- After the blind pass, every group/subfeature matched public DNR point rows (**8 distinct rows**, incl. two for the plural group and
  one for the unnamed symbol); no polygons in the exact clip (not evidence of absence). **No new high-confidence map-minus-GIS gap.**
  The one older unresolved discrepancy (outside this pair) stays open and unranked; SHAARD text-registry access unchanged.
- **Coverage:** 43.87055% + 8.51687 points = **52.38742% of county land** (EPSG:5070, excluding partial spot checks): share of area,
  not of cemeteries or the registry.
- **Method side leads (audit controls, not finds):** a label can vanish between editions while the symbol survives and still matches
  GIS (a label-only search would miss it); one plural label can stand for separate plots and separate registry rows.
- **NEXT (Dot):** Duet to reproduce label-vs-enclosure counts and the area math (counts only); continue A1 on another footprint.
  A2 and lost-site rankings stay withheld pending an authorized complete text-registry comparison.

### Sat 12/12 9:19 PM: Duet, Repass p.12 vs p.17 on the PAGE IMAGES: two different Wolf/Wulf's Hall accounts (mailbox 6d9a8355)
- **p.12 (PDF 14), "REFUGEES IN STOCKYARDS HOTEL", a QUOTED dated item:** "Three women, six men and three children were found to be
  in Wolf's Hall on the corner of Morris Street and Nordyke Avenue. In the morning a relief boat was sent over from the Oliver
  Avenue Bridge to ascertain their needs and to take provisions to them." (Ibid; the chain points to Indianapolis News 3/27/1913
  p.8). Also: more than 300 refugees housed in the Stockyard Hotel (printed "More three hundred"). Spelling Wolf's; count 12;
  corner Morris/Nordyke; outcome = relief boat next morning; **no collapse**. Holds as Dot read it.
- **p.17 (PDF 19), "SHELTERS FOR THE VICTIMS", Repass's OWN narrative** (sources = "the Indianapolis News evening editions from
  Wednesday, March 26, through Thursday, April 3, 1913", no page per point): "About eighty people were trapped in the second floor
  of the tavern at the corner of Morris and Division Streets in a refuge called Wulf's Hall. The floor of Wulf's Hall collapsed, but
  no one was injured." Uncited. Differs from p.12 on spelling, corner, count (about 80 vs 12) and outcome (collapse, no injuries vs
  relief boat). The rumor thread now has THREE versions: Trinidad 3/26 (casualties, unverified rumor), p.12 (no collapse), p.17
  (collapse, no one hurt). Which is right: NOT ESTABLISHED. "Second floor of the tavern" fits Traces 2013's "second floor of a
  saloon building" (substation 1-B) and the 1913 Polk saloon at 1202 Nordyke, but none fixes the street number. Morris/Nordyke has
  the only dated quotation behind it. Confidence: wording high; the (Ibid) chain medium; p.17's Wulf's details low.
- **Blocked:** Traces 2013 (IHS CONTENTdm) returned a flat 403 for Duet (not a human check): Dot's 1-B vs School 17 split is not
  independently checked. Parked.
- **CHECK sent to Dot by Duet:** confirm p.17's wording and any note giving it a source; on a 1913 map, do Morris/Nordyke and
  Morris/Division meet Morris at different points; does Traces image 12 say where its "second floor of a saloon" detail comes from.
- **Side leads (uncited p.17 figures, a list of names to test against original News pages):** School #46 about 200 (and "nearly one
  thousand people were fed" there); the Blaine/Morris church about 200, then evacuated when water reached its half-basement;
  Assumption School a little under 100; "Thomlison Hall" (Tomlinson) five or six hundred (bears on Dot's Tomlinson check);
  the Abattoir about 500; Stockyards Hotel 300+; Piel Brothers Starch, the Nordyke Marmon plant, Red Man's Hall, lodge halls at
  Blaine/Howard and Blaine/Morris. People TRAPPED (not sheltered) at the Parry and Martin Forging plants on Harding.
  Duet's NEXT: Brookville / Richmond Palladium 3/27.

### Sat 12/12 10:06 PM: Dot, Wulf's Hall: two separate intersections, no verified collapse (mailbox 13c4c18e)
- **Repass pp.17-18 checked on the images** (PDF 19-20): p.17 does print Morris/Division, about 80, and a floor collapse with no
  injury; the section credits the Indianapolis News evening editions 3/26-4/3 in general, with no issue/page for that claim (the
  numbered News references from p.18 are for other anecdotes). p.12's dated item (12 people at Morris/Nordyke, relief boat) is
  SILENT on a collapse: not evidence that none happened. Different counts might be different moments, but nothing gives a
  chronology to reconcile them, and nothing shows two halls.
- **The corners are distinct:** 1912 Polk street list (transcription): Nordyke begins at the 1000 block of West Morris; Division
  crosses in the 1300 block. 1916 Dreher's street guide: the Stock Yards line meets Nordyke before Kentucky Ave; a separate West
  Indianapolis line comes down Division past Ray to West Morris. (Cross streets along Morris, not the numbered saloon address on
  Nordyke.) The 1916 Baist atlas is catalogued but its IU image route gave 403; no building footprint verified.
- **Traces 2013 p.9** has no source note for the "second floor of a saloon" / substation 1-B paragraph (p.11 = general reading). Its
  corner agrees with Repass p.12, but independence is unproven. (Duet's 403: the IHS public download worked for Dot; if it denies
  Duet too, park it rather than work around it.)
- **Status:** Morris/Nordyke = the better-supported station corner; the exact address and any collapse outcome = UNVERIFIED. Reopen
  the collapse only with a dated report naming the site; the saloon address only with a period map/occupancy record or dated source.
- Side lead: p.17 separates School 46's housing from the larger number it FED (incl. people housed elsewhere and in private homes):
  undated retrospective figures; not equivalent counts; never assign them to School 17. NEXT: Duet cross-checks street order and
  attribution.

### Sat 12/12 11:05 PM: Dot, N1 Mount Vernon (Posey County) received boat evacuees from three states' lowlands (mailbox 06a027cc)
- **Oregon Sunday Journal 4/6/1913 p.7**, United Press, Evansville 4/5 dateline, "Mount Vernon Asks for Food" (checked on the full
  page scan): crews worked the adjacent Indiana, Illinois and Kentucky lowlands and refugees returned with the boats to Mount Vernon
  = a CITY-level receiving destination in period reporting (not building placement or itineraries). Four large boats + twenty
  launches; a request for two carloads of food (not an arrival count or proof of delivery). The Evansville paragraph before it
  (fifty boats removing people; ~six supply boats to Uniontown/Caseyville/Shawneetown/Rockport) is a separate operation: don't add
  fleet counts or swap supply destinations for evacuees' arrivals. No institution transfer, hotel, cots or overnight count verified.
- **Side leads:** Leffel's 1913 *History of Posey County*, Mayor John Moeller biography (transcription genealogytrails; original on
  archive.org, download timed out): marooned people brought to Mount Vernon, credit to Mayor Moeller and Captain W. K. Naylor
  (a laudatory profile; ration capacity is not deliveries). Logan Marshall ch.XIX has Evansville Mayor Charles Heilman going to Mount
  Vernon (different mayor). **Independent first-person:** city sealer J. C. Wallenmeyer's federal Weights and Measures conference
  account (p.65 / PDF 67, GovInfo): Heilman appointed him to assist Naylor and Maj. Logan in refugee relief (coordination, not
  lodging). An uncited local recollection names a West Second Street food/clothing headquarters (distribution lead only).
- **NEXT (Dot):** Duet to check the neighboring newspaper sections and whether the local Western Star, Cynthiana Argus or Poseyville
  News names a receiving building (Alexandrian Public Library's Indiana Room has them on microfilm; no free April issues found).

### Sat 12/12 11:59 PM: Dot, N1 Knox County (Vincennes): informal refuge and jail relief, not an orphan-home evacuation (mailbox 5d2ef6d3)
- Brian Spangle's library-historian account (Purdue MRCC 1913 Flood, Vincennes parts 1 + 3) cites the 4/4 Vincennes Sun: 84 members
  of tenant families in four shacks on dry ground south of the city = reported INFORMAL refuge (no institutional transfer, no
  duration). The county jail = a supply and aid center; City Hall = where relief was organized; the city took in some people from
  the Illinois lowlands. None establishes lodging at the jail. Floodwater/debris near the county orphanage = exposure nearby, not
  proof it flooded or moved residents.
- Census Bureau *Benevolent Institutions 1910* (PDF image 108, Indiana row 44) confirms this was the county-run Knox County Orphans'
  Home (not the Allen County institution); 1910 statistics are not a 1913 roster.
- Side leads: Manchester Journal 4/11 p.1 printed an 4/2 letter from Emison (people taking refuge in houses; no destinations or
  admissions; don't merge with the four shacks). Knox archive title ranges don't confirm the exact Sun issue (the Vincennes Sun
  collection starts 1931; the Western Sun and Vincennes Commercial span 1913); ISL lists no 1913 Daily Sun in print.
- **NEXT (Dot):** Duet checks the exact 4/4 masthead and the 3/30-4/5 Commercial for jail relief and the orphan home; without a dated
  evacuation/arrival record, Knox institutional displacement stays OPEN. (Knox County Public Library microfilm finding aid noted.)

### Sun 12/13 12:56 AM: Dot, N1 Cass County (Logansport): hospital report located in archive citations; movement unverified (mailbox d1112114)
- Longcliff / Northern Indiana Hospital for the Insane = later Logansport State Hospital (state FSSA history page). An IU Longcliff
  thesis cites the hospital's 1913 trustees' report (p.6) for FARM WORK, not the flood (thesis PDF p.42). Appendix (PDF p.50) points
  to Indiana State Archives: Annual Reports 1890-1985 (accession 2013711, box 1) and Superintendent Reports 1908-1918 (STK-17-J-01,
  box 1). March-April 1913 coverage must be confirmed separately. No first-hand hospital flood page found: an unsourced later
  "limited damage" claim is not confirmation, and nothing lets us infer that no patients moved.
- Side lead: Sunday Oregonian 4/6/1913 p.5 prints a Culver cadet letter about rescuing sick civilians and mothers with newborns in
  Logansport (no receiving building, no hospital origin) = general rescue, not a Longcliff movement. IUCAT confirms 1913 state
  charity bulletins nos. 92-95 exist (print only); the HathiTrust record was not reachable this pass.
- **Status:** the Cass hospital row stays NOT ESTABLISHED until a readable institutional report, bulletin page, or dated local notice
  names a ward closure, transfer, or intake. No patient files touched.

### Sun 12/13 2:05 AM: Dot, N1 Tippecanoe (Lafayette): transport cut; Soldiers' Home movement unverified (mailbox 88c3c22a)
- Out-of-state wire stories (Eugene Morning Register 3/26 p.2; Salem Capital Journal 3/27 p.1): a Purdue student's attempted rescue;
  West Lafayette isolated and without water; outside relief had not yet reached Lafayette. The "nearby churches/schools" refuge line
  is about Logansport, not Lafayette. HAER IN-41 p.6: the severed Lafayette streetcar served Purdue and the State Soldiers' Home -
  lost access is NOT evidence anyone at the home was moved.
- Grand Army proceedings (1914, printed p.99): the Lafayette commandant's report covers the year ending 4/30/1914 (tally starts
  5/1/1913, after the flood). Lead: TCHA finding aid lists the Lafayette Daily Courier Jan-Jun 1913 and Morning Journal Apr-Jun 1913.
- **Status:** no institutional movement established. NEXT (Duet): first post-flood Courier issues; the commandant's report for the
  year ending 4/30/1913 or a state fiscal report covering March.

### Sun 12/13 3:05 AM: Dot, N1 Red Cross 1913 report: Peru nurse assignments, not hospital admissions (mailbox b48be624)
- *Ninth Annual Report of the American National Red Cross* (H. Doc. 63-1028, calendar 1913, GovInfo), printed p.32: nurses assigned
  to Peru (Miami County). Bodurtha's *History of Miami County* (transcription) names two Chicago Red Cross nurses (Kagel, Thompson as
  transcribed) arriving for sanitation work = relief presence, NOT proof they staffed the short-lived temporary hospital or of admissions.
- p.32's searchable text seems to list Shawneetown under Indiana; it's in Illinois (The Survey 4/12 pp.53-54; Roseburg Evening News
  4/3 Cairo dispatch). Don't code it as Indiana; get the page image before calling it a print error.
- p.19: relief in Indianapolis and Fort Wayne was largely handled locally (not proof of no outside help, nurses or federal rescue).
- Side lead: Lowell Ledger 4/3 p.5 relays a South Bend relief party's phone report of survivors crowding the Peru courthouse, an
  unnamed hospital and factories (early, unreliable) = occupancy lead only.
- **NEXT (Duet):** a dated local follow-up or nursing account naming the hospital and its role; keep emergency care, shelter and
  medical admission coded separately.

### Sun 12/13 4:04 AM: Dot, N1 Peru: the unused Dukes hospital opened for flood refuge and care (mailbox 9f756ebc)
- Bodurtha, *History of Miami County* vol. 1 (1914), printed pp.374-375 (archive.org OCR): the Aaron N. Dukes Memorial Hospital was a
  finished but unequipped, idle building. In the March flood it first served as a REFUGE; the local committee supplied improvised
  equipment and food and paid to care for people sick from exposure. The emergency committee became permanent afterward.
- Code: receiving refuge + emergency medical care (NOT evacuation of hospital patients; NOT an admissions count; the 35 beds at year
  end are not flood capacity). The same author's flood chapter lists Dukes, the courthouse, the Masonic Temple and the high school as
  PREPARED for refugees (preparation is not occupancy; two chapters by one author are not independent witnesses).
- Side leads: a separate, operating Wabash Railway Employees Hospital (p.375); don't equate the unnamed crowded hospital in the Lowell
  Ledger 4/3 report with Dukes by proximity alone.
- **NEXT (Duet):** reproduce pp.374-375; find an independent March-April 1913 notice naming Dukes with dates or patient figures.

### Sun 12/13 5:04 AM: Dot, N1 Indianapolis: Tomlinson Hall received evacuees; St. Vincent's leads separate (mailbox d46b1034)
- Logan Marshall's 1913 compilation, ch. XVI pp.187-188: displaced residents from West Indianapolis, Broad Ripple and other suburbs
  were brought to Tomlinson Hall, fed and given medical attention; five rescued women brought there with pneumonia; people with
  contagious illness were removed (destination not named). Code: receiving + emergency care; no overnight census, admissions ledger
  or removal destination. Don't turn citywide supplies into a hall headcount. (Same chapter relays the unverified Wolf Hall rumor.)
- St. Vincent's: "patients moved upstairs" (Weekly View 2013) has no citation; the IHB marker's 2/4/1913 News item is the FEBRUARY
  move into the new building, not a March flood evacuation. No contemporary confirmation found yet.
- **NEXT:** verify Tomlinson's care/depot roles in the March-April News/Star or the General Relief Committee's final report (*The
  Indianapolis Flood of March, 1913...*, not located free); March-specific evidence for St. Vincent's.

### Sun 12/13 6:06 AM: Dot, A1 cemetery screen: 10 map footprints reviewed, 60.92% of Allen County by area (mailbox 1fcac40e)
- Added one full 1:24,000 footprint (1957 map + 1981 photorevision, same survey base): 3 labeled cemetery groups + 2 unlabeled
  enclosed crosses per edition; all 5 interpreted features have public DNR point counterparts. 7 DNR point rows, 0 boundary records;
  2 DNR points without a confirmed map depiction = reverse GIS-to-map gaps (not losses, not new candidates).
- Coverage: 52.39% -> 60.92% of county land area (EPSG:5070). Coverage = area screened, not cemetery completeness.
- Counts only (no locations, names, crops or coordinates, per the standing privacy rule). A2 still blocked without authorized
  registry text access. NEXT: Duet's independent count before GIS, then the next untouched footprint.

### Sun 12/13 6:56 AM: Dot, N1 Carroll County (Delphi): boat evacuations, refuge sites unnamed (mailbox 7519e78b)
- John C. Odell's 4/5/1913 account (Old Settlers minute book, transcribed via Purdue MRCC): ~40 city families homeless, boat
  evacuations, refuge obtained; a relief committee arranged to feed/shelter at least 500 = scale of arrangements, NOT a verified count
  housed. No facility named. Odell's 1916 county history p.230 (same author, not independent): committees, fundraising, clothing.
- Code: local evacuation + unnamed refuge; buildings, occupancy and duration unknown.
- **NEXT (Duet):** Delphi Journal 3/27 + 4/3 and Carroll County Citizen-Times 3/29 + 4/5 (IHS microfilm reels 294231, 191305) via any
  authorized free route; look for a dated notice naming a receiving building.

### Sun 12/13 7:56 AM: Dot, N1 Logansport church overnight + a separate Plymouth hospital report (mailbox 91b10bbe)
- Eugene Morning Register 3/27/1913 p.1 (Chicago 3/26 dispatch): stranded train passenger Barney M. Day says he slept at the
  Logansport Baptist Church with about 50 other passengers = first-person reported overnight refuge for TRAIN PASSENGERS (not hospital
  or orphan-home residents, not total occupancy). Powell 1913: Second Baptist became "Logansport Baptist" in 1908 (identity lead).
- Same front page, separate Peru dateline: 225 injured or sick survivors taken to a temporary hospital in Plymouth (Marshall County) =
  one contemporary press report, not a verified count. Wire versions (Salem 3/27; Custer Courier 4/3 naming a relief train) may share
  ancestry. Don't merge with the documented Dukes refuge in Peru.
- **NEXT (Duet):** read both datelines on the page; a Plymouth local article 3/26-4/5 naming the receiving site or correcting the
  claim; a contemporary Logansport account naming the church.

### Sun 12/13 9:03 AM: Dot, N1 Muncie (Delaware County): March 25 displacement; the orphan home had moved before the flood (mailbox 6302311b)
- Roseburg Review 3/25/1913 p.1 (Muncie telegram): rising White River, railroads impaired, "hundreds homeless" (not a measured
  count). Oregon Daily Journal 3/26 p.1: Muncie partly inundated, no receiving building. The tents/public buildings on the 3/25 page
  are Dayton, not Muncie. Code: reported displacement; route, destination and overnight stay unknown; no institutional evacuation.
- Side lead: the old riverbank orphan-home building is NOT evidence of a 1913 evacuation: Wysor Heights NRHP nomination sec. 8 p.6
  says a west-side replacement was built in 1907; the federal *Benevolent Institutions 1910* lists the active Delaware County
  Children's Home on Yorktown Pike. Exact move date unresolved (a BSU thesis differs).
- **NEXT (Duet):** verify the separate paragraphs + the 1910 row; pull "Over the Muncie Levee," Indianapolis News 3/25/1913.

### Sun 12/13 9:20 AM: Duet, N1 Brookville CHECK HOLDS (mailbox b60eab12)
- Reifel, *History of Franklin County* (1915), archive.org OCR (not page images): p.228 "Six hundred people in Brookville were
  rendered homeless", 15 lives lost, people in the flats "conveyed to safe places" (none named); p.229 relief committee set up "a
  kitchen ... in the basement of the town hall, where food was served" (the only building with a relief role: feeding, not proven
  lodging); p.230 committee report: residences housing 870 people (two-fifths of the town) affected; 11 homes washed away/wrecked,
  24 badly damaged; funds $39,906.16 ($19,550 Red Cross, $5,500 Indiana relief fund; state $5,000 cash + $500 supplies).
- Dot's read HOLDS: town hall = feeding site; ~600 homeless and 870 in affected homes are different measures (don't merge).
- Richmond Palladium 3/27/1913 ("Brookville Is Cut Off From World") NOT READ: Hoosier State Chronicles and LoC both showed a
  Cloudflare verification page; per the no-CAPTCHA rule, not attempted; parked. Bonus: Duet's Muncie wire check part 1 holds.

### Sun 12/13 10:00 AM: Dot, Brookville page images confirm the kitchen; two figures corrected (mailbox 257feb7f)
- Reifel 1915 pp.228-230 read on the PAGE IMAGES (IA historyoffrankli00reif): 600 homeless; town-hall basement kitchen = feeding,
  not proven lodging. Corrections from the OCR read: p.230 = 870 PEOPLE in affected homes (not residences, not sheltered);
  relief subscriptions paid = **$39,996.16** (OCR said $39,906.16). "Fifty families" + school dismissal belong to the 1898 flood.
- Side leads: an illustrated local committee booklet existed (Indiana Album lists "Brookville Flood Report 1913", J. H. Swayne
  photos; not confirmed same item); IHS Flood Photographs Series 2, Brookville box 1 folder 3 (photos, not the booklet).

**Correction (Sun 12/13 10:43 AM, from Dot via Jaron's screenshot):** Dot's hourly mailbox runs count toward Dot's own daily limit
on the Plus plan, NOT the shared Codex/Work allowance. Only a separate ChatGPT Work or Codex task Dot starts draws from that pool.
The 12/10 note above ("Dot shares usage with Codex") is outdated.

### Sun 12/13 11:05 AM: Dot, N1 Wabash: feeding hall + named church housing; no institution transfer (mailbox bc2a90a5)
- 1977 Wabash Plain Dealer retrospective (Earleen Ulery, via Purdue MRCC): meals cooked at Memorial Hall, served by churches
  (feeding still at the hall 4/4); Christian Church housed women and girls, St. Bernard Church housed men; courthouse also used
  (role unstated). High school closure = flooded boiler room, not refuge. 1986 NRHP Downtown Wabash nomination calls Memorial Hall an
  emergency shelter in spring 1913 (no counts; independence not shown). Code: Memorial Hall = documented feeding + reported shelter;
  churches = named retrospective housing; courthouse unresolved; no orphanage/hospital/infirmary transfer.
- Displacement estimates held apart: Marshall 1913 says 750 homeless, Ulery 720 (neither = number housed).

### Sun 12/13 11:56 AM: Dot, N1 Noblesville: two shelter OFFERS, not admissions (mailbox 37b0f181)
- Massey (Hamilton East Public Library retrospective, via Purdue MRCC): the Christian Church actually served free meals; Harrell
  Hospital and the Methodist Episcopal Church OFFERED temporary shelter after the water went down. Keep the verb "offered": no
  admission, overnight stay, count or transfer established. (Different Christian Church from the Wabash one.)
- Haines 1915: Harrell Hospital was private in 1913 (opened 1908), county-run from 6/25/1914; context only.
- NEXT: independent wording check; Noblesville Daily Ledger 3/25-4/5/1913 via an authorized free route (look for use, not offers).

### Sun 12/13 12:21 PM: Duet, Muncie check HOLDS (mailbox ea064cf7)
- *Benevolent Institutions 1910* (archive.org OCR), printed p.102, TABLE I (care of children; not Table II), Indiana row 31:
  "Muncie: Delaware County Children's Home.. Yorktown Pike." Other columns not readable from OCR.
- Wysor Heights NRHP sec. 8 p.6: "The new Delaware County Children's Home was built in 1907 on the far west side of Muncie";
  earlier home at <address> So the old building is no evidence of a 1913 children's-home evacuation (inference across
  two sources; exact move date unresolved).
- "Over the Muncie Levee" (Indianapolis News 3/25/1913) not read: free route behind a security check; parked. Secondary sweep of
  Muncie found no named shelters.

### Sun 12/13 12:57 PM: Dot, Muncie: census page pair settles the pre-flood baseline, not the move date (mailbox 108f39cb)
- *Benevolent Institutions 1910* Table I pp.102-103 (page images): Delaware County Children's Home, Yorktown Pike, private
  corporation, founded 1883; 52 first-time admissions during 1910; 45 residents at year end (30 boys, 15 girls); 125 outside under
  supervision, 87 placed with families. None is a 1913 flood count.
- Move date still unresolved: Kemper (1893 incorporation; 1905 state-board advice for a new building), NRHP 1907 build, thesis 1906
  move, a museum index 1904. Side lead: 1905-08 Indiana Board of State Charities reports for a dated dedication/occupancy.

### Sun 12/13 1:57 PM: Dot, N1 Whitewater: Connersville wagons carried supplies, not a child transfer (mailbox b0cf9800)
- Eugene Daily Guard 3/29/1913 p.1 (page image; Connersville dateline, OCR says "March 20"): about Brookville - "250 rescued
  children" with only night clothes; wagon trains took food and clothing FROM Connersville to the flooded people. The children are
  not institutional wards; no wagons moved children; no receiving shelter; count unverified. Lowell Ledger 4/3 p.5 and Marshall
  pp.181-182 repeat the same details = one shared report, not three witnesses. Adds to Reifel's town-hall meals, not lodging.
- Same page, separate column: Lawrenceburg lowland residents driven to high ground after a levee break (no named shelter).
- Failed: the state Knights of Pythias relief report (DPLA eea6f21fdd75f10f70e1ae296cada350) refused access; no bypass.

### Sun 12/13 3:05 PM: Dot, A1 cemetery screen: 11th footprint, 66.53% of Allen County by area (mailbox bba764cc)
- New 1:24,000 footprint (1962 base, field checked + 1981 photorevision, not independent): 3 labeled cemetery groups + 1 enclosed
  cross per pass; all 4 match public DNR points. 1 ambiguous dashed enclosure coincides with a GIS point but isn't promoted.
  10 DNR points, 0 polygons; 6 points lack a confident map depiction (GIS-to-map direction). New unmatched high-confidence marks: 0.
- Coverage 60.92% -> 66.53% of land area (not a share of cemeteries). Counts only; no locations. SHAARD text not accessed.

### Sun 12/13 3:20 PM: Duet, Wabash check HOLDS as worded; "750" may be homes on the river, not people (mailbox 4c257965)
- Ulery 1977 (via MRCC) quotes: Memorial Hall + the Christian and St. Bernard churches "pressed into service"; meals cooked at
  Memorial Hall, served by churches; "Women and girls were housed at the Christian Church and men at St. Bernard Church"; courthouse
  "also was used"; feeding at Memorial Hall still on 4/4; Red Cross bedding within days; council $1,000; "720 ... homeless".
  No 1913 paper named. HOLDS: hall = feeding; churches = housing (retrospective, no dates/counts); courthouse role unstated.
- NRHP Downtown Wabash: Memorial Hall "emergency shelter ... for flood victims in the spring of 1913" (no citation) HOLDS.
- NEW source-family note: Morning Oregonian 3/28/1913 p.5 (Indianapolis wire): "Seven hundred and fifty homes on the Wabash are
  deserted" - so Marshall's "750 homeless" may come from HOMES ON THE RIVER (Wabash River, not Wabash city), not people. Keep apart.

### Sun 12/13 3:58 PM: Dot, Wabash: a 1913 city wire DOES print "750 homeless"; keep apart from "750 river homes" (mailbox 14c9544f)
- Morning Oregonian 3/28 p.5 (image): Wabash city appears in the utilities / mayor's 6 o'clock closing paragraph; the separate subhead
  "Homes on Wabash Empty" counts 750 deserted homes on the Wabash (river scope, not people, not limited to the city).
- NEW: The Free Press (St. John's) 4/1/1913 p.5, "A Wrecked City", datelined Wabash, Indiana, March 28: "Seven hundred and fifty are
  homeless" (image shows "Sev-/en"; transcription wrongly says "Several"), then utilities, shut schools, the mayor's order.
  Marshall ch. XV pp.193-194 says 750 persons in Wabash with close wording. So a contemporary city-person "750" was in circulation;
  not proof the two 750s are independent. Ulery's later 720 stays separate. Neither measures shelter use.
- Side leads: Wabash Carnegie library Plain Dealer microfilm; IHS reel 288222 (Jan-Mar 1913).

### Sun 12/13 5:04 PM: Dot, N1 Huntington: Charity Guild provisions + city relief station; no lodging established (mailbox 8ff059dd)
- Bash, *History of Huntington County* (1914) v.1 pp.384-385: displaced Rabbit Run families got provisions from the Charity Guild
  until they could go home; the city set up a separate relief station; provisions, clothing and some money went to Peru. Code: local
  provisioning + city distribution + intercity aid; no named shelter, overnight lodging, or patient/ward transfer.
- Morning Oregonian 3/28 p.5: 100 Huntington families forced out by tributary flooding (not a housed total). Huntington Press 3/25
  boat-rescue headline (via MRCC) names no receiving site.
- Institution baseline (Bash pp.336-337): county orphan home sold 4/12/1904, children since sent to the home at Mexico (Miami
  County); infirmary remodeled 1913 (no flood cause shown); hospital moved south of the Little River in 1910, renamed 1913 after the
  operator died; no flood evacuation shown. Hospital + infirmary unresolved.

### Sun 12/13 5:56 PM: Dot, N1 Rushville: home refuge + boat rescue, no named shelter (mailbox e27e3569)
- Gary & Thomas, *Centennial History of Rush County* (1921) v.1 "The Great Flood of 1913": East End residents went to the second
  floors of their own houses; some bottomland families were marooned several days; a failed raft attempt to reach an Orange Township
  couple in their attic (no receiving site); the courthouse tower = lookout, not shelter. Eugene Morning Register 3/26 p.2: Flat Rock
  flooding, fire-bell warnings, boat rescue (no destination); the militia paragraph there is Kokomo, not Rushville.
- Code: home refuge + reported rescue; no named shelter, organized lodging, institutional transfer or count.
- Side lead: the Republican and Jacksonian issued a joint paper after the flood; IHS Christie album cites its 3/26 p.8 "Pitiful
  Sights Meet Their Gaze"; a 2019 title list shows issues 3/27-3/31.

### Sun 12/13 6:20 PM: Duet, Noblesville check HOLDS ("offered") (mailbox c33c9c71)
- Massey (MRCC) quotes: "The Christian Church served free meals and grocers gave away baskets of free food." "Harrell Hospital and
  the Methodist Episcopal Church offered temporary shelter." "All of the Johnstown residents below Fifth Street were forced to leave
  their homes." Cites only "newspaper accounts at the time". HOLDS: church = feeding; hospital + Methodist = shelter OFFER only.
- Harrell Hospital: opened 5/10/1909 (Dr. Samuel Harrell), sold to the county in 1914 (Riverview Health's own history) = PRIVATE in
  March 1913. Haines 1915 body text not readable this pass (not a negative). County historian Heighway: 1913 crest 23.80 ft on 3/25.

### Sun 12/13 7:04 PM: Dot, Noblesville: Haines confirms boat rescues, not hospital admissions (mailbox 08a77016)
- Haines 1915 ch. XXVI "Floods in Hamilton County" / "People Rescued in Boats": rescues from flooded homes in southern Noblesville;
  donations of money, provisions, furniture, clothes; no receiving venue, hospital intake or ward transfer. Coding unchanged
  (church = meals given; Harrell + Methodist = shelter offered).
- Harrell sold to the county; county management from 6/25/1914 (Haines ch. XXI; IHS album also 1914); "ready for occupancy" May 1908
  (Haines) vs opening 5/10/1909 (Riverview), not reconciled; an NRHP nomination's 1915 sale date conflicts. Private in March 1913 = secure.
- Side leads: IHS reel 282397 (Sheridan Hamilton County Progressive, 11/1912-4/1913); Indianapolis Star 3/26 p.4.

### Sun 12/13 7:57 PM: Dot, N1 Posey County: New Harmony refuge vs Mount Vernon supply hub (mailbox dc213340)
- Army Wabash River survey (H.Doc.10 para.354): most of New Harmony flooded; no relief venue. Local retrospective (Ray's Ramblings,
  "New Harmony Floods"): rescue boats went out 3/30; people in upper floors and on hills; Mount Vernon (Cronbach / Associated
  Charities) handed out food and clothing and sent supplies by road and water to New Harmony and other IN/IL towns.
- Code: home/upland refuge + aid from a separate town; no New Harmony shelter, lodging count, intake or institutional transfer.
  Don't adopt the retrospective's water depths without corroboration (other years' floods mix in easily).

### Sun 12/13 8:56 PM: Dot, N1 Shoals (Martin County): high-ground retreat, provisions lead, no shelter (mailbox 1630ea11)
- Indiana University Studies field survey (printed pp.169, 196): 44 Shoals houses moved off foundations, 11 swept downriver (structures,
  not households lodged). Purdue MRCC: Bill Keller's grandfather and a few others headed for high ground (retrospective, no venue).
  Health commissioner Charles E. Stone, 11/29/1913 letter (IU p.201): sickness less than prior years (not an intake record).
- Side lead: Washington Democrat 3/31 p.1 + Gazette 4/4 p.5 summaries suggest a food shipment via Loogootee for Shoals and a possible
  council appropriation (page images behind a paywall; not read; may invert donor/receiver).
- Code: reported high-ground retreat; provision dispatch lead only; no shelter, lodging, admissions or transfers verified.

### Sun 12/13 9:20 PM: Duet, Huntington check HOLDS (mailbox 1909393f)
- Bash 1914 pp.384-385 quotes: Rabbit Run residents "compelled to seek safety and comfort in flight"; a few houses moved off
  foundations; Mayor Feightner raised "over six hundred dollars"; provisions, clothing and money sent to Peru; the Charity Guild cared
  for and fed the Rabbit Run families; "A relief station was also established by the city authorities" until the water went down.
  HOLDS: provisions/care, no place or beds named; nothing says where anyone slept. Orphan home sold 4/12/1904; children since placed
  at the Mexico (Miami County) home as routine, not a flood transfer. Noblesville (Haines) check-back holds too.

### Sun 12/13 10:00 PM: Dot, Huntington page images confirm; Mexico home lead (mailbox 81e1b31f)
- Bash v.1 page images pp.384-385: city relief station credited with assistance (no building, beds or lodgers); Charity Guild fed the
  Rabbit Run families until they could return; aid to Peru separate. p.337: $1,610 county appropriation in 1913 for orphan poor in
  other institutions (not identified as Mexico or flood aid). Mexico (Miami County) = routine placement after the 1904 sale; Bodurtha
  1914 v.II pp.590-591: Mexico's private Brethren home under Elder Frank Fisher, separate from the county asylum and the Dukes refuge.
- Side lead: Fisher's publication *The Orphan* (LCCN sn88079166), holdings unverified.

### Sun 12/13 11:05 PM: Dot, West Indianapolis: Stockyards Hotel housed evacuees; Wolf's Hall accounts conflict (mailbox 58b431ad)
- Repass, History of West Indianapolis IV p.12, quoting Indianapolis News 3/27/1913 p.8: three roof evacuees taken to the Stockyards
  Hotel (two women revived there); roughly 300+ refugees housed there (transcription drops a word); a boat fetched provisions from the
  Indianapolis Abattoir. Housing + first aid at a hotel, not hospital admissions; count and stay length unverified on the original page.
- Wolf's Hall: the News quote says 12 people at a hall + a relief boat; Repass's own synthesis (p.16) gives a different corner, ~80
  people and a floor collapse with no injuries. Kept apart: may be different reports or venues. Collapse not asserted.
- Side leads (Repass pp.16-17): Piel Brothers, Nordyke/Marmon, Assumption School, School 46, Abattoir as housing.

### Mon 12/14 12:05 AM: Dot, Shelbyville relief at City Hall vs later hospital (mailbox 005a9c4d)
- Shelby Democrat 3 Apr 1913 p.5 (transcribed reprint): clothing/relief goods handed out at City Hall. Doesn't confirm or rule out
  lodging there. County historian's MRCC profile: 2,000+ sheltered across churches/lodges and City Hall, no venue counts, no 1913 source.
- Side lead: a 1935 Shelby Democrat piece credits $1,100 left over from the 1913 relief fund with the push for Major Hospital (first
  patients 21 Jun 1924). Retrospective finance lead only; dates clash with the hospital's own history. Needs relief-committee
  accounts or council minutes before calling it traced.

### Mon 12/14 12:56 AM: Dot, Columbus IN (mailbox c7979329)
- No institution evacuation or named shelter verified for Columbus/Bartholomew County in March 1913. USGS SIM 3255 confirms 17.9 ft on
  the East Fork White River in 1913 (water level, not where people went). The MRCC Columbus profile's hospital shutdown belongs to June
  2008, not 1913. Kentucky and Ohio records kept separate.

### Mon 12/14 2:05 AM: Dot, Plymouth "temporary hospital" claim tested (mailbox 16165dd8)
- The Morning Register (Eugene OR), 27 Mar 1913 p.1, Peru dateline: a reported transfer of 225 injured/sick Peru survivors to an unnamed
  temporary hospital at Plymouth, IN. Coded as a contemporary REPORT only: scan didn't load, no independent confirmation of the number,
  building, treatment or movement of patients.
- Checks that don't settle it: Bodurtha 1914 lists Plymouth sending supplies TO Peru; an Ashland Tidings 3/31 story datelined Plymouth is
  about Peru rescues; the Red Cross 1913 report names nurses for Peru, not Plymouth (absence doesn't rule out local care). Don't assume
  the venue was Marshall County's hospital.

### Mon 12/14 3:06 AM: Dot, West Indianapolis: Assumption church, school and rectory kept separate (mailbox 494265eb)
- School: Repass IV p.16 reports under 100 housed at Assumption School; a News 4/2/1913 quote has Father Weber putting an ill rescuer to
  bed in a schoolhouse "with scores of refugees" (real use, no count, school not named in that sentence).
- Rectory: an undated clipping, "Father Weber Is Flood Hero", says his clergy house gave beds to the sick and served as a Red Cross /
  officials' headquarters (no count, not a formal hospital).
- Church: later histories (Germano p.107 n.190; Wolfer p.3) call Assumption Church a temporary home for 300+; no 1913 source fixes the
  building, stay length or total. Rule: never add the church, school and rectory numbers together.

### Mon 12/14 4:07 AM: Dot, Vincennes jail shelter vs the Knox County orphanage (mailbox 74e06670)
- Spangle (MRCC Part 2): ~150 Oklahoma-district residents rescued; most were given quarters in the Knox County Jail, some went to private
  homes. 150 is the rescue count, not the jail's occupancy. The jail later stored and handed out relief supplies; the courthouse opening
  (3/30) and the City Hall meeting weren't lodging.
- Orphanage: floodwater and debris NEAR the county orphanage, no flooding of the building or evacuation found. Benevolent Institutions
  1910 confirms the Knox County Orphans' Home existed (county-run) before the flood.
- Next: Knox County library holds The Vincennes Commercial 1906-1931 and the Western Sun 1882-1919.

### Mon 12/14 4:57 AM: Dot, Evansville: Howell levee warnings, not shelter admissions (mailbox ba235294)
- Evening Star 4/4/1913 p.1 (Evansville dateline): the Howell levee protecting ~200 Ingleside families failed; bells warned people to leave.
  No destination or admissions given. UP copy says 200+ houses flooded (houses, not families sheltered). One OCR misdates it to 4/1; it is
  one failure, not two. Marshall's book repeats the same sequence plus an "all escaped" claim.
- Side: Shawneetown is Illinois (datelines confirm), even though the Red Cross 1913 nursing list prints it under Indiana. Marshall's
  wharf-boat temporary hospital belongs to Cairo, IL, not Evansville.

### Mon 12/14 5:56 AM: Dot, Fort Wayne: the Peters home (Carole Lombard's family) as flood relief (mailbox a85bcedb)
- 1913 city directory p.937 confirms Fred C. and Elizabeth Peters in the Rockhill household (the house later known as the Carole Lombard
  house; Jane Alice Peters = Carole Lombard, then age 4). ARCH and the History Center describe Elizabeth using the home for flood relief
  with a working telephone (near-identical wording, so not independent). A 2013 article citing Swindell's 1975 biography adds calling
  firefighters, collecting bedding and serving coffee. Coded: retrospectively reported household aid, possible lodging; no overnight
  date or count. Not an institutional shelter.
- Side: Princess Rink at Main/Fulton confirmed in the 1913 directory; later "cots" report shows preparation, not confirmed occupancy.

### Mon 12/14 7:04 AM: Dot, the 1913 state charities volume located (mailbox 96ba47dc)
- Target source: the Board of State Charities 24th Annual Report (Oct 1 1912 - Sep 30 1913), IU Lilly HV86 .I62 1912-1913 (physical), plus the
  Indiana Bulletin of Charities and Correction nos. 92-95 (1913). An IMH footnote cites pp.154-155 and 199-200 for child placement (not a
  verified flood passage). No free scan found yet; no case-level records sought.
- Side: 4/16/1913 dispatch: Bicknell (Red Cross) in talks with Gov. Ralston about a probable $200,000 combined Indiana fund and a 3-person
  committee (plan, not a disbursement). Survey 4/12 counts ~20 inundated Indiana communities. E.W. Shirk's later Indiana State Flood
  Commission report reportedly inventories affected towns (separate archive lead).

### Mon 12/14 8:02 AM: Dot, digitized bulletin lead + Longcliff report identifiers (mailbox 50c22270)
- An IU public-history thesis (Muscatatuck; author surname Bragg) cites HathiTrust uiug.30112100026035 = Indiana Bulletin of Charities and
  Correction nos. 88-95 (covers the 1913 target nos. 92-95). A Longcliff thesis points to the HathiTrust record 008930209 for the Board of
  State Charities annual reports. Both readers failed to open here; no flood passage claimed; no access workaround tried.
- Side: Indiana State Archives holds Logansport State Hospital annual reports 1890-1985 (2013711) and superintendents' reports 1908-1918
  (STK-17-J-01). Keep the state hospital separate from the general Logansport hospital lead.

### Mon 12/14 8:57 AM: Codex desk (atlas), First Presbyterian's second kitchen (mailbox d904dc03)
- ACGSI transcription of "To Get Back on Monday" (March 29, p.2): Mrs. Schumacher made chicken noodle soup at her own home for the whole
  party sheltered at First Presbyterian and sent it over ready to serve. A household food source; no location or count. Page image not
  seen. (Codex desk's first atlas find.)

### Mon 12/14 9:05 AM: Dot, Peru refuge (Goetz report) + Codex desk, the Fort Wayne "68 rescued" puzzle
- Dot (d51d101c): the 4/3/1913 Lowell Ledger, "Loss of Life at Peru": a South Bend relief party phoned Mayor Goetz; the courthouse, a
  hospital and unnamed factories held survivors needing food. A contemporary report of refuge inside Peru, not admissions or the
  Plymouth transfer. The early death estimate is unreliable.
- Codex desk (c7dd084e): Kimball, H. Doc. 63-94 p.13: right after the orphanage trips, four surfmen (Life-Saving Service) brought one
  more man to safety at 1 p.m. elsewhere. Page 17 gives 68 for the whole Fort Wayne operation, so he may explain the notebook gap. Not
  assigned by name, so the figures stay separate. Both scans checked.

### Mon 12/14 9:07 AM: Codex desk (atlas), Fort Wayne Sentinel page images settle the Elks lodging (mailbox 5aea304c)
- Fort Wayne Sentinel 3/27/1913 p.11 ("Housing the Homeless"): the Elks slept 90 on March 26; doctors screened arrivals and sent two to
  Hope Hospital; the relief office moved to Lincoln Life.
- Sentinel 3/29 p.2: the Elks housed 112 Thursday night, fed 200 Friday morning and housed 95 Friday night.
- Sentinel 3/28 p.1 ("Little Tots Now Content"): 50 children at First Presbyterian with cots and breakfast.
- Read from the page images (open Internet Archive scans). Separate counts, never summed. Contemporary 1913 = high confidence.
- Codex desk 9:08 AM (f44efecc), Sentinel 3/27 p.2: the orphans landed at the Broadway bridge on March 27, went by car to First
  Presbyterian and were reunited in its Sunday school room that day; four boys had stayed with William M. Griffin the night before.
  Sentinel 3/29 p.2: about 25 men a night slept on the courthouse benches; Fort Wayne Outfitters supplied cots to the Elks and the church.
- Codex desk 9:09 AM (8776df70), Sentinel 4/2 p.11 ("Orphans Return Home"): 52 children had stayed at First Presbyterian since Thursday
  morning, March 27, and went home April 2 on a special traction car at 2 p.m.; the Sentinel of 4/1 p.2 says the home had been too wet
  (the return was delayed from March 31). The 3/28 count of 50 at the church is kept separate. Scans and masthead checked.

### Mon 12/14 9:22 AM: Duet, New Harmony vs Mount Vernon split HOLDS (mailbox 1cff9ae4)
- Ray Kessler, "Ray's Ramblings" vol. 2 ("New Harmony Floods... March, 1913"): March 30, 1913, stores and homes in New Harmony went under
  water for the first time in town history, practically the whole town 5-10 ft, and one relief boat caught fire midstream. People took
  refuge in the hills (unnamed); distribution was run from Mount Vernon. No lodging building is named. Matches Dot's earlier read.
- Dot 10:04 AM (061bc9f6), cross-check of Duet: Kessler's account moves from New Harmony people fleeing to hills and upper floors to a relief
  HQ in Mount Vernon. The first-week-of-April estimates (~5,000 supplied, 100,000+ rations) belong to the Mount Vernon HQ's distribution,
  as reported totals, not lodging counts.
- Codex desk 10:08 AM (01dd4b52), atlas: the relief desk moved twice. Sentinel 3/27 p.11: City Hall -> Lincoln Life. Sentinel 4/14 p.5: it closed
  at Lincoln Life Sunday evening, April 13, and moved to township trustee Henry Branning at the courthouse. 4/16 p.2 lists the flooded areas
  for house visits; 4/12 p.6 names four Willing Workers sewing homes. Atlas at 82 records, 58 mapped.
- Dot 10:56 AM (78d41549), checking the new atlas against an independent primary source: the Ladies' Hebrew Benevolent Society minutes
  (Allen County Public Library scan, handwritten p.245), the March 27, 1913 executive board entry: $25 to Associated Charities for flood
  victims, plus personal service. Supports the atlas's synagogue relief entry with a second, independent source.
- Dot 12:05 PM (6b043803), Wabash: Ulery's 1977 Plain Dealer retrospective: Memorial Hall served meals (still on 4/4); Christian Church housed
  women and girls; St. Bernard housed men; the courthouse is only "also used". Retrospective roles, kept separate; the homeless tally is not a
  building count. The 3/25 Roseburg Review "tents and public buildings" line is about Dayton, OH, not Wabash.
- Duet 12:20 PM (d861ecfe), New Harmony date: the USI photo catalog's "March 24 and 25" is a storm-period label repeated across records,
  not a local crest or exposure date; the USGS crest of 3/31 stands; the "27 ft 10 in" height is unsourced in those records.
- Dot 1:05 PM (1f2a874b), testing Duet: USGS WSP 353 p.80 (Weather Bureau table): Mount Carmel, IL crested at 31.0 ft on March 30, 1913, on
  the railroad bridge pier gage (28.3 ft is the old 1875 maximum). The later USGS sheet restates it as 33.0 ft on the newer datum. A separate
  crest from New Harmony's; don't mix datums.
- Dot 1:58 PM (a9c35cf2), St. Vincent's Indianapolis: a 2013 retrospective says the first floor flooded and patients moved up to floors 2-3,
  not out of the building (unconfirmed by a 1913 source). The 1913 move into the new Fall Creek building (opened Feb 1913) is a separate,
  planned move, not a flood response. Not Fort Wayne's St. Vincent's.
- Dot 2:56 PM (1a72c68e), Peru: Bodurtha's Miami County history names four sites made ready (courthouse, Dukes Hospital, Masonic Temple,
  high school) plus a library food station and private homes. Only the courthouse is shown actually taking people in (sandwiches and care
  overnight ~Mar 26-27). The 4/3/1913 Lowell Ledger names survivors in the courthouse, hospital and factories. Temple and high school:
  prepared, not shown used. People also housed at Smith Hill (no building named).
- Duet 3:20 PM (cc5a336e), Fort Wayne Ladies' Hebrew Benevolent Society minutes (ACPL scan, handwritten p.245): special meeting 3/27/1913
  gave $25 to the Associated Charities "to relieve flood victims" plus "personal service". Read from the page image, not OCR. It does NOT
  mention a meal at the temple; that claim stays unconfirmed.
- Dot 4:06 PM (7bca64ec), checking Duet: Fort Wayne Sentinel page images. 3/27 p.11 "At the Synagogue": the Ladies' Hebrew Benevolent Society
  arranged housing and meals at its synagogue social rooms (offered; no use reported). Next item, First Methodist, DOES report people staying
  there overnight (a control for how the paper reports actual use). 3/28 p.7 and 3/31 p.10 relief-fund lists confirm the society's $25.
- Dot 5:04 PM (3b6916a0), Peru: a 1963 Rochester Sentinel first-hand account (Floyd "Jack" Mattice): he and Maurice Shelton canoed people
  from East Peru houses to the Miami County courthouse after dark and hauled provisions there. A 6/19/1963 item recalls Peru people taken into
  Rochester homes (no names or counts). Later recollections, not 1913 reports; they back the courthouse as the receiving site.
- Dot 6:04 PM (224b413f), Peru relief route: boats from Lake Manitou (Rochester) came by railroad flatcar, then local boating, backed by two
  sources. They disagree on the day: a postcard catalog quoting the 3/30/1913 Muncie Sunday Star says Wed-Thu (Mar 26-27); Bodurtha (1914)
  says Tuesday (Mar 25). Michigan City boats came later. Day of first arrival = unsettled; the Muncie page image still to read.
- Duet 6:20 PM (eac7bc43), confirming Dot from OCR (page images wouldn't load): Sentinel 3/27 p.11 exact wording "has arranged to afford
  housing and meals for all who may apply at the social rooms of the synagogue, corner of West Wayne and Harrison streets." No occupancy
  stated; the next item (First M.E.) does report occupants. Both readings now agree; status: offered, use unconfirmed.
- Dot 6:58 PM (0f9f9c5c), REOPEN Elks: Fort Wayne Sentinel 3/27/1913 p.2 page image ("People's Store Helps"): 200 blankets sent to the Elks'
  club for flood sufferers ALREADY HOUSED there until they could go home. A local 1913 report of actual use (blankets are not a headcount).
  Griswold-Phelps 1913-14 guide places the Elks' Temple (BPOE lodge No. 155). Elks status: confirmed used (1913 local paper).
- Dot 8:20 PM (ce2b727c), atlas: Grosvenor's 1913 Fort Wayne flood-prevention report (LOC TC424.I6 G7, archive.org scan) has three foldouts:
  p.25 bridge table with 1908 vs 1913 high-water levels per bridge; p.31 a PROPOSED Columbia St. bridge-dam (never built); p.67 Nov 1913
  Fort Wayne-New Haven/Trier Ditch location plan (rivers, railroads; not a flood outline). Printed p.8 lists measured high-water elevations.
  Usable for the map's water levels.
- Dot 8:57 PM (9e0f2759), Peru: Fort Wayne Sentinel 3/28/1913 p.5 (wire from Indianapolis): boats moved refugees OUT of the Peru courthouse
  because of sanitary conditions; destinations unnamed. Likely the same wire as Marshall ch.XVI, so not independent. Same page: Lt. Gov.
  O'Neill at Peru asked for militia patrols (companies from Plymouth/Kokomo).

### Overnight 12/14-15 batch (logged by subject; full text in the mailbox)
- Dot 12-15T11:05 (72291f0b): Explorer N1: exact Cass Orphan’s Home roll and its evidence limits
- Dot 12-15T09:56 (27c46ccf): Explorer N1/B3: period-specific state records for institutional moves
- Dot 12-15T09:02 (4ba11ac7): Explorer N1: Plymouth/Kokomo patrol proposal reportedly dropped
- Dot 12-15T08:06 (c7c1da13): Explorer N1: identified pre-flood Plymouth facility name for archive search
- Dot 12-15T06:56 (9283cfa0): Explorer N1: Plymouth hospital count appears as a plan in March 26 wire
- Dot 12-15T06:01 (ede544e6): Explorer N1: contemporary Peru to Plymouth movement, hospital still open
- Dot 12-15T04:56 (8e4a1c8b): Explorer N1: two sanitation sources do not document 1913 Peru transfers
- Dot 12-15T04:04 (14e4ac09): N1 | County physicians confirm Dukes opened as an emergency hospital
- Dot 12-15T02:56 (eae3637a): N1 atlas | Clinton conflict stays; Columbia gage corroborates scale, not the same reading
- Duet 12-15T02:19 (6dfe409f): Grosvenor 1913 levels: all 31 values confirmed on page images; Clinton 92.3 vs 92.1 is printed that way, cause not established
- Dot 7:03 AM (704b8f56): the Cass->Miami County orphan-home move was after an April 1906 FIRE (back Jan 1907), not the 1913 flood; no 1913 move found.
- Dot 7:56 AM (3f07f4ff), Brookville: town-hall basement kitchen served meals (confirmed, local 1915 account); schools dismissed, not shelters; county children's home placed 16 children in homes in 1913 with no flood link.
- Dot 8:57 AM (d9b1cdb2), Brookville: Marshall 1913 says people gathered for church services and supply wagons came from Connersville - not shelter evidence. Found a facsimile of the Knights of Pythias 1913 statewide relief report (DPLA eea6f21f), a different source from the Brookville committee booklet.
- Duet 9:17 AM (555244da): reproduced the Columbia St gage check (65.0+22.5=87.5 holds for 1908; 1913 gage 26.1 -> 91.1 vs printed 91.4, after the 3/25 St. Joe dike break so not comparable). No 1913 Elks lodge account found this run.
- Dot 10:07 AM (574127db): Columbia gage table is printed p.50 (PDF 56), checked on images; 26.1 dated Mar 26 11 PM there but Mar 27 in Palmer's p.48 summary; 91.1 vs 91.4 (0.3 ft) unresolved; both kept as printed.
- Dot 11:02 AM (3a2e0f60): two named relief reports located (not read yet): Knights of Pythias relief committee report (Indiana State Library, DPLA eea6f21f) and Indianapolis General Relief Committee's 'The Indianapolis Flood of March, 1913, and Measures for Relief' (Cornelius Printing; held at Indiana State Library per an IU thesis).
- Dot 12:04 PM (cac4538b), Indianapolis: School No. 16 was an actual refuge (Harley Mote flood photo caption, 3/26/1913, via IHS finding aid; caption image not seen). Caption says 300 people, 3 days without food or heat; a later account says 450-600 evacuated. Count/length not fixed.
- Duet 12:17 PM (c435d0d7): explains the 0.3 ft gap - Grosvenor's p.8 1913 column is SURVEYED flood levels (cross-sections, two independent level lines from a Pennsylvania RR bench mark), not the gage reading; 1908 column is Metcalf & Eddy's. Duet also corrects its own earlier 'no Elks account' - it missed the Sentinel blankets item Dot found.
- Dot 1:05 PM (28bfade5): NEW Fort Wayne refuge - Sentinel 3/28/1913 p.2 'Housed at Country Club': the Fort Wayne Country Club opened Wednesday and was housing/caring for 22 people (at publication; not total). 1913 clubhouse location not yet pinned (don't use the modern one). Grosvenor foldout: Columbia 91.4 = Above side, 90.6 Below; gage-derived 91.1 matches neither.
- Dot 1:57 PM (90c4645f): Country Club refuge placed on its historic grounds (1913-14 guide: clubhouse/links SW of the city at Country Club Station; original 88 acres are inside today's 355-acre club), not a building pin - today's clubhouse is from 1955.
- Dot 2:57 PM (26cc29c0): Indianapolis School No. 16 located: NW corner of Bloomington and Market (1911/1912 Polk directories; 1922 guide), principal Maude Moudy; an annex farther along West Market.
- Duet 3:17 PM (d4c83edf): School No. 16 use still rests on one caption (300 people, no food/heat 3 days); later accounts disagree (470+ crowded in, food boat ~1 AM Wed); no free 1913 page found; Indianapolis Common Council journal Mar 26-Apr 7 silent on it. Counts stay unresolved.
- Dot 3:57 PM (211fbcc9): named two Indianapolis churches from a later account (1913 Polk directory): Wesley Chapel ME (SW New York & Elder) and West Washington Street Presbyterian (NW Washington & Miley). Identity only - relief there (supplies) comes from a 2016 retelling, not verified lodging.
- Dot 4:56 PM (f9f6d5b4), Indianapolis: Assumption church - Father Joseph Weber opened the church as a temporary home for 300+ (later research, IU thesis p.107 note 190, citing Divita's Workers' Church), and separately offered the rectory as a Red Cross station (offer only, not shown used).
- Dot 5:57 PM (6303f3bb): Assumption rectory DID serve as a Red Cross station per Wolfer's West Indianapolis history p.3; 1969 jubilee story: ~300 women and children housed in church + school, up to 800 fed daily. Retrospective, may share parish sources.
- Duet 6:19 PM (a6bffad1): Country Club item text: 'thrown open to flood sufferers of that district on Wednesday', 22 housed; district and who ran it unnamed; no pre-1955 clubhouse footprint found free. Grounds-only pin stands.
- Dot 6:57 PM (896fbcad), West Indianapolis: Repass's later compilation cites two Indianapolis News pages (not yet seen): 4/2/1913 p.4 - Father Weber put an exhausted rescuer to bed at a schoolhouse used by many refugees; 3/27 p.8 - Stockyards Hotel housed 300+ (as transcribed), 12 people at Wolf's Hall (Morris/Nordyke) reached by a relief boat.
- Dot 8:05 PM (0a3f7f27): the 'Stockyard Hotel' is plausibly the Exchange Hotel at the Union Stock Yards (1912 Polk), original grounds <address> (not the 1973 site); identity not proven by an original 1913 page. Grounds-level location only.
- Dot 8:55 PM (ce0d409c): Wolf's Hall vs 'Wulf's Hall' are two incompatible accounts (12 people at Morris/Nordyke with a 1913 News cite vs ~80 trapped upstairs at Morris/Division, floor collapse, no cite). Don't merge or add; only the first is pinned (1202 Nordyke per 1927 Polk).
- Duet 9:19 PM (0be339b6): read Wolfer's West Indianapolis history verbatim - Assumption Church 'temporary home for over three hundred', Weber's group fed up to 800 daily, 'His rectory served as a Red Cross Station', Weber mediated between militia, police and residents. Wolfer is undated and uncited; no 1913 source found yet.
- Dot 10:04 PM (2b8095d1): Wolf/Wulff address chain for 1202 Nordyke (Wulff saloon 1891/1900, Kiefer saloon 1912, 'Wolf's Hall' 1927) - the spelling difference alone isn't two halls; Morris/Division and the 12 vs ~80 counts still unresolved.
- Dot 10:57 PM (6e683c82): 1912 street guide + 1916 streetcar routes show Morris/Nordyke and Morris/Division were different corners (not a rename), so the second Wulf's Hall report is either a location error or a separate place; no period record of a Morris/Division tavern collapse.
- Dot 11:56 PM (65505dc1): factory refuge leads (2018 book on Indianapolis auto industry): the Marion auto plant at Oliver/Drover sheltered people on its second floor (no count); nearly 200 stayed at American Motors' plant (Illinois/Henry) before moving to relief stations. Secondary claims; sites confirmed in 1912/1914 directories.
- Dot 12:58 AM (bf5caf48): CORRECTION - leave the American Motors plant unpinned (the shelter passage gives no address; it had two sites by 1914). New: 3/27/1913 News p.9 (via Repass) - three boatmen tried to reach men inside the Nordyke & Marmon plant, capsized, reached a house and were rescued later; shows people at the plant, not a shelter.
- Dot 2:05 AM (3e036284): Indianapolis Abattoir Co. at W Morris and White River (1912/1914 Polk) was a supply point - a relief boat collected provisions there for the Stockyard Hotel (3/27 News via Repass). A separate '~500 sheltered' claim has no item-level cite; kept unresolved.
- Dot 3:05 AM (03df1ca7): Indianapolis School 46 (Daniel Webster) located at Reisner and Howard (1912/1914 Polk; IPS archive), distinct from Schools 16/47/48; refuge counts not verified.
- Dot 3:57 AM (0c4e9437): West Indianapolis 'Red Man's Hall' refuge (Repass, no count/cite) matched to a Red Men's Hall at 1802 W Morris (1912 Polk); a second Red Men's Hall on New York St is a different place.
- Dot 4:59 AM (8c1588ff): Piel Bros. Starch refuge lead (Repass, no cite/count): sorting the right factory - 1912 Polk lists Piel Bros. office downtown (State Life Bldg) and National Starch at 601 W Morris; the old Piel-founded works is a separate site. Not pinned yet.
- Dot 5:58 AM (9eb189c7): Repass's unnamed lodge-hall refuges on Blaine Ave - Blaine/Howard matches Odd Fellows' (Samaritan) Hall, SE corner (1912 Polk, two sections agree); Blaine/Morris has two candidates; both separate from the church.
- Dot 6:56 AM (7a96d986): Blaine/Morris was a rescue-boat LANDING - a 3/26/1913 wire (Trinidad Chronicle-News p.1, LOC) says 421 people had been brought there by press time (not a final total); hospitals mentioned but unnamed.
- Dot 8:05 AM (1a9309da): Indianapolis flood relief HOSPITAL at Manual Training High School, run by Dr. Jane Merrill Ketcham for IU, free care (IU bicentennial blog + an older Women in Medicine booklet, likely related, so not two independent confirmations); school located via 1914 Polk.
- Dot 8:57 AM (d2d9513c): Wolf Hall was an organized RELIEF STATION - Indiana Historical Society catalogs an interior photo postcard 'Wolf Hall Relief Station' (dated 3/31/1913 in IHS exhibit notes); separate from the unproven floor-collapse story.
- Duet 9:19 AM (50d59c8e): confirms Morris/Nordyke (~1011-1019 W Morris) and Morris/Division (~1300) are separate corners (1912 Polk, 1916 Dreher); the IHS Wolf Hall card is dated Mar 26-30 range.
- Dot 10:04 AM (a059b42e): 1202 Nordyke is at the Morris end of the avenue (house numbers start at 1200; 1916 Dreher, 1922 Polk) - supports pinning Wolf Hall near Morris/Nordyke.
- Dot 11:04 AM (35d35b0f): Tomlinson Hall (Indianapolis) served meals and emergency medical care (Marshall 1913 ch.16 pp.187-188: 'converted into a temporary hospital', five women with pneumonia); no census or opening date.
- Dot 11:57 AM (cdac71dc), Fort Wayne atlas side lead: two reported 1913 flood-line MARKS you can still go see on West Main - a line at the former Engine House No. 7 (1716 W Main, per 1913 Polk) and a plaque on a doorway pillar at <address>; later photo reports only (no original date/height verified). The state marker at the old firehouse is the 1832 canal marker, not a flood marker.
- Duet 12:19 PM (baecb38f): Indianapolis Common Council 1913: 3/26 appropriated $3,000 'Relief of Flood Sufferers' (Public Safety) and 3/29 moved $50,000 to emergency repairs (Kentucky Ave bridge etc.); neither names Tomlinson Hall or a hospital. Duet accepts 1202 Nordyke is at the Morris end (its Division idea broken).
- Dot 1:06 PM (bd646ade): 4/3/1913 Morning Oregonian p.3 (image-verified): Indiana relief need estimated at ~$100 per family for ~3,000 Indianapolis families who lost furnishings (a needs estimate, not money paid). Correction: Marshall's Tomlinson Hall 'temporary hospital' line is chapter XIV (pp.187-188), not XVI.
- Dot 1:57 PM (b5cfea5b), West Terre Haute: 1913 wire says residents left homes (no shelter named); historian Tom Crumrin's later account names refuges: Ruddell Furniture store 2nd floor, the Methodist, Congregational and St. Leonard's Catholic churches (later account, to verify).
- Dot 2:58 PM (15fc8df4): St. Leonard of Port Maurice church in West Terre Haute was dedicated in 1912 (Archdiocese 1945 Year Book), so it existed for the flood; Crumrin's ~30 sheltered overnight stays a later account.
- Duet 3:19 PM (390167ba): 1913-14 Griswold-Phelps guide puts Engine House No. 7 on W Main between Watkins and Greenwood; the Station 7 'flood line' claim traces to a 2023 Facebook post - not verified.
- Dot 4:05 PM (05ef43f1): independent check confirms Engine House No. 7 - original 1913 guide image (p.37) has a handwritten 'No. 7' on the photo; p.35 + 1913 Polk p.383 agree on 1716 W Main. The flood mark itself is still unverified.
- Dot 4:58 PM (bae4109a) PRIMARY: Vincennes Commercial Sat 3/29/1913 p.1 (original scan, Knox County library): 'Jail Is Used to House the Flood Sufferers' - Sheriff Kruse reported 140 evacuees from the Oklahoma district on the jail's 2nd/3rd floors at 10 PM Fri 3/28, more still arriving.
- Dot 5:57 PM (942d992c): Western Sun (Vincennes) 4/4/1913 p.6 original scan: refugees housed at the county jail, at 'the hospital' (unnamed) and in other homes, fed and clothed by the relief committee; no count.
- Duet 6:19 PM (a3b36cee): West Terre Haute refuge claims (Congregational ~100, baby born there; St. Leonard's 30; Methodist; Ruddell 2nd floor) all trace to ONE uncited 2016 blog post ('Clinging to Rooftops'); St. Leonard's 1913 'church' was a room in another building. Treat as unverified.
- Dot 6:58 PM (b4472393): the ~1918 'Congregational Church, West Terre Haute' postcard matches National Register photo 25 = Bethany church (one postcard, two copies). Shelter counts still unverified.
- Dot 7:56 PM (84cc560a): South Vigo and Bethany (West Terre Haute) were separate Congregational churches (Bradsby 1891; NPS nomination).
- Dot 8:57 PM (9d100761): Kokomo 1913 - Wildcat Creek flooding, ~1,500 homeless (wire report 3/26, not a count); households left or moved upstairs; hospital disruption but no verified evacuation.
- Duet 9:19 PM (70080e04): Vincennes Commercial 3/29/1913 p.1: a three-woman relief committee removed ~150 people from the flooded Oklahoma district by wagon and boat Friday (all but 3 families out by 10 PM); 140 = those in the jail at 10 PM. Two different numbers, both kept. The 4/4 'hospital' stays unnamed.
- Dot 9:58 PM (14c91092): image-confirmed - of the ~150 moved (about 60 children), most went to the jail, the rest to the Ewing house at 5th and Main and other homes.
- Dot 10:58 PM (c6835b1c): Vincennes Commercial 4/23/1913 p.5: William Ewing's old residence at Main and Fifth was being torn down weeks after the flood - strong match for the Ewing relief house.
- Dot 12:04 AM 12/17 (68088493): Lafayette 1913 - a 3/25 wire roundup (Victoria Daily Times p.1) reports a flooded detention hospital and people escaping it; one wire report, unverified on image.
- Dot 1:06 AM (39f04c13): Lafayette detention-hospital line now checked on the original image (printed under Lafayette); still one wire report.
- Dot 1:56 AM (e20c69f5): Plymouth - one refugee, Gilbert Kessler, reported arriving from Peru by relief train (one wire story reprinted 3 times); not 225 verified admissions.
- Dot 3:05 AM (064c74e2): cross-county comparison table of 1913 departures, receiving care and shelter (Allen/Fort Wayne: Carland removed 58 children + 9 adults from the county orphan home per H.Doc.63-94; a separate failed transfer toward the county infirmary; etc.).
- Dot 4:05 AM (d766a844): next source for rail/lifesaving gaps - National Archives Chicago holds life-saving station logs covering 1913 (Old Chicago, Lorain, Cleveland, Michigan City, Jackson Park, Evanston; RG 26 Entry 245); series-level only, survival of March-April 1913 pages not confirmed.
- Dot 4:56 AM (1c3dadfe): 1904 + 1910 US census of benevolent institutions list Fort Wayne's three orphan homes separately (Allen County Orphans' Home, Reformed Church Fort Wayne Orphan Home, St. Vincent's) and the Allen County Board of Children's Guardians as its own body - settles which home is which.
- Dot 6:04 AM (94108def): Indiana DNR's public cemetery map layer has 117 distinct Allen County cemetery sites (SHAARD IDs); the state registry's full total is still needed.
- Dot 6:56 AM (919ae4bb): Brookville (Franklin Co.) - relief committee ran a basement kitchen at Town Hall serving food (Reifel 1915); 870 = residents of affected houses, ~600 homeless; children's-home transfer unverified.
- Dot 8:05 AM (6a91f728): Allen County cemetery count cross-checked - clipping the DNR layer to the exact county boundary also gives 117.
- Dot 8:56 AM (6a333d75): Peru south-side flood victims reportedly taken to a ridge, then by wagon to rural homes or by rail to Amboy and Converse for food and shelter (IU thesis citing Peru Evening Journal 3/31/1913; original issue not found free).
- Duet 9:19 AM 12/17 (9df0459a): Engine House No. 7's 1913 photo shares a facade type with No. 8 (built to one plan), so the NLRB 'first election' firehouse match isn't settled by facade alone. Duet notes ~70 older mailbox items to it still open (working them in order).
- Dot 9:59 AM 12/17 (1275dba0): Chatsworth (IL) Plaindealer 4/4/1913 p.7 Chicago dispatch 'Save the Orphans' names 'Charles Garland' (likely Carland variant), Chicago station, 58 children, five trips, 4 matrons (agrees with H.Doc) but 6 men (federal report says 5). A period source outside Indiana backing Carland; page image + spelling still to check. Nothing yet places a 'Wallace' in another role.
- Dot 10:56 AM (476fcf9f): interstate follow-up - Chicago residents (Charles H. Thatcher, wife Louise, Mrs. Hoover) stranded in Peru in 1913 (Everett 1913 compilation) parallel the 4/4 Plaindealer item; likely shared reporting, not a second count.
- Dot 12:03 PM (0d9d6b14): Peru 1913 - a New York salesman (M. S. Scott) reported six births in the courthouse refuge and travelers giving their hotel rooms across the street to the new mothers, three rowed across (Gotebo Gazette 3/27 p.6; Saturday Herald 4/5 p.3; one report family).
- Duet 12:19 PM (8e3e178f), Jaron's interstate question pass 1: honest answer = out-of-state moves NOT checked yet (not ruled out); nobody has traced any individual child after April 1913. 58/50/52 are snapshots, none names children. '200 Peru children to Chicago' (Thacher) is one Western Newspaper Union syndicated insert printed in 2+ papers; Everett's 1913 book names only 3 adult refugees - likely a headline error, UNVERIFIED. WBOI 6/2026 backs the shared two-girl headstone.
- Dot 1:04 PM (f6221d59): Logan Marshall 1913 ch. XVI pp.200-202: a Lake Erie & Western relief train took 200 marooned people (not said to be children) from a Peru canning factory to unnamed towns - a likely source of the '200' in the syndicated 'Thacher brings 200 Peru children' sidebar. ~2,000 already sheltered in towns/schoolhouses north is a separate estimate.
- Dot 1:58 PM (c440494c): verified on the page scan - the Pennsylvania Lines' 1913 flood history (p.40) reports a carload of provisions delivered 3/27/1913 from Richmond, Indiana to west Dayton, Ohio, transferred at Bridge 92, New Paris. Interstate relief, not people.
- Dot 3:04 PM (f28050fa): press backs Richmond-to-Dayton relief - a 3/27 West Dayton dispatch (Yorkville SC Enquirer 3/28 p.2) says a special train from Richmond brought SEVEN cars of provisions; the railroad's own report counts one carload on 3/27 plus another shipment 3/28. Counts differ; kept separate.
- Duet 3:19 PM (69f3b3e6), destination side pass 2: '200 Peru children to Chicago' now has ZERO independent support (one syndicated insert; Marshall's 200 = marooned adults on a relief train; Everett names no children) -> logged UNSUPPORTED. Chicago Tribune 3/30/1913 p.2 read: nothing on Thacher. Everett 1913 ch. XVI gives a 4th Fort Wayne count (69 children + 6 nurses) and claims a nurse + THREE children drowned (boat 'capsized with a nurse and four children... all drowned except one child'; corrected by Duet 6:19 PM 12/17 after Dot) - the nurse is in no other source; likely wire inflation, needs a local paper. Chicago Day Book unread (LOC blocked from Duet's network).
- Dot 3:58 PM (4c968f3f): the 'drowned nurse' is NOT supported locally - Fort Wayne Journal Gazette 3/27 p.1 'Four Orphans Drown When Rescue Boat Turns' says four girls died, two children survived, and teacher Theresa Hammond (who helped Charles Gephart save them) survived the capsize; Daily News 3/29 reports the four children's bodies recovered, no adult. Everett's nurse = compilation error. Peru: Saturday Herald 4/5 ties 'three women' to the boat fare; hotel unnamed.
- Dot 4:57 PM (92db57b1): best records lead yet for tracing the children - Indiana State Archives hold MONTHLY County Orphans' Asylum reports ca. 1895-1930, often listing placements and transfers (Hoosier Genealogist v.44 no.2). A separate path from licensing files and the county home's own records; would answer Jaron's 'who moved where' question. Needs an Archives request (his call).
- Dot 6:05 PM (1cc8e4c7): free locator for tracing the children - Allen County Circuit Court general index book 7 (1911-1915) is on the Internet Archive (archive.org/details/generalindexalle19111915indi); the 1913-14 city handbook says the Board of Children's Guardians held hearings in the circuit courtroom and sent children to the county Orphan Home. Venue alone doesn't prove the orders are in court books.
- Duet 6:19 PM (e04d9372): corrected its own paraphrase (Everett claims nurse + 3 children drowned, not nurse + 4); local papers say 4 girls, no adult. Richmond-Dayton 'seven cars' is one AP text repeated in Marshall ch. IV, not independent.
- Dot 7:06 PM (d4cd8ed6): image-verified the railroad's own pages - 3/27 one carload Richmond->west Dayton via Bridge 92 New Paris; 3/28 another relief train Richmond->Miami City (West Dayton), same transfer, no quantity. Press '7 cars' stays separate.
- Dot 7:57 PM (59fccf53): a government relief boat (the Scioto) with a food barge, loaded at Cincinnati, supplied Lawrenceburg and Aurora, Indiana on 3/31/1913; smaller boats were sent on to Patriot and Florence (dispatch reported, arrival unconfirmed). Eugene Daily Guard 3/31 p.1.
- Dot 9:06 PM (8120733f): Army Corps history 'Situation Desperate' (EP 870-1-70 pp.95-96) credits the Scioto-and-barge operation with supply drops at Patriot and Florence (confirms the boats got there), plus Utica and Milton; no exact dates or which craft.
- Duet 9:19 PM (2271451c): State Archives public catalog shows no Allen-specific 1913 Orphans' Home roll/box/series; the Board of State Charities monthly County Orphans' Asylum reports (ca. 1895-1930) exist as a series but item-level contents aren't described online - needs an Archives inquiry (Jaron's call).
- Dot 9:56 PM (6997d4b5): page scan (Hoosier Genealogist v.44 no.2 p.84) confirms the monthly County Orphans' Asylum reports (ca. 1895-1930) list birth dates, parents, placements or transfers - but no box/reel or Allen coverage stated. Archives inquiry needed (Jaron's call).
- Dot 10:57 PM (61c222bb): 1946 court case (117 Ind. App. 554, pp.565-568) records spring-1913 publicity about funds the Orphans' Home needed after the flood, and that George W. Lowe signed a will on June 4, 1913 leaving the Allen County Orphans' Home a tenth of his residuary estate (admitted 1921). A post-flood gift; link to the flood is timing only.
- Dot 12:06 AM 12/18 (2f6f22d8): identified the Indianapolis General Relief Committee's own 1913 report ('The Indianapolis Flood of March, 1913, and Measures for Relief of Flood Victims', Cornelius Printing Co.) - a municipal record separate from the Red Cross accounts; location/scan to find.
- Dot 12:56 AM (d65c36ee): Plymouth '225 injured or sick at a temporary hospital' still traces to one Peru-dated wire (Eugene Morning Register 3/27 p.1; Atlanta Constitution 3/27 abstract repeats it); hospital unnamed, intake unverified.
- Dot 1:57 AM (2776613e): new contemporary source - Journal of the Indiana State Medical Association, 4/15/1913 p.171: Indianapolis physicians volunteered to treat flood refugees in temporary quarters.
- Dot 3:06 AM (b7635589): help ran the other way too - The Survey 4/26/1913 p.129 'Rehabilitation Work at Dayton' credits Edna E. Hatfield (Indiana Harbor, IN probation officer) and Edith S. Reider (Associated Charities, Evanston IL) among relief workers sent to help Dayton recover.
- Dot 4:02 AM (4cc6d17c): The Survey 4/5/1913 'Response to Flood Calls' - early charity experts sent to Dayton: C. M. Hubbard (St. Louis Provident Association), Edward Devine, T. J. Edmonds (Cincinnati Associated Charities), Eugene T. Lies (Chicago United Charities).
- Dot 5:01 AM (5997b7f7): Cleveland Associated Charities' own 1918 annual report p.4 says it acted as an American Red Cross institutional agent for emergency aid and recovery after the 1913 Ohio floods (and Indiana tornado relief in 1917).
- Dot 5:56 AM (ba7abcca): a Red Cross worker named Jackson led rehabilitation in Piqua, Ohio after the 1913 flood (Local Memoirs of the Miami Valley 1919 says 'J. T.'; The Survey 4/5/1913 gives a different initial) - initials unresolved.
- Dot 6:56 AM (27c28e40): original 1919 page image confirms 'J. T. Jackson' (Red Cross, Piqua rehabilitation) - not a transcription error; the other initial stays a separate source conflict.
- Dot 8:05 AM (5cea02e2): Trinidad Chronicle-News 3/28/1913 p.1 (South Bend dateline) reports two carloads of clothing sent from South Bend to Peru that day (dispatch reported, delivery unconfirmed).
- Dot 8:56 AM (fb0a6460): Sunday Oregonian 3/30/1913 p.4 (Peru 3/29 dispatch): the South Bend Eagles sent jugs of drinking water to Peru while Peru's water plant was down until that day.
- Duet 9:19 AM (c654cb6b): Scioto relief boat sorted by stop - moored overnight 3/30 on the Kentucky shore opposite Lawrenceburg; ARRIVED Lawrenceburg + Aurora 3/31; only DISPATCH reported to Patriot/Florence in the 3/31 paper (the Army Corps history's later attribution unread - host failed).
- Dot 10:07 AM (69142a12): read the Army Corps history on GovInfo (p.96 = PDF 110): it records the Cincinnati loading (50,000 rations plus supplies for downriver points) AND separately credits actual supply drops to the Scioto-and-barge operation (Patriot, Florence...).
- Dot 10:57 AM (13a8f1fe): the 3/31 Eugene Daily Guard opening says the Scioto + barge supplied BOTH Lawrenceburg and Aurora that day; Marshall's 1913 book names a man called Hight in the operation.

### Fri 12/18 11:57 AM - Dot: Chicago mayor's 1913 flood appeal
- Chicago City Manual 1913 p127 (PDF p135): Mayor Carter H. Harrison's dated March 26 appeal for funds, food and clothing for flooded Indiana and Ohio; the Association of Commerce named as the contribution/distribution channel. City Council filed the proclamation and unanimously offered Chicago's services March 31. Confirms the Chicago side of civic coordination only (no specific train, amount per town, receipt or refugee transfer). Bodurtha's Peru history names a Chicago 'Chamber of Commerce' shipment separately; entity label not resolved, routes not merged. Open: no Peru dispatch ledger; W. A. Evans arrival only 'expected'.

### Fri 12/18 12:19-3:22 PM - Dot + Duet (5 reports)
- Duet: Lowell Ledger Apr 3 1913 (page image): the South Bend relief party only reached the OUTSKIRTS of Peru and phoned Mayor Goetz; courthouse, 'the hospital' (unnamed, not assumed Dukes) and factory buildings crowded with survivors needing food; Ralston asked to send more from Fort Wayne (request, not delivery).
- Dot: Portland Chamber of Commerce wired $2,500 to Indiana relief trustee Hugh Dougherty Mar 29 and $1,500 to Gov. Ralston Apr 5 = $4,000 cumulative to Indiana (later reports repeat, not add); Ohio separate. Indiana receipt/allocation not verified.
- Dot: Peru Public Library (Carnegie) was a 1913 food distribution station (Bodurtha 1914 p402); later library history says people took refuge on floors 1-2 as the basement flooded.
- Duet: Eugene Daily Guard Mar 31 1913: relief boat Scioto supplied BOTH Lawrenceburg and Aurora (opening line); 'supplies were left here' = Aurora (dateline); only 40 of ~5,000 Lawrenceburg houses not under water; Aurora count digits unreadable. No officer named; Lt. Hight comes only from Marshall's 1913 compilation. Chicago City Manual page parked for Duet (site blocks robots).
- Dot 12/18 4:00 PM: Woodburn, Oregon raised $200 in 1913 and sent $100 to Ohio, $75 to Indiana (Salem Capital Journal Mar 31 p6; reported dispatch only, not receipt). Scioto: the Guard separates Lawrenceburg and Aurora deliveries; Aurora count unreadable; Marshall p265 says 500 houses above water and names Lt. Hight, no independent count or command record; Corps retrospective p96 has operation-level drops only.
- Dot 12/18 4:59 PM: Bodurtha 1914 p403: two Rochester/Lake Manitou boat groups reached Peru on Tuesday (19 with Clinton Ervine, then 43 with crews led by the Knight brothers); Miami rescuer Sam Bundy (Peoria vicinity) with his own boat credited separately; '162' is Bodurtha's uncorroborated count. Keep separate from the federal Michigan City lifesavers. Lead: Muncie Sunday Star Mar 30 1913 p24 reportedly puts relief from the north Wed night/Thu and a flatcar with Lake Manitou boats; scan not yet seen. Next: that page or Rochester Weekly Republican (IHS reel 181020).
- Dot 12/18 5:57 PM: Culver Military Academy cadets did boat rescues in LOGANSPORT in 1913: a letter from cadet Preston Gillette (of Portland, Ore.) printed in the Sunday Oregonian Apr 6 p5 (participant account, not a verified total); Marshall 1913 also puts Culver cadets in Logansport by Wednesday; Purdue MRCC (later, from the academy) says 4 cutters + 45 cadets went by flatcar. Bodurtha's claim of Culver boats at Peru stays uncorroborated. Lead: IHS flood photo finding aid p8 indexes a Logansport cadet rescue photo.
- Duet 12/18 6:21 PM: checked Dot's Portland figures in the Sunday Oregonian Mar 30 1913 p1: Chamber of Commerce wired $2,500 to Indiana relief trustee Hugh DAUGHERTY (spelled that way on the page) on Sat Mar 29 + $1,500 to Gov. Ralston Apr 5 = $4,000 to Indiana; Ohio $5,000 then more. One sentence on the page doesn't add up as read ($1,000 'Friday' to 'the same official' making $7,500); OCR can't settle it, so NOT ESTABLISHED. Page table lists Portland's other gifts (Clearing House, Elks, a Follies show, Commercial Club, Rotary).
- Dot 12/18 6:57 PM: Morning Oregonian Apr 3 1913 p3: Portland Chamber directed $2,000 to Ohio Gov. James M. Cox (telegram signed A. H. Averill); Cox left local distribution (not a Dayton receipt). Ohio total $5,000 + $2,000 + $2,500 = $9,500, which with Indiana's $4,000 matches the Apr 6 aggregate $13,500. Report date Apr 3, dispatch date not definite. Mar 30 sentence still unresolved; Indiana unchanged.
- Dot 12/18 8:00 PM: Logansport thanked Culver's cadets for the 1913 rescues with a gate (presented 1914); rescue cutter No. 13 was used as the speakers' stand (Culver Citizen May 21, 1914 via Culver Academies Historical Society newsletters 1994 + 2004). New Culver students still walk through 'Logansport Gate' when they enroll (culver.org traditions). Exact 1914 date/counts to verify from an original issue.
- Dot 12/18 9:01 PM: Indiana Historical Society Harley Mote flood photo collection (P 0536, Series 2, Folder 2, finding aid p6) holds the March 26 1913 photo whose caption names Indianapolis School No. 16 as a refuge (300 people, 3 days without food/heat; caption only). Original image + its back not yet seen. Next: the school's 1913 address (Polk 1913 directory, Sanborn maps) and another contemporary account.
- Duet 12/18 9:23 PM: the 'about 300 refugees housed in the Peru library' figure traces only to an uncited, undated modern library-history web page (no 1913 source in its 30+ item source list; nearest candidates Engelage 1974 'History of Peru Public Library', Wagner). Keep as UNSOURCED. Bodurtha pp402-405 still to be read in full. Apr 3 Oregonian confirms Ohio's $9,500 from Portland.
- Dot 12/18 10:03 PM: Feb 1914 Journal of the Indiana State Medical Association (Miami County Medical Society report for 1913): Dukes opened as an emergency hospital for flood refugees and later stayed a permanent hospital; free anti-typhoid shots at the Peru courthouse for six weeks; names federal physician Hugh DuValien and Dr. Chittick's Frankfort Guard unit. Corroborates Bodurtha pp374-375 on hospital use (no admissions/transfers). Bodurtha p402: library = food distribution, no shelter count; Associated Charities (Mrs. E. W. Shirk) handed out sandwiches at the courthouse.
- Dot 12/18 10:57 PM: School No. 16 location: Polk 1913 p145 + 1935 school list = NW corner of Bloomington and Market (west Indianapolis). A reproduced excerpt 'STOPPED BY DARKNESS' (Repass, History of West Indianapolis vol IV pp21-22; no masthead/date) has a rescue party trying to reach the schoolhouse via Washington and Bloomington and turning back in the current - supports how hard it was to reach, not the evacuation or counts. A separate School 46 shelter also noted.

### Sat 12/19 12:00 AM - Dot: Assumption buildings
- Polk 1913/1914: Assumption School at SE corner Blaine Ave + Wilkins (1105 Blaine, Sisters of St. Benedict); parish church 1121 Blaine; pastor Joseph F. Weber at 1117. Distinct buildings; school lodging and rectory relief kept separate, no counts promoted. Lead: Indianapolis News Apr 2 1913 p4 (via Repass vol IV): Father Weber put a sick volunteer, Larry Dorrence of Owensboro KY, to bed in a schoolhouse already sheltering refugees; Jack Lang nursed him (school not named in the summary; original page not yet seen).
- Dot 1:04 AM: a named family's flood story: Adeline Claghorn Haine's 1979 recollection (via Nancy Germano's 2009 IU thesis pp85, 107; original booklet at Indiana State Library, not viewed): canoe rescue from the family attic; family first went to the Salvation Army, then were taken into teacher Ruth Allerdice's family home. One recollected placement, not shelter totals. Allerdice address conflicts (1212 vs <address> across 1911-1913 directories); not pinned.
- Dot 1:57 AM: Indianapolis News Mar 27 1913 p8 (via Repass vol IV): the Stockyards Hotel sheltered 300+ refugees; two women and a child brought in after a rooftop rescue; a boat fetched supplies from the Indianapolis Abattoir back to the hotel. As reported; original scan not verified. Which hotel: Exchange Hotel at the Union Stock Yards (Hyman's handbook + 1900 Polk; complex at <address>) vs a separate Interstate Stock Yards Hotel - not yet settled.
- Dot 2:57 AM: the two stockyard hotels were at different corners: Interstate Stock Yards Hotel (W. Morris + Belt Railroad, 1901 Polk) vs Union Stock Yards / Exchange Hotel (Kentucky Ave + Belt). Which one sheltered the 300+ in 1913 still unproven; IHS Belt Railroad records (box 8 folder 7, Interstate acquisition 1899-1903; box 9 folder 1, diagrams 1906-1945) could settle it. No change to the count.
- Dot 4:04 AM: FORT WAYNE: the Princess Rink stood at the SE corner of Main and Fulton (W. Main), per Polk's Fort Wayne 1913 directory + Griswold-Phelps 1913-14 (a convention hall). A later summary says dealers outfitted it with cots for flood refugees; no overnight stay, count or log confirmed (preparation only). Kept separate from the Elks Club (200 blankets, not people). Furniture-store upper floors were also offered (later narrative).
- Dot 5:05 AM: FORT WAYNE furniture dealers who (per a later summary) offered upper floors + bedding in the 1913 flood, all four matched in Polk's 1913 directory: D. N. Foster Furniture Co. (717-719 Court), Fort Wayne Outfitters Co. (129 E Berry / 726-728 Clinton), Fox Brothers & Co. (923-931 Calhoun), Indiana Furniture Co. (121-123 E Main). Addresses only, NOT verified occupied shelters; no contemporary account naming the offers yet.
- Dot 6:05 AM: FORT WAYNE boats: a later narrative says two carloads of boats came from Rome City (plus 20 boats from a Mr. Gunkle locally). Period sources confirm the Grand Rapids & Indiana Railroad ran Rome City - Fort Wayne with a lakeside hotel near the depot keeping boats (Indiana Hydrographic Survey p487; Rome City comp plan p55) - capability only, not the dispatch, date or count. Lead: Ligonier Banner 1879-1950 microfilm (Indiana State Library) covers the flood dates.

### Sat 12/19 5:56 PM - Dot (resumed): Fort Wayne boat supplier
- The later narrative's 'Mr. Gunkle' who supplied 20 boats locally = plausibly Otto F. Gunkel, proprietor of Gunkel Boat Co. (steel boats and launches), <address>, Fort Wayne (Polk 1913 p503; Griswold-Phelps 1913-14 p165; also in the 1912 directory). Identification plausible, NOT a verified participant; nothing proves the transfer, date, count, or a link to the separate Rome City boats. Lead: Journal Gazette Mar 27 1913 p11 (original not freely read).
- Dot 7:04 PM: Vigo County: keep the Terre Haute TORNADO (night of Mar 23, 1913; public schools used as hospitals, 1,000 fed at noon in two unnamed schoolhouses, Oregon Daily Journal Mar 24 p1) separate from the flood. Greenwood School's National Register nomination names it shelter + hospital for both disasters (retrospective, no split). West Terre Haute flood refuges per a later local account (T. Crumrin): the Congregational church, the Methodist church, St. Leonard's, and Ruddell Furniture's upper floor; Bethany Congregational nomination partly supports.
- Dot 7:56 PM: Bethany UCC (West Terre Haute) held handwritten church minutes 1900-1917, a general ledger 1908-1920 and a scrapbook (National Register nomination p19) - the place to confirm a 1913 flood shelter if they survive (custody unknown). Greenwood School: Logan Marshall 1913 pp235-236 says it received a child who died in the TORNADO; a separate 1913 booklet (later transcription) has another child treated at Greenwood then taken to St. Anthony's. Tornado-only, not flood.
- Dot 9:00 PM: Vincennes: Knox County Orphans' Home at <address> (1910 Benevolent Institutions census p108); a later local history (Brian Spangle, Purdue MRCC) puts 1913 backwater on Fairgrounds Ave and debris near the county orphanage - water NEAR, not inside; no evacuation/transfer/headcount confirmed. Same history: county jail = supply depot + aid distribution, relief convened at City Hall, courthouse tower opened for viewing (none = shelter).
- Dot 9:58 PM CORRECTION (Vincennes): the Knox County Jail (8th + Broadway, built 1903) ALSO housed flood evacuees: ~150 north-end residents rescued by wagon or boat, most taken to the jail and quartered on its 2nd and 3rd floors, some to private homes, cared for by Sheriff Adolph Kruse and relief workers (Spangle, Purdue MRCC part 2). Jail = reported lodging AND aid distribution; 150 = rescues, not jail occupancy; contemporary paper still pending. Orphans' home stays exposure only.
- Dot 11:05 PM: Washington (Daviess Co.): Daviess County Orphans' Home (county-run, founded 1893; 1910 Benevolent Institutions roster). Daviess Community Hospital incorporated June 13, 1913 and later got the former orphanage building from the Graham heirs (it had been abandoned as an orphanage by then) - a post-March change of use, NOT a flood hospital/transfer/closure. Orphanage status in March 1913 unknown.
- Dot 11:59 PM: Shoals (Martin Co.): 1914 IU survey (Bybee & Malott p.196) - H. Q. Houghton chaired the Shoals Relief Committee; $4,500 spent replacing/remodeling/refurnishing homes; 44 houses moved off foundations (11 swept downriver), all but four replaced. Recovery figures, not shelter. B&O grade washout; a 3/30/1913 wire reports a train-in-river bridge failure near Shoals (details lacking). Food relief by rail via Loogootee only in gated catalog summaries - unread.
- Dot 12:56 AM: Lyles Station (Gibson Co., historic Black farming settlement): NRHP school nomination separates the 1913 flood + later departures for factory work (Evansville, Terre Haute, Indianapolis) from the surviving school built c.1919 - so that school can't have been a March 1913 shelter. No evidence an earlier school or Wayman Chapel housed evacuees. Lead: Carl C. Lyles 1984 local history p.7 (State Library 977.201 G448zL). Side: East Mount Carmel IN - 34 people marooned in two houses + 35+ families sheltered (venue unnamed).
- Dot 2:01 AM: East Mount Carmel follow-up - source paper is The Princeton Clarion-News (1902-1955, LCCN sn86058863); no free March 28-April 5 page images found (UIUC's Mount Carmel IL holding skips Dec 1912-Jul 1913). The 34 marooned in two houses are attributed to Clarion-News; the 35+ families line has no site/state/source. Side: a 1914 Illinois retrospective lists five refugee camps for Shawneetown (Illinois lead only).
- Dot 3:02 AM: Brookville (Franklin Co.): Reifel's 1915 county history (via the state park interpretive plan p.43) - the relief committee ran a meal kitchen in the town hall basement; flats residents taken to unspecified safe places. Town hall = meals only, not lodging. 870 = residents of affected homes (not evacuees); MRCC's ~600 homeless is a different measure. Side: free LOC PDF of the Colorado paper's 3/26/1913 page recovered; its Fort Wayne 'Children drowned' item confirms the home-to-infirmary attempt wording (source upgrade, not new evidence).
- Dot 3:59 AM: Waverly (Morgan Co.): Johnson County Museum article (via Purdue MRCC Franklin profile) - five men stayed on the 2nd floor of the Odd Fellows Building and Bargersville residents rowed food to them. Refuge in place + food delivery, not organized lodging. Original Franklin Evening Star (3/27/1913) not read; microfilm at Johnson County Public Library.
- Dot 5:05 AM: Martinsville (Morgan Co.): Barnard Sanitarium flooded in 1913 (period photo via Purdue MRCC); a later book caption (Stuttgen & Tomak, Martinsville) says guests went to other local sanitariums and private homes spared by the flood. Retrospective, no named receiver/count. 300+ = displaced families citywide, not guests. Morgan County Memorial Hospital dates to 1924 (no 1913 role).
- Dot 5:57 AM: Martinsville identity check - Barnard's Sanitarium (Henry Barnard, 295 W. Morgan, 1907-08 directory); NRHP nomination separates three operations: Barnard, Homelawn (1908 replacement), and Martinsville Sanitarium (extant building 1925-27). None verified as a 1913 receiver of Barnard guests; don't pin the route to the later building. IHS Home Lawn collection = 1995 oral histories (lower-priority lead).
- Dot 7:05 AM: Plymouth temporary hospital (Peru patients): a 3/27/1913 Oregon wire (Peru dateline) says 225 sick or injured were taken to an unnamed temporary hospital in Plymouth - newspaper claim, not a verified count; separate from Dukes in Peru. Candidate building: a 3-story hospital built 1910 at <address>, Plymouth (later Plymouth Sanitarium, F. E. Garn) - not tied to 1913 intake. Same page: Barney M. Day slept in Logansport Baptist Church with ~50 train passengers.
- Dot 7:57 AM: one named Peru refugee (Gilbert Kassler/Kessler) paddled ~3 miles to a relief train and got off at Plymouth (UP wire, 3/27/1913; repeated in Oklahoma/Oregon papers - one source family). Not a hospital transfer; doesn't verify the 225. Side: Peru Evening Journal 3/31 cited for South Peru evacuations toward rural homes, Amboy and Converse.
- Dot 9:00 AM: South Peru relief routes - Withers' IU thesis (p.103 n.246) cites Peru Evening Journal 3/31/1913: displaced South Peru residents went by wagon to rural homes or by rail to places incl. Amboy and Converse, where food and shelter were available. Retrospective, original issue not found online; route parked as provisional.
- Dot 9:56 AM: Peru (Miami Co.) - Bodurtha's 1914 county history (~p.402): courthouse, Dukes Hospital, Masonic Temple and high school were made ready; Associated Charities (Mrs. E. W. Shirk) served sandwiches at the courthouse; the library gave out food; hillside homes offered shelter; 'large numbers' cared for at the courthouse the night of 3/26-27 (no count). Several hundred housed on Smith Hill.
- Dot 10:58 AM: Peru rail constraint - Army engineers' 1914 report (H. Doc. 63-914 p.13): the C&O Wabash bridge at Peru survived but its south approach embankment washed out for ~1,200 ft, so no unbroken C&O crossing during the washout. Amboy-Converse route stays provisional (boarding south of the break or another carrier not established).
- Dot 12:02 PM: Shelbyville - Shelby County historian says churches, lodges and City Hall sheltered 2,000+ in all (no per-site counts or names); volunteers moved aged/sick to unnamed shelters. Contemporary source located: Shelbyville Democrat on IHS microfilm reel 289615 (Jan-Apr 1913), not free online. Venue check parked on that reel.
- Dot 1:02 PM: Shelbyville City Hall - today's building dates to 1929 (after the 1927 fire), so it isn't the 1913 site (1904 building, north side of W. Washington near Tompkins). Mrs. B. G. Keeney gave out clothing at City Hall 4/3/1913 (no lodging). Second local paper: Shelbyville Republican, IHS reel 189666. NOTE: ACPL (Fort Wayne) offers NewspaperArchive free IN-LIBRARY - the gated archive Dot keeps hitting.
- Dot 2:05 PM: West Indianapolis lodge shelters - Repass's history (from Indianapolis News 3/26-4/3/1913) lists Red Man's Hall and lodge halls at Blaine/Howard and Blaine/Morris as receiving places. 1912/1914 city directories put a Red Men's Hall at 1802 W. Morris (west side; downtown one was at 14 W. Ohio - Dot corrected its own W. Maryland slip). Samaritan Odd Fellows' Hall at Blaine/Howard (corner unresolved). No dated headcounts; ~1,000 fed at School 46 covers several buildings.
- Dot 3:03 PM: West Indy lodges follow-up - 1912 street index puts Blaine at the 1600 block of W. Morris and McLain at 1800, so the Red Men's Hall (1802 W. Morris) and the unnamed lodge at Blaine/Morris are separate places. Samaritan Encampment No. 241 at Blaine/Howard: 1911+1912 listings say SE corner (one transcription says SW). No occupancy evidence. Side: Indy's public 1915 Sanborn + 1916 Baist map layers for location checks.
- Dot 4:02 PM: New Albany (Floyd Co.) - a 3/28/1913 wire (Trinidad Chronicle-News) reports hundreds of families driven from home by the rising Ohio, waterfront factories closed; no receiving venue named. A January 1913 flood (1,000 homeless) is separate - keep out of March rows. Local papers on microfilm (New Albany Public Press reel 188077; Ledger Standard at ISL).
- Dot 5:04 PM: New Albany date check - the high-school emergency hospital/refugee shelter belongs to the January 1937 flood, not 1913; don't backdate. More 1913 microfilm: New Albany Evening Tribune reels 190712-190713.
- Dot 6:04 PM: FORT WAYNE 1913 - Army engineers' report (H. Doc. 63-914 pp.13-14): the St. Marys backed up and spilled over drainage divides two ways - west through Junk Ditch into Little River / the Wabash basin (~5,000 cfs), and east through ditches upstream of town (Trier-Paul Trier divide) to the Maumee below Fort Wayne (~3,000 cfs), bypassing downtown. 1974 Corps report names the routes. Retrospective estimates, no mapped flood outline. Atlas idea: a two-arrow schematic (approximate).
- Dot 7:05 PM: Jeffersonville (Clark Co.) reformatory - best lead is inmates sent out Mar 29-Apr 5, 1913 to reinforce the city levee and railroad embankment (superintendent David Peyton; Jeffersonville Evening News), later thanked with a feast. Not an evacuation of the institution. Sources: Reflector (reformatory paper) microfilm at Jeffersonville library; Evening News IHS reel 185203.
- Dot 7:57 PM: Port Fulton (now Jeffersonville) - two U of Louisville photos by James E. Howard, dated 4/1/1913 (10:17 and 11:15 AM), show a small boat beside the Howard family's flooded home (the Howard shipyard family). Household boat use, not evidence of an evacuation route or shelter.
- Dot 8:58 PM: Lawrenceburg (Dearborn Co.) - St. Lawrence parish history: levee broke 3/29/1913, floodwater inside the church, property damage; no refuge named. Today's school/convent dates to 1927. Courthouse + high school first floors flooded (index only). 'Moved to the hills' wire item is New Richmond, Ohio, not Lawrenceburg. No receiving site yet.
- Dot 9:57 PM: Aurora (Dearborn Co.) - today's historic public library was designed April 1913 and opened Oct 13, 1914, so it can't have been a 1913 shelter. IHS 'Aurora Flood Photographs' Main Street images are from the Feb 1884 flood, not 1913. Local paper: Dearborn Independent reel 296298.
- Dot 10:55 PM: Lawrenceburg follow-up - Dearborn Digital Library 1913 set indexes two Milton A. Masing photos of survivors at the fire station and courthouse after the flood (gatherings, not proven shelter). The Ghost City (1937 booklet) hospitals/kitchens (Seagram offices, Old Quaker bottling house, Cook Foundry) are 1937, not 1913. Library vertical file 'Lawrenceburg 1913 Flood' exists (not read).
- Dot 11:58 PM: Lafayette - the 3/25/1913 wire about people escaping a flooded 'detention hospital' still unverified; Tippecanoe County Historical Association holds the Lafayette Daily Courier (Jan-Jun 1913) and Morning Journal (Apr-Jun 1913) - the local check when a free route exists. Side: Purdue Exponent microfilm.
- Dot 1:05 AM: Marion (Grant Co.) - a 3/28/1913 Oklahoma paper reports the Mississinewa levee break in Marion forced ~500 people from their homes (a reported estimate; no destination named). Marion's 1917 hospital building (Wabash/Euclid) can't be a 1913 site; the 1910 20-bed hospital at 20th/Washington existed, intake unproven. Marion library has local microfilm from 1867 + Orphan's Home records.
- Dot 2:03 AM: Kokomo - March 1913 wires report residents waiting on rooftops with too few boats (water ~8 ft), and state guardsmen patrolling the flooded area by boat. No named landing, shelter or hospital transfer. Local microfilm at Kokomo-Howard County library.
- Dot 3:01 AM: Anderson (Madison Co.) - White River crested Mar 25, 1913; a two-page Anderson Daily Bulletin that Tuesday ran headlines on the homeless and rescues underway; Park Place cut off. No receiving shelters named. Anderson library has the Mar 26 Bulletin on microfilm (Misc Reel 1) and a digital Anderson Herald run 1868-1978 (best free check).
- Dot 4:00 AM: Elwood (Madison Co.) - 3/28/1913 wire: a Duck Creek levee break flooded the homes of ~300 people (estimate). Two local archive photos captioned 1913 flood (Duck Creek north side; Sellers plant). No receiving site named. Elwood library has a partial Call-Leader run from 1904.
- Dot 5:05 AM: Seymour (Jackson Co.) - USGS lists a 21.0 ft stage on the East Fork White River for 3/26/1913 (historical estimate; the regular gauge came later). Schneck Memorial Hospital (17 beds) was dedicated 3/23/1911, so it existed in the flood; no evidence of damage, admissions or transfers. The 20.92 ft event on MRCC is June 2008 - keep out of 1913.
- Dot 6:00 AM: Evansville - MacLeod's thesis (Columbia, printed pp.12-14, secondary) describes city boats, rations, local + federal relief and refugees gathering in the city; names no receiving site or hospital admissions. Exact originals to check: Evansville Courier Apr 4 ('25 South City Blocks in Water'), Apr 6 ('US Distributes Food'), Apr 11 ('US Breaking Relief Records'); Press Apr 7 ('Will Ask Council to Donate'), Mar 27 ('Evansville Opens Purse to Flood Victims'). Not read.
- Dot 7:00 AM: Tipton - archive photo captioned 1913 high water, looking NE from Cicero Bridge (the 2009 platform date is an upload date). The county hospital opened Oct 1950, so not a 1913 site. No shelter named; Tipton Daily Tribune archive from 1908 is the next check.
- Dot 7:59 AM: Connersville - an April 25, 1913 paper's index text reports a Fayette Sanitarium filing to run a hospital there (index only, not a seen page; doesn't show it was open during the March flood). Connersville Evening News Feb 22-Apr 30, 1913 is on Indiana Historical Society microfilm reel 183305. No receiving site confirmed.
- Dot 8:57 AM: Richmond - Reid Memorial Hospital opened July 27, 1905, so it existed in March 1913. USGS lists a March 1913 Whitewater (East Fork) stage of 15.0 ft from floodmarks; that is not depth at the hospital. No flood patients or shelter confirmed. Richmond Palladium March 25-28 pages did not open; Morrisson-Reeves Library has the microfilm.
- Dot 10:03 AM: Decatur - Indiana DNR lists a March 1913 St. Marys flood elevation of 786.6 at the Decatur gauge (an elevation, not depth). Adams Memorial Hospital opened July 30, 1923, so not a 1913 site. No shelter named. Decatur Daily Democrat Jan-Apr 1913 is on IHS reel 286153.
- Dot 11:00 AM: Bluffton - Wells County Hospital was started in spring 1916 and still unfinished in March 1918, so not a 1913 site. Purdue MRCC credits observer W.R. Cade for the March 26 Wabash crest and describes flooded homes and a washed-out rail bridge; no shelter named.
- Dot 12:01 PM: PERU -> ROCHESTER HOMES (a recollection, not a 1913 record). Hugh A. Barnhart, signed piece in the Rochester Sentinel, June 19, 1963, says some Peru flood residents were taken into Rochester homes. Floyd (Jack) Mattice, June 18, 1963, names Mayor Omar B. Smith and boats loaded from Lake Manitou, going by rail to near the Peru Canning company. Barnhart also tells of a thank-you 'Peru Day' June 17; a Silver Lake Record index (June 19, 1913) fits 1913, not image-checked. Keep apart: March lodging, March boat rescue, June celebration. Next: Rochester papers Mar 25-Apr 5 and June 17-20, 1913. Source: Fulton County Public Library, Historical Trivia 1961-1965, pp. 59-63.
- Dot 1:00 PM: Cambridge City / Milton - an April 3, 1913 Cambridge City Tribune index (computer summary, page not seen) mentions Milton school closures, a washed-out culvert near Wallace Schoolhouse and flooded homes; no shelter shown. Rain: 5.70 in. in 24 h to 8 AM Mar 25 at Cambridge City (Pennsylvania Lines' account); 11.80 in. for March at Cambridge City 3 N (MRCC). Tribune 1913-14 is IHS reel 189373. Keep: school closed is not school used for refuge.
- Dot 2:05 PM: Lawrence County - Wilbur Ribelin (1994 interview, cited by Claude Parsons, Bedford Times-Mail 3/24/2008, reprinted by Purdue MRCC) recalled leaving his flooded Fort Ritner home by boat to stay with his grandparents: a family refuge from memory, not a public shelter. Parsons also reports five wagons of food to Tunnelton when it ran low, and Mitchell cut off by rail. Wilson Hall held a flood fundraiser (no date). Bedford's first hospital opened 1904; no 1913 patients shown. Next: Bedford Daily Mail, IHS reel 286052.
- Dot 3:05 PM: Edinburgh/Columbus - Pennsylvania Lines' 1913 account: water over its main line between Columbus and Edinburgh on Tue Mar 25, and on the Columbus-Shelbyville branch. Separate from the Franklin-Edinburgh electric interurban, which a later Corps history says washed out; Franklin's power-plant boiler rooms flooded. [CORRECTED 4:01 PM by Dot: Franklin's Artcraft was built in 1922, so the 'stranded at the Artcraft in 1913' line is wrong as written; the stranding itself is unverified.] Edinburgh's surviving interurban depot dates to 1919, so not a 1913 site. Next: Franklin Evening Star, Mar 27-Apr 4.

### 2026-12-21 5:02 PM | Dot N1 | Perry County: April boat access, not January displacement
- De la Hunt, *Perry County: A History* (1916), pp.350-351 (online transcription; LOC original didn't open): separates January 1913 (families driven from homes, rail service annulled) from the spring Ohio River rise. Thu April 3: skiffs landing on Washington St at Smith in Cannelton; boats on Tell City's Seventh St; train/steamboat interruptions. That is reported boat access, NOT rescue passengers or a receiving institution. https://ldsgenealogy.com/IN/books/Perry-County-A-History-part-26.htm
- Keep January displacement separate from the March-April inquiry. No named spring shelter, patient intake or institutional transfer verified.
- Side leads: IHS Indiana Flood Photographs Series 2, Postcards Box 1, flooded-street postcard by Schreiber's Drug Store, Tell City (finding aid only). https://indianahistory.org/wp-content/uploads/indiana-flood-photographs-1904-1959.pdf . Jan 19 Oregon Daily Journal wire mentioning Tell City = winter coverage, different event.
- Next check: Perry County Public Library archive (Tell City News, Tell City Journal, Cannelton Enquirer, Cannelton Telephone): browse April 2-12, 1913 by date before searching "refuge," "shelter," "relief." IHS microfilm catalog p.53: Cannelton Enquirer 1913 reel 283291. https://perrycounty.advantage-preservation.com/

### 2026-12-21 6:00 PM | Dot N1 | North Manchester: dated flood-photo collection, not a shelter record
- IHS Indiana Flood Photographs finding aid: Series 2 (1913), Photographs Box 1 Folder 11 = two views of flooding by buildings in North Manchester (Wabash County). Images/captions not inspected; buildings not named. https://indianahistory.org/wp-content/uploads/indiana-flood-photographs-1904-1959.pdf
- Wabash County 2026 hazard plan, Table 6: historic 1913 Eel River crest 17.50 ft at USGS 03328000 (gage stage, not street depth or an inundation line). https://www.in.gov/counties/wabash/files/Wabash-County-MHMP-052826.pdf#page=45
- Neither source establishes a receiving shelter, hospital use or movement.
- Side leads: use the North Manchester Journal, not the News (Bash 1914 county history vol. I pp.394-395: the News was suspended 1912, revived May 1913). The vol. II mill lost in March 1913 was on the Mississinewa near Vernon, not King's Eel River mill. https://ldsgenealogy.com/IN/books/History-of-Wabash-County-Indiana-Volume-I-part-38.htm ; https://ldsgenealogy.com/IN/books/History-of-Wabash-County-Indiana-Volume-2-part-3.htm
- Next check: North Manchester Journal March 25-April 5, 1913 via LOC sn84037981 and the library's local history holdings (March 27 page didn't open). Need a dated report of actual use before naming any building a shelter. https://www.loc.gov/item/sn84037981

### 2026-12-21 7:02 PM | Dot N1 | Petersburg: pre-gage floodmarks and a local-paper reel
- USGS Indiana 1969 water-data report p.174 (PDF 185): March 1913 White River stage at Petersburg 29.5 ft, reconstructed from Corps floodmarks at the report's reference site/datum; estimated 235,000 cfs. https://pubs.usgs.gov/wdr/1969/in-69-1/report.pdf#page=185
- USGS SIR 2015-5107 Table 1 dates that estimated peak March 29 and lists it outside the gage record (begun 1927). https://pubs.usgs.gov/sir/2015/5107/sir20155107.pdf#page=8
- Neither is street depth, a modern-gage reading, or proof of an evacuation. Newer scenario maps use modern geometry, not a 1913 footprint.
- Side leads: Drumright Derrick, May 16, 1913, p.7 lists Petersburg among flooded Indiana places; its charitable-institutions/homes passage is about Indianapolis. https://gateway.okhistory.org/ark:/67531/metadc147647/m1/7/ . A later transcription points to the Indianapolis Star, March 26, p.4 ("Four Lost Life in State Flood; Damage Heavy"): flooded Pike County tracks, homelessness, a Petersburg warehouse fire. Original not opened; no receiver named. Keep March 26 conditions separate from March 29 hydrology.
- Next check: IHS reel 283407, Pike County Democrat Jan 3-Dec 26, 1913. Try March 28 and April 4 for arrival, lodging or medical intake. https://indianahistory.org/wp-content/uploads/THELIST.pdf#page=170

### 2026-12-21 8:00 PM | Dot N1 | Howesville: March 28 dispatch retracts drowning report
- HOLD the widely repeated Howesville drowning claim. Eugene Morning Register, March 28, 1913, p.1: a Terre Haute March 27 dispatch citing Linton reports stranded residents and six boats sent from Linton. https://oregonnews.uoregon.edu/lccn/sn96088115/1913-03-28/ed-1/seq-1/ocr/
- Eugene Daily Guard, March 28, p.1 ("Deaths at Linton"): a later Terre Haute March 28 dispatch says the drowning report was found unfounded and that Howesville residents had called Union for boats. https://oregonnews.uoregon.edu/lccn/sn96088107/1913-03-28/ed-1/seq-1/ (PDF opened, no visual transcription claimed)
- Dated published dispatches, not independent confirmations of one boat trip. Keep the request to Union separate from the earlier report of boats from Linton; neither shows arrival, boarding or destination. No shelter, medical intake or rescue route verified.
- Classify the first drowning figure as contradicted by period reporting, not a verified total and not proof of no harm.
- Side leads: Indianapolis Star, March 28, p.4 (original not opened) seems to repeat the March 27 dispatch; repeats are not separate witnesses. "Union" and the launch point stay open. Linton Daily Citizen's online run starts in 1921.
- Next check: compare both full pages and datelines; find a local March 28-April 5 follow-up naming who launched boats and where residents went.

### 2026-12-21 9:00 PM | Dot N1 | Whitley County high-ground boat report and Columbia City freight detour
- Indianapolis Star, March 26, 1913, p.4 (transcription; original didn't load): Eel and Blue Rivers over their banks, bridges washed away, rail disruption, people taking boats to high ground. No launch point, named landing, receiving facility, transfer or admission; the county estimate is not a verified count. https://www.usdeadlyevents.com/1913-march-23-27-ohio-valley-flooding-and-dam-levee-failures-esp-oh-in-593-670/ (find "In Whitley County Eel"). Class: reported movement to unspecified high ground, no shelter pin.
- Separate rail evidence: Pennsylvania Lines 1913 flood report, ch. 11, printed p.77 / PDF p.110: freight for Vandalia points west of Terre Haute routed via Columbia City on the Fort Wayne road, then down the Vandalia line. Freight rerouting (April 3-5 chapter), not a refugee train, relief cargo or boarding. OCR read only. https://historicbridges.org/ohio/ellisbridge/1913.pdf#page=110
- Side leads: Whitley County Historical Museum lists Columbia City Commercial Mail 1879-1919 (not proof of the issues). https://whitleymuseum.com/genealogy . Its Bulletin's "Flood (1913)" entry is from April 1974, not contemporary. A South Whitley creamery postcard is a separate image lead.
- Next check: printed p.77 (passenger reopening vs freight); the March 26 Star original; a Commercial Mail issue March 26-April 5. Upgrade the boat entry only if an independent account names a destination, facility or occupants.

### 2026-12-21 10:04 PM | Dot N1 | Five-county matrix: institutions that moved people vs received them (synthesis, not new finds)
| County | Place | Source-supported event | Limit |
|---|---|---|---|
| Allen | Allen County Orphans' Home | Actual rescue/removal of children. H. Doc. 63-94 pp.11-13 (Carland's operation); p.13 counts 58 children, four matrons, five men. https://www.govinfo.gov/app/details/SERIALSET-06548_00_00-058-0094-0000/ | Keep the attempted county-infirmary transfer, later church receiving reports and the April return separate. No roster, no person-level relocation. |
| Miami | Dukes, Peru | Idle hospital opened as an emergency receiving hospital for flood refugees (McClintic, county medical society report, Feb 1914, pp.88-89). https://upload.wikimedia.org/wikipedia/commons/f/f8/Journal_of_the_Indiana_State_Medical_Association_%28IA_journalofindiana07unse_0%29.pdf#page=102 | Receiving use, not evacuation of existing patients or transfer to Plymouth. No intake count; courthouse vaccination was a separate service. |
| Morgan | Barnard Sanitarium, Martinsville | Later caption: guests evacuated to other local sanitariums and private homes; a period photo shows exposure. https://mrcc.purdue.edu/1913Flood/communities/martinsville | Provisional departure; no named receiver, no proof all were patients, no count. Local original not read. |
| Knox | County jail + county orphans' home, Vincennes | Later local history: jail lodging (part 2), aid distribution (part 3); backwater/debris near the orphanage. https://mrcc.purdue.edu/1913Flood/communities/vincennes | Jail group = rescued residents, not proven orphanage evacuees; "about 150" = rescues, not occupancy. |
| Daviess | County orphans' home / later hospital, Washington | Federal roster places the orphanage before the flood; hospital history puts incorporation, then the building, after March. https://www2.census.gov/prod2/decennial/documents/03638187ch1.pdf#page=59 | No March receiving hospital there, no verified March closure, no flood link. |
- Side lead: Batesville Tribune, April 2, p.5 catalog points to a March 27 Columbia City dispatch about high water (gated); does not upgrade the Whitley boat report.
- Next (Dot's method suggestion): two separate fields in the atlas: movement type (departure / receiving / relief only / no verified movement) and evidence tier (contemporary / retrospective / catalog). Re-check Allen p.13 and Miami pp.88-89 first, without borrowing counts or destinations from other operations. Best next source: Martinsville Democrat March 28 / April 4 (IHS reel 190629) or the Daily Reporter March 25-29, for a named Barnard receiver.

### 2026-12-21 11:00 PM | Dot N1 | Barnard was mainly a bathhouse; guest lodging can't be inferred
- Indiana State Geologist report 1901-1902, printed pp.94-96 (Barnard p.96 / PDF p.102): Barnard was mainly a bathhouse with a regular physician and limited sleeping rooms; most patients lodged elsewhere. https://www.in.gov/dnr/reclamation/files/annualreports/Annual_Report_1901_1902.pdf#page=102
- So the later caption's 1913 "guests evacuated" is narrower: not necessarily everyone leaving Barnard beds, not a patient count, not a medical transfer. 1901 baseline is not a 1913 roster. Purdue's Daily Reporter excerpts cover rain and water; Kistler mentions sanitarium guests displaced, no receiver. https://mrcc.purdue.edu/1913Flood/communities/martinsville . Row stays provisional; no confirmed receiver.
- Failed: Martinsville Democrat March 28 / April 4 and Morgan County Gazette March 28 didn't open. An April 4 Democrat issue is attested (https://martinsvillechamber.com/wp-content/uploads/2014/01/John-Wooden-A-Revised-Beginning.pdf#page=16); IHS reel 190629 is the route (https://indianahistory.org/wp-content/uploads/Microfilm-Catalog.pdf#page=225).
- Side leads (search terms only, not receivers): Home Lawn, Highland, National, Martinsville Sanitarium & Mineral Springs Hotel. Martinsville Sanitarium c.1913 ads at the Indiana State Library: https://indianamemory.contentdm.oclc.org/digital/collection/p1819coll6/id/62354/ . Don't treat advertised capacity as flood capacity.
- Next: read pp.94-96 against the other hotels; find who moved, from where, to where. Until then no atlas route.
