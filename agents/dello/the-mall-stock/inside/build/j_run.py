# runs the last inside pieces: look = front, back and close pictures, unbaked; make = the real files with shading worked out again after thinning
import i_common as IC, traceback; from i_common import *
CLOSE={}
def main(tag):
    a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['make']; mode=a[0]; ids=a[1:] or list(IC.THINGS)
    if mode!='look': [IC.THINGS[i][4].setdefault('crisp',40) for i in ids]; return IC.main(tag)
    bad=[]
    for id in ids:
        fn,view,zoom,tk,kw=IC.THINGS[id]; reset(); gpu(); stdmats(); random.seed(5); fs=[]
        try:
            obs=[o for o in fn() if o.type=='MESH']; bpy.context.view_layer.update(); IC.rk_materials()
            for i,(v,z) in enumerate(((view,zoom),((.8,1.4,.5),zoom*1.03),CLOSE.get(id,((.35,-1.6,.55),zoom*1.7)))): f=LOOK+'%s_%d.webp'%(id,i); shot(f,obs,v,z,res=440,samples=20,**tk); fs.append(f)
            IC.grid_sheet(fs,TMP+'/look_%s.jpg'%id,440,3); print('LOOKED',id,T3(obs),[round(float(v),2) for v in (boxes(obs)[1]-boxes(obs)[0])],flush=True)
        except Exception: traceback.print_exc(); bad.append(id)
    print('BAD',bad,flush=True)
