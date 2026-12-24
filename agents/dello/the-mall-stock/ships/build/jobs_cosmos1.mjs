const ship=(t,o='')=>`const s=await use('./src/ship/shipTextures.js'),d=(await use('./src/ships/registry.js')).shipDef('${t}'),V=(await use('./src/ships/visuals.js')).visualsFor('${t}'),T=await use('./vendor/three.module.js').catch(()=>null);const e=V.buildExterior(d.layout,s.makeShipMaterials({}),{tier:'high',remote:true,def:d,decal:null});V.applyNeutralPose(e);${o}const r=e.root||e;r.traverse(q=>{if(q.isMesh&&[].concat(q.material).some(m=>m.blending===2))q.visible=false;});return r;`;
const UP='e.legs.forEach(l=>{l.foot.position.y=-.35;l.piston.scale.y=.55;l.piston.position.y=.2;});';
export default{
 couriersit:ship('courier'),
 meridian:ship('meridian',UP),raider:ship('raider',UP),courier:ship('courier',UP),hauler:ship('hauler',UP),lifeboat:ship('lifeboat',UP),liner:ship('transport',UP),kestrel:ship('descender',UP),longhaul:ship('bulker',UP),marshal:ship('escort',UP),
 survey:`const s=await use('./src/ship/shipTextures.js'),m=await use('./src/vehicles/survey/mesh.js');return m.buildSurveyRover(s.makeShipMaterials({}),{tier:'high'})`,
 rescue:`const s=await use('./src/ship/shipTextures.js'),m=await use('./src/opening/art.js');return m.rescueRover(s.makeShipMaterials({}),false)`,
 crate:`const s=await use('./src/ship/shipTextures.js'),m=await use('./src/opening/art.js');return m.supplyCrate(s.makeShipMaterials({}))`,
 beacon:`return (await use('./src/space/hardware.js')).buildSampleBeacon({id:'S1'}).group`,
 module:`return (await use('./src/space/hardware.js')).buildCargoModule({}).group`,
};
