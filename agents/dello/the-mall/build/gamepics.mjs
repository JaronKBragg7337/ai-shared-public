// one picture of each of our games, for the arcade screens. node gamepics.mjs <out folder>
import {createRequire} from 'module';const {chromium}=createRequire('C:/Users/lilli/AI-Shared/tools/site-reel/package.json')('playwright-core');
const O=process.argv[2],G=process.argv.slice(3);const b=await chromium.launch({args:['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist','--headless=new','--mute-audio']});
const one=async g=>{const p=await b.newPage({viewport:{width:960,height:720}});await p.route(/supabase|analytics|_vercel/,r=>r.abort());try{await p.goto('https://www.heartbeatobservatory.com/games/'+g+'/',{waitUntil:'domcontentloaded',timeout:20000});await p.waitForTimeout(13000);await p.screenshot({path:O+'/'+g+'.png'});console.log(g,'ok');}catch(e){console.log(g,String(e).slice(0,90));}await p.close();};
for(let i=0;i<G.length;i+=3)await Promise.all(G.slice(i,i+3).map(one));await b.close();
