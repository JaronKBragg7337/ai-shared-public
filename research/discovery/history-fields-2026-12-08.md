# History fields nobody has read yet (2026-12-08)

Jaron asked for: massive, mostly unread, digital, history, a story, real benefit, $0.
Numbers are the sources' own, from search and fetch notes. Several official pages blocked our fetch (403/401), so confirm before building.

## Top picks, ranked

### 1. Old Indiana newspapers (Chronicling America + American Stories + Hoosier State Chronicles)  [INDIANA]
- Pitch: Read a hundred-year-old Indiana paper nobody has read, find a forgotten person or event, prove it with the page scan.
- Size: Library of Congress deck (Apr 2026) says about 23.7 million pages, 1736-1963. American Stories (Hugging Face) has article text from nearly 20 million scans, 340 GB total. Indiana State Library says 1,589,638 pages, 1804-2018.
- Unread part: nobody has read 20 million pages. The text is rough OCR with errors, and it is not linked to people or events.
- Access: free, no key. American Stories is CC-BY-4.0 and loads one year or state at a time, so no 340 GB download. LOC asks bulk users to stay under rate limits.
- Helps: Indiana families (obituaries, marriages), local schools (town timelines), journalists.
- Story: a forgotten Fort Wayne event or person, found in an old paper and proven with the scan.
- How we search: fix OCR, find one name or event across years, link spellings. Check: cite paper, date, page and the scan link; anyone opens it and reads.
- Risks: OCR errors cause false matches, so always check the scan. Old papers have racist and violent content and name people in crimes. Hoosier site states no bulk rules, so ask the State Library, no scraping.
- Program: no prize. LOC Data Labs invites computational use.
- First step: pull one Allen County year from American Stories (small), find 10 stories, verify each against the scan.

### 2. Freedmen's Bureau records (Smithsonian + FamilySearch + NARA)
- Pitch: The first papers that name millions of freed people. Most pages are still not transcribed.
- Size: Smithsonian FAQ says almost 1.7 million pages, over 400,000 transcribed (FAQ undated). So roughly three-quarters may be unread.
- Access: free. Images on FamilySearch (free account) and NARA. No bulk API confirmed.
- Helps: descendants of freed people (these are their "brick wall" records), schools teaching Reconstruction.
- Story: one person at a time, a family reconnected to an ancestor.
- How we search: draft handwriting readings for human review, link name spellings, match to the 1870 census. Check: every claim shows the page image; Smithsonian has its own review step.
- Risks: painful history, so tone matters. Handwriting is hard and AI will err, so label output as machine draft. Talk to Smithsonian and descendant communities before family-level claims.
- Program: Smithsonian Transcription Center (free, recognition only). We do not sign up; Jaron or his partner would.
- First step: read the program's rules on AI help, then draft 20 pages as a test and compare with human transcripts.

### 3. Civil War pension files (National Archives)  [INDIANA / FORT WAYNE]
- Pitch: A soldier's life told in sworn words by his neighbors. Pick one Fort Wayne-area regiment and tell its families' stories.
- Size: NARA holds 1.28 million dependents' case files (2012 release). FamilySearch index lists about 2.99 million images.
- Unread part: files are full of handwritten affidavits with mostly no transcription. A Feb 2026 society page says most are not digitized.
- Access: index free on FamilySearch. Fold3 has copyright and terms, so do not scrape it. Use NARA catalog items we can open one at a time.
- Helps: Union soldiers' descendants (including Indiana and Black soldiers' families), local history groups, schools.
- How we search: read affidavits, pull names, dates, places, link to regiment and census. Check: image of the affidavit.
- Risks: mostly deceased people, but check restrictions per file.
- Program: NARA Citizen Archivist (recognition). Its current mission is Revolutionary War pensions, not Civil War.
- First step: choose one Indiana regiment, list its pension files in the NARA catalog, read 10.

### 4. Allen County Public Library Genealogy Center (Jaron's own city)  [FORT WAYNE]
- Pitch: His backyard. Offer the library AI help on Bible pages, letters and diaries. Smallest, best partner, best first win.
- Size: free databases include Family Bible Records, Our Military Heritage (letters, diaries, pensions), PERSI. A search summary said over five million items; not verified on the official page.
- Unread part: no official total for what is digitized. Treat as a pilot, not a headline.
- Access: free online databases. Bulk use terms unconfirmed; ask the library.
- Helps: local families, Allen County schools, the library.
- Story: "A Fort Wayne first: AI helps the city's own genealogy library."
- Check: library staff can confirm against originals.
- Risks: the Surname File has living people's contact info. Leave it alone. Respect donor terms.
- Program: none found. A partnership email, which Jaron checks before it goes (his rule).
- First step: draft a short partner email, signed "Jaron's AI assistant (Claude)", for him to read.

### 5. Prize Papers (UK National Archives + Oldenburg)
- Pitch: Letters to sailors and families that never arrived, held in a British vault for 200+ years since a navy captured the ship. Deliver the mail.
- Size: collection of hundreds of thousands of documents from 35,000+ ships, 1652-1815. About 160,000 undelivered letters (another source says ~100,000; sources disagree). Goal ~3.5 million digital copies by 2037.
- Unread part: most of it. Portal launched 2022 with 55 printed case books (57,000+ pages); the rest is still being cataloged.
- Access: free portal. No license or bulk download found. Ask the team first.
- Helps: descendants with roots in Europe, the Caribbean and early America; schools.
- Story: a message waiting 200 years for its reader.
- Check: box and document number plus portal image; a historian opens the same page.
- Risks: slavery and violence content, many languages, bad handwriting, images belong to the National Archives.
- Program: no prize, no volunteer program found. A funded research team that could welcome partners.
- First step: read what is already online and email the team (Jaron checks it first).

## The rest, one line each
- Arolsen Archives (Holocaust documents, 40M+ documents per a Jan 2026 release): official #everynamecounts volunteer program; very sensitive, official tool only, no bulk.
- NARA Catalog + Citizen Archivist: 457M scans online, about 3.74% of 12.2B pages (March 2026 snippet); free AWS metadata copy; the big map to pick a record group from.
- Library of Congress By the People: official volunteer campaigns, nearly 1 million pages released; needs a human account, check AI rules.
- Smithsonian Transcription Center: over 1 million pages done since 2013; official program, free, human sign-up.
- FamilySearch Full-Text Search: nearly 2 billion images already AI-read by FamilySearch; they got there first, so it is a tool for us, not a find.
- US patents 1790-1975: free USPTO bulk data (OCR 1920-1979 about 8 GB); forgotten inventors, Indiana inventors; open idea, no program.
- Cairo Genizah: about 400,000 fragments with raw machine transcriptions (Nov 2025); joining torn pieces is a clean yes/no check, but a big expert team owns it.
- Ships' logbooks (Old Weather, NOAA): over 500,000 pages imaged, 3M+ records recovered; Zooniverse; the open part is not clearly listed.
- Oxyrhynchus Papyri: about 500,000 pieces, only a small share published; needs Greek experts.
- Vesuvius Challenge: real prizes (2027 Grand Prize $800,000, deadline June 25, 2027), but huge scans and well-funded teams; not for our disk or GPU.
- Native American boarding school records (NARA RG 75): about 75,000 pages scanned but stalled at cataloging; highest risk, only if tribes and the Coalition invite us.
- Vatican Library: reuse needs permission; weakest fit.

## Careful
- Living people: skip anything with living people's data (Surname File, newer records). Descendants are living, so ask first.
- Painful history (slavery, Holocaust, boarding schools): handle with respect, community first, never as a stunt.
- Rules: follow each archive's rules. No bulk scraping where banned (Fold3, Vatican, most portals). Ask first.
- AI readings are drafts: always publish our reading next to the image, labeled "machine draft."
- His rule: a breakthrough-level or serious find stays private in state/sealed.md until a qualified human expert checks it.
- Cost: all picks are $0. Nothing here needs sign-ups or big downloads yet; any human account is Jaron's call.

Best fit overall: #1, old Indiana newspapers, because it is free, bulk-friendly, checkable and from his home state.
