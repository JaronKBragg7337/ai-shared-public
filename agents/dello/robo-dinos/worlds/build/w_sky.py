# the clear sky for one world (clouds.py puts the clouds in). do=sky sky=<kind>
from nat import *
import importlib.util
def build(C):
    sp = importlib.util.spec_from_file_location('clouds', HERE + '/clouds.py'); cl = importlib.util.module_from_spec(sp); sp.loader.exec_module(cl); kn = arg('sky', 'plain'); k = cl.KINDS[kn]; C.id = 'sky0_' + kn; C.name = C.id; C.target = .25
    def sky(g, dirn, D):
        t = g.n('ShaderNodeTexSky', sky_type='MULTIPLE_SCATTERING', sun_disc=False, sun_elevation=math.radians(k['el']), sun_rotation=math.radians(k['az']), altitude=300, air_density=1.0, aerosol_density=k.get('dust', 1.6), ozone_density=1.0); return t.outputs[0]
    world(sky); mesh('g', [(-9e4, -9e4, 0), (9e4, -9e4, 0), (9e4, 9e4, 0), (-9e4, 9e4, 0)], [(0, 1, 2, 3)], flat('g', (.22, .19, .14)), 'GROUND')
