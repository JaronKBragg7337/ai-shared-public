import json,collections
R=[json.loads(l) for l in open('sweep.jsonl',encoding='utf8')]
print(len(R),'pages')
for d in R:
    p=[]
    if d.get('fail') or d.get('load'): p.append('LOAD '+(d.get('fail') or d.get('load')))
    if d.get('status') not in (200,304): p.append('status %s'%d.get('status'))
    if d.get('err'): p.append('ERR '+' | '.join(d['err'][:2]))
    b=[x for x in d.get('bad',[]) if 'favicon' not in x]
    if b: p.append('MISSING '+' ; '.join(b[:3]))
    if d.get('over',0)>2 and 'hidden' not in d.get('s','')[:6]: p.append('WIDE by %d %s'%(d['over'],d.get('wide')))
    if d.get('noimg'): p.append('NO PICTURE '+str(d['noimg'][:2]))
    if not d.get('vp',True): p.append('no phone setting')
    if d.get('at') and d['at'].strip('/')!=d['u'].strip('/'): p.append('goes to '+d['at'])
    if d.get('ms',0)>9000: p.append('slow %d ms'%d['ms'])
    if p: print('-',d['u'],'::',' || '.join(p)[:430])
