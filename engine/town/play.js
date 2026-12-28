import {cam,scene,person,pose,light,shotcam,present,label,box,sph,THREE,mat,cl} from './engine.js';import {use} from './sets.js';
export const CAST={me:{hair:'mop',hc:'#5a3420',shirt:'#1fa39a',long:1,pants:'#2b3350',s:.92,front:g=>{g.fillStyle='#fff';g.fillRect(0,96,256,46);g.fillStyle='#ffcf3f';g.fillRect(0,142,256,16)}},
max:{hair:'mop',hc:'#6b4026',shirt:'#e0483e',pants:'#3b5ba8',s:.7,front:g=>{g.fillStyle='#ffd45a';g.beginPath();for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,r=i%2?32:76;g.lineTo(128+r*Math.cos(a),134+r*Math.sin(a))}g.fill()}},
mom:{hair:'long',hc:'#6b3a22',shirt:'#e87fa3',long:1,pants:'#5a4a78',s:1.02,front:g=>{g.fillStyle='#fff0f4';g.beginPath();g.moveTo(80,0);g.lineTo(176,0);g.lineTo(128,120);g.fill()}},
dad:{hair:'short',hc:'#2c2220',shirt:'#4f8a4f',long:1,pants:'#4a3a30',m:1,s:1.08,front:g=>{g.strokeStyle='#36663a';g.lineWidth=12;for(let i=0;i<5;i++){g.beginPath();g.moveTo(i*60,0);g.lineTo(i*60,256);g.moveTo(0,i*60);g.lineTo(256,i*60);g.stroke()}}},
kev:{hair:'spike',hc:'#e9b844',shirt:'#f08a2c',pants:'#4f9ad0',skin:'#ffd9b8',s:.86,front:g=>{g.fillStyle='#fff';g.font='900 120px Pop';g.textAlign='center';g.fillText('K',128,175)}},
teach:{hair:'bun',hc:'#2b2028',shirt:'#8a5ac0',long:1,pants:'#33304a',skin:'#a86e46',g:1,s:1.02},
doc:{hair:'grey',hc:'#b8bcc4',shirt:'#f4f7fa',long:1,pants:'#5a7a94',g:1,s:1.05,front:g=>{g.fillStyle='#7fb3d0';g.beginPath();g.moveTo(84,0);g.lineTo(172,0);g.lineTo(128,130);g.fill();g.fillStyle='#d33';g.fillRect(180,120,40,12);g.fillRect(194,106,12,40)}},
nei:{hair:'long',hc:'#b8482c',shirt:'#fbfbff',long:1,pants:'#fbfbff',s:1},groom:{hair:'short',hc:'#22202a',shirt:'#23252f',long:1,pants:'#23252f',skin:'#c98d5e',s:1.06,front:g=>{g.fillStyle='#fff';g.beginPath();g.moveTo(84,0);g.lineTo(172,0);g.lineTo(128,170);g.fill();g.fillStyle='#d33';g.fillRect(104,8,48,22)}},
a:{hair:'cap',hc:'#d6413a',shirt:'#4b78d0',s:1},b:{hair:'short',hc:'#3a2418',shirt:'#f0c23a',skin:'#8d5a3a',s:1},c:{hair:'beanie',hc:'#4a8a6a',shirt:'#d8d8e0',long:1,s:.98},cop:{hair:'cap',hc:'#1f2f5a',shirt:'#2f4a8a',long:1,pants:'#1f2a4a',s:1.08,front:g=>{g.fillStyle='#ffd45a';g.beginPath();g.arc(180,80,26,0,7);g.fill()}},pizza:{hair:'cap',hc:'#d33a2c',shirt:'#d33a2c',pants:'#2a2a34',s:.98},
best:{hair:'short',hc:'#1c1a20',shirt:'#5a9ae0',skin:'#8d5a3a',s:.9}};
const PP={},LB={},PR={};let dt={},CU=[];
export const hash=n=>{const x=Math.sin(n*127.1)*43758.5453;return x-Math.floor(x)};
const _v=new THREE.Vector3(),_r=new THREE.Vector3(),_u=new THREE.Vector3();
function fit(){cam.updateMatrixWorld(true);_r.setFromMatrixColumn(cam.matrixWorld,0);_u.setFromMatrixColumn(cam.matrixWorld,1);for(const k in LB){const l=LB[k];if(!l.visible)continue;_v.copy(l.position).applyMatrix4(cam.matrixWorldInverse);const z=-_v.z;if(z<.5)continue;const hh=Math.tan(cam.fov*Math.PI/360)*z,hw=hh*cam.aspect;const m=Math.min(1,hw*1.84/l.scale.x);l.scale.multiplyScalar(m);const mx=hw*.95-l.scale.x/2,x=Math.max(-mx,Math.min(mx,_v.x)),my=hh*.80-l.scale.y/2,y=Math.min(my,_v.y);l.position.addScaledVector(_r,x-_v.x).addScaledVector(_u,y-_v.y)}}
export async function setup(file,cast,shots,opt={}){dt=await(await fetch(file)).json();cast.forEach(n=>{const p=person(CAST[n.split(':')[0]]);scene.add(p.g);PP[n]=p});
 const L=(l,w=0)=>dt.L[l].w[w][0];shots.forEach((s,i)=>{const[a,b]=Array.isArray(s.at)?s.at:[s.at,0];s.t0=i?L(a,b)-.04+(s.off||0):0});shots.forEach((s,i)=>s.t1=i+1<shots.length?shots[i+1].t0:dt.END);
 const words=[];dt.L.forEach(l=>l.w.forEach((w,j)=>words.push([w[0],w[1],j+1<l.w.length?l.w[j+1][0]:Math.min(l.t+l.d+.12,l.e)])));words.forEach(w=>{const c=opt.col&&opt.col[w[1].replace(/[.,?!]/g,'').toLowerCase()];if(c)w[3]=c});
 const g=new THREE.BoxGeometry(1,1,1);for(let i=0;i<90;i++){const m=new THREE.Mesh(g,mat('#ffffff'));m.castShadow=true;scene.add(m);CU.push(m)}
 window.SH=shots.map(s=>[s.t0,s.t1]);window.END=dt.END;
 return T=>{let i=0;while(i+1<shots.length&&shots[i+1].t0<=T)i++;const s=shots[i],t=T-s.t0,d=s.t1-s.t0;for(const k in PP)PP[k].g.visible=false;for(const k in LB)LB[k].visible=false;for(const k in PR)PR[k].visible=false;CU.forEach(c=>c.visible=false);
 const F=use(s.set);light(s.li);const c={t,d,T,F,u:cl(t/d),L,P:PP,fx:{},
  put(n,x,z,ry,a,f,o={}){const p=PP[n];p.g.visible=true;p.g.position.set(x,o.y||0,z);p.g.rotation.set(o.rx||0,ry||0,o.rz||0);if(f&&f[0]=='*'){const q=Math.sin(T*24)+Math.sin(T*15.3+1);f=q>.35?'talk':q>-.7?'talk2':(f.slice(1)||'idle')}p.face(f||'idle');pose(p,a||'idle',(o.t??T)+x*1.3,o.v||1);if(o.f)o.f(p);return p},
  lab(k,txt,x,y,z,o={}){if(!LB[k+txt]){LB[k+txt]=label(txt,o);scene.add(LB[k+txt])}const l=LB[k+txt];l.visible=true;const q=o.k??1;l.scale.set(l.userData.b[0]*q,l.userData.b[1]*q,1);l.position.set(x,y,z);l.material.opacity=o.op??1;return l},
  over(n,txt,o={}){const p=PP[n];return c.lab(n,txt,p.g.position.x+(o.dx||0),p.g.position.y+p.top+(o.dy??1.1)+.1*Math.sin(T*2.4),p.g.position.z,{h:.72,c:'#ffe27a',bg:'rgba(16,18,38,.9)',bc:'#ffe27a',...o})},
  prop(k,fn,x,y,z,ry=0,s=1,rx=0,rz=0){if(!PR[k]){PR[k]=fn();scene.add(PR[k])}const p=PR[k];p.visible=true;p.position.set(x,y,z);p.rotation.set(rx,ry,rz);p.scale.setScalar(s);return p},
  cubes(n,cols,fn){for(let i=0;i<n;i++){const m=CU[i],r=fn(i,hash(i+1),hash(i+31),hash(i+77));if(!r)continue;m.visible=true;m.material=mat(cols[i%cols.length]);m.position.set(r[0],r[1],r[2]);m.scale.setScalar(r[3]);m.rotation.set(T*3+i,T*2+i,0)}}};
 const e=s.f(c)||{};shotcam({c:e.cam||s.cam,e:s.e,pull:s.pull,sh:e.sh,roll:e.roll},t,d);fit();return present(words,T,{flash:e.flash,fc:e.fc,vig:e.vig??s.vig,top:e.top})}}
