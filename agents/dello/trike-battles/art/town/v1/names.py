# catches misspelled or missing names before a run has to wait in line for them. python names.py
import ast, builtins, sys, os
H = os.path.dirname(os.path.abspath(__file__)); D = {}
def defs(m):
    if m in D: return D[m]
    p = H + '/' + m + '.py'
    if not os.path.exists(p): D[m] = set(); return D[m]
    D[m] = set(); t = ast.parse(open(p, encoding='utf8').read()); o = set()
    for n in ast.walk(t):
        if isinstance(n, ast.ImportFrom): o |= defs(n.module) if n.names[0].name == '*' else {a.asname or a.name for a in n.names}
        elif isinstance(n, ast.Import): o |= {(a.asname or a.name).split('.')[0] for a in n.names}
        elif isinstance(n, (ast.FunctionDef, ast.ClassDef)): o.add(n.name)
        elif isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store): o.add(n.id)
    D[m] = o; return o
for m in sys.argv[1:] or ['surf', 'kit', 'furn', 'bld', 'env', 'ground', 'outside', 'rocks', 'bake', 'export', 'gshot', 'check', 'run', 'fit', 'layout']:
    t = ast.parse(open(H + '/' + m + '.py', encoding='utf8').read()); ok = defs(m) | set(dir(builtins)) | {'__file__', '__name__'}
    for n in ast.walk(t):
        if isinstance(n, (ast.FunctionDef, ast.Lambda)): ok |= {a.arg for a in n.args.args + n.args.kwonlyargs + ([n.args.vararg] if n.args.vararg else []) + ([n.args.kwarg] if n.args.kwarg else [])}
        if isinstance(n, ast.ExceptHandler) and n.name: ok.add(n.name)
    bad = {}; [bad.setdefault(n.id, n.lineno) for n in ast.walk(t) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load) and n.id not in ok]; print(m, bad or 'fine')
