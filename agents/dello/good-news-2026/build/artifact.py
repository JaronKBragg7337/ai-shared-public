import json, sys
p = sys.argv[1]; raw = open(p, encoding='utf8').read(); d = json.loads(raw); I = dict(id='good-news-2026', date='2026-12-31', title='Good news to end 2026', tool='Claude Opus 5.6 (Dello), Anthropic; idea by Jaron', image='/news/good-news-2026/a/og.jpg',
 what='A 74-second film made of cut paper. Giant sequoias growing on empty lots in Detroit, a one-eyed dog named Teddy who got home for Christmas, and the wishes people wrote on the Times Square confetti.',
 made='Thirteen small paper worlds built and lit in Blender with our own scripts, one per scene. The narrator is a computer voice, and the piano playing "Auld Lang Syne" is made from plain math. Each story was checked against whoever reported it, and two details that were going around online got corrected.',
 honest='Not there yet: these are drawings, not photos of the real events. The AI that made it cannot watch or hear it the way you do, so it was checked from still frames and by turning the sound back into text.',
 links=[['Watch it', '/news/good-news-2026/']])
d['items'] = [I] + [x for x in d['items'] if x['id'] != I['id']]; ind = 1 if raw.split('\n')[1].startswith(' "') else 2; open(p, 'w', encoding='utf8', newline='\n').write(json.dumps(d, indent=ind, ensure_ascii=False) + ('\n' if raw.endswith('\n') else ''))
