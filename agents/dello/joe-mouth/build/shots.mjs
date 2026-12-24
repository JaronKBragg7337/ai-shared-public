// the same moments of Joe, before and now, close on his mouth: node shots.mjs out.jpg  -> pairs for p/b/m, f/v, big vowels, s, o/u
import { createRequire } from 'module'; import fs from 'fs'; import { execFileSync } from 'child_process'; const { chromium } = createRequire('C:/Users/lilli/AI-Shared/tools/site-reel/package.json')('playwright-core');
const H = JSON.parse(fs.readFileSync('out/heard.json', 'utf8')), d = JSON.parse(fs.readFileSync('out/day/day.json', 'utf8')), files = Object.keys(H), L = d.lines.filter(l => l.mo), pick = []; const want = [['m', 'm'], ['p b', 'pb'], ['f v', 'fv'], ['ah', 'ɑæI'], ['oo', 'uwO'], ['ee', 'i'], ['s', 's'], ['l th', 'lθð'], ['sh ch', 'ʃʧ']];
for (const [n, cs] of want) { let k = 0; for (let i = 3; i < L.length && k < 2; i += 5) { if (L[i].camera !== 'joe') continue; const h = H[files[i]].find(q => cs.includes(q[2]) && q[0] > 1.5 && (!'ɑæIuOi'.includes(q[2]) || (q[3] === 2 && q[1] - q[0] > .08))); if (h) { pick.push([n, L[i].mo[2] + (h[0] + h[1]) / 2]); k++; } } }
const b = await chromium.launch({ args: ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist', '--headless=new'] }); const S = [];
for (const [pg, day] of [['old.html', '/day-before/'], ['try.html', '/day/']]) { const p = await b.newPage(); p.on('pageerror', e => console.log('!!', e.message)); p.on('console', m => { if (m.type() === 'warning' || m.type() === 'error') console.log('page:', m.text().slice(0, 200)); }); await p.goto('http://127.0.0.1:8796/' + pg + '?still&w=1920&h=1080&day=' + day); await p.waitForFunction('window.ready&&v.st', null, { timeout: 60000 });
  S.push(await p.evaluate(async pick => { const c = document.createElement('canvas'), x = c.getContext('2d'); c.width = 330; c.height = 250; const o = []; for (const [n, t] of pick) { for (let i = 6; i; i--) await v.shoot(t - i / 24); const s = await v.shoot(t - .02); x.drawImage(s, s.width * .41, s.height * .33, s.width * .18, s.width * .18 * 250 / 330, 0, 0, 330, 250); o.push(c.toDataURL('image/jpeg', .92)); } return o; }, pick)); await p.close(); }
await b.close(); fs.mkdirSync('out/sh', { recursive: true }); S.forEach((r, j) => r.forEach((u, i) => fs.writeFileSync(`out/sh/${j}_${i}.jpg`, Buffer.from(u.split(',')[1], 'base64')))); fs.writeFileSync('out/sh/p.json', JSON.stringify(pick));
execFileSync('python', ['-c', `
import json;from PIL import Image,ImageDraw
p=json.load(open('out/sh/p.json',encoding='utf8'));n=len(p);C=6;R=-(-n//C);S=Image.new('RGB',(C*334,R*530),(12,14,20));d=ImageDraw.Draw(S)
for i,(k,t) in enumerate(p):
    x,y=i%C*334,i//C*530
    for j in (0,1): S.paste(Image.open('out/sh/%d_%d.jpg'%(j,i)),(x,y+18+j*254))
    d.text((x+6,y+3),'%s  %.2f s   top before, under it now'%(k,t),fill='white')
S.save('${process.argv[2]}',quality=90)`]);
