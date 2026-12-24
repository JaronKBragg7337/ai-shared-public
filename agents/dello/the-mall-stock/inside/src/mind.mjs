export const page='blank',wait=1500,base='/__local/C:/Users/lilli/AI-Shared/projects/accumulation-sort/clones/MindGames/public/'; export const out='C:/Users/lilli/AppData/Local/Temp/claude/s/317588541935/scratchpad/ware_inside/raw';
const D='C:/Users/lilli/AI-Shared/projects/accumulation-sort/clones/MindGames/src/';
export const pre=`const m=await use('${D}art/MaterialLibrary.ts'),c=await use('${D}world/WorldConfig.ts');window.ML=new m.MaterialLibrary();window.WC=c.WORLD_CONFIGS;await ML.load();window.MG={};for(const n of ['AssemblerRobot','PortalTerminal','MicroFabricator','RealityKey','CausalityRelay','FabricatorAssembly'])MG[n]=await use(''+'${D}'+'world/assemblies/'+n+'.ts');window.G=()=>new THREE.Group();return Object.keys(MG.PortalTerminal).join()`;
export const items=[
 {id:'mg_robot',js:"MG.AssemblerRobot.createAssemblerRobot(ML,WC[0],0)"},
 {id:'mg_micro',js:"MG.MicroFabricator.createMicroFabricator(ML,WC[0],0)"},
 {id:'mg_portal',js:"const g=G();const t=new MG.PortalTerminal.PortalTerminal(g,ML,WC[0],'north',1,true);return g"},
 {id:'mg_key',js:"MG.RealityKey.createRealityKey(ML,WC[2])"},
 {id:'mg_relay',js:"const g=G();new MG.CausalityRelay.CausalityRelay(g,ML,WC[0]);return g"},
 {id:'mg_fab',js:"const g=G();new MG.FabricatorAssembly.FabricatorAssembly(g,ML,WC[0]);return g"}];
