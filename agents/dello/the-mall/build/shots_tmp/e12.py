import sys; sys.path.insert(0,'build/shots_tmp')
from ed import ed
ed('stage.js',[
(" async light(n){const L="," async light(n,old=null){const L="),
("const w=t[0].image.width,rt=new THREE.WebGLRenderTarget(","const w=t[0].image.width,rt=old||new THREE.WebGLRenderTarget("),
("m.dispose();rt.texture.flipY=false;return rt.texture;}","""m.dispose();q.geometry.dispose();rt.texture.flipY=false;(this.LM??={})[n]=rt;return rt.texture;}
 // Phones wipe the graphics memory when you switch apps or run low. Pictures come back by themselves; light we painted ourselves does not. So paint it again.
 async relight(){const was=this.live;this.live=false;try{await Promise.all(Object.entries(this.LM||{}).map(([n,rt])=>this.light(n,rt)));this.pm?.dispose();this.pm=null;this.env=null;this.reflect();}finally{this.live=was;}}
 // is the painted light really there? look at sixteen dots of it
 dark(){const rt=this.LM?.hall;if(!rt)return false;const r=this.r,s=this.eye??=(()=>{const o=new THREE.WebGLRenderTarget(4,4,{depthBuffer:false}),m=new THREE.ShaderMaterial({uniforms:{a:{value:rt.texture}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'varying vec2 u;uniform sampler2D a;void main(){gl_FragColor=texture2D(a,u,4.);}',depthTest:false,depthWrite:false}),q=new THREE.Mesh(new THREE.PlaneGeometry(2,2),m),c=new THREE.Scene();q.frustumCulled=false;c.add(q);return{o,c,k:new THREE.Camera(),b:new Uint8Array(64)};})();const tm=r.toneMapping;r.toneMapping=0;r.setRenderTarget(s.o);r.render(s.c,s.k);r.readRenderTargetPixels(s.o,0,0,4,4,s.b);r.setRenderTarget(null);r.toneMapping=tm;let v=0;for(let i=0;i<64;i++)if(i%4<3)v+=s.b[i];return v<60;}"""),
])
ed('main.js',[
("M.step=step;\n","""M.step=step;
// ---- when the phone takes its graphics memory back: wait, paint the light again, carry on from the same spot
let gone=0,busy=false;const lights=async()=>{if(busy)return;busy=true;try{for(let i=0;i<4;i++){await st.relight();if(!st.dark())break;await new Promise(r=>setTimeout(r,400*2**i));}}catch(e){console.error('light',e);}busy=false;M.pause=false;prev=0;if(started)hint('The lights are back on.',1600);};
st.r.domElement.addEventListener('webglcontextlost',()=>{gone=Date.now();M.pause=true;});
st.r.domElement.addEventListener('webglcontextrestored',()=>{gone=0;lights();});
setInterval(()=>{if(document.hidden){if(gone)gone=Date.now();return;}if(gone&&Date.now()-gone>5000&&Date.now()-(+sessionStorage.getItem('mall.re')||0)>6e4){sessionStorage.setItem('mall.re',Date.now());location.reload();}},1000);
document.addEventListener('visibilitychange',()=>{if(!document.hidden)setTimeout(()=>{if(!gone&&!busy&&st.live&&st.dark())lights();},500);});
"""),
("performance.getEntriesByType('navigation')[0]?.type!=='back_forward'||","performance.getEntriesByType('navigation')[0]?.type!=='back_forward'&&Date.now()-(+sessionStorage.getItem('mall.re')||0)>15e3||"),
])
