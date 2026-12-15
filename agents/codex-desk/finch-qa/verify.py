"""Independent check of the two Dec 7–13, 2026 drafts. No raw source rows written."""
import csv
from collections import Counter
from datetime import date, timedelta, datetime, UTC
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlencode, urlparse, parse_qs
from urllib.request import urlopen
import tempfile
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
DESK = ROOT / "projects/money-desk"
WEEK = date(2026, 12, 7)
DIR = DESK / "finch/issues" / str(WEEK)
PILOT = DESK / "austin-pilot/weekly"
AUSTIN = "https://data.austintexas.gov/resource/3syk-w9eu.json"
SF = "https://data.sfgov.org/resource/g8m3-pdis.json"


def fetch(url, fields, where):
    args = {"$select": fields, "$where": where, "$limit": 5000}
    with urlopen(url + "?" + urlencode(args), timeout=40) as f:
        data = json.load(f)
    assert 0 < len(data) < 5000, "empty or truncated result"
    return data


def draft(city):
    folder = DIR / city
    manifest = json.loads((folder / "check.json").read_text())
    paths = [next(folder.glob("*." + ext)) for ext in ("csv", "html")]
    assert all(hashlib.sha256(p.read_bytes()).hexdigest() == manifest["files"][p.name]
               for p in paths), "one or more draft checksums changed"
    with paths[0].open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    return rows, paths[1].read_text(encoding="utf-8")


def austin():
    local, markup = draft("austin")
    rows = fetch(AUSTIN,
        "project_id,permit_number,issue_date,permit_location,original_zip,remodel_repair_sqft,description",
        "issue_date between '2026-12-07T00:00:00' and '2026-12-13T23:59:59.999' "
        "AND work_class='Remodel' AND status_current='Active' AND permit_class_mapped='Commercial' "
        "AND permittype='BP' AND permit_location IS NOT NULL AND project_id IS NOT NULL")
    match = [r for r in rows if float(r.get("remodel_repair_sqft") or 0) >= 1500 and
             "interior" in r.get("description", "").casefold() and
             "demo" not in r.get("description", "").casefold()]
    by_id = {str(row["project_id"]): row for row in match}
    print("Austin active commercial remodel candidates", len(rows),
          "matching rows", len(match), "distinct projects", len(by_id),
          "unique sites", len(set(r["permit_location"] for r in match)),
          "area", sum(int(float(r["remodel_repair_sqft"])) for r in by_id.values()))
    assert len(match) == len(by_id) == len(local), "Austin total mismatch or duplicate"
    seen = set()
    for r in local:
        url = urlparse(r["Public record"])
        assert url.scheme + "://" + url.netloc + url.path == AUSTIN, "source link"
        identity, = parse_qs(url.query)["project_id"]
        seen.add(identity)
        raw = by_id[identity]
        assert r["Permit"] == raw["permit_number"], "permit"
        assert r["Site"] == raw["permit_location"], "location"
        assert r["ZIP"] == raw.get("original_zip", "n/a"), "ZIP"
        assert r["Issued"] == raw["issue_date"][:10], "date"
        assert int(r["Remodel sq ft"]) == int(float(raw["remodel_repair_sqft"])), "area"
        assert r["Permit"] in markup, "HTML permit"
    assert seen == set(by_id), "Austin ID comparison"
    subset = {r["permit_number"] for r in match if r.get("original_zip") == "78746"
              and float(r["remodel_repair_sqft"]) >= 2000}
    print("Austin 78746, 2000+ square feet", len(subset))
    with tempfile.TemporaryDirectory(prefix="finch-austin-") as work:
        generated = subprocess.run([sys.executable, "-B", "-X", "utf8",
                                    str(PILOT / "refresh_austin.py"), "--monday", str(WEEK),
                                    "--zip", "78746", "--minimum", "2000"],
                                   cwd=work, capture_output=True, timeout=180)
        assert generated.returncode == 0, "custom run did not complete"
        with next(Path(work).glob("*.csv")).open(encoding="utf-8-sig") as f:
            narrow = list(csv.DictReader(f))
        assert len(narrow) == len(subset) and {r["Permit"] for r in narrow} == subset, "custom IDs"
        assert all(r["ZIP"] == "78746" and int(r["Remodel sq ft"]) >= 2000 for r in narrow)
        print("Austin fresh custom export matches all eligible IDs")


def sf():
    local, markup = draft("sf")
    rows = fetch(SF, "location_start_date,self_reported_naics_code,neighborhoods_analysis_boundaries,data_as_of",
        "location_start_date >= '2026-11-09' AND location_start_date < '2026-12-14' "
        "AND city='San Francisco' AND location_end_date IS NULL")
    dates = {r["data_as_of"][:10] for r in rows}
    print("SF input snapshot", sorted(dates), "non-ended records across all categories", len(rows))
    assert dates == {r["Data as of"] for r in local}, "snapshot drift"
    expected = {}
    for title, days, duration in [("Latest week", 0, 7), ("Prior four weeks", -28, 28),
                                  ("Rolling four weeks", -21, 28)]:
        begin = WEEK + timedelta(days=days)
        last = begin + timedelta(days=duration-1)
        data = [r for r in rows if str(begin) <= r["location_start_date"][:10] <= str(last)
                and r.get("self_reported_naics_code", "").startswith("722")]
        counts = Counter(r["self_reported_naics_code"] for r in data)
        selected = [r for r in data if r["self_reported_naics_code"] in {"722320", "722330"}]
        metrics = {"Food-service location starts (722 prefix)": len(data),
                   "Catering and mobile food combined": len(selected),
                   "Catering": counts["722320"], "Mobile food": counts["722330"],
                   "Other food services": len(data) - len(selected)}
        print("SF", title, "total, combined, catering, mobile, other", *metrics.values())
        if title == "Latest week":
            peak, frequency = Counter(r["location_start_date"][:10] for r in selected).most_common(1)[0]
            print("SF largest combined same-day group", peak, frequency, "of", len(selected))
            assert f"{frequency} of {len(selected)}" in markup, "same-day frequency"
            assert date.fromisoformat(peak).strftime("%b %d") in markup, "cluster date"
        if title == "Rolling four weeks":
            areas = Counter(r.get("neighborhoods_analysis_boundaries") for r in selected)
            for name, count in areas.items():
                if name and count >= 3:
                    metrics["Catering and mobile food in " + name] = count
        expected.update({(title, str(begin), str(last), k): v for k, v in metrics.items()})
    actual = {(r["Window"], r["From"], r["Through"], r["Metric"]): int(r["Records"]) for r in local}
    print("SF checked cells", len(actual), "metric differences", len(set(expected.items()) ^ set(actual.items())))
    assert len(actual) == len(local) and actual == expected, "SF metric comparison"


if __name__ == "__main__":
    print("Source checks", datetime.now(UTC).isoformat(timespec="seconds"))
    failed = False
    for job in [austin, sf]:
        if len(sys.argv) > 1 and job.__name__ != sys.argv[1]:
            continue
        try:
            job()
            print(job.__name__, "PASS")
        except Exception as error:
            failed = True
            print(job.__name__, "HOLD", type(error).__name__,
                  str(error) if isinstance(error, AssertionError) else getattr(error, "code", ""))
    sys.exit(int(failed))
