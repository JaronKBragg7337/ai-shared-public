# round 3, second half. python build/round3b.py
import os
J=os.path.dirname(os.path.abspath(__file__))+'/../site/mall/js/'
P={
'stock.js':[("if(!hold&&M.started())for(const e of all){if(!e.v||e.d>7)continue;","/* a thing on the other side of a wall is not in reach */const zn=M.place.zone(me.x,me.y,me.z)?.id;if(!hold&&M.started())for(const e of all){if(!e.v||e.d>7||zn&&e.s.s&&e.s.s!=='hall'&&e.s.s!==zn&&!e.w)continue;"),
 ("if(e.s.tag==='lot'||e.s.lot){const n=U.night.value*.11;for(const v of e.v.ac.value){v.x+=n*1.05;v.y+=n;v.z+=n*1.12;}/* lamps and snow light the big machines at night */}","M.outside(e.x,e.y,e.z,e.v.ac.value);")],
'main.js':[
 ("function spawn(id,out){","""// where you are when no shop says so. Outside there is always a little light at night, from the lamps and the snow
M.outer=(x,y,z)=>{const w=place.ware?.at?.(x,y,z)||'';if(w==='back')return'backlot';if(w)return'';if(Math.hypot(x,y)<30.6||z>3)return'';let b='',bd=1e9;for(const k of['lot','trail','main']){const s=place.i.spots['enter-'+k],a=Math.abs(Math.atan2(Math.sin(Math.atan2(y,x)-Math.atan2(s[1],s[0])),Math.cos(Math.atan2(y,x)-Math.atan2(s[1],s[0]))));if(a<bd){bd=a;b=k;}}return b;};
M.outside=(x,y,z,ac)=>{if(!M.outer(x,y,z))return;const n=U.night.value*.11;for(const v of ac){v.x+=n*1.05;v.y+=n;v.z+=n*1.12;}};
const OUTN={lot:'The Parking Lot',trail:'The Snowy Trail',main:'Main Street'},nameBar=()=>{const c=seam.current?.id,w=place.ware?.at?.(me.x,me.y,me.z),t=c==='hall'||!c?(w==='ware'?'The Warehouse':OUTN[M.outer(me.x,me.y,me.z)]||'The Mall'):M.shopName(c),e=$('where');if(e.textContent!==t)e.textContent=t;};
function spawn(id,out){"""),
 ("whichZone();if(!M.hold)seam.update(0,0);","whichZone();if(!M.hold)seam.update(0,0);if(fn%12===5)nameBar();"),
 ("d=out&&e!=='enter-main'?-9.5:3.2","d=out&&e!=='enter-main'?(e==='enter-lot'?-23:-21):3.2"),
 ("b.onclick=()=>{a[1]();actKey=null;hud();};h.append(b);}","b.onclick=ev=>{if(ev.isTrusted&&performance.now()-rowT<260)return;/* the row just changed under your thumb */a[1]();actKey=null;hud();};h.append(b);}rowT=performance.now();"),
 ("function hud(){","let rowT=0;\nfunction hud(){"),
 ("if(!st.parts.out&&got>1)","if(!st.parts.out&&(got>1||/lot|trail/.test(sessionDoor)&&st.parts.low))"),
 ("$('mapbtn').onclick=showMap;","$('mapbtn').onclick=()=>{try{localStorage.setItem('mall.map','1');}catch{}showMap();};"),
 ("M.hud();import('./sound.js')","M.hud();if(!M.homeAgain)setTimeout(()=>{let s=0;try{s=localStorage.getItem('mall.map');}catch{}if(!s&&!openSheet&&!M.holding?.())hint('Not sure where to go? Tap Map. It has a list of fun things to try.',7000);},38000);import('./sound.js')"),
],
'rides.js':[("st.probes.at(me.x,me.y,me.z,R.b.ac.value);M.shadow","{st.probes.at(me.x,me.y,me.z,R.b.ac.value);M.outside(me.x,me.y,me.z,R.b.ac.value);}M.shadow"),
 ("if(parked){st.probes.at(parked.x,parked.y,parked.z,parked.b.ac.value);","if(parked){st.probes.at(parked.x,parked.y,parked.z,parked.b.ac.value);M.outside(parked.x,parked.y,parked.z,parked.b.ac.value);")],
'play.js':[("o.acts=()=>B.every(b=>!b.i||b.in)?","o.acts=()=>o.moving?[['Walk away',leave,2,'soft']]:B.every(b=>!b.i||b.in)?"),
 ("o.moving=false;const c=B[0];if(o.scratch)","o.moving=false;setTimeout(M.hud,0);const c=B[0];if(o.scratch)")],
'doors.js':[("vec3 c=vec3(clamp(c0.x*.30,-.9,.9),c0.y,mix(1.85,c0.z,.55));","vec3 c=vec3(c0.x*.45,mix(E,c0.y,.35),mix(1.85,c0.z,.55));"),
 ("float tg=d.y<-.001?-c.y/d.y:1e6;vec3 h=c+d*min(tc,tg);","vec3 h=c+d*tc;/* one round wall for all of it: with a separate floor, whatever stood on that floor broke at the edge */")],
'stage.js':[("if(n>.4){vec2 g=floor(q.xz/(y+.35)*150.);float st=step(.9965,H(g))*H(g+3.)*(n-.4)*1.5*(1.-cl)*smoothstep(.05,.3,y);c+=st*vec3(.9,.95,1.1);}",
 "if(n>.4){vec2 m=q.xz/(y+.35);float px=max(length(fwidth(m))*.62,2e-5),k=(n-.4)*(1.-cl)*smoothstep(.03,.22,y);for(int l=0;l<3;l++){float sc=l==0?16.:l==1?44.:95.;vec2 u=m*sc+float(l)*17.3,i=floor(u),f=u-i-.5;float e=H(i);if(e>(l==0?.72:.66)){vec2 o=(vec2(H(i+1.7),H(i+9.2))-.5)*.72;float mg=l==0?mix(.8,2.6,pow(H(i+3.1),3.)):l==1?.5:.2;float r=length(f-o)/sc,w=px*(l==0?1.25:1.);float b=exp(-r*r/(w*w));if(l==0)b+=.05*exp(-r/(w*2.6));b*=1.-(l==0?.25:.12)*sin(t*(2.+e*5.)+e*90.);c+=k*mg*b*mix(vec3(1.,.86,.68),vec3(.78,.88,1.15),H(i+5.5));}}}")],
}
for f,L in P.items():
    if not os.path.exists(J+f): continue
    s=open(J+f,encoding='utf8').read()
    for a,b in L:
        if b in s: continue
        assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(J+f,'w',encoding='utf8',newline='\n').write(s)
print('ok')
