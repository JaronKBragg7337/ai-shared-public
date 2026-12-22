'use strict';
const $ = id => document.getElementById(id);
const node = (tag, className = '', content) => {
  const el = document.createElement(tag);
  if (className) el.className = className;
  if (content !== undefined) el.textContent = content;
  return el;
};
const icon = name => {
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  const use = document.createElementNS(svg.namespaceURI, 'use');
  use.setAttribute('href', '#' + name);
  svg.append(use);
  return svg;
};
const original = '<!doctype html>\n' + document.documentElement.outerHTML;
const notes = {
  router:'Maximize quality on a fixed budget. Model scores and costs are fictional.',
  glyphs:'Find the closest fictional symbol by comparing arcs, lines and dots.',
  energy:'Balance solar panels and batteries to maximize driving time.',
  intent:'Classify a message from word counts and hand-written weights.',
  custom:'Edit this starter program, then run it to see your result.'
};
const editor = $('code');
const menu = $('examples');
let active, baseSource, seq = 0, overrides, worker, timeout, toastTimer, errorLine;
const drafts = new Map();
const workerURL = URL.createObjectURL(new Blob([$('vm').textContent], {type:'text/javascript'}));

function notice(text) {
  $('toast').textContent = text;
  $('toast').hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => $('toast').hidden = true, 1900);
}

function state(text, type = '') {
  $('state').textContent = text;
  $('state').className = type;
}

function position() {
  const lines = editor.value.slice(0, editor.selectionStart).split('\n');
  $('position').textContent = 'Ln ' + lines.length + ', Col ' + (lines.at(-1).length + 1);
}

function syncScroll() {
  $('gutter').scrollTop = $('colored').scrollTop = editor.scrollTop;
  $('colored').scrollLeft = editor.scrollLeft;
}

// Token spans are text nodes, so strings and comments cannot insert HTML.
function highlight() {
  const lines = editor.value.split('\n');
  $('gutter').textContent = lines.map((_,i) => i + 1).join('\n') + '\n';
  const colors = document.createDocumentFragment();
  const pattern = /#.*|"(?:[^"\\]|\\.)*"?|\b(?:input|pick|from|keep|best|show|and|or|not|true|false)\b|\b[a-zA-Z_]\w*(?=\s*\()|(?:\b\d+(?:\.\d+)?|\.\d+)(?:[eE][+-]?\d+)?/g;
  lines.forEach((line, i) => {
    const row = node('span', i + 1 === errorLine ? 'err' : '');
    let end = 0;
    for (const match of line.matchAll(pattern)) {
      const token = match[0];
      const cls = token.startsWith('#') ? 'note' : token.startsWith('"') ? 'str'
        : /[.0-9]/.test(token[0]) ? 'num' : /^\s*\(/.test(line.slice(match.index + token.length)) ? 'fn' : 'word';
      row.append(line.slice(end,match.index),node('span',cls,token));
      end = match.index + token.length;
    }
    row.append(line.slice(end));
    colors.append(row,'\n');
  });
  $('colored').replaceChildren(colors);
  position();
  syncScroll();
}

function clearOutput() {
  for (const id of ['output','decision','status','traceContent','counts','json']) $(id).replaceChildren();
  $('traceBox').hidden = $('jsonBtn').hidden = $('json').hidden = true;
  $('decision').hidden = $('output').hidden = false;
  $('jsonBtn').textContent = '{ } JSON';
}

function edited() {
  seq++;
  stopWorker();
  errorLine = 0;
  highlight();
  state('Edited · run to update', 'pending');
  baseSource = null;
  $('inputs').hidden = true;
  clearOutput();
  const run = node('button','outlined','Run updated program');
  run.onclick = execute;
  $('output').append(run);
}

function loadExample(reset = false) {
  if (active && !reset) drafts.set(active, editor.value);
  active = menu.value;
  if (reset) drafts.delete(active);
  stopWorker();
  $('title').textContent = menu.selectedOptions[0].textContent;
  $('filename').textContent = active + '.vey';
  $('subtitle').textContent = notes[active];
  editor.value = drafts.get(active) ?? programs[active];
  editor.setSelectionRange(0,0);
  editor.scrollTop = editor.scrollLeft = 0;
  $('traceBox').open = false;
  clearOutput();
  baseSource = null;
  errorLine = 0;
  highlight();
  execute();
}

function stopWorker() {
  clearTimeout(timeout);
  worker?.terminate();
  worker = null;
}

function execute() {
  if (baseSource === null) {
    baseSource = editor.value;
    overrides = Object.create(null);
    $('inputs').hidden = true;
  }
  const id = ++seq;
  state('Running…','pending');
  if (!worker) {
    worker = new Worker(workerURL);
    worker.onmessage = ({data}) => {
      if (seq !== data.id) return;
      clearTimeout(timeout);
      if (data.error) return problem(data.error);
      if (errorLine) { errorLine = 0; highlight(); }
      if ($('inputs').hidden) controls(data.defaults);
      render(data.result);
    };
    worker.onerror = e => {
      stopWorker();
      problem({message:e.message || 'The browser could not start the interpreter.'});
    };
  }
  clearTimeout(timeout);
  timeout = setTimeout(() => {
    stopWorker();
    problem({message:'Run stopped after 5 seconds. Try a smaller search.'});
  },5000);
  worker.postMessage({id, source:baseSource, overrides});
}

function problem({message,line,col,code}) {
  clearOutput();
  state('Error' + (line ? ' on line ' + line : ''),'error');
  errorLine = line;
  highlight();
  const box = node('div','message');
  if (line) {
    const jump = node('button','', 'Line ' + line + ' · column ' + col);
    jump.onclick = () => {
      const start = editor.value.split('\n').slice(0,line-1).reduce((a,l)=>a+l.length+1,0) + col - 1;
      editor.focus();
      editor.setSelectionRange(start,start+1);
      editor.scrollTop = (line-4) * parseFloat(getComputedStyle(editor).lineHeight);
      editor.scrollIntoView({block:'nearest'});
    };
    box.append(jump);
  }
  box.append(message);
  $('output').append(box);
}

// Keep the on-screen and downloaded code current, while using input overrides
// in the worker so edits to a literal don't invalidate the entire cache.
function controls(defaults) {
  const box = $('controls');
  box.replaceChildren();
  const lines = baseSource.split('\n');
  for (const [name, value] of Object.entries(defaults)) {
    const scalar = Number.isFinite(value);
    if (!scalar && !(Array.isArray(value) && value.length && value.length <= 6 && value.every(Number.isFinite))) continue;
    const re = new RegExp('^(\\s*input\\s+' + name + '\\s*=\\s*)([^#]*?)(\\s*(?:#.*)?)$');
    const index = lines.findIndex(line => re.test(line));
    if (index < 0) continue;
    const [,prefix,literal,suffix] = re.exec(lines[index]);
    if (scalar ? !/^[+-]?(?:\d+(?:\.\d+)?|\.\d+)(?:[eE][+-]?\d+)?$/.test(literal)
        : !/^\[[\s,.0-9eE+\-]*\]$/.test(literal)) continue;
    const row = node('div','control');
    const label = node('label','',name);
    label.htmlFor = 'in_' + name + '_0';
    label.title = name;
    row.append(label);
    let slider;
    if (scalar) {
      slider = node('input');
      slider.type = 'range';
      slider.setAttribute('aria-label',name + ' slider');
      slider.step = Number.isInteger(value) ? '1' : '0.01';
      slider.min = Math.min(0, 2 * value);
      slider.max = Math.ceil(Math.max(10, 2 * Math.abs(value)) / 10) * 10;
      row.append(slider);
    }
    const vector = scalar ? row : node('div','vector');
    const description = lines[index-1]?.trim().match(/^#\s*\[([^\]]+)\]$/);
    const labels = description?.[1].split(/\s*,\s*/);
    if (!scalar) row.append(vector);
    const numbers = scalar ? [value] : value.slice();
    numbers.forEach((n,i) => {
      const field = node('input');
      field.type = 'number';
      field.step = 'any';
      field.value = n;
      field.id = 'in_' + name + '_' + i;
      field.setAttribute('aria-label', scalar ? name : name + ' ' + (i+1));
      if (!scalar && labels?.length === numbers.length) {
        const group = node('label','feature',labels[i]);
        group.htmlFor = field.id;
        field.setAttribute('aria-label',labels[i]);
        group.append(field);
        vector.append(group);
      } else vector.append(field);
      function paint(v) {
        if (!slider) return;
        slider.min = Math.min(+slider.min, v);
        slider.max = Math.max(+slider.max, v);
        slider.value = v;
        slider.style.setProperty('--fill',(100 * (v-slider.min)/(slider.max-slider.min)) + '%');
      }
      function change(v) {
        if (!Number.isFinite(v)) return;
        numbers[i] = v;
        paint(v);
        overrides[name] = scalar ? v : numbers;
        const current = editor.value.split('\n');
        current[index] = prefix + (scalar ? v : '[' + numbers.join(', ') + ']') + suffix;
        const {scrollTop,scrollLeft,selectionStart} = editor;
        editor.value = current.join('\n');
        editor.setSelectionRange(selectionStart,selectionStart);
        editor.scrollTop = scrollTop;
        editor.scrollLeft = scrollLeft;
        highlight();
        execute();
      }
      paint(n);
      if (slider) slider.oninput = () => { field.value = slider.value; change(+slider.value); };
      field.oninput = () => change(field.valueAsNumber);
      field.onblur = () => { field.value = numbers[i]; };
    });
    box.append(row);
  }
  $('inputs').hidden = !box.children.length;
}

function format(value) {
  if (typeof value === 'number') return String(+value.toPrecision(6));
  if (typeof value === 'string') return value || '""';
  if (typeof value === 'object') return JSON.stringify(value, (_,v) =>
    typeof v === 'number' ? +v.toPrecision(6) : v);
  return String(value);
}

function short(value) {
  if (value && typeof value === 'object') return format(value.name ?? value.id ?? value);
  return format(value);
}

function render(result) {
  const {stats,ok,output,rows,shape,...rest} = result;
  state(ok ? 'Run complete' : 'No match',ok ? '' : 'pending');
  $('status').replaceChildren(...(ok ? [icon('check'),'Solved'] : ['No match']));
  $('status').className = ok ? '' : 'warn';
  $('jsonBtn').hidden = false;
  $('json').textContent = JSON.stringify({ok,output,...rest,stats},null,2);
  $('output').replaceChildren();
  if (ok) {
    for (const [key, value] of Object.entries(output)) {
      const text = format(value);
      const large = text.length > 15;
      const d = node('div', 'datum' + (large ? ' large' : ''));
      d.append(node('div','key',key),node('div','value' + (large ? ' long' : ''),text));
      $('output').append(d);
    }
  } else {
    $('output').append(node('div','message','No combination passed all the rules. Try changing an input or relaxing a limit.'));
  }
  drawMap(result);
  drawTrace(result);
}

function drawMap({stats,rows,index,rules,shape}) {
  const box = $('decision');
  box.replaceChildren();
  if (!shape?.length && stats.total === 1) return;
  const title = node('div','heading');
  title.append(node('h2','','Decision map'),node('span','spacer'),node('span','',stats.feasible+' of '+stats.total+' valid'));
  box.append(title);
  if (!rows) {
    box.append(node('p','detail','The map shows up to 64 combinations. Open the trace for rejection counts.'));
    return;
  }
  const inspect = node('div');
  inspect.id = 'inspect';
  const keys = Object.keys(rows[0].choices);
  let selected;
  function cell(row, label) {
    const win = row.index === index;
    const el = node('button','cell' + (win ? ' win' : row.failedLine ? ' fail' : ''));
    const heading = keys.map(k => k + ' = ' + short(row.choices[k])).join(', ');
    const reason = row.failedLine ? 'Rejected on line ' + row.failedLine + ' · ' +
      rules.find(r => r.line === row.failedLine).text + (row.test ? '\n' + row.test + ' is false' : '') :
      (win ? 'Winner' : 'Valid') + (row.score.length ? ' · Goals ' + row.score.map(format).join(', ') : '');
    el.title = heading + '\n' + reason;
    el.setAttribute('aria-label',el.title);
    el.setAttribute('aria-pressed','false');
    el.onclick = () => {
      selected?.classList.remove('selected');
      selected?.setAttribute('aria-pressed','false');
      selected = selected === el ? null : el;
      inspect.textContent = selected ? el.title : '';
      selected?.classList.add('selected');
      selected?.setAttribute('aria-pressed','true');
    };
    if (label !== undefined) el.append(node('span','rowLabel',label));
    el.append(row.failedLine ? '–' : !row.score.length ? '✓' : format(row.score[0]));
    if (win && !label) el.append(icon('check'));
    return el;
  }
  if (shape.length === 2 && shape[1] <= 6 && shape[0] <= 12) {
    const grid = node('div','map');
    const [a,b] = keys;
    const columns = shape[1];
    grid.style.gridTemplateColumns = 'minmax(0,1.05fr) repeat(' + columns + ',minmax(0,1fr))';
    const axis = node('div','axis',a);
    axis.style.textAlign = 'left';
    grid.append(axis);
    for (let i = 0; i < columns; i++) {
      const label = short(rows[i].choices[b]);
      const singular = {passes:'pass',packs:'pack'};
      const txt = Object.hasOwn(singular,b)
        ? label + ' ' + (label === '1' ? singular[b] : b) : label + ' ' + b;
      const head = node('div','axis',txt);
      head.title = txt;
      grid.append(head);
    }
    for (const row of rows) {
      if (row.index % columns === 0) grid.append(node('div','rowname',short(row.choices[a])));
      grid.append(cell(row));
    }
    box.append(grid);
  } else {
    const grid = node('div','linear' + (rows.length === 4 ? ' four' : ''));
    for (const r of rows) grid.append(cell(r, Object.values(r.choices).map(short).join(' / ')));
    box.append(grid);
  }
  const legend = node('div','legend');
  for (const [key,name] of [['win','Best'],['','Valid'],['fail','Rejected']]) {
    const item = node('span');
    item.append(node('i',key),name);
    legend.append(item);
  }
  box.append(legend,inspect);
}

function drawTrace({stats,trace,rules}) {
  $('traceBox').hidden = false;
  $('counts').textContent = stats.evaluated + ' new · ' + stats.reused + ' reused';
  const el = $('traceContent');
  const table = node('table');
  const header = node('tr');
  for (const label of ['Expression','New','Reused']) header.append(node('th','',label));
  table.append(header);
  for (const step of trace) {
    const row = node('tr');
    const title = node('td');
    title.append(node('span','','L'+step.line),step.name);
    row.append(title,node('td','',step.evaluated),node('td','',step.reused));
    table.append(row);
  }
  el.replaceChildren(table);
  for (const rule of rules) el.append(node('p','detail','Line ' + rule.line + ' rejected ' + rule.rejected + ' · ' + rule.text));
  el.append(node('p','detail','New counts expression evaluations. Reused counts results fetched from the cache. A cached result can skip several steps.'));
}

function download(filename,content,type) {
  const a = node('a');
  a.download = filename;
  a.href = URL.createObjectURL(new Blob([content], {type}));
  document.body.append(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href),5000);
}

$('jsonBtn').onclick = () => {
  const raw = $('json').hidden;
  $('json').hidden = !raw;
  $('decision').hidden = $('output').hidden = raw;
  $('jsonBtn').textContent = raw ? 'View summary' : '{ } JSON';
};
$('help').onclick = () => $('guide').showModal();
$('closeBtn').onclick = () => $('guide').close();
$('save').onclick = () => download(active + '.vey',editor.value,'text/plain');
$('getOffline').onclick = () => download('Veyra.html',original,'text/html');
$('copyBtn').onclick = async () => {
  try {
    await navigator.clipboard.writeText(editor.value);
    notice('Program copied');
  } catch {
    editor.select();
    notice(document.execCommand('copy') ? 'Program copied' : 'Select Copy to copy the program');
  }
};
$('resetBtn').onclick = () => loadExample(true);
$('runBtn').onclick = execute;
menu.onchange = () => loadExample();
editor.oninput = edited;
editor.onscroll = syncScroll;
editor.onkeyup = editor.onclick = editor.onselect = position;
editor.onkeydown = e => {
  if (e.key === 'Tab' && !e.shiftKey) {
    e.preventDefault();
    editor.setRangeText('  ',editor.selectionStart,editor.selectionEnd,'end');
    edited();
  }
};
document.addEventListener('keydown', e => {
  if ((e.ctrlKey || e.metaKey) && e.key === 'Enter' && !$('guide').open) {
    e.preventDefault();
    execute();
  }
});
if (/Mac|iPhone|iPad/.test(navigator.platform)) $('shortcut').textContent = '⌘ ↵';
loadExample();
