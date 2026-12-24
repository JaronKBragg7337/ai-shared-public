#!/bin/bash
# take the park's things out of its own code
export MSYS_NO_PATHCONV=1 WAIT=500 BASE=/games/parkworks/; cd /c/Users/lilli/AI-Shared/agents/dello/the-mall-stock/fair
W=C:/Users/lilli/AI-Shared/projects/accumulation-sort/clones/parkworks-tycoon/src/world
for f in "$@"; do echo "== $f"; node build/grab.mjs get blank src/pw_$f.glb "const a=await use('$W/AssetFactory.ts'),m=await use('$W/Materials.ts');const l=new m.MaterialLibrary();await l.ready;const r=new a.AssetFactory(l).$f();r.traverse(o=>{if(o.isMesh){let p=o.parent,n=[];while(p&&p!==r){if(p.name)n.push(p.name);p=p.parent;}o.name=(n.length?n.reverse().join('/')+'/':'')+o.name;}});return r"; done
