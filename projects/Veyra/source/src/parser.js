// The browser build concatenates this module with the same runtime used by Node.
const VeyraParser = (() => {
  'use strict';

  const MAX_SOURCE = 200_000;
  const MAX_TOKENS = 32_000;
  const MAX_DEPTH = 128;
  const reserved = new Set('input pick from keep best show true false and or not'.split(' '));

  class VeyraError extends Error {
    constructor(message, loc, code = 'syntax') {
      super(message);
      this.name = 'VeyraError';
      this.line = loc.line;
      this.col = loc.col;
      this.code = code;
    }
  }

  function lex(source) {
    const tokens = [];
    let line = 1, col = 1, depth = 0;
    if (typeof source !== 'string') throw new VeyraError('Expected source text.', {line, col});
    if (source.length > MAX_SOURCE) {
      throw new VeyraError('Program exceeds ' + MAX_SOURCE + ' characters.', {line, col}, 'limit');
    }

    // Sticky matching makes unknown characters errors instead of silently skipping them.
    const pattern = /[ \t\f\v\uFEFF]+|#[^\r\n]*|\r\n?|\n|[a-zA-Z_]\w*|(?:\d+(?:\.\d+)?|\.\d+)(?:[eE][+-]?\d+)?|"(?:[^"\\\r\n]|\\[^\r\n])*"|==|!=|<=|>=|[+\-*/%()[\]{}=,:.<>]/y;
    while (pattern.lastIndex < source.length) {
      const start = pattern.lastIndex;
      const match = pattern.exec(source);
      if (!match) {
        const message = source[start] === '"' ? 'Unterminated string.' :
          'Unexpected character ' + JSON.stringify(source[start]) + '.';
        throw new VeyraError(message, {line, col});
      }
      const text = match[0];
      const token = {text, line, col, type: text};
      col += text.length;
      if (/^[ \t\f\v\uFEFF#]/.test(text)) continue;
      if (text[0] === '\n' || text[0] === '\r') {
        line++;
        col = 1;
        if (depth || !tokens.length || tokens[tokens.length - 1].type === 'newline') continue;
        token.type = 'newline';
      } else if (/^[a-zA-Z_]/.test(text)) {
        token.type = 'name';
      } else if (text[0] === '"') {
        token.type = 'literal';
        try {
          token.value = JSON.parse(text);
        } catch {
          throw new VeyraError('Invalid string. Use JSON-style escapes.', token);
        }
      } else if (/^\d|^\.\d/.test(text)) {
        token.type = 'literal';
        token.value = Number(text);
        if (!Number.isFinite(token.value)) throw new VeyraError('Expected a finite number.', token);
      } else if ('([{'.includes(text)) {
        depth++;
      } else if (')]}'.includes(text)) {
        depth--;
      }
      if (tokens.length >= MAX_TOKENS) {
        throw new VeyraError('Program exceeds ' + MAX_TOKENS + ' tokens.', token, 'limit');
      }
      tokens.push(token);
    }
    tokens.push({type: 'end', text: '', line, col});
    return tokens;
  }

  // Higher numbers bind more tightly. 'not' binds between 'and' and comparisons.
  const precedence = new Map([
    ['or', 1], ['and', 2],
    ['==', 4], ['!=', 4], ['<', 4], ['<=', 4], ['>', 4], ['>=', 4],
    ['+', 5], ['-', 5], ['*', 6], ['/', 6], ['%', 6]
  ]);

  function parse(source) {
    const tokens = lex(source);
    let pos = 0, nesting = 0;
    const peek = () => tokens[pos];
    const next = () => tokens[pos++];
    const take = text => peek().text === text && next();

    function expect(text) {
      if (!take(text)) throw new VeyraError("Expected '" + text + "'.", peek());
    }

    function identifier(field = false) {
      const token = peek();
      if (token.type !== 'name') throw new VeyraError('Expected a name.', token);
      if (!field && reserved.has(token.text)) {
        throw new VeyraError("'" + token.text + "' is a reserved word.", token);
      }
      return next().text;
    }

    // Bound the resulting tree separately from parser recursion. Long runs of
    // left-associative operators or field accesses can otherwise overflow evaluators.
    const depths = new WeakMap();
    function node(kind, loc, fields, children = []) {
      let depth = 1;
      for (const child of children) depth = Math.max(depth, depths.get(child) + 1);
      if (depth > MAX_DEPTH) throw new VeyraError('Expression is too deep.', loc, 'limit');
      const result = {kind, line: loc.line, col: loc.col, ...fields};
      depths.set(result, depth);
      return result;
    }

    function sequence(close, readItem) {
      const items = [];
      while (peek().text !== close) {
        items.push(readItem());
        if (!take(',')) break;
      }
      expect(close);
      return items;
    }

    function primary() {
      const token = peek();
      if (take('(')) {
        const value = expression();
        expect(')');
        return value;
      }
      if (take('[')) {
        const items = sequence(']', expression);
        return node('list', token, {items}, items);
      }
      if (take('{')) {
        const keys = new Set();
        const entries = sequence('}', () => {
          const field = peek();
          const key = identifier(true);
          if (keys.has(key)) throw new VeyraError("Duplicate field '" + key + "'.", field);
          keys.add(key);
          expect(':');
          return [key, expression()];
        });
        return node('record', token, {entries}, entries.map(entry => entry[1]));
      }
      if (token.type === 'literal') return node('literal', token, {value: next().value});
      if (take('true') || take('false')) return node('literal', token, {value: token.text === 'true'});
      if (token.type !== 'name') throw new VeyraError('Expected an expression.', token);
      const name = identifier();
      if (take('(')) {
        const args = sequence(')', expression);
        return node('call', token, {name, args}, args);
      }
      return node('ref', token, {name});
    }

    function expression(min = 1) {
      const token = peek();
      if (++nesting > MAX_DEPTH) throw new VeyraError('Expression is too deep.', token, 'limit');
      let left;
      if (take('-') || take('+') || (min <= 3 && take('not'))) {
        const op = token.text;
        const arg = expression(op === 'not' ? 3 : 7);
        left = node('unary', token, {op, arg}, [arg]);
      } else {
        left = primary();
        while (peek().text === '.' || peek().text === '[') {
          const access = next();
          let key;
          if (access.text === '.') {
            key = node('literal', peek(), {value: identifier(true)});
          } else {
            key = expression();
            expect(']');
          }
          left = node('get', access, {base: left, key}, [left, key]);
        }
      }
      let compared = false;
      while (precedence.get(peek().text) >= min) {
        const operator = next();
        const op = operator.text;
        const priority = precedence.get(op);
        if (priority === 4) {
          if (compared) throw new VeyraError("Use 'and' between separate comparisons.", operator);
          compared = true;
        }
        const right = expression(priority + 1);
        left = node('binary', operator, {op, left, right}, [left, right]);
      }
      nesting--;
      return left;
    }

    function statement() {
      const {line, col} = peek();
      if (take('keep')) return {kind: 'keep', line, col, expr: expression()};
      if (take('best')) {
        const exprs = [expression()];
        while (take(',')) exprs.push(expression());
        return {kind: 'best', line, col, exprs};
      }
      if (take('show')) {
        const names = [identifier()];
        while (take(',')) names.push(identifier());
        return {kind: 'show', line, col, names};
      }
      const kind = take('input') ? 'input' : take('pick') ? 'pick' : 'let';
      const name = identifier();
      expect(kind === 'pick' ? 'from' : '=');
      return {kind, line, col, name, expr: expression()};
    }

    const statements = [];
    while (peek().type !== 'end') {
      statements.push(statement());
      if (peek().type === 'newline') next();
      else if (peek().type !== 'end') {
        throw new VeyraError("Expected end of line." +
          (peek().text === '=' ? " Use '==' to compare values." : ''), peek());
      }
    }
    return statements;
  }

  return {parse, VeyraError};
})();
if (typeof module !== 'undefined') module.exports = VeyraParser;
