"""Watch Tessa Tally's window from outside. Read only: it calls no owner address, sends no key and changes nothing.

    python agents/fable/helpers/tessa_watch.py --once
    python agents/fable/helpers/tessa_watch.py --until 202611300045 [--every 900] [--known near-top:3200,bad-share:4100,lamp-near]

It reads her window's own data (GET <her address>/window; the address comes from the config her MSI tasks use) every
`every` seconds and stays silent. It ends with ONE plain line, which wakes the session that started it, when:
  - a flag is open that has no team note yet and is not listed in --known (kind:visit it was raised at),
  - her home reports a fault, or she is paused,
  - her lamp answer number is 32 or less from her door answer number at her last fine record (not if --known has
    lamp-near): in the lab, one long life had a bad stretch of about 750 rooms when they were about 5 to 12 apart,
  - her last wake is more than 15 minutes old by her home's own clock (her visits have stopped),
  - her window could not be read 4 times in a row (the MSI's own internet, or her home),
  - or the clock reaches --until (YYYYMMDDHHMM, local time): then it says nothing was seen.
A flag means "look the same day" (creature-observatory/second/msi/register.md, section 6). A fault or a stop means look now.
Run it in the background of a session; nothing is registered on the MSI.
"""
import argparse, io, json, sys, time, urllib.request

CONFIG = 'C:/Users/lilli/Projects/creature-second-data/config.json'
STALL_MS = 15 * 60 * 1000
DOOR, LAMP = 17, 18      # the lines of her door answer and her lamp answer in her fine record
LAMP_NEAR = 32           # sixteenths. Her own closest since her visit 200: 44, at visit 2,800 (34 at visit 100, when both were small)


def read_window(url):
    req = urllib.request.Request(url.rstrip('/') + '/window', headers={'User-Agent': 'window-watch', 'Accept': 'application/json'})
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read().decode('utf-8'))


def lamp_gap(w):
    """Her smallest door answer number less her largest lamp answer number at her last fine record; None if it is not there."""
    links = dict((l.get('line'), l) for l in ((w.get('fine') or {}).get('links') or []))
    d, l = links.get(DOOR), links.get(LAMP)
    if not d or not l or not isinstance(d.get('min'), int) or not isinstance(l.get('max'), int):
        return None
    return d['min'] - l['max']


def look(w, known):
    """The first thing to look at, as one line; None when there is nothing."""
    if not w.get('born'):
        return 'LOOK NOW: her home says she is not born (it should say born since Friday 11/27/2026)'
    if w.get('fault'):
        return 'LOOK NOW: her home reports a fault at visit %s: %s' % (w.get('visit'), json.dumps(w['fault'])[:300])
    if w.get('paused'):
        return 'LOOK NOW: she is paused at visit %s' % w.get('visit')
    at = (w.get('lastWake') or {}).get('at')
    if at and w.get('now') and w['now'] - at > STALL_MS:
        return 'LOOK NOW: her visits have stopped: her last wake was %d minutes ago, at visit %s' % ((w['now'] - at) // 60000, w.get('visit'))
    new = [f for f in (w.get('flags') or []) if not f.get('looked') and '%s:%s' % (f.get('what'), f.get('atVisit')) not in known]
    if new:
        return 'LOOK TODAY: her window shows a flag: %s. She is at visit %s.' % (
            '; '.join('%s since visit %s (%s)' % (f.get('what'), f.get('atVisit'), str(f.get('text'))[:160]) for f in new), w.get('visit'))
    gap = lamp_gap(w)
    if gap is not None and gap <= LAMP_NEAR and 'lamp-near' not in known:
        return ('LOOK TODAY: her lamp answer number is %d from her door answer number at her fine record of visit %s (the line is %d; '
                'in the lab one bad stretch came at about 5 to 12). She is at visit %s. Nothing is to be changed on her: read her '
                'numbers and write it in her history.') % (gap, (w.get('fine') or {}).get('visit'), LAMP_NEAR, w.get('visit'))
    return None


def stamp():
    return time.strftime('%A %m/%d/%Y %I:%M %p')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--once', action='store_true')
    ap.add_argument('--until')
    ap.add_argument('--every', type=int, default=900)
    ap.add_argument('--known', default='')
    a = ap.parse_args()
    url = json.load(io.open(CONFIG, encoding='utf-8'))['url']
    known = set(k.strip() for k in a.known.split(',') if k.strip())
    if a.once:
        w = read_window(url)
        fe = w.get('feelings') or {}
        flags = w.get('flags') or []
        print('%s: visit %s; wakes %s; fault %s; paused %s; rests %s; skips %s; open flags %d (%d with the team note); set aside %d; her last %s rooms: %s good, %s bad, %s neither; door number less lamp number: %s' % (
            stamp(), w.get('visit'), w.get('wakes'), 'yes' if w.get('fault') else 'none', 'yes' if w.get('paused') else 'no', w.get('rests'), w.get('skips'),
            len(flags), len([f for f in flags if f.get('looked')]), len(w.get('aside') or []), fe.get('count'), fe.get('good'), fe.get('bad'), fe.get('none'), lamp_gap(w)))
        print(look(w, known) or 'nothing to look at')
        return
    if not a.until or len(a.until) != 12 or not a.until.isdigit():
        sys.exit('give --until YYYYMMDDHHMM (local time), or --once')
    fails, last = 0, None
    while time.strftime('%Y%m%d%H%M') < a.until:
        try:
            w = read_window(url)
            fails, last = 0, w.get('visit')
            line = look(w, known)
            if line:
                print(stamp() + ' ' + line)
                return
        except Exception as e:   # the MSI's own internet drops now and then: only a run of misses is worth a wake
            fails += 1
            if fails >= 4:
                print('%s her window could not be read 4 times in a row (%s: %s). The MSI\'s own internet, or her home. She was at visit %s at the last good look.' % (
                    stamp(), type(e).__name__, str(e)[:160], last))
                return
        end = time.time() + a.every
        while time.time() < end and time.strftime('%Y%m%d%H%M') < a.until:
            time.sleep(20)
    print('%s nothing to look at since this watch began; she was at visit %s at its last look.' % (stamp(), last))


if __name__ == '__main__':
    main()
