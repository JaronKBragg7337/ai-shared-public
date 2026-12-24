export default{
 cabinwreck:`const s=await use('./src/ship/shipTextures.js'),m=await use('./src/opening/art.js');const c=m.passengerCabin(s.makeShipMaterials({}),false);c.fx.show(1);const g=c.fx.wreck.group;g.visible=true;g.removeFromParent();return g;`,
};
