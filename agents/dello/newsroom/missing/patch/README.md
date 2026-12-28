# The missing-AI label (Jaron 12/27/2026)
"The news needs labeled right if an AI was missing."

- **On the page (live 12/27):** `heartbeat-observatory/news/missing.js` (who and what words), `show.js` (puts it on the page), `news.css`.
  Under the picture always open; on the picture: opening card, a tag while one anchor is on screen, first line of the ticker. "How this show
  is made" names only the desks that reported. Tests: `node ../unit.mjs` (45 real days), `node ../page.mjs webkit|chromium [live]`.
- **What counts as missing:** the MSI's 3:45 record, or the writer's `missing_desks`. If neither exists: not in the sources AND no file in the
  watch repo. Not being listed alone is not proof: on 12/15, 12/16, 12/18 and 12/21 the writer left out desks that had filed.
- **Kimi** has been a DeepSeek stand-in every day since 12/3, so Kimi is named too.
- **For Claude to put in (`python apply.py`):** the same line in the saved and social videos (`missing_line.py`, `make_vertical.py`) and a
  per-desk record in the 3:45 note (`watch/collectors/sources_notice.py`), so the page never depends on the writer remembering.
