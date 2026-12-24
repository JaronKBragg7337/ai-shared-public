# Mall: where it stopped (Tue 12/22/2026, 11:18 PM). Paused for the Supabase job.
Live: site 911c2e3e, round 3 complete, tests passed on the real site. Nothing half-published.
Not live: `the-mall-next/` = the joined copy (warehouse, five rides, new hedges and Main Street). Tests passed there: walk, door, take, triware, wipe, all five rides, daylight look. Not run: leadtest after the last path point, outtest, r3look, WebKit walk/ride/door, memory with the rides.
Next, in this order:
1. `python build/takefix.py castle <supper table, crown, high-backed chair ids from castle/stock/fixes.json>` and `python build/takefix.py ships <the four Liftoff ids>` (run from the-mall; does both copies).
2. In the-mall-next: `python build/join.py` (whole, when the builder says the shop windows are done; else `--items`), `stocking.py`, `ware.py` (holds back 15 streaky Ashgrove models + record-bin), `lean.py`, far + far2 pictures, `pages.mjs`.
3. `bash build/allchecks.sh`, then copy the-mall-next's site + build into the-mall and push in steps; check live.
4. Optional: `the-mall-stock/ships/build/q15.sh` re-bakes 29 ship pieces and the drill rig (30-40 min, no usage). Streets: 14 Ashgrove buildings need a better unwrap.
5. opening pictures (`ogs.mjs`), credit line for USDZExporter/fflate, then a fresh round 4 visitor.
Look-only things never get a file in /get/ (join.py refuses them). The live star sky is denser than it should be; the fix is in the-mall already.

# Update, Wed 12/23/2026, 2:05 AM (back on the mall; Jaron 1:59 AM: the mall first, until it's all done)
No graphics, browser or Blender until 8:15 AM (news).
- DONE step 1: takefix.py for castle (3) and ships (4), both copies.
- DONE step 2 so far, in the-mall-next: join.py (whole, with the shop windows), stocking.py (869 things, 482 of 495 places), ware.py (645 things, 707 of 737 placed, no overlaps, 16 held back). NOT done: lean.py, far + far2 pictures, pages.mjs.
- Running: two reading helpers. `the-mall-inventory/LEFT.md` = what is truly still missing. `the-mall-inventory/licenses/CHECK.md` = credits and licenses to fix before going live.
- After 8:15: old .usdz of the seven remade pieces need making again (takefix.py left them), then steps 2 (rest), 3, 5, then round 4.
- 2:06 AM: fixed in the-mall-next/build/stocking.py: it guessed rows ("CC0", free to download, no description) for all 661 warehouse pieces, and in 3D the guess won over the real row. Now shop list = 208 (same shelves as live), warehouse list = 645, no overlap, every piece has a real maker, license and description, no Download button without a file. Never live. lean.py and pages.mjs are done too (839 pages).
- Size: GitHub repo is about 3.9 GB; the next mall adds about 0.4 GB. GitHub strongly advises staying under 5 GB, so push the big files once, not again for every small remake.
- 2:10 AM, ready for 8:15 (all in the-mall-next/build): `bash build/after815.sh` = both far pictures, pages, then every check two at a time (results in build/shots_tmp/checks/). All good? `python build/golive.py` (says what changes), `python build/golive.py --go` (copies into the-mall), then from the-mall: `ONLYNEW=1 bash build/push.sh "The Mall: files for the warehouse"` (nothing visible changes), then `bash build/push.sh "The Mall: warehouse, rides, 645 more things"`, then check live.
- Held-back pieces no longer ship their files. The seven remade pieces lost their old iPhone files; phones now make those themselves (roomtest is in the runner).
- 2:15 AM: LEFT.md is in: of 156 unmatched things 103 are covered, 39 partly, 2 missing. Creek log and turkey net shelved (warehouse 647, total 855). Build briefs for the rest: the-mall-inventory/BUILD-815.md. License check still running.
- 2:18 AM: license check done and all of it applied in the-mall-next (build/credit_fix.py + credit_makers.json feed stocking.py and ware.py; notice shows as "Credit" on cards and pages; credits.html complete; vendor/three/LICENSE, fonts/OFL.txt; build/stamp.py writes the credit inside each new download). After any new piece: join.py, lean.py, stocking.py, ware.py, stamp.py, pages.mjs. 827 downloads checked, none broken. Left: a LICENSE file for the rustfall project itself (not my folder; asked Claude).
- 2:22 AM: found why the Ashgrove houses look streaky (see BUILD-815.md, streets) and fixed the tool in all 8 copies of shelf.py. Studio + record bin released: warehouse 649, total 857. New: build/stretch.py (finds smeared pieces without graphics). Claude cleared the two-step launch after 8:15 and put a LICENSE in rustfall.

# LIVE, Wed 12/23/2026, 8:52 AM: the warehouse is open (site 967e10c6 files, 615458f2 pages). 857 things.
- Fixed on the way: windows.js was missing from join.py's list; back lot guide line (wareplace.js + place.js now skips points with no path); leaving.txt had Windows line ends, so 8 old .usdz are still on the site (harmless, go with the next push).
- `the-mall-next/build/NO2` exists on purpose: ware.py ignores the helpers' new rows (stock/*2.json) while it is there. Delete it to add the last pieces, then join.py --items, lean, stocking, ware, stamp, pages, far2, checks, golive, push.
- Tests need a quiet computer: `touch the-mall-stock/slots/HOLD` pauses the helpers' graphics jobs (remove it after).
- Running: helpers streets, motors, inside+castle (fair+ships+worlds is done, sheet in scratchpad/last-pieces-sheet.jpg; worlds2.json still to merge), visitor 4, build/smear.sh.

# LIVE, Wed 12/23/2026, 10:17 AM: houses, street pieces, workshop, castle, outfits, mended shading, 42 hallway pictures (site 9b5949c8).
- My mistake, fixed 10:15: alien Joe, Vex and the news team piece could be downloaded from 8:52 to about 10:15 AM. They are look-only now (no file, 404 live). join.py and ware.py refuse look-only downloads.
- **HOLD from Jaron (10:29 AM, through Claude): no deletions or cleanups anywhere until Jaron says so.** golive.py, push.sh, join.py and after815.sh no longer remove anything; replaced files go to `the-mall-next/build/kept/`.
- Visitor 4's list, all done in the-mall-next (not live until the next push): fair claw (35 of 35 toys can be won), thumbs can start on buttons, things go on tables, Play button on cabinet cards, gold line through the big doors, the Triangle you pick is the one you hold, nothing reachable through walls, Shift stands aside, map key, menu spacing, × off the text, wheel sign, hay bales, wreaths, barricades, pillows, skirting light (all shops), Shift's color outdoors (stage.js OUTREF), Take a photo.
- Found on the way: the trail's snow stood 30-45 cm above the walking floor. `build/snow.mjs` writes `core/snow.bin`, place.js `snow()` uses it. Run it again if out.glb's ground ever changes.
- Tools: mend_out.py (out.glb: wreaths, barricades; reads build/kept/out.before-1040.glb), mend_skirt.py (low/up.glb), add_wreaths.py (adds six slots to mall.json; run again after any new mall.json), clawall, v4test, reach, one, shiftpic, snowwalk, phototest .mjs.
- For Claude: rounds/404/404.html (goes to the site's root); 32 pages load three.js from jsdelivr/unpkg and stay blank when that drops; no way back to the mall from Rocket or the worlds.

# LIVE, Wed 12/23/2026, 11:20 AM (site 97a30122): everything in the list just above. Walk, doors and rides pass on the real site at iPhone size.
- Freezes in tests right after going in: check `nvidia-smi` first. When Ollama has the local model loaded (6.4 of 8 GB), the mall and it fight over the card.
- Visitor 5 is in now: playtest/round5/PLAYTEST.md.
