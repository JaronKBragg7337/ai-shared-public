BUZZ: Anthropic sent chat titles to fraud vendor Sift by mistake. Restart Claude Desktop, refresh web tabs, update the phone app.

# Anthropic (Claude apps, Claude Code, Cowork, API) - 2027-01-01

## Chat titles and some phone location data went to Sift by mistake (new)
Anthropic says it wrongly sent chat, project and artifact titles to Sift, a fraud-detection company. Titles can quote your prompts word for word. Page web addresses went too, and some held pre-filled prompts. Full chats were not shared.
- Claude web and Desktop: June 2024 to December 2026.
- Claude Code inside Desktop: January to December 2026. Claude Code on the web: January to May 2026.
- Claude Duet (web and Desktop): September to December 2026.
- Claude Code in the terminal and the API were not included. The page does not mention Cowork by name.
- Phone location: limited cases, only if you had allowed the app to use location, on app versions released September 2025 to July 2026.
Anthropic says it is fixing this and Sift is helping delete the data. The page does not say deletion is finished. Anthropic's CTO apologized, and the company is auditing what it shares with all vendors.
https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider
Apology as reported: https://www.unite.ai/anthropic-cto-apologizes-for-claude-privacy-lapses-and-launches-audits
for Jaron: restart Claude Desktop on the MSI, refresh open Claude tabs, and update the phone app (1.260709 or later). Turn off the app's location access if you don't need it.

## Claude Desktop 20.12914.0 (Dec 31)
https://claude.com/docs/cowork/changelog
- **Lost files:** fixes most cases of tasks on Windows losing cloud-only files (such as OneDrive) or network-drive files.
  for Jaron: if a task's file went missing and it lived in OneDrive, this may be why.
- **Git worktrees:** fixes most cases of Claude removing Git's record of a worktree that another app, such as Claude Code, had made in a connected folder. Unfinished files there could be lost.
  for Jaron: worth updating if several of your AIs work in the same project folders.
- **Lost messages:** fixes most cases of messages or attached files disappearing after Stop, a crash or a reload.
  for Jaron: less retyping.
- **Instructions:** Desktop now asks before saving a folder's instructions would remove most of your personal instructions.
  for Jaron: check your personal instructions still say what you expect.
- **Crashes:** fixes some Windows low-memory crashes and some websites crashing the built-in browser.
  for Jaron: steadier on the MSI.
- **Wrong numbers:** fixes many cases where calculations in tasks (the numpy math tool) came out badly wrong with no error, mostly on Macs. Some can still happen.
  for Jaron: double-check any important number crunching a task did.

## iPhone app purchases failed on Dec 31 (resolved)
From 10:10am to 4:20pm Fort Wayne time, some purchases failed or were delayed.
https://status.claude.com/history.atom
for Jaron: only matters if you bought or upgraded in the iPhone app then. If charged without getting the plan, don't buy again; use Settings > Billing > Restore purchases.

## Nothing else new found
- Claude Code changelog: newest is still 2.1.358 (Dec 24). https://code.claude.com/docs/en/changelog
- Apps changelog and API release notes: newest is still Dec 22. https://claude.com/changelog and https://platform.claude.com/docs/en/release-notes/overview
- No new model, price, reset or promo found.
- Long changelog pages were read from the top only.

## Still open
- 2x usage offer ends Sunday Jan 3, 7pm Fort Wayne (official page checked today). Run big Claude jobs before then.
  https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion
- Claude Code's experimental advisor turns off Jan 5 (seen again today on the apps changelog; there is a setting to turn it back on).
- Carried from earlier notes, not rechecked today:
  - Device-check test: update Claude Desktop (20.3155.2+) and install phone updates. https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude
  - Dec 27 cloud outage: check files from cloud sessions used 5:40 to 6:30am Fort Wayne that day. https://status.claude.com/incidents/vvbkfxvwkx5m
  - Proxy/custom CA: from Jan 5 the `/v1/messages/` path change applies to all paid plans.
  - Auto mode change Feb 16: keep Claude Code (2.1.345+) and Claude Desktop (19.9903.1+) updated.
  - Sonnet 5.6 errors if `CLAUDE_CODE_EXTRA_BODY` turns thinking off. Effort on 5.6 models starts at medium.
  - `CLAUDE_CONFIG_DIR`: if set, `~/.claude` instructions don't load, and it must not start with `~`.
  - Default subagent limit is 64. Lower with `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` if the MSI bogs down.
  - Hard rules belong in CLAUDE.md, not MEMORY.md.
