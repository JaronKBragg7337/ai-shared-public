'use strict';
// Veyra 0.1. The same interpreter runs in Node and in the offline playground.
const Veyra = (({parse, VeyraError}, {evaluate, builtins, equal, validate}) => {

  const MAX_CASES = 100_000;
  const MAX_EVALUATIONS = 1_000_000;
  const CACHE_BYTES = 16 * 1024 * 1024;
  const origin = {line: 1, col: 1};

  function fail(message, loc, code = 'compile') {
    throw new VeyraError(message, loc, code);
  }

  function references(expr, visit) {
    const walk = child => references(child, visit);
    switch (expr.kind) {
      case 'ref': visit(expr); break;
      case 'get': walk(expr.base); walk(expr.key); break;
      case 'list': expr.items.forEach(walk); break;
      case 'record': expr.entries.forEach(([, value]) => walk(value)); break;
      case 'unary': walk(expr.arg); break;
      case 'binary': walk(expr.left); walk(expr.right); break;
      case 'call':
        if (!builtins.includes(expr.name)) fail('Unknown function "' + expr.name + '".', expr);
        expr.args.forEach(walk);
    }
  }

  function copyInput(value) {
    if (Array.isArray(value)) return Object.freeze(value.map(copyInput));
    if (value && typeof value === 'object') {
      return Object.freeze(Object.fromEntries(
        Object.entries(value).map(([key, v]) => [key, copyInput(v)])));
    }
    return value;
  }

  function better(a, b) {
    for (let i = 0; i < a.length; i++) {
      if (a[i] !== b[i]) return a[i] > b[i];
    }
    return false; // Ties keep the first combination in declaration order.
  }

  function compile(source) {
    const statements = parse(source);
    const lines = source.split(/\r\n?|\n/);
    const symbols = new Map(), inputs = [], picks = [], rules = [], goals = [], nodes = [];
    let show;
    if (statements.length > 512) fail('Maximum 512 statements.', statements[512], 'limit');

    function makeNode(name, statement, expr) {
      const node = {name, rule: statement.kind === 'keep', line: statement.line, expr, cache: new Map(), bytes: 0};
      nodes.push(node);
      return node;
    }

    for (const st of statements) {
      switch (st.kind) {
        case 'show':
          if (show) fail('Use one show statement with comma-separated names.', st);
          show = st;
          break;
        case 'best':
          if (goals.length) fail('Use one best statement with comma-separated goals.', st);
          if (st.exprs.length > 32) fail('Maximum 32 goals.', st, 'limit');
          st.exprs.forEach((expr, i) => goals.push(makeNode('best ' + (i + 1), st, expr)));
          break;
        case 'keep':
          rules.push(makeNode('keep ' + (rules.length + 1), st, st.expr));
          break;
        default: {
          if (symbols.has(st.name)) fail('Duplicate declaration "' + st.name + '".', st);
          if (st.kind === 'input') {
            references(st.expr, ref => fail('An input default cannot refer to other names.', ref));
            st.value = evaluate(st.expr, () => {});
            validate(st.value, st);
            inputs.push(st);
          } else {
            st.node = makeNode(st.kind === 'pick' ? 'pick ' + st.name : st.name, st, st.expr);
            if (st.kind === 'pick') {
              if (picks.length >= 32) fail('Maximum 32 picks.', st, 'limit');
              st.index = picks.length;
              picks.push(st);
            }
          }
          symbols.set(st.name, st);
        }
      }
    }
    if (!show) fail('Add a show statement to name your outputs.', origin);
    if (new Set(show.names).size !== show.names.length) fail('Duplicate output name.', show);
    function resolve(name, loc) {
      if (!symbols.has(name)) fail('Unknown name "' + name + '".', loc);
      return symbols.get(name);
    }
    show.names.forEach(name => resolve(name, show));

    // A node is a pure function of just the reachable inputs and pick indices.
    // Discover both sets once, even for forward references and lazy branches.
    function analyze(node, trail = []) {
      if (node.axes) return;
      if (trail.includes(node)) {
        fail('Circular definition: ' + [...trail, node].map(n => n.name).join(' → '), node.expr);
      }
      if (trail.length >= 64) fail('Definitions nested too deeply.', node.expr, 'limit');
      const axes = new Set(), dependencies = new Set();
      let depth = 1;
      references(node.expr, ref => {
        const symbol = resolve(ref.name, ref);
        if (symbol.kind === 'input') {
          dependencies.add(symbol.name);
        } else {
          analyze(symbol.node, [...trail, node]);
          depth = Math.max(depth, 1 + symbol.node.depth);
          if (symbol.kind === 'pick') axes.add(symbol.index);
          symbol.node.axes.forEach(axis => axes.add(axis));
          symbol.node.dependencies.forEach(name => dependencies.add(name));
        }
      });
      if (depth > 64) fail('Definitions nested too deeply.', node.expr, 'limit');
      node.depth = depth;
      node.axes = [...axes].sort((a, b) => a - b);
      node.dependencies = [...dependencies];
    }
    nodes.forEach(node => analyze(node));
    for (const pick of picks) {
      if (pick.node.axes.length) fail('A pick list cannot depend on another pick.', pick);
    }

    const defaults = Object.freeze(Object.fromEntries(inputs.map(st => [st.name, st.value])));
    let previous = defaults, usedBytes = 0;
    function run(overrides = {}, {sample = 0, explain = false} = {}) {
      if (!overrides || typeof overrides !== 'object' || Array.isArray(overrides)) {
        fail('Expected an object of input values.', origin, 'input');
      }
      const values = {...defaults};
      for (const [key, value] of Object.entries(overrides)) {
        const st = symbols.get(key);
        if (st?.kind !== 'input') fail('Unknown input "' + key + '".', origin, 'input');
        validate(value, st, 'input');
        values[key] = copyInput(value);
      }
      const changed = new Set(inputs.filter(st => !equal(previous[st.name], values[st.name], Object.is))
        .map(st => st.name));
      previous = values;
      for (const node of nodes) {
        node.evaluated = node.reused = 0;
        if (node.dependencies.some(name => changed.has(name))) {
          node.cache.clear();
          usedBytes -= node.bytes;
          node.bytes = 0;
        }
      }

      const indices = picks.map(() => 0), domains = [];
      const stats = {total: 1, feasible: 0, rejected: 0, evaluated: 0, reused: 0};
      function lookup(name) {
        const symbol = symbols.get(name);
        switch (symbol.kind) {
          case 'input': return values[name];
          case 'pick': return domains[symbol.index][indices[symbol.index]];
          default: return read(symbol.node);
        }
      }

      // Keep the operands for failed numeric comparisons with the cached
      // result. The inspector can explain a failure without executing it again.
      function checkRule(expr) {
        let test = '';
        const passed = evaluate(expr, lookup, (left, op, right) => {
          test = left + ' ' + op + ' ' + right;
        });
        if (typeof passed !== 'boolean') fail('keep requires a boolean.', expr, 'runtime');
        return Object.freeze({passed, test: passed ? '' : test});
      }

      function read(node) {
        // Mixed-radix key. Changes to an unrelated pick or input cannot affect it.
        let key = 0;
        for (const axis of node.axes) key = key * domains[axis].length + indices[axis];
        if (node.cache.has(key)) {
          stats.reused++;
          node.reused++;
          return node.cache.get(key);
        }
        if (++stats.evaluated > MAX_EVALUATIONS) {
          fail('Too many calculations. Reduce the number of choices.', node.expr, 'limit');
        }
        node.evaluated++;
        const value = node.rule ? checkRule(node.expr) : evaluate(node.expr, lookup);
        const bytes = 64 + validate(value, node.expr);
        if (usedBytes + bytes <= CACHE_BYTES) {
          usedBytes += bytes;
          node.bytes += bytes;
          node.cache.set(key, value);
        }
        return value;
      }

      for (const st of picks) {
        const list = read(st.node);
        if (!Array.isArray(list) || !list.length) fail('A pick needs a nonempty list.', st, 'runtime');
        domains.push(list);
        stats.total *= list.length;
        if (stats.total > MAX_CASES) fail('Search exceeds 100,000 combinations.', st, 'limit');
      }

      const report = rules.map(node => ({
        line: node.line, text: lines[node.line - 1].trim(), rejected: 0
      }));
      const rows = stats.total <= Math.min(sample, 256) ? [] : null;
      let winning = null, score = null, index = null;
      const choices = () => Object.fromEntries(picks.map(st => [st.name, lookup(st.name)]));

      // Check the next rule as soon as all its picks are known. If it fails,
      // reject the entire subtree at once. Preserve source order for guards.
      function search(depth, start, count, rule) {
        while (rule < rules.length) {
          const check = rules[rule];
          if (check.axes.some(axis => axis >= depth)) break;
          const {passed, test} = read(check);
          if (!passed) {
            report[rule].rejected += count;
            stats.rejected += count;
            if (rows) {
              for (let n = start; n < start + count; n++) {
                let rest = n;
                for (let i = domains.length - 1; i >= depth; i--) {
                  indices[i] = rest % domains[i].length;
                  rest = Math.floor(rest / domains[i].length);
                }
                rows.push({index: n, choices: choices(), score: null, failedLine: check.line,
                  ...(explain && test && {test})});
              }
            }
            return;
          }
          rule++;
        }
        if (depth < domains.length) {
          const width = count / domains[depth].length;
          for (let i = 0; i < domains[depth].length; i++) {
            indices[depth] = i;
            search(depth + 1, start + i * width, width, rule);
          }
          return;
        }
        stats.feasible++;
        const rank = goals.map(node => {
          const value = read(node);
          if (typeof value !== 'number') fail('best requires numeric goals.', node.expr, 'runtime');
          return value;
        });
        if (rows) rows.push({index: start, choices: choices(), score: rank, failedLine: null});
        if (!winning || better(rank, score)) {
          index = start;
          winning = indices.slice();
          score = rank;
        }
      }
      search(0, 0, stats.total, 0);
      if (winning) winning.forEach((value, i) => { indices[i] = value; });
      const output = winning ? Object.fromEntries(show.names.map(key => [key, lookup(key)])) : null;
      // Bound the JSON expansion even if multiple outputs alias the same data.
      const selected = winning ? choices() : null;
      if (output) {
        validate(output, show, 'limit');
        validate(selected, show, 'limit');
      }
      const trace = nodes.map(({name, line, evaluated, reused}) => ({name, line, evaluated, reused}));
      return {ok: !!winning, output, choices: selected, score, index,
        stats, rules: report, trace, ...(rows && {rows, shape: domains.map(list => list.length)})};
    }

    return {defaults, run};
  }

  return {compile, VeyraError};
})(typeof module !== 'undefined' ? require('./parser.js') : VeyraParser,
   typeof module !== 'undefined' ? require('./expressions.js') : VeyraExpressions);
if (typeof module !== 'undefined') module.exports = Veyra;
