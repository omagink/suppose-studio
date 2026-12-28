import * as THREE from 'three';
import {RoundedBoxGeometry} from './node_modules/three/examples/jsm/geometries/RoundedBoxGeometry.js';
import {mergeGeometries} from './node_modules/three/examples/jsm/utils/BufferGeometryUtils.js';
export {THREE};
export const W=1080,H=1920;
export const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), es=u=>{u=cl(u);return u*u*(3-2*u)}, pr=(t,a,b)=>es((t-a)/(b-a)), lerp=(a,b,u)=>a+(b-a)*u, bk=u=>{u=cl(u);return 1+2.7*(u-1)**3+1.7*(u-1)**2};
export function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const sc=new THREE.Scene(); export const scene=sc;
export const cam=new THREE.PerspectiveCamera(45,W/H,.1,600);
const R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true}); R.setSize(W,H,false); R.shadowMap.enabled=true; R.shadowMap.type=THREE.PCFSoftShadowMap; R.toneMapping=THREE.ACESFilmicToneMapping; R.toneMappingExposure=1.15;
const hemi=new THREE.HemisphereLight('#cfe6ff','#6a7a58',1.6), sun=new THREE.DirectionalLight('#fff0d0',3); sun.castShadow=true; sun.shadow.mapSize.set(2048,2048); sun.shadow.bias=-.0006; sun.shadow.normalBias=.04; sc.add(hemi,sun,sun.target);
const pt=[0,1].map(()=>{const p=new THREE.PointLight('#ffcf8a',0,40,1.6);sc.add(p);return p});
export function light(o={}){const d={sky:['#4aa3ff','#cfeeff'],hs:'#cfe6ff',hg:'#6a7a58',hi:1.6,s:'#fff0d0',si:3,sp:[18,34,22],at:[0,0,0],box:34,fog:[90,260],pts:[],...o};
 hemi.color.set(d.hs);hemi.groundColor.set(d.hg);hemi.intensity=d.hi;sun.color.set(d.s);sun.intensity=d.si;sun.target.position.set(...d.at);sun.position.set(d.at[0]+d.sp[0],d.at[1]+d.sp[1],d.at[2]+d.sp[2]);
 const c=sun.shadow.camera;c.left=c.bottom=-d.box;c.right=c.top=d.box;c.near=1;c.far=140;c.updateProjectionMatrix();sc.background=skyTex(...d.sky);sc.fog=new THREE.Fog(d.sky[1],...d.fog);
 pt.forEach((p,i)=>{const q=d.pts[i];p.intensity=q?q.i:0;if(q){p.position.set(...q.p);p.color.set(q.c||'#ffcf8a');p.distance=q.d||40}})}
export const DAY={},DUSK={sky:['#5a4a9a','#ffb27a'],hs:'#c9b6ff',hg:'#6a5a58',hi:1.4,s:'#ffb070',si:2.6,sp:[-30,16,20]},NIGHT={sky:['#050a22','#1c2a5a'],hs:'#5a78c8',hg:'#28304e',hi:2.3,s:'#9fbcff',si:2.2,sp:[-16,30,20],fog:[60,190]},ROOM={sky:['#20242e','#20242e'],hs:'#fff2e0',hg:'#8a7460',hi:1.7,s:'#fff2dc',si:1.9,sp:[8,20,16],box:18},DARK={sky:['#04060f','#0a0f22'],hs:'#4a64b0',hg:'#1c2238',hi:1.7,s:'#8fa8ff',si:1.6,sp:[10,16,12],box:18,fog:[20,90]};
const sk={};function skyTex(a,b){const k=a+b;if(!sk[k]){const c=document.createElement('canvas');c.width=8;c.height=256;const g=c.getContext('2d'),q=g.createLinearGradient(0,0,0,256);q.addColorStop(0,a);q.addColorStop(.62,b);g.fillStyle=q;g.fillRect(0,0,8,256);sk[k]=new THREE.CanvasTexture(c);sk[k].colorSpace='srgb'}return sk[k]}
const ms={};export function mat(c,o={}){const k=c+JSON.stringify(o);if(!ms[k])ms[k]=new THREE.MeshStandardMaterial({color:c,roughness:.62,metalness:0,...o});return ms[k]}
export const glow=(c,i=1.5)=>mat(c,{emissive:c,emissiveIntensity:i});
export function tex(w,h,fn,o={}){const c=document.createElement('canvas');c.width=w;c.height=h;fn(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace='srgb';t.anisotropy=8;return t}
export const grp=(p,...k)=>{const g=new THREE.Group();k.flat().forEach(x=>x&&g.add(x));if(p)p.add(g);return g};
const gc={};export function box(w,h,d,m,x=0,y=0,z=0,r=0,o={}){const k=[w,h,d,r].join();if(!gc[k])gc[k]=r?new RoundedBoxGeometry(w,h,d,3,r):new THREE.BoxGeometry(w,h,d);const e=new THREE.Mesh(gc[k],typeof m=='string'?mat(m):m);e.position.set(x,y,z);e.castShadow=o.c!==false;e.receiveShadow=true;if(o.r)e.rotation.set(...o.r);return e}
export function cyl(r1,r2,h,m,x=0,y=0,z=0,n=20,o={}){const e=new THREE.Mesh(new THREE.CylinderGeometry(r1,r2,h,n),typeof m=='string'?mat(m):m);e.position.set(x,y,z);e.castShadow=true;e.receiveShadow=true;if(o.r)e.rotation.set(...o.r);return e}
export function sph(r,m,x=0,y=0,z=0,s=[1,1,1]){const e=new THREE.Mesh(new THREE.SphereGeometry(r,20,16),typeof m=='string'?mat(m):m);e.position.set(x,y,z);e.scale.set(...s);e.castShadow=true;return e}
export function plane(w,h,t,x,y,z,o={}){const e=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshStandardMaterial({map:t,transparent:!!o.a,roughness:.8,emissive:o.e?'#ffffff':'#000',emissiveMap:o.e?t:null,emissiveIntensity:o.e||0,alphaTest:o.a?.02:0}));e.position.set(x,y,z);e.receiveShadow=!o.a;if(o.r)e.rotation.set(...o.r);return e}
export function label(txt,o={}){const s=o.s||96,c=document.createElement('canvas'),g=c.getContext('2d');g.font=`900 ${s}px Pop`;const L=txt.split('\n'),w=Math.max(...L.map(l=>g.measureText(l).width))+70;c.width=w;c.height=s*1.22*L.length+44;const q=c.getContext('2d');q.font=`900 ${s}px Pop`;q.textAlign='center';q.textBaseline='middle';q.lineJoin='round';
 if(o.bg){q.fillStyle=o.bg;q.beginPath();q.roundRect(4,4,c.width-8,c.height-8,30);q.fill();q.lineWidth=8;q.strokeStyle=o.bc||'#fff';q.stroke()}
 L.forEach((l,i)=>{const y=22+s*1.22*(i+.5)+4;if(!o.bg){q.lineWidth=s*.2;q.strokeStyle='#10101c';q.strokeText(l,c.width/2,y)}q.fillStyle=o.c||'#fff';q.fillText(l,c.width/2,y)});
 const t=new THREE.CanvasTexture(c);t.colorSpace='srgb';const m=new THREE.Sprite(new THREE.SpriteMaterial({map:t,depthTest:false,fog:false,toneMapped:false}));const k=(o.h||1.1)/ (s*1.22);m.scale.set(c.width*k,c.height*k,1);m.renderOrder=5;m.userData.b=[c.width*k,c.height*k];return m}
// ---------------------------------------------------------------- people
const FC={};function face(kind,skin,o={}){const k=kind+skin+(o.g||'')+(o.f||'')+(o.m||'');if(FC[k])return FC[k];return FC[k]=tex(256,256,(g,w)=>{g.clearRect(0,0,256,256);g.lineCap='round';g.strokeStyle=g.fillStyle='#1b1420';
 const eye=(x,h=30,y=112)=>{g.fillStyle='#1b1420';g.beginPath();g.ellipse(x,y,14,h,0,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.ellipse(x+4,y-h*.4,5,h*.24,0,0,7);g.fill()},arc=(x,y,r,a,b,lw=9)=>{g.lineWidth=lw;g.beginPath();g.arc(x,y,r,a,b);g.stroke()},brow=(a,y=66)=>{g.lineWidth=11;for(const s of[-1,1]){g.beginPath();g.moveTo(128+s*66,y-a);g.lineTo(128+s*26,y+a);g.stroke()}};
 const E={idle:[26],smile:[26],talk:[26],sad:[24],angry:[24],shock:[40],closed:[0],smirk:[22],evil:[34],cry:[24],flat:[20],talk2:[26],scared:[38],laugh:[0]}[kind]||[26];
 if(E[0])[-1,1].forEach(s=>kind=='evil'?(g.fillStyle='#fff',g.beginPath(),g.arc(128+s*46,112,30,0,7),g.fill(),g.fillStyle='#000',g.beginPath(),g.arc(128+s*46,112,8,0,7),g.fill()):eye(128+s*46,E[0]));else[-1,1].forEach(s=>kind=='laugh'?arc(128+s*46,122,18,Math.PI*1.1,Math.PI*1.9,10):arc(128+s*46,104,18,.15*Math.PI,.85*Math.PI,9));
 g.strokeStyle=o.h||'#3a2418';if(o.f)g.strokeStyle='#5a3420';({sad:()=>brow(-9),cry:()=>brow(-10),angry:()=>brow(12,72),shock:()=>brow(-3,48),scared:()=>brow(-10,52),smirk:()=>brow(3),idle:()=>brow(0),talk:()=>brow(0),smile:()=>brow(-2),flat:()=>brow(1,74)}[kind]||(()=>{}))();
 g.strokeStyle='#1b1420';const M={idle:()=>arc(128,150,26,.2*Math.PI,.8*Math.PI),smile:()=>arc(128,146,38,.12*Math.PI,.88*Math.PI,10),sad:()=>arc(128,206,28,1.22*Math.PI,1.78*Math.PI),cry:()=>arc(128,210,32,1.18*Math.PI,1.82*Math.PI),angry:()=>arc(128,204,26,1.25*Math.PI,1.75*Math.PI),closed:()=>arc(128,150,24,.2*Math.PI,.8*Math.PI),flat:()=>{g.lineWidth=9;g.beginPath();g.moveTo(104,180);g.lineTo(152,180);g.stroke()},smirk:()=>{g.lineWidth=9;g.beginPath();g.moveTo(98,178);g.quadraticCurveTo(140,196,162,164);g.stroke()}};
 const op=(rx,ry)=>{g.fillStyle='#4a1020';g.beginPath();g.ellipse(128,182,rx,ry,0,0,7);g.fill();g.fillStyle='#ff7f8f';g.beginPath();g.ellipse(128,182+ry*.5,rx*.6,ry*.4,0,0,7);g.fill()};
 M.talk=()=>op(24,20);M.talk2=()=>op(18,8);M.shock=()=>op(17,26);M.scared=()=>op(26,14);M.laugh=()=>{g.fillStyle='#4a1020';g.beginPath();g.arc(128,166,40,0,Math.PI);g.fill();g.fillStyle='#fff';g.fillRect(94,166,68,11)};M.evil=()=>{g.fillStyle='#200';g.beginPath();g.moveTo(58,150);g.quadraticCurveTo(128,240,198,150);g.quadraticCurveTo(128,196,58,150);g.fill();g.strokeStyle='#fff';g.lineWidth=4;for(let i=0;i<9;i++){const x=78+i*12.5,b=Math.abs(i-4)*4.2;g.beginPath();g.moveTo(x,176-b*1.1);g.lineTo(x,192-b*1.6);g.stroke()}};(M[kind]||M.idle)();
 if(kind=='cry'){g.fillStyle='#6fc3ff';[-1,1].forEach(s=>{g.beginPath();g.roundRect(128+s*50-8,134,16,84,8);g.fill()})}
 if(o.g){g.strokeStyle='#22222c';g.lineWidth=10;[-1,1].forEach(s=>{g.beginPath();g.roundRect(128+s*47-36,78,72,68,18);g.stroke()});g.beginPath();g.moveTo(118,108);g.lineTo(138,108);g.stroke()}
 if(o.m){g.strokeStyle=g.fillStyle='#4a3020';g.beginPath();g.roundRect(84,156,88,15,8);g.fill()}
})}
const HG=new RoundedBoxGeometry(1.62,1.5,1.5,5,.42);
function hair(st,c){const g=new THREE.Group(),m=mat(c,{roughness:.8}),b=(w,h,d,x,y,z,r=.18,ro)=>g.add(box(w,h,d,m,x,y,z,r,{r:ro}));
 if(st=='mop'){b(1.86,.62,1.74,0,.62,-.04,.28);b(1.86,1.0,.6,0,.2,-.62,.25);for(let i=0;i<5;i++)b(.44,.42,.4,-.72+i*.36,.62-(i%2)*.07,.7,.15,[.2,0,(i-2)*.12]);b(.34,.7,.9,-.85,.22,-.1,.14);b(.34,.7,.9,.85,.22,-.1,.14)}
 if(st=='spike'){b(1.8,.5,1.7,0,.6,-.05,.2);b(1.8,.9,.5,0,.25,-.65,.2);for(let i=0;i<9;i++){const a=i*.7;b(.42,.8,.42,Math.cos(a)*.52*(i>0),.98,Math.sin(a)*.5*(i>0),.12,[Math.sin(a)*.5,0,-Math.cos(a)*.5])}}
 if(st=='long'){b(1.88,.6,1.76,0,.62,-.04,.28);b(1.9,2.1,.6,0,-.35,-.66,.25);b(.36,1.7,.9,-.88,-.2,-.2,.16);b(.36,1.7,.9,.88,-.2,-.2,.16);b(1.2,.42,.4,-.3,.5,.74,.16,[.2,0,.2]);b(.7,.42,.4,.55,.5,.72,.16,[.2,0,-.3])}
 if(st=='bun'){b(1.86,.6,1.74,0,.62,-.04,.28);b(1.86,1,.6,0,.2,-.62,.25);g.add(sph(.52,m,0,1.2,-.35));b(1.7,.3,.3,0,.55,.72,.14)}
 if(st=='short'){b(1.8,.5,1.7,0,.62,-.05,.24);b(1.8,.9,.5,0,.25,-.64,.2);b(1.6,.3,.35,0,.62,.7,.14)}
 if(st=='grey'){b(.4,.7,1.4,-.8,.2,-.2,.16);b(.4,.7,1.4,.8,.2,-.2,.16);b(1.7,.7,.4,0,.2,-.7,.16)}
 if(st=='cap'){b(1.84,.62,1.72,0,.62,0,.26);b(1.5,.16,.9,0,.42,1.05,.07)}
 if(st=='beanie'){b(1.86,.9,1.74,0,.66,-.02,.34);b(1.94,.34,1.82,0,.36,-.02,.14)}
 return g}
export function person(o){o={skin:'#f2c79c',shirt:'#e0483e',pants:'#2c3e66',hair:'mop',hc:'#5a3420',s:1,...o};const g=new THREE.Group(),b=new THREE.Group();g.add(b);const sk=mat(o.skin),sh=mat(o.shirt),pa=mat(o.pants),sl=mat(o.sleeve||o.shirt);
 const tm=o.front?new THREE.MeshStandardMaterial({map:tex(256,256,(q)=>{q.fillStyle=o.shirt;q.fillRect(0,0,256,256);o.front(q)}),roughness:.62}):null;
 const to=new THREE.Group();to.position.y=2;b.add(to);to.add(box(2,2,1,sh,0,1,0,.09));if(tm){const p=new THREE.Mesh(new THREE.PlaneGeometry(1.84,1.84),tm);p.position.set(0,1,.507);p.receiveShadow=true;to.add(p)}
 const L={};for(const s of[-1,1]){const l=new THREE.Group();l.position.set(s*.51,2,0);l.add(box(.97,1.5,.97,pa,0,-.75,0,.07),box(.99,.52,1.06,o.shoe||'#f0f0f0',0,-1.74,.04,.08));b.add(l);L[s<0?'ll':'lr']=l;const a=new THREE.Group();a.position.set(s*1.5,1.75,0);a.add(box(.96,.95,.96,sl,0,-.22,0,.08),box(.92,1.1,.92,o.long?sl:sk,0,-1.1,0,.08));if(o.long)a.add(box(.94,.3,.94,sk,0,-1.62,0,.08));to.add(a);L[s<0?'al':'ar']=a}
 const h=new THREE.Group();h.position.y=2;to.add(h);const hm=new THREE.Mesh(HG,sk);hm.position.y=.72;hm.castShadow=true;hm.receiveShadow=true;h.add(hm);const fm=new THREE.MeshStandardMaterial({transparent:true,roughness:.7,alphaTest:.02});const fp=new THREE.Mesh(new THREE.PlaneGeometry(1.42,1.42),fm);fp.position.set(0,.72,.765);h.add(fp);const hr=hair(o.hair,o.hc);hr.position.y=.72;h.add(hr);
 g.scale.setScalar(o.s);const P={g,b,to,h,...L,o,face(k){if(P.k!=k){P.k=k;fm.map=face(k,o.skin,{g:o.g,f:o.f,m:o.m,h:o.hc});fm.needsUpdate=true}}};P.face('idle');P.hand=new THREE.Group();P.hand.position.y=-1.9;P.ar.add(P.hand);P.handl=new THREE.Group();P.handl.position.y=-1.9;P.al.add(P.handl);P.top=5.6*o.s;return P}
// anims set everything each frame
export function pose(p,a,t,v=1){const z=(o,x=0,y=0,q=0)=>o.rotation.set(x,y,q);z(p.al,0,0,-.05);z(p.ar,0,0,.05);z(p.ll);z(p.lr);z(p.h);z(p.to);z(p.b);p.b.position.set(0,0,0);const br=Math.sin(t*2.6);p.to.position.y=2+.02*br;const S=Math.sin,C=Math.cos;
 const A={idle(){p.al.rotation.x=.05*br;p.ar.rotation.x=-.05*br;p.h.rotation.y=.12*S(t*.9)},
 walk(){const k=S(t*9*v)*.75;p.ll.rotation.x=k;p.lr.rotation.x=-k;p.al.rotation.x=-k*.9;p.ar.rotation.x=k*.9;p.b.position.y=.1*Math.abs(C(t*9*v));p.to.rotation.x=.05},
 run(){const k=S(t*15);p.ll.rotation.x=k*1.1;p.lr.rotation.x=-k*1.1;p.al.rotation.x=-k*1.2;p.ar.rotation.x=k*1.2;p.b.position.y=.22*Math.abs(C(t*15));p.to.rotation.x=.18},
 talk(){p.ar.rotation.x=-.7-.35*S(t*8);p.ar.rotation.z=.15;p.al.rotation.x=-.15+.1*S(t*5);p.h.rotation.x=.06*S(t*11);p.h.rotation.y=.1*S(t*3)},
 cheer(){p.al.rotation.x=-2.9+.2*S(t*12);p.ar.rotation.x=-2.9-.2*S(t*12);p.al.rotation.z=-.25;p.ar.rotation.z=.25;p.b.position.y=.55*Math.abs(S(t*8))},
 cross(){p.al.rotation.set(-1.25,0,.75);p.ar.rotation.set(-1.25,0,-.75);p.h.rotation.x=.05},
 sit(){p.b.position.y=-.55;p.ll.rotation.x=p.lr.rotation.x=-1.5;p.al.rotation.x=p.ar.rotation.x=-.55+.03*br;p.h.rotation.x=.03*br},
 situp(){p.b.position.y=-.55;p.ll.rotation.x=p.lr.rotation.x=-1.52;p.al.rotation.x=-1.3;p.ar.rotation.x=-1.75+.25*S(t*8);p.h.rotation.x=.08*S(t*8)},
 sadd(){p.h.rotation.x=.5;p.to.rotation.x=.12;p.al.rotation.x=p.ar.rotation.x=-.12},
 cryy(){p.h.rotation.x=.35+.05*S(t*16);p.to.rotation.x=.15;p.al.rotation.set(-2.2,0,.45);p.ar.rotation.set(-2.2,0,-.45)},
 think(){p.ar.rotation.set(-2.15,0,-.35);p.al.rotation.set(-1.15,0,.7);p.h.rotation.x=-.08;p.h.rotation.z=.12},
 point(){p.ar.rotation.x=-1.55+.05*S(t*9);p.h.rotation.x=0},
 up(){p.ar.rotation.x=-2.9;p.h.rotation.x=-.25},
 reach(){p.ar.rotation.x=-1.35;p.to.rotation.x=.12},
 hold(){p.al.rotation.x=p.ar.rotation.x=-1.4;p.al.rotation.z=.15;p.ar.rotation.z=-.15},
 knock(){p.ar.rotation.x=-1.7-.35*Math.max(0,S(t*11));p.to.rotation.x=.06},
 shake(){A.idle();p.b.position.x=.05*S(t*60);p.al.rotation.x=p.ar.rotation.x=-.9;p.h.rotation.x=-.1},
 still(){},lookup(){p.h.rotation.x=-.45},lookd(){p.h.rotation.x=.4},
 wave(){p.ar.rotation.set(-2.7,0,.25+.35*S(t*10))},lie(){p.al.rotation.x=p.ar.rotation.x=-.12},hush(){p.ar.rotation.set(-2.3,0,-.42);p.h.rotation.x=.05}};(A[a]||A.idle)();return p}
export const T3=THREE;
const out=document.createElement('canvas');out.width=W;out.height=H;const og=out.getContext('2d');
export function shotcam(c,t,d){const u=c.e===0?cl(t/d):es(t/d),[p0,p1,l0,l1,f=45,f1]=c.c;const v=(a,b)=>(b||a).map((x,i)=>lerp(a[i],x,u));const p=v(p0,p1),l=v(l0,l1),k=c.sh||0,q=c.pull||1.28;for(let i=0;i<3;i++)p[i]=l[i]+(p[i]-l[i])*q;p[0]+=.03*Math.sin(t*1.7)+k*Math.sin(t*71);p[1]+=.03*Math.sin(t*2.1)+k*Math.cos(t*63);cam.position.set(...p);cam.fov=lerp(f,f1||f,u);cam.updateProjectionMatrix();cam.up.set(c.roll?Math.sin(c.roll):0,c.roll?Math.cos(c.roll):1,0);cam.lookAt(...l)}
export function present(words,T,o={}){R.render(sc,cam);og.globalAlpha=1;og.drawImage(R.domElement,0,0);
 const v=og.createRadialGradient(W/2,H*.48,H*.3,W/2,H*.48,H*.68);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,`rgba(0,0,8,${o.vig??.38})`);og.fillStyle=v;og.fillRect(0,0,W,H);
 if(o.flash){og.fillStyle=o.fc||'#fff';og.globalAlpha=cl(o.flash);og.fillRect(0,0,W,H);og.globalAlpha=1}
 let i=-1;while(i+1<words.length&&words[i+1][0]-.03<=T)i++;
 if(i>=0&&T<words[i][2]){const w=words[i][1].replace(/[.,?!]+$/,m=>m.includes('?')?'?':m.includes('!')?'!':'').toUpperCase(),k=.8+.2*bk((T-words[i][0]+.03)/.1);og.save();og.translate(W/2,1210);og.scale(k,k);let s=122;og.font=`900 ${s}px Pop`;const mw=og.measureText(w).width;if(mw>900){s*=900/mw;og.font=`900 ${s}px Pop`}og.textAlign='center';og.textBaseline='middle';og.lineJoin='round';og.lineWidth=30;og.strokeStyle='#08080f';og.strokeText(w,0,0);og.fillStyle=words[i][3]||'#fff';og.fillText(w,0,0);og.restore()}
 if(o.top){og.save();og.font='900 70px Pop';og.textAlign='center';og.lineJoin='round';og.lineWidth=20;og.strokeStyle='#08080f';o.top.forEach((l,j)=>{og.strokeText(l[0],W/2,330+j*88);og.fillStyle=l[1];og.fillText(l[0],W/2,330+j*88)});og.restore()}
 return out}
window.THREE=THREE;
