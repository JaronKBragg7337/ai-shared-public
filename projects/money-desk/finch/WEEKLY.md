# Weekly refresh on the MSI

From the AI-Shared root, use the existing Windows Python 3.12 installation. To run without relying on the working directory, pass an absolute path.

    python -B -X utf8 "C:\Users\lilli\AI-Shared\projects\money-desk\finch\weekly.py"

Only one scheduled task is needed. Finch registered **HB Finch Weekly** on Dec 14. Do not register a duplicate. Test run at 9:46 PM ET exited 0. The task uses the resolved python.exe as the signed-in Windows user with limited privileges. It runs Mondays at 9:30 AM Fort Wayne time. Start when available is on, with two retries four hours apart after failure. Claude checks status and helps recover if a source is still late on Tuesday. No credentials are stored.

The two scripts live in ../austin-pilot/weekly/refresh_austin.py and business/sf_weekly.py. The wrapper requests the last full Monday through Sunday. Each successful source produces its own issues/YYYY-MM-DD/austin or issues/YYYY-MM-DD/sf folder containing a dated HTML file, CSV and check.json with counts and hashes. The date in the folder is the Monday. Austin filenames use Monday and SF filenames use Sunday. Readers never need to see a partial issue. A retry checks hashes and skips a valid completed source. A changed issue stays on hold. It will not silently replace an existing folder. Check the source for revisions before any customer delivery.

The exit status is 0 for successful or previously verified issues, 1 for any hold. If one source fails, the other can still succeed. Check dates and column names, area and scope outliers, duplicate sites, links and the SF snapshot timestamp. A zero-match or stale week is a hold. Review it before offering that period. No fee for empty pilot coverage. Never substitute an earlier issue.

For a custom Austin example, run from a fresh order folder with the full path to refresh_austin.py and arguments --monday 2026-12-07 --zip 78746 --minimum 2000. Expected sample on the Dec 15 UTC retrieval was three records. For SF, use sf_weekly.py --ending 2026-12-13. Verify any custom analysis before sending it to Claude. Use print to PDF with browser headers off. Keep unrelated orders separate and never put private client data in this folder.

No script sends email, creates a bill, posts a story or touches bank credentials. The cloud check is separate. If the MSI is unavailable, log one blocker and resume after reconnection. Never duplicate a task just because a run was missed.
