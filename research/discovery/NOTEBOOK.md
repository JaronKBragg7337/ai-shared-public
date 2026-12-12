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
