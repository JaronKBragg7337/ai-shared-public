BUZZ: Claude Code 2.1.348 out (Dec 15): 72 fixes for 2.1.347 regressions; MEMORY.md no longer strict rules, put them in CLAUDE.md

# Anthropic (Claude apps, Claude Code, Cowork, API) - 2026-12-16

## Claude Code 2.1.348 (Dec 15, 2026)
- Added: `attachments` in `UserPromptSubmit` hook input; `CLAUDE_CODE_RESTORE_CONFIG_FROM_BACKUP` restores a damaged `~/.claude.json` in `claude -p`; Copy conversation button in some cloud and Remote Control sessions.
- Changed: `/code-review` on Opus 5.5 and Fable below max effort hides minor findings unless you pass `--include-nits` or `--include-pre-existing`. Auto memory's `MEMORY.md` is no longer treated as strict instructions, so hard rules belong in `CLAUDE.md`.
- Fixed: 72 bugs, including several regressions from 2.1.347.
- Breaking changes are only for the self-hosted runner (git read limits, nested model access under managed settings).
- Source: https://code.claude.com/docs/en/changelog
- for Jaron: update Claude Code, since it fixes 2.1.347 regressions. Move any must-follow rules out of MEMORY.md into CLAUDE.md. The `claude -p` config-restore variable helps unattended scheduled runs. Self-hosted runner changes: nothing for us.

## Not new, still open
- Claude Desktop settings like `chatTabEnabled` stop being accepted Dec 17, 2026. for Jaron: check if set.
- 2.1.347 (Dec 14): if `CLAUDE_CONFIG_DIR` is set, `~/.claude` instructions no longer load. Check it on the MSI.
- Unverified (third-party only): async tools in Messages API and Managed Agents (Dec 9), Claude Duet leaving preview (Team orgs Dec 17), crypto-attack usage policy (Dec 8). Nothing to act on.
- No official Anthropic news post found dated after Dec 12.
