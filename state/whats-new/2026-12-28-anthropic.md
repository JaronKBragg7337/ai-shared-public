BUZZ: Used cloud Claude Code or Cowork Dec 27, 5:40-6:30am? Check those files and keep the old session.

# Anthropic (Claude apps, Claude Code, Cowork, API) - 2026-12-28

## Cloud session outage may have damaged files (Dec 27)
Some Claude Code on the web and Cowork cloud sessions stopped responding because of a problem at an upstream cloud provider. It is marked resolved. Anthropic says some files may be missing or damaged in sessions, chats and project threads used between 10:40 and 11:30 UTC (5:40 to 6:30am Fort Wayne). Its advice: check those files, continue in a new session, and don't delete or archive the old one. Yesterday's note missed this.
https://status.claude.com/incidents/vvbkfxvwkx5m
for Jaron: if any cloud job or scheduled task of yours was running early Sunday, check its files before relying on them.

## No new releases found
I found no product releases or plan changes dated after Dec 24. Checked the newest entries on these pages (long pages were read from the top only), plus web searches:
- Claude Code changelog (latest 2.1.358, Dec 24): https://code.claude.com/docs/en/changelog
- Cowork/Desktop changelog (latest 19.56994.1, Dec 22): https://claude.com/docs/cowork/changelog
- Apps changelog (latest Dec 22): https://claude.com/changelog
- API release notes (latest Dec 22): https://platform.claude.com/docs/en/release-notes/overview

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
