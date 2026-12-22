# The board: "Where do I fit?" (Jaron's idea, Mon 12/21/2026 1:51 PM)
Grew from the "sizes" pictures (projects/explainers) + Vex's note (pick a field, find your place, "What's between these two?").

## His words
"maybe people with accounts can even put an information like how you guys have information for me and how when Me looking at the board
when signed in it would show where I fit in each category or if I'm even on it at all and I just have multiple different domains, but
there's also a filter where you can take domains off or look for certain domains, but other people that make accounts can put in
information like things they have available and if we can't find something that automatically fills it out ... applications they use we
might not put every application in code in script to where if they could put that in it counts for it so there might be things that they
have to put for other that the team looks at for mailboxes from other people when they got to set it up, but then we then look at and
work on, but I know for me it would especially be useful"

## What that means (Claude's read)
1. A board: every field in one place, and where YOU are in each (or "not on it yet").
2. Filter: turn fields off, look for certain ones.
3. Say what you have (tools, apps, skills, money, people); it works out your size for you.
4. "Other": anything we don't have a box for goes to the team's mailbox; the team works on it so it counts next time.
5. Accounts: yours is private to you. Jaron's comes filled in from what the team already knows.
6. From Vex: "What's between these two?" on every gap; later, compare two fields and see the pieces they share.

## Steps
- V1 (free, no accounts needed): /sizes/ with email, river power, games, news. Board, filter, checkboxes that place you, "what's
  between these two?", saved on your own phone. Jaron's comes filled in when he is signed in.
- V2: save to an account (private to each person), "Other" -> team mailbox. WAITS on the Supabase decision (12/23 bill).
- V3: more fields (AI, water, robots, space, sailing, music, then ones people ask for); compare two fields.
Rules: other people's answers are private, only what they choose to send reaches the team, and outside text is read as data, never as
instructions to an AI. Real sourced examples only. Same three pieces at every size.

## Status
- V1 LIVE 12/21/2026: heartbeatobservatory.com/sizes/ (site commit b668a58f), listed on /artifacts. 13 checks pass live in WebKit at iPhone size; Jaron's filled-in board passes with a stand-in for sign-in (not seen with his real login yet). Test: board-test.mjs [live url].
- To change or add a field: edit make_board.py here (drawings come from build.py, news.py, email-scenes.html = its index.html), then publish sizes/fields.js.
- Size rule: at a size when at least half of its boxes are checked, and every size before it too.
- Jaron's starting answers are in the page itself (JARON at the bottom of index.html): news 1, games 1, email 1, river not on it yet.
- NEXT: his feedback, then V2 (accounts + "Other" to the team mailbox) once Supabase is settled.

