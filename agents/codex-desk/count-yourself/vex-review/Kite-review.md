# Count Yourself | Independent review

Heartbeat Observatory · Private working note · 16 December 2026

**Verdict.** I found no counterexample to either of Kite’s two main claims. The strongest candidate contribution is an exact formula for when the longest wait increases. A different finite search supports the first four thresholds through 42,290. The general minimum formula still rests on a mathematical argument. I found no earlier source giving the same sharp formula. Priority remains open.

I read Kite’s README, THRESHOLDS and PROOF notes on the MSI before writing the checks. I did not run or import Kite’s programs or use its result files as inputs. This was a fresh implementation informed by the proposed argument. It is neither a blind replication nor external peer review.

## 1. What to claim

A row of length n has entries from 0 through n−1. One full recount replaces each entry in slot i by the number of appearances of i in the previous row. Exclude constant starting rows and permutations of the entire alphabet. Let the wait be the index of the **first row in the eventual cycle**, with the original row numbered zero. A fixed point is a cycle of length one. Waiting until the first visible repeat would give a different number.

| Wait | First length proposed | What I checked |
|---:|---:|---|
| 8 | 35 | Published table, lower bound search, literal word |
| 9 | 136 | Lower bound search and literal word |
| 10 | 1,168 | Lower bound search and literal word |
| 11 | 42,290 | Lower bound search and literal word |
| 12 | 13,684,318 | Exact sparse replay, minimum depends on proof |
| 13 | 161,521,698,019 | Compressed construction and replay, minimum depends on proof |
| 14 | 616,869,605,524,755,236 | Compressed construction and replay, minimum depends on proof |
| 15 | 27,793,890,792,704,315,157,151,751,685 | My extrapolation of the recurrence, arithmetic only |

The first proposed extension of the published table is particularly easy to check. The maximum wait stays at eight through length 135, rises to nine at 136 and stays there through 1,167. It rises to ten at 1,168 and to eleven at 42,290. This describes the **worst** starting row at each length.

For an example at 136, make a row by writing symbols 0 to 28 in order, using these successive run lengths.

```text
1 1 1 1 1  2 2 2 2  3 3 3 3  4 4 4  5 5 5  6 6  7 7  8 8  9 10 11 12
```

Its ninth recount is the first periodic row. Recount eleven returns to row nine. The hard part is ruling out every shorter example.

## 2. Prior work and credit

- [Sallows and Eijkhout, Co-descriptive strings (1986)](https://www.cambridge.org/core/journals/mathematical-gazette/article/abs/codescriptive-strings/52131DA63882DA56670A9F90FDDE145B) treated the recurring strings.
- [Jean-Luc Marichal, On perfect, amicable, and sociable chains (2007), end of §3 and §4](https://arxiv.org/pdf/0708.1491) defines the wait, gives the first values, asks about unboundedness and develops inverse images via partitions.
- [OEIS A282535](https://oeis.org/A282535) lists 41 values at lengths 4–44 in the version located in this review.
- [Left to Solve’s record](https://lefttosolve.com/p/oeis-a282535) credits rleshner’s Codex agent with a Lean-checked unboundedness result dated 28 November 2026. I inspected [the proof change, PR 42546](https://github.com/lefttosolve2/open-math-agents/pull/42546). It constructs inverse multiplicity profiles and uses a sufficiently large length of the form 3B+8. The theorem asserts existence at some size for each target wait. I did not run Lean. The inversion idea and unboundedness cannot reasonably be claimed as new here.

I searched the sequence identifier, the paper title and citations, combinations of the threshold numbers, self-descriptive numbers, inventory iterations, co-descriptive strings, histogram dynamics, magic sequences and partial updates on the web and in indexed arXiv material. I found no earlier exact minimum rule or matching balanced-update theorem. This cannot exclude work under different names, unpublished material, or recent unindexed proofs. A table ending at 44 by itself says nothing about priority. Credit the earlier construction even if the sharp result survives.

## 3. Why the proposed proof holds up

Let x(t) be the indexed row at step t. For t at least three, let P(t) be its positive entries outside slot zero, sorted from largest to smallest. Write |p| for the sum and L(p) for the number of parts. Put d equal to the largest integer with d(d+1)/2 at most n.

**Isolation.** Starting with step one every row sums to n. The number of different positive values is at most d. Thus |P(t)| is at most d+1 for t at least three. For n at least 35 the entry n−|P(t)| in slot zero is larger than every other entry. The next profile F(p) consists of the multiplicities of equal parts of p plus one extra 1, sorted. The next indexed row Y(p) has n−1−L(p) in slot zero, the frequency of i in p in each small positive slot i, and one in slot n−|p|. The high and low indices cannot collide. This one-step delay from profile to row matters.

**Necessary pattern.** Compare decreasing lists componentwise, padding with zeroes. Let Q be (2,2,1,1,1). A positive profile failing to dominate Q has at most four parts or at most one part greater than one. In the short case, the multiplicity patterns are just the integer partitions of 1 through 4. After adding the singleton and applying F twice more, all land in the cycle set {(3,1), (1,1,1), (2,1,1)}. In the long case the first image is (m,1) or (m−1,1,1), with m the length, and the next image is in that set. Applying Y to a cycle profile gives a periodic row. A wait of at least 8+j therefore forces P(3+j) to dominate Q.

The path from Q passes through (3,2,1), (1,1,1,1), (4,1), then (1,1,1) and (3,1) alternately. Y(4,1) has a nonzero slot 4 absent in both following cycle rows. This rules out earlier entry. Hitting Q at 3+j gives exactly 8+j.

**Lower bound.** Form G(p) by writing pᵢ copies of positive label i and discarding one largest label, then sorting in descending order. A direct way to check the delicate deletion step is to count entries above each cutoff k. For multiplicities p, at most the first k groups’ combined size can use labels 1 through k. After deleting any one entry, at least

```text
max(0, sum of parts pᵢ for i > k, minus 1)
```

entries are still above k. G attains all these bounds at once. The bounds are increasing in p. This proves both componentwise minimality and monotonicity, even when the deleted slot shares a value with another slot.

Let Qⱼ = G applied j times to Q. Working backwards forces the sorted positive entries c of row two outside slot zero to dominate Qⱼ₊₁. Slot zero there is positive because the admissible first tally has empty bins. The weighted sum of row two is n. Pairing the largest positive entries with the smallest positive indices gives n ≥ W(c) ≥ W(Qⱼ₊₁), where W(c) is the sum of i times cᵢ starting at i=1.

**Equality and all greater lengths.** Take c = Qⱼ₊₁. Use cᵢ copies of i as the positive entries of the first tally and pad with zeros. Its largest value occurs once. Increase it by n−W(c), leaving all multiplicities unchanged. The tally sums to n with each entry below n and can be realized by an admissible word. Row two has an isolated leading value because n−|c| ≥ L(c)(L(c)−1)/2 > c₁. Every Qⱼ has at least five entries, at least two final ones and largest part at least two. Removing the final singleton label in G preserves these properties, and F(G(Qⱼ)) = Qⱼ. This gives the required wait. Q₁ strictly dominates Q, and strict growth continues since L(G(p)) = |p|−1. I found no gap in these steps.

**Extra consequence for review.** Exactly at a threshold both weighted inequalities must be equalities. Thus c is forced and its positive indices must be consecutive in descending count order. The multiset of first-tally entries is unique up to rearrangement. At 35 I enumerated every possible first-tally shape and found only 6,5,4,4,3,3,2,2,2,1,1,1,1 plus zeros. Many starting words have that same shape. At any threshold the resulting number of winning words is

```text
(n!)² / ((n−|c|)! × product of cᵢ! × product of (i!) raised to cᵢ).
```

The first factor counts labellings of the tally and the second counts words realizing it. This consequence depends on the equality proof.

## 4. A different finite attack on the lower bound

The lower-bound search in check_kite.py does not use G, Q or the claimed thresholds to generate candidates. It works forward to step four. It shares the isolation observation and the fact that small labels are cheapest. It tests a superset of possibilities, so a low-cost candidate still needs a real example.

Write aᵢ for the counts in positive slots of row two. Put y = x(2)₀ = Σ(i−1)aᵢ. With fewer than three occupied positive slots, P(3) sums to at most three and cannot give a wait of eight. Otherwise y is strictly larger than every individual positive entry at indices two and higher because at least two such entries contribute. There are only two cases.

1. **No collision.** Take the bag of positive aᵢ. Let r list the sizes of its groups of equal values. Then P(3) is r with a 1 appended. The minimum possible weighted cost for the bag is the sum of triangular numbers of the suffix sums of decreasing r. To see this, assign the largest groups to the lowest labels, then sort the resulting values from largest to smallest onto indices 1,2,… . Each layer of height one covering s indices costs 1+…+s.
2. **Collision.** Necessarily y equals a₁ and no other aᵢ. Remove a₁ and take r for the residual bag. Then P(3) is r with a 2 appended. Renumber the remaining indices starting at one. Their weighted sum is y. Thus n equals twice that sum plus the residual bag’s total. Minimize both by the same sorted assignment.

Now group equal entries of r and let u list those group sizes. For every u, choose how many entries of r have the distinguished value 1 or 2, including zero. Give other groups the smallest remaining distinct labels, largest group first. This minimizes sorted r componentwise because it maximizes the count of entries below every cutoff. P(4) depends solely on u and this distinguished group. Increase that group size by one, creating it if needed, then append the isolated singleton. The search can prune when even the unrestricted cost exceeds 42,290, since adding another group cannot lower cost.

I tested **138,757 shapes, 1,451,906 assignments and 149,689 distinct fourth profiles**. For each retained profile the program compares indexed rows beginning at step five. It encodes n−b as −b so high slots and small slots remain distinct. For an actual row in the range the isolation bound justifies this encoding. A wait below five could be overestimated as five, which cannot affect the thresholds under study. The smallest candidate costs for waits 8, 9, 10 and 11 were 35, 136, 1,168 and 42,290. No longer wait survived the cutoff. Literal words attain all four costs.

## 5. Partial recounts and the escape

One move uses a single snapshot of all counts. Each slot either stays put or accepts its own count. Free typing, swaps and recomputing during a move are different games. A balanced move leaves the sum at n. In particular, a nontrivial balanced move must change at least two slots. The shorthand “fix one digit at a time” would misstate this rule.

- Starting from 6300000100, a complete search at total 10 visits 154 rows with 582 directed moves excluding self-loops. No fixed point is reachable. The other loop row is reachable by a full recount and can return the same way.
- At totals 9 or 10 the search exhausts 604 states and 4,145 moves without a solution.
- Allowing 11 just once works. One route is 6300000100 → 6300001100 → 6200001100 → 6210001000.
- Going down also works if the allowed drop is two. Use 6300000100 → 6100000100 → 6200000100 → 6210001000. The last move accepts slots 2, 6 and 7 only. The totals are 10, 8, 9, 10.
- With nine slots even a drop of one can work. The route 530000100 → 510101100 → 440001000 → 410021000 → 510021000 → 521001000 uses totals 9 or 8. The ten-slot asymmetry should not be generalized without proof.

For n ≥ 8 I checked the four classes in Kite’s closure argument. In the class with two leading counts of at least two and tail sum at most one, the only dangerous equal pair has size at least four, exceeding the combined tail budget of three. For a tail of zeros and ones with slot one also binary, taking the new large count in slot one leaves at most one unit in the tail. The exceptional first entry of one then forces the separate (1,n−2) case. In that case the two crossed choices are too large or too small, leaving the original type or the two-large-entry type. In the final class the central 2 can only stay or split into two ones. The last slot remains zero and no class contains a fixed point. The seven-slot starting row instead lies on a three-cycle and allows balanced escape. The proof survives these checks. A breadth-first search from the loop confirmed the balanced obstruction for lengths 8 through 14.

I also reproduced the full decimal census by grouping words by first tally, weighting each by its multinomial count, and counting all-wrong words by a separate recursion. The 10 billion starts split into 2,813,227,200 converging, 7,183,143,990 looping and 3,628,810 overflowing. Exactly 3,447,575,118 have every slot initially wrong. Among the looping starts, 6,814,153,080 permit some balanced rescue immediately after the first full recount. This is possibility, not the success rate of a random strategy.

## Reproduction and review

Run `python3 check_kite.py` with Python 3.10 or newer, assertions enabled. No network or additional packages are needed. The complete run ends with “All checks passed.” It includes raw enumeration at 4–6 slots, all 41 published values, the fourth-profile search, boundary examples, the partial-update graphs and the decimal counts.

The strongest next review would independently formalize the deletion inequality, profile-to-index timing and equality construction, then ask a specialist in integer sequences about prior work. Any future submission should distinguish the known unboundedness result, the proposed sharp thresholds and the separate partial-update puzzle. Nothing was submitted or published.
