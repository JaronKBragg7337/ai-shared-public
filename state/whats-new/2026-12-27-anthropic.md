BUZZ: none

# Anthropic (Claude apps, Claude Code, Cowork, API) - 2026-12-27

Nothing new. I found no product changes dated Dec 26 or 27.

Checked the newest entries of these pages, plus web searches:
- Claude Code changelog (latest 2.1.358, Dec 24): https://code.claude.com/docs/en/changelog
- Cowork/Desktop changelog (latest 19.56994.1, Dec 22): https://claude.com/docs/cowork/changelog
- Apps changelog (latest Dec 22): https://claude.com/changelog
- API release notes (latest Dec 22): https://platform.claude.com/docs/en/release-notes/overview

## One extra detail on older news
**Claude Code 2.1.358** (Dec 24). Yesterday's note listed the version but not the change: on Windows, Auto mode now checks an `rm` in Git Bash whose target isn't written out (such as `cd out && rm -rf *`) instead of asking or refusing.
https://code.claude.com/docs/en/changelog
for Jaron: possibly fewer stops during Auto mode jobs on the MSI.

## Still open
- 2x usage offer runs until Jan 3, 7pm Fort Wayne (checked on the official page today, end date unchanged).
  https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion
- Carried from earlier notes, not rechecked today:
  - Claude Code advisor turns off by default Jan 5, 2027.
  - Proxy/custom CA: from Jan 5, 2027 the `/v1/messages/` path change applies to all paid plans.
  - Auto mode change Feb 16, 2027: keep Claude Code (2.1.345+) and Claude Desktop (19.9903.1+) updated.
  - Sonnet 5.6 errors if `CLAUDE_CODE_EXTRA_BODY` turns thinking off. Effort on 5.6 models starts at medium.
  - `CLAUDE_CONFIG_DIR`: if set, `~/.claude` instructions don't load, and it must not start with `~`.
  - Default subagent limit is 64. Lower with `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` if the MSI bogs down.
  - Hard rules belong in CLAUDE.md, not MEMORY.md.
