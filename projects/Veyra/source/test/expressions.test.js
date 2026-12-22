'use strict';

const { test } = require('node:test');
const assert = require('node:assert/strict');
const { parse, VeyraError } = require('../src/parser.js');
const { evaluate, builtins, equal, validate, cost } = require('../src/expressions.js');

const expr = source => parse('x = ' + source)[0].expr;
const run = (source, lookup) => evaluate(expr(source), lookup);
const near = (a, b) => assert.ok(Math.abs(a - b) < 1e-12, `${a} should be close to ${b}`);

function rejects(source, message) {
  assert.throws(() => run(source), error => {
    assert.ok(error instanceof VeyraError, error);
    assert.equal(error.code, 'runtime');
    assert.equal(error.line, 1);
    assert.ok(error.col >= 5);
    assert.match(error.message, message);
    return true;
  });
}

test('strict arithmetic, string operations and boolean comparisons', () => {
  assert.equal(run('(+5 + 2 * -3) / 2'), -0.5);
  assert.equal(run('10 % 3 - 1'), 0);
  assert.equal(run('"red" + "wood"'), 'redwood');
  assert.equal(run('not 3 <= 2 and 5 >= 4 and "b" > "a" and "a" < "z"'), true);
  assert.equal(run('1 != "1"'), true);
  for (const code of ['1 + "1"', 'false < true', '"2" - "1"', '+"2"', 'true * 2']) {
    rejects(code, /number/);
  }
  for (const code of ['not 1', 'if(1,2,3)', 'true and 1', 'false or 0']) {
    rejects(code, /true or false/);
  }
  rejects('1e300 * 1e20', /finite/);
  rejects('1 / 0', /zero/);
  rejects('1 % 0', /zero/);
});

test('if, and, or read only the chosen path', () => {
  const reads = [];
  const lookup = name => { reads.push(name); return true; };
  assert.equal(run('if(flag, 4, missing)', lookup), 4);
  assert.equal(run('if(false, 1 / 0, 8)'), 8);
  assert.equal(run('false and missing', lookup), false);
  assert.equal(run('true or missing', lookup), true);
  assert.deepEqual(reads, ['flag']);
});

test('record fields, list indexes and structural equality', () => {
  assert.equal(run('[{fee: 9}, {fee: 2}][1]["fee"]'), 2);
  assert.equal(run('r.fee', name => ({fee: name})), 'r');
  assert.equal(run('{a: 1, x: [false, 2]} == {x: [false, 2], a: 1}'), true);
  assert.equal(run('[1, false] == [1, true]'), false);
  assert.equal(equal({}, []), false);
  assert.equal(equal({ x: 1 }, { y: 1 }), false);
  assert.equal(run('{__proto__: 4, constructor: 2}.__proto__'), 4);
  rejects('{}.constructor', /no field/);
  rejects('{}.toString', /no field/);
  rejects('{}.missing', /no field/);
  rejects('[1].length', /integer/);
  rejects('[1][-1]', /bounds/);
  rejects('[1][1]', /bounds/);
  rejects('[1][0.5]', /integer/);
  rejects('"abc"[0]', /index/);
});

test('scalar builtins, reductions, and Unicode code points', () => {
  assert.deepEqual(run('[min(5,2), max([4,5]), min(-4), max(-1,0,2)]'), [2, 5, -4, 2]);
  assert.deepEqual(run('[abs(-1), floor(-1.2), ceil(1.2), round(-1.5), sqrt(9)]'), [1, -2, 2, -1, 3]);
  assert.deepEqual(run('[len("A🤔"), len([{},[]]), sum([]), sum([2,5]), mean([0,3])]'), [2, 2, 0, 7, 1.5]);
  assert.equal(run('mean([1e308, 1e308])'), 1e308);
  rejects('sqrt(-1)', /nonnegative/);
  rejects('len(12)', /list or string/);
  for (const name of ['mean', 'min', 'max', 'softmax', 'argmax']) rejects(name + '([])', /nonempty/);
  for (const name of builtins) rejects(name + '()', /expects|nonempty/);
  rejects('abs(2, 3)', /expects 1 argument/);
  rejects('constructor()', /Unknown function/);
});

test('vector operations are stable across different magnitudes and reject invalid shapes', () => {
  assert.equal(run('dot([1,2,3],[4,5,6])'), 32);
  assert.equal(run('dot([],[])'), 0);
  assert.equal(run('argmax([1,4,2,4])'), 1);
  assert.equal(run('cosine([2, 2], [-1, -1])'), -1);
  near(run('cosine([1e300, 1e300], [1e-300, 0])'), Math.SQRT1_2);
  const probabilities = run('softmax([1000,1001,1000])');
  near(probabilities[1], Math.E / (Math.E + 2));
  near(probabilities.reduce((a,b) => a + b), 1);
  assert.deepEqual(run('softmax([-1e308,1e308])'), [0, 1]);
  assert.deepEqual(run('[sigmoid(-1000), sigmoid(0), sigmoid(1000)]'), [0, 0.5, 1]);
  near(run('sigmoid(-1)'), 1 / (Math.E + 1));
  rejects('dot([1], [1,2])', /equal length/);
  rejects('cosine([1], [0])', /zero vector/);
  rejects('sum([1,"2"])', /numbers/);
  rejects('dot([1e308],[1e308])', /finite/);
});

test('value validation rejects unsupported data, oversize values and cycles', () => {
  const loc = { line: 2, col: 3 };
  for (const value of [NaN, Infinity, undefined, null, [null], new Date(), Array(2), { x: () => 1 }]) {
    assert.throws(() => validate(value, loc, 'input'), { name: 'VeyraError', code: 'input', ...loc });
  }
  const loop = [];
  loop.push(loop);
  assert.throws(() => validate(loop, loc), /nested/);
  assert.throws(() => validate(Array(16385).fill(0), loc), /16,384/);
  assert.throws(() => run('s + s', () => 'a'.repeat(33000)), /65,536/);
  const pair = expr('[prev, prev]');
  let value = 1;
  assert.throws(() => {
    for (let i = 0; i < 20; i++) value = evaluate(pair, () => value);
  }, /1 MiB/);
  let nested = 0;
  for (let i = 0; i < 64; i++) nested = run('[x]', () => nested);
  assert.throws(() => run('[x]', () => nested), /nested/);
});

test('cost accounts for repeated entries and never caches mutable children', () => {
  const loc = {line: 1, col: 1};
  const list = run('[1, 2]');
  assert.equal(Object.isFrozen(list), true);
  assert.equal(cost([list, list], loc), 40 + 2 * cost(list, loc));
  const child = [1];
  const parent = Object.freeze({ child });
  const before = cost(parent, loc);
  child.push(2);
  assert.ok(cost(parent, loc) > before);
});
