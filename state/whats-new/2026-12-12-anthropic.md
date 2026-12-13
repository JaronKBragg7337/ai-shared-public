BUZZ: Claude Code 2.1.346: claude -p now exits 1 if a skill fails, 58 fixes (scheduled-task subagents, Windows, MCP), sandbox/auto-mode tightened

# Anthropic (Claude apps, Claude Code, Cowork, API) - 2026-12-12

Web search is mostly stale for December. The Claude Code changelog shows one new release since 12/10 (2.1.346, Dec 11).

## Claude Code 2.1.346 (Dec 11)
- Changed: `claude -p` (text/JSON output) now exits with status 1 (was 0) when a skill or custom command can't build its prompt, e.g. its shell command fails. Auto mode now also checks Claude's edits to scripts run by your PreToolUse/PermissionRequest hooks. `claude mcp get` shows `[REDACTED]` for secret headers/env values. Background MCP results over 50,000 characters are saved to a file. Linux sandbox uses the system `bwrap`/`socat` (breaking for custom PATH setups). Sandbox keeps Claude Code's own program read-only on macOS/Linux.
- Added: telemetry/OpenTelemetry extras (`OTEL_LOG_SYSTEM_PROMPTS`, richer spans); `CLAUDE_CODE_ATTRIBUTION_HEADER=0` for gateways; macOS `sandbox.allowNewRepositories`; plugin uninstall warnings; VS Code support for MCP servers that open a sign-in link; self-hosted runner metrics/warnings (enterprise).
- Fixed (58), the useful ones: subagents in a scheduled task got the whole task and sometimes did all of it; commands with a timeout over 10 min stopped early in `claude -p`; Stop/Esc didn't end some background commands; background sessions stalled on first turn after restart; deleting a background session in `claude agents` also deleted another session's worktree and its uncommitted changes; subagents/workflows failed after the PC woke from sleep; Windows: PowerShell 5.1 piped scripts lost their first command, garbled Japanese/Chinese/Korean output, slow downloads/zip in PowerShell; auto mode wrongly blocked work when PowerShell was turned off; "Prompt is too long" after a big CLAUDE.md change; Grep missed matches in CRLF files; `/cd` didn't load a folder's AGENTS.md and hooks got the wrong `$CLAUDE_PROJECT_DIR`; MCP servers not seeing tool changes; long local MCP calls timing out after sleep; `claude purge` falsely reporting success; sandboxed Git over SSH with symlinked keys.
- Improvements: Windows PowerShell commands start sooner; npm 12 install-script error gives the fix; cloud sessions can fall back to allowed sources when a site is blocked.
- Source: https://code.claude.com/docs/en/changelog
- for Jaron: update to get the scheduled-task subagent fix, the long-timeout fix, and the Windows PowerShell fixes, which all hit the MSI's unattended runs. A `claude -p` job that uses a skill whose shell command fails will now report failure (exit 1), so any wrapper script may start showing errors it used to hide. If a script reads `claude mcp get` secrets, it gets `[REDACTED]` now. Rest is enterprise/macOS/VS Code (nothing for us).

## Unverified (third-party aggregator, not official)
- Async tools in the Messages API and Managed Agents (Dec 9); "Claude Duet" reportedly leaving research preview Dec 10 with Team orgs switching on Dec 17. Could not confirm on an official page. for Jaron: nothing to act on until confirmed.

## Not new, still open
- Claude Desktop settings like `chatTabEnabled` stop being accepted Dec 17, 2026. for Jaron: check if set.
- Opus 4.8 fast mode was removed 11/30. for Jaron: make sure no script points at it; use Opus 5.5.
- 2.1.345: fast mode draws from usage credits; hooks inside skills no longer auto-approve in auto mode. Still applies.
