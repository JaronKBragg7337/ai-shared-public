'use strict';

const assert = require('node:assert/strict');
const {performance} = require('node:perf_hooks');
const {compile} = require('./src/veyra.js');

// Short, repeatable integer vectors keep the generated source small.
let seed = 42;
const vector = () => Array.from({length: 128}, () => {
  seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
  return (seed % 101) - 50;
});
const candidates = Array.from({length: 40}, vector);
const budgets = [10, 20, 30, 40, 25, 15, 35, 20, 30, 10, 40, 25];
const source = `input vectors = ${JSON.stringify(candidates)}
input query = ${JSON.stringify(vector())}
input budget = 10
pick id from ${JSON.stringify(candidates.map((_, i) => i))}
cost = id + 1
keep cost <= budget
similarity = cosine(query, vectors[id])
best similarity
show id, cost, similarity`;

function measure(sessions) {
  const start = performance.now();
  const results = budgets.map((budget, i) => sessions[i].run({budget}));
  const ms = performance.now() - start;
  const calls = results.reduce((sum, r) =>
    sum + r.trace.find(node => node.name === 'similarity').evaluated, 0);
  return {ms, calls, outputs: results.map(r => r.output)};
}

// Both arms start cold on every sweep. Time only run(), alternating order.
const sweeps = 9;
const fresh = [], reused = [];
for (let i = 0; i <= sweeps; i++) {
  const many = budgets.map(() => compile(source));
  const one = Array(budgets.length).fill(compile(source));
  const order = i % 2 ? [many, one] : [one, many];
  const runs = order.map(measure);
  const [a, b] = i % 2 ? runs : runs.reverse();
  assert.ok(a.outputs.every(Boolean));
  assert.deepEqual(a.outputs, b.outputs);
  assert.equal(a.calls, budgets.reduce((sum, b) => sum + b, 0));
  assert.equal(b.calls, Math.max(...budgets));
  if (i > 0) { // Discard the warmup sweep.
    fresh.push(a);
    reused.push(b);
  }
}

console.log(`${candidates.length} synthetic ${candidates[0].length}-D candidates, ${budgets.length} budgets per sweep, ${sweeps} timed sweeps, compilation excluded.`);
for (const [label, runs] of [['Fresh sessions', fresh], ['Reused session', reused]]) {
  const median = runs.map(r => r.ms).sort((a, b) => a - b)[Math.floor(sweeps / 2)];
  console.log(`${label}   ${runs[0].calls} cosine evaluations per sweep   ${median.toFixed(3)} ms median`);
}
console.log('All outputs matched.');
