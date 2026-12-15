import sys, re
from playwright.sync_api import sync_playwright
site=sys.argv[1]
errors=[]
with sync_playwright() as p:
    browser=p.webkit.launch()
    def phone():
        tab=browser.new_page(viewport={'width':844,'height':390},device_scale_factor=1,has_touch=True,is_mobile=True)
        tab.set_default_timeout(12000)
        tab.on('pageerror',lambda e:errors.append(str(e)[:115]))
        tab.on('response',lambda r:errors.append('HTTP '+str(r.status)) if r.status>=400 else None)
        return tab
    def snap(a,tag):
        a.screenshot(path='test/output/'+tag+'.png')
    def seat(a,prism=False):
        return a.evaluate("""pc=>{let key=pc?'pc-seat':Object.keys(sessionStorage).find(k=>k.startsWith('tm.room.'))
            let value=sessionStorage.getItem(key)
            return pc?JSON.parse(value)?.resume:value}""",prism)
    try:
        a,b=phone(),phone()
        a.goto(site+'/games/tidemark-72/')
        a.locator('#rooms').tap()
        a.locator('[data-go="play/close-quarters/"]').tap()
        a.locator('#servers .pick').first.wait_for()
        snap(a,'list')
        a.locator('[data-do="nav-private"]').tap()
        a.locator('a.west').first.wait_for()
        link=a.url
        assert re.search('/play/close-quarters/#[A-Z0-9]{8}/$',link)
        snap(a,'private')
        b.goto(link)
        b.locator('a.east').first.wait_for()
        a.locator('a.west').first.tap()
        b.locator('a.east').first.tap()
        for tab in [a,b]:tab.wait_for_selector('#hud:visible')
        assert seat(a) and seat(b) and seat(a)!=seat(b)
        assert '/west/' in a.url and '/east/' in b.url
        original=seat(a)
        snap(a,'west')
        snap(b,'east')
        a.reload()
        a.wait_for_selector('#hud:visible')
        assert seat(a)==original
        assert b.locator('#hud').is_visible()
        a.locator('#pause').tap()
        a.locator('[data-do="home"]').tap()
        a.locator('a.west').first.wait_for()
        assert not seat(a)
        assert b.locator('#hud').is_visible()
        print('PASS Tidemark / two mobile WebKit windows, fresh invitation, east and west, reload, leave')
        a.close()
        b.close()
        a,b=phone(),phone()
        for tab in [a,b]:
            tab.goto(site+'/games/prism-court/')
            tab.locator('#pvp').tap()
        a.get_by_role('button',name='Create court').tap()
        a.wait_for_function("() => /^[A-Z0-9]{5}$/.test(document.querySelector('#paneltitle')?.textContent)")
        code=a.locator('#paneltitle').text_content()
        b.locator('#code').fill(code)
        b.get_by_role('button',name='Join court').tap()
        for tab in [a,b]:tab.wait_for_selector('#game:visible')
        snap(a,'court')
        assert seat(a,True) and seat(b,True) and seat(a,True)!=seat(b,True)
        original=seat(b,True)
        b.reload()
        b.wait_for_selector('#game:visible')
        assert seat(b,True)==original
        a.wait_for_function("document.querySelector('#theirname').textContent==='RIVAL'")
        b.locator('#stop').tap()
        b.get_by_role('button',name='Leave match').tap()
        a.wait_for_function("document.querySelector('#theirname').textContent.includes('BOT')")
        snap(a,'bot')
        print('PASS Prism Court / create, code join, two mobile windows, reload, leave and visible bot')
        assert not errors,errors
        print('PASS no page exceptions or failed HTTP responses')
    except Exception:
        for i,tab in enumerate(browser.contexts):
            if tab.pages:snap(tab.pages[0],'error'+str(i))
        print('Page errors',errors[:5])
        raise
    finally:
        browser.close()
