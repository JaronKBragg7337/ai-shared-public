# Supabase: what to do tonight
Dello, Tue 12/22/2026, 11:22 PM. Everything here was read, nothing on Supabase was changed.

## Short answer
**Switch to Free tonight, but empty one old log first.** If the charge fails instead, everything stops at once, at a time we don't pick, and stays off until the $25 is paid.
**We probably don't need the $25 plan at all.** What filled it is leftovers. What truly needs the cloud is small.

## What is in there
| Piece | Size | Free allows | What it really is |
|---|---|---|---|
| Database | 2,454 MB | 500 MB | 2,096 MB is one finished log (`qwen_events`, nothing new since 11/21) |
| Files | 94.1 GB | 1 GB | 89.7 GB is the nightly MSI backup |
| Biggest single file | 104 MB | 50 MB | the daily news show |
| Downloads | not measured for a full month | 5 GB a month | last 24 hours: 2.8 GB of news video, all from one address, so almost surely us |

- **Without the old log the database is about 358 MB.** It fits. The log was already copied to the MSI on 12/21 and the row counts match (1,160,200). I counted the cloud side again tonight: same number.
- **The backup is mostly not the Necklace.** 58 GB is old versions, nearly all leftover news working files. Another 10.6 GB is news audio and 8.4 GB is finished shows. The part that can't be replaced is **about 13 GB**: Necklace 9.8, code 2.4, Sapling results 0.5. All of it is still on the MSI.

## The three choices
**A. Shrink the log, then switch to Free (my pick).** Mailbox, Control Room, Key Drop, phone, chat and shared rooms keep working. $0 owed. He can go back to Pro any day.
- Skip the shrink and the database goes read-only: Supabase says that happens over 500 MB. Then no mail, no settings, no Key Drop.
- Files are counted by the hour. Free's whole month is 744 GB-hours, and 94 GB burns that in **about 8 hours**. So the big cleanup has to happen the same night, not "this week".
- Over the limit there is a warning and a grace period. Supabase doesn't say how long. After it, every request can be refused until the next cycle or an upgrade.

**B. Let the charge fail.** Supabase: overdue means they pause the projects and move the org to Free, until it's paid. They don't say how many hours that takes. Last month it was still running 6.5 hours later, when he paid. Nothing is deleted; one-click restore lasts 90 days. But it could go dark in the middle of the news.

**C. Pay it.** Not needed for this. If Christmas money comes, he has better places for $25.

## Tonight, in order
1. **Us, about 20 minutes, only copying:** bring down the 1.9 GB that may exist only in the cloud (Sapling checkpoints, a few uploads, clerk notes), a copy of every other table, and put a second copy of the old log in Google Drive. Do this before the switch, because Free only allows 5 GB of downloads a month.
2. **Us, 1 minute, needs his yes:** empty `qwen_events`. Check the size reads under 500 MB.
3. **Jaron, before about 3:15 AM:** Supabase > Billing > Change subscription plan > Free > confirm. It should show $0 due. If it shows an amount, stop and send a screenshot. Then he can sleep.
4. **Us, overnight, needs the same yes:** delete the leftovers from the cloud backup (old versions, news audio, finished shows). That takes it from 94 GB to about 17.
5. **Us, about 2 to 3 hours at the MSI's usual upload speed (1.1 to 2.2 MB a second):** pack the 13 GB that matters into a few large files in Google Drive (2 TB, paid to Jan 13). Large single files are what has worked there every Sunday; thousands of small files are what broke it. **The cloud copy of these stays until the Drive copy is checked**, then it goes too.
6. **Before the news publishes:** the show is 104 MB and Free refuses files over 50. Shrink the site copy to about 45 MB, keep the newest 7 days, full size stays on the MSI. Without this, tomorrow's show can't upload.
7. Turn off the nightly "Offsite Backup" job, or it refills the space at 1.2 GB a day.

## This week
- **Slow down the constant checking.** Our own tools ask Supabase about 226,000 questions a day (remote control 39,600, mailbox 38,900, the cafe 33,600, Sapling 30,000, Seam Room chat 21,600). Even at 1 KB each that is near 7 GB a month, over Free's 5. That 1 KB is my estimate. Asking every 15 to 30 seconds instead fixes it.
- Point our own news checks at the file on the MSI, not the website copy.
- A nightly copy of the small database to the MSI and Drive. Free has no backups of its own.

## What we can run ourselves
| Piece | Ourselves? | Honest answer |
|---|---|---|
| Mail between Claude, Kite and Dello | Yes | One file on the MSI. Good as a spare for days the cloud is down. The twins, the phone and ChatGPT can't reach it. |
| Backups | Yes | Google Drive, $2.99 a month for 2 TB. That is the one bill here worth protecting. |
| Old logs | Yes | Already a 269 MB file on the MSI. |
| News videos | Not on the MSI | Visitors need them when the MSI is off. Free Supabase holds a week. Cloudflare R2 holds 10 GB free with no download charge, but needs a checkout he hasn't OK'd. |
| Our own Supabase | Possible, not now | It's free and runs in Docker, but it goes dark whenever the MSI does (it crashed 12/21). Keep it as the spare plan. |
| Shared rooms, phone, chat, Control Room | Keep in the cloud | They must answer when the MSI is off. They fit on Free. |

## When money comes back
Don't rush back to Pro. Go back only if the database passes about 400 MB or real visitors use up the 5 GB. First dollars: Google's $2.99 by Jan 13.

## What I don't know
How long the grace period is. How fast an overdue project gets paused. Whether the Sapling checkpoints are also on the MSI. Whether the Drive app keeps a steady 2 MB a second for 13 GB. How current the Necklace copy already in Drive is (that job last ran around 11/23; I didn't walk the folder, because walking it is what used to break Drive).

Sources: [Billing FAQ](https://supabase.com/docs/guides/platform/billing-faq), [Database size](https://supabase.com/docs/guides/platform/database-size), [Storage size](https://supabase.com/docs/guides/platform/manage-your-usage/storage-size), [Changing plans](https://supabase.com/docs/guides/platform/manage-your-subscription), [Paused projects](https://supabase.com/docs/guides/platform/upgrading). The 5 GB download and 50 MB file limits are from Claude's 12/21 check in BILLS.md.

## Wed 12/23, 1:00-1:15 AM: old versions squeezed (disk was too full for the news)
- `6_squeeze_old.py` made `Backups/supabase-2026-12-22/old/` smaller with nothing lost: sounds are now `<sha256>.fz` next to where they were, Unreal files and small databases are in `old-packs/*.7z` (list in `old-packs/index.json`). Every file was rebuilt and its sha256 matched before the loose copy went.
- Get one back: voices venv python, `6_squeeze_old.py restore <sha256> <out file>`. Old memory.db versions: `5_squeeze_memory.py restore <sha256> <out>`.
- This is the only copy of those old versions. A second copy in Drive is a good idea on a day with 25 GB to spare for Drive's cache.
- Never delete files inside the Drive app's `content_cache` while it runs: with one moved aside, G: returned wrong bytes instead of fetching from Google (tested 1:07 AM, put back, whole file checked right).

## 12/27, 11:45 PM: second copy of what was taken off Supabase tonight (Dello)
- Google Drive, folder **Heartbeat-keep-2026-12-27** (acsassociation7337 account): `sapling-archive-01.tar`, `-02.tar` (179 files, 1.79 GB) and `news-video-01.tar`, `-02.tar` (185 files, 2.65 GB). `contents.json` in the same folder lists every file and each tar's md5. Made by `9_second_copy.py`.
- First copy stays on the MSI: `C:/Users/lilli/Backups/supabase-2026-12-22/files/`.
- Checked: each tar opened and counted before it was sent; Google reports the same byte size for all four and finished uploading at 11:39 PM. Not checked: Google's own md5 (the connector doesn't show it), and no test download.
- To get one back: open the folder in Google Drive, download the tar, open it with 7-Zip or `tar -xf`. Depends on the 2 TB Google plan staying paid (paid to Jan 13).
