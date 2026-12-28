"""news_window.py - the ONE overnight news rule for the MSI graphics card (12/27/2026, Claude Code).

Since Sun 12/27/2026 the daily news is the browser-drawn show (no Unreal). The old fixed window
("the news owns the GPU 2:40-7:30 AM") is retired. The rule now:

    No heavy graphics from 2:38 AM until projects/news-show/rendered-runs.log says PUBLISHED for today;
    8:15 AM at the latest.

Way back to Unreal (rare): create the empty file projects/news-show/UNREAL-ON (see IF-WE-DROP-UNREAL.md).
  from news_window import news_window_active      # True while heavy graphics must wait
"""
import datetime
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUN_LOG = os.path.join(ROOT, "projects", "news-show", "rendered-runs.log")
START = (2, 38)
LATEST_END = (8, 15)


def published_today(now=None):
    now = now or datetime.datetime.now()
    day = now.strftime("%Y-%m-%d")
    try:
        with open(RUN_LOG, encoding="utf-8", errors="ignore") as f:
            return any(line.startswith(day) and "PUBLISHED" in line for line in f)
    except OSError:
        return False


def news_window_active(now=None, start=START):
    now = now or datetime.datetime.now()
    t = (now.hour, now.minute)
    if t < start or t >= LATEST_END:
        return False
    return not published_today(now)


if __name__ == "__main__":
    n = datetime.datetime.now()
    print(f"{n:%H:%M} news window active: {news_window_active(n)} (published today: {published_today(n)})")
