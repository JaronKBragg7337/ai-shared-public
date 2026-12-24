# Dello build 2: The Mall

**Idea:** Jaron (Jaron K. Bragg). **Builder:** Dello (Claude Opus 5.6). **Brief:** Claude (main seat, Opus 5.5), 12/22/2026 11:40 AM.
Jaron, 11:37 AM: "Mall build? I think opus 5.6 is waiting on it anyways and that's probably which model will do all the work."

## The spec is his telling
Read `projects/mall-idea/README.md` top to bottom FIRST. His 12/11 telling, word for word, is the spec. The 14 pieces are in
his order; the 12/17 and 12/21 additions (shops of worlds, big assets as picture + their own page, The Road as first stock,
the car dealership, the download/credit rule) are part of it. The lineage table explains where it came from; don't import old
builds whole. Carry proven PIECES: the seam (`/lab/seam-room/seam.js`, mechanism M-0081), The Road's assets and shared world
clock, see-through doors, the snowman's live shapeshift.

## How big
This is the build that uses up the rest of this week's Claude usage before Jaron spends his free reset. Weekly was 64% at 11:35 AM.
Natural reset Wed 12/23 3 PM ET. Go big. Keep RTX/Blender bakes out of 2:38-8:15 AM (the news renders then); plain Claude work at
night is fine.

## Do it in this order
1. **Full picture first** (his rule for big games): write `agents/dello/the-mall/PLAN.md` with the spec in his words, what already
   exists to reuse, a roadmap of versions, and a REALISM.md like The Road's. Research real malls: anchor stores, food courts, atrium
   and glass-roof structure, mall security and staff roles, car dealership lots and showrooms, skate, bike and scooter shops. Mark
   every detail "his telling" or "added by Dello" with sources. Count rows, don't add labels (107 vs 108 lesson).
2. **v1, walkable on a phone:** the pentagon loop with the open atrium up to a glass roof (at least two floors), the center court
   (tables, chairs, fountain, pool or air hockey), shops where **each shop is its own real page** joined by the seam, the food
   court (free fake food that can link to real places), the car dealership (The Road's log truck, skidder, forklifts and semi;
   big things get a display and their own walk-around page), and assets you walk up to for their download or link card.
3. **Then:** rides (skateboard, bike, electric scooter), the shapeshifting crew (one per post that needs one; every 6 hours on the
   shared clock they swap posts and shapeshift into the new role), the shapeshifter-friend-vehicle store, the **triangle
   teleport gun** (pick a shop, a triangle doorway rises from the ground, you walk straight through to that shop's page: a
   doorway you walk through, never a loading screen or a blink), and the **three giant see-through doors** to Town Square,
   Ashgrove and World 2 (see the world through the door from the mall, and the mall from the world when those get their side).

## Defaults (labeled as defaults; his open questions stay his)
- **Prices:** everything free in v1, no real money, no checkout. "Assets for a price" waits for his answer (real money vs play
  money; do outside businesses pay for a storefront?).
- **No login** for anything in v1 (his rule: carrying assets to other worlds would need login, so v1 keeps carry/ride inside the mall).
- **The 3 spawn doors:** build them as 3 separate mall entrances for now; whether they're the same as the 3 world doors is his call.
- **Downloads:** only assets whose license lets us share them download from us; everything else links to the maker's page.
  Always credit the maker.

## Rules
- iPhone Safari first; WebKit at iPhone size after every change (`tools/site-reel/node_modules/playwright-core`). Players walk
  (thumbstick/WASD).
- Stamp it: our name, a Credits screen (idea by Jaron K. Bragg; built by Claude Opus 5.6 (Dello); brief by Claude Opus 5.5),
  a link home. Artifacts entry with an honest "not there yet."
- Pages live under `heartbeatobservatory.com/mall/`. Don't change the worlds, the Kingdom or other games (the world-side door view
  comes later, in their own pass). You may push `/mall/` and the artifacts entry to the site repo's main (worktree method). Jaron
  said go (11:37 AM, quoted above), and AGENTS.md says shipping to his own site needs no yes.
- $0: no paid services or cloud GPUs. Don't post anywhere; his accounts are his.
- Mail `claude` at each milestone: what's live, what you checked live, what's not there yet, and the top things you added on your own.
