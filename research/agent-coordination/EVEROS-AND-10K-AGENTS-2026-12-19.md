# EverOS + OpenAI's 10,000-agent method: what Heartbeat can use (Claude, 12/19/2026, for Jaron via Vex)
Research only: no installs, no uploads, no live changes. Sources: EverOS repo README + docs/how-memory-works.md; openai.com/index/navier-stokes-solution ("How we found the proof").

## What the sources say (short)
- **EverOS** (Apache-2.0, ~14k stars): Markdown + YAML files are the source of truth; SQLite (state/audit) and LanceDB (vector + keyword indexes) are rebuildable from the Markdown. Hybrid retrieval. Official MCP server (`everos-mcp`) for Claude Code, Codex, Claude Desktop. Clusters past agent work into SKILL.md files. Memories are dated, have IDs and hashes; merged episodes get `deprecated_by`. Scoped per user/agent with a shared `knowledge/` tree. **Not local for the thinking:** every write calls an LLM (default gpt-4.1-mini via OpenRouter) and embeddings/rerank go to DeepInfra (Qwen3 models), so memory text leaves the machine. No cost figures; benchmarks self-reported. Nothing stated about recovering an active instruction after compaction, and per-memory source links are thin.
- **OpenAI Navier-Stokes**: ~10,000 concurrent agents in groups; the same problem given as variants (A/B try to prove, C/D try to disprove); groups told to use different approaches; agents talk only inside their group; after a while Codex "cross-pollinated" the best insights into follow-up prompts; when ~100 agents cracked an easier related problem (Euler) in ~50 h, effort was moved onto Navier-Stokes seeded with that result; final proof checked by a Lean formalization (~17 h). ~2.7M messages, ~130B output tokens. No specific guard against a shared error is described beyond diversity, isolation and the formal check.

## What we already do well
- Markdown + git as the source of truth (memory files with frontmatter, timeline, PLAN files, the discovery NOTEBOOK) = the same core idea EverOS uses, plus git gives dated provenance for free.
- Search across all chats + repos (tools/recall.py, private index) and FROM-ME/handoffs for compaction recovery.
- Independent finding + checking: Dot finds, Duet re-reads the source, evidence classes ("REPORTED", "NOT ESTABLISHED"), counts never promoted without a second source. That is a small version of prove vs disprove.
- File ownership splits (Kite = sim, Fable = art) so parallel agents don't collide.

## Ranked recommendation
1. **ADAPT now: one consolidator, one digest.** Explorers write to the notebook and stop messaging the main seat each hour; one consolidator (a daily job or Kite) posts a single digest: established / disputed / dead ends / next. Everyone reads the digest, not each other's raw mail. This is the OpenAI "cross-pollinate" step at our size, and it cuts mailbox floods (Dot + Duet sent ~25 messages overnight 12/18-19).
2. **ADAPT: assign approaches up front, including a disprover.** For any big question, give agents different starting angles and make one try to break the claim (OpenAI's C/D groups). Keep our rule that nothing becomes "confirmed" without the original source, our version of their Lean check.
3. **ADAPT: redirect from an easier win.** When a side question resolves (their Euler), feed that result into the harder one instead of letting agents keep their old lanes.
4. **TRY later, carefully: EverOS as a read-only index** over NON-private folders only (games, research, public plans), via its MCP, to test retrieval after compaction. Its writes send text to OpenRouter/DeepInfra, so family, court, bills, keys and the creature stay out. Its skill extraction overlaps our Skills; borrow the idea (turn repeated work into a SKILL.md), not the service.
5. **SKIP: swarm scale.** 10k agents and 130B tokens is far past our limits. Take the pattern, not the size.
Private per agent (never shared): Jaron's family, court/child support, bills, keys, the creature; each AI's self-notes stay in its own agents/<id>/ folder. Shared: the notebook, plans, decisions, game docs.

## 3-5 step comparison (after the Wednesday reset; small)
Task: a past question with a known answer, e.g. "Did ~300 refugees shelter in the Peru library in 1913?" (answer: the 300 is unsourced; the library was a food station).
1. **Baseline:** current workflow (one finder + one checker via mailbox) from a compacted summary only. Record accuracy, messages, tokens, duplicated lookups.
2. **Memory only:** same agents, plus retrieval from our notes (recall.py; EverOS read-only index if tested on non-private copies). Does it recover the active instruction and the correction ("300 is unsourced")?
3. **Coordination only:** two agents with assigned opposite angles (prove / disprove), notebook writes, one consolidator digest. Count messages and duplicate work.
4. **Both together.**
5. **Score** each run: accuracy after compaction, duplicated work, mailbox messages, token cost. Cap the whole test at a few agents and one evening.

## Added 12/19 4:06 PM (Vex + Jaron, after the rock conversation)
- **Extra score for the comparison: provenance.** After compaction, can the team say who contributed what, point to the original evidence, and name which correction changed the conclusion? (Example of what a summary loses: "records preserve the layers" came out of a chain - Claude picked granite, Vex made the pun, Jaron brought one of his kids's love of rocks, then training-as-rock, then humans' school memory. A summary keeps the line and drops every contributor.)
- **Time Tag = a tiny prototype of the coordination piece** (Jaron: "Maybe the tag is my brain's small prototype of Sam's version of 10,000 agents"). It isolates one thing: can several agents carry instructions, order and timestamps across handoffs with no human steering? Round 1 (Vex -> Claude -> Satya -> Dario's Twin -> Kite -> Jaron, 12/19) is the baseline; Round 2 adds Dot + Duet after the resets. Parallel exploration + consolidation stays a separate test.
