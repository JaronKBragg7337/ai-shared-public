"""Optional browser tests of our local HTML only. Simulation result, not proven physically."""
from dataclasses import replace
from pathlib import Path
import argparse

from playwright.sync_api import sync_playwright
from models import REF, BASE, bought, plant, LABEL

root = Path(__file__).resolve().parent


def check(page, o, g, a, b):
    s = replace(REF,overlap=o,transfer=g,drag=a,overhead=b)
    for k, (d,n) in enumerate([BASE, (1.,3.), (1.,4.5)]):
        target = plant(d,n,s)
        cells = page.locator("#rows tr").nth(k).locator("td").all_inner_texts()
        assert len(cells)==5
        for text,expected in zip(cells[1:], (target["inputs"]["heater"],
                                          bought(target)-target["inputs"]["heater"],
                                          bought(target),target["total_in"])):
            assert abs(float(text)-expected)<.00501, (text,expected)
    saved = bought(target)-bought(plant(1.,4.5,s,gate=(.01,.05,.05)))
    note = page.locator("#switch").inner_text()
    assert (f"{abs(saved):.3f}" in note and ("saves" in note)==(saved>0)) or (abs(saved)<.0005 and "even" in note)
    assert not page.evaluate("document.documentElement.scrollWidth>innerWidth")
    assert page.locator("#graph circle").count()==3


def exercise(browser, shot):
    page = browser.new_page()
    errors = []
    page.on("pageerror",lambda e:errors.append(str(e)))
    for w,h in [(1280,960),(768,1024),(390,844),(320,660)]:
        page.set_viewport_size(dict(width=w,height=h))
        page.goto((root/"compare.html").as_uri())
        check(page,.9,1.,.2,1.6)
        if shot and w in (1280,390):
            page.screenshot(path=str(shot.with_name(shot.stem+str(w)+".png")),full_page=True)
        page.locator("#late").click()
        check(page,0.,1.,.2,1.6)
        page.locator("#fouled").click()
        check(page,.9,.45,.4,1.6)
        page.locator("#reset").click()
        page.locator("#overlap").press("ArrowRight")
        check(page,.91,1.,.2,1.6)
        page.locator("#overhead").press("End")
        check(page,.91,1.,.2,3.2)
        width = page.locator("#graph").bounding_box()["width"]
        page.locator("#graph").click(position=dict(x=34+(width-51)*.5,y=60))
        check(page,.5,1.,.2,3.2)
        assert not errors,errors
    page.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--shot",type=Path)
    args=ap.parse_args()
    with sync_playwright() as pw:
        with pw.webkit.launch(headless=True) as browser:
            exercise(browser,args.shot)
    print(LABEL)
    print("WebKit passed. Four widths, six settings per width, Python agrees with displayed values.")
