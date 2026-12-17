// Independent finite audit for the first 8-, 9- and 10-step rows.
// No backward recursion from the Python program. Enumerate ALL multiplicity
// patterns at step three, even those no word realizes. Compute a lower bound
// on the length of a row required by each pattern, then simulate forward.
// For n >= 35 the special first entry stays distinct, so n=1168 can stand
// in for every tested n with the same profile. See THRESHOLDS.md.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
const data=JSON.parse(readFileSync(new URL('./thresholds.json',import.meta.url),'utf8'));
const LIMIT=1168;
let trials=0, branches=0;
const best=new Map();
function forward(p){
  // Step 3 has the values n-sum(p) and the entries in p. Start measuring
  // with the actual (sparse, indexed) fourth row, not a sorted row.
  const step=values=>{
    const a=new Map([[0,LIMIT-values.length]]);
    for (const v of values) a.set(v,(a.get(v)||0)+1);
    return a;
  };
  let x=step([LIMIT-p.reduce((a,b)=>a+b,0),...p]);
  const seen=new Map();
  for(let t=4;t<50;t++){
    const id=[...x].sort(([a],[b])=>a-b).map(pair=>pair.join('=')).join('/');
    if(seen.has(id))return seen.get(id);
    seen.set(id,t);
    x=step([...x.values()]);
  }
  throw Error('No repeat');
}
function costLower(groups){
  // Which group contains the count of empty bins at step 2? Try each.
  // To get a lower bound, label the largest remaining group 1, the next
  // largest 2 and so on. Then assign the biggest counts to the first bins.
  let answer=Infinity;
  for(let drop=0;drop<groups.length;drop++){
    if(drop && groups[drop]===groups[drop-1])continue;
    branches++;
    const a=groups.slice();
    a[drop]--;
    a.sort((s,t)=>t-s);
    let label=1, bill=0;
    for(let g=a.length;g>0;g--){
      for(let copies=0;copies<a[g-1];copies++){
        bill+=label*g;
        label++;
      }
    }
    answer=Math.min(answer,bill);
  }
  return answer;
}
function check(p){
  trials++;
  const price=costLower(p);
  if(price>LIMIT)return;
  const t=forward(p);
  for(let goal=8;goal<=t;goal++){
    if(!best.has(goal) || best.get(goal).min>price)best.set(goal,{min:price,pattern:[...p]});
  }
}
function visit(sum,cap,p){
  if(!sum){ check(p);return;}
  for(let v=Math.min(sum,cap);v>=1;v--){
    p.push(v);
    visit(sum-v,v,p);
    p.pop();
  }
}
for(let k=2;k*(k-1)/2<=LIMIT;k++)visit(k,k,[]);
console.log({trials,branches,best:[...best].map(([goal,d])=>[goal,d.min])});
for(const [t,n] of data.thresholds)if(n<=LIMIT)assert.equal(best.get(t).min,n);
assert.equal(best.has(11),false);
// Direct forward simulation on literal, unsorted witnesses.
for(const [t,d] of Object.entries(data.examples)){
  const a=[];
  d.run_lengths.forEach((v,i)=>{for(let j=0;j<v;j++)a.push(i)});
  assert.equal(a.length,d.n);
  const seen=new Map();
  let x=a;
  for(let k=0;k<=Number(t)+2;k++){
    const id=x.join(',');
    if(seen.has(id)){
      assert.equal(seen.get(id),Number(t));
      assert.equal(k,Number(t)+2);
      break;
    }
    const y=Array(d.n).fill(0);
    x.forEach(digit=>y[digit]++);
    seen.set(id,k);
    x=y;
  }
  assert.equal(seen.size,Number(t)+2);
  console.log('Literal check', d.n,Number(t),'steps, period two');
}
