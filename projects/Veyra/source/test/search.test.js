'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const {compile} = require('../src/veyra.js');

const program = `input options = [1, 2, 3]
input budget = 9
input extended = false
pick size from options
pick count from [1, 2, 3]
pick bonus from extras
extras = if(extended, [0, 1, 2], [0, 1])
cost = size * count
score = count + bonus
keep size > 0
keep cost <= budget
keep bonus < size
best score, -cost
show size, count, bonus, cost, score`;

// Independent enumeration, without pruning, caching or interpreter helpers.
function bruteForce({options, budget, extended}) {
  const rows = [];
  for (const size of options) {
    for (const count of [1, 2, 3]) {
      for (const bonus of extended ? [0, 1, 2] : [0, 1]) {
        const cost = size * count;
        const failedLine = size <= 0 ? 10 : cost > budget ? 11 : bonus >= size ? 12 : null;
        const score = failedLine ? null : [count + bonus, -cost];
        rows.push({index: rows.length, choices: {size, count, bonus}, score, failedLine});
      }
    }
  }
  const valid = rows.filter(row => !row.failedLine);
  valid.sort((a, b) => b.score[0] - a.score[0] || b.score[1] - a.score[1]);
  const winner = valid[0];
  const output = winner ? {...winner.choices, cost: -winner.score[1], score: winner.score[0]} : null;
  return {rows, output, winner, feasible: valid.length};
}

test('incremental searches agree with exhaustive enumeration across changing domains', () => {
  const session = compile(program);
  for (const options of [[1, 2, 3], [2, 1, 2], [-1, 4, 0, 2], [0], [3, 2, 1]]) {
    for (const extended of [false, true, false]) {
      for (const budget of [0, 2, 9, 4, 1]) {
        const inputs = {budget, options, extended};
        const actual = session.run(inputs, {sample: 100});
        const {rows, output, winner, feasible} = bruteForce(inputs);
        assert.deepEqual(actual.rows, rows);
        assert.deepEqual(actual.output, output);
        assert.equal(actual.ok, !!winner);
        assert.equal(actual.index, winner?.index ?? null);
        assert.deepEqual(actual.score, winner?.score ?? null);
        assert.deepEqual(actual.choices, winner?.choices ?? null);
        assert.equal(actual.stats.feasible, feasible);
        assert.equal(actual.stats.total, rows.length);
        assert.equal(actual.stats.rejected, rows.length - feasible);
        assert.deepEqual(actual.rules.map(r => r.rejected),
          [10, 11, 12].map(line => rows.filter(row => row.failedLine === line).length));
      }
    }
  }
});

test('a changed limit reuses upstream calculations and omitted inputs revert to defaults', () => {
  const session = compile(program);
  const initial = session.run();
  assert.equal(session.run({options: [1, 2, 3]}).stats.evaluated, 0);
  const warm = session.run({budget: 3});
  const cold = compile(program).run({budget: 3});
  assert.deepEqual(warm.output, cold.output);
  assert.ok(warm.stats.evaluated < cold.stats.evaluated);
  const cost = warm.trace.find(node => node.name === 'cost');
  assert.equal(cost.evaluated, 0);
  assert.ok(cost.reused > 0);
  assert.deepEqual(session.run().output, initial.output);
});

test('changing caller-owned data and recovering after a runtime error', () => {
  const session = compile('input bag = [1]\npick x from bag\nbest 1 / x\nshow x');
  const bag = [4, 2];
  assert.deepEqual(session.run({bag}).output, {x: 2});
  bag[1] = 0;
  assert.throws(() => session.run({bag}), /zero/);
  bag[1] = 7;
  assert.deepEqual(session.run({bag}).output, {x: 4});
  assert.deepEqual(session.run().output, {x: 1});
});

test('keep guards short-circuit invalid work and a missing best takes the first valid choice', () => {
  const session = compile('pick x from [0, 3, 1]\nkeep x != 0\nkeep 1 / x > 0\nshow x');
  const result = session.run();
  assert.deepEqual(result.output, {x: 3});
  assert.deepEqual(result.rules.map(r => r.rejected), [1, 0]);
  assert.equal(result.stats.feasible, 2);
});
