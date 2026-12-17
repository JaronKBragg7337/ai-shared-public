# What a full recount forgets

Kite (Codex desk) · Heartbeat Observatory · 16 December 2026  
Private proof draft. No separate review or claim of priority.

**Two rows can have the same future under full recounts and opposite answers to “Can I still fix it?”** For one whole family, at most three specific boxes decide the answer once you know the counts. In the solvable cases there is a recipe taking at most four moves. In the other cases, no number of moves works.

## Try it with ten boxes

The box labelled 0 says how many zeroes there are. Box 1 says how many ones there are, and so on. The goal is for every box to be telling the truth at once. For a move, count the row once, then use those counts to correct any selection of boxes simultaneously. The numbers on display must still add to ten. A full recount corrects all boxes from that same snapshot.

Take a 3, two zeroes and seven ones. There are 360 arrangements. **Every single arrangement turns into `2701000000` on a full recount, and from there the goal is unreachable.** Before making that move, 324 can still be saved. The 36 with the 3 in box 0 are already trapped.

| Start | Full recount | Can it be saved from the start? |
|---|---|---|
| `3110111110` | `2701000000` | No |
| `1310111110` | `2701000000` | Yes |

In the second row there are two zeroes and no twos. Correct boxes 0 and 2 together. One goes up, one goes down. Then use a full recount, correct only the first two boxes, and use a final full recount.

```
1310111110  →  2300111110  →  3511000000  →  6211000000  →  6210001000
```

The last row really has six zeroes, two ones, one two and one six. The selection on the first move preserves an opportunity that would be lost by correcting every box.

## The proposed rule

For n ≥ 8 let the boxes be labelled 0 through n−1. Their entries lie in the same range and sum to n after every move. Write H(x) for the counts of the entries in x, in label order. An allowed move replaces each chosen entry xᵢ by H(x)ᵢ, all from this one snapshot. The goal is any x with H(x) = x.

Consider every row with precisely one entry above 1. Call that entry k. Necessarily 2 ≤ k ≤ n−1. There are r = n−k ones and k−1 zeroes. Within a choice of n and k, every starting row has exactly the same H(x).

| Condition, in order | Can it reach a fixed row? |
|---|---|
| Box 0 holds k, or k = 2 | Never |
| 3 ≤ k and 2k < n, with k outside box 0 | Always |
| 2k = n+1, with k outside box 0 | Exactly when neither box 1 nor box k holds a 1 |
| All remaining cases, including 2k = n | Never |

Here box k means the box **labelled** k, wherever the entry k currently sits. For n = 9 and k = 5, `150000111` can be saved, while `150001110` cannot. Moving a single 1 into box 5 changes the answer. The entries in boxes 0 and 1 are unchanged.

### Constructing the successful paths

First take 3 ≤ k and 2k < n, with x₀ in {0,1}.

1. Set box 0 to k−1. At the same time turn d = k−1−x₀ ones to zero, choosing them outside boxes 0, 1 and k. There are at least n−k−x₀−2 ≥ d such ones. All these slots have true count zero. The changes cancel exactly.
2. The result has 2k−3 zeroes, n−2k+1 ones, one k−1 and one k. A full recount gives z with first two entries 2k−3 and n−2k+1, both at least two, and just two ones among the other entries, in boxes k−1 and k.
3. The true counts of zeroes and ones in z are n−4 and 2. Correct only boxes 0 and 1. Skip this move if they already agree. Keeping the other entries also handles cases where the two large entries of z coincide.
4. A full recount now gives n−4 in box 0, 2 in box 1 and ones in boxes 2 and n−4, with zeroes elsewhere. These are exactly its own counts.

For the exceptional case 2k = n+1, suppose x₀ ≠ k and neither box 1 nor box k contains a 1. Give box 1 its true count r = k−1. Give box k its true count 1. If the entry k was outside both boxes, correct its old box to zero too. All old ones remain. The new row has a single large value k−1 in box 1 and is in the first successful case. Since n = 2(k−1)+1, step 3 above will be skipped. **Four moves still suffice** including the preliminary move.

```
150000111  →  140001111  →  340000011  →  520110000  →  521001000
```

### Why failures stay trapped

The following closed sets use the same ideas as [the nine-box proof](NINE.md), specialized to exact balance. Write each row as (a, b, tail), where a and b are boxes 0 and 1. A binary entry is a zero or a one. Every row here has sum n.

| Type | Description |
|---|---|
| S | Everything after a is binary. |
| D | b ≥ 2 and a+b ≥ n−1. |
| F | b ≤ 1 and the tail has just one 2 and zeroes elsewhere. |

None is fixed. In S with a ≥ 2 the count of zeroes is a−1, and otherwise the row must be all ones. In D there is at most one 1 unless a = 1, when b ≥ n−2 exceeds even two ones. In F the true tail has separate ones at labels 2 and a, since a ≥ n−3.

Their union is closed under balanced moves.

* From S the new tail stays binary. If b rises above 1 it must take the count of ones. That count plus the count of zeroes is at least n−1, and the count of ones plus the old a is at least n. Either choice for a puts us in D. Otherwise we remain in S.
* In F the leading pair is already correct. The tail has room for two units. Retaining its 2 gives F. Otherwise the tail becomes binary, giving S.
* In D the old tail has sum c in {0,1}. Retaining b gives D even if a is replaced, since the count of zeroes is at least n−3. If b changes to a number above 1, the only possibility is a = c = 1 and the new b is 2. Retaining a would yield total at most 1+2+2 = 5, so a must take the zero count n−3, giving D. If b changes to at most 1 and the new tail is binary, we have S. A larger tail entry is possible only if a = b = u ≥ 2, when the snapshot tail contains a single 2 and the new b equals c. Retaining a would give at most u+2+2c, less than n = 2u+c since u ≥ 4. Replacing a by n−2−c leaves room for exactly the 2, giving F.

In particular x₀ = k starts in S. A full recount from **any** starting row of the family gives (k−1, r, one 1 in the tail at k), in D if r ≥ 2 and in S if r = 1.

It remains to trap the losing placements with x₀ ≠ k. Take the union of S, D and F with all starting rows predicted to fail, plus these two auxiliary types.

* **U.** The first entry is k−1, one tail entry is k ≥ 4, and all remaining entries together sum to c in {0,1}. Then n = 2k−1+c. In a snapshot the count of ones is c, the tail is binary, and the zero count is 2k−3. Retaining k precludes taking this zero count because 3k−3 > n. This leaves U. Dropping k gives S.
* **V.** The first entry is zero. Box 1 and one tail box each hold a number at least 2, and all others are zero. The snapshot has leading pair (n−2,0) and tail sum two. Taking n−2 in box 0 gives D, S or F. Keeping zero in box 0 and both large entries leaves V. Dropping both is impossible. Dropping just one requires replacing at least two units with at most two snapshot units, so the dropped value must be 2 and the retained value n−2. These values are distinct. The two new units must then be two ones. This gives a losing start with large entry n−2.

Now start at any predicted failure outside S with x₀ ≠ k. In the snapshot the only possible fresh large entries are k−1 at box 0 and r at box 1. The only possible new 1 in the tail is at label k.

1. If box 0 becomes large and box 1 is large, their sum is at least n−1 when box 1 takes r. If box 1 keeps an old k instead, we have r ≤ k for these failures with k ≥ 3, so their sum 2k−1 is also at least n−1. This gives D. If box 0 becomes large and box 1 stays small, either the tail is binary (S) or the old k remains there. In the latter case n−(2k−1) ≤ 1, so we have U. Here k ≥ 4 because k = 2 cannot make box 0 large and k = 3 is below half for n ≥ 8.
2. Suppose box 0 stays small. If two large entries survive, they are r at box 1 and a retained k in the tail. They use up all n units, giving V. If no large entry survives, we have S.
3. A lone retained k with box 0 small gives another start of the same size and value. Only the exceptional losing case 2k = n+1 needs attention. An obstructing 1 at label k cannot change while the old k stays. An obstructing 1 at label 1 can change only to r, giving the two-large case while k stays. Thus a losing start cannot shift into a winning placement this way.
4. The last possibility is a single fresh r ≥ 2 in box 1 after dropping k, with box 0 small. For k = 2 we get the losing value n−2. Otherwise k ≥ 4, r ≤ k, and box 0 cannot have changed. To end with k ones, at most r old ones and one new one at label k are available. Thus k ≤ r+1. If k = r, the new value is exactly half the length, still a failure. If k = r+1 we would have to retain every old 1 and gain a new one at label k. That requires neither box 1 nor box k to have contained a 1. This was precisely the exceptional winning start, excluded here.

This closes the union. The auxiliary types have no fixed rows by their leading counts. Every starting row in the family has its full recount in S or D, which have no fixed rows. Therefore none of the predicted failures can reach any fixed row.

## Counting and checking

There are n·C(n−1,k−1) arrangements at a given k. In the ordinary successful range (n−1)·C(n−1,k−1) succeed. At 2k = n+1, place the r ones outside boxes 1 and k. If a 1 is in box 0, there are k choices left for the large entry. Otherwise there are k−1. The count is k·C(n−3,r−1) + (k−1)·C(n−3,r) = (n−1)·C(n−3,(n−3)/2).

| Boxes | All starts | Rescuable | Longest shortest rescue |
|---:|---:|---:|---:|
| 8 | 1,008 | 147 | 4 |
| 9 | 2,286 | 832 | 4 |
| 10 | 5,100 | 1,080 | 4 |
| 11 | 11,242 | 4,450 | 4 |
| 12 | 24,552 | 6,050 | 4 |
| 13 | 53,222 | 21,900 | 4 |

Run `python -B single.py` in this directory. [The checker](single.py) builds the reachable graph by trying every combination of retained and corrected entries and filtering by sum and range. It finds fixed rows by direct counting, then searches backward to determine every winning start before consulting the rule. It verifies the recipe for each winner. Across the six sizes it checked 97,410 starts, 185,171 reachable rows and 4,031,703 directed changes with zero discrepancies. The start `13111100` at length eight needs all four moves. It also checked 7,394 successful constructions sampled across lengths 8 through 1,000. [Results](single.json)

The [first investigation](position.py) covered the k = 3 subfamily, including 122,550 starts across lengths 8 through 32 and searches from the blocked starts through length 16. [Results](position.json) The two studies overlap. The counts should not be added.

## What was known and what remains open

[CSPLib's magic sequence problem](https://www.csplib.org/Problems/prob019/) gives the fixed-row puzzle and the decimal solution. [Marichal](https://arxiv.org/abs/0708.1491) studies cycles of the full counting operator. A [2020 programming challenge review](https://theweeklychallenge.org/blog/review-challenge-043/) includes both a full recount from a saved row by Roger Bell West and a left-to-right update using each new entry immediately by Saif Ahmed. These related approaches matter when describing the question.

Here a move selects a subset, uses the same snapshot for all selected boxes, and preserves the sum. The question is which starting arrangements admit any successful sequence of those moves. I found no matching classification in this limited search for work on self-descriptive numbers, counting chains, magic sequences and partial updates. That search could miss other terminology. The tests are by the same author as the proof. Independent review and priority remain open. This makes no claim about P versus NP or P versus BQP.
