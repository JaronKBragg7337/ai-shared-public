BUZZ: none

# Anthropic (Claude apps, Claude Code, Cowork, API) - 2026-12-21

Nothing new.

- Claude Code changelog still tops out at 2.1.353 (Dec 18). No newer release. Source: https://code.claude.com/docs/en/changelog
- Search found no official Anthropic product news dated Dec 19-21. Only older items from third-party sites. for Jaron: nothing for us.

## Not new, still open
- Update Claude Code to 2.1.353 if not already.
- Proxy/custom CA: from Jan 5, 2027 the `/v1/messages/` path change applies to all paid plans.
- `CLAUDE_CONFIG_DIR`: if set, `~/.claude` instructions don't load (2.1.347), and it must not start with `~`.
- Default subagent limit is 64 (2.1.349). Lower with `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` if the MSI bogs down.
- Hard rules belong in CLAUDE.md, not MEMORY.md (2.1.348).
