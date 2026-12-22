'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const {parse, VeyraError} = require('../src/parser.js');

const expr = text => parse('result = ' + text)[0].expr;

test('parse declarations, constraints and goals with source locations', () => {
  const statements = parse([
    '# Estimate cost', '',
    '  input budget = 10',
    'pick plan from [',
    '  {name: "Core #2", fee: 3}, # a choice',
    '  {name: "Deep", fee: .7e1,},',
    ']',
    'cost = plan.fee * 2',
    'keep cost <= budget',
    'best quality, -cost',
    'show plan, cost',
    ''
  ].join('\r\n'));
  const [input, pick, calc, keep, best, show] = statements;
  assert.deepEqual(input, {
    kind: 'input', line: 3, col: 3, name: 'budget',
    expr: {kind: 'literal', line: 3, col: 18, value: 10}
  });
  assert.equal(pick.kind, 'pick');
  assert.equal(pick.name, 'plan');
  assert.equal(pick.expr.kind, 'list');
  const [core, deep] = pick.expr.items;
  assert.equal(core.kind, 'record');
  assert.deepEqual(core.entries[0], ['name', {kind: 'literal', line: 5, col: 10, value: 'Core #2'}]);
  assert.equal(deep.entries[1][1].value, 7);
  assert.equal(calc.kind, 'let');
  assert.equal(calc.expr.left.base.name, 'plan');
  assert.equal(calc.expr.left.key.value, 'fee');
  assert.equal(keep.kind, 'keep');
  assert.equal(keep.expr.op, '<=');
  assert.equal(best.kind, 'best');
  assert.equal(best.exprs[0].name, 'quality');
  assert.equal(best.exprs[1].op, '-');
  assert.deepEqual(show, {kind: 'show', line: 11, col: 1, names: ['plan', 'cost']});
});

test('operators respect precedence, left association, and grouping', () => {
  function shape(node) {
    if (node.kind === 'binary') return [node.op, shape(node.left), shape(node.right)];
    if (node.kind === 'unary') return [node.op, shape(node.arg)];
    return node.kind === 'ref' ? node.name : node.value;
  }
  assert.deepEqual(shape(expr('not a + b * -2 > c and d or false')), [
    'or', ['and', ['not', ['>', ['+', 'a', ['*', 'b', ['-', 2]]], 'c']], 'd'], false
  ]);
  assert.deepEqual(shape(expr('(+10 - 2 - 3) / 5 % 2')), [
    '%', ['/', ['-', ['-', ['+', 10], 2], 3], 5], 2
  ]);
  assert.deepEqual(shape(expr('not not true == (1 != 2)')), [
    'not', ['not', ['==', true, ['!=', 1, 2]]]
  ]);
});

test('calls, lists, records, indexing and field access compose', () => {
  const node = expr('f(\n  [], {}, (x\n   + 1),\n)[i].input');
  assert.equal(node.kind, 'get');
  assert.equal(node.key.value, 'input');
  assert.equal(node.base.key.name, 'i');
  const call = node.base.base;
  assert.equal(call.name, 'f');
  assert.deepEqual(call.args.map(arg => arg.kind), ['list', 'record', 'binary']);
  assert.equal(expr('{and: true}.and').key.value, 'and');
  assert.equal(expr('1.2345e+2').value, 123.45);
  assert.equal(expr('"a\\nb\\"c\\u263A"').value, 'a\nb"c☺');
  assert.equal(expr('__proto__').name, '__proto__');
  assert.deepEqual(parse('\uFEFF# first\n \t\n# last'), []);
});

test('syntax errors identify the offending token and reject embedded JS', () => {
  for (const [source, line, col, message] of [
    ['a = 1\nshow a.x', 2, 7, /end of line/],
    ['show a,', 1, 8, /name/],
    ['pick x = []', 1, 8, /from/],
    ['input and = 3', 1, 7, /reserved/],
    ['x = {a: 2, a: 3}', 1, 12, /Duplicate/],
    ['x = 1 < 2 < 3', 1, 11, /and/],
    ['keep x = 2', 1, 8, /==/],
    ['x = "oops', 1, 5, /Unterminated/],
    ['x = "\\z"', 1, 5, /escapes/],
    ['x = 3e400', 1, 5, /finite/],
    ['x = [1,\n  2)', 2, 4, /\]/],
    ['x = f(,1)', 1, 7, /expression/],
    ['x = 2 +\ny = 3', 1, 8, /expression/],
    ['a = obj.f()', 1, 10, /end of line/],
    ['a = 1; run()', 1, 6, /Unexpected/],
    ['a = (b = 2)', 1, 8, /Expected/],
    ["x = 'text'", 1, 5, /Unexpected/]
  ]) {
    assert.throws(() => parse(source), err => {
      assert.ok(err instanceof VeyraError);
      assert.equal(err.code, 'syntax');
      assert.deepEqual([err.line, err.col], [line, col], source);
      assert.match(err.message, message);
      return true;
    }, source);
  }
});

test('limits cover source size, token count, recursive syntax and deep ASTs', () => {
  for (const text of [
    '#'.repeat(200_001), 'x = 1\n'.repeat(8_001), '-'.repeat(2_000) + '1',
    '['.repeat(2_000) + ']'.repeat(2_000), 'a' + '.b'.repeat(128), '1+'.repeat(128) + '2'
  ]) {
    assert.throws(() => expr(text), {name: 'VeyraError', code: 'limit'});
  }
  assert.equal(expr('1+'.repeat(127) + '2').kind, 'binary');
});
