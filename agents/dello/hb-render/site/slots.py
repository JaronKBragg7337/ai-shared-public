"""How many storage buffers each compute step really uses (what a phone counts).  python slots.py <file.wgsl> [older.wgsl]"""
import re,sys
def slots(p):
    s=re.sub(r'//[^\n]*','',open(p,encoding='utf8').read()); G=dict(re.findall(r'@binding\(\d+\)\s*var<storage[^>]*>\s*(\w+)',s) and [(n,1) for n in re.findall(r'@binding\(\d+\)\s*var<storage[^>]*>\s*(\w+)',s)]); F={}
    for m in re.finditer(r'((?:@\w+(?:\([^)]*\))?\s*)*)fn\s+(\w+)\s*\(',s):
        i=s.index('{',m.end()); d=0; j=i
        while True:
            d+=(s[j]=='{')-(s[j]=='}'); j+=1
            if d==0: break
        F[m[2]]=('@compute' in m[1],set(re.findall(r'\b\w+\b',s[m.end():j])))
    def use(f,seen):
        if f in seen: return set()
        seen.add(f); w=F[f][1]; r={g for g in G if g in w}
        for h in F:
            if h in w: r|=use(h,seen)
        return r
    return {f:use(f,set()) for f in F if F[f][0]}
a=slots(sys.argv[1]); b=slots(sys.argv[2]) if len(sys.argv)>2 else {}
for f in a: print(f'{f:18s} {len(a[f]):2d}  was {len(b[f]) if f in b else "-"}  {"new: "+",".join(sorted(a[f]-b[f])) if f in b and a[f]-b[f] else ""}')
