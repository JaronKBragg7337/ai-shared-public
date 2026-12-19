BUZZ: Claude Code 2.1.352 out (Dec 17): fixes sign-out during token renewal, faster Windows Grep/Glob; proxy rule change Jan 5

# Anthropic (Claude apps, Claude Code, Cowork, API) - 2026-12-18

## Claude Code 2.1.352 (Dec 17, 2026)
- Added: `/code-review --stack` (reviews a branch plus the branches stacked under it); deny/ask rules on a single MCP tool parameter; `/diff` tabs per repository; `OTEL_LOG_TOOL_NAMES`; `/claude-api` skill covers Rust; startup warning if `CLAUDE_CONFIG_DIR` starts with `~` (not expanded); `/doctor` warns about slow shell startup; fast mode (`/fast`) for Opus 5.5 and newest Fable on Google Cloud.
- Changed: auto mode blocks a flagged recursive delete even if an ask rule covers it. Scheduled tasks whose model your org disabled run on the newest allowed model in the same family. MCP event subscriptions no longer end after 30 minutes in Remote Control, VS Code and Desktop. Artifact tool uploads up to 32 MiB. Removed the experimental XAA MCP sign-in (normal OAuth in `/mcp` instead).
- Proxy/TLS: Pro, Max and Ultra sessions behind a proxy or custom CA may send some requests to `/v1/messages/` paths. From Jan 5, 2027 this applies to all paid plans.
- Windows: Grep and Glob are faster. Set `USE_BUILTIN_RIPGREP=0` with `rg` on PATH to opt out.
- Fixed 73 bugs, including: sessions signing out during token renewal, expired claude.ai logins showing the wrong account, `claude -p` results holding only part of the reply, transcripts growing by gigabytes because every compaction saved all tool calls, regressions from 2.1.348/349, subagent and background agent resume problems, and `claude purge` deleting a similarly named project's sessions.
- Self-hosted runner breaking changes (log text, EnterWorktree with submodules): nothing for us.
- Source: https://code.claude.com/docs/en/changelog
- for Jaron: update Claude Code. The sign-out and login fixes help persistent logins on the MSI. The `claude -p` partial-reply fix and the transcript-size fix help unattended scheduled runs. Faster Windows Grep/Glob is a free speedup. Only matters if he uses a proxy or custom CA: Jan 5 rule change. Check that `CLAUDE_CONFIG_DIR` (if set) doesn't start with `~`.

## Other
- No new official Anthropic news post found after Dec 12. Search turned up nothing new for Dec 17.

## Not new, still open
- Claude Desktop settings like `chatTabEnabled` stopped being accepted Dec 17. for Jaron: check if set.
- 2.1.347 (Dec 14): if `CLAUDE_CONFIG_DIR` is set, `~/.claude` instructions no longer load. Check it on the MSI.
- 2.1.348: hard rules belong in CLAUDE.md, not MEMORY.md.
- 2.1.349: default subagent limit 64. Lower with `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` if the MSI bogs down.
