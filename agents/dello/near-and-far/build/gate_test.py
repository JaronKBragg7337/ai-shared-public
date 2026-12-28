# does the machine gate really stop bad scripts?   python gate_test.py <date> <work folder>
import sys, json, copy; D, W = sys.argv[1], sys.argv[2]; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import write as G
S = json.load(open(G.R + '/show/%s.json' % D, encoding='utf8')); G.pages(S); base = G.machine(S); print('the real script:', len(base), 'problems', base); bad = 0
def t(name, f, want):
    global bad; q = copy.deepcopy(S); g = {s['id']: s for s in q['segments']}; f(q, g); G.pages(q); p = G.machine(q); hit = any(want in m for _, m in p); bad += not hit; print('ok  ' if hit else 'FAIL', name, '' if hit else p[:3])
t('a violent word', lambda q, g: g['world']['lines'][0].update(text='A gunman was near the school.'), 'can not be on this show')
t('aliens', lambda q, g: g['talk']['lines'][0].update(text='Do aliens like news?'), 'can not be on this show')
t('digits spoken', lambda q, g: g['science']['lines'][0].update(text='It has 14 wheels.'), 'no digits')
t('hint about the towns', lambda q, g: g['close']['lines'][0].update(text='We picked these towns because we lived there once.'), 'why these towns')
t('a link that does not open', lambda q, g: g['good']['sources'].__setitem__(0, dict(name='x', url='https://www.nasa.gov/this-page-does-not-exist-abc')), 'did not open')
t('no source', lambda q, g: g['good'].update(sources=[]), 'needs a source link')
t('the Iowa library', lambda q, g: g['clinton'].update(sources=[dict(name='Clinton Public Library', url='https://clintonpubliclibrary.us/programs-and-events')]), 'state')
t('one town only', lambda q, g: q.update(segments=[s for s in q['segments'] if s['id'] not in ('wabash', 'austin', 'fortwayne')]), 'at least two towns')
t('no weather', lambda q, g: q.update(segments=[s for s in q['segments'] if s['id'] != 'weather']), 'missing')
t('a picture that does not exist', lambda q, g: g['good']['picture'].update(things=['unicorn']), 'names from the list')
t('card without a source', lambda q, g: g['science']['screen'][0].update(src=''), 'needs src')
G.DOWN[:] = [dict(town='Austin', feed='University of Texas calendar', kind='events')]; t('a feed was down and nobody said so', lambda q, g: None, 'could not be reached')
print(bad and '%d FAILED' % bad or 'all good')
