"""Shared pieces. The key is loaded the same way tools/mailbox.py does it, and is never printed."""
import importlib.util, json, os, time, urllib.parse, urllib.request
ROOT = 'C:/Users/lilli/AI-Shared'; OUT = 'C:/Users/lilli/Backups/supabase-2026-12-22'   # outside every git repo: rows can be private
_s = importlib.util.spec_from_file_location('hb_mailbox', ROOT + '/tools/mailbox.py'); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
URL, _K = _m.settings()[:2]
def call(path, method='GET', data=None, head=None, raw=False, tries=5, timeout=90):
    h = {'apikey': _K, 'Authorization': 'Bearer ' + _K, **(head or {})}
    if data is not None: h['Content-Type'] = 'application/json'; data = json.dumps(data).encode()
    for i in range(tries):
        try:
            r = urllib.request.urlopen(urllib.request.Request(URL + path, data=data, headers=h, method=method), timeout=timeout)
            return r if raw else (json.loads(r.read() or b'null'), r.headers)
        except urllib.error.HTTPError as e:
            if e.code < 500 and e.code != 429 or i == tries - 1: raise RuntimeError('HTTP %s on %s' % (e.code, path.split('?')[0])) from None
        except Exception as e:
            if i == tries - 1: raise RuntimeError(type(e).__name__ + ' on ' + path.split('?')[0]) from None
        time.sleep(2 ** i)
def listing(bucket, prefix=''):
    """every file in a bucket: (name, size)"""
    off, out = 0, []
    while True:
        d, _ = call('/storage/v1/object/list/' + bucket, 'POST', {'prefix': prefix, 'limit': 1000, 'offset': off, 'sortBy': {'column': 'name', 'order': 'asc'}})
        for q in d:
            n = (prefix + '/' if prefix else '') + q['name']
            if q.get('id') is None: out += listing(bucket, n)
            else: out.append((n, (q.get('metadata') or {}).get('size', 0)))
        if len(d) < 1000: return out
        off += 1000
