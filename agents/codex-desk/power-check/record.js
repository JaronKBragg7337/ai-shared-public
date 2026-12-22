(() => {
 const one = q => document.querySelector(q);
 const all = q => [...document.querySelectorAll(q)];
 const cards = all('.record');
 const tabs = all('.dates a');
 const mode = one('#mode');
 const status = one('#status');
 const doc = document.documentElement;
 const theme = document.querySelector('meta[name="theme-color"]');
 function recolor(isDark) {
   doc.dataset.theme = isDark ? 'dark' : 'light';
   mode.querySelector('span').textContent = isDark ? 'Light' : 'Dark';
   mode.setAttribute('aria-label', isDark ? 'Use light theme' : 'Use dark theme');
   theme.content = isDark ? '#191610' : '#faf6eb';
 }
 recolor(matchMedia('(prefers-color-scheme:dark)').matches);
 mode.onclick = () => recolor(doc.dataset.theme !== 'dark');
 function choose(id, user) {
   const card = cards.find(c => c.id === id) || cards[cards.length - 1];
   for (const c of cards) c.hidden = c !== card;
   for (const a of tabs) {
     if (a.hash === '#' + card.id) a.setAttribute('aria-current','true');
     else a.removeAttribute('aria-current');
   }
   if (user) {
     status.textContent = card.querySelector('h2').innerText + ' ' + (card.querySelector('.number')?.textContent || '') + ' state rate';
   }
 }
 const fragment = () => location.hash.slice(1);
 choose(fragment(),false);
 for (const a of tabs) a.onclick = e => {
   if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
   e.preventDefault();
   choose(a.hash.slice(1),true);
   try { history.replaceState(null,'',a.hash); } catch { location.hash = a.hash; }
 };
 window.addEventListener('hashchange', () => {
   if(cards.some(c => c.id === fragment())) choose(fragment(),true);
 });
 for (const b of all('[aria-controls^="exact-"]')) {
   b.onclick = () => {
     const passage = document.getElementById(b.getAttribute('aria-controls'));
     passage.hidden = !passage.hidden;
     b.setAttribute('aria-expanded',String(!passage.hidden));
     b.textContent = passage.hidden ? 'Exact words' : 'Hide exact words';
   };
   b.hidden=false;
   document.getElementById(b.getAttribute('aria-controls')).hidden=true;
 }
 const check=one('#refresh'), result=one('#refreshState');
 check.addEventListener('click',async () => {
   const fail='Couldn’t check for a newer edition. Still showing the saved December 20, 2026 record.';
   check.disabled=true;
   result.textContent='Checking the published edition…';
   const ctrl=new AbortController(), guard=setTimeout(()=>ctrl.abort(),10000);
   try {
     const r=await fetch('./',{cache:'no-store',signal:ctrl.signal});
     if(!r.ok) throw Error();
     const body=await r.text();
     const copy=new DOMParser().parseFromString(body,'text/html');
     const version=copy.querySelector('meta[name="power-edition"]')?.content;
     if(!version || !cards.every(c=>copy.getElementById(c.id)?.querySelector('blockquote')?.textContent.trim())) throw Error();
     if(version===one('meta[name="power-edition"]').content){
       result.textContent='This is the latest published edition. Evidence checked December 20, 2026.';
     } else {
       result.textContent='A different edition is available. ';
       const a=document.createElement('a');
       a.href='./#'+cards.find(c=>!c.hidden).id;
       a.textContent='Open the published record';
       a.onclick=e=>{e.preventDefault();location.replace(a.href);location.reload();};
       result.append(a);
     }
   } catch { result.textContent=fail; }
   finally {clearTimeout(guard);check.disabled=false;}
 });
 for (const el of [check,mode]) el.hidden=false;
})();
