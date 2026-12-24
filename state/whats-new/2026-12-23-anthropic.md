BUZZ: Reminder: use your free Claude limit reset by Thursday night, Dec 24 (Settings > Usage). It expires if unused.

# Anthropic (Claude apps, Claude Code, Cowork, API) - 2026-12-23

## Deadline (reminder, rechecked today)

**1. Free limit reset expires Dec 24, 11:59pm PT** (2:59am Dec 25 Fort Wayne)
Apply it under Settings > Usage on web, desktop or phone. It clears the 5-hour and weekly usage; normal reset times don't change. 2x usage still runs to Jan 3, 7pm Fort Wayne.
https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion
for Jaron: if you haven't used it, use it when you're closest to a limit before the deadline.

## New

**2. Projects can message each other** (beta, Pro/Max/Ultra, Dec 22)
One project can send messages to your other projects. Claude asks the first time ("Allow once" or "Always allow"), and you can turn messaging off per project.
https://claude.com/changelog/projects-can-message-each-other
for Jaron: could cut copy-pasting between your Claude projects. Nothing on the page says it reaches Codex or Grok.

**3. Claude Code advisor turns off Jan 5, 2027** (announced Dec 21)
The experimental "advisor" (a second model Claude consults) goes away by default in the CLI, Desktop and VS Code. An environment variable can turn it back on for now. For a second opinion, ask Claude to use a subagent with a stronger model.
https://claude.com/changelog/claude-code-advisor-turns-off-by-default
for Jaron: nothing to do unless you use the advisor.

**4. Claude Code 2.1.356 (Dec 22) and 2.1.357 (Dec 23)**
Listed only as bug fixes and reliability improvements.
https://code.claude.com/docs/en/changelog
for Jaron: update to 2.1.357.

**5. Opus 5.6 data retention** (Dec 21)
No change for Free, Pro, Max or Ultra, including Claude Code. Self-serve API accounts have 30-day retention on this model.
https://claude.com/changelog/claude-opus-5-6-data-retention
for Jaron: nothing for us on a personal plan.

**6. API and Enterprise only** (Dec 22)
Resumable Messages (beta) lets a cut-off reply continue where it stopped. Also Enterprise cost report changes and a Claude Tag API update.
https://platform.claude.com/docs/en/release-notes/overview
for Jaron: nothing for us unless you run your own API code.

## Not new, still open (carried from earlier notes, not rechecked today)
- Sonnet 5.6 errors if `CLAUDE_CODE_EXTRA_BODY` turns thinking off. Effort on 5.6 models starts at medium.
- Auto mode change Feb 16, 2027: keep Claude Code (2.1.345+) and Claude Desktop (19.9903.1+) updated.
- Proxy/custom CA: from Jan 5, 2027 the `/v1/messages/` path change applies to all paid plans.
- `CLAUDE_CONFIG_DIR`: if set, `~/.claude` instructions don't load, and it must not start with `~`.
- Default subagent limit is 64. Lower with `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` if the MSI bogs down.
- Hard rules belong in CLAUDE.md, not MEMORY.md.
