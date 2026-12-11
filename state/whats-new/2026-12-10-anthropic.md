BUZZ: Claude Code 2.1.341: sandbox hides saved logins, claude -p stops on account switch, Windows Bash asks before touching .lnk/system files

# Anthropic (Claude apps, Claude Code, Cowork, API) - 2026-12-10

Web search found nothing dated December (index stale). The Claude Code changelog shows one new release since 12/08.

## Claude Code 2.1.341 (Dec 9)
- Changed: Sandboxed commands no longer read saved SSH/cloud logins by default (allow via `sandbox.filesystem.allowRead`, or `sandbox.credentials.preset` = "none"). `claude -p` stops before continuing another account's/key's session (use `--allow-account-switch` or `CLAUDE_CODE_DISABLE_ACCOUNT_DIALOG=1`). Background sessions and demo mode now ask for folder trust (skip with `projects["<path>"].hasTrustDialogAccepted: true` in `~/.claude.json`). Windows: Bash refuses most commands whose backslashes a PreToolUse hook doubled (remove such hooks), and asks before writing/moving/deleting `.lnk` shortcuts and system files. Dialog hints are now lowercase (scripts matching old text may break). MCP sign-in picks the local port differently (`--callback-port` if needed). Org-limited claude.ai connectors ask before every use.
- Added: `customHeadersHelper` setting; Remote Control "Compare against" branch in Changes pane at claude.ai/code; Claude Code on the web subagents resume after a cloud restart; self-hosted runner options (enterprise).
- Fixed (56): scheduled tasks sometimes running in several sessions at once; background sessions repeating prompts after restart; sessions wrongly starting in auto mode when `defaultMode: "default"` is set; memory growth of 1 GB+ on repeated large edits; several freezes; `claude doctor`/`update`/plugin installs hanging up to 10 min; Claude Code undoing other programs' edits to settings.json; Windows commands lingering after quit.
- Improvements: faster compaction, faster plugin loading on Windows, agents stay ready 4 hours.
- Source: https://code.claude.com/docs/en/changelog
- for Jaron: unattended `claude -p` jobs on the MSI may now stop at the account-switch check; set `CLAUDE_CODE_DISABLE_ACCOUNT_DIALOG=1` if one stalls. If any hook or skill doubles backslashes in Windows paths, remove it. Jobs that read SSH/cloud logins inside the sandbox may fail until allowed. The duplicate-scheduled-task and background-repeat fixes help his scheduled runs; the memory and hang fixes help long sessions.

## Not new, still open
- Claude Desktop settings like `chatTabEnabled` stop being accepted Dec 17, 2026. for Jaron: check if set.
- Opus 4.8 fast mode was removed 11/30. for Jaron: make sure no script points at it; use Opus 5.5.
