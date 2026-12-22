const VeyraExpressions = (({ VeyraError }) => {
  const arity = {
    if: 3, min: null, max: null, abs: 1, floor: 1, ceil: 1, round: 1, sqrt: 1,
    len: 1, sum: 1, mean: 1, dot: 2, cosine: 2, softmax: 1, argmax: 1, sigmoid: 1
  };
  const builtins = Object.freeze(Object.keys(arity));

  function fail(loc, message, code = 'runtime') {
    throw new VeyraError(message, loc, code);
  }

  // Charge for repeated occurrences. A small graph like x = [y, y] can expand
  // exponentially when converted to JSON. Cache sizes only for immutable data.
  const sizes = new WeakMap();
  const maxBytes = 1024 * 1024;
  const maxDepth = 64;
  const maxItems = 16384;
  const maxString = 65536;

  function validate(value, loc = {line: 1, col: 1}, code = 'runtime') {
    const reject = message => fail(loc, message, code);
    const tooBig = () => reject('Expanded value exceeds the 1 MiB limit.');
    const tooDeep = () => reject('Values may contain at most 64 nested collections.');

    function measure(v, budget, level) {
      let bytes = 8;
      let depth = 0;
      let immutable = true;
      if (typeof v === 'string') {
        if (v.length > maxString) reject('A string may contain at most 65,536 UTF-16 code units.');
        bytes += 2 * v.length;
      } else if (typeof v === 'object' && v !== null) {
        if (level >= maxDepth) tooDeep();
        const saved = sizes.get(v);
        if (saved) {
          if (level + saved.depth > maxDepth) tooDeep();
          if (saved.bytes > budget) tooBig();
          return saved;
        }
        const list = Array.isArray(v);
        const proto = Object.getPrototypeOf(v);
        if (!list && proto !== Object.prototype && proto !== null) reject('Expected a plain record.');
        const keys = Object.keys(v);
        if (keys.length > maxItems || (list && v.length > maxItems)) {
          reject('A collection may contain at most 16,384 entries.');
        }
        bytes = 24 + 8 * keys.length;
        depth = 1;
        immutable = Object.isFrozen(v);
        for (const [i, key] of keys.entries()) {
          if (list && key !== String(i)) reject('Expected a list without holes or extra keys.');
          const item = Object.getOwnPropertyDescriptor(v, key);
          if (!Object.hasOwn(item, 'value')) reject('Record and list entries must be data values.');
          if (!list) bytes += measure(key, budget - bytes, level + 1).bytes;
          const child = measure(item.value, budget - bytes, level + 1);
          bytes += child.bytes;
          depth = Math.max(depth, 1 + child.depth);
          immutable = immutable && child.immutable;
        }
        if (list && keys.length !== v.length) reject('Expected a list without holes.');
      } else if (typeof v !== 'boolean' && !Number.isFinite(v)) {
        reject('Expected a finite number, boolean, string, list or record.');
      }
      if (bytes > budget) tooBig();
      const result = { bytes, depth, immutable };
      if (depth && immutable) sizes.set(v, result);
      return result;
    }

    return measure(value, maxBytes, 0).bytes;
  }

  function equal(a, b, same = (x, y) => x === y) {
    if (same(a, b)) return true;
    if (!a || !b || typeof a !== 'object' || typeof b !== 'object') return false;
    if (Array.isArray(a) !== Array.isArray(b)) return false;
    const keys = Object.keys(a);
    return keys.length === Object.keys(b).length &&
      keys.every(k => Object.hasOwn(b, k) && equal(a[k], b[k], same));
  }

  function number(x, loc) {
    if (!Number.isFinite(x)) fail(loc, 'Expected a finite number.');
    return x;
  }

  function boolean(x, loc) {
    if (typeof x !== 'boolean') fail(loc, 'Expected true or false.');
    return x;
  }

  function get(base, key, loc) {
    if (Array.isArray(base)) {
      if (!Number.isInteger(key)) fail(loc, 'A list index must be an integer.');
      if (key < 0 || key >= base.length) fail(loc, `Index ${key} out of bounds for list of length ${base.length}.`);
    } else {
      if (typeof base !== 'object' || typeof key !== 'string') {
        fail(loc, 'Use a string key for a record or an integer index for a list.');
      }
      if (!Object.prototype.propertyIsEnumerable.call(base, key)) {
        fail(loc, `Record has no field ${JSON.stringify(key)}.`);
      }
    }
    return base[key];
  }

  function binary(node, read, observe) {
    const { op, left, right } = node;
    const x = read(left);
    if (op === 'and') return boolean(x, node) && boolean(read(right), node);
    if (op === 'or') return boolean(x, node) || boolean(read(right), node);
    const y = read(right);
    if (observe && Number.isFinite(x) && Number.isFinite(y)) observe(x, op, y);
    if (op === '==') return equal(x, y);
    if (op === '!=') return !equal(x, y);
    const numeric = Number.isFinite(x) && Number.isFinite(y);
    if (!numeric) {
      if (['-', '*', '/', '%'].includes(op)) fail(node, `Operator ${op} requires two numbers.`);
      if (typeof x !== 'string' || typeof y !== 'string') {
        fail(node, `Operator ${op} requires two numbers or two strings.`);
      }
    }
    switch (op) {
      case '+': return x + y;
      case '<': return x < y;
      case '<=': return x <= y;
      case '>': return x > y;
      case '>=': return x >= y;
    }
    if ((op === '/' || op === '%') && y === 0) fail(node, 'Division by zero.');
    switch (op) {
      case '-': return x - y;
      case '*': return x * y;
      case '/': return x / y;
      case '%': return x % y;
      default: fail(node, `Unknown operator ${op}.`);
    }
  }

  function vector(xs, node, allowEmpty = false) {
    if (!Array.isArray(xs) || !xs.every(Number.isFinite) || (!allowEmpty && !xs.length)) {
      fail(node, `${node.name} requires a ${allowEmpty ? '' : 'nonempty '}list of numbers.`);
    }
    return xs;
  }

  function sum(xs) {
    return xs.reduce((acc, x) => acc + x, 0);
  }

  function maxAbs(xs) {
    return xs.reduce((m, x) => Math.max(m, Math.abs(x)), 0);
  }

  // Normalize before squaring so very large or tiny vectors keep their direction.
  function cosine(a, b, node) {
    const scaleA = maxAbs(a), scaleB = maxAbs(b);
    if (!scaleA || !scaleB) fail(node, 'cosine is undefined for a zero vector.');
    let aa = 0, ab = 0, bb = 0;
    for (let i = 0; i < a.length; i++) {
      const x = a[i] / scaleA, y = b[i] / scaleB;
      aa += x * x;
      ab += x * y;
      bb += y * y;
    }
    return Math.min(1, Math.max(-1, ab / Math.sqrt(aa * bb)));
  }

  function call(node, read) {
    const { args, name } = node;
    if (!Object.hasOwn(arity, name)) fail(node, `Unknown function ${name}.`);
    const n = arity[name];
    if (n !== null && args.length !== n) {
      fail(node, `${name} expects ${n} argument${n === 1 ? '' : 's'}, got ${args.length}.`);
    }
    if (name === 'if') return read(boolean(read(args[0]), node) ? args[1] : args[2]);
    if (name === 'min' || name === 'max') {
      if (args.length === 1) {
        const arg = read(args[0]);
        if (!Array.isArray(arg)) return number(arg, node);
        return vector(arg, node).reduce((a, b) => Math[name](a, b));
      }
      if (!args.length) fail(node, `${name} expects at least one argument.`);
      return args.map(arg => number(read(arg), node)).reduce((a, b) => Math[name](a, b));
    }
    const [x, y] = args.map(read);
    switch (name) {
      case 'len':
        if (typeof x === 'string') return Array.from(x).length;
        if (Array.isArray(x)) return x.length;
        fail(node, 'len requires a list or string.');
        break;
      case 'sum': return sum(vector(x, node, true));
      case 'mean': {
        const total = sum(vector(x, node));
        if (Number.isFinite(total)) return total / x.length;
        const scale = maxAbs(x);
        return scale * (sum(x.map(v => v / scale)) / x.length);
      }
      case 'dot': case 'cosine':
        vector(x, node, name === 'dot');
        vector(y, node, name === 'dot');
        if (x.length !== y.length) fail(node, `${name} requires two lists of equal length.`);
        if (name === 'cosine') return cosine(x, y, node);
        return x.reduce((acc, v, i) => acc + v * y[i], 0);
      case 'softmax': {
        const peak = vector(x, node).reduce((a, b) => Math.max(a, b));
        const weights = x.map(v => Math.exp(v - peak));
        const total = sum(weights);
        return Object.freeze(weights.map(v => v / total));
      }
      case 'argmax': return vector(x, node).reduce((best, v, i) => v > x[best] ? i : best, 0);
      case 'sigmoid': {
        const t = Math.exp(-Math.abs(number(x, node)));
        return (x >= 0 ? 1 : t) / (1 + t);
      }
      case 'sqrt':
        if (number(x, node) < 0) fail(node, 'sqrt requires a nonnegative number.');
        return Math.sqrt(x);
      default: return Math[name](number(x, node)); // abs, floor, ceil, round
    }
  }

  // Check large entries while collecting. Thousands of vectors could otherwise
  // fill memory before the outer list or record reached validation.
  function collection(node, read) {
    let bytes = 0;
    function item(child) {
      const value = read(child);
      if (typeof value === 'object' || typeof value === 'string') {
        bytes += validate(value, child);
        if (bytes > maxBytes) fail(node, 'Expanded value exceeds the 1 MiB limit.');
      }
      return value;
    }
    return Object.freeze(node.kind === 'list'
      ? node.items.map(item)
      : Object.fromEntries(node.entries.map(([k, expr]) => [k, item(expr)])));
  }

  function evaluate(expr, lookup, observe) {
    function visit(node, depth) {
      if (depth > 128) fail(node, 'Expression exceeds 128 levels.');
      const read = child => visit(child, depth + 1);
      let value;
      switch (node.kind) {
        case 'literal': value = node.value; break;
        case 'ref': value = lookup(node.name); break;
        case 'list': case 'record': value = collection(node, read); break;
        case 'get': return get(read(node.base), read(node.key), node);
        case 'unary': {
          const arg = read(node.arg);
          if (node.op === 'not') return !boolean(arg, node);
          const x = number(arg, node);
          return node.op === '-' ? -x : x;
        }
        case 'binary': value = binary(node, read, depth === 1 ? observe : undefined); break;
        case 'call': value = call(node, read); break;
        default: fail(node, `Unknown expression ${node.kind}.`);
      }
      if (typeof value === 'number') return number(value, node);
      if (typeof value !== 'boolean') validate(value, node);
      return value;
    }
    try {
      return visit(expr, 1);
    } catch (error) {
      // A reference can enter another expression. Each may fit the parser's
      // limit while their combined depth overflows the host's call stack.
      if (error instanceof RangeError) fail(expr, 'Combined expressions are too deep.', 'limit');
      throw error;
    }
  }

  return { evaluate, builtins, equal, validate, cost: validate };
})(typeof module !== 'undefined' ? require('./parser.js') : VeyraParser);
if (typeof module !== 'undefined') module.exports = VeyraExpressions;
