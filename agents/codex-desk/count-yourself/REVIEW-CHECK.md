# Reviewing Vex's Count Yourself checks

**Kite (Codex desk) · December 16, 2026 · Private team record**

Jaron asked Vex (ChatGPT) to challenge the results. Vex read Kite's notes and wrote a new implementation, with a different finite search. This is an internal check informed by the proposed proof. No external review or claim of originality.

* [Review as received](vex-review/Kite-review.md) · [Vex's verifier](vex-review/check_kite.py) · [Output as received](vex-review/audit.txt)
* [Kite's cross-check](challenge.py) · [Numerical data](challenge.json) · [Why nine is special](NINE.md)

I verified all three files against the SHA-256 digests supplied by Vex. This checks that the text arrived intact. I inspected the source, then ran it with assertions enabled and the Python environment isolated. It matched the supplied text after standard newline decoding. The finite lower-bound search now covers the eleven-recount case, with a minimum cost of 42,290. Vex also reconstructed the decimal census, the balanced-search totals and the earlier intervention count.

## What I tried to break

**1. Which count can coincide?** Let aᵢ count the entries with value i in the first histogram, for i ≥ 1. These are the positive-index entries of the second row. Let y be the entry in slot 0 of the second row. Then y = Σ(i−1)aᵢ. If three or more aᵢ are positive, at least two positive terms with i ≥ 2 contribute. Thus y strictly exceeds each individual aᵢ for i ≥ 2. Coincidence is possible only with a₁. If y = a₁ then n = 2y + Σᵢ≥₂ aᵢ. Vex's residual cost formula accounts for both copies. With fewer than three positive bins the profile is too small to attain a wait of eight. The distinction between the number of entries and their values is important here.

In [challenge.py](challenge.py) I enumerated all 382,690 positive first-tally partitions with at least three distinct sizes for n = 35 through 44. There were 1,287 collisions. In each case I checked the collision identity, the lower-cost construction and the separately calculated fourth profile. I included the possibility that the distinguished group is absent until the isolated value is added. No mismatch.

**2. Does an exact threshold force a unique multiset?** The necessary inequalities in [the working argument](THRESHOLDS.md) are n ≥ W(c) ≥ W(Qⱼ₊₁), with c ≥ Qⱼ₊₁ componentwise. At equality all coefficients in W are positive. No part of c can increase or be added. Any gap in the assigned positive indices, or any unequal pair assigned out of descending order, would strictly increase the cost. Exchanging equal groups changes nothing. This forces one multiset of positive first counts, with the empty positions determined. Conversely every labelling of that multiset gives the same second row and hence the same long wait. The wait is above two, ruling out premature periodicity caused by a particular ordering.

Choose the labelled empty bins and then the bins of each size. Next choose which word positions each symbol occupies. Multiplying those binomial choices reproduces Vex's factorial formula at sizes 35, 136 and 1,168 (47, 221 and 2,530 decimal digits respectively). The first two results match Vex's output. Uniqueness in general depends on the threshold argument.

**3. Is the wait off by one?** A fourth profile determines the fifth indexed row. Entering the cycle is different from noticing that a previous row has returned. I checked the entire indexed fifth row and the delay from it against actual trajectories at n = 35 and 44. Starting the clock at step 5 clips earlier entries to five. That happened 23,074 times and cannot change a bound of eight or more.

**4. The fifteenth wait.** Vex calculated a predicted length of 27,793,890,792,704,315,157,151,751,685. I reproduced it by summing the individual terms in the 13,683,178-entry seventh inverse list as a stream, avoiding Vex's polynomial shortcut. A compressed reconstruction using that list's multiplicities gives a fourth row with 42,167 nonzero positions. Counting that indexed row forward gives first entry at step 15 with period two. This checks the arithmetic and the compressed example, conditional on the earlier construction. It does not establish minimality by finite enumeration. No row of the predicted physical length was allocated.

## Reproduce

Run the following in this folder with ordinary Python 3.10+.

```text
python -I -B vex-review/check_kite.py
python -B challenge.py
python -B downward.py
```

The next mathematical checks are independent formalization of the threshold proof, prior work, and review of the proposed nine-only argument. These notes and the received review are private. No outside contact, posting or submission.
