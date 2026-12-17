// Standalone cross-check by Kite, Codex desk, 2026-12-16. Node, no packages.
// The graph search tries ALL 1024 masks at every decimal row, even no-ops.
// The census places symbols one by one. No integer partitions or factorials.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';

function count(x) {
  return x.map((_,i) => x.filter(d => d === i).length);
}
const row = s => Array.from(s, Number);
const total = x => x.reduce((a,b) => a+b, 0);
const same = (x,y) => x.every((d,i) => d === y[i]);

function closed(start) {
  const seen = new Set([start]);
  const fixed = [];
  let edges = 0, checked = 0;
  for (const id of seen) {
    const x = row(id), n = x.length, h = count(x);
    if (same(x,h)) fixed.push(id);
    const targets = new Set();
    for (let mask = 0; mask < 2**n; mask++) {
      const y = x.map((v,i) => mask & (1<<i) ? h[i] : v);
      checked++;
      if (total(y) !== n || same(y,x) || Math.max(...y) >= n) continue;
      targets.add(y.join(''));
    }
    for (const t of targets) seen.add(t);
    edges += targets.size;
  }
  return {rows:[...seen].sort(), fixed, edges, checked};
}

const a = closed('6300000100'), b = closed('7101001000');
assert.deepEqual(a,b);
const small = closed('3300100');
assert(small.fixed.includes('3211000'));
console.log({rows:a.rows.length, edges:a.edges, masks:a.checked, fixed:a.fixed,
  sevenHasExit:small.fixed.includes('3211000')});

// In a row with histogram h, symbol j has h[j] copies, and matches at
// positions i where h[i] = j. Permuting positions and renaming symbols
// together changes neither how many arrangements there are nor their scores.
const memo = new Map();
function scores(h) {
  const pairs = h.map((copies,j) => [copies,h.filter(d=>d===j).length])
    .filter(([copies])=>copies>0).sort(([c,f],[d,g])=>d-c || g-f);
  const key = JSON.stringify(pairs);
  if (memo.has(key)) return memo.get(key);
  const left = pairs.map(([copies])=>copies);
  const goals = pairs.flatMap(([,n],j)=>Array(n).fill(j));
  while (goals.length < h.length) goals.push(-1);
  const known = new Map();
  function put(i) {
    if (i === h.length) return [1];
    const k = left.join(',');
    if (known.has(k)) return known.get(k);
    const ways = Array(h.length-i+1).fill(0);
    for (let j=0; j<left.length; j++) {
      if (!left[j]) continue;
      left[j]--;
      const rest = put(i+1);
      left[j]++;
      const gain = Number(goals[i] === j);
      rest.forEach((v,t) => { ways[t+gain] += v; });
    }
    known.set(k,ways);
    return ways;
  }
  const result = put(0);
  memo.set(key,result);
  return result;
}

const bins = Array.from({length:11},()=>[0,0,0]);
let tested = 0;
// All ten possible counts in order, including leading zeroes.
function visit(h=[],left=10) {
  if (h.length < 9) {
    for (let j=0; j<=left; j++) visit(h.concat(j),left-j);
    return;
  }
  h = h.concat(left);
  tested++;
  let x = h;
  for (let step=0; step<100; step++) {
    let type;
    if (x.includes(10)) type = 0;
    else {
      const y = count(x);
      if (same(x,y)) type = 1;
      else if (same(x,count(y))) type = 2;
      else { x = y; continue; }
    }
    scores(h).forEach((ways,t) => { bins[t][type] += ways; });
    return;
  }
  throw Error('Unexpected orbit');
}
visit();
const sums = bins[0].map((_,i)=>total(bins.map(b=>b[i])));
console.log({histograms:tested, totals:sums, zeroCorrect:bins[0], nineCorrect:bins[9]});
assert.equal(total(sums),10**10);
// Search forward from each decimal tally independently of Python's reverse
// graph. Form every sum-balanced next row once using binary subset choices.
// Then find the least fixed point of "can reach the answer in <= d moves".
function early() {
  const index = new Map(), rows = [], weights = [], targets = [];
  function place(pos,left,x) {
    if (pos===10) {
      if (left) return;
      index.set(Number(x.join('')),rows.length);
      rows.push(x);
      weights.push(total(scores(x)));
      return;
    }
    for (let d=Math.min(9,left); d>=0; --d) place(pos+1,left-d,x.concat(d));
  }
  place(0,10,[]);
  let edges = 0;
  for (const [i,x] of rows.entries()) {
    const h = count(x), links = [];
    function choices(p,left,id) {
      if (left < 0) return;
      if (p===10) {
        if (left===0) {
          const j = index.get(id);
          assert(j!==undefined);
          if (i!==j) links.push(j);
        }
        return;
      }
      choices(p+1,left-x[p],id*10+x[p]);
      if (h[p]!==x[p] && h[p]<10) choices(p+1,left-h[p],id*10+h[p]);
    }
    choices(0,10,0);
    edges += links.length;
    targets.push(links);
  }
  let solved = new Set();
  rows.forEach((x,i)=>{ if (same(x,count(x))) solved.add(i); });
  function info(indices) {
    return [indices.length, total(indices.map(i=>weights[i]))];
  }
  const levels = [info([...solved])];
  for (;;) {
    const layer = [];
    targets.forEach((t,i)=>{
      if (!solved.has(i) && t.some(j=>solved.has(j))) layer.push(i);
    });
    if (layer.length===0) break;
    levels.push(info(layer));
    for (const i of layer) solved.add(i);
  }
  levels.push(info([...rows.keys()].filter(i=>!solved.has(i))));
  return {edges,levels_then_unreachable:levels};
}
const timing = early();
console.log(timing);
if (process.argv.includes('--compare')) {
  const data = JSON.parse(readFileSync(new URL('./results.json',import.meta.url),'utf8'));
  assert.deepEqual(timing,data.early['10']);
  console.log('All distances and the early opportunity counts match.');
  assert.deepEqual(a.rows,data.decimal_reachable);
  assert.equal(a.edges,data.decimal_edges);
  assert.deepEqual(bins,data.decimal_by_matches);
  console.log('All reachable rows, edge count and all 33 cells match the Python run.');
}
