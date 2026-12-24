# 12/23: the first Last Light people again, with their open collars closed. Same ids, same rows: the crew get the dark neck of the new ones, the others a plain tee under the collar and a collar with a real inside.
from p_crew import *
import m_tee
TEES={'crew_crossed_far':dict(yf=1.572,yb=1.600,bot=1.22,cx=0,cz=-.066),'marshal_stand':dict(yf=1.500,yb=1.530,bot=1.17,cx=.018,cz=-.048),'marshal_kneel':dict(yf=1.045,yb=1.085,bot=.74,cx=0,cz=.048),'person_rail_far':dict(yf=1.452,yb=1.50,bot=1.30,cx=0,cz=-.145)}
INS={'crew_crossed_far':(0,-.066,1.40),'marshal_stand':(.018,-.048,1.34),'marshal_kneel':(0,.062,.88),'person_rail_far':(0,-.145,1.36),'person_stand_far':(0,-.085,1.14)}
def mid(obs): lo,hi=bounds(obs); return float(lo[1]+hi[1])/2
def collar(node,off=.0006):
    """the collar gets an inside: the same cloth turned round, a hair further in. The crossed-arms man's neck is also drawn in where it came through the back of his collar"""
    cx,cz,lo=INS[node]
    def f(obs):
        bpy.context.view_layer.update(); node in ('crew_crossed_far','marshal_stand','marshal_kneel') and [tidy(o,True) for o in obs]; bpy.context.view_layer.update(); ym=mid(obs); n=0
        for o in obs:
            M=o.matrix_world; I=M.inverted(); me=o.data; t=[m.name.split('.')[0]=='tint' for m in me.materials]
            if node=='crew_crossed_far':
                skin={v for p in me.polygons if not t[p.material_index] for v in p.vertices}-{v for p in me.polygons if t[p.material_index] for v in p.vertices}
                for i in skin:
                    w=<email>[i].co; z=ym-w.y
                    if 1.50<w.z<1.592 and z<cz-.01 and abs(w.x)<.12: me.vertices[i].co=I@Vector((cx+(w.x-cx)*.84,ym-(cz+(z-cz)*.84),w.z))
            bm=bmesh.new(); bm.from_mesh(me); F=[]
            for q in bm.faces:
                c=<email>_center_median()
                if t[q.material_index] and c.z>lo and math.hypot(c.x-cx,ym-c.y-cz)<.17: F.append(q)
            if F:
                d=bmesh.ops.duplicate(bm,geom=F); N=[g for g in d['geom'] if isinstance(g,bmesh.types.BMFace)]; bmesh.ops.reverse_faces(bm,faces=N); bm.normal_update(); k=max(1e-9,M.to_scale().x)
                for v in {v for q in N for v in q.verts}: v.co+=v.normal*(off/k)
                n+=len(N)
            bm.to_mesh(me); bm.free(); me.update()
        print('NOTE collar inside',node,n)
    return f
def tee(node,col,more=None):
    def f(obs):
        ym=mid(obs); V=m_tee.tee(node,**TEES[node]); r,n=V.shape[:2]; bm=bmesh.new(); B=[[bm.verts.new((p[0],ym-p[2],p[1])) for p in row] for row in V]
        for a,b in zip(B,B[1:]):
            for i in range(n): bm.faces.new((a[i],b[i],b[(i+1)%n],a[(i+1)%n]))
        [setattr(q,'smooth',True) for q in bm.faces]; bmesh.ops.triangulate(bm,faces=bm.faces); me=bpy.data.meshes.new('tee'); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('tee',me); bpy.context.scene.collection.objects.link(o); me.materials.append(cloth('teecloth',col,dirt=.1)); print('NOTE tee',node,len(me.polygons)); return [o,*(more(obs) if more else ())]
    return f
DARK,GREY,WHITE=(.030,.031,.035),(.36,.355,.34),(.58,.57,.53); Q=dict(alpha=True)
if __name__=='__main__':
    run({'lastlight-crew-kneel':rig('kneel','prop_gun',pre=neck,tm=7500),'lastlight-crew-fuel':rig('fuel','prop_can',pre=neck,tm=7500),'lastlight-crew-walk':rig('walk_a',view=(-1.3,-1.2,.25),pre=neck,tm=7500),
     'lastlight-crew-crossed':still('crew_crossed_far',pre=collar('crew_crossed_far'),extra=tee('crew_crossed_far',DARK),tm=8000,**Q),
     'lastlight-marshal-stand':marshal('marshal_stand',(-.3,-1.6,.2),(-.195,-.040,.84),col=((.85,.60,.02),),out=(-.42,-.42,.75),pre=collar('marshal_stand'),extra=tee('marshal_stand',GREY),fin=dict(tm=9000,**Q)),
     'lastlight-marshal-kneel':marshal('marshal_kneel',(-.5,-1.5,.3),(-.147,-.560,.632),checker=True,col=((.86,.85,.80),),out=(-.30,-.30,.9),pre=collar('marshal_kneel'),extra=tee('marshal_kneel',GREY),fin=dict(tm=9000,**Q)),
     'lastlight-spectator-rail':still('person_rail_far',c1=(.95,.92,.85),pre=collar('person_rail_far'),extra=tee('person_rail_far',WHITE,rail_piece),tm=8000,**Q),
     'lastlight-spectator':still('person_stand_far',view=(-.5,-1.6,.2),legs=True,c1=(.92,.92,.95),pre=collar('person_stand_far'),tm=8000,**Q)})
