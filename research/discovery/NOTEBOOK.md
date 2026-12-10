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
