import {DAY,NIGHT,ROOM,pr,es,cl,bk,lerp,box,grp} from './engine.js';import {setup} from './play.js';import * as PR from './props.js';
let fr;export const frame=t=>fr(t);const R='#ff5a4f',Y='#ffcf3f',PI=Math.PI;
const LN={...NIGHT,hi:2.7,si:3.2,fog:[80,240],pts:[{p:[2,8,4],i:90,c:'#ffe0b8',d:26}]},VD={sky:['#dfe9fb','#ffffff'],hs:'#ffffff',hg:'#c9d6ee',hi:2.1,s:'#fff4e2',si:2.3,sp:[16,30,20],fog:[70,210],rim:['#ffffff',1.2],box:40},HM={...ROOM,hi:1.3,si:2.2,pts:[{p:[6.6,6.4,-6],i:26,c:'#ffffff',d:22},{p:[0,8,4],i:26,c:'#fff0dc',d:22}]},HO={...HM,pts:[{p:[0,5.4,-9.4],i:30,c:'#ffffff',d:22},{p:[0,8,4],i:34,c:'#fff0dc',d:24}]},NT={...NIGHT,hi:2.7,si:3.3,box:40,fog:[90,300],pts:[{p:[0,9,0],i:26,c:'#ff8a70',d:22},{p:[4,12,2],i:60,c:'#ffe0b8',d:26}]};
const S=(at,set,li,cam,f,o={})=>({at,set,li,cam,pull:1,f:c=>{const F=c.F;if(F.tower){F.tower.visible=false;F.d.position.y=2.3}if(F.drift){F.drift(c.T);F.birds(c.T,o.b??0,o.bk||1);F.hs.visible=o.h!==0}if(F.door){F.door.rotation.y=0;if(F.clock)F.clock('8:51')}return f(c)},...o});
const ph=(c,n='me',t='MOM')=>c.held(n,'ph',PR.phone(t),{p:[0,-.3,.1],s:.55});
const lot=c=>c.prop('bk2',PR.bike2,7.6,.25,-8.6,.1,.92,0,.03);
const me=(c,x=0,z=-3.6,ry=.05,f='scared',a='phone',o={})=>{lot(c);const p=c.put('me',x,z,ry,a,f,{y:.35,...o});ph(c);return p};
const mom=(c,x,z,ry,f,a='phone',o={})=>{c.put('mom',x,z,ry,a,f,o);if(a=='phone')ph(c,'mom','ME')};
const shots=[
S(0,'void',VD,[[-10,1.5,31],[-6,4.4,22],[0,3.6,0],[0,3.8,0],54],c=>{c.F.hs.rotation.z=.14-.1*c.u;c.F.hs.position.y=1.6*(1-es(c.u));c.put('mom',-.05,4.95,0,'cheer','scared',{y:.45+c.F.hs.position.y,f:p=>{p.b.position.y=0}});return{}},{b:1,bk:.5}),
S([0,'and'],'homev',HM,[[3.6,6.6,7],[4,6.2,5],[4.6,4.8,-6.6],[4.6,4.9,-6.6],47],c=>{c.put('mom',4.5,-6.4,2.8,'still','scared',{f:p=>{p.al.rotation.set(-2.2,0,.15);p.ar.rotation.set(-2.2,0,-.15);p.be.el=p.be.er=-.3;p.h.rotation.y=.35*Math.sin(c.t*3)}});return{vig:.5}}),
S(1,'lotn',LN,[[-2,5.8,7],[-1.2,5.6,5],[0,4.2,-3.6],[0,4.2,-3.6],46],c=>{me(c,0,-3.6,.05,'*scared')}),
S([1,'look'],'homev',HM,[[-3.4,7.2,6.4],[-1.8,6.8,4.2],[4.2,5,-7],[4.6,5.2,-8],50],c=>{const u=cl(c.t/1.1);mom(c,lerp(.6,4.6,es(u)),lerp(-3.4,-6.2,es(u)),lerp(2.1,2.75,u),'flat',u<1?'walk':'phone');ph(c,'mom','ME')}),
S(2,'homev',HM,[[5.6,6,5.4],[5.2,5.8,3.6],[4,4.4,-6],[4,4.5,-6],46],c=>{mom(c,4.4,-6,.55,'shock','phone',{f:p=>{p.h.rotation.y=lerp(.2,.75,es(cl(c.t/.8)))}});return{vig:.5}}),
S([2,'honey'],'homev',HM,[[5,5.8,4],[4.7,5.6,2],[4.4,4.5,-6],[4.4,4.6,-6],44],c=>{mom(c,4.4,-6,.15,'*scared')}),
S(3,'void',VD,[[2,5,17],[1,13,44],[0,3.4,0],[0,2,0],56],c=>{},{e:0}),
S([3,'no'],'void',VD,[[-4,1,40],[-4,1,40],[0,2,0],[4,34,-30],60],c=>{}),
S([3,'no#1'],'void',VD,[[4,12,30],[4,12,30],[2,16,-20],[0,-30,-4],60],c=>{}),
S([3,'just'],'void',VD,[[-30,5,14],[-14,3,24],[-24,2,-28],[4,3,-34],54],c=>{}),
S(4,'void',VD,[[14,-4,24],[8,1,29],[0,8,0],[0,7,0],58],c=>{},{b:1,bk:.8}),
S(5,'void',VD,[[-13,3,22],[-10,4.5,20],[0,5,-4],[1,5,-4],54],c=>{c.prop('bus',PR.bus,lerp(-1,3,c.u),1.2+.6*Math.sin(c.T),-3,.35+c.t*.12,.95,.06,.13+.04*Math.sin(c.T*.8))},{h:0}),
S([5,'i#1'],'void',VD,[[2,-6,26],[10,-2,24],[34,8,-90],[52,14,-110],60],c=>{},{b:1,bk:1.3}),
S(6,'lotn',LN,[[1.8,5.6,5],[1,5.4,3],[0,4.4,-3.6],[0,4.5,-3.6],43],c=>{me(c,0,-3.6,0,c.t>.25?'shock':'flat','phone',{f:p=>{p.h.rotation.x=-.1*es(cl(c.t/.4))}})}),
S([6,'the'],'sqn',NT,[[-9,13,26],[-5,10,20],[0,3,0],[0,3.4,0],52],c=>{const t=c.L(6,'delete'),p=c.T-t,q=p<-.1?0:p<0?(p+.1)/.1:Math.max(0,1-p/.35);c.F.d.position.y=2.3-1.15*es(q);const u=p-.12;c.prop('bn',PR.bench,-6+0,.2,13,.3,1.5*(u<0?1:Math.max(.001,1-u/.18)));if(u>0)c.cubes(60,['#9a6236','#c98a4a','#ffffff'],(i,a,b,d)=>u<.9?[-6+(a-.5)*6*(1+u*2),1+b*2+u*(5+4*d),13+(d-.5)*3*(1+u*2),.55*(1-u/.9)]:0);return{sh:u>0&&u<.3?.09:0,flash:u>0?.3-u*2:0}}),
S([6,'it#1'],'void',VD,[[7,5,20],[5,4.6,15],[0,3.5,0],[0,3.2,0],50],c=>{const t=c.L(6,'somewhere')+.05,u=c.T-t;if(u>0)c.prop('bn',PR.bench,0,2.6+.4*Math.sin(c.T*2),0,.4+u*.8,2.3*bk(u/.22),.2,.12);c.cubes(60,['#9a6236','#c98a4a','#ffffff'],(i,a,b,d)=>{if(u<0){const k=cl(-u/.7);return[(a-.5)*22*k,3+(b-.5)*18*k,(d-.5)*18*k,.5]}return u<.5?[(a-.5)*16*u*2,3+(b-.5)*14*u*2,(d-.5)*12*u*2,.45*(1-u/.5)]:0});return{flash:u>0?.35-u*2:0,fc:'#ffffff'}},{h:0}),
S(7,'lotn',LN,[[-1.6,5.4,4.6],[-1,5.2,2.8],[0,4.4,-3.6],[0,4.5,-3.6],44],c=>{me(c,0,-3.6,.03,c.t<1.35?'*scared':'*angry')}),
S(8,'homev',HM,[[-2,6.4,5.4],[-1.4,6.2,4.4],[1.6,4.4,-3.6],[1.6,4.4,-3.6],46],c=>{mom(c,1.8,-3.6,-.15,'sad','phone',{f:p=>{p.h.rotation.x=.1+.14*Math.max(0,Math.sin(c.t*9))*(c.t<.9)}})}),
S([8,'and'],'lotn',LN,[[-3,5.8,6],[-2,5.6,4.6],[0,4.2,-3.6],[0,4.2,-3.6],45],c=>{const k=c.s(8,'knock')>-.02;me(c,0,-3.6,.1,k?'shock':'flat','phone',{f:p=>{if(k)p.h.rotation.z=-.13}});if(k)c.lab('kn','KNOCK KNOCK',0,8.2,-3.6,{h:1.1,c:Y,k:c.pop(8,'knock')})}),
S([8,'on'],'homev',HM,[[0,5.4,5.6],[0,5,1.4],[0,3.8,-9],[0,3.6,-9],46],c=>{const w=c.t%.95;mom(c,-3.1,-3.2,2.5,'scared');return{vig:.6,sh:(w<.1||(w>.22&&w<.32))?.07:0}}),
S(9,'lotn',LN,[[1.2,5.6,5],[.7,5.4,3.4],[0,4.1,-3.6],[0,4.2,-3.6],43],c=>{me(c,0,-3.4,0,'*angry','phone',{f:p=>{p.to.rotation.x=.12}})}),
S(10,'void',VD,[[-6,7,22],[-4,5.4,17],[0,2.6,5.6],[0,2.4,5.6],46],c=>{c.put('max',0,5.6,PI,'knock','flat',{y:.42})}),
S([10,'he'],'void',VD,[[2.6,3.2,14.6],[1.8,3.1,13],[0,2.8,6.6],[0,2.9,6.6],40],c=>{c.put('max',0,6.6,.15,'shake','sad',{y:.42})},{h:0}),
S(11,'homev',HO,[[-1.8,5.6,6],[-1,5.2,3.6],[0,3.6,-8.6],[0,3.4,-8.6],48],c=>{const u=es(pr(c.t,.25,1.2));c.F.door.rotation.y=1.75*u;c.put('max',0,-10.6,0,'still','flat',{y:0});mom(c,3.1,-6.4,-2.3,'scared','phone');return{vig:.4,flash:.18*u*(1-u)*4}}),
S([11,'i#1'],'homev',HO,[[-4.4,5.8,5],[-3.2,5.4,3.6],[.5,3.1,-6.6],[.5,3.1,-6.6],47],c=>{c.F.door.rotation.y=1.75;c.put('max',-.9,-7.2,1.1,'still','flat',{f:p=>p.h.rotation.x=-.24});c.put('mom',1.9,-5.8,-1.95,'reach','*smile',{f:p=>{p.to.rotation.x=.42;p.h.rotation.x=.0;p.ll.rotation.x=p.lr.rotation.x=-.5;p.be.kl=p.be.kr=.95;p.b.position.y=-.35}})}),
S(12,'homev',HO,[[-2.4,5.4,5],[-1.6,5.2,3.4],[.6,3.9,-6],[.8,4,-6],44],c=>{c.F.door.rotation.y=1.75;const k=c.s(12,'crying')>-.35;c.put('mom',1.6,-6,-.55,k?'cryy':'still',k?'cry':'shock');c.put('max',-1.5,-7.4,1.0,'still','flat',{f:p=>p.h.rotation.x=-.2});return{vig:.5}}),
S(13,'lotn',LN,[[-1,5.5,3.4],[-.6,5.4,1.8],[0,4.5,-3.6],[0,4.6,-3.6],42],c=>{me(c,0,-3.6,.05,'*scared')}),
S(14,'homev',HO,[[1.4,3.9,2.4],[1,3.8,-.2],[-.4,3.1,-7.2],[-.4,3.2,-7.2],43],c=>{c.F.door.rotation.y=1.75;const k=c.s(14,'max')>-.05;c.put('max',-.4,-7.2,.12,k?'wave':'still',k?'smile':'flat');if(k)c.lab('mx','MAX',-.4,5.9,-7.2,{h:1.1,c:R,k:c.pop(14,'max')})}),
S(15,'homev',HO,[[1.4,5.8,7],[.8,5.6,5],[.3,3.7,-6],[.3,3.8,-6],46],c=>{c.F.door.rotation.y=1.75;mom(c,1.7,-6,-.25,'*cry');c.put('max',-1.0,-5.8,.1,'still','smile',{f:p=>{p.ar.rotation.set(-.2,0,.55)}});return{vig:.5}}),
S(16,'lotn',LN,[[0,5.6,4.4],[0,5.4,1.6],[0,4.4,-3.6],[0,4.5,-3.6],44],c=>{me(c,0,-3.6,0,'shock','phone');return{vig:.5}}),
S([16,'brother'],'lotn',LN,[[4,7.4,13],[4.6,9,20],[3.6,4.4,-5.6],[4.4,7.4,-6],52],c=>{me(c,0,-3.4,.0,'scared','phone',{f:p=>{const u=es(pr(c.t,.7,1.5));p.h.rotation.y=.95*u;p.to.rotation.y=.3*u}});const k=c.t>.55;return{vig:.45,topy:300,top:k?[['DO YOU BELIEVE HIM?','#fff'],['A = YES    B = NO',Y],['PART 3 TOMORROW','#6bea7c']]:null}},{off:.35})];
export async function init(){fr=await setup('btn2.json',['me','mom','max'],shots,{col:{inside:R,window:'#fff',street:R,birds:R,knock:Y,"don't":R,max:R,brother:R}})}
