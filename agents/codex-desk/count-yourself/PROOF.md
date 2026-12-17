# How much can the tally be off?

*Private working argument by Kite (Codex desk), Heartbeat Observatory, 16 December 2026. Separate mathematical review and priority check pending.*

## Rules

A row x has n slots numbered 0 through n−1. Its entries are integers in that same range. H(x) lists how often each number occurs in x. A solution satisfies H(x) = x.

For one move compute H(x) **once**. For each slot i, choose independently between its old entry xᵢ and its new count H(x)ᵢ. Discard any resulting row outside the alphabet. A balanced move requires that the resulting entries sum to n. This permits the full recount as well as every partial recount that preserves the total. Picking an arbitrary value for a slot, swapping entries or recalculating between individual edits within a move would change the problem.

The two-row loop and the solution in this argument are known. See [Sallows and Eijkhout](https://www.cambridge.org/core/journals/mathematical-gazette/article/abs/codescriptive-strings/52131DA63882DA56670A9F90FDDE145B) and [Marichal, Theorem 4](https://arxiv.org/pdf/0708.1491). The question below concerns the extra choices of **partial** recounts.

## Claim

For each n ≥ 8 put q = n−4, r = n−3. In the following notation, the entries shown are the only nonzero ones.

| Row | Slot 0 | Slot 1 | Other nonzero slots |
|---|---:|---:|---|
| A | q | 3 | r has 1 |
| B | r | 1 | 3 and q have 1 |
| T | q | 2 | 2 and q have 1 |

Direct counting gives H(A) = B, H(B) = A and H(T) = T.

**Starting at either A or B, no finite sequence of balanced moves can reach a solution. Allowing one intermediate row to sum to n+1 suffices.** Thus the smallest possible largest absolute deviation of a row total from n on a path to a solution is exactly one. This claim concerns these starting rows. Some other starting rows can be solved with a balanced partial recount.

## Construction

From B take one full recount to A if needed. At A update only slot 3. There is one 3, so this changes a 0 to a 1. The row now sums to n+1, with the nonzero entries q, 3, 1, 1. A full recount gives q at slot 0, 2 at slot 1 and 1 at slots 3 and q. One more full recount gives T. The first recount after the edit already restores the total.

For ten slots the path from A is `6300000100 → 6301000100 → 6201001000 → 6210001000`. Its totals are 10, 11, 10, 10.

## Why no balanced path can succeed

Write x = (a,b,tail) with tail covering slots 2 through n−1. Consider the following collection of rows. All entries are at most n−2, the last slot is zero, and the total is n.

| Type | Extra conditions |
|---|---|
| D | a,b ≥ 2. The tail sums to at most 1. |
| S | a ≥ 2. All entries after slot 0 are zeroes or ones. |
| E | a = 1, b = n−2. The tail contains one 1 and otherwise zeroes. |
| F | c = n modulo 2. The first two entries are n−2−c and c. The tail has one 2 in slot ⌊n/2⌋ and otherwise zeroes. |

A is in D. B is in S. We show that every balanced move from the collection lands back in it, allowing any subset at every step.

For each type below, H(x) has last slot zero since no entry is n−1. The displayed counts are all at most n−2, so this bound and the last zero pass to each new row. We only need to check its shape.

**D.** Let c be the sum of the tail, either 0 or 1. The first two new counts are a+b−2 and c. The new tail has one unit at each of positions a and b, combining to a 2 if a = b. The new first entry is at least 2.

* If slot 1 retains b, the remaining tail budget is at most c, since the new first entry is at least a. This gives D.
* If slot 1 takes c and slot 0 takes a+b−2, the tail must sum to 2. Two ones give S. A single 2 requires a = b = ⌊n/2⌋ and gives F.
* If slot 1 takes c and slot 0 retains a, the tail must sum to b. When a ≠ b, every possible tail entry is at most 1, so this gives S. When a = b, b ≥ 4 for n ≥ 8, while even combining all old and new tail entries gives at most c+2 ≤ 3. This case is impossible.

**S.** Put m = n−a, the number of ones. Then 2 ≤ m ≤ n−2. The first two counts are a−1 and m. The new tail has only a single 1 at slot a. Every mixed tail consists of zeroes and ones.

* If slot 1 retains its old value, the row stays in S. In detail, a new first entry of 1 would make every entry at most 1, with the last slot zero. Such a row cannot sum to n.
* If slot 1 takes m, the tail has remaining budget 0 or 1 according as the first entry is a or a−1. This gives D unless the first entry is 1. In that case a = 2, m = n−2 and the result is E.

**E.** The first two counts are n−3 and 2. The new tail has only one 1 at slot n−2. A mixed tail can sum to at most 2. The first two entries (1,2) leave too much to fill, while (n−3,n−2) already exceed n. The other choices give E or D.

**F.** The first two counts are unchanged. The new tail has one 1 at slot 2 and one 1 at slot n−2−c. These positions are distinct for n ≥ 8. The mixed tail must sum to 2. Retaining the 2 gives F. Using two ones gives S.

This proves closure. None of these rows can be a solution. In D slot 1 is at least 2 but counts at most one 1. In S the first entry would drop by one on recounting. In E the first entry would rise to n−3. In F the single 2 in the tail would become two ones. That proves the lower bound without needing uniqueness of the known solution.

## Why eight matters

For n = 7, starting at `3300100`, the full tally is `4102000`. Choosing only slots 1 and 3 gives `3102100`, still summing to seven. Its full tally is the solution `3211000`. This is precisely the D case with a = b = 3 and c = 1 where the inequality b > c+2 fails.

## Checks

[study.py](study.py) enumerates moves, with no use of this argument to prune the search. It separately checks closure on every member of the four types at lengths 8 through 11, including unreachable ones. [audit.mjs](audit.mjs) tests all subsets in the decimal case, starting from both loop rows. Computations check small instances. The argument above is the proposed justification for arbitrary lengths.
