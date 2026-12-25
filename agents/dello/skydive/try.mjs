import { plain, parts } from './say.mjs'; let bad = 0; const is = (n, a, b) => { const ok = JSON.stringify(a) === JSON.stringify(b); if (!ok) bad++; console.log(ok ? 'ok   ' : 'WRONG', n, ok ? '' : JSON.stringify(a)); };
is('marks', plain('**Done.** I opened `Notepad` — see [the page](https://a.com/x) 😊'), 'Done. I opened Notepad, see the page');
is('address', plain('Go to https://www.heartbeatobservatory.com/mall/ now.'), 'Go to heartbeatobservatory dot com now.');
is('list', plain('Two things:\n- one\n- two'), 'Two things: one. two');
is('code', plain('Run this:\n```\nrm x\n```\nok'), 'Run this: There is some code on the screen. ok');
is('quotes, dollars, percent', plain(`It's "$5" or 20%, a*b*c`), `It's "$5" or 20%, a*b*c`);
const long = 'Version 2.1 costs $3.50 today. '.repeat(40).trim(), p = parts(long); is('nothing lost', p.join(' '), long); is('short pieces', p.every(x => x.length <= 140), true); is('one endless word', parts('a'.repeat(700)).join('').length, 700); is('empty', parts(plain('😊')), []); is('no full stop', parts('hello there'), ['hello there']);
console.log(bad ? bad + ' wrong' : 'all right');
