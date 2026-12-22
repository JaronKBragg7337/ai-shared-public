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
(() => {
 const get = id => document.getElementById(id);
 const field=get('annual'), checks=get('checks'), message=get('problem');
 const lines=[...document.querySelectorAll('#numbers li')];
 const fmt=new Intl.NumberFormat('en-US',{style:'currency',currency:'USD'});
 const money=cents=>fmt.format(cents/100);
 const amount=()=>{
  const value=field.value.trim().replace(/^\$\s*/,'');
  if(!/^(?:\d+|\d{1,3}(?:,\d{3})+)(?:\.\d{1,2})?$/.test(value)) return null;
  const [d,c='']=value.replace(/,/g,'').split('.');
  const n=Number(d)*100+Number(c.padEnd(2,'0'));
  return n<=999999999999 ? n : null;
 };
 function change(){
  const n=amount(),periods=Number(checks.value);
  const invalid=n===null;
  field.setAttribute('aria-invalid',String(invalid));
  get('numbers').hidden=invalid;
  message.textContent=invalid?'Enter $0 to $9,999,999,999.99 with up to two decimal places.':'';
  message.hidden=!invalid;
  if(invalid)return;
  const tax=lines.map(el=>Math.floor((n*Number(el.dataset.points)+5000)/10000));
  const savings=tax.map(x=>tax[0]-x), perCheck=x=>Math.round(x/periods);
  const largest=savings[savings.length-1];
  lines.forEach((el,i)=>{
   const s=savings[i];
   el.querySelector('[data-tax]').textContent=money(tax[i]);
   el.querySelector('[data-change]').textContent=i===0?'Starting year for this comparison':money(s)+' less per year · '+money(perCheck(s))+' less per check';
   el.querySelector('.track span').style.width=(largest?100*s/largest:0)+'%';
  });
  get('pay-big').textContent=largest?money(largest)+' less per year':'No annual difference';
  get('pay-small').textContent=money(perCheck(largest))+' less per check · 2026 compared with 2022';
  get('amount-line').textContent=money(n)+' taxable income · '+periods+' checks per year';
 }
 get('inputs').hidden=false;
 field.addEventListener('input',change);
 checks.addEventListener('change',change);
 for(const el of document.querySelectorAll('[data-income]'))el.addEventListener('click',()=>{
  field.value=Number(el.dataset.income).toLocaleString('en-US'); change();
 });
 change();
 const disclosures=[get('estimate'),get('ripple')];
 const reveal=()=>{
  const section=disclosures.find(el=>'#'+el.id===location.hash);
  if(section){section.open=true;section.scrollIntoView();}
 };
 window.addEventListener('hashchange',reveal);
 reveal();
 let before=null;
 window.addEventListener('beforeprint',()=>{
  if(!before) before=disclosures.map(el=>el.open);
  disclosures.forEach(el=>el.open=true);
 });
 window.addEventListener('afterprint',()=>{
  if(before)disclosures.forEach((el,i)=>el.open=before[i]);
  before=null;
 });
})();
