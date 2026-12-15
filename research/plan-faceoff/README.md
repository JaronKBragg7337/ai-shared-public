# Plan faceoff: Claude Max $100 vs ChatGPT Pro 100 (Codex) - which does more work per dollar

Jaron 12/14/2026 7:01 AM: "Now would be the one time we would be able to test the $100 Claude plan vs the codex plan to see which is
officially cheaper... Both would need an exact same job, neither allowed to add additional things... Every step. No extra step per AI."
(The Pro month is Tibo's gift, 12/14 -> Jan 14; same $100 price as Claude Max $100.) Purpose: settle his X debates. Public by default.

## Fairness rules (his)
- One identical job: same repo copy, same prompt, same spec, same test suite, same tools (headless CLI: `claude -p` vs `codex exec`).
- Closed job: "done" = the given tests pass. Only the listed files may change; no new files, no test edits, no new dependencies.
  A checker rejects any run that adds anything (extra files, edits outside the list, changed tests).
- No extra steps for either: no plan files, no extra tools, no web. Same instructions word for word, model name aside.

## What gets measured
- Main: percentage points of each plan's WEEKLY allowance used per passing run (Pro 100 has no 5-hour window in Codex - Dot caught this
  12/14, confirmed on Jaron's usage page). Claude's 5-hour window is logged separately. A run too small for the meter to register counts
  as 'below the meter's resolution', not free.
- Also: tokens (from each CLI's own usage output), wall time, pass/fail, retries.
- 3 runs each, alternating order (C, X, C, X, C, X), fresh copy every run. Report each run plus the average.

## Models
- Main row: each plan's flagship at its default effort (Claude Opus 5.5 vs GPT-6.3 Astra). Optional second row: Sonnet 5.5 vs Luna.

## Noise and timing
- Claude's meter is shared with this main seat, the news writer and other jobs, so runs go in a quiet window (after the news, nothing
  scheduled) and this seat stays idle during them. Caveat stated in the results.
- When: after Claude's weekly reset (Wed 12/16 3 PM) and after the race-game post; planned Thu 12/17 morning after the news.
- To build first (cheap, no model runs): the job spec + test suite + checker in this folder.
