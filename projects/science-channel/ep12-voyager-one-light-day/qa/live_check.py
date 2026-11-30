# Live phone check for Science 8.12: WebKit, 375 px, heartbeatobservatory.com/tv/?ch=8.12
import json
from playwright.sync_api import sync_playwright
OUT = "C:/Users/lilli/AI-Shared/projects/science-channel/ep12-voyager-one-light-day/qa/live/"
with sync_playwright() as p:
    b = p.webkit.launch()
    pg = b.new_page(viewport={"width": 375, "height": 812}, device_scale_factor=2, is_mobile=True, has_touch=True)
    pg.goto("https://heartbeatobservatory.com/tv/?ch=8.12", wait_until="networkidle", timeout=60000)
    pg.wait_for_timeout(4000)
    pg.screenshot(path=OUT + "1-loaded.png")
    info = pg.evaluate(r"""() => { const vs=[...document.querySelectorAll('video')].map(v=>({src:v.currentSrc||v.src,poster:v.poster,dur:v.duration,w:v.videoWidth,h:v.videoHeight,ready:v.readyState,vis:v.getBoundingClientRect().width}));
      return {url:location.href, title:document.title, sw:document.documentElement.scrollWidth, cw:document.documentElement.clientWidth, bodySW:document.body.scrollWidth, videos:vs,
      text:document.body.innerText.split(String.fromCharCode(10)).filter(l=>/Light-Day|8[.]12/.test(l)).slice(0,6)} }""")
    print(json.dumps(info, indent=1))
    # posters: check the poster image loads
    for v in info["videos"]:
        if v["poster"]:
            r = pg.request.get(v["poster"]); print("poster", v["poster"], r.status, r.headers.get("content-type"))
    ok = pg.evaluate("""async () => { const v=[...document.querySelectorAll('video')].find(x=>(x.currentSrc||x.src).includes('ep12')); if(!v) return 'no ep12 video';
      v.muted=true; try{ await v.play(); }catch(e){ return 'play error '+e; } await new Promise(r=>setTimeout(r,5000));
      return {t:v.currentTime, paused:v.paused, dur:v.duration, w:v.videoWidth, h:v.videoHeight} }""")
    print("play:", ok)
    pg.screenshot(path=OUT + "2-playing.png")
    print("after play sw/cw:", pg.evaluate("[document.documentElement.scrollWidth, document.documentElement.clientWidth]"))
    b.close()
