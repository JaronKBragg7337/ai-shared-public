"""Read-only check of the public main menus. No rooms or invitation links are opened."""
from playwright.sync_api import sync_playwright
from pathlib import Path
from urllib.parse import urlsplit
import sys
import re

HERE = Path(__file__).resolve().parent
website = 'https://heartbeatobservatory.com'
shots=HERE/'checks'
shots.mkdir(exist_ok=True)
games = ['tidemark-72', 'prism-court']
with sync_playwright() as p:
    browser=p.webkit.launch()
    for game in games:
        print('Checking',game,flush=True)
        profile={**p.devices['iPhone 13 landscape'],'viewport':{'width':844,'height':390}}
        profile.pop('default_browser_type',None)
        if '--light' in sys.argv:
            profile['device_scale_factor']=1
        ctx=browser.new_context(**profile)
        page=ctx.new_page()
        issues=[]
        page.on('pageerror', lambda err:issues.append(type(err).__name__))
        res={}
        def record(r):
            name=Path(urlsplit(r.url).path).name
            if name in (game,'game.js','style.css','index.html'):
                res[name]=r
        page.on('response',record)
        response=page.goto(website+'/games/'+game+'/',wait_until='domcontentloaded',timeout=45000)
        q=page.locator
        q('#play').wait_for(timeout=40000)
        page.evaluate('document.fonts.ready')
        page.wait_for_timeout(700)
        def snap(tag):
            page.screenshot(path=shots/('live-'+game+'-'+tag+'.png'),scale='css')
        def report():
            print('window',page.evaluate('[innerWidth,innerHeight,devicePixelRatio]'))
            print('controls',page.evaluate("""() => [...document.querySelectorAll('.tools button, .links button')].map(e=>{
            const r=e.getBoundingClientRect(),s=getComputedStyle(e);
            return [e.id,[r.x,r.y,r.width,r.height].map(Math.round),s.display,s.visibility,
                      e.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2))]
            })"""))
        print('http',response.status, 'errors',len(issues), 'makers count',q('#makers').count())
        for k,r in res.items():
            try:
                value=r.body().decode()
                name='index.html' if k==game else k
                local=(HERE/'patch/games'/game/name).read_text(encoding='utf-8')
                print(k,r.status,r.headers.get('age','-'),r.headers.get('x-vercel-cache','-'),
                      'identical' if value.strip()==local.strip() else 'different',
                      'has stamp',any(word in value for word in ['creditRoll','.studio-link','id="makers"']))
            except Exception:
                print(k,'comparison failed')
        report()
        snap('844')
        def tap_credits():
            assert q('#makers').count()==1 and q('#makers').is_visible(),game
            assert q('#makers').evaluate("""e=>{const r=e.getBoundingClientRect();
                return r.width>=44 && r.height>=44 && r.x>=0 && r.y>=0 &&
                    r.right<=innerWidth && r.bottom<=innerHeight &&
                    e.contains(document.elementFromPoint(r.x+r.width/2, r.y+r.height/2))}""")
            q('#makers').tap(timeout=4000)
            q('#panel .makers').wait_for(timeout=5000)
            assert q('#panel .studio-link').get_attribute('href')==website+'/'
            assert 'Jaron K. Bragg' in q('#panel .makers').inner_text()
            assert q('#panel').evaluate('e=>e.scrollWidth<=e.clientWidth+1 && e.scrollHeight<=e.clientHeight+1')
            snap(str(page.viewport_size['width'])+'-credits')
            q('#panel button').first.tap()
            assert q('#overlay').is_hidden()
        tap_credits()
        page.set_viewport_size({'width':390,'height':844})
        page.wait_for_timeout(450)
        report()
        snap('390')
        tap_credits()
        page.set_viewport_size({'width':844,'height':390})
        page.wait_for_timeout(450)
        report()
        snap('rotated')
        tap_credits()
        assert not issues
        print('PASS live',game,'all three orientations and taps, no page errors')
        ctx.close()
    browser.close()
