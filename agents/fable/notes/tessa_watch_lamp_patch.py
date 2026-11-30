"""One-time patch, Sunday 11/29/2026: the read-only watch also says when her lamp answer number is close to her door
answer number. Run from AI-Shared:  python agents/fable/notes/tessa_watch_lamp_patch.py
"""
import io

p = 'agents/fable/helpers/tessa_watch.py'
t = io.open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in t else '\n'
t = t.replace('\r\n', '\n')


def once(a, b):
    global t
    assert t.count(a) == 1, (a[:70], t.count(a))
    t = t.replace(a, b)


once("    python agents/fable/helpers/tessa_watch.py --until 202611300045 [--every 900] [--known near-top:3200,bad-share:4100]\n",
     "    python agents/fable/helpers/tessa_watch.py --until 202611300045 [--every 900] [--known near-top:3200,bad-share:4100,lamp-near]\n")
once("  - her home reports a fault, or she is paused,\n",
     "  - her home reports a fault, or she is paused,\n"
     "  - her lamp answer number is 32 or less from her door answer number at her last fine record (not if --known has\n"
     "    lamp-near): in the lab, one long life had a bad stretch of about 750 rooms when they were about 5 to 12 apart,\n")
once("STALL_MS = 15 * 60 * 1000\n",
     "STALL_MS = 15 * 60 * 1000\n"
     "DOOR, LAMP = 17, 18      # the lines of her door answer and her lamp answer in her fine record\n"
     "LAMP_NEAR = 32           # sixteenths. Her own closest so far: 44, at visit 2,800 (Sunday 11/29/2026)\n")
once("def look(w, known):\n",
     "def lamp_gap(w):\n"
     "    \"\"\"Her smallest door answer number less her largest lamp answer number at her last fine record; None if it is not there.\"\"\"\n"
     "    links = dict((l.get('line'), l) for l in ((w.get('fine') or {}).get('links') or []))\n"
     "    d, l = links.get(DOOR), links.get(LAMP)\n"
     "    if not d or not l or not isinstance(d.get('min'), int) or not isinstance(l.get('max'), int):\n"
     "        return None\n"
     "    return d['min'] - l['max']\n"
     "\n"
     "\n"
     "def look(w, known):\n")
once("            '; '.join('%s since visit %s (%s)' % (f.get('what'), f.get('atVisit'), str(f.get('text'))[:160]) for f in new), w.get('visit'))\n"
     "    return None\n",
     "            '; '.join('%s since visit %s (%s)' % (f.get('what'), f.get('atVisit'), str(f.get('text'))[:160]) for f in new), w.get('visit'))\n"
     "    gap = lamp_gap(w)\n"
     "    if gap is not None and gap <= LAMP_NEAR and 'lamp-near' not in known:\n"
     "        return ('LOOK TODAY: her lamp answer number is %d from her door answer number at her fine record of visit %s (the line is %d; '\n"
     "                'in the lab one bad stretch came at about 5 to 12). She is at visit %s. Nothing is to be changed on her: read her '\n"
     "                'numbers and write it in her history.') % (gap, (w.get('fine') or {}).get('visit'), LAMP_NEAR, w.get('visit'))\n"
     "    return None\n")
once("        print('%s: visit %s; wakes %s; fault %s; paused %s; rests %s; skips %s; open flags %d; set aside %d; her last %s rooms: %s good, %s bad, %s neither' % (\n"
     "            stamp(), w.get('visit'), w.get('wakes'), 'yes' if w.get('fault') else 'none', 'yes' if w.get('paused') else 'no', w.get('rests'), w.get('skips'),\n"
     "            len(w.get('flags') or []), len(w.get('aside') or []), fe.get('count'), fe.get('good'), fe.get('bad'), fe.get('none')))\n",
     "        flags = w.get('flags') or []\n"
     "        print('%s: visit %s; wakes %s; fault %s; paused %s; rests %s; skips %s; open flags %d (%d with the team note); set aside %d; her last %s rooms: %s good, %s bad, %s neither; door number less lamp number: %s' % (\n"
     "            stamp(), w.get('visit'), w.get('wakes'), 'yes' if w.get('fault') else 'none', 'yes' if w.get('paused') else 'no', w.get('rests'), w.get('skips'),\n"
     "            len(flags), len([f for f in flags if f.get('looked')]), len(w.get('aside') or []), fe.get('count'), fe.get('good'), fe.get('bad'), fe.get('none'), lamp_gap(w)))\n")
io.open(p, 'w', encoding='utf-8', newline='').write(t.replace('\n', nl))
print('edited', p)
