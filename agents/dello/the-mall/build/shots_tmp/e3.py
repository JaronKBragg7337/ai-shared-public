import sys; sys.path.insert(0,'build/shots_tmp')
from ed import ed
ed('people.js',[
("w.z+=bars[2]-bars0[2];}}\n   if(pole","w.z+=bars[2]-bars0[2];/* elbows hang down and back, not out like wings */pole.normalize().multiplyScalar(.35).add(t2.set(sx*.38,-.80,-.34));}}\n   if(pole"),
])
ed('play.js',[
("o.name=['Ada','Finn','Iris','Juno'][","o.name=['Kit','Sasha','Noor','Blake']["),
# pool: the buttons stay where they are, and the balls stay on the table
(":o.moving?[['Walk away',leave,2,'soft']]:[['Soft',()=>shoot(.95),1,'soft'],",":[['Soft',()=>shoot(.95),1,'soft'],"),
("rack();o.t=t;play(o);M.hint('Drag to aim, then pick soft or hard.',5000);o._B=B;H=o;}","rack();o.t=t;o._B=B;PG=G;const rest=on=>{for(const q of[cue,line,ghost])q.visible=on;};if(quiet){o.step(0,0);rest(false);score.innerHTML='';return;}o.end=()=>{for(let i=0;i<900&&o.moving;i++)o.step(.016,0);o.step(0,0);rest(false);};play(o);M.hint('Drag to aim, then pick soft or hard.',5000);H=o;}"),
(" function pool(){const t=PT,v=t.e?.v,R=.0286,G=new THREE.Group();"," let PG=null;function pool(quiet){PG?.removeFromParent();const t=PT,v=t.e?.v,R=.0286,G=new THREE.Group();"),
("o.up=()=>{o.on=0;return true;};o.end=()=>{G.removeFromParent();for(const c of v?.g.children||[])c.visible=true;};\n  o.acts=()=>B.","o.up=()=>{o.on=0;return true;};\n  o.acts=()=>B."),
("if(d===15)M.hint(","if(d===15&&mode===o)M.hint("),
# only what is in front of you
("if(dist(slot('hockey'),2.6))o.push(['Play air hockey',hockey,1]);if(dist(slot('pool'),2.8))o.push(['Shoot pool',pool,1]);","const by=(t,r)=>{const s=slot(t);return dist(s,r)&&M.ahead(s.x,s.y,.35);};if(by('hockey',2.6))o.push(['Play air hockey',hockey,1]);if(by('pool',2.8))o.push(['Shoot pool',()=>pool(),1]);"),
("if(d<1.5&&(dx*Math.cos(me.h)+dy*Math.sin(me.h))/d>.6)","if(d<1.9&&(dx*Math.cos(me.h)+dy*Math.sin(me.h))/d>.45)"),
("if(Math.hypot(s.x-me.x,s.y-me.y)<2.4){","if(Math.hypot(s.x-me.x,s.y-me.y)<2.4&&M.ahead(s.x,s.y,.3)&&!M.near){"),
("  frame(dt){n++;","  frame(dt){n++;if(!PG&&n%30===7&&PT&&!mode&&dist(slot('pool'),16))pool(true);"),
# sips you can see
("o.push([DR.test(f.id)?'Drink it':'Eat it',bite,.5]);","const n=bites?.h===f?bites.n:0;o.push([DR.test(f.id)?['Drink it','Another sip','Last sip'][n]||'Drink it':['Eat it','Another bite','Another bite','Another bite','Last bite'][n]||'Eat it',bite,.5]);"),
("const g=h.v.g;h.nod=Math.max(0,(h.nod||0)-dt*3.2);if(h.nod>0){g.position.lerp(cam.position,Math.sin(h.nod*PI)*.30);g.position.y-=Math.sin(h.nod*PI)*.02;}","const g=h.v.g,dk=DR.test(h.id);h.nod=Math.max(0,(h.nod||0)-dt*(dk?1.15:3.2));if(h.nod>0){const u=Math.sin(h.nod*PI);g.position.lerp(cam.position,u*(dk?.42:.30));g.position.y-=u*(dk?.05:.02);if(dk){/* tip it toward you */Q.setFromAxisAngle(V.set(Math.sin(me.h),0,Math.cos(me.h)),u*.95);g.quaternion.premultiply(Q);}else g.quaternion.premultiply(Q.identity());}"),
("},drink?700:420);}}","},drink?1150:420);}}"),
])
