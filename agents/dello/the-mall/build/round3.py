# round 3 fixes, for the live mall and for the copy with the warehouse. python build/round3.py
import os
CSS='\n#trisheet .more{position:sticky;bottom:-18px;margin:0 -18px -18px;padding:26px 0 12px;text-align:center;font:700 17px/1 var(--h);background:linear-gradient(transparent,var(--cream) 62%);pointer-events:none;transition:opacity .2s}\n.pic{margin-top:22px}\n'
H=os.path.dirname(os.path.abspath(__file__))
P={
'place.js':[(" free(x,y,z,r=.30){",""" // a step from here to there in short pieces, so a big step on a slow phone can not jump over a thin wall
 go(x,y,X,Y,z,r=.30){const n=Math.min(40,Math.ceil(Math.hypot(X-x,Y-y)/.13));if(n<2)return this.free(X,Y,z,r);const dx=(X-x)/n,dy=(Y-y)/n;for(let i=0;i<n;i++)[x,y]=this.free(x+dx,y+dy,z,r);return[x,y];}
 free(x,y,z,r=.30){""")],
'main.js':[
 ("[nx,ny]=place.free(nx,ny,me.z);nx=clamp(","""[nx,ny]=place.go(me.x,me.y,nx,ny,me.z);/* walking straight into a post: step around it */{const w=Math.hypot(me.vx,me.vy)*dt,mv=Math.hypot(nx-me.x,ny-me.y);if(!e&&w>.004&&mv<w*.35){const fx=me.vx*dt/w,fy=me.vy*dt/w;if(!dodge||M.t>dodge.t){dodge=null;for(const s of[1,-1]){const q=.75*s,[ax,ay]=place.go(me.x,me.y,me.x-fy*q,me.y+fx*q,me.z);if(Math.hypot(ax-me.x,ay-me.y)<.6)continue;const[bx,by]=place.go(ax,ay,ax+fx*.8,ay+fy*.8,me.z);if((bx-ax)*fx+(by-ay)*fy>.72){dodge={s};break;}}}if(dodge){dodge.t=M.t+.8;[nx,ny]=place.go(me.x,me.y,me.x-fy*dodge.s*w*.85,me.y+fx*dodge.s*w*.85,me.z);}}}nx=clamp("""),
 ("function step(dt){","let dodge=null;\nfunction step(dt){"),
 ("if(again_)open();","if(again_||cameBack){M.homeAgain=true;open();}"),
 ("classList.add('open');hint(","classList.add('open');if(!M.homeAgain)hint("),
 ("async function begin(){size();","async function begin(){size();let cameBack=false;try{cameBack=!!sessionStorage.getItem('mall.back');}catch{}/* home from another world: no welcome card a second time */"),
 ("const h=s[3]*D2,d=out&&e!=='enter-main'?-9.5:3.2;","const h=s[3]*D2,d=out&&e!=='enter-main'?-9.5:3.2,o=e==='enter-main'?-.95:0;/* a step to the side of the clock */"),
 ("put(s[0]+Math.cos(h)*d,s[1]+Math.sin(h)*d,s[2],h);zoneNow='hall';}","put(s[0]+Math.cos(h)*d-Math.sin(h)*o,s[1]+Math.sin(h)*d+Math.cos(h)*o,s[2],h);zoneNow='hall';}"),
 ("M.card({title:'How to get around',acts:[['Open the map',showMap]],","M.card({title:'How to get around',acts:[['Open the map',showMap],['Back to the fountain',toFountain,'soft']],"),
 ("const share=M.share=async","const toFountain=()=>{close();M.stopLine?.();put(0,9.4,0,-PI/2);};\nconst share=M.share=async"),
 ("acts:[['Open the map',showMap],['Share',()=>share('The Mall'),'soft']]","acts:[['Open the map',showMap],['Back to the fountain',toFountain,'soft'],['Share',()=>share('The Mall'),'soft']]"),
 ("['Lost?','tap the name at the bottom left']","['Lost?','tap Back to the fountain']"),
],
'rides.js':[("[nx,ny]=place.free(nx,ny,me.z,K.r);","[nx,ny]=place.go(me.x,me.y,nx,ny,me.z,K.r);"),
 ("[pal.x,pal.y]=place.free(nx,ny,pal.z,.2);","[pal.x,pal.y]=place.go(pal.x,pal.y,nx,ny,pal.z,.2);")],
'play.js':[("if(me.z>3){for(let i=0;i<cabs.length;i++)","if(me.z>3){if(place.zone(me.x,me.y,me.z)?.id==='arcade')for(let i=0;i<cabs.length;i++)")],
'doors.js':[("uniform vec4 uv0;\n","uniform vec4 uv0;\n"),
 ("void main(){vec3 d=normalize(p-c);","// standing off to one side, the view is drawn from closer to the middle than you are. Otherwise near things bend where the ground meets the round wall\n void main(){vec3 c0=c;vec3 c=vec3(clamp(c0.x*.30,-.9,.9),c0.y,mix(1.85,c0.z,.55));vec3 d=normalize(p-c);"),
 ("M.put(s[0]+Math.cos(h)*1.6,s[1]+Math.sin(h)*1.6,0,h);M.snapEye();","let X=s[0]+Math.cos(h)*1.6,Y=s[1]+Math.sin(h)*1.6;/* a desk or a table in the way: come out next to it */for(const o of[0,2.4,-2.4,3.4,-3.4]){const x=X-Math.sin(h)*o,y=Y+Math.cos(h)*o,[u,v]=M.place.free(x,y,0);if(Math.hypot(u-x,v-y)<.05&&M.place.open([x,y,0],[x+Math.cos(h)*7,y+Math.sin(h)*7,0],.35)){X=x;Y=y;break;}}M.put(X,Y,0,h);M.snapEye();")],
'tri.js':[("sheet.append(l);M.show('trisheet');}","const mo=el('p','more','More below');sheet.append(l,mo);M.show('trisheet');const f=()=>{mo.style.opacity=sheet.scrollTop+sheet.clientHeight>sheet.scrollHeight-30?0:1;};sheet.onscroll=f;requestAnimationFrame(f);}")],
'stock.js':[("V.set(near.x,near.z+near.it.size[2]+.10,-near.y).project(cam);","{/* the name stands behind a flat thing, not on top of it */const k=near.k||1,o=near.it.size[2]*k<.16?Math.min(.35,Math.max(near.it.size[0],near.it.size[1])*k*.5):0;V.set(near.x+Math.cos(me.h)*o,near.z+near.it.size[2]*k+.10,-near.y-Math.sin(me.h)*o).project(cam);}"),
 ("if(e.it.glow)for(const v of e.v.ac.value)v.multiplyScalar(e.it.glow);}","if(e.s.tag==='lot'||e.s.lot){const n=U.night.value*.11;for(const v of e.v.ac.value){v.x+=n*1.05;v.y+=n;v.z+=n*1.12;}/* lamps and snow light the big machines at night */}if(e.it.glow)for(const v of e.v.ac.value)v.multiplyScalar(e.it.glow);}")],
}
for T in('the-mall','the-mall-next'):
    J=H+'/../../'+T+'/site/mall/js/'
    if not os.path.isdir(J): continue
    for f,L in P.items():
        s=open(J+f,encoding='utf8').read()
        for a,b in L:
            if a==b or b in s: continue
            assert s.count(a)==1,(T,f,s.count(a),a[:90]); s=s.replace(a,b)
        open(J+f,'w',encoding='utf8',newline='\n').write(s)
    c=open(J+'../mall.css',encoding='utf8').read()
    if '#trisheet .more' not in c: open(J+'../mall.css','w',encoding='utf8',newline='\n').write(c.rstrip('\n')+CSS)
    print(T,'ok')
