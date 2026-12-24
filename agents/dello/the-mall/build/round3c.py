# after round 3: fewer stars, big things are in reach from their edge, no hint while riding. python build/round3c.py
import os
P={'stage.js':[("for(int l=0;l<3;l++){float sc=l==0?16.:l==1?44.:95.;vec2 u=m*sc+float(l)*17.3,i=floor(u),f=u-i-.5;float e=H(i);if(e>(l==0?.72:.66)){","for(int l=0;l<3;l++){float sc=l==0?11.:l==1?23.:41.;vec2 u=m*sc+float(l)*17.3,i=floor(u),f=u-i-.5;float e=H(i);if(e>(l==0?.82:.80)){"),
 ("float mg=l==0?mix(.8,2.6,pow(H(i+3.1),3.)):l==1?.5:.2;","float mg=l==0?mix(.7,2.6,pow(H(i+3.1),4.)):(l==1?.42:.16)*mix(.35,1.,H(i+6.3));")],
'main.js':[("if(!s&&!openSheet&&!M.holding?.())hint('Not sure","if(!s&&!openSheet&&!me.ride&&!M.holding?.())hint('Not sure")],
'stock.js':[("for(const e of all){if(!e.v||e.d>7||zn&&e.s.s&&e.s.s!=='hall'&&e.s.s!==zn&&!e.w)continue;const zc=e.z+e.it.size[2]*.5,dx=e.x-me.x,dy=e.y-me.y,dz=zc-cam.position.y,",
 "for(const e of all){if(!e.v||e.d>7+(e.R>2.2?e.R*.7:0)||zn&&e.s.s&&e.s.s!=='hall'&&e.s.s!==zn&&!e.w)continue;/* big things count from their nearest edge, not from their middle */if(e.R>2.2&&!e.copies&&e.s.on==='floor'&&!e.up){const ch=Math.cos(e.h),sh=Math.sin(e.h),X=me.x-e.x,Y=me.y-e.y,k=e.k||1,hw=e.it.size[0]*k/2,hd=e.it.size[1]*k/2,lx=X*ch+Y*sh,ly=-X*sh+Y*ch,cx=clamp(lx,-hw,hw),cy=clamp(ly,-hd,hd),ux=(cx*.75)-lx,uy=(cy*.75)-ly,d0=Math.hypot(cx-lx,cy-ly),du=Math.hypot(ux,uy)+.01,wx=(ux*ch-uy*sh)/du,wy=(ux*sh+uy*ch)/du,fl=wx*Math.cos(me.h)+wy*Math.sin(me.h);if(d0<(e.R>4?3.8:2.6)&&Math.abs(e.z-me.z)<3&&fl>.55){const q=(1-fl)*6+d0*.4+1.1;if(q<bs){bs=q;b=e;}continue;}}const zc=e.z+e.it.size[2]*.5,dx=e.x-me.x,dy=e.y-me.y,dz=zc-cam.position.y,")]}
for R in('the-mall','the-mall-next'):
    J='C:/Users/lilli/AI-Shared/agents/dello/%s/site/mall/js/'%R
    for f,L in P.items():
        s=open(J+f,encoding='utf8').read()
        for a,b in L:
            if b in s: continue
            assert s.count(a)==1,(R,f,s.count(a),a[:80]); s=s.replace(a,b)
        open(J+f,'w',encoding='utf8',newline='\n').write(s)
print('ok')
