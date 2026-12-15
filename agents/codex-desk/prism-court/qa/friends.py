from shots import *
import subprocess,json, re
from contextlib import contextmanager
@contextmanager
def runserver():
 env=dict(os.environ,HOST_BIND='127.0.0.1',PORT='0')
 proc=subprocess.Popen(['node','server.mjs'],env=env,stdout=subprocess.PIPE,text=True)
 try:
  line=proc.stdout.readline();assert 'ready' in line
  yield 'http://127.0.0.1:'+line.split()[-1]+'/games/prism-court/'
 finally:
  proc.terminate();proc.wait(timeout=5)
def button(page,label):page.get_by_role("button",name=label,exact=True).first.click(timeout=10500)
def wait(page,selector,ms=20000):page.wait_for_selector(selector,timeout=ms)
if __name__=='__main__':
 with runserver() as url,sync_playwright() as p:
  b=launch(p,'webkit')
  a=pagefor(b,url,844,390,2);f=pagefor(b,url,390,844,2)
  a.locator('#pvp').click()
  shot(a,'duel-entry');button(a,'Create court')
  a.wait_for_function("()=>document.querySelector('#panel .overline')?.textContent==='YOUR COURT CODE'",timeout=14000)
  room=a.locator('#paneltitle').text_content()
  assert len(room)==5
  f.locator('#pvp').click();f.locator('#code').fill(room)
  button(f,'Join court')
  for q in (a,f):wait(q,'#game')
  print('Joined on two browser contexts',flush=True)
  a.keyboard.down('Space');a.keyboard.down('ArrowRight')
  a.wait_for_timeout(870);a.keyboard.up('ArrowRight')
  a.wait_for_function("()=>document.querySelector('#notice')?.textContent===''",timeout=9000)
  a.keyboard.up('Space')
  shot(a,'duel-host');shot(f,'duel-guest')
  f.reload();wait(f,'#game',24000);wait(a,'#game',24000)
  print('Reconnect after reload',flush=True)
  wait(a,'#paneltitle',65000);wait(f,'#paneltitle',65000)
  print('finish',a.locator('#paneltitle').text_content(),f.locator('#paneltitle').text_content(),flush=True)
  assert set([a.locator('#paneltitle').text_content(),f.locator('#paneltitle').text_content()])=={'Rival wins','You win'}
  assert a.locator('#mypts').text_content()==f.locator('#theirpts').text_content()
  shot(a,'duel-result')
  button(a,'Request rematch');button(f,'Request rematch');wait(a,'#game');wait(f,'#game')
  assert a.locator('#mypts').text_content()=='0'
  print('Rematch',flush=True)
  f.locator('#stop').click();button(f,'Leave match');wait(a,'#paneltitle')
  assert 'friend left' in a.locator('#panel p').text_content()
  button(a,'Practice offline');wait(a,'#game')
  print('Leave, return to solo PASS',flush=True)
  b.close()
