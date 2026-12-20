BUZZ: Claude Code 2.1.353 out (Dec 18): 90 fixes, scheduled-task failure reports, safer rewind/purge, auth sign-out fix

# Anthropic (Claude apps, Claude Code, Cowork, API) - 2026-12-19

## Claude Code 2.1.353 (Dec 18, 2026)
- Added: `earlier_results` in `claude -p --output-format json` (answers of earlier turns when background work starts another turn); `ctrl+x d` denies a blocked site/command and moves on; `claude doctor` warns about Windows-style sandbox paths in settings and shows Claude in Chrome policy status; skills from MCP servers now generally available; retirement warning for Opus 4.1 (Bedrock Jan 8, 2027); scheduled task notifications can report runs that start and then fail; `/claude-api` skill adds Managed Agents guides (C#) and batch/file guides (Ruby, Rust).
- Changed: auto mode now sees your block rules (`permissions.deny`, `autoMode.soft_deny`, `autoMode.hard_deny`) on every provider. MCP sign-in asks you to confirm after the browser step. Folder trust dialog simplified. `disableAllHooks`, `disableSkillShellExecution` and `skipWebFetchPreflight:false` in user settings now override a project's `.claude/settings.json`. `mcp_tool` hooks block the action if the server connection is lost (set `"onFailure": "continue"` to allow). With `ANTHROPIC_AUTH_TOKEN` plus a custom `ANTHROPIC_BASE_URL`, the `x-api-key` header is set only by `ANTHROPIC_API_KEY`, `apiKeyHelper` or a custom header (set one if a proxy returns 401). Desktop notifications show session name and reply start (turn off in `/config`). Native installs from Jan 6, 2027 won't downgrade if a channel moves back before 2.1.353.
- Improvements: lower CPU during a turn; workflows can continue by themselves after a restart in cloud and Remote Control sessions; `claude --resume` handles desktop-app sessions better; auto-compact timing fixed on Bedrock/Vertex/Foundry.
- Fixed 90 bugs, including: sign-out during token renewal, `/rewind` overwriting files after `/resume`, `claude purge` deleting shared memory, `find -prune -delete` deleting files, background commands dying when the terminal closes, stopped commands restarting, MCP tool calls running twice, auto mode denials on Opus 5, bash commands never running when a login file starts another shell with `exec`.
- Claude Code on the web: servers supporting only DSA/old Diffie-Hellman end on or after Jan 4, 2027. Self-hosted runner and Ghostty/kitty/VoiceOver items: nothing for us.
- Source: https://code.claude.com/docs/en/changelog
- for Jaron: update Claude Code. The rewind, purge, background-command and sign-out fixes protect unattended runs on the MSI. The scheduled-task failure notices help him know when a job broke. If any shell login file launches another shell with `exec`, this fixes commands not running. Check `settings.json` hook disable flags if a project relied on overriding them.

## Other
- No new official Anthropic news post found dated Dec 18. Secondary sources only repeat earlier items (Claude Design now inside chats, Word/PowerPoint/Outlook update Dec 16, iPhone widgets Dec 14), unverified. for Jaron: nothing for us.

## Not new, still open
- Proxy/custom CA: from Jan 5, 2027 `/v1/messages/` path change applies to all paid plans.
- `CLAUDE_CONFIG_DIR`: if set, `~/.claude` instructions don't load (2.1.347), and it must not start with `~`.
- 2.1.349: default subagent limit 64. Lower with `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` if the MSI bogs down.
- Hard rules belong in CLAUDE.md, not MEMORY.md (2.1.348).
