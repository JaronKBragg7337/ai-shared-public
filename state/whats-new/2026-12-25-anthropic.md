BUZZ: Update Claude Desktop on the MSI (19.56994.1): fixes Windows local MCP servers and updates ending long Code jobs.

# Anthropic (Claude apps, Claude Code, Cowork, API) - 2026-12-25

I found nothing released on Dec 24 or 25 that yesterday's note didn't already cover. Items 1 and 2 are from Dec 22 and were not in the last two notes.

## Catch-up

**1. Claude Desktop / Cowork 19.56994.1: Windows fixes** (Dec 22)
Fixes local MCP servers not starting after some installs, tasks failing to start when a mapped network drive isn't responding, and sign-in links doing nothing in some setups. Automatic updates now wait for long jobs in local Code sessions instead of ending them.
https://claude.com/docs/cowork/changelog#v19-56994-1
for Jaron: update Claude Desktop on the MSI, especially if a local connector (MCP) has stopped working.

**2. Same release: where Auto mode starts** (Dec 22)
If `autoModeEnabled` is true, new scheduled tasks and projects with a main chat now start in Auto mode, where a safety check decides most actions instead of you. Modes you already picked are kept.
https://claude.com/docs/cowork/changelog#v19-56994-1
for Jaron: when you create a scheduled task, check its mode and switch it if you want to approve actions yourself.

## Status

**3. Free limit reset has expired** (deadline was 2:59am today, Fort Wayne)
The 2x usage offer still runs until Jan 3, 7pm Fort Wayne. The promo page shows no extension.
https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion
for Jaron: good week for heavy jobs.

## Still open (carried from earlier notes, not rechecked today)
- Claude Code advisor turns off by default Jan 5, 2027.
- Proxy/custom CA: from Jan 5, 2027 the `/v1/messages/` path change applies to all paid plans.
- Auto mode change Feb 16, 2027: keep Claude Code (2.1.345+) and Claude Desktop (19.9903.1+) updated.
- Sonnet 5.6 errors if `CLAUDE_CODE_EXTRA_BODY` turns thinking off. Effort on 5.6 models starts at medium.
- `CLAUDE_CONFIG_DIR`: if set, `~/.claude` instructions don't load, and it must not start with `~`.
- Default subagent limit is 64. Lower with `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` if the MSI bogs down.
- Hard rules belong in CLAUDE.md, not MEMORY.md.
