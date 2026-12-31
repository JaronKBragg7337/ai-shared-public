BUZZ: Update and restart Claude Desktop on the MSI: it removes a hidden device check Anthropic ran Dec 15-27.

# Anthropic (Claude apps, Claude Code, Cowork, API) - 2026-12-30

## Hidden device check in Claude Desktop, now removed (announced Dec 29)
Anthropic ran a "fraud prevention test" in Claude Desktop from Dec 15 to 27, on fewer than 10% of Free, Pro, Max and Ultra accounts that used it. It collected hashed device IDs, hardware details, security and network settings (including VPN or proxy use), region, remote access or work management, and whether certain tools were present. Anthropic says it did not read chats, documents or typing, and that it is deleting the data (except where law requires keeping it). Claude Code in the terminal was not included.
Fixed versions: 20.3155.2 or newer on the default (Stable) channel, 20.9373.0+ on Latest, 19.39161.8+ on Staggered. The iPhone and Android apps had similar test code; it is turned off, and updates removing it are still coming. Yesterday's note did not catch this.
A leftover "Umber Finch" file does not by itself mean data was collected.
https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude
for Jaron: check the Claude Desktop version on the MSI, update and restart if older, and install phone app updates when they show up. Nothing else is needed to get the data deleted.

## Claude Desktop 20.10192 (Dec 29)
https://claude.com/docs/cowork/changelog
- **Scheduled tasks:** fixes a new time being lost if saved just as the task ran, and Claude's changes to instructions being lost while you edited the name, time or model.
  for Jaron: recheck times and instructions on any task you edited recently.
- **Folders and drafts:** fixes tasks losing a folder for good if its disk wasn't connected at startup, and drafts and some settings being lost at launch on some PCs with Claude on a second drive.
  for Jaron: if a task has already lost a folder, add it again.
- **Windows and Code tab:** fixes the app sometimes closing when Claude stopped a command, programs Claude opened closing without asking to save at shutdown or restart, and Claude not retrying after a lost connection if you had sent a message while it worked.
  for Jaron: fewer stalled or lost jobs on the MSI.
- **Tasks and browser:** fixes many failures when the task workspace ran out of memory and some forms being sent twice. After a crash, Claude is now told not to repeat finished steps.
  for Jaron: less chance of duplicate posts or submissions.
- **Pasting warning:** pasting from Office or web pages can still change some symbols (25 μg can become 25 mg).
  for Jaron: check units and doses in anything you paste in.

## Nothing else new found
- Claude Code changelog: newest is still 2.1.358 (Dec 24). https://code.claude.com/docs/en/changelog
- Apps changelog and API release notes: newest is still Dec 22. https://claude.com/changelog and https://platform.claude.com/docs/en/release-notes/overview
- No outages dated Dec 29 or 30 in the status feed: https://status.claude.com/history.atom
- My searches showed no new reset, promo or pricing change.
- Long changelog pages were read from the top only.

## Still open
- 2x usage offer runs until Jan 3, 7pm Fort Wayne (checked on the official page today, unchanged).
  https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion
- Dec 27 cloud outage: check files from cloud sessions used 5:40 to 6:30am Fort Wayne that day.
  https://status.claude.com/incidents/vvbkfxvwkx5m
- Carried from earlier notes, not rechecked today:
  - Claude Code advisor turns off by default Jan 5, 2027.
  - Proxy/custom CA: from Jan 5, 2027 the `/v1/messages/` path change applies to all paid plans.
  - Auto mode change Feb 16, 2027: keep Claude Code (2.1.345+) and Claude Desktop (19.9903.1+) updated.
  - Sonnet 5.6 errors if `CLAUDE_CODE_EXTRA_BODY` turns thinking off. Effort on 5.6 models starts at medium.
  - `CLAUDE_CONFIG_DIR`: if set, `~/.claude` instructions don't load, and it must not start with `~`.
  - Default subagent limit is 64. Lower with `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` if the MSI bogs down.
  - Hard rules belong in CLAUDE.md, not MEMORY.md.
