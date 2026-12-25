// usage: node src/render.mjs story.json outdir [workers | stills:f1,f2,...]
import fs from 'fs';import http from 'http';import path from 'path';import {createRequire} from 'module';import {spawnSync} from 'child_process';
const {chromium}=createRequire(import.meta.url)('playwright');const [,,st,out,arg='3']=process.argv;
const story=JSON.parse(fs.readFileSync(st)),tm=JSON.parse(fs.readFileSync(`${out}/timing.json`)),root=path.resolve(import.meta.dirname,'..');
const srv=http.createServer((q,r)=>{const f=path.join(root,path.normalize(q.url.split('?')[0]));if(!f.startsWith(root)||!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':{'.js':'text/javascript','.html':'text/html','.ttf':'font/ttf'}[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r)}).listen(0,'127.0.0.1');
await new Promise(r=>srv.on('listening',r));const url=`http://127.0.0.1:${srv.address().port}/src/index.html`;
const stills=arg.startsWith('stills:')?arg.slice(7).split(',').map(Number):null,W=stills?2:+arg,list=stills||[...Array(tm.frames).keys()],dir=`${out}/${stills?'stills':'frames'}`;fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir,{recursive:true});
const t0=Date.now();let next=0;
await Promise.all([...Array(W)].map(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage();p.on('pageerror',e=>{console.error(e.message);process.exit(1)});p.on('console',m=>m.type()==='error'&&console.error(m.text().slice(0,400)));
 await p.goto(url);await p.waitForFunction('window.boot');await p.evaluate(([a,c])=>window.boot(a,c),[story,tm]);
 while(next<list.length){const n=list[next++];const d=await p.evaluate(n=>{window.draw(n);return document.getElementById('c').toDataURL('image/jpeg',.95)},n);fs.writeFileSync(`${dir}/${String(n).padStart(5,'0')}.jpg`,Buffer.from(d.slice(23),'base64'))}await b.close()}));srv.close();
console.log(`${list.length} frames in ${((Date.now()-t0)/1000).toFixed(1)}s`);
if(!stills){const r=spawnSync('ffmpeg',['-y','-loglevel','error','-framerate',story.fps,'-i',`${dir}/%05d.jpg`,'-i',`${out}/mix.wav`,'-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',`${out}/video.mp4`],{stdio:'inherit'});process.exit(r.status)}
