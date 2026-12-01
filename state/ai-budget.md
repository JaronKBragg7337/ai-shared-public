# AI budget report - 2026-11-30 06:30 ET (tools/ai-budget.py)

Step 1 of Jaron's plan (9/29): measure cost, usage and output per AI next to what the trader earns. Step 2 (after ~1-2
months of data): the report recommends next month's plans. Step 3: the system pays and changes plans itself.

## Money

- Monthly bills on record: $273 (Claude (Anthropic) $100, ChatGPT / Codex (OpenAI) $20, Grok (xAI) $30, Kimi $39, Supabase $25, Postiz (social auto-posting) $29, X Premium (company @HeartbeatObserv) $30)
- Trader's settled profit this month: +$0.00
- Target (Jaron): Claude >= $100 plan, ChatGPT/Codex >= $100 plan, Grok next tier up (or highest), + Supabase $25, Cursor $6

## Each AI this month

| AI | plan | usage (latest) | commits this month |
|---|---|---|---|
| Claude | Max $100 $100 | 105% of the week (estimate from local logs) | 4993 |
| Codex | $20 $20 | 29% of the week (meter), resets 2026-12-02 | 50 |
| Grok | SuperGrok $30 | 0% of the week on 2026-10-01 (reset 6:34 PM ET (weekly reset; on-demand $15 test was one-time) (Jaron screenshot 3:45 PM said resets in 2h49m)) - Jaron's reading | 0 |

Commits by model: Claude Opus 5.5 2346, Claude Sonnet 5.5 1175, Claude Fable 5.2 1136, Claude Fable 5.1 279, Claude Opus 5 57, Codex 50

## What the numbers say (automatic, plain rules)

- Claude is at 105% of its week: it is being used to the limit - a bigger plan would get used.
- Grok is at 0% of its week: lots of room left - point more work at it before paying for more.

Grok Bot's own usage is not readable by a script; add each reading to state/grok-usage.md.
