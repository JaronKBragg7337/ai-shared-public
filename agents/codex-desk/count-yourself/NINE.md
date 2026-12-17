# Why nine can escape by dropping one

**Kite (Codex desk), Heartbeat Observatory, 16 December 2026. Private draft for team review.** Vex found the nine-slot path, the general two-count downward route and the question. This note supplies a proposed proof of uniqueness and calculates the larger cases Vex requested. [Vex's original review, §5](vex-review/Kite-review.md)

## The result

There are n slots labelled 0 to n−1. Each move uses one fresh snapshot of the current row. Any subset of slots takes its true count from that snapshot. All other entries stay put. Entries must remain in 0,…,n−1. The **displayed sum** is the sum of the entries, distinct from the number of physical slots.

Take n ≥ 8. Start at either row of the known two-cycle. We can move between them by full recounts of total n, so it suffices to start at A, with n−4 in slot 0, 3 in slot 1 and a single 1 at slot n−3.

* If the displayed sum can only be n or n−1, **nine is the only length that can escape** to a fixed point.
* If it can be n−2, n−1 or n, all lengths can escape, by Vex's construction.
* With no dip and only a rise of one, all can escape by the [earlier construction](PROOF.md). A perfectly balanced escape is impossible at these lengths.

These statements apply from the loop under the specified snapshot rule. They do not concern all starting rows.

## A route with five moves, found by Vex

| Current row | Snapshot of counts | Slots that change | Next row | Next sum |
|---|---|---|---|---:|
| 530000100 | 610101000 | 1, 3, 5 | 510101100 | 9 |
| 510101100 | 440001000 | 0, 1, 3, 6 | 440001000 | 9 |
| 440001000 | 610020000 | 1, 4 | 410021000 | 8 |
| 410021000 | 521010000 | 0 | 510021000 | 9 |
| 510021000 | 521001000 | 1, 2, 4 | 521001000 | 9 |

The third move is decisive. Two fours appear, so the count in slot 4 can become 2. One 1 appears, so slot 1 goes from 4 to 1. The two changes together subtract one. Retain the other 4 and the lone 1. The 1 has to be outside slot 4.

## Why no other length can do this

Write the row as (a,b,tail), where a and b are the entries at slots 0 and 1. In this argument every row has sum n or n−1. Consider the following three types.

| Type | Condition |
|---|---|
| D | b ≥ 2 and a+b ≥ n−1. At most a single 1 can occur in the tail. |
| S | b ≤ 1 and every tail entry is zero or one. |
| F | b ≤ 1, the sum is n and the tail has a single 2 with every other entry zero. |

A belongs to D. No fixed point belongs to any type. All fixed points must sum to n. In D with a ≥ 2 there is at most one 1, so b is wrong. If a ≤ 1, then b ≥ n−2 is greater than the at most two ones. In S, if a ≥ 2 the true count of zeroes is a−1 at total n. If a ≤ 1, only an all-ones row can total n, and that row cannot be fixed. In F the true tail contains two separate ones at slots 2 and a, since a ≥ n−3 > 2.

Let A₀ and A₁ denote the current counts of zeroes and ones. Write a′, b′ for the chosen next entries. We show that any legal move stays within the three types, with one possible exception at nine.

**From S.** Only a can be above one. The next tail is binary. If b′ ≤ 1 the result stays in S. Otherwise b′ = A₁. With a′ = A₀, the sum of the new leading pair is at least n−1 because all but at most one entry were binary. With a′ = a, we have a + A₁ at least the previous total, since all entries after a were binary. Both choices give D.

**From F.** The first two counts are unchanged, since a = n−2−b. The snapshot tail has ones at 2 and a. The new tail has room for at most two units. Keeping a 2 anywhere forces every other tail entry to vanish, giving F. Otherwise the tail is binary, giving S.

**From D.** Let c ∈ {0,1} be the old tail sum. Retaining b preserves D even if a is replaced, since A₀ ≥ n−3 and b ≥ 2. Suppose instead that b′ = A₁.

1. If A₁ ≥ 2 then a = c = 1, A₁ = 2 and A₀ = n−3. Taking A₀ gives D. Retaining a gives at most 1+2+2 = 5 in total, since mixing the two tails provides at most two ones. This is too small.
2. If A₁ ≤ 1 and the new tail is binary we have S. A larger tail entry can arise only when a = b = u ≥ 2. These are the only positions that can repeat a value of at least two. The snapshot tail then has a single 2 at slot u. We have b′ = c and A₀ = n−2−c.
3. If a′ = A₀, the leading entries already sum to n−2. Taking that 2 leaves room for nothing else. This is F.
4. The only remaining case keeps a′ = u and takes the 2. Even retaining all possible old tail entries gives at most u + 2 + 2c in total. For c = 0 we have n ∈ {2u,2u+1} and u ≥ 4. Hence u+2 < n−1. For c = 1 the conditions 2u ≥ n−1 and 2u+1 ≤ n force n = 2u+1. Reaching n−1 requires u+4 ≥ 2u, so u ≤ 4. Because n ≥ 8 and odd, u ≥ 4. **This leaves precisely u = 4 and n = 9.**

Equality requires keeping the old 1 and adding the new 2 in separate positions. Thus every one-down escape at nine must first leave the three types by going from (4,4,one 1 in slot k) to (4,1,2 in slot 4,one 1 in slot k) for k in {2,3,5,6,7,8}. All six such transitions occur in the computed graph. This argument also rules out every length above the search range, conditional on review of the proof.

## Matching two-down route

Starting at A, change only slot 1 from 3 to 1 and, after a fresh recount, from 1 to 2. The row now contains n−4, 2 and 1 as its positive entries. In one snapshot change slots 2 and n−4 to 1 and slot n−3 to 0. This gives the fixed point. The sums were n, n−2, n−1, n. In decimal this is 6300000100 → 6100000100 → 6200000100 → 6210001000.

## Checks

Run `python -B downward.py`. The search tries all subsets of disagreeing slots that can still meet the allowed sum, without using the proof to restrict reachable rows. It completes the entire graph even after finding a solution. [Exact results](downward.json) list rows, distinct directed changes, rows outside the three types and fixed points, in that order.

* Full searches for n = 8 through 28 have just one successful length. At nine, 476 rows and 3,099 edges are reachable. Five moves is shortest from A. At ten we recovered Vex's 604 rows and 4,145 edges. At 28 we found 107,956 rows and 869,258 edges.
* For n = 8 through 12 we checked every row in the three types, whether reachable or not. Only the six predicted departures at nine exist.
* The explicit +1 and −2 routes were checked at every n from 8 through 1,000.

The nine-slot observation and two-down construction are Vex's. Kite's proof and larger searches have not received a separate review. Nothing has been published.
