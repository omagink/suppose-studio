import {grp,box,cyl,sph,glow,mat,plane,tex,DAY,DUSK,NIGHT,ROOM,DARK,pr,es,cl,bk,lerp} from './engine.js';import {setup} from './play.js';
let fr;export const frame=t=>fr(t);
const shots=[{at:0,set:'day',li:{...DAY,hi:1.7},pull:1,cam:[[0,5.2,.6],[0,5.2,.6],[.2,4.9,-7.4],[.2,4.9,-7.4],43],f(c){
 c.put('me',-1.9,-4.6,.22,'hush','shock',{f:p=>{p.ar.rotation.set(-1.75,0,-.5);p.be.er=-1.9}});
 c.put('dad',2.1,-7.9,-.3,'shake','scared');
 c.cubes(90,['#4f8a4f','#36663a','#f2c79c','#2c2220','#4a3a30'],(i,a,b,d)=>{const u=b*b;return[2.6+u*3.4,1+a*5.4+u*1.2,-6.7+(d-.5)*1.2,.5*(1-u*.7)]});return{vig:.3,ap:1.3,ex:1.2}}}];
export async function init(){fr=await setup('thumb.json',['me','dad'],shots,{})}
