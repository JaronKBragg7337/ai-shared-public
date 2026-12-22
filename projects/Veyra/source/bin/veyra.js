#!/usr/bin/env node
'use strict';

const { readFileSync } = require('node:fs');
const { createInterface } = require('node:readline');
const { once } = require('node:events');
const { compile } = require('../src/veyra.js');

const help = `Usage: veyra <file.vey | -> [options]
  -                  Read Veyra source from standard input
  --set name=JSON    Override an input (repeatable)
  --explain          Include choices, rules and computation counts
  --json             Print the full result as JSON
  --stream           Read JSON objects from stdin and print one result per line
  -h, --help         Show this help

Example: veyra plan.vey --set budget=10 --explain
Exit codes: 0 success, 1 error, 2 no match`;

const args = process.argv.slice(2);
const stream = args.includes('--stream');
const json = stream || args.includes('--json');

// A consumer such as head may stop reading an otherwise valid stream early.
process.stdout.on('error', error => {
  if (error.code === 'EPIPE') process.exit(process.exitCode || 0);
  throw error;
});

function parseArgs() {
  let file;
  const inputs = Object.create(null);
  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    if (arg === '--set') {
      const pair = /^([A-Za-z_]\w*)=([\s\S]+)$/.exec(args[++i] || '');
      if (!pair) throw new Error('Expected --set name=JSON, e.g. --set budget=10');
      try {
        inputs[pair[1]] = JSON.parse(pair[2]);
      } catch {
        throw new Error(`Invalid JSON for ${pair[1]}. Wrap text values in double quotes.`);
      }
    } else if (['--json', '--explain', '--stream'].includes(arg)) {
      continue;
    } else if (arg.startsWith('-') && arg !== '-') {
      throw new Error(`Unknown option ${arg}. See veyra --help.`);
    } else {
      if (file) throw new Error('Pass only one source file.');
      file = arg;
    }
  }
  if (!file) throw new Error('Provide a source file or - for stdin. See veyra --help.');
  if (stream && file === '-') throw new Error('--stream needs a source file because it reads inputs from stdin.');
  return { file, inputs };
}

function failure({ message, code = 'cli', line, col }, row) {
  return { ok: false, error: { message, code, line, col, row } };
}

function printResult(result) {
  const { ok, output, choices, score, stats, rules, trace } = result;
  if (ok) {
    for (const [name, value] of Object.entries(output)) {
      console.log(`${name} = ${JSON.stringify(value)}`);
    }
  } else {
    console.log('No match. Try relaxing a keep rule.');
  }
  if (!args.includes('--explain')) return;
  if (choices && Object.keys(choices).length) console.log('Choices', JSON.stringify(choices));
  if (score?.length) console.log('Score', JSON.stringify(score));
  console.log(`${stats.feasible} of ${stats.total} candidates matched, ${stats.rejected} rejected`);
  for (const rule of rules) console.log(`  L${rule.line}  ${rule.text}  (${rule.rejected} rejected)`);
  console.log(`${stats.evaluated} evaluations, ${stats.reused} cache hits`);
  for (const t of trace) console.log(`  L${t.line}  ${t.name}  (${t.evaluated} evaluated, ${t.reused} reused)`);
}

async function emit(result) {
  if (result.error) process.exitCode = 1;
  else if (!result.ok && !process.exitCode) process.exitCode = 2;
  if (json) {
    if (!process.stdout.write(JSON.stringify(result) + '\n')) await once(process.stdout, 'drain');
  } else if (result.error) {
    const { message, code, line, col } = result.error;
    console.error(`veyra [${code}]${line ? ` at ${line}:${col}` : ''} ${message}`);
  } else {
    printResult(result);
  }
}

async function main() {
  if (args.includes('--help') || args.includes('-h')) return console.log(help);
  const { file, inputs } = parseArgs();
  const session = compile(readFileSync(file === '-' ? 0 : file, 'utf8'));
  if (!stream) return emit(session.run({ ...inputs }));

  let row = 0;
  for await (const line of createInterface({ input: process.stdin, crlfDelay: Infinity })) {
    row++;
    if (!line.trim()) continue;
    let result;
    try {
      const data = JSON.parse(line);
      if (!data || typeof data !== 'object' || Array.isArray(data)) {
        throw new Error('Expected a JSON object of input values.');
      }
      result = session.run({ ...inputs, ...data });
    } catch (error) {
      result = failure(error, row);
    }
    await emit(result);
  }
}

main().catch(error => emit(failure(error)));
