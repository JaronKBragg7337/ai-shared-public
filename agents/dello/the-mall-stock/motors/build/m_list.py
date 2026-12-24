# writes stock/motors.json from the finished items (plain python, run after every batch). An entry only goes in when its files exist.
import json,os
M=os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace('\\','/'); CC0='https://creativecommons.org/publicdomain/zero/1.0/'; L=[]
URL={'The Road':'/road/harvest/','Last Light':'/games/last-light/','Render studio kits':'/render/','Asset pack: ModKit':'/lab/northstar-addressable-world/','Spectral GT-RS':None,'Rustfall':'/games/rustfall/','Atlas Field Unit':None,'Air Vehicles':None,'Race team scans':None,'Render studio film':'/render/'}
def add(id,world,name,what,kind,source,maker='Heartbeat Observatory',license='CC0 1.0',lurl=CC0,share=True,**kw):
    f=M+'/build/meta/%s.json'%id
    if not os.path.exists(f): print('not made yet:',id); return
    md=json.load(open(f)); d=dict(id=id,name=name,shop='motors',world=world,what=what,maker=maker,license=license,license_url=lurl,source=source); d['from']=world; d['from_url']=URL[world]; d.update(share=share,big=max(md['size'])>3,kind=kind); d.update(kw); L.append(d)
R='The Road'; P='The Road props.glb'; T='The Road trees.glb'
add('road-flatbed-truck',R,'Flatbed lumber truck','A white day-cab tractor pulling a flatbed with six strapped packs of sawn white oak. The red board ends are painted, as mills do.','vehicle',P,spot='lot')
add('road-day-cab-tractor',R,'Day-cab truck tractor','The same white truck with nothing hooked on, so you can see the round plate where a trailer locks in.','vehicle',P)
add('road-flatbed-trailer',R,'Flatbed trailer','An empty flatbed with a wooden deck and a steel wall at the front to stop a sliding load. About 14 and a half metres long.','vehicle',P,spot='lot')
add('road-log-loader',R,'Knuckleboom log loader','A log loader standing on four feet, with one oak log in its claw. The arm folds in the middle like a finger, which is where the name comes from.','vehicle',P)
add('road-slasher-saw',R,'Slasher saw','A long steel table that cuts a tree into lengths. The log lies across the frame, the saw swings down, and the marks along the side are one foot apart.','thing','Rebuilt from The Road props.glb (slasher)')
add('road-white-oak',R,'White oak in winter, model','A bare white oak from the woods in The Road, shown at one twelfth of its real size. The real one stands about 26 metres tall.','plant',T,scale='1:12')
add('road-white-oak-open',R,'White oak with low branches, model','A second white oak that kept its low branches because it had more light. One twelfth of its real size.','plant',T,scale='1:12')
add('road-oak-sapling',R,'White oak sapling','A young oak still holding last year\'s brown leaves. Young white oaks often keep them all winter.','plant',T)
add('road-saw-log',R,'White oak saw log','One log about 3.2 metres long with its bark on and the mill\'s paint dot on the end.','thing','Rebuilt from The Road trees.glb (log_a)')
add('road-saw-log-bare',R,'White oak log without bark','The same log after the debarker. Mills take the bark off so grit in it does not dull the saw.','thing','Rebuilt from The Road trees.glb (log_a_bare)')
add('road-stump',R,'Fresh oak stump','What the feller leaves behind: a flat back cut, a strip of torn hinge wood, and an orange wedge still sitting on top.','plant','Rebuilt from The Road trees.glb (stump)')
add('road-brush-pile',R,'Brush pile','Tops and limbs piled in the woods after the logs are gone. Rabbits and wrens like these.','plant','The Road trees.glb (brush), with more limbs added')
exec(open(M+'/build/m_list_more.py',encoding='utf8').read()) if os.path.exists(M+'/build/m_list_more.py') else None
json.dump(L,open(M+'/stock/motors.json','w',encoding='utf8'),indent=1,ensure_ascii=False); print(len(L),'in the list')
