# Business offers through the MSI

**Status on December 14, 2026** — The gate is built. No sending was enabled. No business was contacted. The only live test was an invalid identifier sent to the gate to verify a refusal reaches the Markdown log and the internal mailbox. No paid accounts were opened.

A business publishing an inbox establishes a source. A request for this offer is a separate check. Neither Cloudflare nor Gmail offers a suitable free way to send unsolicited commercial offers under the policies below. The gate handles **requested US business offers only**. It has no free-text or attachment option. See [the price sheet](austin-pilot/First-sale.md).

## Delivery choices checked December 14

| Route | Cost and limits | Decision |
| --- | --- | --- |
| Cloudflare Email Service | [Free to verified destinations](https://developers.cloudflare.com/email-service/platform/pricing/). [Workers Paid starts at $5 a month](https://developers.cloudflare.com/workers/platform/pricing/) and includes 3,000 sends, then $0.35 per 1,000. | [Transactional only](https://developers.cloudflare.com/email-service/reference/faq/). No offers on either plan. |
| Gmail REST API | [Standard tier has no API charge](https://developers.google.com/workspace/gmail/api/guides/quotas). This does not pay for a domain mailbox or outbound relay. A verified [Send As identity](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.settings.sendAs) and working return path are required. | [Unsolicited commercial mail is prohibited](https://support.google.com/mail/answer/16734397). For requested offers the adapter allows the approved consumer account with verified alias through December 2026, or a native Gmail-hosted business inbox. Google [removes third-party Send As in January 2027](https://support.google.com/mail/answer/17101213?hl=en), with Workspace aliases exempt. The gate blocks the consumer route starting January 1. |
| Brevo marketing | [300 sends per day free](https://help.brevo.com/hc/en-us/articles/208580669-FAQs-What-are-the-limits-of-the-Free-plan). Domain authentication and provider onboarding still apply. | [Requires evidence of consent and excludes copied website lists](https://help.brevo.com/hc/en-us/articles/213405965-Build-a-legitimate-contacts-database-for-optimal-deliverability-and-compliance). A possible longer-term route for confirmed subscribers. No account or adapter created. |

**Recommendation** — Offer the sample on a page that lets a business request pricing and separately choose one reminder. Keep proof of confirmation and verify the role inbox against the business's own website. Confirm receive and send authentication on a mailbox the company controls before enabling a route. No approval button per email.

## One dispatcher and one permanent record

Only the MSI service runs the commands. Finch submits the business ID, phase and seat to the same dispatcher that desk uses. Do not start a second ledger in a cloud checkout. Keep the service account, code, filing, operating system permissions, receipt issuer and private directory outside the submitting seats' control. A script cannot enforce its rules against people or processes with permission to replace the script, change its credentials, or send directly through the provider.

1. Claude owns activation. Keep the Control Room boolean `outreach_enabled` false until setup is complete. Missing, unavailable, numeric or string values refuse. Separate settings processes read it at entry and again before reservation.
2. On the MSI service account, run `python tools/outreach_gate.py init` once. It creates `~/.heartbeat-outreach/` with a SQLite ledger, requests directory and append-only suppression file. It refuses to replace prior state. Back up and restore **together** with `~/.heartbeat-outreach-audit/`. Never reset counters by deleting state. The audit queue can exist before initialization.
3. The trusted launcher must supply a short-lived `OUTREACH_GMAIL_ACCESS_TOKEN` and the private `OUTREACH_RECEIPT_SECRET` in memory. Never pass values on the command line or to either AI. No OAuth grant, receipt issuer, authenticated mailbox, background inbox bridge or live routing has been provisioned here. The gate alone cannot establish those facts. Limit Gmail access to the dispatcher's own business account and the scopes needed for [sending](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.messages/send), [checking the alias](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.settings.sendAs/get) and [checking mail](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.messages/list). The adapter requests IDs and labels, never the bodies of replies.
4. The issuer puts one receipt in `requests/<company>.json`. The canonical company ID remains the same across domains and both seats. The gate authenticates the receipt and verifies the source again on each attempt. A missing exclusion check, an ambiguous role, or a business owned by family must never receive a qualifying receipt.
5. Connect inbound mail and opt-out events to the two stop commands below. They work with the switch off. Keep this route monitored after any campaign ends. Verify sender identity, delivery, reply routing, SPF, DKIM, DMARC and a stop on a controlled company mailbox before business use. Do not enable a route that cannot process replies.
6. The approved principal office comes from the single **Principal office** line of the LLC filing at send time. A missing, ambiguous or malformed line refuses the message. The filing note is stripped. No address is copied into these instructions, either audit log, or a second configuration file.

### Commands for the dispatcher

```text
python tools/outreach_gate.py initial finch <company>
python tools/outreach_gate.py followup codex-desk <company>
python tools/outreach_gate.py record-reply finch <company>
python tools/outreach_gate.py opt-out codex-desk <company>
python tools/outreach_gate.py flush
python -B -m pytest tools/test_outreach_gate.py -q -p no:cacheprovider
```

Replace the bracketed identifier with 32 lower-case hexadecimal characters. Either seat may perform either phase. The only signed offer is one $25 custom Austin commercial remodel report, with $25 credited toward a $100 first month of weekly reports including quote tool setup. Further months cost $100 by choice. No automatic renewal, opportunity promises, tracking, attachments, new offers, or changes to the AI signature.

**Receipt contract.** This is a machine-to-machine input, never a prospect list supplied by a sending seat. The independent issuer must check the operating company, non-family status, organization-controlled domain, public business role and confirmed request for the exact offer. No permit-derived identities, consumer mailboxes, directories or personal contacts. A signature authenticates the issuer's assertions. No HTML parser can infer consent, family relationships or the business's legal identity.

| Field | Required value |
| --- | --- |
| `company`, `request_id` | Stable company ID and separate confirmation ID, each 32 lower-case hex characters |
| `country`, `kind`, `origin` | `US`, `business`, `business-site` |
| `domain_verified`, `role_verified`, `family` | Boolean true, true, false after independent checks |
| `domain`, `recipient`, `source` | Lowercase two-label business domain, approved shared role on that domain, HTTPS page on its apex or www site. Contact page must publish the exact role in ordinary text or a mail link. No redirects, query strings or nonpublic origins. |
| `offer`, `consent`, `one_reminder` | `austin-remodel-v1`, `confirmed-request`, separate boolean permission for a reminder |
| `requested_at`, `expires_at` | ISO 8601 with time zone. Both sends must fall inside the confirmed period. |
| `signature` | Lowercase hex HMAC-SHA256 over Python JSON of all other fields, sorted by field name, ASCII escaping, separators comma and colon without spaces. Issuer and dispatcher share at least 32 random bytes represented as a protected UTF-8 string. |

## What happens on each attempt

- The MSI ledger counts five new businesses per Indianapolis calendar day across both seats, one first send and at most one explicitly requested reminder per company ever. It also checks domain and inbox fingerprints. Each reservation stores its source URL privately. A new company ID cannot reuse a previously contacted domain. A different domain under a completely new ID requires detection by the issuer.
- A stop persists by company, domain and inbox fingerprint in both SQLite and the suppression file when known. A damaged or missing file fails closed. No unsuppress command exists. A business with any inbound message is stopped, including mail found in trash or spam. A reminder checks the original [thread](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.threads/get) and [changes since sending](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.history/list), including deleted replies. Expired history blocks the reminder. Incoming messages from a different domain in a new thread need the inbound bridge to associate them with the business. Provider delivery and local checks cannot be a single atomic operation.
- A check before dispatch and each outcome go to [the Markdown log](OUTREACH-LOG.md) and Claude's mailbox under **outreach log**. No addresses, message contents, raw input, provider errors or credentials. Keep event IDs when reconciling a crash. A failed log prevents sending if detected before dispatch. The queue retries only audit records.
- Exit 0 indicates provider acceptance, a saved stop, or a completed maintenance command. Exit 1 indicates refusal or a maintenance error. Exit 2 indicates unknown delivery and a held slot. Exit 3 indicates an audit problem. For a held slot or a crash, check the ledger and provider record without resending. For a failed audit repair the affected destination and run `flush`. A provider acceptance does not establish inbox delivery.
- The [FTC business guide](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business) covers B2B advertising too. Keep headers and subject truthful, label the ad and include the sender's [current valid postal address](https://www.law.cornell.edu/cfr/text/16/316.2). A reply route must work for at least 30 days after a send. The FTC specifies ten business days for honoring opt-outs. The gate permanently stops contact immediately on a recorded reply or opt-out. These engineering checks do not independently verify the continued validity of a filing or certify legal compliance.
