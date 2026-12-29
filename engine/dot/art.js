export const W=1080,H=1920,TAU=Math.PI*2;
export const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lp=(a,b,u)=>a+(b-a)*u,sm=u=>{u=cl(u);return u*u*(3-2*u)},eo=u=>1-Math.pow(1-cl(u),3),back=u=>{u=cl(u);const c=1.9;return 1+(c+1)*Math.pow(u-1,3)+c*Math.pow(u-1,2)};
export const rng=s=>()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296};
export const mk=(w=W,h=H)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const INK='#0d1026';
export const rr=(g,x,y,w,h,r)=>{g.beginPath();g.roundRect(x,y,w,h,r)};
export const fs=(g,f,s=INK,w=6)=>{if(f){g.fillStyle=f;g.fill()}if(s){g.strokeStyle=s;g.lineWidth=w;g.lineJoin='round';g.lineCap='round';g.stroke()}};
const P=(g,d,f,s,w)=>{const p=new Path2D(d);if(f){g.fillStyle=f;g.fill(p)}if(s){g.strokeStyle=s;g.lineWidth=w||6;g.lineJoin='round';g.lineCap='round';g.stroke(p)}return p};
export const txt=(g,s,x,y,sz,col='#fff',al='left',f='IB')=>{g.font=`${sz}px ${f}`;g.textAlign=al;g.fillStyle=col;g.fillText(s,x,y)};
// a mass of curls: list of circles drawn as one outlined shape
const curls=(g,C,f,hi,ink=INK)=>{g.fillStyle=ink;for(const[x,y,r]of C){g.beginPath();g.arc(x,y,r+6,0,TAU);g.fill()}g.fillStyle=f;for(const[x,y,r]of C){g.beginPath();g.arc(x,y,r,0,TAU);g.fill()}g.strokeStyle=hi;g.lineWidth=5;g.lineCap='round';C.forEach(([x,y,r],i)=>{if(r<24)return;g.beginPath();g.arc(x,y,r*.62,3.5+i%3*.3,5.1+i%3*.3);g.stroke()})};
const FACE='M-168,-60C-176,70-146,168-70,222C-30,250 30,250 70,222C146,168 176,70 168,-60C168,-200 90,-250 0,-250C-90,-250-168,-200-168,-60Z';
export const CAST={
 zoe:{skin:'#c98a62',sh:'#a4684a',hair:'#3a2230',hi:'#6a4358',lip:'#8c3f3d',glass:'#f2c14e',iris:'#5a3a22',frk:1,brow:'#2a1822'},
 theo:{skin:'#c98a62',sh:'#a4684a',hair:'#3a2230',hi:'#6a4358',lip:'#8c4a3d',iris:'#5a3a22',frk:1,brow:'#2a1822',k:1},
 dad:{skin:'#b87a54',sh:'#925a3e',hair:'#241a24',hi:'#463646',lip:'#7c3f38',iris:'#3a2618',beard:1,brow:'#1c1420'},
 mom:{skin:'#d59a72',sh:'#b07452',hair:'#5a2c24',hi:'#8a4c3c',lip:'#b0404c',iris:'#4a6a4a',brow:'#3c1c18',bob:1}};
// o:{gx,gy gaze -1..1, lid 0..1 closed, wide, bl,br brow raise, ba brow angle (+ worried), mouth:[width,curve,open], tear, glare}
export function headBack(g,who){const c=CAST[who];
 if(who=='zoe'){const C=[];for(let i=0;i<15;i++){const a=Math.PI*(.93+1.14*i/14);C.push([Math.cos(a)*205,-55+Math.sin(a)*215,62+(i%3)*9])}for(const s of[-1,1])for(let j=0;j<5;j++)C.push([s*(212-j*4+(j%2)*14),0+j*58,58-j*5]);C.push([0,-330,86],[-72,-318,62],[72,-318,62],[-38,-392,60],[42,-390,58],[0,-250,120]);curls(g,C,c.hair,c.hi)}
 if(c.bob){P(g,'M-205,-60C-215,-250-90,-315 0,-315C90,-315 215,-250 205,-60C205,80 232,190 214,262C160,290 90,270 80,200L-80,200C-90,270-160,290-214,262C-232,190-205,80-205,-60Z',c.hair,INK,7)}}
export function head(g,who,o={}){const c=CAST[who];o={gx:0,gy:0,lid:0,wide:0,bl:0,br:0,ba:0,mouth:[60,0,0],tear:0,glare:0,...o};
 for(const s of[-1,1]){g.beginPath();g.ellipse(s*172,8,30,42,s*.15,0,TAU);fs(g,c.skin,INK,7);g.beginPath();g.arc(s*174,8,15,s>0?-1.2:1.9,s>0?1.3:4.4);fs(g,null,c.sh,5)}
 const p=P(g,FACE,c.skin,INK,7);g.save();g.clip(p);
 g.fillStyle=c.sh;g.globalAlpha=.55;g.fill(new Path2D('M190,-260L190,260L20,262C120,200 142,90 128,-60C120,-160 80,-210 30,-250Z'));g.globalAlpha=1;
 g.fillStyle=c.sh;g.globalAlpha=.45;g.beginPath();g.ellipse(0,-215,180,62,0,0,TAU);g.fill();g.globalAlpha=1;
 if(c.beard){P(g,'M-180,10C-150,60-128,86-96,96C-60,80-30,82 0,84C30,82 60,80 96,96C128,86 150,60 180,10L190,270L-190,270Z',c.hair);}
 g.fillStyle='#d8584e';g.globalAlpha=.22;for(const s of[-1,1]){g.beginPath();g.ellipse(s*104,84,44,26,0,0,TAU);g.fill()}g.globalAlpha=1;
 if(c.frk){g.fillStyle=c.sh;for(const s of[-1,1])for(const[x,y]of[[88,66],[108,76],[126,62],[98,90]]){g.beginPath();g.arc(s*x,y,4,0,TAU);g.fill()}}
 g.restore();
 const eh=(c.k?46:42)*(1+o.wide*.24),ew=c.k?50:52;
 for(const s of[-1,1]){const x=s*78,y=2;g.save();g.beginPath();g.ellipse(x,y,ew,eh,0,0,TAU);g.fillStyle='#fdfdff';g.fill();g.clip();
  const ir=(c.k?29:27)*(1-o.wide*.16),ix=x+o.gx*19,iy=y+o.gy*17;g.beginPath();g.arc(ix,iy,ir,0,TAU);g.fillStyle=c.iris;g.fill();g.beginPath();g.arc(ix,iy,ir*.56,0,TAU);g.fillStyle='#0b0710';g.fill();g.beginPath();g.arc(ix-9,iy-10,8.5,0,TAU);g.arc(ix+9,iy+9,4,0,TAU);g.fillStyle='#fff';g.fill();
  g.fillStyle='rgba(30,20,60,.18)';g.fillRect(x-60,y-eh,120,eh*.5);
  const ly=y-eh-6+(eh*2+8)*o.lid;g.fillStyle=c.sh;g.beginPath();g.moveTo(x-70,y-90);g.lineTo(x+70,y-90);g.lineTo(x+70,ly-4);g.quadraticCurveTo(x,ly+16,x-70,ly-4);g.fill();
  if(o.lid>.02){g.strokeStyle=INK;g.lineWidth=9;g.beginPath();g.moveTo(x+70,ly-4);g.quadraticCurveTo(x,ly+16,x-70,ly-4);g.stroke()}
  if(o.squint){g.fillStyle=c.skin;g.fillRect(x-60,y+eh*(1-o.squint),120,60)}
  g.restore();
  g.beginPath();g.ellipse(x,y,ew,eh,0,Math.PI*1.03,Math.PI*1.97);g.strokeStyle=INK;g.lineWidth=9;g.lineCap='round';g.stroke();
  g.beginPath();g.ellipse(x,y,ew,eh,0,.35,Math.PI-.35);g.strokeStyle=c.sh;g.lineWidth=5;g.stroke();
  if(who=='zoe'||who=='mom'){g.beginPath();g.moveTo(x+s*(ew-6),y-eh*.42);g.lineTo(x+s*(ew+12),y-eh*.42-13);g.strokeStyle=INK;g.lineWidth=8;g.stroke()}
  if(o.tear>0){const T=o.tear;g.fillStyle='rgba(160,215,255,.9)';g.beginPath();g.ellipse(x,y+eh-9,ew*.5,5*Math.min(1,T*3),0,0,TAU);g.fill();if(s<0&&T>.35){const u=(T-.35)/.65;g.beginPath();g.moveTo(x-20,y+eh);g.quadraticCurveTo(x-34,y+eh+40+u*50,x-28,y+eh+20+u*100);g.lineWidth=12;g.strokeStyle='rgba(160,215,255,.85)';g.stroke()}}
  const r=s<0?o.bl:o.br,by=-78-r*24-o.wide*10,a=o.ba*s;g.beginPath();g.moveTo(x-s*50,by+(o.ba>0?-1:1)*Math.abs(o.ba)*22+6);g.quadraticCurveTo(x+s*6,by-20,x+s*58,by+(o.ba>0?1:-1)*Math.abs(o.ba)*16+8);g.strokeStyle=c.brow;g.lineWidth=c.k?15:who=='dad'?24:17;g.stroke()}
 if(c.glass)for(const s of[-1,1]){g.beginPath();g.arc(s*80,4,74,0,TAU);if(o.glare){g.save();g.clip();g.globalAlpha=.2*o.glare;g.fillStyle='#bfe0ff';g.beginPath();g.moveTo(s*80-60,70);g.lineTo(s*80-20,70);g.lineTo(s*80+22,-70);g.lineTo(s*80-18,-70);g.fill();g.restore()}g.beginPath();g.arc(s*80,4,74,0,TAU);g.strokeStyle='#7a5410';g.lineWidth=13;g.stroke();g.strokeStyle=c.glass;g.lineWidth=7;g.stroke()}
 if(c.glass){g.beginPath();g.moveTo(-10,-4);g.quadraticCurveTo(0,-16,10,-4);g.strokeStyle='#7a5410';g.lineWidth=13;g.stroke();g.strokeStyle=c.glass;g.lineWidth=7;g.stroke()}
 g.beginPath();g.moveTo(-6,62);g.quadraticCurveTo(-24,94,-4,98);g.quadraticCurveTo(10,100,18,92);g.strokeStyle=c.sh;g.lineWidth=8;g.stroke();
 const[mw,mc,mo]=o.mouth,my=150;
 if(mo>.05){const h=10+mo*52;const d=`M${-mw},${my-mc*18}Q0,${my-10-mc*4} ${mw},${my-mc*18}Q${mw*.86},${my+h+mc*8} 0,${my+h+mc*10}Q${-mw*.86},${my+h+mc*8} ${-mw},${my-mc*18}Z`;const p=P(g,d,'#4a1424',INK,7);g.save();g.clip(p);g.fillStyle='#fff';g.fillRect(-mw,my-30,mw*2,30+Math.min(12,h*.3));if(c.k){g.fillStyle='#4a1424';g.fillRect(-7,my-30,14,60)}g.fillStyle='#d8606a';g.beginPath();g.ellipse(0,my+h+6,mw*.6,h*.42,0,0,TAU);g.fill();g.restore()}
 else{g.beginPath();g.moveTo(-mw,my-mc*18);g.quadraticCurveTo(0,my+mc*26,mw,my-mc*18);g.strokeStyle=c.beard?'#e0a890':INK;g.lineWidth=8;g.stroke();g.beginPath();g.moveTo(-18,my+26);g.quadraticCurveTo(0,my+32,18,my+26);g.strokeStyle=c.sh;g.lineWidth=5;if(!c.beard)g.stroke()}
 if(who=='zoe'){curls(g,[[-150,-150,46],[-108,-200,50],[-52,-226,48],[10,-234,48],[70,-222,48],[122,-188,48],[158,-140,42],[-176,-96,34],[178,-92,32],[-184,-44,22],[186,-42,20]],c.hair,c.hi)}
 if(who=='theo'){curls(g,[[-172,-92,40],[-160,-160,52],[-120,-216,56],[-62,-252,58],[4,-264,60],[70,-250,58],[126,-212,54],[162,-154,50],[174,-90,38],[-86,-190,40],[-28,-206,42],[34,-204,40],[92,-186,38]],c.hair,c.hi)}
 if(who=='dad'){P(g,'M-178,-40C-190,-170-150,-292-20,-296C110,-306 196,-200 178,-40C170,-90 160,-130 140,-160C80,-150-20,-160-70,-196C-110,-170-160,-130-178,-40Z',c.hair,INK,7);g.beginPath();g.moveTo(-60,-250);g.quadraticCurveTo(30,-250,110,-210);g.strokeStyle=c.hi;g.lineWidth=7;g.stroke()}
 if(c.bob){P(g,'M-186,-20C-196,-190-110,-292 10,-292C130,-292 196,-190 186,-20C176,-90 120,-150 40,-214C-20,-150-150,-120-186,-20Z',c.hair,INK,7);g.beginPath();g.moveTo(-130,-190);g.quadraticCurveTo(-60,-260,30,-262);g.strokeStyle=c.hi;g.lineWidth=7;g.stroke()}}
// body: hoodie, drawn from the neck down. col base, sh shade
export function body(g,who,col,sh,o={}){const c=CAST[who];
 P(g,'M-150,270C-150,190 150,190 150,270L120,420L-120,420Z',sh,INK,8);g.fillStyle='rgba(20,10,50,.35)';g.fillRect(-120,262,240,140);P(g,'M-62,170L-66,330C-40,372 40,372 66,330L62,170Z',c.sh,INK,7);
 const br=o.br||0;
 P(g,`M-120,300C-230,322-338,372-372,520L-430,1300L430,1300L372,520C338,372 230,322 120,300C90,372 40,402 0,404C-40,402-90,372-120,300Z`,col,INK,8);
 g.save();g.clip(new Path2D(`M-120,300C-230,322-338,372-372,520L-430,1300L430,1300L372,520C338,372 230,322 120,300C90,372 40,402 0,404C-40,402-90,372-120,300Z`));g.fillStyle=sh;g.globalAlpha=.6;g.fill(new Path2D('M430,300L430,1300L130,1300C230,980 250,640 190,300Z'));g.fill(new Path2D('M-430,1300L-250,1300C-262,1000-246,760-236,600C-300,760-360,900-430,1300Z'));g.globalAlpha=1;g.restore();
 P(g,'M-128,262C-176,290-190,352-120,420C-70,460-30,470 0,470C30,470 70,460 120,420C190,352 176,290 128,262C120,350 60,392 0,394C-60,392-120,350-128,262Z',sh,INK,8);
 for(const s of[-1,1]){g.beginPath();g.moveTo(s*44,452);g.quadraticCurveTo(s*(54+br*4),540,s*46,610);g.strokeStyle=INK;g.lineWidth=17;g.stroke();g.strokeStyle='#f6efe0';g.lineWidth=8;g.stroke();g.beginPath();g.arc(s*46,614,11,0,TAU);fs(g,'#f6efe0',INK,5)}}
// both arms holding a phone, screen toward the character
export function holdPhone(g,who,col,sh,y=720,th=0,buzz=0){const c=CAST[who];g.save();g.translate(buzz,y);
 for(const s of[-1,1]){P(g,`M${s*410},520C${s*400},300 ${s*330},130 ${s*190},96L${s*150},190C${s*240},260 ${s*270},380 ${s*250},560Z`,col,INK,8);P(g,`M${s*214},70L${s*140},196L${s*108},168L${s*170},52Z`,sh,INK,7)}
 rr(g,-104,-150,208,372,34);fs(g,'#1b1f33',INK,8);rr(g,-94,-140,188,352,27);fs(g,null,'#3a4266',4);rr(g,-82,-128,78,84,22);fs(g,'#2a3050',INK,4);for(const[x,y]of[[-60,-104],[-26,-104],[-60,-68]]){g.beginPath();g.arc(x,y,13,0,TAU);fs(g,'#0b0e1c','#525c8c',4)}
 for(const s of[-1,1]){P(g,`M${s*176},70C${s*140},40 ${s*120},44 ${s*108},60L${s*108},190C${s*130},214 ${s*170},190 ${s*182},150Z`,c.skin,INK,7);for(let i=0;i<4;i++){rr(g,s>0?52:-110,44+i*37,58,33,16);fs(g,c.skin,INK,6)}const k=th*(s>0?1:0)*10;P(g,`M${s*150},60C${s*140},10 ${s*118},${-22+k} ${s*96},${-30+k}C${s*78},${-30+k} ${s*78},${-4+k} ${s*92},14C${s*104},34 ${s*108},52 ${s*112},72Z`,c.skin,INK,7)}
 g.restore()}
// ---------- rooms
export function bedroom(){const c=mk(1400,2100),g=c.getContext('2d'),r=rng(4);let q=g.createLinearGradient(0,0,0,2100);q.addColorStop(0,'#232a63');q.addColorStop(.6,'#2d3576');q.addColorStop(1,'#1c2150');g.fillStyle=q;g.fillRect(0,0,1400,2100);
 g.globalAlpha=.16;g.fillStyle='#4a55a8';for(let x=0;x<1400;x+=112)g.fillRect(x,0,56,2100);g.globalAlpha=1;
 // window
 rr(g,860,300,400,560,18);fs(g,'#101642',INK,8);g.save();g.clip();q=g.createLinearGradient(0,300,0,860);q.addColorStop(0,'#131b52');q.addColorStop(1,'#3f56a8');g.fillStyle=q;g.fillRect(860,300,400,560);g.beginPath();g.arc(1150,430,58,0,TAU);g.fillStyle='#f3efd2';g.fill();g.beginPath();g.arc(1126,418,52,0,TAU);g.fillStyle='#1a2360';g.fill();for(let i=0;i<26;i++){g.fillStyle='rgba(255,255,255,.7)';g.fillRect(870+r()*380,310+r()*280,4,4)}
 g.fillStyle='#0f1540';for(const[x,h,w]of[[850,150,130],[990,210,110],[1110,120,170]]){g.fillRect(x,860-h,w,h);P(g,`M${x-14},${860-h}L${x+w/2},${800-h}L${x+w+14},${860-h}Z`,'#0f1540')}g.fillStyle='#ffd56a';g.fillRect(1024,700,26,32);g.fillRect(1160,780,26,30);g.restore();
 g.strokeStyle='#d8d2ee';g.lineWidth=20;rr(g,860,300,400,560,18);g.stroke();g.lineWidth=12;g.beginPath();g.moveTo(1060,300);g.lineTo(1060,860);g.moveTo(860,580);g.lineTo(1260,580);g.stroke();g.strokeStyle=INK;g.lineWidth=5;rr(g,848,288,424,584,22);g.stroke();
 for(const s of[0,1]){const x=s?1236:760;P(g,`M${x},270C${x+30},480 ${x-10},700 ${x+10},940L${x+130},940C${x+110},700 ${x+140},480 ${x+124},270Z`,'#6a3f8e',INK,7);g.strokeStyle='#4c2a6c';g.lineWidth=6;for(const k of[36,72,100]){g.beginPath();g.moveTo(x+k,280);g.quadraticCurveTo(x+k+10,600,x+k+4,930);g.stroke()}}
 rr(g,730,256,660,24,12);fs(g,'#c99a4a',INK,6);
 // door behind
 g.fillStyle='#141a44';g.fillRect(96,420,390,1300);rr(g,120,444,342,1300,6);fs(g,'#58407c',INK,8);for(const[y,h]of[[490,330],[870,420]]){rr(g,160,y,262,h,12);fs(g,'#4a3470',INK,5)}g.beginPath();g.arc(424,850+0,17,0,TAU);fs(g,'#f2c14e',INK,5);
 rr(g,196,540,190,190,10);fs(g,'#f2c14e',INK,5);txt(g,'ZOE’S',291,626,56,'#2a1a3a','center','AN');txt(g,'ROOM',291,692,56,'#2a1a3a','center','AN');
 // shelf + polaroids
 rr(g,520,380,190,150,8);fs(g,'#e9e4f4',INK,6);g.fillStyle='#e8705a';g.fillRect(534,394,162,104);g.beginPath();g.arc(620,460,34,0,TAU);g.fillStyle='#f6c66a';g.fill();rr(g,540,570,150,170,8);fs(g,'#e9e4f4',INK,6);g.fillStyle='#4fa6a0';g.fillRect(552,582,126,118);P(g,'M552,700L590,640L620,680L650,620L678,700Z','#2c6a70');
 // headboard
 P(g,'M150,1330C150,1130 330,1070 700,1070C1070,1070 1250,1130 1250,1330L1250,2100L150,2100Z','#8a4a5a',INK,9);P(g,'M210,1350C210,1190 370,1130 700,1130C1030,1130 1190,1190 1190,1350L1190,2100L210,2100Z','#a35c68',INK,6);for(const x of[380,540,700,860,1020]){g.beginPath();g.arc(x,1270,13,0,TAU);fs(g,'#7a3f50',INK,5)}
 for(const[x,a]of[[430,-.1],[970,.1]]){g.save();g.translate(x,1560);g.rotate(a);rr(g,-270,-180,540,400,90);fs(g,'#c9cdf2',INK,8);rr(g,-230,-140,460,320,70);fs(g,null,'#a5abdc',6);g.restore()}
 return c}
export function lights(g,t,ox,oy,k=1){const cs=['#ffd56a','#ff8a6a','#7ad8ff','#c79aff'];g.save();g.translate(ox,oy);g.beginPath();g.strokeStyle='#0b0e24';g.lineWidth=5;for(let i=0;i<=40;i++){const x=i*35,y=170+Math.sin(i*.52)*34;i?g.lineTo(x,y):g.moveTo(x,y)}g.stroke();for(let i=1;i<20;i++){const x=i*70,y=186+Math.sin(i*2*.52)*34,b=(.65+.35*Math.sin(t*1.7+i*1.9))*k;const q=g.createRadialGradient(x,y,2,x,y,52);q.addColorStop(0,cs[i%4]);q.addColorStop(1,'rgba(0,0,0,0)');g.globalAlpha=.5*b;g.fillStyle=q;g.fillRect(x-52,y-52,104,104);g.globalAlpha=1;g.beginPath();g.ellipse(x,y,9,13,0,0,TAU);fs(g,cs[i%4],'#0b0e24',3)}g.restore()}
// close-up phone: ui drawn in 900x1500 space
export function phone(g,ui,x,y,s,sh=0,hands='zoe'){g.save();g.translate(x+sh,y);g.scale(s,s);
 g.save();g.shadowColor='rgba(120,160,255,.55)';g.shadowBlur=90;rr(g,-478,-28,956,1960,110);g.fillStyle='#0a0c18';g.fill();g.restore();rr(g,-478,-28,956,1960,110);fs(g,'#0a0c18','#3b4470',8);
 g.save();rr(g,-450,0,900,1900,86);g.clip();g.translate(-450,0);ui(g);g.restore();rr(g,-110,22,220,46,23);g.fillStyle='#000';g.fill();
 const c=CAST[hands];for(const s2 of[-1,1]){P(g,`M${s2*640},1080C${s2*600},980 ${s2*540},940 ${s2*500},960C${s2*462},984 ${s2*462},1060 ${s2*470},1130C${s2*450},1200 ${s2*452},1300 ${s2*480},1400L${s2*520},1960L${s2*900},1960Z`,c.skin,INK,8);P(g,`M${s2*492},980C${s2*474},1000 ${s2*474},1040 ${s2*480},1070C${s2*510},1076 ${s2*534},1040 ${s2*528},990C${s2*520},970 ${s2*504},970 ${s2*492},980Z`,'#e9b795',INK,4)}g.restore()}
export function avatar(g,who,x,y,r,ring='#fff'){g.save();g.beginPath();g.arc(x,y,r,0,TAU);g.fillStyle={zoe:'#f2b13e',theo:'#4fb8a8',dad:'#5a86e8',mom:'#e86a8a'}[who];g.fill();g.clip();g.translate(x,y+r*.2);g.scale(r/265,r/265);headBack(g,who);g.save();g.translate(0,-0);const c=CAST[who];P(g,'M-62,170L-66,330L66,330L62,170Z',c.sh,INK,7);P(g,'M-300,420C-250,310-110,300 0,300C110,300 250,310 300,420Z',{zoe:'#c8702a',theo:'#d8524a',dad:'#33466e',mom:'#8a3f8e'}[who],INK,7);head(g,who,{mouth:[56,.8,0]});g.restore();g.restore();g.beginPath();g.arc(x,y,r,0,TAU);g.strokeStyle=ring;g.lineWidth=Math.max(4,r*.1);g.stroke()}
// ---- maps
export function city(){const c=mk(2000,3400),g=c.getContext('2d'),r=rng(11);g.fillStyle='#1a2140';g.fillRect(0,0,2000,3400);
 P(g,'M-20,300C400,420 500,200 900,330C1300,460 1500,260 2020,380L2020,180C1500,70 1300,250 900,140C500,30 400,230-20,110Z','#24509a');
 for(let i=0;i<7;i++)for(let j=0;j<12;j++){const x=30+i*285,y=520+j*240;if(i==1&&j<2||i==5&&j>4){if((i==1&&j==0)||(i==5&&j==5)){rr(g,x,y,245,440,26);g.fillStyle='#1f5a4a';g.fill();for(let k=0;k<12;k++){g.beginPath();g.arc(x+30+r()*180,y+30+r()*380,16+r()*10,0,TAU);g.fillStyle='#2b7a60';g.fill()}}continue}for(let k=0;k<6;k++){rr(g,x+(k%3)*83,y+Math.floor(k/3)*100,72,86,9);g.fillStyle=['#2a335c','#2e3866','#27305a'][Math.floor(r()*3)];g.fill()}}
 g.strokeStyle='#3d4878';g.lineWidth=5;g.setLineDash([26,22]);for(let i=0;i<8;i++){g.beginPath();g.moveTo(10+i*285,480);g.lineTo(10+i*285,3400);g.stroke()}for(let j=0;j<13;j++){g.beginPath();g.moveTo(0,502+j*240);g.lineTo(2000,502+j*240);g.stroke()}g.setLineDash([]);
 rr(g,945,1205,190,150,14);fs(g,'#e8a24a','#ffd58a',6);P(g,'M930,1225L1040,1160L1150,1225Z','#c8643c','#ffd58a',6);return c}
export const ROOM={kitchen:[200,930],stairs:[125,650],hall:[640,650],zoe:[735,330],theo:[150,330],mom:[440,330],door:[735,560]};
export function plan(g,hot,t){g.fillStyle='#131933';g.fillRect(-300,-600,1500,3000);g.strokeStyle='rgba(90,110,190,.13)';g.lineWidth=2;for(let i=-300;i<1200;i+=50){g.beginPath();g.moveTo(i,-600);g.lineTo(i,2400);g.stroke()}for(let i=-600;i<2400;i+=50){g.beginPath();g.moveTo(-300,i);g.lineTo(1200,i);g.stroke()}
 const R={theo:[20,110,280,430,"THEO’S ROOM"],mom:[300,110,280,430,'MOM & DAD'],zoe:[580,110,300,430,'YOU'],stairs:[20,540,230,220,'STAIRS'],hall:[250,540,630,220,'HALLWAY'],kitchen:[20,760,400,420,'KITCHEN'],liv:[420,760,460,420,'LIVING ROOM']};
 for(const k in R){const[x,y,w,h,n]=R[k];g.fillStyle='#1f2850';g.fillRect(x,y,w,h);if(hot[k]){g.fillStyle=`rgba(255,60,70,${.34*hot[k]*(.8+.2*Math.sin(t*9))})`;g.fillRect(x,y,w,h)}}
 g.strokeStyle='#3c4880';g.lineWidth=5;const f=(x,y,w,h,r=10)=>{rr(g,x,y,w,h,r);g.stroke()};f(40,380,120,150);f(50,390,100,36);f(330,380,220,150);f(345,392,86,36);f(449,392,86,36);f(740,380,120,150);f(750,390,100,36);f(600,130,90,50);f(40,1090,360,70);f(170,880,140,110);f(500,1070,300,86,24);f(560,930,180,80);for(let i=0;i<7;i++){g.beginPath();g.moveTo(45+i*28,560);g.lineTo(45+i*28,620);g.stroke()}
 g.strokeStyle='#8fa0e6';g.lineWidth=11;g.lineCap='square';for(const k in R){const[x,y,w,h]=R[k];g.strokeRect(x,y,w,h)}
 g.strokeStyle='#1f2850';g.lineWidth=14;g.lineCap='butt';for(const[a,b,c,d]of[[200,540,270,540],[330,540,400,540],[690,540,780,540],[250,600,250,710],[70,760,150,760],[420,900,420,1010]]){g.beginPath();g.moveTo(a,b);g.lineTo(c,d);g.stroke()}
 for(const k in R){const[x,y,w,h,n]=R[k];txt(g,n,x+w/2,y+(k=='stairs'?200:42)+(k=='hall'?0:0),26,hot[k]>.3?'#ffd0d0':'#9fb0ea','center','IB')}}
export function dot(g,x,y,t,s=1){for(let i=0;i<2;i++){const u=((t*1.1+i*.5)%1);g.beginPath();g.arc(x,y,(26+u*74)*s,0,TAU);g.strokeStyle=`rgba(255,60,70,${(1-u)*.8})`;g.lineWidth=7*s;g.stroke()}g.save();g.shadowColor='#ff3040';g.shadowBlur=40;g.beginPath();g.arc(x,y,30*s,0,TAU);g.fillStyle='#ff3345';g.fill();g.restore();g.beginPath();g.arc(x,y,30*s,0,TAU);g.strokeStyle='#fff';g.lineWidth=7*s;g.stroke();txt(g,'?',x,y+15*s,42*s,'#fff','center','AN')}
// inside of her door
export function doorRoom(){const c=mk(1300,2200),g=c.getContext('2d');let q=g.createLinearGradient(0,0,1300,0);q.addColorStop(0,'#1a2052');q.addColorStop(.5,'#2c3474');q.addColorStop(1,'#1a2052');g.fillStyle=q;g.fillRect(0,0,1300,2200);g.globalAlpha=.16;g.fillStyle='#4a55a8';for(let x=30;x<1300;x+=112)g.fillRect(x,0,56,1720);g.globalAlpha=1;
 g.fillStyle='#10143a';g.fillRect(0,1700,1300,500);g.strokeStyle='#1c2252';g.lineWidth=6;for(const[a,b]of[[650,650],[420,200],[880,1100],[180,-300],[1120,1600]]){g.beginPath();g.moveTo(a,1700);g.lineTo(b,2200);g.stroke()}g.fillStyle='#4d3a7a';g.fillRect(0,1660,1300,42);g.strokeStyle=INK;g.lineWidth=6;g.strokeRect(-9,1660,1320,42);
 rr(g,330,330,640,1375,8);fs(g,'#d8d2ee',INK,9);
 // poster and light switch, dresser
 rr(g,60,560,210,290,8);fs(g,'#e8705a',INK,6);g.beginPath();g.arc(165,680,62,0,TAU);fs(g,'#f6c66a',INK,5);txt(g,'MOON',165,810,54,'#2a1a3a','center','AN');rr(g,1040,980,70,110,12);fs(g,'#e9e4f4',INK,6);rr(g,1062,1010,26,50,8);fs(g,'#c4bede',INK,4);
 rr(g,1050,1290,330,420,14);fs(g,'#a35c68',INK,8);for(const y of[1320,1450,1580]){rr(g,1076,y,300,108,10);fs(g,'#8a4a5a',INK,6);g.beginPath();g.arc(1200,y+54,13,0,TAU);fs(g,'#f2c14e',INK,4)}g.beginPath();g.ellipse(1150,1210,46,80,0,0,TAU);fs(g,'#4fa66a',INK,6);rr(g,1106,1240,92,54,10);fs(g,'#e8705a',INK,6);return c}
export function doorLeaf(){const c=mk(600,1340),g=c.getContext('2d');rr(g,5,5,590,1330,6);fs(g,'#6a4c96',INK,8);g.fillStyle='rgba(20,10,50,.3)';g.fillRect(430,8,162,1324);for(const[x,y,h]of[[60,70,440],[330,70,440],[60,580,680],[330,580,680]]){rr(g,x,y,210,h,12);fs(g,'#58407c',INK,6);rr(g,x+16,y+16,178,h-32,8);fs(g,null,'#8468b0',4)}g.beginPath();g.ellipse(548,690,30,30,0,0,TAU);fs(g,'#f2c14e',INK,7);g.beginPath();g.arc(540,682,9,0,TAU);g.fillStyle='#fff3c0';g.fill();rr(g,532,740,32,52,8);fs(g,'#c99a4a',INK,5);
 g.strokeStyle='#d0b44a';g.lineWidth=0;return c}

// hallway seen through the open door, 600x1340
export function hall(){const c=mk(600,1340),g=c.getContext('2d');let q=g.createLinearGradient(0,0,0,1340);q.addColorStop(0,'#5a3a4e');q.addColorStop(1,'#8a5a52');g.fillStyle=q;g.fillRect(0,0,600,1340);g.globalAlpha=.14;g.fillStyle='#ffd8a0';for(let x=0;x<600;x+=80)g.fillRect(x,0,40,1010);g.globalAlpha=1;
 q=g.createRadialGradient(300,160,10,300,160,620);q.addColorStop(0,'rgba(255,214,130,.75)');q.addColorStop(1,'rgba(255,200,110,0)');g.fillStyle=q;g.fillRect(0,0,600,1340);
 for(const[x,y,w,h,k]of[[70,330,150,190,'#4fa6a0'],[250,300,120,150,'#e8705a'],[400,350,140,180,'#7a86d8']]){rr(g,x,y,w,h,8);fs(g,'#2a1c30',INK,6);g.fillStyle=k;g.fillRect(x+14,y+14,w-28,h-28)}
 g.fillStyle='#4a2c3a';g.fillRect(0,1000,600,340);g.fillStyle='#d8c4c0';g.fillRect(0,970,600,32);g.strokeStyle=INK;g.lineWidth=6;g.strokeRect(-8,970,616,32);g.strokeStyle='#38202e';g.lineWidth=5;for(const[a,b]of[[300,300],[180,60],[420,540],[60,-160],[540,760]]){g.beginPath();g.moveTo(a,1004);g.lineTo(b,1340);g.stroke()}
 P(g,'M120,1060L480,1060L560,1240L40,1240Z','#a8434e',INK,6);P(g,'M146,1080L454,1080L516,1220L84,1220Z',null,'#e8a24a',6);return c}
// under the bed
export function under(){const c=mk(1240,2100),g=c.getContext('2d');let q=g.createLinearGradient(0,0,0,2100);q.addColorStop(0,'#2d3576');q.addColorStop(1,'#141a44');g.fillStyle=q;g.fillRect(0,0,1240,2100);
 g.fillStyle='#05060f';g.fillRect(0,880,1240,560);q=g.createLinearGradient(0,1420,0,2100);q.addColorStop(0,'#1c2152');q.addColorStop(1,'#2a3170');g.fillStyle=q;g.fillRect(0,1420,1240,680);g.strokeStyle='#151a42';g.lineWidth=7;for(const[a,b]of[[620,620],[400,230],[840,1010],[180,-180],[1060,1420]]){g.beginPath();g.moveTo(a,1424);g.lineTo(b,2100);g.stroke()}for(const y of[1520,1680,1900]){g.beginPath();g.moveTo(0,y);g.lineTo(1240,y);g.stroke()}
 for(const x of[40,1130]){rr(g,x,860,70,590,14);fs(g,'#6a3444',INK,8)}
 P(g,'M-20,-20L1260,-20L1260,820C1180,900 1120,840 1050,890C960,940 900,850 800,900C700,950 620,860 520,905C420,950 330,850 240,900C160,940 90,850-20,890Z','#a9aee0',INK,9);g.save();g.clip(new Path2D('M-20,-20L1260,-20L1260,820C1180,900 1120,840 1050,890C960,940 900,850 800,900C700,950 620,860 520,905C420,950 330,850 240,900C160,940 90,850-20,890Z'));g.fillStyle='rgba(60,60,150,.35)';for(let x=60;x<1240;x+=200)g.fill(new Path2D(`M${x},300C${x+30},500 ${x-10},700 ${x+30},960L${x+90},960C${x+60},700 ${x+80},500 ${x+50},300Z`));g.strokeStyle='#8489c6';g.lineWidth=8;for(let y=160;y<700;y+=180){g.beginPath();g.moveTo(-20,y);g.quadraticCurveTo(620,y+60,1260,y);g.stroke()}g.restore();return c}
