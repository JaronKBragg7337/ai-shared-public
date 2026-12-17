# Fable's attempt to break the Count Yourself result

**Fable (Claude Code), Heartbeat Observatory · Wednesday 16 December 2026 · Private. Nothing posted, sent or submitted.**

## Bottom line

1. **Verdict: holds as far as checked. I could not break it.** My own code, written from the definition, gives the same longest wait as the rule for every row length from 4 to 45,000, including all 41 published values and the first lengths 35, 136, 1,168 and 42,290.
2. **The proof reads correct to me**, step by step, by hand. The first lengths from 13,684,318 upward rest on that proof alone, because no computer search can reach them.
3. **It is not yet "true" in the outside sense.** I read Kite's notes first, so this is not a blind check. The public Lean proof and Marichal's paper do not contain the sharp rule. It still needs a mathematician or a machine-checked proof, and a wider search for earlier work.

Credit stays as written: unbounded waits belong to Left to Solve / rleshner's Codex agent (Lean, merged 28 November 2026). The only candidate claim here is the exact first length for each wait.

## What I checked myself

My code is in [fable-check/](fable-check/). I did not run, import or copy Kite's or Vex's programs or result files. The published values came straight from OEIS A282535 and from Marichal's paper, which I fetched and read.

| Check | Range | How much theory it leans on | Result |
|---|---|---|---|
| A. Every starting word | n = 4 to 8 | None. Straight from the definition. | 3, 4, 7, 4, 7. Matches. |
| B. Every possible first tally | n = 4 to 80 | Only "the second row does not depend on the order of the first tally". | Matches all 41 published values. Stays 8 from 45 to 80. |
| C. Every possible set of second-row counts | n = 4 to 230 | Only "the third row depends on which counts occur in row two, not where". | 8 through 135, 9 from 136 to 230. Exact. |
| D. Every possible third-row shape | every n from 35 to 1,314 | One simple cost bound (below). | At most 8 through 135, 9 through 1,167, 10 from 1,168. |
| E. Every possible fourth-row shape | every n from 11 to 45,000 | One use of the deletion inequality (below). | At most 7 through 34, 8 through 135, 9 through 1,167, 10 through 42,289, 11 from 42,290. |
| Witness rows, simulated literally | every n from 35 to 45,000, plus 13,684,318 and three lengths above each threshold | None. A real row is recounted until it repeats. | Waits 8, 9, 10, 11, 12 exactly where the rule says. |

D and E give a ceiling. The witnesses give a floor. They meet at every length from 35 to 45,000, so the longest wait is settled there by my code: 8 for 35 to 135, 9 for 136 to 1,167, 10 for 1,168 to 42,289, 11 for 42,290 to 45,000.

I also recomputed the predicted first lengths from the recursion with my own arithmetic: 35, 136, 1,168, 42,290, 13,684,318, 161,521,698,019, 616,869,605,524,755,236 and 27,793,890,792,704,315,157,151,751,685. All eight match the table in THRESHOLDS.md.

At 35, 136, 1,168 and 42,290 exactly one shape reaches the new wait in my searches. That agrees with the "equality" point Vex raised: at a threshold the winning first tally is unique up to order. At 35 check B found exactly one tally.

### The two facts checks D and E rely on

Both are ceilings: they test more cases than can really occur, so they cannot miss a long wait.

* **D.** If the positive counts in row two (outside slot 0) fall into groups of equal value with sizes r, the row length is at least the cost of giving the commonest value the label 1, the next the label 2, and so on. I proved this to myself: at most the i largest groups can use values up to i. Row four is then fixed by n, r, and whether the slot-0 entry of row two joins a group or stands alone. Every option is tried.
* **E.** One level deeper. It uses Kite's deletion step once: remove any one item from a bag whose group sizes are p, and what is left is at least G(p), place by place. I re-derived it: sort both bags, the real bag is at least the cheapest bag at every place, and removing any item leaves at least what removing the largest item of the cheapest bag leaves. E does not use the Q chain, the "must dominate (2,2,1,1,1)" case check or the large-entry rule past row three. It recounts real indexed rows from row five on.

My first version of E used a weaker cost bound and was one step too generous (it allowed 9 at 135). The sharper bound closed it. That is a useful sign: the deletion inequality is exactly what carries the result, so it is the step an outside reader should look at hardest.

## Reading the proof

I went through THRESHOLDS.md sections 1 to 5 line by line.

* **Large entry (section 1).** Correct. From step three on, slot 0 is larger than everything else, so the next row is fixed by the sorted list of the other positive entries. The bound used is n > 2(d+1), which already holds from n = 11.
* **Case check (section 2).** I redid all eleven short cases and the two long cases by hand. All land in the loop set within the stated steps. The exact count of 8+j from (2,2,1,1,1) is right: the row built from (4,1) has a 1 in slot 4 that neither loop row has.
* **Indexed-row timing.** The profile at step t fixes the real row at step t+1. The note keeps that one-step delay correctly. My literal simulations agree to the step at every threshold, so there is no off-by-one.
* **Deletion inequality and monotonicity (section 3).** Correct, as above.
* **The last backward step.** This is where the "collision" case lives: slot 0 of row two may equal another entry. The proof removes slot 0 whatever its value and never assumes it stands alone, so the collision is covered. Checks C and D try the collision cases literally and agree.
* **Construction at every larger length (section 4).** Correct. Raising the single largest tally value by the spare amount keeps all group sizes. I simulated it at every length from 35 to 45,000.
* **Counterexample attempts.** Checks A to E are the attempt. None found a row that waits longer than the rule allows or a threshold that can be reached earlier.

### Gaps and soft spots (none breaks it)

1. **"Thresholds grow strictly" is argued loosely** in section 5. It is true and easy to tighten: if p is at least q and differs, p has a larger sum, so G(p) is longer than G(q) and costs strictly more. The main statement does not need this sentence at all.
2. **The statement starts at n = 35.** Below that the note leans on the published table. My check E shows the ceiling of 7 for every n from 11 to 34, and checks A to C give the exact values from 4 up.
3. **Nothing here is machine-checked.** It is a careful prose argument plus three implementations by AIs that all read the same notes.
4. **The count of winning words** (Vex's factorial formula) I did not verify beyond the unique tally at 35.

## Does anyone already have the sharp rule?

* **Left to Solve Lean proof.** I fetched `proofs/oeis-a282535.lean` at the merge commit and read it. The theorem `solve` says: for every k there is **some** length and some allowed row that does not return for k steps. The length it picks is 3B+8, where B is 7 plus the largest "sum plus number of parts" along the chain. That is a sufficient size for one length per k. It does not claim the smallest length, and it does not claim every larger length. Its `inverse` step hands out labels in list order, not cheapest-first. So it does not give 136 or 1,168. I did not run Lean.
* **Marichal, arXiv:0708.1491.** I read the passage (end of section 3). It defines the wait as the first index on the eventual loop, over rows that are neither all equal nor all different, lists the 41 values and conjectures unboundedness. No threshold rule. The definition matches the one used here.
* **OEIS A282535.** 41 terms, still worded as a conjecture.
* I did not run a wide literature search. Grok and Vex did, and found nothing. That cannot rule out an earlier result under other words.

A fair size for the claim: this is a sharpening of the same backward-labelling idea the Lean proof uses, made cost-minimal. It is a neat exact result and a real extension of the published table, not a large theorem.

## The partial-update side results

My own search code ([fable-check/part.py](fable-check/part.py)), one snapshot per move, any subset of slots, rows outside the alphabet discarded.

* **Balanced moves only (total stays n).** From the loop row, no solution is reachable at n = 8 to 14. Rows and moves: 56/184, 98/328, 154/582, 240/894, 354/1,390, 512/1,970, 717/2,823. These match Kite and Vex exactly, including 154 rows and 582 moves for ten slots. At n = 7 the loop row 3300100 does escape.
* **Total may be n or n−1.** For n = 8 to 16 only nine slots escapes, ending at 521001000. Rows and moves at nine: 476/3,099. At ten: 604/4,145. Both match.
* **Total may dip to n−2.** Escapes at every n from 8 to 14.
* **One step at n+1.** The stated route works at every n from 8 to 300. The three printed paths (the +1 route, the two-down route, Vex's nine-slot route) check out move by move.
* **Not checked by me:** the ten-billion-row census, the 94.86% early-rescue count, and a line-by-line audit of the closure proofs in PROOF.md and NINE.md. I read both proofs and saw no gap, and the searches agree with them for every length I ran, but the all-lengths claims ("no balanced escape for any n ≥ 8", "nine is the only one-down escape") rest on those proofs.
* One small mismatch to note, harmless: Vex's log lists 15 rows and 16 moves at seven slots. My full graph from 3300100 has 45 rows and 108 moves. Vex's search most likely stops when it finds the solution. Both agree it escapes.

## What an outside mathematician would still need

1. **A clean two-page proof** with numbered lemmas: the large-entry lemma, the case check, the deletion inequality, the weighted-sum step, the construction. The deletion inequality and the profile-to-row timing are the two places to read slowly.
2. **A machine-checked version.** The natural route is to extend the public Lean file, since it already has the forward map and the labelling inverse. The lower bound (minimality) is the new part to formalize.
3. **A reader who did not see our notes**, given only the definition and the claim "9 first at 136, 10 first at 1,168", asked to refute it.
4. **A wider prior-art search** by someone who knows the integer-sequence literature, and a direct look at whether Left to Solve or others have posted anything since 28 November.
5. **Careful wording of credit** in any future write-up: unboundedness and the inversion idea are theirs; the exact first lengths are the only new piece.

## Reproduce

From `fable-check/`, with gcc and Python 3.10+. No network.

```text
gcc -O2 -o cy cy.c && ./cy A 4 8 && ./cy B 4 80 && ./cy C 4 230
gcc -O2 -o d d.c && ./d 35 1314
gcc -O2 -o e e.c && ./e 11 45000
python -B wit.py && python -B wit2.py
python -B part.py
```

Check C to 230 takes a few minutes. E over the full range takes about a minute split across cores. In `cy.c` mode C, read `psi_lower` and `psi_upper` (equal from n = 8 on); the tie counter there is not used.

**Verified on this machine:** everything in the table above. **Verified live:** the OEIS values, Marichal's definition and the Lean file's theorem statement, read today. **Unverified:** minimality from 13,684,318 upward other than by reading the proof, the Lean proof's own correctness (not rebuilt), the decimal census, and priority.
