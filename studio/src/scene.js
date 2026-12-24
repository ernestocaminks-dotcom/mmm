import * as T from '/node_modules/three/build/three.module.js';
import {drawCharacter} from './character.js';
const W=1080,H=1920,rnd=i=>{const x=Math.sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x)},cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const out=document.getElementById('c'),G=out.getContext('2d');
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H,false);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.NoToneMapping;
const M=(c,o={})=>new T.MeshLambertMaterial({color:c,flatShading:true,...o}),B=c=>new T.MeshBasicMaterial({color:c});
const mesh=(p,g,m,x=0,y=0,z=0,sh=true)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);o.castShadow=sh;o.receiveShadow=true;p.add(o);return o};
const box=(p,w,h,d,m,x,y,z,sh)=>mesh(p,new T.BoxGeometry(w,h,d),m,x,y,z,sh);
function sky(stops,sun){const c=document.createElement('canvas');c.width=540;c.height=960;const g=c.getContext('2d'),l=g.createLinearGradient(0,0,0,960);stops.forEach((s,i)=>l.addColorStop(i/(stops.length-1),s));g.fillStyle=l;g.fillRect(0,0,540,960);
  if(sun){const r=g.createRadialGradient(sun[0],sun[1],10,sun[0],sun[1],sun[2]);r.addColorStop(0,'#fff');r.addColorStop(.16,sun[3]);r.addColorStop(1,'transparent');g.fillStyle=r;g.fillRect(0,0,540,960)}const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return t}
function lights(s,{sun,at,int=2.6,hs,hg,hi=1.5}){s.add(new T.HemisphereLight(hs,hg,hi));const d=new T.DirectionalLight(sun,int);d.position.set(...at);d.castShadow=true;d.shadow.mapSize.set(2048,2048);const c=d.shadow.camera;c.left=c.bottom=-9;c.right=c.top=9;c.near=1;c.far=50;d.shadow.bias=-.0006;d.shadow.normalBias=.03;s.add(d)}
const iceM=()=>new T.MeshLambertMaterial({color:'#8fe3ff',emissive:'#2f9fe0',emissiveIntensity:.55,flatShading:true});
const pts=(s,n,col,size)=>{const p=[];for(let i=0;i<n;i++)p.push(mesh(s,new T.SphereGeometry(size*(.6+rnd(i)*.8),5,4),B(col),0,0,0,false));return p};
const SETS={
 pond(s,o){s.background=sky(['#5b8fd8','#a9cdf2','#ffe3b8'],o.cut?[400,560,260,'#ffe9b0']:null);s.fog=new T.Fog('#cfe0f4',22,60);lights(s,{sun:'#ffd9a0',at:[7,8,5],hs:'#bcd6ff',hg:'#7d74b8',int:2.5});
  const snow=M('#f4f7ff');mesh(s,new T.PlaneGeometry(400,400),snow,0,-.05,0,false).rotation.x=-Math.PI/2;
  const p=mesh(s,new T.CircleGeometry(6.4,40),M('#8cc9ee'),0,-.03,0,false);p.rotation.x=-Math.PI/2;p.scale.y=.8;
  for(let i=0;i<9;i++){const l=mesh(s,new T.PlaneGeometry(.04,1.2+rnd(i)*2),B('#d9f2ff'),(rnd(i+20)-.5)*8,-.02,(rnd(i+40)-.5)*6,false);l.rotation.set(-Math.PI/2,0,rnd(i+60)*3)}
  for(let i=0;i<26;i++){const a=rnd(i)*6.28,r=8+rnd(i+90)*12,x=Math.cos(a)*r,z=Math.sin(a)*r-3;if(z>4&&Math.abs(x)<8)continue;const k=.8+rnd(i+9)*.7;box(s,.3,1,.3,M('#7a4a35'),x,.4,z);for(let j=0;j<3;j++){mesh(s,new T.ConeGeometry((1.3-j*.32)*k,1.5*k,7),M(j%2?'#3f8f86':'#2f7a78'),x,1.3+j*.85*k,z);mesh(s,new T.ConeGeometry((.8-j*.2)*k,.7*k,7),snow,x,1.75+j*.85*k,z)}}
  for(const[x,z,k]of[[-3.6,-9,1],[5,-11,.8]]){box(s,3.4*k,2.2*k,2.6*k,M('#c8473c'),x,1.1*k,z);const r=mesh(s,new T.ConeGeometry(2.75*k,1.7*k,4),snow,x,3*k,z);r.rotation.y=Math.PI/4;box(s,.7*k,1.2*k,.1,M('#5b2f2a'),x,.6*k,z+1.33*k);for(const d of[-1.05,1.05])box(s,.6*k,.6*k,.1,B('#ffd66b'),x+d*k,1.25*k,z+1.33*k,false)}
  for(let i=0;i<6;i++){const m=mesh(s,new T.SphereGeometry(9,12,8),M('#dfe8fb'),-28+i*11,-3.4,-26,false);m.scale.y=.8}
  let ice,chips;if(o.cut){box(s,1.5,.02,1.0,B('#174a7c'),.0,-.01,.45,false);for(const[x,z,w,d]of[[0,-.1,1.7,.12],[0,1,1.7,.12],[-.8,.45,.12,1.1],[.8,.45,.12,1.1]])box(s,w,.12,d,M('#d8f3ff'),x,.02,z);ice=box(s,.62,.62,.62,iceM(),.5,-1,.35);chips=pts(s,22,'#e4faff',.05)}
  const fl=pts(s,60,'#ffffff',.035);
  return(t,u,d)=>{fl.forEach((f,i)=>f.position.set((rnd(i)-.5)*11+Math.sin(t+i),7-((t*1.1+rnd(i+7)*8)%8),(rnd(i+3)-.5)*9));
   if(ice){const q=cl((u-.3)*d/.26),up=q<=0?-1:-1+2.05*(1+.28*Math.sin(q*3.14))*Math.min(1,q*1.6);ice.position.y=up;ice.rotation.set(q*.35,q*1+t*.5,q*.2);chips.forEach((c,i)=>{const w=Math.max(0,(u-.3)*d);c.visible=w>0;c.position.set((rnd(i)-.5)*w*7+.3,w*(3+rnd(i+5)*4)-w*w*9,.5+(rnd(i+9)-.4)*w*5)})}}},
 deck(s){s.background=sky(['#ff7a4d','#ffb35c','#ffe08a'],[300,470,330,'#fff1b0']);s.fog=new T.Fog('#ffc078',25,70);lights(s,{sun:'#ffc27a',at:[-6,8,4],hs:'#ffd9b0',hg:'#7a3f86',int:2.7,hi:1.4});
  const sea=mesh(s,new T.PlaneGeometry(160,120,40,30),M('#19a7b8'),0,-1.6,-40,false);sea.rotation.x=-Math.PI/2;
  for(let i=0;i<16;i++)box(s,.56,.2,12,M(i%2?'#c98348':'#b87240'),-4.5+i*.6,.25,1);
  for(const x of[-3.2,3.2])mesh(s,new T.CylinderGeometry(.16,.2,9,8),M('#8a5230'),x,4.4,-2);
  for(let i=0;i<13;i++)box(s,.14,.95,.14,M('#8a5230'),-4.2+i*.7,.8,-2.6);box(s,9,.16,.26,M('#a5663a'),0,1.32,-2.6);
  for(const[x,z]of[[-1.75,.2],[1.7,-.5],[2.3,.7]]){mesh(s,new T.CylinderGeometry(.42,.42,1.05,12),M('#a9602f'),x,.87,z);for(const y of[.55,1.2])mesh(s,new T.CylinderGeometry(.445,.445,.09,12),M('#4b3a4a'),x,y,z)}
  const sail=mesh(s,new T.SphereGeometry(4,20,12,0,Math.PI,.5,1.5),M('#fff6e4',{side:2,emissive:'#ffe2b0',emissiveIntensity:.35}),0,6.6,-4.2);sail.scale.set(.8,1,.35);for(const y of[4.35,8.6])mesh(s,new T.CylinderGeometry(.11,.11,6.6,8),M('#8a5230'),0,y,-3.3).rotation.z=Math.PI/2;
  for(const[x,z,k]of[[-6,-17,1],[7,-20,1.2]]){const is=mesh(s,new T.SphereGeometry(5*k,16,10),M('#f7d58c'),x,-3.2,z);is.scale.y=.7;for(let j=0;j<3;j++){const px=x+(j-1)*1.9,b=new T.Group();b.position.set(px,0,z+1);b.rotation.z=(j-1)*-.14;s.add(b);mesh(b,new T.CylinderGeometry(.14,.24,5.4*k,7),M('#9c6236'),0,2.4*k,0);for(let q=0;q<7;q++){const l=mesh(b,new T.ConeGeometry(.42,2.7,4),M(q%2?'#2f9d5b':'#43b86a'),0,5*k,0);l.geometry.translate(0,1.3,0);l.rotation.set(0,q*.9,-1.75,'YXZ');l.scale.z=.3}}}
  const g=[];for(let i=0;i<4;i++){const a=new T.Group();for(const d of[-1,1]){const w=box(a,.7,.06,.2,B('#ffffff'),d*.32,0,0,false);w.userData.d=d}s.add(a);g.push(a)}
  return(t)=>{const p=sea.geometry.attributes.position;for(let i=0;i<p.count;i++)p.setZ(i,.35*Math.sin(p.getX(i)*.5+t*2)+.25*Math.cos(p.getY(i)*.7+t*1.6));p.needsUpdate=true;g.forEach((a,i)=>{a.position.set(-4+i*2.4+t*.9,5.4+rnd(i)*1.6,-7);a.children.forEach(w=>w.rotation.z=w.userData.d*(.35+.4*Math.sin(t*9+i)))})}},
 dream(s){s.background=sky(['#ff5fa2','#ff9a76','#ffd86b']);lights(s,{sun:'#fff0c0',at:[4,9,7],hs:'#ffe1ee',hg:'#b04a9a',int:2.2,hi:1.6});
  const rays=new T.Group();rays.position.set(0,2.6,-7);s.add(rays);for(let i=0;i<14;i++){const sh=new T.Shape();sh.moveTo(0,0);sh.lineTo(-1.3,14);sh.lineTo(1.3,14);const r=new T.Mesh(new T.ShapeGeometry(sh),new T.MeshBasicMaterial({color:'#fff3b0',transparent:true,opacity:.35}));r.rotation.z=i/14*6.283;rays.add(r)}
  for(let i=0;i<34;i++){const c=mesh(s,new T.SphereGeometry(1+rnd(i)*.7,14,10),M('#fff0f4',{flatShading:false}),(rnd(i+5)-.5)*11,-.95+rnd(i+8)*.25,(rnd(i+3)-.6)*7);c.scale.y=.75}
  mesh(s,new T.CylinderGeometry(.6,.78,1.3,20),M('#fff7e2'),0,.75,1.1);mesh(s,new T.CylinderGeometry(.74,.74,.12,20),M('#ffc933'),0,1.42,1.1);const cu=mesh(s,new T.SphereGeometry(.6,18,12),M('#d32f5e',{flatShading:false}),0,1.6,1.1);cu.scale.y=.38;
  const ice=box(s,.62,.62,.62,iceM(),0,2.15,1.1),sp=pts(s,12,'#ffffff',.03);
  return(t)=>{rays.rotation.z=t*.35;ice.rotation.y=t*1.5;ice.position.y=2.2+.08*Math.sin(t*5);sp.forEach((p,i)=>{const a=i*.8+t*1.4;p.position.set(Math.cos(a)*(.7+rnd(i)*.6),1.6+((t*.8+rnd(i+4))%1.5),1.1+Math.sin(a)*.7)})}},
 harbor(s,o){const v=o.tavern;s.background=sky(v?['#2a1c44','#4b2a55','#7a3a4c']:['#7f9cc4','#b7c6dd','#f0dcc6']);lights(s,v?{sun:'#ffb060',at:[-4,1.6,7],hs:'#8a6bb0',hg:'#ff9a50',int:2.3,hi:1.2}:{sun:'#ffe0b4',at:[-5,9,8],hs:'#c6d4f0',hg:'#7a6390',int:2.3,hi:1.4});
  for(let i=0;i<22;i++)for(let j=0;j<8;j++)box(s,.96,.2,.96,M(['#9a92ac','#a8a0b8','#8d86a2'][Math.floor(rnd(i*9+j)*3)]),-10.5+i+(j%2)*.5,-.1,-1.4+j,false);
  const doors=[],wl=M(v?'#8a4f38':'#b5694e');
  if(v){for(let i=0;i<14;i++)box(s,.76,7,.2,M(i%2?'#8a4f38':'#7a4432'),-5+i*.78,3.4,-1.6);for(const x of[-2.1,2.1]){box(s,1.3,1.7,.1,B('#ffc964'),x,3.7,-1.46,false);box(s,.1,1.7,.16,M('#4a2a2a'),x,3.7,-1.42);box(s,1.3,.1,.16,M('#4a2a2a'),x,3.7,-1.42)}
   for(const x of[-1.15,1.15]){box(s,.05,1,.05,M('#2a1626'),x,4.9,-.6);box(s,.34,.46,.34,B('#ffe08a'),x,4.25,-.6,false)}const l=new T.PointLight('#ff9d45',14,9);l.position.set(.6,.5,2.6);s.add(l)}
  else{for(const x of[-6.1,-1.7,1.7,6.1])box(s,Math.abs(x)>5?3.2:1.4,6.5,.5,wl,x,3.25,0);for(const x of[-3.4,0,3.4])box(s,2.1,3.3,.5,wl,x,4.85,0);box(s,16,.35,.9,M('#5d3a4a'),0,6.6,.1);
   for(let i=0;i<40;i++)box(s,.55,.2,.06,M('#c67c5e'),-7+rnd(i)*14,3.5+Math.floor(rnd(i+50)*11)*.27,.26,false);
   [-3.4,0,3.4].forEach((x,i)=>{box(s,3,6,.1,B('#ff9f3f'),x,2.4,-2.2,false);box(s,2.2,.22,.7,M('#5d3a4a'),x,3.25,.05);const p=new T.Group();p.position.set(x-1,0,.05);s.add(p);const c=['#2f7f8f','#8f3550','#4c7a3f'][i];box(p,2,3.1,.14,M(c),1,1.57,0);for(const y of[.6,2.5])box(p,1.9,.16,.06,M('#2f2338'),1,y,.1);mesh(p,new T.SphereGeometry(.09,8,6),B('#ffd257'),1.75,1.5,.14);doors.push(p)})
   for(const[x,z]of[[-1.7,.9],[1.7,.9]]){box(s,.8,.8,.8,M('#c08a4e'),x,.4,z);box(s,.86,.1,.86,M('#8a5a32'),x,.75,z)}}
  const du=pts(s,o.doors?30:0,'#e8d8c8',.06);
  return(t,u,d)=>{doors.forEach((p,i)=>{const q=cl((u-o.doors[i])*d/.1+1);p.rotation.y=1.75*(1-q*q)});du.forEach((p,i)=>{const k=i%3,w=(u-o.doors[k])*d;p.visible=w>0&&w<.5;p.position.set([-3.4,0,3.4][k]+(rnd(i)-.5)*(2+w*3),rnd(i+4)*3,.3+w*2*rnd(i+9))})}}
};
let story,tm,built=[];const caps=[];
window.boot=async(a,b)=>{story=a;tm=b;const f=new FontFace('Cap','url(/assets/Rubik-Black.ttf)');await f.load();document.fonts.add(f);
 const starts=tm.shots.map(s=>s.start);let cur=null;
 for(const w of tm.words){const nw=cur&&(cur.n>=2||/[.,?!]"?$/.test(cur.x)||(cur.x+w.w).length>11||starts.some(s=>s>cur.t+.05&&s<=w.t+.05));if(!cur||nw){cur&&(cur.e=w.t);caps.push(cur={t:w.t,x:w.w,n:1,e:1e9})}else{cur.x+=' '+w.w;cur.n++}}
 story.shots.forEach((sh,i)=>{const s=new T.Scene(),up=SETS[sh.set](s,sh.opt||{});const ch=sh.chars.map((c,j)=>{const cv=document.createElement('canvas');cv.width=1280;cv.height=1600;const tx=new T.CanvasTexture(cv);tx.colorSpace=T.SRGBColorSpace;tx.generateMipmaps=false;tx.minFilter=T.LinearFilter;const h=c.h/.78;const g=new T.PlaneGeometry(h*.8,h);g.translate(0,h*.47,0);
   const m=new T.Mesh(g,new T.MeshLambertMaterial({map:tx,emissiveMap:tx,emissive:'#fff',emissiveIntensity:.62,color:'#b9b4bc',transparent:true,alphaTest:.04,side:2}));m.castShadow=true;m.customDepthMaterial=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking,map:tx,alphaTest:.5,side:2});s.add(m);return{c,cv,tx,m,seed:i*3+j}});built.push({s,up,ch})})};
const E={linear:x=>x,snap:x=>1-Math.pow(1-x,6),plunge:x=>x<.45?.5*Math.pow(x/.45,2)*1.86:.93+.07*(1-Math.pow(1-(x-.45)/.55,2))};
window.draw=n=>{const t=n/story.fps+1e-6;let i=tm.shots.findIndex(s=>t<s.end);if(i<0)i=tm.shots.length-1;const z=tm.shots[i],sh=story.shots[i],b=built[i],d=z.end-z.start,u=cl((t-z.start)/d),env=tm.env[Math.min(n,tm.env.length-1)];
 b.up(t,u,d);const e=E[sh.ease||'linear'](u),[p,q]=sh.cam,L=(x,y)=>x+(y-x)*e,cam=new T.PerspectiveCamera(L(p.fov,q.fov),W/H,.1,200);let k=0;for(const s of sh.shake||[]){const w=(u-s.at)*d;if(w>=0)k+=s.a*Math.exp(-w*11)}
 const jx=k*Math.sin(n*2.7),jy=k*Math.cos(n*3.4);cam.position.set(L(p.p[0],q.p[0])+jx,L(p.p[1],q.p[1])+jy,L(p.p[2],q.p[2]));cam.lookAt(L(p.l[0],q.l[0])+jx*.6,L(p.l[1],q.l[1])+jy*.6,L(p.l[2],q.l[2]));
 for(const o of b.ch){const c=o.c;let kk=c.keys[0];for(const x of c.keys)if(u>=x.at)kk=x;const g=o.cv.getContext('2d');g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,1280,1600);g.scale(1.6,1.6);if(c.flip){g.translate(800,0);g.scale(-1,1)}
  drawCharacter(g,story.cast[c.who],{...kk,t,since:(u-kk.at)*d,env:c.talk?env:0,walk:c.walk?t*13:0,block:c.block,sweat:c.sweat,coin:c.coin,seed:o.seed});o.tx.needsUpdate=true;
  const P=c.p,Q=c.to||P;o.m.position.set(P[0]+(Q[0]-P[0])*u,P[1]+(c.walk?Math.abs(Math.sin(t*13))*.07:0),P[2]);o.m.rotation.y=Math.atan2(cam.position.x-o.m.position.x,cam.position.z-o.m.position.z)*.8}
 R.render(b.s,cam);G.globalCompositeOperation='source-over';G.globalAlpha=1;G.filter='none';G.drawImage(R.domElement,0,0);
 G.save();G.globalCompositeOperation='soft-light';G.globalAlpha=.55;G.drawImage(sm(R.domElement),0,0,W,H);G.globalCompositeOperation='screen';G.globalAlpha=.16;G.drawImage(sc,0,0,W,H);G.restore();
 const v=G.createRadialGradient(W/2,H*.48,H*.32,W/2,H*.48,H*.66);v.addColorStop(0,'rgba(40,10,50,0)');v.addColorStop(1,'rgba(40,10,50,.5)');G.fillStyle=v;G.fillRect(0,0,W,H);
 const c=caps.find(c=>t>=c.t-.03&&t<c.e-.03);if(c){const w=t-c.t+.03,s=1+.16*Math.exp(-w*22)*Math.cos(w*30);G.save();G.translate(W/2,1356);G.scale(s,s);G.font='118px Cap';const mw=G.measureText(c.x).width;if(mw>900)G.scale(900/mw,900/mw);G.textAlign='center';G.textBaseline='middle';G.lineJoin='round';G.strokeStyle='#120812';G.lineWidth=26;G.strokeText(c.x,0,6);G.fillStyle='#fff';G.fillText(c.x,0,0);G.restore()}
};
const sc=document.createElement('canvas');sc.width=68;sc.height=120;const sg=sc.getContext('2d');sg.imageSmoothingQuality='high';function sm(x){sg.filter='blur(3px)';sg.drawImage(x,0,0,68,120);return sc}
