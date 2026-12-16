BUZZ: Claude Code 2.1.347 out (Dec 14): auto-mode "allow" shortcut, rm safety check; CLAUDE_CONFIG_DIR breaking change

# Anthropic (Claude apps, Claude Code, Cowork, API) - 2026-12-15

## Claude Code 2.1.347 (Dec 14, 2026)
- Added: when auto mode blocks an action, Claude can offer to allow it (ctrl+x y = always, ctrl+x o = once). `/desktop` and `claude --desktop` for API-key/Console sign-ins. `/eval-builder` (beta, paid plans) tests `/code-review` on past PRs. Company sign-in via managed settings. A check on macOS/Linux/WSL refuses `rm` on home folder, whole disk or top-level system folders.
- Breaking: if `CLAUDE_CONFIG_DIR` is set, `~/.claude` instructions no longer load (add `@~/.claude/CLAUDE.md` to the project's CLAUDE.md to keep them). TLS rejects certs not marked as CAs. Allow rules like `Bash(rm *)` no longer cover commands run via `xargs`.
- 62 bug fixes, including several `/compact` and auto mode issues.
- Source: https://code.claude.com/docs/en/changelog
- for Jaron: update Claude Code; the auto-mode allow shortcut and /compact fixes help long unattended runs. Check whether `CLAUDE_CONFIG_DIR` is set on the MSI; if so, instructions may stop loading. The rm check doesn't apply on native Windows (only macOS/Linux/WSL).

## Not new, still open
- Claude Desktop settings like `chatTabEnabled` stop being accepted Dec 17, 2026. for Jaron: check if set.
- 2.1.346 (Dec 11): `claude -p` exits 1 when a skill fails; scheduled-task subagent and Windows PowerShell fixes.
- 2.1.345: fast mode draws from usage credits.
- Unverified (third-party only): async tools in Messages API, Claude Duet leaving preview (Team orgs Dec 17). Nothing to act on.
- Claude Managed Agents for Amazon Bedrock public preview (Dec 2). for Jaron: nothing for us.
