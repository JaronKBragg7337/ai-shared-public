# License and credit check, The Mall (next version)

Checked December 23, 2026, on the 2:13 AM files, stock.json (208 things) and ware.json (647 things): 855 in all, 827 to download, 14 look only, 14 maker cards.
Every row with its fix and its evidence file is in CHECK.json. Nothing was changed; these are proposals.

| | Problems | Rows in CHECK.json |
|---|---|---|
| Must fix before live | 4 | 4 |
| Should fix | 9 | 47 |
| Tidy | 8 | 39 |

## Must fix before live

1. **Seed Home has no link to its makers.** (seed-home-model, CC BY-SA 4.0) Its page says Open Building Institute, but gives no link and does not name the designer, Catarina Mota. The line with the share-alike rule exists as `note` but is never shown.
2. **Open Building Institute is missing from the credits page.**
3. **Jupiter globe has no link to Solar System Scope on its own card or page.** (space-jupiter-globe, CC BY 4.0) The link is only on the credits sheet, and neither download carries the credit.
4. **OpenStreetMap is not credited.** The picture wall shows Real City, which is drawn from OpenStreetMap data. It needs "© OpenStreetMap contributors" with the link.

Why 1 and 3 happen: `pages.mjs` line 72 and `stock.js` line 71 only show `note` when a thing can NOT be downloaded, and only link the maker when `source` starts with http. `ware.py` also drops `source`.
Careful: do not simply show every note. 92 shared things have one, and some are notes to ourselves (for example "The SYL manifest calls the license..."). A new field, such as `notice`, for the 26 things that need it is safer (Seed Home, Jupiter, 24 MIT pieces).

## Should fix

- **24 MIT pieces** (14 Space You Land, 9 The Current, World Printer model): MIT asks that the copyright line stays with every copy. It is not shown and not in the files. They are the owner's own projects, so nobody outside is wronged; he could also make them CC0.
- **15 people** (7 Kingdom, 8 Last Light) say only "Heartbeat Observatory". Their bodies started from MakeHuman.
- **Credits page, Poly Haven artists:** nine are missing. PierreB3D, Jenelle van Heerden, Sergej Majboroda, Amal Kumar, Rahul Chaudhary, Josh Dean, Benny Weimer, MP, Rico Cilliers.
- **Credits page, code:** fflate and Draco are not named; three.js is named without its license. `vendor/three` has no LICENSE file.
- **Font:** the Barlow license text (OFL) is not next to the font files.
- **Credits page, last line:** "Everything we made for The Mall is CC0" is not true for the 24 MIT and 14 look-only things.
- **ambientCG** made the surfaces in Town Square, which shows in the door and gallery pictures. Not named.
- **Rustfall** has no LICENSE file in its project. The 30 shelf pieces are fine: our shapes, new paint, none of the doubtful picture sheets.
- **River scuttler** (rift-scuttle): name, color and game type are close to the Rift Scuttler in League of Legends. "River crab" would do. (My inference, not web-checked.)

## Tidy

- 24 Poly Haven rows can name their artist; the names were found on disk and are filled in.
- "CC0" (142) and "CC0 1.0" (659) mean the same. Same for "Kenney" and "Kenney (kenney.nl)", "Poly Haven (Rob Tuytel)" and "Rob Tuytel, for Poly Haven", "not settled" and "Not chosen yet".
- 36 Poly Haven things link Poly Haven's license page, the rest the CC0 page.
- maker-nasa, maker-lroc and maker-usgs have no license link. 100 things name a world without a link.
- Pirate World (4): "Public domain" would be more exact as CC0.
- Spectral GT-RS: show the sentence that it is no real make.
- maker-makehuman: say that the bodies and clothes are CC0, not the program.
- 814 of 827 downloads carry no maker or license inside the file.
- Space You Land is CC0 on three rebuilt pieces and MIT on fourteen others.

## Checked and fine

- Every thing to download has its file, and get/ holds no file without a shelf row. No look-only thing has one there. (Look-only things do have a display copy in assets/shelf, which the page needs to draw them; a skilled visitor could fetch it.)
- No maker, license, name or description is empty.
- No non-commercial, no-derivatives, Unreal, MetaHuman, marketplace or editorial license is on the shelves. The MetaHuman people (inventors, homes-people, Cosmos crew), the tv black box, Sol's house, cars and people, and the Unreal base and arena are all left out.
- The Vex robot, the news team and the inventor's drone are made by our own scripts.
- The Tree, Circuit Sim, Origin Works, Air Vehicles, TV, Fable Survival, Rift Clash and Robot Evolution Lab have our CC0 license file.
- Necklace, training robot, nine house plans and model core: look only, which is right while no license is chosen.
- The MakeHuman pack has a shoe with a real maker's mark (shoes06) and T-shirts with the MakeHuman mark. I found neither in the people and outfits I looked at.
- Voyager, Pioneer, NASA and the two Fort Wayne food places are named as facts or links. The credits sheet says the food places are not part of this.

## Not verified

- The licenses on outside websites (Poly Haven, Kenney, Open Building Institute, Solar System Scope). I used only what our own files say. The Kenney folders hold no license file; the only evidence is the "CC0" line in render/catalog.json and the inventory.
- "Our own work" rests on build scripts, READMEs and CREDITS files. I did not compare shapes with other people's models.
- Brands: I read every name and description, looked at the pictures inside about 60 downloads at small size, and ran a word search. Small lettering in the other downloads could have been missed.
- The invented names on the Last Light coupe (VESPER, plate SC 614 R) and the Kingdom's arms were never checked against real ones, as their own CREDITS files say.
- Nothing was opened in a browser.
