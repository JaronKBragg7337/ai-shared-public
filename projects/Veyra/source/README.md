# Veyra 0.1

Veyra is an experimental language for decisions over a finite set of choices. Write down what can vary, what must be true and how to rank the answers. The interpreter searches the combinations, explains rejected choices and reuses calculations when inputs change.

It combines ideas from constraint programming, declarative dataflow and incremental computation. The syntax and implementation are original to this prototype. It runs in JavaScript on a CPU.

## Try it in a browser

Open **dist/index.html** in a modern browser. All code and examples are inside the file. No build, model account or network connection is needed.

1. In **AI model router**, select the cell for Atlas with two passes. It costs 14 and the budget is 12.
2. Set **budget** to 14. Two Atlas passes now win with a quality score of 93. Open **Execution trace** to see which calculations were reused.
3. Change `best quality, -cost` to `best -cost, quality` and press **Run**. The cheapest option wins, using quality to break ties.
4. The example title opens a menu. Try **Glyph matching** or choose **New program**. **Save .vey** downloads your current source. Paste saved source into the editor to run it again.

All four demos use invented data. The router makes a selection locally and never calls a model. Glyph matching uses cosine similarity between feature counts. A close shape match supplies no evidence about a symbol's meaning. The intent classifier uses hand-written weights, so the displayed confidence is an illustrative softmax score.

## A complete program

```text
input limit = 7
pick size from [2, 4, 6]
cost = size * 2
keep cost <= limit
best size
show size, cost
```

Only size 2 fits. At a limit of 8 the answer becomes size 4. The same code handles both situations.

| Form | Meaning |
| --- | --- |
| `input limit = 7` | Declare an external value and a default. A default is an expression without references. |
| `pick size from [2, 4, 6]` | Choose from a nonempty list. List expressions can depend on inputs and other facts independent of picks. |
| `cost = size * 2` | Define one immutable fact. Forward references work. Cycles and duplicate definitions are errors. |
| `keep cost <= limit` | Require a boolean. Each combination is counted against the first rule it fails, in source order. |
| `best score, -cost` | Maximize the first number, then the next to break ties. A negative goal minimizes a quantity. |
| `show size, cost` | Return named values for the winner. Exactly one show statement is required. |

Without `best`, the first valid combination wins. Ties use the same order, with the first pick changing slowest. Without picks, the program is a calculation with one possible outcome. A search with no valid choice returns `ok: false` and `output: null`. An error in a calculation stops the run. Use an earlier rule or a lazy expression to guard undefined calculations.

### Expressions

Statements end at a newline. Lists, calls, groups and records may span lines inside delimiters. Comments begin with `#`. Identifiers are case-sensitive ASCII letters, digits and underscores, starting with a letter or underscore.

| Values and operations | Examples |
| --- | --- |
| Finite double-precision numbers, booleans and JSON strings | `1.25`, `2e3`, `true`, `false`, `"Luna"` |
| Lists and records | `[2, 4, 6][0]`, `{fee: 3}.fee`, `item["fee"]` |
| Arithmetic and string concatenation | `+ - * / %`, `"a" + "b"` |
| Structural equality, comparisons and boolean logic | `== != < <= > >=`, `and or not` |
| Lazy branching | `if(x == 0, 0, 10 / x)` |
| Math and collections | `min`, `max`, `abs`, `floor`, `ceil`, `round`, `sqrt`, `len`, `sum`, `mean` |
| Vector and scoring functions | `dot(a,b)`, `cosine(a,b)`, `softmax(scores)`, `argmax(scores)`, `sigmoid(x)` |

List indices start at zero. Boolean operators short-circuit. Numeric functions require finite numbers. Vector arguments must have matching lengths for dot and cosine. Zero vectors have no cosine similarity. Argmax returns the first index with the largest value.

In the playground, a simple one-line number or list of up to six numbers can be edited from **Inputs**. A comment like `# [arcs, lines, dots]` immediately above a list input labels its controls. The decision map displays the first goal rounded for readability. **JSON** shows the unrounded values.

## Command line

Use Node.js 18 or newer. There are no third-party packages to install. Run these commands from the folder containing this README.

```sh
node bin/veyra.js examples/router.vey --explain
node bin/veyra.js examples/router.vey --set budget=14 --json
node bin/veyra.js examples/intent.vey --set 'words=[0,2,1]'
printf '%s\n' '{"budget":12}' '{"budget":14}' | node bin/veyra.js examples/router.vey --stream
```

`--set` accepts a name and JSON value. Use `-` as the file to read source from standard input. With `--stream`, provide a file and send one JSON object per input line. Each line starts from program defaults plus any command-line overrides. The session keeps the computation cache. Errors include row numbers and subsequent requests continue. Exit codes are 0 for success, 2 for any no-match and 1 for any error.

## Use Veyra from a Node program

```js
const {readFileSync} = require('node:fs')
const {compile} = require('.')
const session = compile(readFileSync('examples/router.vey', 'utf8'))

const first = session.run({}, {sample: 12, explain: true})
console.log(first.output)        // Luna, 3 passes, cost 12, quality 89
console.log(first.rows[9].test)  // 14 <= 12

const next = session.run({budget: 14})
console.log(next.output)         // Atlas, 2 passes, cost 14, quality 93
console.log(next.trace)          // no new cost calculations
```

`session.defaults` contains immutable default values. Pass plain JSON-compatible data without nulls as overrides. Each result includes the output, winning choices, zero-based combination index, goals, counts, rules and trace. The optional sample flag includes all rows and the grid shape if the number of combinations fits the requested limit, capped at 256. With `explain: true`, a failed direct numeric comparison includes the substituted test. The browser requests up to 64 rows.

## How reuse works

The compiler determines which inputs and picks each fact, rule and goal can read. It keys a cached result by the indices of just those picks. Changing one input clears only caches that depend on it. All branches count as potential dependencies. A failed rule can skip an entire group of combinations before later picks are explored. Output-only expressions run for the winner.

For the router, running budget 12 then budget 14 in one session takes 16 new expression evaluations on the second request. Budget 14 from a fresh session takes 54. These counts cover pick lists, named facts, rules and goals. They exclude parsing, input handling, individual arithmetic operations and traversal. A cache hit can skip many nested operations.

Run `node benchmark.js` for a reproducible ranking example. It holds a query and 40 synthetic 128-dimensional vectors fixed across 12 budget changes. The script checks every answer against fresh Veyra sessions. The reused session computes 40 cosine similarities per sweep versus 300 with fresh sessions. It also reports the median time over nine sweeps, excluding compilation. Timing depends on the machine. Changing the query or candidate vectors can remove this benefit. The benchmark compares two Veyra usage patterns and establishes no speed advantage over other languages.

## Scope and limits

Veyra is a prototype for small ranking, inference and planning problems. It has no user-defined functions, loops, training engine, network access, GPU support or arbitrary host calls. Search time can grow as the product of list lengths. A session allows up to 32 picks, 100,000 combinations and 1,000,000 new expression evaluations per request. Caching stops admitting new entries at an estimated 16 MiB. The runtime also limits source size, nesting and value sizes. The browser stops long runs after five seconds. Use isolation and resource limits before accepting untrusted programs in a service.

## Project files

- `src/parser.js` tokenizes and parses the language.
- `src/expressions.js` implements the value rules, math and vector operations.
- `src/veyra.js` resolves dependencies, schedules search and manages reuse.
- `bin/veyra.js` provides the CLI. `examples/` contains editable programs.
- `web/` contains the playground and its worker. `node web/build.js` rebuilds the standalone page.
- `node --test` runs the test suite, including 75 comparisons with exhaustive enumeration.

> Credits: idea by Jaron Bragg; initial build by Astra 6.3 Ultra (OpenAI Codex cloud), 12/20/2026; hosted on the MSI and site by Claude.
