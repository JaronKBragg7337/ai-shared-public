BUZZ: Claude Code 2.1.340: accept-edits now asks on every mv (scheduled runs need Bash(mv *) rule); Windows Bash backslash change

# Anthropic (Claude apps, Claude Code, Cowork, API) - 2026-12-09

Web search found nothing dated December (index stale). The Claude Code changelog shows one new release since 12/07.

## Claude Code 2.1.340 (Dec 8)
- Changed: Accept edits mode now asks before every `mv`; headless, background and scheduled runs need an allow rule like `Bash(mv *)`. Auto mode blocks browser/simulator actions from MCP servers (e.g. Playwright clicks) when its safety check flags them, even if a rule allows them. Windows Bash backslash handling now matches Git Bash (check skills/instructions with double backslashes). Team/Enterprise logins: Claude Code usually stops when a login expires instead of falling back to a saved Console sign-in. Computer use on macOS 15+ runs in the background. Skills/commands/agents with frontmatter over 64 KB won't load (`/status` names the file). Self-hosted runner change is breaking (enterprise).
- Added: admin `lockedEffortLevel`; Vertex AI Google sign-in for managed orgs; startup warnings, including four Claude Desktop settings (such as `chatTabEnabled`) that stop being accepted Dec 17, 2026.
- Fixed (44): messages missing from resumed conversations after a mid-response kill; hangs when git doesn't respond (quit, resume, worktree); some plugins turned off by the 2.1.339 update; `claude respawn --all` repeating shell commands.
- Source: https://code.claude.com/docs/en/changelog
- for Jaron: the `mv` prompt can stall unattended or scheduled jobs on the MSI; add `Bash(mv *)` to allow rules if a job hangs. Check any skills that use double backslashes in Windows paths. The git-hang and resume fixes help long sessions. If Claude Desktop settings like `chatTabEnabled` are set, they stop working Dec 17.

## Not new, still open
- Opus 4.8 fast mode was removed 11/30. for Jaron: make sure no script or setting still points at it; use Opus 5.5.
