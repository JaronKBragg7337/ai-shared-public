export const page='/games/corner-cafe/',wait=5000;
export const out='C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_inside/raw';
export const drop='q=>q.userData.noShadow||(q.material&&q.material.map&&q.material.isMeshBasicMaterial&&q.material.transparent&&!q.material.toneMapped)';
export const pre="const a=await use('./js/assets.js');await a.loadAssets();window.CM=await use('./js/models.js');window.CD=await use('./js/data.js');return Object.keys(CM).join()";
const E=['fryer_basic','fryer_twin','fryer_pro','grill_flat','grill_char','grill_pro','stove_2','stove_6','oven_conv','oven_deck','coffee_drip','coffee_esp','coffee_dual','blender_basic','blender_pro','prep_basic','prep_pro'];
export const items=[
 ...E.map(id=>({id,js:`CM.buildEquip('${id}',CD.EQUIP['${id}'])`})),
 {id:'sink_basic',js:"CM.buildSink('sink_basic')"},{id:'sink_dw',js:"CM.buildSink('sink_dw')"},{id:'pantry',js:"CM.buildPantry()"},{id:'dumpster',js:"CM.buildDumpster()"},{id:'extinguisher',js:"CM.buildExtinguisher()"},{id:'car',js:"const g=CM.buildCar('#2f5a6b'),n=['lower','hood','trunk','cab','glass','arch','wheel_1','arch','wheel_2','arch','wheel_3','arch','wheel_4'];g.children.forEach((c,i)=>{const q=n[i]||'bit_'+i;c.traverse(o=>o.name=q);});return g"},
 ...['table_2','table_4','table_round','table_vip'].map(id=>({id,js:`CM.buildTable('${id}')`})),
 ...['can_small','can_big','can_press'].map(id=>({id,js:`CM.buildBin('${id}')`})),
 ...['decor_board','decor_clock','decor_lamp','decor_plant','decor_sofa'].map(id=>({id,js:`CM.buildDecor('${id}')`})),
 ...['burger','fries','pizza','latte','shake','smoothie','chicken','pancakes','soup','pasta','muffin','cake','tea','drip'].map(id=>({id:'food_'+id,js:`CM.foodModel('${id}')`})),
 {id:'chair_wood',js:"CM.buildChair('chair_wood')"},{id:'chair_pad',js:"CM.buildChair('chair_pad')"}
];
