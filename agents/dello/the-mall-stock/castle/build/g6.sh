#!/bin/bash
# the things the Kingdom builds in code, taken out of the running page as plain files (raw/ in the scratch folder)
export MSYS_NO_PATHCONV=1; O="C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_castle/raw"; mkdir -p "$O"
PRE="const THREE=await use('./vendor/three/build/three.module.min.js');const L=new THREE.TextureLoader();const tex=(f,{srgb=true,repeat=true}={})=>{const t=L.load(new URL('assets/'+f,location.href).href);t.name=f;t.flipY=false;t.wrapS=t.wrapT=THREE.RepeatWrapping;if(srgb)t.colorSpace=THREE.SRGBColorSpace;return t;};const lit=m=>{m.name=m.map?m.map.name.split('/').pop().split('.')[0]:'plain';return m;};const ctx={THREE,tex,DIR:new THREE.Vector3(-.83,-.52,.2),env:{out:null},U:{}};"
g(){ [ -z "$ONLY" ] || [[ " $ONLY " == *" $1 "* ]] || return; WAIT=1500 node grab.mjs get /lab/kingdom/ "$O/$1.glb" "$PRE$2" 2>&1 | tail -4 | cut -c1-300; }
g sack "const m=await use('./cloth-sacks.mjs');const s=m.makeClothSack(ctx,lit,0,36);(s.update||s.set||(()=>{}))(1,1,0);await wait(1500);return s.root||s.mesh||s;"
g gear "const m=await use('./harvest-gear.mjs');const g=m.makeHarvestGear(ctx,lit);await wait(1500);return [g.sickle,g.staff,g.beater,g.scoop];"
g seedbag "const m=await use('./seed-bag.mjs');const s=m.makeSeedBag(ctx,lit);s.update(1,0);await wait(1500);return s.root;"
g granary "const m=await use('./granary.mjs');const s=m.makeGranary(ctx,lit);try{s.update([1,1]);}catch(e){}await wait(1500);return s.root;"
g beds "const m=await use('./cottage-beds.mjs');const s=m.makeCottageBeds(ctx);s.update([1,1,1,1,1],0);await wait(800);return s.group;"
g stock "const m=await use('./cottage-stock.mjs');const s=m.makeCottageStock(ctx);s.update({eggs:3,milk:0,task:''},0);s.group.traverse(o=>{if(o.material)o.material.name=o.name;});return s.group;"
