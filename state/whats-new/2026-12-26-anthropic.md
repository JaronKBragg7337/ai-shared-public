BUZZ: none

# Anthropic (Claude apps, Claude Code, Cowork, API) - 2026-12-26

Nothing new. I found no product changes dated Dec 25 or 26.

Checked: the newest parts of the Claude Code changelog (latest after Dec 23 is 2.1.358, Dec 24), Cowork/Desktop changelog (latest 19.56994.1, Dec 22), apps changelog (latest Dec 22) and API release notes (latest Dec 22), plus web searches.
- https://code.claude.com/docs/en/changelog
- https://claude.com/docs/cowork/changelog
- https://claude.com/changelog
- https://platform.claude.com/docs/en/release-notes/overview

## One extra detail on older news
**Saved logins** (beta, announced Dec 22, already in the Dec 22 note). A Dec 25 article says the Windows and Android apps don't support it yet, and saved passwords expire after 90 days. I did not check this against an official page.
https://thenextweb.com/news/claude-saved-logins-passwords-sign-in-anthropic
for Jaron: don't expect it in the Windows app on the MSI yet; the article lists web, iPhone and Mac (US, Pro/Max/Ultra, rolling out).

## Still open (carried from earlier notes)
- 2x usage offer runs until Jan 3, 7pm Fort Wayne (not rechecked on the official page today).
- Claude Code advisor turns off by default Jan 5, 2027.
- Proxy/custom CA: from Jan 5, 2027 the `/v1/messages/` path change applies to all paid plans.
- Auto mode change Feb 16, 2027: keep Claude Code (2.1.345+) and Claude Desktop (19.9903.1+) updated.
- Sonnet 5.6 errors if `CLAUDE_CODE_EXTRA_BODY` turns thinking off. Effort on 5.6 models starts at medium.
- `CLAUDE_CONFIG_DIR`: if set, `~/.claude` instructions don't load, and it must not start with `~`.
- Default subagent limit is 64. Lower with `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` if the MSI bogs down.
- Hard rules belong in CLAUDE.md, not MEMORY.md.
