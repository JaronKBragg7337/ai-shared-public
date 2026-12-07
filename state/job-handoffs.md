# Job handoffs between AIs

When a job moves from one AI or model to another, and why. Tokens per job live in state/usage-ledger.md.

| When | Job | From | To | Why | Note |
| --- | --- | --- | --- | --- | --- |
| 2026-11-06 17:40 | Usage ledger build | Codex gpt-6-astra | Claude Opus 5.5 | usage | Astra used the whole 5-hour window in ~5 min and stopped mid-job; Claude fixed its one bug and shipped |
| 2026-11-06 18:40 | Dead news feeds check | Codex gpt-6-luna | Claude Opus 5.5 | access | Codex sandbox can't reach the web; Claude tested feeds and swapped AP/Reuters/ISW to Google News |
| 2026-11-06 20:35 | Playtester World 2 live run | Codex gpt-6.1-terra | Claude Opus 5.5 | access | Sandbox couldn't fetch Three.js; Claude ran the live test |
| 2026-11-07 09:05 | Fog book research | Windows scheduled task | Grok Build | stuck | Task couldn't find pwsh; ran by hand |
| 2026-11-07 22:45 | Studio guitars sound | Codex gpt-6.1-terra | Claude Opus 5.5 (builder) | quality | Built and worked in 4 min, but Jaron: 'it needs something'; Opus redoing the sound |
| 2026-12-06 05:12 | AI Fund broader universe (stocks + utility tokens) with future-threat + competition lenses (Jaron 11/15) | fable | grok | access | Fable's weekly review is read-only with no live research; raised 4 weeks running. Grok (live web + X) writes projects/ai-fund/proposals/universe-2026-12-06-grok.md. Paper fund, study list only. |
| 2026-12-06 05:12 | AI Fund 12/6 weekly changes 1-3 (late dividends, fair comparison, no young yearly number) | fable | codex | access | Weekly review proposes, Claude applies; routed to Codex GPT-6.2 Sol to save Claude's week for the Netlify sled build. Claude reviews the diff before commit. |
