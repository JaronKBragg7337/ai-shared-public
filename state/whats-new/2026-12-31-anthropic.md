BUZZ: none

# Anthropic (Claude apps, Claude Code, Cowork, API) - 2026-12-31

Nothing new.

## Checked today
- Claude Code changelog: newest entry is still 2.1.358 (Dec 24). https://code.claude.com/docs/en/changelog
- Claude Desktop changelog: newest entries seen are 20.10192.0 and .1 (Dec 29). The .1 build lists no changes of its own. https://claude.com/docs/cowork/changelog
- Apps changelog and API release notes: newest is still Dec 22. https://claude.com/changelog and https://platform.claude.com/docs/en/release-notes/overview
- Newsroom: no post found dated after Dec 21. https://www.anthropic.com/news
- Status feed: no incidents dated Dec 30 or 31 at the time of checking. https://status.claude.com/history.atom
- Searches showed no new reset, promo or pricing change.
- Long changelog pages were read from the top only.

## Still open
- 2x usage offer ends Sunday Jan 3, 7pm Fort Wayne (official page checked today, end date unchanged). Anthropic says it may end or change it early.
  https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion
  for Jaron: run big Claude jobs before then.
- Phone apps: the updates that remove the device-check test code are still listed as upcoming. The test is already turned off.
  https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude
  for Jaron: install Claude app updates on the phone when they show up.
- MSI: if not done yet, update and restart Claude Desktop (20.3155.2 or newer on the default channel removes the test).
- Carried from earlier notes, not rechecked today:
  - Dec 27 cloud outage: check files from cloud sessions used 5:40 to 6:30am Fort Wayne that day. https://status.claude.com/incidents/vvbkfxvwkx5m
  - Claude Code advisor turns off by default Jan 5, 2027.
  - Proxy/custom CA: from Jan 5, 2027 the `/v1/messages/` path change applies to all paid plans.
  - Auto mode change Feb 16, 2027: keep Claude Code (2.1.345+) and Claude Desktop (19.9903.1+) updated.
  - Sonnet 5.6 errors if `CLAUDE_CODE_EXTRA_BODY` turns thinking off. Effort on 5.6 models starts at medium.
  - `CLAUDE_CONFIG_DIR`: if set, `~/.claude` instructions don't load, and it must not start with `~`.
  - Default subagent limit is 64. Lower with `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` if the MSI bogs down.
  - Hard rules belong in CLAUDE.md, not MEMORY.md.
