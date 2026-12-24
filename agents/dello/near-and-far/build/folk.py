# Near and Far: Nora and Miles, from CC0 MakeHuman parts plus our own shaping. Shared by every step that needs them.
import bpy, sys, os, math, numpy as np
from mathutils import Vector, Matrix
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PACK = 'C:/Users/lilli/Projects/race-team/game/assets/src/makehuman/pack/'
LR = lambda d: {k.replace('*', s): v for k, v in d.items() for s in (('l', 'r') if '*' in k else ('',))}
WHO = {
 'nora': dict(macro=dict(gender=0., age=.545, muscle=.52, weight=.50, height=.50, proportions=.62, cupsize=.42, firmness=.6), race=dict(asian=.26, caucasian=.38, african=.36), skin='young_asian_female', brow='eyebrow010', lash='eyelashes02',
  shape=LR({'head/head-oval': .40, 'head/head-diamond': .12, 'head/head-scale-depth-incr': .10, 'forehead/forehead-scale-vert-decr': .15, '*': 0} | {'cheek/*-cheek-bones-incr': .55, 'cheek/*-cheek-volume-incr': .10, 'cheek/*-cheek-inner-decr': .15, 'chin/chin-width-decr': .25, 'chin/chin-prominent-incr': .12, 'chin/chin-height-decr': .10,
   'nose/nose-width1-decr': .10, 'nose/nose-width3-incr': .22, 'nose/nose-point-width-incr': .15, 'nose/nose-hump-decr': .20, 'nose/nose-base-up': .15, 'nose/nose-scale-vert-decr': .15, 'mouth/mouth-upperlip-volume-incr': .35, 'mouth/mouth-lowerlip-volume-incr': .40, 'mouth/mouth-upperlip-height-incr': .20, 'mouth/mouth-lowerlip-height-incr': .20, 'mouth/mouth-cupidsbow-incr': .30, 'mouth/mouth-angles-up': .30, 'mouth/mouth-scale-horiz-incr': .22, 'mouth/mouth-dimples-in': .25,
   'eyes/*-eye-corner2-up': .22, 'eyes/*-eye-height2-incr': .15, 'eyes/*-eye-scale-incr': .10, 'eyes/*-eye-bag-decr': .35, 'eyes/*-eye-eyefold-up': .15}),
  asym=dict(jaw=.0012, brow=.0010, mouth=.0008), iris=(.17, .085, .035)),
 'miles': dict(macro=dict(gender=1., age=.66, muscle=.55, weight=.53, height=.52, proportions=.55, cupsize=.5, firmness=.5), race=dict(asian=.12, caucasian=.76, african=.12), skin='middleage_caucasian_male', brow='eyebrow008', lash='eyelashes01',
  shape=LR({'head/head-rectangular': .30, 'head/head-oval': .15, 'head/head-scale-vert-incr': .06, 'forehead/forehead-temple-decr': .15, 'cheek/*-cheek-bones-incr': .22, 'cheek/*-cheek-volume-decr': .15, 'chin/chin-width-incr': .10, 'chin/chin-prominent-incr': .25, 'chin/chin-height-incr': .10, 'chin/chin-bones-incr': .15,
   'nose/nose-hump-incr': .22, 'nose/nose-scale-vert-incr': .15, 'nose/nose-width2-incr': .10, 'nose/nose-point-width-incr': .25, 'nose/nose-volume-incr': .12, 'mouth/mouth-lowerlip-volume-incr': .15, 'mouth/mouth-scale-horiz-incr': .20, 'mouth/mouth-laugh-lines-in': .35, 'mouth/mouth-angles-up': .22, 'eyes/*-eye-eyefold-down': .30, 'eyes/*-eye-bag-incr': .18, 'eyes/*-eye-corner2-down': .15, 'eyes/*-eye-height2-incr': .10, 'ears/*-ear-scale-incr': .10}),
  asym=dict(jaw=-.0014, brow=-.0012, mouth=-.0008), iris=(.10, .15, .13)) }
def start(engine=True):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb'); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'OPTIX'; pr.get_devices()
    for d in pr.devices: d.use = d.type != 'CPU'
    sc.cycles.device = 'GPU'; sc.cycles.use_denoising = True; sc.cycles.denoiser = 'OPTIX'; sc.view_settings.view_transform = 'AgX'; return sc
def human(who, clothes=()):
    from bl_ext.user_default.mpfb.services.humanservice import HumanService as H
    from bl_ext.user_default.mpfb.services.targetservice import TargetService as T
    import bl_ext.user_default.mpfb as mp
    TG = os.path.dirname(mp.__file__) + '/data/targets/'; S = WHO[who]; md = T.get_default_macro_info_dict(); md.update(S['macro']); md['race'] = S['race']
    body = H.create_human(scale=.1, macro_detail_dict=md); rig = H.add_builtin_rig(body, 'game_engine')
    for n, w in S['shape'].items():
        p = TG + n + '.target.gz'
        if not w: continue
        if os.path.exists(p): T.load_target(body, p, weight=w)
        else: print('NO TARGET', n)
    add = lambda kind, n, t, sub=None: H.add_mhclo_asset(PACK + '%s/%s/%s.mhclo' % (kind, sub or n, n), body, asset_type=t, subdiv_levels=0, material_type='GAMEENGINE')
    parts = dict(eyes=add('eyes', 'high-poly', 'Eyes'), teeth=add('teeth', 'teeth_base', 'Teeth', 'teeth_base'), tongue=add('tongue', 'tongue01', 'Tongue'), brow=add('eyebrows', S['brow'], 'Eyebrows'), lash=add('eyelashes', S['lash'], 'Eyelashes'))
    for k, n in clothes: parts[k] = add('clothes', n, 'Clothes')
    bpy.context.view_layer.update(); return S, body, rig, parts, H, T, TG
def tex(path, srgb=True):
    im = bpy.data.images.load(path, check_existing=True); im.colorspace_settings.name = 'sRGB' if srgb else 'Non-Color'; return im
def mat(name, color=(.5, .5, .5), rough=.5, image=None, alpha=False, sss=0, **kw):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*color, 1); b.inputs['Roughness'].default_value = rough
    if image: t = nt.nodes.new('ShaderNodeTexImage'); t.image = image; nt.links.new(t.outputs[0], b.inputs['Base Color']); alpha and nt.links.new(t.outputs[1], b.inputs['Alpha'])
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (1, .36, .18); b.inputs['Subsurface Scale'].default_value = .0065
    for k, v in kw.items(): b.inputs[k.replace('_', ' ')].default_value = v
    return m
def dress(o, m): o.data.materials.clear(); o.data.materials.append(m)
def area(loc, at, w, size, col=(1, 1, 1), size2=None):
    d = bpy.data.lights.new('l', 'AREA'); d.shape = 'RECTANGLE'; d.size = size; d.size_y = size2 or size; d.energy = w; d.color = col; o = bpy.data.objects.new('l', d); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(at) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def eyes_of(o):
    P = np.array([o.matrix_world @ v.co for v in o.data.vertices]); L, R = P[P[:, 0] > 0], P[P[:, 0] < 0]; return (L.min(0) + L.max(0)) / 2, (R.min(0) + R.max(0)) / 2
def shoot(path, cam, at, lens, w, h, samples=48):
    sc = bpy.context.scene; d = bpy.data.cameras.new('c'); d.lens = lens; d.sensor_width = 36; o = bpy.data.objects.new('c', d); sc.collection.objects.link(o); o.location = cam; o.rotation_euler = (Vector(at) - Vector(cam)).to_track_quat('-Z', 'Y').to_euler(); sc.camera = o; sc.render.resolution_x, sc.render.resolution_y = w, h; sc.cycles.samples = samples; sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = path; bpy.ops.render.render(write_still=True)
