BUZZ: Last day: use your free Claude limit reset before 2:59am tonight, Fort Wayne time (Settings > Usage).

# Anthropic (Claude apps, Claude Code, Cowork, API) - 2026-12-24

## Deadline today (rechecked today)

**1. Free limit reset expires Dec 24, 11:59pm PT** (2:59am Friday, Dec 25, Fort Wayne)
For plans started before Dec 21 at 10am PT. Apply it under Settings > Usage. It clears the 5-hour and weekly usage and is lost if unused. 2x usage continues to Jan 3, 7pm Fort Wayne.
https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion
for Jaron: if you haven't used it, use it today, ideally after a heavy job when your usage is high.

## New or not in earlier notes

**2. Claude Code 2.1.358** (Dec 24)
On Windows, auto mode now checks an `rm` in Git Bash whose target isn't written out (such as `cd out && rm -rf *`), instead of asking you or refusing.
https://code.claude.com/docs/en/changelog
for Jaron: may mean fewer stalls on the MSI during auto mode jobs. Update to 2.1.358.

**3. Guest passes in the holiday offer** (on the promo page; not in earlier notes, date added unknown)
Max gets 1 pass (after 31 days of paid web subscription) and Ultra gets 2. Each gives a friend new to paid Claude 7 days of Pro.
https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion
for Jaron: only useful if you're on Max or Ultra and want a friend to try Claude.

I found nothing else new in the apps changelog or API release notes since yesterday's note.

## Not new, still open (carried from earlier notes, not rechecked today)
- Claude Code advisor turns off by default Jan 5, 2027.
- Proxy/custom CA: from Jan 5, 2027 the `/v1/messages/` path change applies to all paid plans.
- Auto mode change Feb 16, 2027: keep Claude Code (2.1.345+) and Claude Desktop (19.9903.1+) updated.
- Sonnet 5.6 errors if `CLAUDE_CODE_EXTRA_BODY` turns thinking off. Effort on 5.6 models starts at medium.
- `CLAUDE_CONFIG_DIR`: if set, `~/.claude` instructions don't load, and it must not start with `~`.
- Default subagent limit is 64. Lower with `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` if the MSI bogs down.
- Hard rules belong in CLAUDE.md, not MEMORY.md.
