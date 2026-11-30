from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.webkit.launch(); pg = b.new_page(viewport={"width": 375, "height": 812}, device_scale_factor=2, is_mobile=True, has_touch=True)
    pg.goto("https://heartbeatobservatory.com/artifacts/", wait_until="networkidle", timeout=60000); pg.wait_for_timeout(3000)
    r = pg.evaluate(r"""() => { const im=[...document.images].find(i=>i.src.includes('ep12-voyager')); if(!im) return {found:false, sw:document.documentElement.scrollWidth};
      im.scrollIntoView(); return {found:true, src:im.src, complete:im.complete, nw:im.naturalWidth, nh:im.naturalHeight, w:im.getBoundingClientRect().width, sw:document.documentElement.scrollWidth, cw:document.documentElement.clientWidth} }""")
    print(r); pg.wait_for_timeout(1000); pg.screenshot(path="live/3-artifacts.png"); b.close()
