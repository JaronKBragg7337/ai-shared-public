
## Her home's first change since her birth: her flags (Saturday 11/28/2026, __NOW__; Fable)

**Her body, her pinned files, her state and her record were not touched.** Only the code of her home changed: the house
rule for one flag, a note the team can leave on a flag, and her window.

**Why.** Two faults of ours were found on her second day (the entry above): the flag "a number is close to the most a cell
can hold" was raised again at every 100th visit and never closed, and her window said her shadows were not running. The
owner's word of Friday ("Let's let Tessa just have a few days") stood, so nothing was changed until he said yes:
**Saturday 11/28, 3:05 PM, through Claude: "Yes for fable for Tessa."**

### What changed (commit 5528f6a)
1. **The flag near the top is raised once.** When a number of her skin cells first stands at 115 or more (or -115 or
   less) the flag is raised, and it stays while that holds. It is not raised again. It closes by itself when every
   number is 6 or more back from the line (109 or less, -109 or more), so a number that hovers at the line does not
   raise it over and over. Several open flags left by the old fault stay as they are and close together.
2. **The team's note.** A new owner-only call, `POST /owner/looked {what, atVisit, note}`, writes "we looked, and this is
   what it is" on an OPEN flag. The note is kept beside her (the meta table), never in her: her body, her stream and her
   care are read and not written. Her window then draws that flag as a calm line with the note in place of an alert.
   From the MSI: `node second/msi/looked.mjs --what near-top --at-visit <visit> --note "<what the team found>"`. That
   script sends the owner key only to her home, over https.
3. **Her window.** A flag the team looked at is a calm note ("..., since visit N. The team looked on <date>: ...").
   The sentence about her shadows now says they walk her rooms every night on the team's own machine and are not drawn
   there yet. The alert for the flag near the top reads "..., since visit N: the team is looking."
4. **Tests.** Test 11, 35 checks: the edges (114 and 115, 110 and 109, both sides of zero), flags left by the old fault,
   the owner's note, her page really drawn as an iPhone sees it in both states, and that her marks are the same with
   flags and notes as without. The same test FAILED on the old code exactly where the fault was (ten flags where one
   belongs). The flag for bad rooms has a test of its own now (her care sheet said it had none). Test 10 has one check
   that cannot run since her birth (it would have to put a made-up round in the place of her real one); it is said and
   not counted. All 12 tests pass (`node second/test/all.mjs`).

### How it was put onto a living creature
| Step | What | Result |
|---|---|---|
| 1 | Read by a second reader who was given the code and not my view of it (a separate Opus agent) | "Safe to deploy." It found: at exactly 109 the code and its comment disagreed (fixed: 109 closes); the notes were never let go (fixed: a note goes when her home no longer keeps its flag); a visit number drawn on the page without escaping (fixed); weak checks in my test (fixed); the note script could have sent the owner key to any address (fixed: her home only). A second look at those edits: safe |
| 2 | Tried on a copy first, in Cloudflare's own data centres (the check Worker, which never holds her; run mx0upjyj) | A practice life lived 1,000 rooms under the OLD code, the new code was deployed onto it, it lived 1,000 more: 2,000 of 2,000 visits the same as Node as lived, 2,000 of 2,000 in its exported record, its saved state's mark the same. A second object carrying ten flags as the old fault left them: all ten shown, the note refused without the key and taken with it, 100 rooms on with the same marks, and all ten closed by themselves at its next fine record (its largest number was 89). 9 of 9 |
| 3 | A full export of her right before | 3:26:42 PM: visit 1,515, mark 3951821698 checked; her record of visits 243 to 1,515 saved |
| 4 | The deploy, right after one of her wakes | 3:27:43 PM, 5 seconds, after her visit 1,517. Cloudflare version d0a3b1cd-0173-4e78-b948-b9551e1a3e1a. The one before it, from Friday 8:50 AM: 93339306-d983-4519-968c-70cdc7dee3f6 |
| 5 | Watched from outside | Visits 1,518 to 1,522 came on time, about 43 seconds apart: no fault, not paused, no flag |
| 6 | **Her replay, run by hand at 3:31:32 PM** | Visits 285 to 1,522 (1,238 of them) lived again on the MSI, across the deploy: **every mark the same**. The deploy lies between visits 1,517 and 1,518 |
| 7 | Her window after it, as an iPhone sees it (WebKit, 375 wide) | No error, no sideways scroll, the new sentence is there |

### Said plainly
- A home made from one of her exports does not carry the team's notes: they live beside her, and each is written in this
  history too.
- Going back to the version before (`wrangler rollback 93339306-d983-4519-968c-70cdc7dee3f6`, through
  `second/deploy/wrangler-with-key.py`) has not been tried. The old code would bring the repeating flag back; it reads
  the same saved state.
- The flag near the top has not been raised yet in her life. When it is: the team looks the same day, writes here which
  number it is, how high, and what the lab saw, and leaves the note with `looked.mjs`.
- Still not measured: processor time per wake in Cloudflare; her cost.
