"""Desktop engines at phone dimensions. All gameplay and serving are local."""
from pathlib import Path, PurePosixPath
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright
import sys

HERE = Path(__file__).resolve().parent
SHOTS = HERE / 'checks'
SHOTS.mkdir(exist_ok=True)
GAMES = {'prism-court': ('prism-court','Prism-Court'), 'tidemark-72': ('tidemark','Tidemark-72')}


class Site(SimpleHTTPRequestHandler):
    def log_message(self,*args):
        pass

    def translate_path(self,path):
        parts = PurePosixPath(urlsplit(path).path).parts
        if len(parts)<3 or parts[1]!='games' or parts[2] not in GAMES or '..' in parts:
            return str(HERE/'no-file')
        slug=parts[2]
        rest=parts[3:] or ['index.html']
        patched=(HERE/'patch'/'games'/slug).joinpath(*rest)
        return str(patched if patched.exists() else
                   (HERE.parent/GAMES[slug][0]/'public').joinpath(*rest))


def verify(browser, engine, slug, base, offline):
    pc=slug=='prism-court'
    folder,name=GAMES[slug]
    suffix=engine+'-'+slug+('-file' if offline else '-web')
    tab=browser.new_page(viewport={'width':390,'height':844},device_scale_factor=1,
                         is_mobile=True,has_touch=True,locale='en-US')
    fail=[]
    tab.on('pageerror',lambda e:fail.append(str(e)[:100]))
    tab.on('request',lambda r:fail.append('external call') if
           urlsplit(r.url).scheme in ('http','https') and not r.url.startswith(base) else None)
    tab.route('https://**/*',lambda r:r.abort())
    tab.set_default_timeout(22000)
    q=tab.locator
    def snap(tag):
        tab.screenshot(path=SHOTS/f'{suffix}-{tag}.png')
    def hit(css):
        return q(css).first.evaluate("""e=>{const b=e.getBoundingClientRect(),x=b.x+b.width/2,y=b.y+b.height/2;
         return b.width>0 && b.height>0 && b.x>=-1 && b.y>=-1 && b.right<=innerWidth+1 &&
            b.bottom<=innerHeight+1 && e.contains(document.elementFromPoint(x,y))}""")
    def link():
        anchor=q('#panel .studio-link')
        assert anchor.count()==1 and anchor.get_attribute('href')=='https://heartbeatobservatory.com/'
        assert anchor.get_attribute('target')=='_blank' and 'noopener' in anchor.get_attribute('rel')
        anchor.scroll_into_view_if_needed()
        assert hit('#panel .studio-link'),suffix+' link'
    try:
        url=(HERE.parent/folder/(name+'.html')).as_uri() if offline else base+'games/'+slug+'/'
        tab.goto(url)
        q('#makers').wait_for()
        tab.evaluate('document.fonts.ready')
        sizes=[(390,844)] if offline else [(390,844),(320,568),(568,320),(844,390),(1280,720)]
        for w,h in sizes:
            tab.set_viewport_size({'width':w,'height':h})
            tab.wait_for_timeout(240)
            assert q('.edition' if pc else '.brand').inner_text().strip().lower()=='heartbeat observatory'
            menu=['#play','#makers']+(['#learn','#inspect','#sound','#settings'] if pc else
                   ['#help','#settings','#selectMode'])+([] if offline else ['#pvp' if pc else '#rooms'])
            if w in (390,320,568):snap(str(w)+'-menu')
            for s in menu:assert hit(s), (suffix,w,s,q(s).bounding_box())
            assert q('#makers').bounding_box()['height']>=44
            q('#makers').tap()
            q('#panel .makers').wait_for()
            credits=q('#panel').inner_text().lower()
            for word in ['credits','heartbeat observatory llc','fort wayne, indiana','idea by',
                         'jaron k. bragg','built by','codex','claude','poly haven','cc0','three.js',
                         'mit','barlow','sil ofl 1.1','heartbeatobservatory.com']:
                assert word in credits,(suffix,w,word)
            assert q('#panel').evaluate("e=>e.scrollWidth<=e.clientWidth+1"), (suffix,w,'panel overflow')
            if w in (390,320,568,844):snap(str(w)+'-credits')
            if w in (390,568,844):assert q('#panel').evaluate("e=>e.scrollHeight<=e.clientHeight+1"),(suffix,w,'panel height',q('#panel').evaluate("e=>[e.scrollHeight,e.clientHeight]"))
            link()
            q('#panel button').first.tap()
            assert q('#overlay').is_hidden()
            assert hit('#makers')
        tab.set_viewport_size({'width':390,'height':844})
        q('#makers').tap()
        tab.keyboard.press('Escape')
        assert q('#overlay').is_hidden()
        q('#play').tap()
        if not pc:q('[data-nav="solo-0"]').tap()
        pause='#stop' if pc else '#pause'
        q(pause).wait_for()
        assert hit(pause)
        assert q('.studio-link:visible').count()==0 and not q('#makers').is_visible()
        if not pc:
            for s in ['#dash','#skill','#fire']:assert hit(s),s
        snap('390-live')
        q(pause).tap()
        q('#panel .studio-link').wait_for()
        snap('390-pause')
        link()
        tab.get_by_role('button',name='Resume',exact=True).tap()
        assert q('#overlay').is_hidden()
        assert hit(pause)
        assert not fail,(suffix,fail)
        print('PASS',suffix,'sizes',len(sizes),'menu, credits, back, Esc, play, pause, home URL and resume',flush=True)
    except Exception:
        snap('error')
        print('HOLD',suffix, 'errors',len(fail), flush=True)
        raise
    finally:
        tab.close()


if __name__=='__main__':
    server=ThreadingHTTPServer(('127.0.0.1',0), Site)
    Thread(target=server.serve_forever,daemon=True).start()
    try:
        with sync_playwright() as p:
            for engine in sys.argv[1:] or ['webkit','chromium']:
                browser=p.webkit.launch() if engine=='webkit' else p.chromium.launch(
                     channel='chrome',args=['--enable-gpu','--use-angle=d3d11'])
                try:
                    for off in (False,True):
                        for game in GAMES:
                            verify(browser,engine,game,f'http://127.0.0.1:{server.server_port}/',off)
                finally:
                    browser.close()
    finally:
        server.shutdown()
        server.server_close()
