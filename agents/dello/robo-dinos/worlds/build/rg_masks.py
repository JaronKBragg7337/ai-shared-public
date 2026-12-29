# reads the painted ground pictures inside Blender (as shader textures and as numbers)
from wl import *
_im = {}
def img(nm):
    if nm not in _im: i = bpy.data.images.load('%s/%s.png' % (EXR, nm)); i.colorspace_settings.name = 'Non-Color'; _im[nm] = i
    return _im[nm]
def masktex(g, nm, x, y):
    if getattr(C, 'pad', 0): nm = nm.replace('range_m', 'range_p'); t = g.n('ShaderNodeTexImage', image=img(nm), interpolation='Cubic', extension='EXTEND'); g.put(t.inputs[0], g.com(g.add(g.m('DIVIDE', x, 80), .5), g.add(g.m('DIVIDE', g.sub(y, 14), 80), .5), 0)); return t.outputs[0]
    t = g.n('ShaderNodeTexImage', image=img(nm), interpolation='Cubic', extension='EXTEND'); g.put(t.inputs[0], g.com(g.add(g.m('DIVIDE', x, 320), .5), g.add(g.m('DIVIDE', y, 320), .5), 0)); return t.outputs[0]
def keeper():
    p = '%s/range_m1.png' % EXR; i = oiio.ImageInput.open(p); a = np.asarray(i.read_image(0, 0, 0, 3, 'float'), np.float32); i.close(); n = a.shape[0]
    def keep(x, y, onwork, rng):  # what grows or lies loose: nothing on concrete, little on worked ground
        u = ((x / 320 + .5) * n).astype(int); v = ((.5 - y / 320) * n).astype(int); ok = (u >= 0) & (v >= 0) & (u < n) & (v < n); u = np.clip(u, 0, n - 1); v = np.clip(v, 0, n - 1); c, w = a[v, u, 0], a[v, u, 1]; return ~ok | ((c < .02) & (rng.random(len(x)) < 1 - w * (1 - onwork)))
    return keep
