BUZZ: Claude Code 2.1.345: fast mode now uses usage credits; bad managed sandbox settings now break startup; Opus 5.5 may auto-switch to Opus 5

# Anthropic (Claude apps, Claude Code, Cowork, API) - 2026-12-11

Web search found nothing dated December (index stale). The Claude Code changelog shows one new release since 12/09 (2.1.345, Dec 10). 2.1.342-344 weren't visible in what I could read.

## Claude Code 2.1.345 (Dec 10)
- Changed: Fast mode now shows a notice that it draws from usage credits (startup and `/fast`). Messages flagged as cryptanalysis auto-switch models (Fable 5.2 to 5.1, Opus 5.5 to Opus 5). Auto mode ignores approvals from hooks in skills, commands and agents (hooks in settings and plugins still count). After Claude asks a question, other actions planned in the same reply no longer run. Plan mode: Claude decides whether to use Explore/Plan agents. `/release-notes` is now `/changelog`. `claude login`/`logout` point to `claude auth login`/`logout`. Breaking (managed settings): invalid managed `sandbox` values are no longer ignored and can stop startup; run `claude doctor`.
- Added: resume failed or stopped workflows with `p` in `/workflows` (finished agents don't rerun); shift-click selection in fullscreen; Vertex AI Workforce Identity and Microsoft Entra ID sign-in (enterprise); managed settings `permissions.webFetchAllowRulesSkipAsk` and `sandbox.allowManagedExcludedCommandsOnly`.
- Fixed: `npm install` on Node 18/20 installed an old June version (2.1.197) unless pinned; "Prompt is too long" getting stuck when MCP tools are too large; MCP servers skipped up to 15 min after fixing settings; rewind overwriting your own edits after a refused edit; background hook failures now visible; auto-memory saving after being turned off.
- Source: https://code.claude.com/docs/en/changelog
- for Jaron: fast mode costs usage credits, so don't leave it on for scheduled jobs. If a job relies on a hook in a skill to auto-approve in auto mode, it will now ask; move the approval to settings. The MCP "too long" and workflow-resume fixes help long crew runs. If an install on Node 18/20 gave an old version, reinstall. Everything else is enterprise-only (nothing for us).

## Not new, still open
- Claude Desktop settings like `chatTabEnabled` stop being accepted Dec 17, 2026. for Jaron: check if set.
- Opus 4.8 fast mode was removed 11/30. for Jaron: make sure no script points at it; use Opus 5.5.
- Earlier 2.1.340/2.1.341 items (`Bash(mv *)` allow rule, `CLAUDE_CODE_DISABLE_ACCOUNT_DIALOG=1` for `claude -p`) still apply.
