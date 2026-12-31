// live, parametric face: every expression is a set of numbers, so faces blend instead of popping
import {THREE} from './engine.js';
const D={lx:0,ly:0,o:1,oL:0,oR:0,b:0,bL:0,bR:0,a:0,aL:0,aR:0,mx:0,my:0,w:.5,h:0,c:.35,t:0,sk:0,tear:0,sweat:0,ck:.5,ey:0};
export const X={neutral:{},smile:{c:.9,w:.72,b:.12,ck:.9},grin:{c:1,w:.95,h:.42,t:1,b:.3,ck:1,o:.86},laugh:{c:1,w:.95,h:.8,t:1,b:.45,ck:1,o:.05,ey:1},smug:{c:.55,sk:.5,w:.6,oL:-.3,oR:-.18,bR:.5,bL:-.15,ck:.7},
 unsure:{c:-.1,w:.42,sk:-.25,bL:.55,bR:.1,aL:-.35,aR:-.35,o:1.05,ly:.1},flat:{c:0,w:.46,o:.72,b:-.18},dying:{c:.15,w:.62,o:1.05,b:.2,a:-.35},gulp:{c:-.35,w:.3,h:.06,o:1.12,b:.5,a:-.6,sweat:1},
 shock:{c:0,w:.3,h:.75,o:1.38,b:1},terror:{c:-.7,w:.85,h:.5,t:2,o:1.42,b:.8,a:-.75,sweat:1},squint:{c:-.2,w:.4,o:.42,b:-.4,a:.25,sk:.25},grit:{c:-.35,w:.85,h:.3,t:2,o:.6,b:-.45,a:.8,sweat:.6},angry:{c:-.55,w:.6,o:.72,b:-.5,a:.95},
 sad:{c:-.65,w:.5,o:.86,b:.15,a:-.85,ly:.25},cry:{c:-.9,w:.62,h:.16,o:.78,b:.3,a:-1,tear:1},happycry:{c:1,w:.9,h:.4,t:1,o:.62,b:.5,a:-.9,tear:1,ck:1},sleep:{c:.1,w:.3,h:.3,o:0,b:.05},numb:{c:-.12,w:.42,o:.8,b:0,a:-.3,ly:.3}};
export const mix=(...q)=>{const r={...D};let k=0;for(const[n,w]of q)k+=w;for(const p in D)r[p]=0;for(const[n,w]of q){const e={...D,...(typeof n=='string'?X[n]:n)};for(const p in D)r[p]+=e[p]*w/k}return r};
export function xface(P,skin,brow,O={}){const S=640,cv=document.createElement('canvas');cv.width=cv.height=S;const g=cv.getContext('2d'),t=new THREE.CanvasTexture(cv);t.colorSpace='srgb';t.anisotropy=8;let last='';
 const dk='#1a1220',shade='rgba(120,55,30,.28)';
 P.xset=(e,mo=null,bl=0)=>{const q=JSON.stringify([e,mo,bl],(k,v)=>typeof v=='number'?Math.round(v*60)/60:v);if(q==last)return t;last=q;g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,S,S);g.scale(S/200,S/200);g.lineCap='round';g.lineJoin='round';
  const ck=e.ck;g.fillStyle=`rgba(255,96,80,${.10+.22*ck})`;for(const s of[-1,1]){g.beginPath();g.ellipse(100+s*63,129-6*Math.max(0,e.c),17,10.5,0,0,7);g.fill()}
  const mh=mo==null?e.h:Math.max(e.h*.35,mo),push=6*Math.max(0,mh-.3);
  for(const s of[-1,1]){const o0=Math.max(0,e.o+(s<0?e.oL:e.oR))*(1-bl),x=100+s*37,y=93,rx=20.5,ry=25;
   if(o0<.12){g.strokeStyle=dk;g.lineWidth=6.5;g.beginPath();if(e.ey>.5)g.arc(x,y+9,15,Math.PI*1.12,Math.PI*1.88);else g.arc(x,y-6,16,Math.PI*.16,Math.PI*.84);g.stroke()}
   else{const oy=ry*Math.min(1.42,.18+o0*.86);g.save();g.beginPath();g.ellipse(x,y,rx*(o0>1?1+.05*(o0-1):1),oy,0,0,7);g.fillStyle='#fff';g.fill();g.clip();g.fillStyle='rgba(70,60,110,.22)';g.beginPath();g.ellipse(x,y-oy*1.05,rx*1.2,oy*.62,0,0,7);g.fill();
    const pr=o0>1.25?9.5:13.2,px=x+e.lx*9-s*1.5,py=y+e.ly*11;const ig=g.createRadialGradient(px,py+4,2,px,py,pr);ig.addColorStop(0,'#7a4a24');ig.addColorStop(.75,'#3a2012');ig.addColorStop(1,'#1c0f0a');g.fillStyle=ig;g.beginPath();g.arc(px,py,pr,0,7);g.fill();g.fillStyle='#0c0709';g.beginPath();g.arc(px,py,pr*.55,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(px+pr*.36,py-pr*.42,pr*.31,0,7);g.fill();g.globalAlpha=.6;g.beginPath();g.arc(px-pr*.4,py+pr*.42,pr*.15,0,7);g.fill();g.globalAlpha=1;
    if(e.ck>.8||e.c>.8){g.fillStyle=skin;g.beginPath();g.ellipse(x,y+oy+9,rx*1.5,13,0,0,7);g.fill()}g.restore();
    g.strokeStyle=dk;g.lineWidth=5.2;g.beginPath();g.ellipse(x,y,rx,oy,0,Math.PI*1.03,Math.PI*1.97);g.stroke();g.strokeStyle='rgba(90,40,30,.45)';g.lineWidth=2.2;g.beginPath();g.ellipse(x,y,rx,oy,0,Math.PI*.18,Math.PI*.82);g.stroke()}
   const by=60-(e.b+(s<0?e.bL:e.bR))*10-(o0>1?(o0-1)*12:0),an=(e.a+(s<0?e.aL:e.aR))*9;g.strokeStyle=brow;g.lineWidth=9.5;g.beginPath();g.moveTo(100+s*57,by-an*.75+3);g.quadraticCurveTo(100+s*39,by-6-Math.abs(an)*.1,100+s*19,by+an);g.stroke()}
  g.strokeStyle=shade;g.lineWidth=4;g.beginPath();g.moveTo(97,124);g.quadraticCurveTo(101,128.5,106,124);g.stroke();
  const mx=100+e.mx*10+e.sk*7,my=150+push*.4,w=13+e.w*31,cu=e.c*13,H=mh*27;
  const L=[mx-w,my-cu*.55+e.sk*7],R=[mx+w,my-cu*.55-e.sk*7];
  if(H<2.2){g.strokeStyle=dk;g.lineWidth=6;g.beginPath();g.moveTo(...L);g.quadraticCurveTo(mx,my+cu*1.35,...R);g.stroke()}
  else{const top=e.c>=0?my-cu*.55+Math.min(4,cu*.3):my-H*.75+cu*.4,bot=e.c>=0?my+H*1.35:my+H*.75;const sh=()=>{g.beginPath();if(Math.abs(e.c)<.22&&e.t<1){g.ellipse(mx,my,w*.82,H*.8,0,0,7);return}g.moveTo(...L);g.quadraticCurveTo(mx,e.c>=0?top:top-H*.45,...R);g.bezierCurveTo(R[0]-w*.08,bot,L[0]+w*.08,bot,...L);g.closePath()};sh();g.fillStyle='#43101f';g.fill();g.save();sh();g.clip();if(e.t<1.5){g.fillStyle='#ff7488';g.beginPath();g.ellipse(mx,bot-H*.22,w*.62,H*.42+2,0,0,7);g.fill();if(e.t>.4){g.fillStyle='#fff';g.fillRect(mx-w,Math.min(L[1],top)-8,w*2,8+H*.36)}}else{g.fillStyle='#fff';g.fillRect(mx-w,my-H*1.6,w*2,H*3.2);g.strokeStyle='rgba(60,40,60,.55)';g.lineWidth=2;for(let i=-3;i<=3;i++){g.beginPath();g.moveTo(mx+i*w*.29,my-H*1.6);g.lineTo(mx+i*w*.29,my+H*1.6);g.stroke()}g.lineWidth=2.6;g.beginPath();g.moveTo(mx-w,(top+bot)/2);g.lineTo(mx+w,(top+bot)/2);g.stroke()}g.restore();sh();g.strokeStyle=dk;g.lineWidth=4.6;g.stroke()}
  if(e.tear>.05)for(const s of[-1,1]){const x=100+s*44;g.globalAlpha=Math.min(1,e.tear);const q=g.createLinearGradient(0,110,0,186);q.addColorStop(0,'#bfe9ff');q.addColorStop(1,'#5fb8f5');g.fillStyle=q;g.beginPath();g.roundRect(x-5.5,113,11,70,5.5);g.fill();g.fillStyle='rgba(255,255,255,.75)';g.beginPath();g.roundRect(x-3,118,2.6,56,1.3);g.fill();g.globalAlpha=1}
  if(e.sweat>.05){g.globalAlpha=Math.min(1,e.sweat);g.fillStyle='#8fd3ff';g.beginPath();g.moveTo(174,42);g.bezierCurveTo(186,60,182,70,174,70);g.bezierCurveTo(166,70,163,60,174,42);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(171,62,2.4,0,7);g.fill();g.globalAlpha=1}
  if(O.m){g.fillStyle=brow;g.beginPath();g.moveTo(100,131);g.bezierCurveTo(82,124,66,134,60,143);g.bezierCurveTo(78,146,92,144,100,139);g.bezierCurveTo(108,144,122,146,140,143);g.bezierCurveTo(134,134,118,124,100,131);g.fill()}
  if(O.g){g.strokeStyle='#22222c';g.lineWidth=6.5;for(const s of[-1,1]){g.beginPath();g.roundRect(100+s*37-28,64,56,58,17);g.stroke();g.fillStyle='rgba(190,225,255,.13)';g.fill()}g.beginPath();g.moveTo(91,90);g.lineTo(109,90);g.stroke()}
  t.needsUpdate=true;return t};
 return t}
