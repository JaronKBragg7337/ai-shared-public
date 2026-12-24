BUZZ: Claude: use your free limit reset by Dec 24 (Settings > Usage). 2x usage to Jan 3. Opus 5.6 and Sonnet 5.6 are out.

# Anthropic (Claude apps, Claude Code, Cowork, API) - 2026-12-22

Note: the Dec 20 and 21 notes said "nothing new" but missed items. The Dec 18 and Dec 21 ones are included below.

## Do soon

**1. Holiday 2x usage and one free limit reset** (Dec 21)
Usage counts half against the 5-hour and weekly limits until Jan 3, 4pm PT (7pm Fort Wayne). It applies by itself. Pro, Max, Ultra, Team and seat-based Enterprise qualify if the account or organization was created before Dec 21; Free and API use don't count.
Plans started before Dec 21 also get one reset. Use it by Dec 24, 11:59pm PT (2:59am Dec 25 Fort Wayne) or lose it. It clears current usage but your normal reset times stay the same. On Pro and standard Team seats, Fable still uses paid usage credits.
https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion
for Jaron: save the reset for when you're near a limit, but before the deadline. Good two weeks for heavy crew jobs.

**2. Claude Opus 5.6 and Sonnet 5.6** (Dec 21)
On all paid plans; Free gets Sonnet 5.6. API price per million tokens is unchanged: Opus $4 in / $20 out, Sonnet $2 / $10. Anthropic says Sonnet 5.6 costs about 10% more at default settings in Claude Code. New safety filters can hand some biology and cryptography requests (and, on Opus, AI-training research) to an older model.
https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6
for Jaron: newer models for your Claude seats at the same price.

**3. Claude Code 2.1.354 (Dec 21) and 2.1.355 (Dec 22)**
- Saved Opus 5.5 / Sonnet 5.5 picks move to 5.6, and effort starts at medium.
- Sonnet 5.6 errors if `CLAUDE_CODE_EXTRA_BODY` turns thinking off.
- New warning when `MEMORY.md` is over its load limit (200 lines or 25KB).
- `/goal` takes up to 8,000 characters.
- Fixes include Windows long-command failures and `/usage` token totals reading 2-3x too high.
- 2.1.355 is bug fixes only.
https://code.claude.com/docs/en/changelog
for Jaron: update to 2.1.355. Check effort on jobs that need careful work. Lower `/usage` totals are the fix, not lost data.

## Apps (Dec 18)

**4. Saved logins for browser tasks** (beta, US, Pro/Max/Ultra, rolling out)
Claude's cloud browser can sign in again on later visits (web, Mac, iOS). Claude can't see the password. You approve each sign-in with a passkey unless you pick "Always allow", in which case Anthropic holds the key and can open the password. Many banks and single sign-on sites can't be saved.
https://claude.com/changelog/saved-logins-for-browser-tasks
for Jaron: fewer repeat logins. Pick "Save for next time" when signing in; keep "Always allow" for low-risk sites. Windows desktop isn't listed.

**5. File transfer with connectors** (Dec 18)
Claude can send files to, and save files from, connected apps that support it. Works on web, desktop, phone and Claude Code. Claude asks before the first file to each app.
https://claude.com/changelog/files-now-work-with-connectors
for Jaron: less downloading and re-uploading by hand.

**6. Also: secure form for PINs and API keys during browser tasks; verification-code lookup on Team plans** (Dec 18)
https://claude.com/changelog/secure-form-pins-and-api-keys
for Jaron: enter secrets in the form, not in chat.

**7. Claude Duet model/effort choice and Claude 3D Builds (beta)** (Dec 21)
https://claude.com/changelog
for Jaron: nothing for us unless you want 3D models.

## Coming up

**8. Auto mode change, Feb 16, 2027** (announced Dec 18)
Safety checks move to Anthropic's servers. Needs Claude Code 2.1.345+ and Claude Desktop 19.9903.1+. Gateways or proxies that rewrite requests can break it.
https://claude.com/changelog/auto-mode-changes-february-16
for Jaron: keep both apps updated on the MSI.

## API only

**9. New API options** (Dec 18-21): images from MCP tools (beta), short "thinking titles" (beta), a new `schema_enforcement_failed` stop reason, and newer TLS certificates (old proxies may need updating).
https://platform.claude.com/docs/en/release-notes/overview
for Jaron: nothing for us unless you run your own API code.

## Not new, still open (carried from earlier notes, not rechecked today)
- Proxy/custom CA: from Jan 5, 2027 the `/v1/messages/` path change applies to all paid plans.
- `CLAUDE_CONFIG_DIR`: if set, `~/.claude` instructions don't load, and it must not start with `~`.
- Default subagent limit is 64. Lower with `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` if the MSI bogs down.
- Hard rules belong in CLAUDE.md, not MEMORY.md.
