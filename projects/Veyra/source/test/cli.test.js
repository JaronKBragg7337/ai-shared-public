'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const { spawnSync } = require('node:child_process');
const { join } = require('node:path');

const program = `input budget = 4
input factor = 2
pick x from [2, 4, 6]
fee = x * factor
keep fee <= budget
best x
show x, fee`;

function run(args, input = program) {
  const cli = join(__dirname, '../bin/veyra.js');
  const result = spawnSync(process.execPath, [cli, ...args], { encoding: 'utf8', input });
  assert.ifError(result.error);
  return result;
}

test('CLI reads a program from stdin and explains its decision', () => {
  const { status, stdout, stderr } = run(['-', '--explain']);
  assert.equal(status, 0, stderr);
  assert.match(stdout, /^x = 2\nfee = 4\n/);
  assert.match(stdout, /1 of 3 candidates matched, 2 rejected/);
  assert.match(stdout, /L5 .*fee <= budget/);
  assert.match(stdout, /cache hits/);
});

test('CLI accepts repeated overrides and emits one full JSON result', () => {
  const { status, stdout } = run(['--json', '--set', 'factor=3', '-', '--set', 'budget=13']);
  assert.equal(status, 0, stdout);
  const result = JSON.parse(stdout);
  assert.deepEqual(result.output, { x: 4, fee: 12 });
  assert.equal(result.stats.feasible, 2);
});

test('CLI distinguishes a valid search without matches from an error', () => {
  const { status, stdout } = run(['-', '--set', 'budget=1', '--json']);
  assert.equal(status, 2, stdout);
  const result = JSON.parse(stdout);
  assert.equal(result.ok, false);
  assert.equal(result.output, null);
  assert.equal(result.error, undefined);
});

test('CLI reports syntax locations and invalid options', () => {
  const syntax = run(['-', '--json'], 'show 3');
  assert.equal(syntax.status, 1);
  assert.equal(JSON.parse(syntax.stdout).error.line, 1);
  for (const args of [['-', '--stream'], ['-', '--set', 'n=abc'], ['--oops']]) {
    const result = run([...args, '--json']);
    assert.equal(result.status, 1);
    assert.ok(JSON.parse(result.stdout).error.message);
  }
  const result = run(['--oops']);
  assert.equal(result.status, 1);
  assert.match(result.stderr, /Unknown option/);
  assert.equal(result.stdout, '');
});

test('stream reuses a session, resets inputs and recovers after bad requests', () => {
  const file = join(__dirname, '../examples/router.vey');
  const args = [file, '--stream', '--set', 'budget=8'];
  const { status, stdout } = run(args, '{}\n{"budget":12}\n[]\nbad\n\n{"budget":1}\n{}\n');
  assert.equal(status, 1, stdout);
  const results = stdout.trim().split('\n').map(line => JSON.parse(line));
  assert.equal(results.length, 6);
  assert.equal(results[0].output.name, 'Atlas');
  assert.equal(results[1].output.name, 'Luna');
  const cost = results[1].trace.find(step => step.name === 'cost');
  assert.equal(cost.evaluated, 0);
  assert.ok(cost.reused > 0);
  assert.equal(results[2].error.row, 3);
  assert.equal(results[3].error.row, 4);
  assert.equal(results[4].ok, false);
  assert.deepEqual(results[5].output, results[0].output);
  assert.equal(run(args, '{"budget":0}\n{}').status, 2);
  assert.equal(run(args, '{}\n{}').status, 0);
});
