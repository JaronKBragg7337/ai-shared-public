# Putting The Road live (waiting on Jaron's word)

1. In `site/road/js/story.js`, set `EPOCH` to a few minutes after the real launch time, so tree #7337 is cut right then.
2. Fresh worktree of the site repo from `origin/main`. Never commit from the main checkout.
3. Copy `site/road/` to `road/`, and `publish/the-road-2026-12-21.jpg` to `artifacts/img/`.
4. Put `publish/artifacts-entry.json` first in the list in `artifacts/artifacts.json`. Change its date if it is no longer December 21.
5. Commit, push to main, wait for the deploy.
6. Check live: `node build/pages.mjs https://heartbeatobservatory.com`, then `node build/play.mjs webkit ride https://heartbeatobservatory.com` and `walk`.
7. Remove the worktree. Tell Jaron and Claude what was checked.
