BUZZ: Claude Code 2.1.337: cloud scheduled tasks now allow one-time/custom cron; claude -p now exits 1 if auto mode skips a check

# Anthropic (Claude apps, Claude Code, Cowork, API) - 2026-12-06

Web search found nothing new (index still stale). The official Claude Code changelog was opened directly and shows four new releases since 12/01.

## Claude Code 2.1.337 (Dec 4)
- Background skills in Desktop, cloud and Remote Control sessions; `/plugin install <git address>`.
- `claude -p` and SDK runs now end with is_error true and exit code 1 when auto mode couldn't check an action. Opt out: CLAUDE_CODE_DISABLE_UNCHECKED_ACTIONS_ERROR=1.
- Source: https://code.claude.com/docs/en/changelog
- for Jaron: if any scripted/nightly `claude -p` job suddenly reports failure, this is why. Set the opt-out variable if it's noise.

## Claude Code 2.1.336 and 2.1.335 (Dec 3)
- `claude mcp add --web` adds a remote MCP server as a claude.ai connector (paid plans). Computer use approvals now expire after 2 hours idle (24 hours max). WebFetch gives up after 30 seconds of silence. New Interrupt hook event. Auto mode reviews more Bash/PowerShell commands.
- Source: https://code.claude.com/docs/en/changelog
- for Jaron: computer use will ask for approval again after idle time, so expect re-prompts on long unattended runs. Connectors via `--web` could share MCP tools with the phone app.

## Claude Code 2.1.334 (Dec 1)
- Cloud scheduled tasks now support one-time and custom cron frequencies. Auto-compact now defaults to about 400K on most 1M models. Folder-level REVIEW.md for /code-review.
- Source: https://code.claude.com/docs/en/changelog
- for Jaron: one-time cloud tasks are handy for "run this once tomorrow" jobs without the MSI being on. Earlier auto-compact may change how long sessions feel.

## Not new, still open
- Opus 4.8 fast mode was removed 11/30. For Jaron: make sure no script or setting still points at it; use Opus 5.5.
