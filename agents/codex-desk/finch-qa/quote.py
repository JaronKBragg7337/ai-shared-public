"""Exercise the local estimate, render print PDFs in memory and inspect extracted text."""
from decimal import Decimal, ROUND_CEILING
from pathlib import Path
from playwright.sync_api import sync_playwright
import subprocess
import re

PILOT = Path(__file__).resolve().parents[3] / "projects/money-desk/austin-pilot/weekly"


def check(page, expected, private):
    page.locator("#preview").click()
    assert page.locator("#publicPrice").inner_text() == expected
    assert page.locator("#proposal").is_visible()
    pdf = page.pdf(format="Letter", prefer_css_page_size=True, display_header_footer=False)
    raw = subprocess.run(["pdftotext", "-", "-"], input=pdf, capture_output=True, check=True)
    visible = " ".join(raw.stdout.decode("utf-8").split()).lower()
    compact = visible.replace(" ", "")
    assert all(s.replace(" ", "") in compact for s in ("estimated price before tax", "scope of work", expected,
                                      "example office project", "sample cleaning co."))
    blocked = private + ["profit", "cost", "target", "margin", "labor", "per hour", "crew size"]
    assert not any(re.search(re.escape(word.replace(" ", "")) + r"(?![\d.])", compact)
                   for word in blocked), "private figures or labels printed"
    assert re.findall(r"\$[0-9,]+(?:\.[0-9]{2})?", compact) == [expected], "unexpected amounts"
    print("PASS", expected, "PDF", raw.stdout.count(b"\x0c"), "page(s), no internal figures or labels")
    page.locator("#back").click()


with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, args=["--disable-gpu"])
    page = browser.new_page(viewport={"width": 375, "height": 812}, locale="en-US")
    page.route("https://**/*", lambda route: route.abort())
    page.route("http://**/*", lambda route: route.abort())
    page.goto((PILOT / "Quote-desk.html").as_uri())
    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
    check(page, "$500.00", ["$400", "$23", "$345", "$55", "$100", "20%"])
    page.locator("#touch").fill("2")
    check(page, "$557.50", ["$446", "$23", "$391", "$55", "$111.50", "20%"])
    page.locator("#rate").fill("27.31")
    page.locator("#other").fill("98.76")
    page.locator("#margin").fill("17.3")
    expected = (Decimal("27.31")*17 + Decimal("98.76"))/Decimal("0.827")
    expected = "$" + str(expected.quantize(Decimal("0.01"), rounding=ROUND_CEILING))
    check(page, expected, ["27.31", "98.76", "17.3", "$464.27", "$563.03"])
    page.locator("#margin").fill("100")
    assert page.locator("#preview").is_disabled()
    print("PASS invalid margin blocked and builder fits 375px")
    browser.close()
