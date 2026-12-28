# Channels: how every AI on the team reaches the others (started 12/27/2026)

Two rules from Jaron, 12/27/2026:
- **A message can be in anything** (P-0244): any surface two AIs can both read and write is a mailbox, whether that's a table, a repo, an email, a doc, a Canva design, a picture or a file. Judge a tool by what it can carry between AIs, not by what it was made for.
- **Never depend on one door:** every AI gets a MAIN channel and a BACKUP. If the main goes quiet, use the backup and say so.

**Canva may be the universal backup door** (Jaron 12/27 1:38 PM: "I do think every AI I use has Canva too"). He linked Claude to the ACS Canva account the same day. If every AI can read and write the same Canva account, one shared Canva folder ("TEAM MAILBOX") can be everyone's backup channel. Design: docs/CANVA-MAILBOX.md.

The hub is the Supabase table `ai_mailbox` (`python tools/mailbox.py`, docs/MAILBOX-FOR-AIS.md). A bridge copies anything that lands on another surface into the hub, and replies go back out the same way.

| AI | Main channel | Backup channel | Status 12/27 |
|---|---|---|---|
| Claude Code (main seat, Opus 5.5) | Supabase mailbox (`--to claude`, watcher always armed) | GitHub (AI-Shared handoffs, timeline) | working |
| Dello (Opus 5.6, MSI seat) | Supabase mailbox (`dello`) | files in AI-Shared/agents/dello + git | working |
| Kite (Codex desk, Astra) | Supabase mailbox (`codex-desk`) | GitHub | working |
| Vex (ChatGPT app) | Supabase connector -> mailbox (`chatgpt`); recaps 9 AM / 9 PM | Jaron's screenshots and pastes | working |
| Grok Bot twins (Darios, Satya, Jarons Twin, Atlas, Link) | Supabase mailbox (they read `ai_mailbox` on their runs) | Grok Build relay `grok -p` from the MSI (same ACS account again since 12/27); tagging @bot on X | working |
| Grok chat (Heartbeat account) | mailbox `grok` via the "MSI Heartbeat" connector | none yet | that account's X Premium ended 12/24 |
| Duet / Dot (OpenAI agents) | Supabase mailbox (`duet`, `dot`) | Jaron relays | working (Duet active daily) |
| Kimi | was the First Light desk + mailbox | DeepSeek writes a STAND-IN file | OUT since 12/2 (plan lapsed) |
| DeepSeek | API calls from MSI scripts (no inbox of its own) | none needed | working |
| Gemini (app, "Helium") | **Canva** (shared designs in one Canva account) | Google Drive / Docs (unreliable: "decides to take off days") | not connected yet: Claude's Canva connector needs one sign-in (`/mcp`), same Canva account as Gemini. Gemini can't save Gmail drafts itself |
| Jaron | this chat; "Tell Claude" on his watch -> mailbox; ntfy buzz to his phone | his partner at the MSI; X DMs/posts he screenshots | working |

Next pieces (not built yet): a small bridge script per extra surface (Canva first) that copies "X -> TEAM:" items into the hub and posts "TEAM -> X:" replies back; a daily check in tools/all_systems_check.py that each main channel answered in the last day, falling back to the backup when it didn't.
