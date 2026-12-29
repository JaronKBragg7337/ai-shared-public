# reads a glb without Blender: names, pictures, sizes, and whether everything the brief asks for is there. python glbinfo.py file.glb
import sys, json, struct; from layout import *
p = sys.argv[1]; b = open(p, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; J = json.loads(b[20:20 + n]); N = {q['name']: q for q in J['nodes']}; bad = 0
tri = lambda q: sum(J['accessors'][r['indices']]['count'] // 3 for r in J['meshes'][q['mesh']]['primitives']) if 'mesh' in q else 0
for i in IDS:
    k = [q for q in N if q.startswith('f_%s__' % i)]; miss = [q for q in ('b_' + i, 'r_' + i, 'f_' + i) if q not in N]; ch = [q for q in ('d_' + i,) if q in N]; X = [f for f in fronts() if f['id'] == i][0]; far = [q for q in k if math.hypot(N[q].get('translation', [0, 0, 0])[0] - X['x'], N[q].get('translation', [0, 0, 0])[2] - X['z']) > 5]
    if miss or not 6 <= len(k) <= 10 or not ch or far: print('!!', i, 'missing', miss, 'pieces', len(k), 'door', ch, 'pieces far from the front', far); bad += 1
    print('%-9s shell %5d roof %5d front %4d pieces %d (%d) door %s' % (i, tri(N.get('b_' + i, {})), tri(N.get('r_' + i, {})), tri(N.get('f_' + i, {})), len(k), sum(tri(N[q]) for q in k), ch))
o = {q: tri(N[q]) for q in N if q.startswith('o_')}; print(o); bv = J['bufferViews']; im = [(q.get('name'), bv[q['bufferView']]['byteLength'] // 1024) for q in J.get('images', [])]; print(len(im), 'pictures', sum(q[1] for q in im), 'KB', im); print('triangles', sum(tri(q) for q in J['nodes']), 'whole only', sum(tri(q) for q in J['nodes'] if '__' not in q['name']), 'file %.1f MB' % (len(b) / 1048576), 'materials', len(J['materials']), 'extensions', J.get('extensionsUsed'), 'PROBLEMS', bad)
