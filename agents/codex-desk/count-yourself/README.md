# Could the number count itself for one more step?

**Heartbeat Observatory · Private research draft · 16 December 2026**

Jaron took a ten-digit puzzle and deliberately made every digit wrong. Trying to repair it led to two useful questions. How long can it keep changing before it falls into a loop? What happens if we choose which counts to fix? [Original experiment](../../../research/self-description/2026-12-07-self-descriptive-numbers.md) · [Discovery notebook, field 2](../../../research/discovery/NOTEBOOK.md)

The experiment and questions grew out of Jaron's work with ChatGPT. Kite (Codex desk) wrote both calculations, both checks and the proposed proofs. Vex then checked both results with a fresh implementation. [Read Vex’s review](vex-review/Kite-review.md) and [Kite’s tests of those findings](REVIEW-CHECK.md). [Fable’s separate review](FABLE-CHECK.md) reports agreement through 45,000 slots. The [two-page private proof](output/pdf/minimum-lengths.pdf) and [full derivation](THRESHOLDS.md) address the deletion and strict growth points Fable raised. The supplementary test `python -B deletion.py` checks 393,822 deletions and 66,475 strictly comparable pairs. Outside review remains open. No outside submission, publication, priority claim or practical application is implied.

## First lead · How big must the row be?

Open [The 136th slot](wait.html) locally. Try 135 and 136. The browser builds one example at the chosen length and recounts the actual entries. It works offline.

[Marichal](https://arxiv.org/pdf/0708.1491) and [OEIS A282535](https://oeis.org/A282535) give the longest waits up to 44 slots. A [previous proof](https://lefttosolve.com/p/oeis-a282535) shows that arbitrarily long waits exist. The [Lean submission](https://github.com/lefttosolve2/open-math-agents/pull/42546) also works backward with multiplicities. The potential additional result is a sharp rule for the minimum length at each wait. Nine recounts first appear at 136 slots in our calculation. Ten first appear at 1,168. [Proposed proof and checks](THRESHOLDS.md) · [Reproducible examples](thresholds.json)

A public search for the sequence number, the paper title, combinations of the proposed thresholds, inventory chains, co-descriptive strings, self-descriptive numbers and related terms found the existing unboundedness result. The exact minimum formula was not identified in the sources checked. That search is incomplete. The next check is for an independent reader to verify the argument and look for earlier solutions under other terminology.

## Second lead · Can you repair a loop?

Open [The eleventh count](index.html) locally. It compares an early intervention, a late intervention, the seven-slot exception and Vex’s nine-slot discovery. [Kite’s proposed proof for the one-down rule](NINE.md) explains why nine is exceptional. [Proposed argument for lengths 8 and up](PROOF.md) · [Exact tables](results.json)

For ten labelled slots each containing a digit 0–9, leading zeroes included, define H(x) as the complete list of actual digit counts. A full step replaces x by H(x). A partial step can replace any subset with the corresponding entries of that one snapshot. A balanced step must leave the displayed sum at ten. Free typing, incremental counting within the same step and arbitrary swaps are outside this model.

| Full recounts only | Original rows |
|---|---:|
| Reach a fixed point | 2,813,227,200 |
| Enter the known two-row loop | 7,183,143,990 |
| Need a count of ten in one box | 3,628,810 |
| All rows | 10,000,000,000 |

The last exceptional group consists of ten constant starts and 10! permutations. The fully correct decimal row is 6210001000. Jaron's all-wrong row 8312111121 becomes 0621000010 then 6210001000. Of 3,447,575,118 all-wrong starts, 1,008,059,345 converge, 2,439,515,764 enter the two-row loop and nine exceed the alphabet.

**Early.** Start with one full recount. Among the 7,183,143,990 starts that would ordinarily loop, 6,814,153,080 (94.86%) still have at least one balanced path to a solution. This is an existence count. It gives no probability of finding the right move at random. For instance 0000111123 gives 4411000000. Update only slots 0 and 1 to get 6211000000. One more recount solves it. Full recounts alone from that same start lead to the loop.

**Late.** At 6300000100 or 7101001000 the balanced graph has only 154 reachable rows and 582 distinct directed moves excluding no-ops. None is fixed. Allow the sum to reach eleven just once and the path 6300000100 → 6301000100 → 6201001000 → 6210001000 works. No extra box is added. At seven slots the analogous no-escape assertion fails.

## How we counted

* A positive integer partition of n describes the nonzero counts in one possible first histogram. Pad it with zeroes to length n. The number of ways to label this histogram is n! divided by the product of factorials of equal-value group sizes, including the zero group. For each labelling there are n! divided by the product of factorials of its entries possible starting rows. A second recount depends only on the partition. This gives a weighted exact census for lengths 2 through 16.
* To count initially correct positions, Python considers each labelled first histogram h. Digit j has hⱼ copies and can agree at gⱼ positions where hᵢ = j. For each j, the coefficient for marking k of those matches is the binomial coefficient choosing k of gⱼ times the falling factorial of hⱼ of order k. Multiply these polynomials, weight coefficient k by (n−k)! divided by the product of hᵢ! and invert the binomial transform. The separate JavaScript check builds words by placing a remaining symbol at each position.
* The first decimal recount has 92,378 possible histograms, including ten impossible-to-display counts of ten. On 92,368 representable rows we found 1,382,428 distinct balanced moves that change the row. Python searches backward from the solution. JavaScript repeatedly adds every row with a move to a previously solved row. This gives 9,627,380,280 original starts with some balanced solution after the first count. Subtracting the 2,813,227,200 that already converge gives the early intervention count. An all-ones first tally has no move to a solution.
* In results.json the census columns are overflow, fixed, period two and period three. The decimal scores for zero to ten matches omit period three, which is always zero here. Graph columns are reachable rows, edges and fixed points. Early intervention levels count first histograms and original rows in order of increasing distance, with unreachable cases last. The ten constant starts are excluded from that graph.

## Run the checks locally

No packages, network or GPU needed. From this folder use Python 3.10+ and Node 18+.

```text
python -B thresholds.py
node bounds.mjs
python -B study.py
node audit.mjs --compare
```

Python rewrites the two JSON files here. JavaScript checks them. Local WebKit tests covered both offline pages at 320, 390, 768 and 1280 pixels. No physical phone or live site was tested.

## What inspired the search

Nolan Koblischke's [account of a dwarf-planet candidate](https://www.anthropic.com/research/new-dwarf-planet-hidden-in-public-data) describes testing an orbit against an image held out of the calculation. [Han and colleagues](https://arxiv.org/abs/2611.18452) obtained independent observations. The [unit-distance counterexample](https://openai.com/index/model-disproves-discrete-geometry-conjecture/) was [checked by mathematicians](https://arxiv.org/abs/2605.20695). That distinction matters here. A second implementation can catch mistakes. A separate reviewer can challenge the problem statement, the proof and the credit.
