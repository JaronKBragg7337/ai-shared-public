"""Check finish panels using synthetic end states in a memory-only local build."""
from check import GAMES, HERE, SHOTS, ThreadingHTTPServer, Thread, Site, sync_playwright
import subprocess

BUILD = """
import {build} from 'esbuild'
import {readFileSync as read} from 'node:fs'
const hook = process.argv[1]
const packed=await build({entryPoints:['main.js'],bundle:true,minify:true,format:'iife',write:false,
 plugins:[{name:'only-for-results',setup(b){
  b.onLoad({filter:/[\\\\/]main\\.js$/},a=>({contents:read(a.path,'utf8')+'\\n'+hook,loader:'js'}))
 }}]})
process.stdout.write(packed.outputFiles[0].contents)
"""
server=ThreadingHTTPServer(('127.0.0.1',0),Site)
Thread(target=server.serve_forever,daemon=True).start()
try:
    with sync_playwright() as p:
        browser=p.webkit.launch()
        for slug,(folder,_) in GAMES.items():
            pc=slug=='prism-court'
            hook=("window.sampleEnd=()=>{state.score=[3,1];state.win=0;stats()}" if pc else
                  "window.sampleEnd=i=>{g.mode=i;g.end={team:0,why:'clock'};result()}")
            bundle=subprocess.run(['node','--input-type=module','-e',BUILD,hook],cwd=HERE.parent/folder,
                                  capture_output=True,check=True).stdout
            assert b'window.sampleEnd' in bundle
            assert b'window.sampleEnd' not in (HERE/'patch/games'/slug/'game.js').read_bytes()
            tab=browser.new_page(viewport=dict(width=390,height=844),is_mobile=True,has_touch=True)
            tab.route("**/game.js",lambda route:route.fulfill(body=bundle,content_type='application/javascript'))
            tab.goto('http://127.0.0.1:'+str(server.server_port)+'/games/'+slug+'/')
            tab.locator('#play').tap()
            if not pc:tab.locator('[data-nav="solo-0"]').tap()
            tab.locator('#stop' if pc else '#pause').wait_for()
            for i in ([0] if pc else [0,1,2,3]):
                tab.evaluate('i=>window.sampleEnd(i)',i)
                a=tab.locator('#panel .studio-link')
                assert a.get_attribute('href')=='https://heartbeatobservatory.com/'
                assert a.is_visible() and a.bounding_box()['y']+a.bounding_box()['height']<=844
                assert tab.get_by_role('button',name="Play again" if pc else "Rematch",exact=True).is_visible()
                tab.screenshot(path=SHOTS/(slug+'-result-'+str(i)+'.png'))
                print('PASS',slug,'result',i)
            tab.close()
        browser.close()
finally:
    server.shutdown()
    server.server_close()
