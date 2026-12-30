BUZZ: Update Claude Desktop on the MSI: fixes Windows freezes and lost files when archiving Code sessions.

# Anthropic (Claude apps, Claude Code, Cowork, API) - 2026-12-29

## Claude Desktop 20.3155 (dated Dec 24, small update Dec 28; not in earlier notes)
The Dec 28 build, 20.3155.2, lists no changes of its own. It builds on 20.3155.1, dated Dec 24.
https://claude.com/docs/cowork/changelog

- **Archiving Code sessions (Dec 24):** fixes two ways files could be lost: "Archive session" didn't list a file you had just edited, and after Undo, `.env` and other ignored files could disappear from the session's worktree.
  for Jaron: update before archiving Code sessions that have unsaved work or `.env` files.
- **Windows stability (Dec 24):** fixes several freezes (just after launch, or while a backup is busy on the disk), more stops and crashes when memory is nearly full, and the Code tab freezing after leaving a terminal.
  for Jaron: the MSI app should hang less.
- **Built-in browser and tasks (Dec 24):** fixes clicks sometimes hitting the wrong button, tabs closing with your typed text, and some task files not saving to Downloads during a backup or virus scan.
  for Jaron: browser jobs should be more reliable. Check anything important that Claude clicked through.
- **Connectors (Dec 24):** fixes repeated actions when a connector was slow (such as filing a ticket twice) and connectors staying signed out after a mistaken refusal. These are listed in the changelog's "3P" (third-party provider setups) section, so they may not apply to a normal subscription.
  for Jaron: possibly fewer duplicate actions and re-logins.
- **Claude Design (Dec 24):** the separate window is gone. Design now opens in the main Claude window or your browser.
  for Jaron: nothing for us unless you use Design.

## Nothing else new found
- No entries after Dec 24 on the Claude Code changelog (latest 2.1.358): https://code.claude.com/docs/en/changelog
- Latest on the apps changelog and API release notes is Dec 22: https://claude.com/changelog and https://platform.claude.com/docs/en/release-notes/overview
- No outages dated Dec 28 or 29 in the status feed: https://status.claude.com/history.atom
- Web searches showed no new reset, promo or pricing change.
- Long changelog pages were read from the top only.

## Still open
- 2x usage offer runs until Jan 3, 7pm Fort Wayne (checked on the official page today, end date unchanged).
  https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion
- Dec 27 cloud outage (yesterday's note): check files from cloud sessions used 5:40 to 6:30am Fort Wayne that day.
  https://status.claude.com/incidents/vvbkfxvwkx5m
- Carried from earlier notes, not rechecked today:
  - Claude Code advisor turns off by default Jan 5, 2027.
  - Proxy/custom CA: from Jan 5, 2027 the `/v1/messages/` path change applies to all paid plans.
  - Auto mode change Feb 16, 2027: keep Claude Code (2.1.345+) and Claude Desktop (19.9903.1+) updated.
  - Sonnet 5.6 errors if `CLAUDE_CODE_EXTRA_BODY` turns thinking off. Effort on 5.6 models starts at medium.
  - `CLAUDE_CONFIG_DIR`: if set, `~/.claude` instructions don't load, and it must not start with `~`.
  - Default subagent limit is 64. Lower with `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` if the MSI bogs down.
  - Hard rules belong in CLAUDE.md, not MEMORY.md.
