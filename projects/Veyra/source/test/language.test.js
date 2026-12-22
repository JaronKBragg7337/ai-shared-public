'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const {readFileSync} = require('node:fs');
const {join} = require('node:path');
const {compile,VeyraError} = require('..');
const example = name => readFileSync(join(__dirname, '../examples/' + name + '.vey'),'utf8');

test('router decisions, measured reuse and the reason a choice failed', () => {
  const source = example('router');
  const session = compile(source);
  const initial = session.run({}, {sample:12,explain:true});
  assert.deepEqual(initial.output, {name:'Luna',passes:3,cost:12,quality:89});
  assert.deepEqual(initial.shape, [3,4]);
  assert.equal(initial.rows[9].test, '14 <= 12');
  assert.equal(initial.rows[9].failedLine, 15);
  const changed = session.run({budget:14});
  const fresh = compile(source).run({budget:14});
  assert.deepEqual(changed.output, {name:'Atlas',passes:2,cost:14,quality:93});
  assert.deepEqual(fresh.output, changed.output);
  assert.equal(changed.trace.find(n=>n.name==='cost').evaluated,0);
  assert.equal(changed.stats.evaluated,16);
  assert.equal(fresh.stats.evaluated,54);
  assert.ok(!changed.rows);
  assert.equal(session.run({budget:1}).output, null);
});

test('built-in examples compute on changed input data', () => {
  const glyphs = compile(example('glyphs'));
  assert.deepEqual(glyphs.run().output, {name:'Reed',percent:98});
  assert.deepEqual(glyphs.run({carving:[4,0,1]}).output, {name:'Sun',percent:100});
  const intent = compile(example('intent'));
  assert.equal(intent.run().output.intent,'Billing');
  assert.equal(intent.run({words:[0,1,2]}).output.intent,'Praise');
  assert.equal(intent.run({words:[0,2,1]}).output.intent,'Support');
  assert.equal(compile(example('energy')).run().output.hours,16);
});

test('diagnostics point to the issue before search begins', () => {
  const invalid = [
    ['',1,/show/],
    ['show x',1,/Unknown name/],
    ['rate = 1\nrate = 2\nshow rate',2,/Duplicate/],
    ['a = 1\nshow a, a',2,/Duplicate/],
    ['a = 1\nshow a\nshow a',3,/one show/],
    ['a = 1\nbest a\nbest -a\nshow a',3,/one best/],
    ['a = b\nb = a\nshow a',1,/Circular/],
    ['a = 1\ninput b = a\nshow b',2,/input default/],
    ['x = nope(1)\nshow x',1,/Unknown function/],
    ['pick a from [1]\nb = [a]\npick c from b\nshow c',3,/cannot depend/]
  ];
  for (const [source,line,pattern] of invalid) {
    assert.throws(() => compile(source), err => {
      assert.ok(err instanceof VeyraError);
      assert.equal(err.code,'compile');
      assert.equal(err.line,line);
      assert.match(err.message,pattern);
      return true;
    });
  }
});

test('search checks runtime types and size before enumerating', () => {
  const runtimeError = src => assert.throws(()=>compile(src).run(),{code:'runtime'});
  runtimeError('pick x from []\nshow x');
  runtimeError('pick x from 1\nshow x');
  runtimeError('x = 2\nkeep x\nshow x');
  runtimeError('x = "two"\nbest x\nshow x');
  const many = compile('input data = []\npick i from data\npick j from data\nshow i');
  assert.throws(()=>many.run({data:Array(317).fill(1)}),{code:'limit'});
  assert.throws(()=>many.run({i:1}),{code:'input'});
  assert.throws(()=>many.run({data:[null]}),{code:'input'});
  const exact = many.run({data:Array(316).fill(1)},{sample:1000});
  assert.equal(exact.stats.feasible,99856);
  assert.equal(exact.rows,undefined);
});

test('failing a rule prunes a whole group and skips goals for those rows', () => {
  const result = compile('pick a from [0,1]\npick b from [1,2,3]\nkeep a > 0\nbest b / a\nshow a,b').run();
  assert.equal(result.rules[0].rejected,3);
  assert.equal(result.trace.find(s=>s.name==='keep 1').evaluated,2);
  assert.equal(result.trace.find(s=>s.name==='best 1').evaluated,3);
  assert.deepEqual(result.output,{a:1,b:3});
});

test('forward references, unused calculations and lazy winner outputs', () => {
  const source = 'show y\ny = 12 / x\nunused = 3 / 0\nbest x\npick x from [0, 3]';
  const result = compile(source).run();
  assert.deepEqual(result.output,{y:4});
  assert.equal(result.trace.find(s=>s.name==='unused').evaluated,0);
});

test('input changes respect signed zeros and special property names', () => {
  const session = compile('input __proto__ = [0]\nconstructor = -__proto__[0]\nshow constructor');
  assert.ok(Object.is(session.run().output.constructor,-0));
  assert.ok(Object.is(session.run({['__proto__']:[-0]}).output.constructor,0));
});
