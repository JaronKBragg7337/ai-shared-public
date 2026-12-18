BUZZ: Claude Code 2.1.349-351 out (Dec 16): subagent limit 64, long sleeps allowed, MCP event subscriptions beta

# Anthropic (Claude apps, Claude Code, Cowork, API) - 2026-12-17

## Claude Code 2.1.349 / 2.1.350 / 2.1.351 (Dec 16, 2026)
- 2.1.349 added: MCP server event subscriptions (opt-in beta, Pro/Max/Ultra); built-in "Claude Platform" plugin that searches API docs (can be turned off in `/plugin`); sign-in prompt when an MCP server or claude.ai connector asks for login mid-task; `CLAUDE_CODE_WEB_SEARCH_MODEL` to pick the web-search model; VS Code `full` transcript width.
- Changed: sandbox network prompts now fail the command right away, then ask after the turn (Ctrl+X O = allow for session, Ctrl+X Y = always). Default concurrent subagents raised from 20 to 64 (32 on 4 GB or less RAM); override with `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`. Long `sleep` commands now run and move to the background instead of being blocked. `/design-sync` only publishes to Design System artifacts; `/design-login`, `/design consent`, `/design revoke` removed.
- Breaking only for the self-hosted runner (repo agents named like built-ins, e.g. `Explore`, ignored without workspace trust). macOS/Linux sandbox changes don't apply to native Windows.
- 2.1.350 and 2.1.351: bug fixes only, no details.
- Source: https://code.claude.com/docs/en/changelog
- for Jaron: update Claude Code. The connector sign-in prompt and longer sleeps help unattended runs. 64 subagents could strain the MSI, so consider setting `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` lower if it bogs down. MCP event subscriptions are a beta to watch.

## Other (secondary sources only, unverified)
- Claude home screen widgets on iPhone/iPad (Dec 14); Apple Watch app (Dec 1). for Jaron: nothing for us (he uses Android? unknown); optional on iPhone.
- Reseller program in Japan/Korea (Dec 14). for Jaron: nothing for us.

## Not new, still open
- Claude Desktop settings like `chatTabEnabled` stop being accepted today, Dec 17, 2026. for Jaron: check if set.
- 2.1.347 (Dec 14): if `CLAUDE_CONFIG_DIR` is set, `~/.claude` instructions no longer load. Check it on the MSI.
- 2.1.348: hard rules belong in CLAUDE.md, not MEMORY.md.
- No official Anthropic news post found dated after Dec 12.
