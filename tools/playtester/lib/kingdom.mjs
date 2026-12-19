// Read-only mobile test. Browser input alone drives the player and camera.
import { existsSync, mkdirSync, writeFileSync, renameSync, statSync, appendFileSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { createHash } from 'node:crypto';
import { spawnSync } from 'node:child_process';
import { loadPlaywright, PROFILES, fortWayne } from './core.mjs';
import { thumbControls, stops, firstPerson, frameSubject } from './kingdom-walk.mjs';
import { makeSheet } from './kingdom-sheets.mjs';
import { visionReview, visionNotes } from './vision.mjs';

const LIVE = 'https://www.heartbeatobservatory.com/lab/kingdom/';
const wide = { width: 852, height: 393 }, tall = { width: 393, height: 852 };
const wait = ms => new Promise(r => setTimeout(r, ms));
const save = (file, value) => writeFileSync(file, JSON.stringify(value,null,2)+'\n');
const num = x => +x.toFixed(2);
const pad = n => String(n).padStart(2, '0');

// The map is painted on a canvas. DOM boxes cannot detect joined number badges.
export function mapBadges() {
  const map = document.querySelector('#mapCanvas');
  const legend = document.querySelector('#mapNames')?.textContent || '';
  if (!map?.getClientRects().length) return {unknown:true};
  const count = legend.split('·').filter(s => /^\s*\d+\s/.test(s)).length;
  const {width:w,height:h} = map;
  const px = map.getContext('2d')?.getImageData(0,0,w,h).data;
  if (!count || !px) return {count, unknown:true};
  // Connected areas of the dark brown marker ink. Ignore fine outlines and text.
  const ink = new Uint8Array(w*h);
  for(let k=0;k<ink.length;k++) {
    ink[k]=Math.abs(px[4*k]-58)+Math.abs(px[4*k+1]-44)+Math.abs(px[4*k+2]-28)<35;
  }
  const scale=w/map.clientWidth;
  const areas=[];
  for(let seed=0;seed<ink.length;seed++){
    if(!ink[seed])continue;
    let l=w,r=0,t=h,b=0,n=0;
    const todo=[seed];
    while(todo.length){
      const k=todo.pop();
      if(!ink[k])continue;
      ink[k]=0;n++;
      const x=k%w,y=Math.floor(k/w);
      l=Math.min(x,l);r=Math.max(x,r);t=Math.min(y,t);b=Math.max(y,b);
      if(x)todo.push(k-1);
      if(x<w-1)todo.push(k+1);
      todo.push(k-w,k+w);
    }
    if(n>=32*scale**2)areas.push([l,t,r-l+1,b-t+1].map(x=>Math.round(x/scale)));
  }
  const joined=areas.filter(a=>Math.max(a[2],a[3])>=16);
  return {count,detected:areas.length,joined,unknown:areas.length===0};
}

function inspectControls() {
  const issues = [];
  const shown = el => !!el.getClientRects().length && getComputedStyle(el).visibility !== 'hidden' && getComputedStyle(el).opacity !== '0';
  const panel = [...document.querySelectorAll('.panel')].find(shown);
  const controls = [...document.querySelectorAll(panel ? '.panel button, .panel input, .panel a[href]' :
    '#actBtn,#stick,#purse,#hud .title,#quick button,#menuBtn,#hintWalk:not(.gone)')].filter(shown);
  const name = el => el.id || el.getAttribute('aria-label') || el.textContent.trim().slice(0,28) || el.className;
  const boxes = controls.map(el=>({el, r:el.getBoundingClientRect()}));
  for(let i=0;i<boxes.length;i++){
    const {el,r}=boxes[i];
    const over=Math.max(-r.left,-r.top,r.right-innerWidth,r.bottom-innerHeight);
    if(!panel && over>1) issues.push(name(el)+' extends '+Math.round(over)+' px outside the viewport');
    if(el.matches('button,input,a') && r.top>=0 && r.bottom<=innerHeight){
      const onTop=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);
      if(!el.contains(onTop))issues.push(name(el)+' covered at its centre');
    }
    for (const {el:other,r:s} of boxes.slice(i+1)) {
      const x=Math.min(r.right,s.right)-Math.max(r.left,s.left);
      const y=Math.min(r.bottom,s.bottom)-Math.max(r.top,s.top);
      if(x>2 && y>2) issues.push(name(el)+' overlaps '+name(other)+' by '+Math.round(x)+' x '+Math.round(y)+' px');
    }
  }
  return {width:innerWidth,height:innerHeight,items:controls.map(name),issues};
}

// World changes are corroboration, never a substitute for examining rendered motion.
function actors() {
  const game=window.KINGDOM;
  const actor = id => {
    const p=game.people?.figs?.[id]?.root?.position;
    return p ? [p.x,-p.z] : null;
  };
  const array=game.ROOMS.sacks?.instanceMatrix?.array;
  return { frame:game.frames, time:game.U?.time?.value, farmhand:actor('farmhand'), ploughman:actor('ploughman'),
    ox:game.WORK?.circles?.[0]?.slice(0,2) || null,
    sacks:array ? Array.from({length:6},(_,i)=>[array[16*i+12],array[16*i+13],array[16*i+14]]) : [] };
}

function examineWork(bursts, flag) {
  for (const b of bursts) {
    if(!b.samples.length)continue;
    const first=b.samples[0], last=b.samples.at(-1);
    if(last.frame<=first.frame)flag('Render loop stopped in '+b.name);
    const span = read => {
      const pts=b.samples.map(read).filter(Boolean);
      if(!pts.length)return null;
      return num(Math.max(...pts.flatMap(p=>pts.map(q=>Math.hypot(...p.map((a,i)=>q[i]-a))))));
    };
    b.seconds=num(last.time-first.time);
    if(b.name==='farmhand'){
      b.workerMetres=span(t=>t.farmhand);
      b.sackMetres=Math.max(...Array.from({length:6},(_,i)=>span(t=>t.sacks[i])??0));
      if(!(b.workerMetres>.1) || b.sackMetres<.1)flag('Check farmhand and sacks. No clear transfer in the sample.');
    }
    if(b.name==='ploughman'){
      b.workerMetres=span(t=>t.ploughman);
      b.oxMetres=span(t=>t.ox);
      if(!(b.workerMetres>.1 && b.oxMetres>.1))flag('Check ploughman and team. No clear displacement in the sample.');
    }
  }
}

async function capture(page,out,run,deadline,saveRun) {
  const flag = note=>{ if(!run.findings.includes(note))run.findings.push(note); };
  const checkTime=()=>{if(Date.now()>deadline)throw new Error('Walk budget exhausted during '+run.phase);};
  const now=()=>num((Date.now()-run.start)/1000);
  const controls=await thumbControls(page,{checkTime,onRegion:p=>run.crossings.push({at:now(),region:p.region,x:num(p.x),y:num(p.y),height:num(p.h)})});
  const raw=async name=>{
    const rel='frames/'+name+'.jpg';
    await page.screenshot({path:join(out,rel),type:'jpeg',quality:89,timeout:15000});
    return rel;
  };
  const layout=async name=>{
    const audit=await page.evaluate(inspectControls);
    if(name.endsWith('-map')){
      audit.badges=await page.evaluate(mapBadges).catch(()=>({unknown:true}));
      const {unknown,joined,count,detected}=audit.badges;
      if(unknown)audit.issues.push('Map marker style unrecognised. Review the label spacing by eye.');
      else if(joined.length && detected<count)audit.issues.push('Map numbers appear joined. Compare the kitchen, chambers and tower labels to the legend.');
    }
    if(audit.items.length===0)flag('No controls visible during '+name);
    for(const note of audit.issues)flag(audit.width+' × '+audit.height+' — '+note);
    run.layout.push({name,...audit});
    return audit;
  };
  const sheet=(phase,frames,labels,extra={})=>{
    const name=pad(run.groups.length+1)+'-'+phase;
    run.groups.push({phase,rel:'shots-kingdom/'+name+'.jpg',frames,labels,frameCount:frames.length,...extra});
  };
  async function screens(label) {
    const landscape=[],portrait=[],labels=[];
    for(const [orientation,size,files] of [['portrait',tall,portrait],['landscape',wide,landscape]]){
      await page.setViewportSize(size); await wait(420);
      for(const panel of ['play','map','bag','menu','settings']){
        if(panel!=='play'){
          const sel=panel==='settings' ? '[data-open="settings"]' : '#'+panel+'Btn';
          await page.locator(sel).tap();
          await page.locator('#'+panel).waitFor({state:'visible'});
          await wait(200);
        }
        const tag=orientation+'-'+label+'-'+panel;
        await layout(tag);files.push(await raw(tag));
        if(orientation==='landscape')labels.push(panel);
        if(panel==='settings')await page.locator('#settings [data-close]').tap();
        if(panel!=='play'&&panel!=='menu')await page.locator((panel==='settings'?'#menu':'#'+panel)+' [data-close]').first().tap();
      }
    }
    sheet('ui-portrait',portrait,labels,{columns:5,width:305,ctx:'Portrait 393 x 852. Seated controls, map, bag, menu and settings.',whatToLookFor:'Stick versus Stand up, labels, clipping and overlap.'});
    sheet('ui-landscape',landscape,labels,{columns:2,width:580,ctx:'Landscape 852 x 393. Seated controls, map, bag, menu and settings.',whatToLookFor:'Controls and panels that overlap, clip or cannot be reached.'});
  }
  async function burst(name,index) {
    // Back up for the work, then return to the exact obstruction test point.
    const stand = {goodwife:[-4.55,56.75],farmhand:[-5.95,88.75]}[name];
    const original = await controls.pose();
    if(stand)await controls.walk(...stand);
    await firstPerson(page,true);
    await frameSubject(page,controls,name);
    await wait(480);
    const frames=[],labels=[],b={name,at:now(),samples:[]};
    run.bursts.push(b);
    const n=name==='farmhand'?9:6, interval=name==='farmhand'?1300:name==='ploughman'?330:415;
    for(let i=0;i<n;i++){
      if(i)await wait(interval);
      checkTime();
      const state=await page.evaluate(actors);
      b.samples.push(state);
      const tag=pad(index)+'-motion-'+name+'-'+pad(i);
      frames.push(await raw(tag));
      labels.push(name+' +'+num(state.time-b.samples[0].time)+'s');
    }
    sheet('motion-'+name,frames,labels,{motion:true,columns:3,width:490,
      ctx:'First person, stationary. Read across, then down. Times are game seconds.',
      whatToLookFor:'Check '+name+' for sliding or sideways legs, weight, tool contact, stillness and progress. Confirm that the subject is actually visible.'});
    await firstPerson(page,false);
    if(stand)await controls.walk(original.x,original.y);
  }
  try {
    await screens('throne');
    await page.locator('#actBtn').tap();
    await page.waitForFunction(()=>window.KINGDOM.K.mode==='free');
    await layout('standing');
    for(const [name,region,points,yaw,motion] of stops){
      run.phase=name;checkTime();
      const i=run.stops.length+1, step={name,region,begin:now(),waypoints:points,frames:[]};
      run.stops.push(step);saveRun();
      for(const [x,y] of points){
        const here=await controls.pose();
        if(Math.hypot(x-here.x,y-here.y)>1.6)
          await controls.look(Math.atan2(here.x-x,y-here.y),-.13);
        await controls.walk(x,y);
      }
      const p=await controls.pose();
      step.arrived=now();step.pose=p;
      console.log(pad(i)+' '+name+' '+p.region+' ('+num(p.x)+', '+num(p.y)+')');
      if(p.region!==region)flag(name+' expected '+region+', reached '+p.region);
      if(name==='field-gate')await page.waitForFunction(()=>window.KINGDOM.gate?.k>=.75,null,{timeout:8000});
      if(['vault','field-gate','farmyard','hedge-east'].includes(name)){
        await page.setViewportSize(tall);await wait(400);
        await layout(name+' portrait');
        const shot=await raw(pad(i)+'-'+name+'-portrait');
        sheet(name+'-portrait',[shot],[name+' portrait'],{width:393,columns:1,ctx:'Portrait in play. Check line of sight and overlays.'});
        await page.setViewportSize(wide);await wait(400);
      }
      await layout(name+' landscape');
      if(motion)await burst(motion,i);
      const angles=[];
      step.turnAt=now();
      step.degrees=num(await controls.turn(yaw,name.includes('hedge')||name.includes('brook')?-.18:-.08,async(deg,p)=>{
        step.frames.push(await raw(pad(i)+'-'+name+'-'+String(deg).padStart(3,'0')));
        angles.push(name+' '+deg+' deg');
      }));
      step.done=now();
      sheet(name+'-panorama',step.frames,angles,{columns:2,width:545,ctx:'One slow turn at '+name+'. Views 45 degrees apart.',
        whatToLookFor: /hedge|brook|wheat/.test(name)?'Field edges, seams where hedges meet, holes, horizon and distant terrain.':
        'Check door destinations, missing faces, stairs, floating or overlapping props and close-up scale. Ignore normal camera turns.'});
      saveRun();
    }
  } finally {
    await controls.close().catch(()=>{});
    examineWork(run.bursts,flag);
  }
}

// Keep the Playwright original and cut brief, normal-speed examples with ffmpeg.
function shortVideo(out,run) {
  const times=['hall','treasury-stair','vault','bedchamber','hall-doors','courtyard','kitchen','gatehouse','cottage','field-gate','farmyard','paddock','plough','hedge-east','brook-west']
    .map(name=>run.stops.find(s=>s.name===name)).filter(s=>s?.done)
    .map(s=>run.bursts.find(b=>b.at>=s.arrived && b.at<s.turnAt)?.at ?? Math.max(0,s.turnAt-1));
  if(!times.length)return false;
  const args=['-hide_banner','-loglevel','error','-n'];
  for(const at of times)args.push('-ss',String(at),'-t','2.5','-i',join(out,'walk.webm'));
  const clips=times.map((_,i)=>'['+i+':v]').join('');
  args.push('-filter_complex',clips+'concat=n='+times.length+':v=1:a=0[v]','-map','[v]','-an',
    '-threads','3','-c:v','libx264','-pix_fmt','yuv420p','-movflags','+faststart',join(out,'highlights.mp4'));
  const r=spawnSync('ffmpeg',args,{windowsHide:true,timeout:120000});
  return r.status===0 && statSync(join(out,'highlights.mp4')).size>0;
}

function writeReport(out,run,shots,result){
  const reached=run.stops.filter(s=>s.pose?.region===s.region && Math.abs(s.degrees-360)<3).length;
  const complete=reached===stops.length && run.fullVideo && run.shortVideo && !run.failure;
  const lines=['# Kingdom playtest','',run.url,'',new Date(run.start).toISOString()+' · Chromium touch emulation · 852 × 393 and 393 × 852 · '+run.build,'',
    '**'+(complete?'Route recorded':'Incomplete run')+'** · '+reached+'/'+stops.length+' rooms or outdoor stops verified with a full turn. '+run.layout.length+' control layouts inspected.',
    '',run.fullVideo?'[Original Playwright video](walk.webm)':'Full video unavailable.',
    run.shortVideo?'[Short recording](highlights.mp4)':'Short recording unavailable. Check ffmpeg and the full recording.',
    '[Position, layout, times and motion samples](run.json)','',
    '## Checks needing attention','',...(run.failure?['- Walk interrupted during '+run.phase+'. '+run.failure]:[]),
    ...(run.findings.length?run.findings.map(f=>'- '+f):['No automatic finding in the completed steps.']),
    '','## Route and evidence','','Time is in seconds from recording start. Turns have eight views at 45° intervals. Compare doors and gestures against the original recording.',
    '','| Stop | Expected and reached | Start | Turn | Frames |','|---|---|---:|---:|---|'];
  for(const s of run.stops)lines.push('| '+s.name+' | '+s.region+' / '+(s.pose?.region??'unreached')+' | '+(s.arrived??'—')+' | '+(s.degrees??'—')+' | '+s.frames.map((f,i)=>'['+i*45+'°]('+f+')').join(' ')+' |');
  lines.push('','## Motion samples','','Distances are scene measurements over the sampled interval. Inspect the actual feet, loads, bodies and shadows for plausible motion.');
  for(const b of run.bursts)lines.push('- '+b.name+' at '+b.at+'s, '+b.seconds+' game seconds'+
    (b.workerMetres!=null?', worker displacement up to '+b.workerMetres+' m':'')+
    (b.oxMetres!=null?', ox '+b.oxMetres+' m':'')+(b.sackMetres!=null?', sack '+b.sackMetres+' m':''));
  lines.push('','## Contact sheets','',...shots.map(s=>'- ['+s.phase+']('+s.rel+') · '+(s.vision?'reviewed':'unreviewed')),
    '',...visionNotes(shots,result),'','## Limits','',
    'Desktop Chromium emulates touch and viewport sizes. This does not test iPhone hardware, Safari, safe areas, or sustained phone performance. A still cannot establish gait. Check motion in the recording. Missing rooms, missing reviews and unviewed directions are open checks. Model findings are leads until reproduced.');
  writeFileSync(join(out,'REPORT.md'),lines.join('\n')+'\n');
  return complete;
}

export async function runKingdom({argv,shared}){
  const val=(name,fallback)=>{const i=argv.indexOf('--'+name);return i<0?fallback:argv[i+1];};
  const url=new URL(val('url',LIVE));
  if(!['http:','https:'].includes(url.protocol)||url.username||url.password||url.search||url.hash)
    throw new Error('Use a plain URL for the live game or a local server.');
  const capUsd=Number(val('vision-cap',1)), minutes=Number(val('minutes',25));
  if(!Number.isFinite(minutes)||minutes<=0||!Number.isFinite(capUsd)||capUsd<0)throw new Error('Invalid duration or vision cap');
  if(val('only','phone')!=='phone')throw new Error('Kingdom uses the phone thumbstick. Use --only phone.');
  const stamp=fortWayne(), name=stamp.date+'_'+stamp.hm.replace(':','-')+'-kingdom-'+Date.now();
  const out=resolve(val('out',join(shared,'state','playtest',name)));
  mkdirSync(out,{recursive:true});
  // Refuse to mix files from separate runs, including partial recordings.
  for(const sub of ['walk.webm','highlights.mp4','run.json','REPORT.md','frames','shots-kingdom']){
    if(existsSync(join(out,sub)))throw new Error('Use a new output directory for this playtest');
  }
  for(const sub of ['frames','shots-kingdom']) mkdirSync(join(out,sub));
  console.log('Kingdom output '+out);
  const run={url:url.href,phase:'launch',build:'unknown build',start:Date.now(),stops:[],groups:[],crossings:[],layout:[],bursts:[],findings:[]};
  const saveRun=()=>save(join(out,'run.json'),run);
  const shots=[];
  const addFinding=note=>{if(!run.findings.includes(note))run.findings.push(note);};
  const pw=loadPlaywright();
  const exe=val('chromium',existsSync(pw.chromium.executablePath())?pw.chromium.executablePath():PROFILES.desktop.exe);
  const browser=await pw.chromium.launch({headless:true,...(existsSync(exe)?{executablePath:exe}:{})});
  let ctx,page,video;
  try{
    try{
      run.phase='load';
      ctx=await browser.newContext({viewport:wide,deviceScaleFactor:1,isMobile:true,hasTouch:true,
        recordVideo:{dir:out,size:{width:852,height:394}}});
      run.start=Date.now();
      page=await ctx.newPage(); video=page.video();
      page.setDefaultTimeout(12000);
      const hashes={};
      page.on('pageerror',e=>addFinding('Browser error '+e.name+' during '+run.phase));
      page.on('response',async r=>{
        const path=new URL(r.url()).pathname;
        if(r.status()>=400 && /\/(assets|vendor)\/|\.(mjs|css)$/.test(path))addFinding('HTTP '+r.status()+' for '+path.split('/').pop().slice(0,60));
        if(/\/(main\.mjs|world\.json)$/.test(path)) {
          try{hashes[path.split('/').pop()]=createHash('sha256').update(await r.body()).digest('hex').slice(0,12);}catch{}
        }
      });
      const response=await page.goto(url.href,{waitUntil:'domcontentloaded',timeout:60000});
      if(!response?.ok())throw new Error('Game did not load, HTTP '+response?.status());
      await page.waitForFunction(()=>window.__ready && window.KINGDOM?.ready3,null,{timeout:120000});
      await page.locator('#loading').waitFor({state:'hidden',timeout:30000});
      run.build=Object.entries(hashes).map(([file,hash])=>file+' '+hash).join(' · ') || 'unidentified build';
      run.phase='orientation checks';
      await capture(page,out,run,run.start+minutes*60000,saveRun);
    }catch(e){
      run.failure=String(e.message).split('\n')[0].replace(/https?:\/\/\S+/gi,'[URL]').slice(0,220);
      console.log('Walk stopped in '+run.phase+' — '+run.failure);
      if(page)await page.screenshot({path:join(out,'blocked.jpg'),timeout:5000}).catch(()=>{});
    }finally{
      await ctx?.close().catch(()=>{});
      if(video)try{
        const file=await video.path();
        if(statSync(file).size>0){renameSync(file,join(out,'walk.webm'));run.fullVideo=true;}
      }catch{addFinding('Playwright video unavailable');}
      saveRun();
    }
    if(run.groups.length){
      const auxiliary=await browser.newPage();
      try{
        for(const g of run.groups){
          const {frames,columns=2,width=480,...info}=g;
          const file=join(out,g.rel);
          const {changes,blackFrames}=await makeSheet(auxiliary,frames.map(f=>join(out,f)),file,g.labels,{columns,width});
          for(const idx of blackFrames)addFinding('Nearly black play area. Check camera obstruction in '+frames[idx]);
          if(blackFrames.length)info.problem=true;
          if(g.motion){
            g.changes=changes;
            if(changes.length && changes.every(d=>d && d.fraction<.0001))addFinding('Very little rendered change in '+g.phase+'. Recheck the subject.');
          }
          shots.push({...info,path:file});
        }
      }finally{await auxiliary.close();}
    }
  }catch(e){run.failure??='Unable to assemble all contact sheets. '+e.name;}
  finally{await browser.close();}
  if(run.fullVideo)run.shortVideo=shortVideo(out,run);
  saveRun();
  const manifest=()=>save(join(out,'shots-kingdom','manifest.json'),shots.map(({path,...info})=>info));
  manifest();
  const vision=!argv.includes('--no-vision');
  let result={skipped:vision?'pending':'--no-vision'};
  writeReport(out,run,shots,result);
  if(vision){
    try{
      result=await visionReview({target:'kingdom',sessions:[{outDir:out,profile:{label:'Chromium touch phone'},shots}],capUsd,maxImages:shots.length,log:console.log});
    }catch(e){result={skipped:'Vision failed ('+e.name+')'};}
  }
  manifest();run.vision=result;saveRun();
  const complete=writeReport(out,run,shots,result);
  const line='Kingdom playtest '+run.stops.filter(s=>s.done).length+'/'+stops.length+' turns, '+run.findings.length+' automatic flags, '+(result.n||0)+' images reviewed. '+(complete?'Route recorded.':'Run incomplete.');
  if(!argv.includes('--no-timeline')) appendFileSync(join(shared,'state','timeline.md'),'\n- '+stamp.date+' '+stamp.hm+' | '+line+' '+out.split(/[\\/]/).pop()+'/REPORT.md\n');
  console.log(line);
  if(!complete || (vision && (!result.n || !result.motionReviewed || result.errors))) process.exitCode=1;
}
