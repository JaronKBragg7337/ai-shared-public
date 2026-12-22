'use strict';
const {readFileSync, writeFileSync, mkdirSync} = require('node:fs');
const {resolve} = require('node:path');
const read = file => readFileSync(resolve(__dirname, file), 'utf8').trimEnd();
const examples = Object.fromEntries(['router', 'glyphs', 'intent', 'energy'].map(
  key => [key, read('../examples/' + key + '.vey')]));
examples.custom = 'input limit = 7\npick size from [2, 4, 6]\ncost = size * 2\nkeep cost <= limit\nbest size\nshow size, cost';
const vm = ['../src/parser.js','../src/expressions.js','../src/veyra.js','worker.js']
  .map(read).join('\n');
const html = read('index.html')
  .replace('/* STYLES */', () => read('style.css'))
  .replace('/* VM */', () => vm)
  .replace('/* EXAMPLES */', () => JSON.stringify(examples).replaceAll('<', '\\u003c'))
  .replace('/* APP */', () => read('app.js'));
mkdirSync(resolve(__dirname, '../dist'), {recursive:true});
writeFileSync(resolve(__dirname, '../dist/index.html'), html + '\n');
