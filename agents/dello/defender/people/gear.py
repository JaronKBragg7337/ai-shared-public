# Our own clothes pieces, made to measure on each body: the robe, cardigans, uniforms, collars, ties, glasses, a brooch, pearls.
import math,numpy as np
from mathutils import Vector
from cast import hx
def dress(name,sp,G,e):
    K,rigid,plate,coin,star,panel,wrap,sheet,front_,around,Part,parts,ss,nrm,normals=[e[k] for k in 'K,rigid,plate,coin,star,panel,wrap,sheet,front_,around,Part,parts,ss,nrm,normals'.split(',')]
    cl,V,F,W,JP,BI,BONES,D=e['Cfull'],e['Cfull'].V,e['Cfull'].F,e['Cfull'].W,e['JP'],e['BI'],e['BONES'],e['D']; nz,wz,kz,cyy=e['nz'],e['wz'],e['kz'],e['cyy']; ce=V[F].mean(1); arm=W[:,[BI[b] for b in BONES if b.startswith(('upperarm','lowerarm','hand'))]].sum(1); gone=np.zeros(len(F),bool); top=cl.cls=='top'; J=lambda b:JP[BI[b]]; NB={}
    ed=np.unique(np.sort(np.r_[F[:,:2],F[:,1:],F[:,[2,0]]],1),axis=0); cnt=np.bincount(ed.ravel(),minlength=len(V))
    def smooth(P,n,k=.5,w=None):
        for _ in range(n):
            A=np.zeros_like(P); np.add.at(A,ed[:,0],P[ed[:,1]]); np.add.at(A,ed[:,1],P[ed[:,0]]); A/=np.maximum(cnt,1)[:,None]; P=P+(A-P)*(k if w is None else (k*w)[:,None])
        return P
    # the same corner of cloth is often stored twice along a seam: move those together
    key=np.round(V*2e4).astype(np.int64); _,wi=np.unique(key,axis=0,return_inverse=True); wi=wi.reshape(-1); wn=np.bincount(wi)
    def weld(P): Q=np.zeros((wi.max()+1,3)); np.add.at(Q,wi,P); return (Q/wn[:,None])[wi]
    N=nrm(weld(normals(V,F)))
    def neck(z0,z1,g0,g1,col,tilt=.022,open_=0,mat='cloth',NA=26,fold=0,drop=.030):
        """a band round the neck: turtleneck, shirt collar, pearls' path"""
        tr=e['skt']; jn,jh=J('neck_01'),J('head'); rows=[]; a0=math.radians(open_); A_=np.linspace(a0,math.tau-a0,NA+1); ax_=lambda z:(lambda k:jn[1]+(jh[1]-jn[1])*k+.004)(np.clip((z-jn[2])/(jh[2]-jn[2]),-.4,1.)); Rz={}
        for t in np.linspace(0,1,4):
            g=g0+(g1-g0)*t; z=z0+(z1-z0)*t; zz=[z+tilt*(1-math.cos(a))/2 for a in A_]; r_=[]
            for a,q in zip(A_,zz):
                h=[tr.ray_cast(Vector((0,ax_(w_),w_)),Vector((math.sin(a),-math.cos(a),0)),.13)[3] for w_ in(q,max(q,nz+.004))]; h=[x for x in h if x]; r_.append(min(min(h),.074) if h else .06)
            r_=np.array(r_); 
            for _ in range(2): r_=np.r_[(r_[0]*2+r_[1])/3,(r_[:-2]+2*r_[1:-1]+r_[2:])/4,(r_[-1]*2+r_[-2])/3]
            rows.append([((r+g)*math.sin(a),ax_(q)-(r+g)*math.cos(a),q) for r,a,q in zip(r_,A_,zz)])
        cc=ax_(z1)
        def put(rows,sgn=1):
            w=np.zeros((len(rows)*(NA+1),len(BONES))); w[:,BI['neck_01']]=.45; w[:,BI['spine_03']]=.55; q=sheet(rows,col,mat,False,w); f3=q.V[q.F]; o_=f3.mean(1)-np.array([0,cc,0]); o_[:,2]=0
            if ((np.cross(f3[:,1]-f3[:,0],f3[:,2]-f3[:,0])*o_).sum(1)).sum()<0: q.F=q.F[:,::-1]; q.UV=q.UV[:,::-1]
        put(rows)
        if fold: put([[(x*(1+fold*q),cc+(y-cc)*(1+fold*q),z+.0006-drop*q-.4*drop*q*max(0,math.cos(a))**3) for (x,y,z),a in zip(rows[-1],A_)] for q in(0,.12,.5,1.)])
    def yat(x,z,last): y=front_(x,z); return last if y is None else y
    def vband(w,dp,wide,off,col,z0=.010,NZ=12):
        for s in(1,-1):
            rows=[]; last=[-.05]*4
            for j in range(NZ+1):
                t=j/NZ; z=nz+z0-t*(dp+z0); x=s*(w*(1-t)**.85+.001); r_=[]
                for i,(d,o) in enumerate(((0,.004),(.12,0),(.9,0),(1,.006))): X_=x+s*wide*d; last[i]=yat(X_,z,last[i]); r_.append((X_,last[i]-off+o,z))
                rows.append(r_)
            sheet(rows,col)
    def vfront(w,dp,off,col,z0=.004,NX=6,NZ=9):
        rows=[]; last=[-.05]*(NX+1)
        for j in range(NZ+1):
            t=j/NZ; z=nz+z0-t*(dp+z0); hw=w*(1-t)**.85+.012; r_=[]
            for i in range(NX+1): x=(i/NX*2-1)*hw; last[i]=yat(x,z,last[i]); r_.append([x,last[i]-off,z])
            m=min(q[1] for q in r_); [q.__setitem__(1,min(q[1],m+.030)) for q in r_]; rows.append(r_)
        sheet(rows,col)
    def tuck(Q,hw,where,R=(.088,.100),deep=.0050):
        """what of the shirt belongs under the wool or the robe is laid smoothly under it; hands back the triangles wholly under"""
        rc_=np.hypot(V[:,0],V[:,1]-J('neck_01')[1]); f_=ss(cyy-.012,cyy+.012,V[:,1]); hid=(1-f_)*ss(hw(V[:,2]),hw(V[:,2])+.012,np.abs(V[:,0]))+f_*ss(R[0],R[1],rc_); hid=hid*where; hid[np.unique(F[~top])]=0; o_=e['bvh'](Q,F[top]); T_=V.copy()
        for k_ in np.nonzero(hid>.01)[0]:
            lo_,n_,_,_=o_.find_nearest(Vector(V[k_]))
            if lo_ is None: continue
            n_=np.array(n_); n_=n_ if n_@N[k_]>0 else -n_; lo_=np.array(lo_)
            if (V[k_]-lo_)@n_>-deep: T_[k_]=lo_-n_*deep
        V[:]=weld(V+(T_-V)*hid[:,None]); return top&(hid[F]>.97).all(1)
    def yoke(Q,col,G_,a0=44):
        """a smooth band round the neck, lying on the shoulders"""
        ny=J('neck_01')[1]
        qb=e['bvh'](Q,F[top]); A_=np.linspace(math.radians(a0),math.tau-math.radians(a0),31); tr=e['skt']; R0=[]
        for a in A_:
            h=tr.ray_cast(Vector((0,ny+.004,nz+.006)),Vector((math.sin(a),-math.cos(a),0)),.13)[3]; R0.append(min(h or .06,.074))
        R0=np.array(R0); R0=np.convolve(np.r_[R0[0],R0[0],R0,R0[-1],R0[-1]],np.ones(5)/5,'valid'); Zg=np.zeros((len(G_),len(A_)))
        for j,g_ in enumerate(G_):
            for i,a in enumerate(A_):
                h=qb.ray_cast(Vector(((R0[i]+g_)*math.sin(a),ny+.004-(R0[i]+g_)*math.cos(a),nz+.30)),Vector((0,0,-1)))[0]; Zg[j,i]=h.z if h else nz-.02
        Zg[0]=np.minimum(Zg[0],Zg[2]+.022); Zg[1]=np.minimum(Zg[1],Zg[2]+.014)
        for _ in range(4): Zg=np.c_[Zg[:,:1],(Zg[:,:-2]+2*Zg[:,1:-1]+Zg[:,2:])/4,Zg[:,-1:]]
        rows=[[((R0[i]+g_)*math.sin(a),ny+.004-(R0[i]+g_)*math.cos(a),Zg[j,i]+(.0050,.0085,.0085,.0070,-.002)[j]) for i,a in enumerate(A_)] for j,g_ in enumerate(G_)]
        w=np.zeros((len(G_)*len(A_),len(BONES))); w[:,BI['spine_03']]=.86; w[:,BI['neck_01']]=.14; q=e['sheet'](rows,col,'cloth',False,w); f3=q.V[q.F]; up=np.cross(f3[:,1]-f3[:,0],f3[:,2]-f3[:,0])[:,2].sum(); 
        if up<0: q.F=q.F[:,::-1]; q.UV=q.UV[:,::-1]
    def band(Q,wf,z0,col,wide,near=False,step=.017):
        """one smooth knitted band all along the opening: up one front edge, round the neck, down the other"""
        qb=e['bvh'](Q,F[top]); qn=nrm(weld(normals(Q,F))); used=np.unique(F[top]); kd=e['KDTree'](len(used)); [kd.insert(Vector(Q[i]),n_) for n_,i in enumerate(used)]; kd.balance(); ny=J('neck_01')[1]+.004; tr=e['skt']; P_=[]
        for z in np.arange(z0,nz-.040,.010): x=float(wf(z))+wide*.36; h=qb.ray_cast(Vector((x,-1.,z)),Vector((0,1,0)))[0]; P_+=[(x,h.y if h else (P_[-1][1] if P_ else -.1),z)]
        R0=[min(tr.ray_cast(Vector((0,ny,nz+.006)),Vector((math.sin(a),-math.cos(a),0)),.13)[3] or .06,.074) for a in np.linspace(math.radians(78),math.pi,12)]; R0=np.convolve(np.r_[R0[0],R0[0],R0,R0[-1],R0[-1]],np.ones(5)/5,'valid')
        for a,r0 in zip(np.linspace(math.radians(78),math.pi,12),R0): r_=max(r0+(.021 if not near else .015),.088 if not near else .080)+(.006 if a<2.2 else .0); p=(r_*math.sin(a),ny-r_*math.cos(a)); h=qb.ray_cast(Vector((p[0],p[1],nz+.30)),Vector((0,0,-1)))[0]; P_.append((p[0],p[1],h.z if h else nz-.02))
        P_=np.array(P_); P_=np.r_[P_,(P_[:-1]*[-1,1,1])[::-1]]; P_[-1]*=1          # the body is the same on both sides: mirror it, then lay both halves on the wool
        def resample(P_,n): s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P_,axis=0),axis=1))]; t=np.linspace(0,s[-1],n); return np.c_[[np.interp(t,s,P_[:,i]) for i in range(3)]].T
        L_=np.linalg.norm(np.diff(P_,axis=0),axis=1).sum(); n=int(L_/step)|1; P_=resample(P_,n)
        for k_ in range(14):
            M_=P_.copy(); M_[1:-1]=(P_[:-2]+2*P_[1:-1]+P_[2:])/4; P_=M_
            if k_%5==4: P_=np.array([np.array(qb.find_nearest(Vector(p))[0]) for p in P_]); P_=resample(P_,n)
        NN=np.array([nrm(sum(qn[used[i]] for _,i,_ in kd.find_n(Vector(p),10))) for p in P_])
        for _ in range(3): NN[1:-1]=(NN[:-2]+2*NN[1:-1]+NN[2:])/4; NN=nrm(NN)
        T_=np.gradient(P_,axis=0); T_=nrm(T_); B_=nrm(np.cross(NN,T_)); out=B_*np.array([1,0,0])*np.sign(P_[:,:1]); B_*=np.sign(out[:n//4].sum()+out[-n//4:].sum()+1e-9); rows=[]; ds=[(-.52,.0005),(-.45,.0052),(-.12,.0064),(.30,.0062),(.48,.0048),(.60,.0010),(.66,-.0060)]; HH=[]
        for d,o_ in ds:
            h=[]
            for p,b,m in zip(P_,B_,NN):
                q=p+b*d*wide; t=qb.ray_cast(Vector(q+m*.045),Vector(-m),.09); h.append(.045-t[3] if t[0] is not None else 0.)
            h=np.array(h); hx_=np.maximum.reduce([h,np.r_[h[1:],h[-1]],np.r_[h[0],h[:-1]]]); 
            for _ in range(3): hx_=np.r_[hx_[0],(hx_[:-2]+2*hx_[1:-1]+hx_[2:])/4,hx_[-1]]
            HH.append(np.clip(hx_ if d<.55 else np.minimum(hx_,h),-.045,.022))
        for (d,o_),h in zip(ds,HH): rows.append(P_+B_*d*wide+NN*(h+o_)[:,None])
        rows=[[tuple(p) for p in r_] for r_ in rows]; V_=np.array([p for r_ in rows for p in r_]); w=np.array([np.mean([W[used[i]] for _,i,_ in kd.find_n(Vector(p),4)],0) for p in V_]); q=e['sheet'](rows,col,'cloth',False,w); f3=q.V[q.F]; fn=np.cross(f3[:,1]-f3[:,0],f3[:,2]-f3[:,0]); ref=np.tile(NN,(len(rows),1))[q.F].mean(1)
        if (fn*ref).sum()<0: q.F=q.F[:,::-1]; q.UV=q.UV[:,::-1]
        print('BAND',n,'long %.2f'%L_)
    if 'studs' in G:
        k=K('st'); S=e['V']; er=S[e['ear']]
        for sd in(1,-1):
            q=er[(er[:,0]>0)==(sd>0)]; lo=q[q[:,2]<np.percentile(q[:,2],10)]; p=lo[np.argmin(lo[:,1])] if 0 else lo.mean(0); x=np.abs(lo[:,0]).max(); k.set(hx(sp.get('stud','#efe9dc')),.25); k.lathe([(0,-.0036),(.0027,-.0024),(.0036,0),(.0027,.0024),(0,.0036)],sd*(x+.0010),p[1]-.002,p[2]+.003,7)
        rigid(k,'head','glass')
    if 'drops' in G:          # small gold drops
        k=K('dr'); S=e['V']; er=S[e['ear']]
        for sd in(1,-1): q=er[(er[:,0]>0)==(sd>0)]; lo=q[q[:,2]<np.percentile(q[:,2],10)]; p=lo.mean(0); x=sd*(np.abs(lo[:,0]).max()+.0016); k.set(hx('#d9b45f'),.3); k.lathe([(0,-.0022),(.0020,0),(0,.0022)],x,p[1]-.002,p[2]+.003,6); k.lathe([(.0005,-.0150),(.0005,.0)],x,p[1]-.002,p[2]+.001,4); k.lathe([(0,-.0275),(.0030,-.0245),(.0040,-.0212),(.0026,-.0172),(0,-.0140)],x,p[1]-.002,p[2],8)
        rigid(k,'head','metal')
    if 'robe' in G:
        blk=hx('#17171b'); P=weld(smooth(V,10,.55)); t=np.clip(((P-J('upperarm_l'))*(P[:,:1]>0)@nrm(J('hand_l')-J('upperarm_l')))+((P-J('upperarm_r'))*(P[:,:1]<=0)@nrm(J('hand_r')-J('upperarm_r'))),0,None)/np.linalg.norm(J('hand_l')-J('upperarm_l')); Q=P.copy()
        for s in 'lr':
            m=(arm>.5)&((P[:,0]>0)==(s=='l')); a,b=J('upperarm_'+s),J('hand_'+s); u=nrm(b-a); q=P[m]-a; h=np.clip(q@u,0,None); ax=a+h[:,None]*u; r=P[m]-ax; k=t[m]; Q[m]=ax+r*(1.12+1.05*np.clip(k,0,1.1)**1.6)[:,None]+nrm(r)*.010+np.array([0,0,-1])*(.050*np.clip(k-.25,0,1)**1.4)[:,None]
        b_=1-ss(.3,.6,arm); Q+=(N*.013)*b_[:,None]; Q=weld(smooth(Q,5,.5)); c=Q[F].mean(1); vee=(c[:,1]<cyy)&(np.abs(c[:,0])<np.clip((c[:,2]-(nz-.165))/.170,0,1)**.85*.066+np.where(c[:,2]>nz-.148,.016,-1.)); S=e['V']; nk=np.hypot(c[:,0],c[:,1]-J('neck_01')[1])<.082
        keep=top&~vee&~((c[:,2]>nz-.034)&(np.hypot(c[:,0],c[:,1]-J('neck_01')[1])<.104))&~((arm[F]<.5).all(1)&(c[:,2]<nz-.30)); g=Part('cloth2',Q,F,cl.UV*0,W,'flat','flat','cloth').cut(keep); g=e['decimate'](g,2300); g.col=blk; g.UV[:]=0; parts.append(g)
        zt,zb=nz-.215,kz-.16; fold=lambda a:.5+.5*math.sin(a*9+.7*math.sin(a*2)); wrap(zt,zb,lambda t,a:.0135+.052*t**.8+(.004+.030*t)*fold(a),blk,NA=64,NZ=9,sm=5); panel(nz-.150,nz-.60,lambda t:.0028,.022,hx('#26262c'),NX=1,NZ=10)
        ny=J('neck_01')[1]; rc=np.hypot(ce[:,0],ce[:,1]-ny); gone|=top&~(((ce[:,1]<cyy)&(ce[:,2]>nz-.160)&(np.abs(ce[:,0])<np.clip((ce[:,2]-(nz-.160))/.17,0,1)**.85*.064+.014))|((rc<.100)&(ce[:,2]>nz-.030))); vband(.064,.158,.040,.0225,blk)
        gone|=tuck(Q,lambda z:np.where(z>nz-.150,np.clip((z-(nz-.160))/.17,0,1)**.85*.064+.004,-.02),arm<.3,(.080,.092),.0070); yoke(Q,blk,np.array([.019,.026,.038,.052,.066]))
    if 'cardigan' in G:
        o=sp['over']; P=weld(smooth(V,8,.5)); lo=1-ss(wz-.02,wz+.10,P[:,2]); Q=weld(P+N*(.0065+.004*lo)[:,None])
        for _ in range(3): d_=((Q-V)*N).sum(1); Q=weld(smooth(Q+N*np.clip(.0085-d_,0,.03)[:,None],1,.4))
        d_=((Q-V)*N).sum(1); Q=weld(Q+N*np.clip(.0060-d_,0,.03)[:,None]); w_=ss(nz-.150,nz-.110,Q[:,2])*ss(.165,.135,np.hypot(Q[:,0],Q[:,1]-J('neck_01')[1]))*(Q[:,1]<cyy+.03); Q=weld(smooth(Q,60,.6,w_)); Q=Q+nrm(np.c_[Q[:,0],Q[:,1]-cyy,Q[:,2]*0])*(.0035*w_)[:,None]; wr=np.zeros(len(V))
        for s in 'lr': a,b=J('lowerarm_'+s),J('hand_'+s); u=nrm(b-a); h=(P-a)@u/np.linalg.norm(b-a); wr=np.maximum(wr,((P[:,0]>0)==(s=='l'))*(arm>.5)*ss(.90,.93,h))
        c=Q[F].mean(1); op=np.interp(c[:,2],[wz-.1,wz+.10,nz-.17,nz-.06,nz-.02,nz+.03],[.050,.030,.028,.076,.088,.094]) if not o.get('buttons') else np.interp(c[:,2],[wz-.1,wz+.10,nz-.18,nz-.06,nz-.02,nz+.03],[.004,.004,.010,.074,.086,.094]); tn_=(lambda z,h_:np.minimum(h_,np.interp(z,[nz-.17,nz-.09,nz-.05,nz-.02,nz+.03],[.030,.050,.062,.070,.078]))) if 'tie' in G else (lambda z,h_:h_); op=tn_(c[:,2],op); open_=(c[:,1]<cyy+.01)&(np.abs(c[:,0])<op+.008) if not o.get('pull') else (c[:,1]<cyy)&(np.abs(c[:,0])<np.clip((c[:,2]-(nz-.135))/.145,0,1)**.85*.080+.010*(c[:,2]>nz-.130)); nk=np.hypot(c[:,0],c[:,1]-J('neck_01')[1])<np.where(c[:,1]>cyy+.03,.076,.094 if 'tie' not in G else .080); keep=top&~open_&~((c[:,2]>nz-.036)&nk)&(wr[F].max(1)<.5)
        g=Part('cloth2',Q,F,cl.UV,W,'over','over','cloth').cut(keep); g=e['decimate'](g,2100 if sp.get('big',True) else 1200); parts.append(g); low=e['bvh'](Q,F[keep]); cov=np.array([low.ray_cast(Vector(p+n*.0005),Vector(n),.03)[0] is not None for p,n in zip(V,N)]); gone|=cov[F].any(1)&keep
        gone|=cov[F].all(1); inside_=np.interp(ce[:,2],[wz-.1,wz+.10,nz-.17,nz-.06,nz-.02,nz+.03],[.050,.030,.028,.076,.088,.094]) if not(o.get('buttons') or o.get('pull')) else np.interp(ce[:,2],[wz-.1,wz+.10,nz-.18,nz-.06,nz-.02,nz+.03],[.004,.004,.010,.074,.086,.094]) if o.get('buttons') else np.clip((ce[:,2]-(nz-.135))/.145,0,1)**.85*.080; gone|=top&(ce[:,1]<cyy)&(ce[:,2]<nz-.030)&(ce[:,2]>wz+.02)&(np.abs(ce[:,0])>inside_+.014)&(wr[F].max(1)<.3)          # the shirt under the wool goes: its collar would push the wool out
        # everything of the shirt that belongs under the wool is laid smoothly under it, and what is wholly under goes
        hw=lambda z: np.interp(z,[wz-.1,wz+.10,nz-.17,nz-.06,nz-.02,nz+.03],[.050,.030,.028,.076,.088,.094]) if not(o.get('buttons') or o.get('pull')) else np.interp(z,[wz-.1,wz+.10,nz-.18,nz-.06,nz-.02,nz+.03],[.004,.004,.010,.074,.086,.094]) if o.get('buttons') else np.clip((z-(nz-.135))/.145,0,1)**.85*.080
        gone|=tuck(Q,hw,wr<.05); print('SHIRT gone',int(gone.sum()))
        fz_=Q[np.unique(F[keep])]; fz_=fz_[(np.abs(fz_[:,0])<.10)&(fz_[:,1]<cyy)]; hem=float(fz_[:,2].min())+.002; dark=tuple(x*(.72 if not o.get('pull') else .92) for x in hx(o['col'])); wf_=lambda z:tn_(z,hw(np.array(z))); band(Q,wf_,hem if not o.get('pull') else nz-.139,tuple(x*(.80 if not o.get('pull') else .86) for x in hx(o['col'])),.032 if not o.get('pull') else .026,near='tie' in G,step=.019 if sp.get('big',True) else .025)
        if o.get('buttons'):
            k=K('b')
            for z in np.linspace(nz-.18,hem+.028,5): plate(k,.0,z,lambda:(k.set(hx('#e8e0cc'),.4),k.cyl((0,0,0),(0,-.004,0),.0075,.0065,8)),.016)
            rigid(k,lambda p:e['hang'](p),'glass')
    if 'tie' in G or sp.get('tiecol'):
        c=hx(sp.get('tiecol','#22304a')); panel(nz-.020,wz+.13,lambda t:.012+.022*min(1,t/.8) if t<.93 else .034*(1-t)/.07+.002,.0115,c,NX=2,NZ=13); k=K('knot'); plate(k,0,nz-.014,lambda:(k.set(c,.6),k.prism([(-.017,.014),(.017,.014),(.011,-.015),(-.011,-.015)],-.011,.004,.003)),.010); rigid(k,'spine_03','cloth'); vfront(*((.094,.36,.0050,hx(sp['col']['top']),.018) if 'cardigan' not in G else (.070,.36,.0065,hx(sp['col']['top']),.014))); neck(nz-.022,nz+.026,.0085,.0065,hx(sp['col']['top']),open_=1.5,fold=.15); gone|=top&(((ce[:,2]>nz-.045)&(np.hypot(ce[:,0],ce[:,1]-J('neck_01')[1])<.100))|((ce[:,1]<cyy)&(ce[:,2]>nz-.125)&(np.abs(ce[:,0])<.095)))
    if 'collar' in G: c=hx(sp['collarcol']); neck(nz-.044,nz+.018,.0135,.0070,c,open_=9,fold=.14)
    if 'polo' in G:
        c=hx(sp['col']['polo']); neck(nz-.044,nz+.014,.0140,.0080,c,open_=12,fold=.13); panel(nz-.040,nz-.155,lambda t:.0135,.0045,c,NX=2,NZ=5); k=K('pb'); [plate(k,0,z,lambda:(k.set(hx('#e6e2d8'),.4),k.cyl((0,0,0),(0,-.003,0),.0052,.0045,7)),.0062) for z in(nz-.075,nz-.110,nz-.143)]; rigid(k,'spine_03','glass')
    if 'placket' in G:
        c=hx(sp['col']['top'],.86); panel(nz-.102,nz-.190,lambda t:.0150,.0040,c,NX=2,NZ=5); k=K('pb'); [plate(k,0,z,lambda:(k.set(hx('#e6e2d8'),.4),k.cyl((0,0,0),(0,-.003,0),.0050,.0043,7)),.0058) for z in(nz-.116,nz-.144,nz-.172)]; rigid(k,'spine_03','glass')
    if 'workjacket' in G:          # a plain tan jacket: zip, a band at the hem, dark T-shirt in the neck, a round patch on the left chest
        tan=hx(sp['col']['top']); hem=float(np.percentile(V[np.unique(F[top])][:,2],1)); hem=max(hem,wz-.20); vfront(.062,.135,-.0030,hx('#23262c'),z0=-.012); neck(nz-.016,nz+.020,.0070,.0055,hx('#23262c'),fold=0)
        panel(nz-.088,hem+.012,lambda t:.0150,.0040,tuple(x*.86 for x in tan),NX=2,NZ=14); panel(nz-.090,hem+.012,lambda t:.0032,.0062,hx('#8b8577'),NX=1,NZ=14)
        wrap(hem+.052,hem+.002,lambda t,a:.0035-.002*abs(2*t-1),tuple(x*.80 for x in tan),NA=36,NZ=3)
        k=K('patch'); ring=lambda r:[(r*math.cos(math.tau*i/28),r*math.sin(math.tau*i/28)) for i in range(28)]
        def patch(): k.set(hx('#2c4437'),.8); coin(k,ring(.036),-.0030,.004); k.set(hx('#e9dfc4'),.8); coin(k,ring(.0305),-.0040,-.002); k.set(hx('#2c4437'),.8); coin(k,ring(.0275),-.0049,-.003); k.set(hx('#c79a4e'),.7); coin(k,ring(.0165),-.0058,-.004); k.set(hx('#e2bf77'),.7); coin(k,ring(.0120),-.0066,-.005)
        plate(k,.084,nz-.140,patch,.0060); rigid(k,'spine_03','cloth')
    if 'watch' in G:          # a thin one, on the left wrist, just above the cuff's end
        a,b=J('lowerarm_l'),J('hand_l'); u=nrm(b-a); S=e['V']; tr=e['skt']; up_=nrm(np.array([0,0,1.])-u*u[2]); sd=np.cross(u,up_); L_=np.linalg.norm(b-a); n=18; rows=[]; i0=np.argsort(((S-(a+u*(L_-.014)))**2).sum(1))[:40]; w0=e['W'][i0].mean(0); w0/=w0.sum()
        for t,o_ in((-.0045,.0006),(-.0040,.0019),(.0040,.0019),(.0045,.0006)):
            c0=a+u*(L_-.014+t); r_=[]
            for i in range(n): an=math.tau*i/n; d=up_*math.cos(an)+sd*math.sin(an); h=tr.ray_cast(Vector(c0+d*.06),Vector(-d),.058); r_.append((.06-h[3]) if h[0] is not None else .026)
            r_=np.array(r_); r_=(np.roll(r_,1)+2*r_+np.roll(r_,-1))/4; rows.append([tuple(c0+(up_*math.cos(math.tau*i/n)+sd*math.sin(math.tau*i/n))*(r_[i]+o_)) for i in range(n)]); top_=r_[0]
        q=e['sheet'](rows,hx('#2b1c17'),'leather',True,np.tile(w0,(n*4,1))); fc=q.V[q.F].mean(1); f3=q.V[q.F]; ax_=a+u*(L_-.014)
        if (np.cross(f3[:,1]-f3[:,0],f3[:,2]-f3[:,0])*(fc-ax_)).sum()<0: q.F=q.F[:,::-1]; q.UV=q.UV[:,::-1]
        k=K('watch'); p=ax_+up_*(top_+.0012); k.set(hx('#c9b37e'),.3); k.cyl(tuple(p),tuple(p+up_*.0046),.0125,.0118,16); k.set(hx('#f1ecdf'),.4); k.cyl(tuple(p+up_*.0044),tuple(p+up_*.0050),.0100,.0100,16); k.set(hx('#1a1a1c'),.4); f_=u; k.cyl(tuple(p+up_*.0050),tuple(p+up_*.0053+f_*.0066),.0006,.0006,4); k.cyl(tuple(p+up_*.0050),tuple(p+up_*.0053+sd*.0048),.0007,.0007,4); rigid(k,lambda q_:w0,'metal')
    if 'pearls' in G:
        k=K('p'); S=e['V']; tr=e['bvh'](np.r_[V,S],np.r_[F,e['F']+len(V)])
        for i in range(27):
            a=math.radians(-118+236*i/26); d=Vector((math.sin(a),-math.cos(a),0)); z=nz-.005-.040*max(0,math.cos(a))+.018*(1-math.cos(a))/2; o_=Vector((0,J('neck_01')[1]-.005,z)); h=tr.ray_cast(o_+d*.3,-d); p=(h[0] if h[0] else o_+d*.07)+d*.0035; k.set(hx('#efe9dc'),.2); k.lathe([(0,-.0045),(.0034,-.0030),(.0045,0),(.0034,.0030),(0,.0045)],p.x,p.y,p.z,6)
        rigid(k,'spine_03','glass')
    if 'brooch' in G:
        k=K('br'); g_=hx('#c79a4b')
        def f():
            k.set(g_,.3); coin(k,star(9,.0175,.80),-.004,0); k.set(hx('#7a2436'),.2); coin(k,star(12,.0095,.94),-.0075,-.003); k.set(hx('#efe9dc'),.2); [coin(k,[(.0130*math.cos(a)+.0024*math.cos(b),.0130*math.sin(a)+.0024*math.sin(b)) for b in[j/6*math.tau for j in range(6)]],-.0062,-.003) for a in[i/9*math.tau for i in range(9)]]
        plate(k,.074,nz-.120,f,.016); rigid(k,'spine_03')
    # ---- uniforms
    if 'deputy' in G or 'police' in G:
        pol='police' in G; brass,gun=hx('#c9a052'),hx('#8f959d'); mt=gun if pol else brass; dk=hx('#141518'); shirt=hx(sp['col']['top']); trim=hx('#3d3226') if not pol else hx('#141b2b')
        k=K('badge')
        def badge():
            if pol: s=[(-.021,.024),(-.010,.021),(0,.028),(.010,.021),(.021,.024),(.0235,.004),(.017,-.017),(0,-.030),(-.017,-.017),(-.0235,.004)]; k.set(mt,.3); coin(k,s,-.004,0); k.set(tuple(min(1,c*1.35) for c in mt),.3); coin(k,[(x*.74,z*.74) for x,z in s],-.0062,-.003); k.set(hx('#26406b'),.3); coin(k,star(12,.0085,.95),-.0085,-.005)
            else: k.set(mt,.3); coin(k,star(6,.030,.60),-.004,0); k.set(tuple(min(1,c*1.35) for c in mt),.3); coin(k,star(14,.0165,.95),-.0062,-.003); k.set(hx('#5b3b1c'),.3); coin(k,star(5,.0100,.45),-.0080,-.005)
        px=.082 if sp['g'] else .074; plate(k,px,nz-.125,badge,.006); plate(k,-px,nz-.118,lambda:(k.set(mt,.3),k.box(0,-.002,-.008,.062,.0035,.0155,.001),k.set(dk,.5),[k.box(x,-.0042,-.0032,w_,.001,.0062) for x,w_ in((-.020,.007),(-.008,.012),(.008,.014),(.0215,.007))]),.005); rigid(k,'spine_03')
        for s,b in((1,'l'),(-1,'r')):          # patch on each shoulder, a strap on top
            a=J('upperarm_'+b); u=nrm(J('lowerarm_'+b)-a); c0=a+u*.085; out=nrm(np.array([s*1.,-.15,.55])-u*(np.array([s*1.,-.15,.55])@u)); sd=np.cross(u,out); hh=.072; wf=lambda t:.030*(1 if t<.55 else math.sqrt(max(0,1-((t-.55)/.45)**2))*.96+.04)
            for sc_,of,cc_ in((1.,.0050,hx('#c9a052') if not pol else hx('#c2c6cc')),(.86,.0078,trim if not pol else hx('#24365c')),(.42,.0106,hx('#c9a052') if not pol else hx('#c2c6cc'))):
                rows=[]
                for j in range(7):
                    t=j/6; r_=[]
                    for i in range(5):
                        p=c0+u*(t-.5)*hh*sc_+sd*(i/2-1)*wf(t)*sc_; h=e['allc'].ray_cast(Vector(p+out*.14),Vector(-out),.16); q=np.array(h[0]) if h[0] else p+out*.05; r_.append(q+out*of)
                    rows.append(r_)
                w=np.zeros((35,len(BONES))); w[:,BI['upperarm_'+b]]=1; q=sheet(rows,cc_,'cloth',False,w); f0=q.F[0]; 
                if np.cross(q.V[f0[1]]-q.V[f0[0]],q.V[f0[2]]-q.V[f0[0]])@out<0: q.F=q.F[:,::-1]; q.UV=q.UV[:,::-1]
            k=K('ep'); hi=lambda x,y:(lambda h:h[0].z if h[0] else a[2]+.05)(e['allc'].ray_cast(Vector((x,y,3)),Vector((0,0,-1)))); y0=J('clavicle_'+b)[1]+.018; rows=[]; 
            for x in np.linspace(.078,abs(a[0])+.006,5): r_=[(s*x,y0+dy,hi(s*x,y0+dy)+.0070) for dy in(-.021,0,.021)]; rows.append(r_)
            w=np.zeros((15,len(BONES))); w[:,BI['clavicle_'+b]]=1; q=sheet(rows,tuple(c*.86 for c in shirt) if pol else trim,'cloth',False,w); f0=q.F[0]
            if np.cross(q.V[f0[1]]-q.V[f0[0]],q.V[f0[2]]-q.V[f0[0]])[2]<0: q.F=q.F[:,::-1]; q.UV=q.UV[:,::-1]
        wrap(wz+.122,wz+.072,lambda t,a:.0105,dk,NA=30,NZ=2,sm=5,mat='leather'); k=K('bk'); plate(k,0,wz+.097,lambda:(k.set(mt,.3),k.box(0,-.004,-.022,.054,.006,.044,.003),k.set(dk,.5),k.box(0,-.0078,-.013,.034,.002,.026)),.0120); rigid(k,'pelvis')
        k=K('kit')
        def at_(deg,z,f): a=math.radians(deg); r=(around(a,z) or .17)+.016; 
        for deg,f in((-96,'radio'),(78,'pouch'),(118,'pouch'),(-140,'pouch')):
            a=math.radians(deg); r=(around(a,wz+.095) or .17)+.021; x,y=math.sin(a)*r,cyy-math.cos(a)*r
            with k.at(x,y,wz+.095,rz=deg):
                if f=='radio': k.set((.012,.012,.014),.5); k.box(0,0,-.085,.056,.030,.115,.006); k.cyl((.016,.004,.030),(.016,.004,.120),.0055,.004,7); k.cyl((-.012,0,.030),(-.012,0,.044),.007,seg=8); k.set((.05,.05,.055),.6); k.box(0,-.0155,-.070,.038,.003,.040)
                elif f=='pouch': k.set((.016,.016,.018),.6); k.box(0,0,-.055,.050,.030,.085,.006); k.set((.03,.03,.034),.6); k.box(0,-.0165,-.005,.052,.004,.036,.002); k.set(mt,.3); k.cyl((0,-.018,.006),(0,-.020,.006),.005,seg=8)
                else: k.set(gun,.3); k.tube([(.012*math.cos(q),-.004,-.040+.012*math.sin(q)) for q in[i/8*math.tau for i in range(9)]],.0014,4); [k.box(x_,-.006,-.095,.010,.002,.045) for x_ in(-.008,.004)]
        rigid(k,'pelvis','leather'); k=K('mic'); plate(k,-.112 if sp['g'] else -.098,nz-.062,lambda:(k.set((.012,.012,.014),.5),k.box(0,-.010,-.028,.034,.020,.048,.005),k.set((.06,.06,.065),.6),k.box(0,-.021,-.020,.022,.002,.024)),.004); rigid(k,'spine_03','leather')
    if 'glasses' in G:
        q=sp['specs']; col=hx(q['col']); EL,ER=e['EL'],e['ER']; S=e['V']; hd_=e['head']; k=K('specs'); sh=q['shape']; hw,hh={'round':(.0225,.0205),'oval':(.0245,.0185),'rect':(.0258,.0165),'cat':(.0255,.0175),'half':(.0235,.0125)}[sh]; p={'round':2.,'oval':2.2,'rect':4.2,'cat':3.,'half':2.8}[sh]; r=.00115
        def loop(k,pts,r,up=None,closed=True,seg=5):
            pts=[np.array(a,float) for a in pts]; n=len(pts); rings=[]
            for i in range(n):
                a,b=pts[(i-1)%n] if closed or i else pts[i],pts[(i+1)%n] if closed or i<n-1 else pts[i]; t=nrm(b-a); s=nrm(np.cross(t,np.array([0,-1,0.02]))); w_=np.cross(t,s); rings.append([pts[i]+(s*math.cos(j/seg*math.tau)+w_*math.sin(j/seg*math.tau))*r for j in range(seg)])
            for i in range(n if closed else n-1):
                A_,B_=rings[i],rings[(i+1)%n]; c=(pts[i]+pts[(i+1)%n])/2
                for j in range(seg): k.poly([A_[j],A_[(j+1)%seg],B_[(j+1)%seg],B_[j]],away=c,smooth=True)
        drop=-.013 if sh=='half' else -.0015; yy=[]; hx0=e['hx0']; side=S[hd_]
        for c in(EL,ER): m=(np.abs(side[:,0]-c[0])<hw+.002)&(np.abs(side[:,2]-c[2]-drop)<hh+.001)&(side[:,1]<e['ey']+.03); yy.append(side[m][:,1].min())
        gy=min(yy)-(.0020 if sh!='half' else .0030); gy=max(gy,e['ey']-.0165); k.set(col,.3); ears_=S[e['ear']]
        for s,c in((1,EL),(-1,ER)):
            cx,cz=c[0]+s*.0005,c[2]+drop; n=22; pts=[]
            for i in range(n):
                a=i/n*math.tau; x=math.copysign(abs(math.cos(a))**(2/p),math.cos(a))*hw; z=math.copysign(abs(math.sin(a))**(2/p),math.sin(a))*hh; z+=(.0035*max(0,x*s/hw)**2*(z>0) if sh=='cat' else 0); pts.append((cx+x,gy+.10*abs(x+s*hw*.6)*.9*(x*s>0)*.6+.0008,cz+z))
            loop(k,pts,r*(1.25 if sh in('rect','cat') else 1.)); h0=np.array([cx+s*(hw+.0005),gy+.0045,cz+hh*(.45 if sh!='half' else .75)]); er_=ears_[(ears_[:,0]>0)==(s>0)]; et=er_[np.argmax(er_[:,2]-.6*np.abs(er_[:,1]-np.percentile(er_[:,1],35)))]; ex=float(np.median(er_[:,0])); e1=np.array([ex+s*.001,np.percentile(er_[:,1],45),er_[:,2].max()-.004]); sk=lambda y,z:(lambda m:np.abs(side[m][:,0]).max() if m.any() else abs(ex))((np.abs(side[:,1]-y)<.012)&(np.abs(side[:,2]-z)<.012)&(~e['ear'][e['head']]))
            way=[h0]; 
            for t in(.25,.5,.75,1.): p_=h0+(e1-h0)*t; p_[0]=s*max(abs(p_[0]) if t<.3 else 0,sk(p_[1],p_[2])+.0022); way.append(p_)
            way.append(way[-1]+np.array([-s*.001,.012,-.012])); loop(k,way,r*1.1,closed=False,seg=4)
        zb=(EL[2]+ER[2])/2+drop+(hh*.35 if sh!='half' else hh*.75); xb=abs(EL[0]-hx0)-hw; m=(np.abs(side[:,0]-hx0)<.004)&(np.abs(side[:,2]-zb)<.005); yb=side[m][:,1].min()-.0022 if m.any() else gy; loop(k,[(hx0+x,min(gy+.0005,yb+abs(x)*.35) if abs(x)<xb*.9 else gy+.0008,zb+.0025*(1-(x/xb)**2)) for x in np.linspace(-xb,xb,7)],r*1.1,closed=False)
        rigid(k,'head','glass')
    return gone if gone.any() else None
