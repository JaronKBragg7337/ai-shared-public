# a quick look at the two faces with no hair: blender -b --python faces.py -- nora miles
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from folk import *
for who in sys.argv[sys.argv.index('--') + 1:]:
    sc = start(); S, body, rig, P, H, T, TG = human(who); sk = ROOT + '/out/%s_skin.png' % who; sk = sk if os.path.exists(sk) else [PACK + 'skins/%s/%s' % (S['skin'], f) for f in os.listdir(PACK + 'skins/' + S['skin']) if 'diffuse' in f][0]
    dress(body, mat('skin', rough=.46, image=tex(sk), sss=1, Specular_IOR_Level=.42)); im = lambda k: next(n.image for m in P[k].data.materials for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image and 'normal' not in n.image.name)
    dress(P['brow'], mat('brow', rough=.8, image=im('brow'), alpha=True)); dress(P['lash'], mat('lash', rough=.8, image=im('lash'), alpha=True)); dress(P['eyes'], mat('eyes', rough=.06, image=im('eyes')))
    for o in [body, *P.values()]:
        for p in o.data.polygons: p.use_smooth = True
    a, b = eyes_of(P['eyes']); e = (Vector(a) + Vector(b)) / 2; print(who, 'EYES', a, b, 'verts', len(body.data.vertices), [m.name + ':' + m.type for m in body.modifiers]); 
    for m in body.modifiers:
        if m.type == 'MASK': m.show_render = True
    s = body.modifiers.new('ss', 'SUBSURF'); s.levels = s.render_levels = 1
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.55, .62, .72, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .35
    area(e + Vector((-.9, -1.3, .7)), e, 22, .7, (1, .93, .84)); area(e + Vector((1.2, -.9, .2)), e, 6, 1.0, (.85, .92, 1)); area(e + Vector((.5, 1.0, .8)), e, 14, .5)
    c = e + Vector((0, 0, -.03)); shoot(ROOT + '/out/face_%s_f.png' % who, c + Vector((0, -1.6, .0)), c, 150, 420, 540); shoot(ROOT + '/out/face_%s_q.png' % who, c + Vector((.95, -1.3, .05)), c, 150, 420, 540)
