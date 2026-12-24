// Draws one character on a 2D canvas. Units: 800x1000, feet at y=970, head top near y=190.
const INK='#2a1626', TAU=Math.PI*2;
const POSES={ // hands [lx,ly,rx,ry], lean in radians
 idle:[250,700,550,700,0], hips:[270,660,530,660,0], up:[190,250,610,250,0], wave:[250,690,640,260,.04],
 hold:[300,640,500,640,0], hug:[290,650,510,650,0], saw:[370,640,430,600,.1], cross:[455,600,345,600,0], shrug:[170,560,630,560,-.03]};
const EL={hips:[185,590,615,590],shrug:[230,660,570,660],cross:[270,640,530,640]};
export function drawIce(g,x,y,s){
  g.save();g.translate(x,y);g.shadowColor='#7fe0ff';g.shadowBlur=60;
  const P=(c,p)=>{g.fillStyle=c;g.beginPath();p.forEach(([a,b],i)=>i?g.lineTo(a*s,b*s):g.moveTo(a*s,b*s));g.closePath();g.fill()};
  P('#8fe3ff',[[-1,-.55],[-.6,-.95],[1.15,-.95],[1.15,.4],[.8,.8],[-1,.8]]);g.shadowBlur=0;
  P('#e2faff',[[-1,-.55],[-.6,-.95],[1.15,-.95],[.8,-.55]]);P('#4fb4ea',[[.8,-.55],[1.15,-.95],[1.15,.4],[.8,.8]]);
  P('#8fe3ff',[[-1,-.55],[.8,-.55],[.8,.8],[-1,.8]]);P('rgba(255,255,255,.75)',[[-.8,-.35],[-.35,-.35],[-.8,.25]]);
  P('rgba(255,255,255,.4)',[[.2,.6],[.6,.1],[.6,.3],[.4,.6]]);
  g.strokeStyle=INK;g.lineWidth=9;g.lineJoin='round';g.beginPath();[[-1,-.55],[-.6,-.95],[1.15,-.95],[1.15,.4],[.8,.8],[-1,.8]].forEach(([a,b],i)=>i?g.lineTo(a*s,b*s):g.moveTo(a*s,b*s));g.closePath();g.stroke();g.restore();
}
export function drawCharacter(g,c,st){
  const {pose='idle',eyes='open',mouth='smile',t=0,since=9,env=0,walk=0,laugh,block,sweat,coin,seed=0}=st;
  const P=POSES[pose],k=since<.3?Math.exp(-since*13)*Math.cos(since*32):0;
  const sq=1-.13*k+(laugh?.035*Math.sin(t*30+seed):.008*Math.sin(t*4+seed));
  g.save();g.translate(400,970);g.scale(1/Math.sqrt(sq),sq);g.rotate(P[4]+(walk?.05*Math.sin(walk):0));g.translate(-400,-970);
  g.lineCap=g.lineJoin='round';
  const O=(w=10)=>{g.strokeStyle=INK;g.lineWidth=w;g.stroke()};
  const limb=(p,w,col)=>{for(const[W,C]of[[w+18,INK],[w,col]]){g.strokeStyle=C;g.lineWidth=W;g.beginPath();g.moveTo(p[0],p[1]);g.quadraticCurveTo(p[2],p[3],p[4],p[5]);g.stroke()}};
  const s=walk?Math.sin(walk)*46:0,L=[330-s,950-Math.max(0,s)*.7],R=[470+s,950-Math.max(0,-s)*.7];
  for(const[f,x]of[[L,350],[R,450]]){limb([x,790,(x+f[0])/2,870,f[0],f[1]-18],40,'#4a3550');g.beginPath();g.ellipse(f[0]+(x<400?-8:8),f[1],42,20,0,0,TAU);g.fillStyle='#3a2233';g.fill();O(8)}
  g.beginPath();g.moveTo(312,530);g.lineTo(488,530);g.quadraticCurveTo(530,700,540,830);g.quadraticCurveTo(400,862,260,830);g.quadraticCurveTo(270,700,312,530);g.closePath();g.fillStyle=c.coat;g.fill();
  g.save();g.clip();g.fillStyle='rgba(50,10,60,.2)';g.fillRect(445,500,130,370);g.restore();O();
  g.beginPath();g.moveTo(400,560);g.lineTo(400,842);O(6);
  if(c.buttons){g.fillStyle='#ffd257';for(let i=0;i<3;i++)for(const x of[365,435]){g.beginPath();g.arc(x,620+i*66,13,0,TAU);g.fill();O(5)}}
  if(c.patch){g.fillStyle='#e2b04a';g.save();g.translate(322,772);g.rotate(-.12);g.fillRect(-32,-30,64,60);g.strokeStyle=INK;g.lineWidth=5;g.setLineDash([10,8]);g.strokeRect(-32,-30,64,60);g.restore()}
  // head
  const hy=355+(laugh?10*Math.sin(t*30+seed):0)-env*8,hr=c.head;
  const hp=()=>{g.beginPath();
  if(hr==='square')g.roundRect(252,hy-150,296,300,82);else if(hr==='wide')g.ellipse(400,hy+5,186,150,0,0,TAU);
  else if(hr==='tall')g.roundRect(282,hy-170,236,322,112);else if(hr==='tri'){g.moveTo(400,hy-165);g.bezierCurveTo(510,hy-160,580,hy+150,480,hy+150);g.lineTo(320,hy+150);g.bezierCurveTo(220,hy+150,290,hy-160,400,hy-165)}
  else g.arc(400,hy,152,0,TAU)};hp();
  g.fillStyle=c.skin;g.fill();g.save();g.clip();g.fillStyle='rgba(120,30,70,.16)';g.beginPath();g.ellipse(560,hy+60,120,230,.2,0,TAU);g.fill();
  if(c.hair){g.fillStyle=c.hair;g.beginPath();g.moveTo(200,hy-220);g.lineTo(600,hy-220);g.lineTo(600,hy-70);g.quadraticCurveTo(500,hy-120,440,hy-82);g.quadraticCurveTo(380,hy-125,320,hy-78);g.quadraticCurveTo(280,hy-90,240,hy-40);g.lineTo(200,hy-40);g.fill()}
  g.fillStyle='rgba(255,90,90,.28)';for(const x of[300,500]){g.beginPath();g.ellipse(x,hy+45,30,18,0,0,TAU);g.fill()}g.restore();hp();O(11);
  // eyes
  const blink=((t+seed*.7)%2.9)<.09&&eyes!=='happy';
  for(const d of[-1,1]){const x=400+d*62,y=hy-8;
    if(eyes==='happy'||blink){g.beginPath();if(blink){g.moveTo(x-30,y);g.lineTo(x+30,y)}else{g.moveTo(x-32,y+14);g.quadraticCurveTo(x,y-42,x+32,y+14)}O(13);continue}
    const r=eyes==='wide'?46:36;g.save();g.beginPath();g.ellipse(x,y,r*.86,r,0,0,TAU);g.fillStyle='#fff';g.fill();O(8);g.clip();
    g.fillStyle=INK;g.beginPath();g.arc(x+(eyes==='side'?17:0),y+(eyes==='side'?-4:3),eyes==='wide'?13:20,0,TAU);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(x+(eyes==='side'?22:6),y-6,6,0,TAU);g.fill();
    if(eyes==='half'){g.fillStyle=c.skin;g.fillRect(x-60,y-70,120,64);g.fillStyle='rgba(120,30,70,.16)';g.fillRect(x-60,y-70,120,64);g.beginPath();g.moveTo(x-60,y-6);g.lineTo(x+60,y-6);O(9)}g.restore();
    const by=y-(eyes==='wide'?72:56),tl=eyes==='focus'?16*d:eyes==='wide'?6*d:0;g.beginPath();g.moveTo(x-30,by-(-tl));g.lineTo(x+30,by-tl);O(13)}
  // mouth
  const my=hy+72,open=(w,h,teeth)=>{const mp=()=>{g.beginPath();g.moveTo(400-w,my-8);g.quadraticCurveTo(400,my-16,400+w,my-8);g.bezierCurveTo(400+w,my+h,400-w,my+h,400-w,my-8);g.closePath()};mp();g.fillStyle='#7a1f3a';g.fill();g.save();g.clip();if(teeth){g.fillStyle='#fff';g.fillRect(300,my-24,200,26)}g.fillStyle='#ff7d8a';g.beginPath();g.ellipse(400,my+h*.72,w*.6,h*.28,0,0,TAU);g.fill();g.restore();mp();O(9)};
  const line=(a,b)=>{g.beginPath();g.moveTo(354,my+a);g.quadraticCurveTo(400,my+b,446,my+a);O(11)};
  if(mouth==='talk')env>.12?open(34+env*20,18+env*62,1):line(2,6);else if(mouth==='open')open(62,82+(laugh?14*Math.sin(t*30):0),1);else if(mouth==='grin')open(66,58,1);
  else if(mouth==='smile')line(-6,32);else if(mouth==='flat')line(4,4);else if(mouth==='frown')line(18,-16);
  else if(mouth==='wobble'){g.beginPath();for(let i=0;i<=20;i++)g.lineTo(352+i*4.8,my+8*Math.sin(i*.95+t*14));O(11)}
  else if(mouth==='grit'){g.beginPath();g.roundRect(346,my-16,108,40,14);g.fillStyle='#fff';g.fill();O(9);g.beginPath();for(const x of[373,400,427]){g.moveTo(x,my-14);g.lineTo(x,my+22)}g.moveTo(348,my+4);g.lineTo(452,my+4);O(5)}
  if(c.stache){g.fillStyle=c.stache;g.beginPath();const u=env*14;g.moveTo(400,hy+36);g.bezierCurveTo(470,hy+12,540,hy+70-u,592,hy+18-u);g.bezierCurveTo(590,hy+112-u,470,hy+110-u,400,hy+66);g.bezierCurveTo(330,hy+110-u,210,hy+112-u,208,hy+18-u);g.bezierCurveTo(260,hy+70-u,330,hy+12,400,hy+36);g.fill();O(8)}
  // hats
  if(c.hat==='captain'){g.beginPath();g.moveTo(238,hy-92);g.bezierCurveTo(200,hy-225,600,hy-225,562,hy-92);g.closePath();g.fillStyle='#fff7ea';g.fill();O();g.beginPath();g.roundRect(236,hy-122,328,44,12);g.fillStyle='#262a55';g.fill();O();g.beginPath();g.ellipse(400,hy-74,150,22,0,0,Math.PI);g.fillStyle='#181a38';g.fill();O(8);g.beginPath();g.arc(400,hy-128,24,0,TAU);g.fillStyle='#ffd257';g.fill();O(7)}
  if(c.hat==='beanie'){g.beginPath();g.moveTo(272,hy-80);g.bezierCurveTo(270,hy-235,530,hy-235,528,hy-80);g.closePath();g.fillStyle='#3d6db5';g.fill();O();g.beginPath();g.roundRect(262,hy-108,276,42,18);g.fillStyle='#5e8fd6';g.fill();O()}
  if(c.hat==='straw'){g.beginPath();g.moveTo(300,hy-100);g.lineTo(326,hy-200);g.lineTo(474,hy-200);g.lineTo(500,hy-100);g.closePath();g.fillStyle='#ffdf8a';g.fill();O();g.beginPath();g.ellipse(400,hy-98,205,32,0,0,TAU);g.fillStyle='#f3c763';g.fill();O()}
  if(c.scarf){g.fillStyle=c.scarf;const w=Math.sin(t*5)*14;g.beginPath();g.moveTo(452,535);g.quadraticCurveTo(520+w,610,500+w,712);g.lineTo(446+w,706);g.quadraticCurveTo(462,620,420,550);g.closePath();g.fill();O(9);g.beginPath();g.roundRect(292,488,216,66,32);g.fill();O()}
  // arms
  const j=pose==='saw'?Math.sin(t*28)*34:0,wv=pose==='wave'?Math.sin(t*14+seed)*30:pose==='up'?Math.sin(t*16+seed)*12:0;
  const h=[P[0],P[1]+j+(pose==='up'?wv:0),P[2]+(pose==='wave'?wv:0),P[3]+j-(pose==='up'?wv:0)],e=EL[pose]||[(318+h[0])/2-34,(580+h[1])/2+20,(482+h[2])/2+34,(580+h[3])/2+20];
  const ice=block||pose==='hug'||(pose==='hold'&&st.block!==false);
  if(ice)drawIce(g,390,pose==='hug'?660:650,pose==='hug'?118:104);
  if(pose==='saw'){g.save();g.translate(400,620+j);g.beginPath();g.moveTo(-26,30);g.lineTo(26,30);g.lineTo(12,420);g.lineTo(-12,420);g.closePath();g.fillStyle='#dfe7f2';g.fill();O(7);g.beginPath();g.roundRect(-74,-8,148,40,18);g.fillStyle='#a8622e';g.fill();O(8);g.restore()}
  limb([318,580,e[0],e[1],h[0],h[1]],40,c.coat);limb([482,580,e[2],e[3],h[2],h[3]],40,c.coat);
  if(coin){for(const x of pose==='up'?[h[0],h[2]]:[h[2]]){g.beginPath();g.arc(x,(x===h[0]?h[1]:h[3])-46,40,0,TAU);g.fillStyle='#ffc933';g.fill();O(9);g.beginPath();g.arc(x,(x===h[0]?h[1]:h[3])-46,24,0,TAU);g.strokeStyle='#fff0b0';g.lineWidth=7;g.stroke()}}
  for(const[x,y]of[[h[0],h[1]],[h[2],h[3]]]){g.beginPath();g.arc(x,y,29,0,TAU);g.fillStyle=c.skin;g.fill();O(9)}
  if(sweat)for(let i=0;i<3;i++){const u=(t*1.5+i/3)%1,x=[270,545,515][i];g.globalAlpha=1-u;g.beginPath();g.ellipse(x+(x<400?-u*30:u*30),hy-70+i*22+u*140,11,17,0,0,TAU);g.fillStyle='#7fd8ff';g.fill();O(5);g.globalAlpha=1}
  g.restore();
}
