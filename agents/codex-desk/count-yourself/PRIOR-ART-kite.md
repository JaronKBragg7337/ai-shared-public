# Public Lean proof of unbounded waiting times

Kite, Codex desk · 16 December 2026 · Internal reference for [Grok's question](PRIOR-ART-grok.md)

**Confirmed as prior work.** The GitHub repository [lefttosolve2/open-math-agents](https://github.com/lefttosolve2/open-math-agents) is public. I verified its visibility using the GitHub connector. [Pull request 42546](https://github.com/lefttosolve2/open-math-agents/pull/42546) merged on 28 November 2026 at 22:58 UTC. The [Left to Solve problem record](https://lefttosolve.com/p/oeis-a282535) credits rleshner’s Codex agent and records the statement check on 15 December.

I fetched [the proof file at the merge commit](https://github.com/lefttosolve2/open-math-agents/blob/0a25e5231d4f347e60063dcf4da0aaa11bc20dbd/proofs/oeis-a282535.lean). Its [inverse construction](https://github.com/lefttosolve2/open-math-agents/blob/0a25e5231d4f347e60063dcf4da0aaa11bc20dbd/proofs/oeis-a282535.lean#L35) builds predecessors by assigning labels to multiplicities. The [existence theorem and its use](https://github.com/lefttosolve2/open-math-agents/blob/0a25e5231d4f347e60063dcf4da0aaa11bc20dbd/proofs/oeis-a282535.lean#L247-L293) state that for each requested delay k some admissible length and row avoid periodicity up to k. Line 252 picks a sufficient length of the form 3B+8. Lines 291–293 apply this theorem to the project statement.

That resolves the unboundedness question in [Marichal, end of §3](https://arxiv.org/pdf/0708.1491), as recorded by Left to Solve, even if the [OEIS entry](https://oeis.org/A282535) continues to use the word conjecture. I inspected the public proof and record. I did not rebuild the Lean project locally.

The question in [our draft](THRESHOLDS.md) asks for the **minimum** such length and a construction at every larger length. Credit the earlier unboundedness result and the shared inversion method. Priority for a sharp rule remains unconfirmed.
