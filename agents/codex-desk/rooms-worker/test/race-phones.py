"""Exercise the real menu and WebSocket client on two independent mobile WebKit contexts."""
from functools import partial
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
import sys
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parent/'output/last-light-phones'
shots=root.parent/'race-checks'
shots.mkdir(exist_ok=True)
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args):pass
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(root)))
Thread(target=server.serve_forever,daemon=True).start()
origin=f'http://127.0.0.1:{server.server_port}'
errors=[]
def page(browser,track):
    p=browser.new_page(viewport={'width':844,'height':390},device_scale_factor=1,
                       is_mobile=True,has_touch=True)
    p.on('pageerror',lambda e:errors.append(type(e).__name__))
    p.set_default_timeout(30000)
    p.goto(origin+'/games/last-light/?test&track='+track)
    ready(p)
    return p

def ready(p):
    p.wait_for_function('!!window.sprint',timeout=60000)
def until(p,expr):
    p.wait_for_function('()=>{const {w,me,phase}=sprint.read();return '+expr+'}', timeout=22000)
def shot(p,name):
    p.screenshot(path=shots/(name+'.png'),scale='css')
def room(p,n):
    until(p,"phase==='run' && w.seats?.length==="+str(n))
def join(p,n):
    p.locator('#online').tap()
    room(p,n)
def read(p,expr):
    return p.evaluate('()=>{const {w,me,phase}=sprint.read();return '+expr+'}')

def race(browser,track,last):
    print('Opening two WebKit windows',track,flush=True)
    a=page(browser,track)
    b=page(browser,track)
    try:
        join(a,1)
        assert read(a,'w.laps')==(3 if track=='oval' else 2)
        a.keyboard.down('w')
        until(a,'w.cars[me].speed>5')
        initial=read(a,'w.time')
        join(b,2)
        room(a,2)
        assert read(b,'w.time')>=initial
        assert read(a,'me')==0 and read(b,'me')==1
        assert read(a,'w.seats')==read(b,'w.seats')
        assert read(a,'w.cars.length')==read(b,'w.cars.length')==8
        b.keyboard.down('w')
        until(a,'w.cars[1].speed>3')
        b.locator('#pit').tap()
        b.locator('[data-plan="0"]').tap()
        until(a,'w.cars[1].plan===0')
        shot(a,track+'-host')
        shot(b,track+'-join')
        print('PASS',track,'mid-race join, shared movement and pit order',flush=True)
        name=read(b,'w.seats.find(([n])=>n===me)[1]')
        time=read(b,'w.time')
        b.keyboard.up('w')
        b.reload(wait_until='domcontentloaded')
        ready(b)
        room(b,2)
        room(a,2)
        assert read(b,'me')==1
        assert read(b,'w.seats.find(([n])=>n===me)[1]')==name
        assert read(b,'w.cars[me].plan')==0 and read(b,'w.time')>time
        shot(b,track+'-reload')
        print('PASS',track,'same tab reloaded into the same driver and car',flush=True)
        b.locator('#pause').tap()
        room(a,1)
        before=read(a,'w.cars[1].s')
        until(a,'w.cars[1].s>'+str(before+1.5))
        assert read(b,"phase==='paused'")
        b.locator('#resume').tap()
        bt=read(b,'w.time')
        until(b,"phase==='run' && w.time>"+str(bt+.3))
        shot(b,track+'-offline')
        print('PASS',track,'pause releases to NPC and resume continues offline',flush=True)
        if last:
            b.reload(wait_until='domcontentloaded')
            ready(b)
            assert read(b,"phase==='grid'")
            at=read(a,'w.time')
            print('STOP_ROOM_FIXTURE',flush=True)
            until(a,"document.querySelector('#radio').hidden && phase==='run' && w.time>"+str(at+.5))
            b.locator('#online').tap()
            b.wait_for_function("document.getElementById('hint').textContent.includes('offline')")
            gas=b.locator('[data-input="gas"]').bounding_box()
            b.mouse.move(gas['x']+gas['width']/2,gas['y']+gas['height']/2)
            b.mouse.down()
            until(b,"phase==='run' && w.cars[0].speed>3")
            b.mouse.up()
            shot(b,track+'-offline-start')
            print('PASS active disconnect and initial join failure both drive offline',flush=True)
        else:
            a.locator('#pause').tap()
        assert not errors,errors
    except Exception:
        for i,p in enumerate((a,b)):
            try:
                shot(p,'failed-'+track+str(i))
                print('Observed',i,read(p,'[phase,me,w.time,w.seats?.length,performance.getEntriesByType("navigation")[0]?.type,performance.navigation?.type]'),flush=True)
            except Exception:pass
        raise
    finally:
        a.context.close()
        b.context.close()

try:
    with sync_playwright() as pw:
        browser=pw.webkit.launch()
        tracks=sys.argv[1:] or ['oval','eight']
        for track in tracks:
            race(browser,track,track==tracks[-1])
        browser.close()
        assert not errors,errors
        print('PASS no page errors')
finally:
    server.shutdown()
    server.server_close()
