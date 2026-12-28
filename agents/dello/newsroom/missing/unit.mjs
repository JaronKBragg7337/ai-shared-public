// the label's logic on every kind of day: node missing/unit.mjs
import fs from 'fs'; const D = 'C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/wt-news/news/';
fs.copyFileSync(D + 'missing.js', new URL('./_m.mjs', import.meta.url)); const M = await import('./_m.mjs');
const tree = new Set(fs.readFileSync('C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/watchtree.txt', 'utf8').split(/\r?\n/)); let bad = 0;
const eq = (n, a, b) => { const ok = JSON.stringify(a) === JSON.stringify(b); if (!ok) bad++; console.log(ok ? 'ok  ' : 'FAIL', n, ok ? '' : JSON.stringify(a) + ' wanted ' + JSON.stringify(b)); };
const ep = d => JSON.parse(fs.readFileSync(D + `episodes/${d}.json`)), ids = async (e, n, x) => (await M.whoIsMissing(e, n, x)).map(m => m.id + ':' + m.how), real = d => async k => tree.has(`${k}/${d}.md`), si = d => ({ date: d, level: 'standin' });
eq('today', await ids(ep('2026-12-27'), si('2026-12-27'), real('2026-12-27')), ['grok:missing', 'kimi:standin']);
const no = ep('2026-12-27'); delete no.missing_desks; eq('today if the writer forgot', await ids(no, si('2026-12-27'), real('2026-12-27')), ['grok:missing', 'kimi:standin']);
eq('writer forgot + GitHub unreachable', await ids(no, si('2026-12-27'), async () => null), ['grok:unlisted', 'kimi:standin']);
eq('12/21: Grok and the MSI filed but were not listed', await ids(ep('2026-12-21'), si('2026-12-21'), real('2026-12-21')), ['kimi:standin']);
eq('12/16: same for the MSI and Perplexity', await ids(ep('2026-12-16'), si('2026-12-16'), real('2026-12-16')), ['kimi:standin']);
eq('12/1: everyone there', await ids(ep('2026-12-01'), { date: '2026-12-01', level: 'none' }, real('2026-12-01')), []);
eq('11/17: Kimi filed nothing, no note that day', await ids(ep('2026-11-17'), null, real('2026-11-17')), ['kimi:missing']);
eq('empty list = all filed', await ids({ ...no, missing_desks: [] }, { date: '2026-12-27', level: 'none' }, async () => false), []);
eq('the 3:45 check beats a writer who says all filed', await ids({ ...no, missing_desks: [] }, { date: '2026-12-27', level: 'none', desks: { grok: 'missing', codex: 'ok' } }, async () => false), ['grok:missing']);
eq('Kimi out, no stand-in', await ids({ ...no, missing_desks: ['kimi'] }, { date: '2026-12-27', level: 'out' }, async () => true), ['kimi:out']);
eq('a note from another day is ignored', await ids({ ...no, missing_desks: [] }, { date: '2026-12-26', level: 'out', desks: { grok: 'missing' } }, async () => true), []);
eq('odd names in the list', await ids({ ...no, missing_desks: ['Grok ', 'someone', 'MSI'] }, null, async () => true), ['grok:missing', 'msi:missing']);
eq('old show with no sources', await ids({ date: '2026-09-24' }, null, async () => false), []);
let wrong = []; for (const f of fs.readdirSync(D + 'episodes')) { const d = f.slice(0, 10); if (!/^2026-1[12]/.test(d) || d < '2026-11-13') continue; const got = await ids(ep(d), null, real(d)); const want = ['claude', 'codex', 'deepseek', 'kimi', 'grok', 'msi', 'perplexity'].filter(k => !tree.has(`${k}/${d}.md`)).map(k => k + ':missing'); if (JSON.stringify(got) !== JSON.stringify(want)) wrong.push([d, got, want]); }
eq('45 real days agree with the files on record', wrong, []);
const m = await M.whoIsMissing(ep('2026-12-27'), si('2026-12-27'), real('2026-12-27')); console.log(M.list(m.map(x => x.name)) + '\n' + m.map(M.why).join(' ') + '\n', M.madeFrom(m), M.madeFrom([]).here);
console.log(bad ? bad + ' FAILED' : 'all good'); process.exit(bad ? 1 : 0);
