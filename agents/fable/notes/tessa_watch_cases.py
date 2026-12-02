"""The watch's rule on made-up cases (nothing is read from her). Run from AI-Shared:
    python agents/fable/notes/tessa_watch_cases.py
"""
import importlib.util

spec = importlib.util.spec_from_file_location('tw', 'C:/Users/lilli/AI-Shared/agents/fable/helpers/tessa_watch.py')
tw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tw)
now = 1795966794141


def W(**k):
    w = {'born': True, 'visit': 3200, 'fault': None, 'paused': False, 'lastWake': {'at': now - 20000}, 'now': now, 'flags': [],
         'fine': {'visit': 3200, 'links': [{'line': 16, 'min': -38, 'max': -37}, {'line': 17, 'min': 114, 'max': 116}, {'line': 18, 'min': 61, 'max': 63}]}}
    w.update(k)
    return w


def fine(dmin, lmax):
    return {'visit': 3300, 'links': [{'line': 17, 'min': dmin, 'max': dmin + 2}, {'line': 18, 'min': lmax - 2, 'max': lmax}]}


note = {'at': now, 'note': 'x'}
top = {'what': 'near-top', 'atVisit': 3100, 'text': 't', 'looked': None}
cases = [
    ('all quiet', W(), set(), None),
    ('not born', W(born=False), set(), 'LOOK NOW: her home says she is not born'),
    ('fault', W(fault={'at': 1}), set(), 'LOOK NOW: her home reports a fault'),
    ('paused', W(paused=True), set(), 'LOOK NOW: she is paused'),
    ('stopped 16 minutes', W(lastWake={'at': now - 16 * 60000}), set(), 'LOOK NOW: her visits have stopped'),
    ('14 minutes is not a stop', W(lastWake={'at': now - 14 * 60000}), set(), None),
    ('a new flag', W(flags=[top]), set(), 'LOOK TODAY: her window shows a flag: near-top since visit 3100'),
    ('a flag with the team note', W(flags=[dict(top, looked=note)]), set(), None),
    ('a flag listed as known', W(flags=[top]), {'near-top:3100'}, None),
    ('a second flag beside a noted one', W(flags=[dict(top, looked=note), {'what': 'bad-share', 'atVisit': 3400, 'text': 'b', 'looked': None}]), set(),
     'LOOK TODAY: her window shows a flag: bad-share since visit 3400'),
    ('lamp 33 away: quiet', W(fine=fine(114, 81)), set(), None),
    ('lamp 32 away: look', W(fine=fine(114, 82)), set(), 'LOOK TODAY: her lamp answer number is 32 from her door answer number at her fine record of visit 3300'),
    ('lamp past the door: look', W(fine=fine(120, 125)), set(), 'LOOK TODAY: her lamp answer number is -5 from'),
    ('lamp near, listed as known', W(fine=fine(114, 100)), {'lamp-near'}, None),
    ('no fine record yet', W(fine=None), set(), None),
    ('a fine record without those lines', W(fine={'visit': 100, 'links': []}), set(), None),
    ('a fault comes before a near lamp', W(fault={'at': 1}, fine=fine(114, 100)), set(), 'LOOK NOW: her home reports a fault'),
    ('a new flag comes before a near lamp', W(flags=[top], fine=fine(114, 100)), set(), 'LOOK TODAY: her window shows a flag'),
]
bad = 0
for name, w, known, want in cases:
    got = tw.look(w, known)
    ok = (got is None) if want is None else (got is not None and got.startswith(want))
    bad += 0 if ok else 1
    print('ok ' if ok else 'NO ', name, '' if ok else '-> ' + repr(got))


def B(dmin, lmax):   # her live numbers, as /window/body gives them
    return {'skinCells': 18, 'numbers': [{'min': -49, 'max': -47}, {'min': dmin, 'max': dmin + 2}, {'min': lmax - 5, 'max': lmax}]}


live = [
    ('live numbers quiet, fine record quiet', W(), set(), B(120, 61), None),
    ('live 33 apart: quiet', W(), set(), B(114, 81), None),
    ('live 32 apart, fine record still far: look', W(), set(), B(114, 82), 'LOOK TODAY: her lamp answer number is 32 from her door answer number now (the line is 32'),
    ('live far, fine record near (an old dip, over): quiet', W(fine=fine(114, 100)), set(), B(120, 60), None),
    ('live near, listed as known', W(), {'lamp-near'}, B(114, 100), None),
    ('the body page could not be read: by the fine record, quiet', W(), set(), None, None),
    ('the body page could not be read: by the fine record, near', W(fine=fine(114, 90)), set(), None, 'LOOK TODAY: her lamp answer number is 24 from her door answer number at her fine record of visit 3300'),
    ('a body page without numbers: by the fine record', W(fine=fine(114, 90)), set(), {'cells': []}, 'LOOK TODAY: her lamp answer number is 24 from her door answer number at her fine record'),
    ('a body page with broken numbers: by the fine record', W(), set(), {'numbers': [1, 2, 3]}, None),
    ('a fault comes before a near live lamp', W(fault={'at': 1}), set(), B(114, 100), 'LOOK NOW: her home reports a fault'),
    ('a new flag comes before a near live lamp', W(flags=[top]), set(), B(114, 100), 'LOOK TODAY: her window shows a flag'),
]
for name, w, known, body, want in live:
    got = tw.look(w, known, body)
    ok = (got is None) if want is None else (got is not None and got.startswith(want))
    bad += 0 if ok else 1
    print('ok ' if ok else 'NO ', name, '' if ok else '-> ' + repr(got))
# another line (--lamp-line), set Tuesday 12/1/2026 after the two came to 31
other = [
    ('line 20: live 31 apart is quiet', W(), set(), B(125, 94), 20, None),
    ('line 20: live 21 apart is quiet', W(), set(), B(125, 104), 20, None),
    ('line 20: live 20 apart: look', W(), set(), B(125, 105), 20, 'LOOK TODAY: her lamp answer number is 20 from her door answer number now (the line is 20'),
    ('line 20: no body page, fine record 24 apart: quiet', W(fine=fine(114, 90)), set(), None, 20, None),
    ('line 20: no body page, fine record 14 apart: look', W(fine=fine(114, 100)), set(), None, 20, 'LOOK TODAY: her lamp answer number is 14 from her door answer number at her fine record'),
    ('line 20: a fault still comes first', W(fault={'at': 1}), set(), B(125, 120), 20, 'LOOK NOW: her home reports a fault'),
]
for name, w, known, body, line, want in other:
    got = tw.look(w, known, body, line)
    ok = (got is None) if want is None else (got is not None and got.startswith(want))
    bad += 0 if ok else 1
    print('ok ' if ok else 'NO ', name, '' if ok else '-> ' + repr(got))
print('live gap in a made-up case:', tw.live_gap(B(120, 61)), '; with no page:', tw.live_gap(None))
print('ALL %d OK' % (len(cases) + len(live) + len(other)) if bad == 0 else '%d FAILED' % bad)
print('door number less lamp number in the made-up quiet case:', tw.lamp_gap(W()))
