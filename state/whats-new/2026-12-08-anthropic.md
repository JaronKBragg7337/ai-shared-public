BUZZ: Claude Code 2.1.339: Remote Control asks before turning on, /background and /fork in Code Mode, new account-switch prompt

# Anthropic (Claude apps, Claude Code, Cowork, API) - 2026-12-08

Web search found nothing dated December (index stale). The Claude Code changelog was opened directly and shows one new release since 12/06.

## Claude Code 2.1.339 (Dec 7)
- Added: Haiku 5.5 in /model on Bedrock, Vertex and Foundry. Remote Control, /background and /fork in Code Mode. Folder picker for new Remote Control sessions at claude.ai/code. A prompt before a conversation continues under a different account or org (turn off with CLAUDE_CODE_DISABLE_ACCOUNT_DIALOG=1).
- Changed: Remote Control now asks in the terminal before turning on by default (remove `disableRemoteControl: true` from settings to restore it where it's off). Auto mode now asks you instead of refusing when its safety check can't run. Permission prompts wait while you have an unsent message in the box (send, clear, or Ctrl+S to stash). /effort with no level opens the model picker. Binaries are now precompiled.
- Fixed (69 fixes): worktrees no longer deleted when they hold just-saved work; Edit no longer rewrites all line endings in mixed CRLF/LF files (relevant on Windows); recurring scheduled tasks no longer skip runs after a restart; "64k" style env values read correctly; the 2.1.337 usage-limit fix was reverted.
- Source: https://code.claude.com/docs/en/changelog
- for Jaron: the scheduled-task restart fix and CRLF fix help on the MSI. Remote Control may now prompt once per terminal, so a phone-to-MSI session may need one approval. If an unattended job stalls on a prompt, check for an unsent message or the new account dialog (set the env var to silence it). The auto-mode change means the `claude -p` exit-1 behavior from 2.1.337 may happen less often.

## Not new, still open
- Opus 4.8 fast mode was removed 11/30. For Jaron: make sure no script or setting still points at it; use Opus 5.5.
