const u=`const m=await usex('./game.js',['buildRocket','rocketBody','buildCapsule','buildLegs','buildStageModel','buildSat','buildModule','buildStation','buildFlag','buildFairing']);const T=await import('three');const g=new T.Group();`;
const rk=(c)=>u+`m.__buildRocket(${c});const b=m.__rocketBody;b.removeFromParent();return b;`;
export default{
 stage:u+`m.__buildStageModel(g,'tall','big',true);return g;`,
 stagesmall:u+`m.__buildStageModel(g,'short','small',false);return g;`,
 booster:u+`m.__buildStageModel(g,'booster','booster',true);return g;`,
 heavy:u+`m.__buildStageModel(g,'heavy','heavy',true);return g;`,
 rocketfull:rk(`{nose:'capsule',tank:'medium',engine:'big',fins:true,shield:true,stages:3,legs:false}`),
 rocketlegs:rk(`{nose:'capsule',tank:'short',engine:'small',fins:false,shield:true,stages:1,legs:true}`),
 capsule:u+`m.__buildCapsule(g,'capsule',true);return g;`,
 nose:u+`m.__buildCapsule(g,'pointy',false);return g;`,
 fairing:u+`m.__buildFairing(g,'relay');return g;`,
 ...Object.fromEntries(['relay','weather','telescope'].map(k=>['sat'+k,u+`return m.__buildSat('${k}');`])),
 ...Object.fromEntries(['core','lab','hab','dock','solar'].map(k=>['mod'+k,u+`return m.__buildModule('${k}');`])),
 station:u+`return m.__buildStation(['core','solar','lab','hab','dock']);`,
 flag:u+`return m.__buildFlag('HEARTBEAT');`,
};
