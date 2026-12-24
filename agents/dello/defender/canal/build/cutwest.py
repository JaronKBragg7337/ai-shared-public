# makes a house.js with the ground west of x=-30 cut off. python cutwest.py in out near|all
import sys
s=open(sys.argv[1],encoding='utf-8',newline='').read(); near=sys.argv[3]=='near'
F='''// West of x=-30 the ground belongs to Canal Street (js/canal.js): cut ours off there, so two grounds never lie on top of each other. Finds nothing to do in a model that already ends there.
function cutWest(G, X = -30) {
  G.updateMatrixWorld(true); const v = new THREE.Vector3();
  G.traverse(o => { const g = o.geometry; if (!o.isMesh || !g.index) return; const P = g.attributes.position, n = P.count, wx = new Float32Array(n), low = new Uint8Array(n); let any = false; for (let i = 0; i < n; i++) { v.fromBufferAttribute(P, i).applyMatrix4(o.matrixWorld); wx[i] = v.x; low[i] = v.y < -.5NEAR ? 1 : 0; if (low[i] && v.x < X - .01) any = true; } if (!any) return;
    const I = g.index.array, out = [], add = [], seen = new Map(), mid = (a, b) => { const k = a < b ? a + '_' + b : b + '_' + a; if (!seen.has(k)) { seen.set(k, n + add.length); add.push([a, b, (X - wx[a]) / (wx[b] - wx[a])]); } return seen.get(k); };
    for (let i = 0; i < I.length; i += 3) { const T = [I[i], I[i + 1], I[i + 2]]; if (!T.every(a => low[a]) || T.every(a => wx[a] >= X - .01)) { out.push(...T); continue; } const Q = []; for (let k = 0; k < 3; k++) { const a = T[k], b = T[(k + 1) % 3], A = wx[a] >= X, B = wx[b] >= X; if (A) Q.push(a); if (A !== B) Q.push(mid(a, b)); } for (let k = 1; k + 1 < Q.length; k++) out.push(Q[0], Q[k], Q[k + 1]); }
    for (const k in g.attributes) { const q = g.attributes[k], s = q.itemSize, r = new q.array.constructor((n + add.length) * s); r.set(q.array.subarray(0, n * s)); add.forEach(([a, b, t], j) => { for (let c = 0; c < s; c++) r[(n + j) * s + c] = q.array[a * s + c] + (q.array[b * s + c] - q.array[a * s + c]) * t; }); g.setAttribute(k, new THREE.BufferAttribute(r, s, q.normalized)); }
    g.setIndex(out); g.computeBoundingBox(); g.computeBoundingSphere(); });
}
'''.replace('NEAR',' && v.z < 31.37' if near else '')
nl='\r\n' if '\r\n' in s else '\n'; F=F.replace('\n',nl)
import re
if 'function cutWest' in s: a=s.index('// West of x=-30'); b=s.index('// doors: hinge side'); s=s[:a]+s[b:]
k='// doors: hinge side is in the shape itself.'; assert s.count(k)==1; s=s.replace(k,F+k)
k="node[o.name] = o; G.add(o); }"; assert s.count(k)==1
if "cutWest(G);" not in s: s=s.replace(k,k+" if (g === 'front') cutWest(G);")
open(sys.argv[2],'w',encoding='utf-8',newline='').write(s); print('ok',len(s))
