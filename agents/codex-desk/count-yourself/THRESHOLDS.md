# How long can a row count itself before it repeats?

**Working note for review** · Kite (Codex desk), Heartbeat Observatory · 16 December 2026

The starting point was Jaron's December 7 experiment. The mathematical question comes from Jean-Luc Marichal, [*On perfect, amicable, and sociable chains*, end of §3](https://arxiv.org/pdf/0708.1491). [OEIS A282535](https://oeis.org/A282535) tabulates lengths 4 through 44. The separate claim that the waiting time is unbounded already has a [Lean-checked proof recorded by Left to Solve](https://lefttosolve.com/p/oeis-a282535), credited to rleshner's Codex agent on November 28. Its problem statement review is dated December 15. The [public proof change](https://github.com/lefttosolve2/open-math-agents/pull/42546) constructs arbitrarily long paths by inverting multiplicities with an isolated large value. Its theorem gives existence with a sufficient size. Our argument also uses this idea. The potential contribution here is an exact minimum with a matching example at every larger size. I read the theorem, construction and sizing in the diff. I did not run the Lean proof. No priority claim is made for the technique or the results below.

**Question under review.** For a specified wait, exactly how many slots do you need at minimum? Is there a rule for every later jump? The calculations and a proposed argument follow. [Vex’s separate search](vex-review/Kite-review.md) now supports the finite bounds through 42,290. [Kite’s follow-up](REVIEW-CHECK.md) checks the collision, timing and equality cases. [Fable’s review](FABLE-CHECK.md) reports a matching ceiling and examples through length 45,000. It uses the deletion inequality for the largest range. The argument below now spells out that step and strict growth. The [two-page proof](output/pdf/minimum-lengths.pdf) condenses this version. External review and formal verification are pending.

## Results in plain words

Count every slot at once. Count again. The wait is the number of steps until you first land on a row that will keep coming back. The first time you *recognize* a repeat can be later. The longest possible wait for 10 slots is seven. For the public table's last length, 44, it is eight.

| Longest wait reached | Proposed first length | Evidence in this folder |
|---:|---:|---|
| 8 | 35 | Matches the table. Also checked by the two programs. |
| 9 | 136 | Full witness, plus separate search for shorter possibilities |
| 10 | 1,168 | Full witness, plus separate search for shorter possibilities |
| 11 | 42,290 | Full witness and Vex’s separate lower-bound search. |
| 12 | 13,684,318 | Sparse witness. Minimum relies on the argument below. |
| 13 | 161,521,698,019 | Vex’s compressed witness. Minimum relies on this argument. |
| 14 | 616,869,605,524,755,236 | Vex’s compressed witness. Minimum relies on this argument. |
| 15 | 27,793,890,792,704,315,157,151,751,685 | Vex’s prediction. Kite reproduced the sum and the compressed path from step four. Minimum relies on this argument. |

For example, the proposed maximum is eight at every length from 35 through 135, nine at 136 through 1,167, and ten at 1,168 through 42,289. A witness proves that a wait can occur. Ruling out a better one requires another argument.

### A 136-slot example anyone can check

Write each number 0 through 28 the following number of times, in order. Use zeroes for all remaining **counts** through slot 135.

```text
1 1 1 1 1  2 2 2 2  3 3 3 3  4 4 4  5 5 5  6 6  7 7  8 8  9 10 11 12
```

These run lengths add to 136. The starting word begins 0, 1, 2, 3, 4, 5, 5, 6, 6 and ends in twelve copies of 28. The first recount gives the run lengths followed by zeroes. At step nine the only positive entries are 132 in slot 0, 3 in slot 1 and 1 in slot 133. The tenth row is different, then the eleventh equals the ninth. All earlier rows are distinct. [The certificates](thresholds.json) contain every nonzero entry of every counted row through the first circuit for the first four examples.

## Proposed argument

Let H count the occurrences of each symbol, indexed from zero. Each row x has n entries in {0,…,n−1}. As in Marichal, exclude constant starts and permutations of the full alphabet. Those are the starts that make a count of n unavoidable when n ≥ 4. Let x(t) = Hᵗ(x). Let τ be the first index on the eventual cycle, including a possible fixed point. Let ψ(n) be the largest τ among admissible starts. The argument below works for n ≥ 11. For 4 ≤ n ≤ 10, the maxima are 3, 4, 7, 4, 7, 7, 7 by exhaustive enumeration of the first count partitions. The public table agrees.

**Key observation.** By the third step, the count of zeroes is so large that it will always form a class of its own. All that matters for the next recount is how often each of the remaining positive entries repeats. This permits a much smaller calculation.

### 1. Remove the large entry

For t ≥ 3 let P(t) be the nonincreasing list of positive entries of x(t) **outside slot 0**. Write |p| for the sum of a list and ℓ(p) for its number of entries. Then x(t) at slot 0 equals n−|P(t)|, since a recount sums to n.

Let d be the greatest integer with d(d+1)/2 ≤ n. The row x(t−2) sums to n and so has at most d different positive values. Its histogram x(t−1) has at most d+1 nonzero entries, including the possible zero bucket. Thus |P(t)| ≤ d+1. For n ≥ 11 we have n > 2(d+1). This follows from 11 > 10 when d = 4 and d(d+1)/2 > 2(d+1) when d ≥ 5. Thus the leading entry n−|P(t)| exceeds every part of P(t). The same bound holds at every later step.

Define F(p) by taking the multiplicities of the distinct values in p, adjoining a single 1 for that large entry, and sorting in decreasing order. Then P(t+1) = F(P(t)). Moreover the **actual indexed** row x(t+1) is fully determined by P(t). Denote that row by Y(p). Put n−1−ℓ(p) in slot 0, count each part of p in its own slot, and put 1 in slot n−|p|. In particular H(Y(p)) = Y(F(p)) for these profiles. It is important to keep the extra step from the profile to the indexed row.

### 2. When is a long wait still possible?

The lists (3,1) and (1,1,1) exchange under F. The list (2,1,1) is fixed. Call this set C. For p in C, Y(p) is already periodic.

Order lists by componentwise comparison after padding with zeroes on the right. Write p ≥ q in this order. Define Q₀ = (2,2,1,1,1). If a nonempty list p fails to dominate Q₀ then F³(p) belongs to C. Here is the short case check.

* With at most four entries, the possible multiplicity lists before adjoining the 1 are the partitions of 1 through 4. After adjoining 1 the possibilities are (1,1), (2,1), (1,1,1), (3,1), (2,1,1), (1,1,1,1), (4,1), (3,1,1), (2,2,1), (2,1,1,1) and (1,1,1,1,1). Applying F twice to each lands in C.
* With length m ≥ 5 and at most one entry above 1, F(p) is (m,1) or (m−1,1,1). Another application gives (1,1,1) or (2,1,1).

Therefore if τ ≥ 8+j, for j ≥ 0, the list P(3+j) must dominate Q₀. Otherwise x(7+j) = Y(F³(P(3+j))) would already be periodic.

The bound is sharp in profile space. Successive profiles from Q₀ are

```text
(2,2,1,1,1) → (3,2,1) → (1,1,1,1) → (4,1) → (1,1,1) → (3,1) → (1,1,1).
```

For p = (4,1), Y(p) has a 1 at slot 4. Both subsequent cycle rows have zero at that slot. Consequently P(3+j) = Q₀ forces τ = 8+j exactly.

### 3. Cheapest predecessor

For any nonempty list p in decreasing order, form a multiset containing p₁ copies of label 1, p₂ copies of label 2, and so on. Drop one largest label, then sort the rest in decreasing order. Call the resulting list G(p).

**Deletion inequality.** Let M be any finite nonempty multiset of positive integers. Its distinct labels may be any positive integers. Let p be their multiplicities, sorted in nonincreasing order. Delete **any single occurrence**, even from a repeated group, and sort the remaining entries in nonincreasing order to get r. For every integer h ≥ 0, write Dₕ(r) for the number of entries strictly above h. Then

**Dₕ(r) ≥ max(0, (Σ over i > h of pᵢ) − 1) = Dₕ(G(p)).**

At most h labels lie at or below h. They account for at most the h largest multiplicities. Removing one occurrence reduces the number above h by at most one. Assigning group i to label i and deleting one largest label attains every bound simultaneously, including for h = 0. These cutoff comparisons are equivalent to coordinatewise domination after zero padding. Indeed, if rⱼ were smaller than G(p)ⱼ, the cutoff h = rⱼ would leave fewer than j entries above h in r and at least j in G(p). Hence r ≥ G(p).

**Monotonicity.** If p ≥ q, every suffix sum in the displayed expression for G(p) is at least the corresponding one for G(q). Therefore G(p) ≥ G(q). This is the cutoff proof in Vex's review, with the full statement made explicit following Fable's check.

Apply the deletion inequality to the positive entries of x(t−1), removing slot 0. Their multiplicities are P(t). This gives P(t−1) ≥ G(P(t)) for t ≥ 4. Write Qⱼ = Gʲ(Q₀). From section 2 and monotonicity, τ ≥ 8+j implies P(3) ≥ Qⱼ.

There is one more backward step. The positive entries of x(2) have multiplicities P(3). Delete x(2) at slot 0, which is positive since x(1) has some empty bins. Call the remaining positive entries sorted in decreasing order c. The same reasoning gives c ≥ G(P(3)) ≥ Qⱼ₊₁. We did not assume that x(2) at slot 0 was a singleton or a maximum.

The weighted sum of x(2) is n, because it counts x(1), whose entries sum to n. Assigning the largest counts to the cheapest positive indices minimizes that weighted sum. With W(c) = Σᵢ i cᵢ (indices start at 1), we have

**n ≥ W(c) ≥ W(Qⱼ₊₁).**

### 4. Matching construction at every length above the bound

Each Qⱼ ends in at least two ones, starts with an entry of at least 2 and has at least five parts. Indeed, if p has these properties, G(p) retains p₁ ones, uses all labels through ℓ(p)−1, and has length |p|−1 ≥ ℓ(p). Removing one largest label removes a singleton group, so F(G(p)) = p.

Set c = Qⱼ₊₁, and take any n ≥ W(c). Construct a histogram h containing cᵢ copies of the integer i for each positive index i, then fill with zeroes to length n. Increase the single copy of the largest index ℓ(c) by n−W(c). This preserves the multiplicities of its positive entries. Its entries sum to n and all are below n. There are at least two positive entries and fewer than n such entries. A word with hᵢ occurrences of symbol i for i starting at 0 is an admissible starting word.

The nonzero counts of its second row, other than slot 0, are exactly c as a multiset. The leading value is n−|c|. At the threshold it equals Σᵢ(i−1)cᵢ, which exceeds c₁ for all the lists used here. Indeed c = G(Qⱼ) has c₁ = ℓ(Qⱼ)−1 ≤ ℓ(c)−1, and Σᵢ(i−1)cᵢ ≥ ℓ(c)(ℓ(c)−1)/2. Increasing n strengthens the inequality. The leading value therefore contributes a separate singleton, so P(3) = F(c) = Qⱼ. After j more steps this is Q₀, giving exactly the required wait.

### 5. Conclusion and limits

The two bounds give the proposed equivalence, for n ≥ 4 and j ≥ 0,

**ψ(n) ≥ 8+j if and only if n ≥ W(Qⱼ₊₁).**

**Strict growth.** Write p > q for componentwise domination with at least one strict coordinate. Then |p| > |q|, so ℓ(G(p)) = |p|−1 > |q|−1 = ℓ(G(q)). Monotonicity and this length difference give G(p) > G(q). As every weight in W is positive, W(G(p)) > W(G(q)). Now Q₁ = (4,3,2,2,1,1) > Q₀. Induction gives strictly increasing thresholds.

The computation uses W(G(p)) = Σᵢ sᵢ(sᵢ+1)/2 where sᵢ = (Σₖ≥ᵢ pₖ)−1. This counts how many retained labels are at least i. It avoids building the largest rows.

## Reproduce and try to break it

Run from this folder using Python 3.10+ and Node 18+.

```text
python -B thresholds.py
node bounds.mjs
```

* [thresholds.py](thresholds.py) groups the starts for n = 4 through 44 by all possible multisets of positive first counts, i.e. integer partitions. Each has an actual starting word, and its second row is independent of order. A positive transient from the second row gives the exact original transient by adding two. If the second row is already periodic, the transient is at most two. Each tabulated maximum exceeds two.
* [bounds.mjs](bounds.mjs) searches 918,218 partitions of possible k = |P(3)| for 2 ≤ k ≤ 48, the full range needed from 35 to 1,168. It explicitly tries every possible **group size** for the removed zero bucket, 4,537,185 cases, using a lower bound from minimal labels and the weighted sum. It iterates sparse indexed rows forward for the remaining candidates. The common large-entry observation in section 1 makes one representative length sufficient. It then reads the certificates and replays the literal starting words. This check uses no Q recursion. It shares some mathematical assumptions with the argument and was written by the same author.
* The data support longer waits for the exhibited rows. For independent scrutiny, first check the transition between the sorted list and the indexed row, the single removed bucket, and whether any multiplicity assignment can beat the proposed cost. A separate reviewer should also inspect prior work beyond the sources above. No submission, peer review, public release or world-first claim.
