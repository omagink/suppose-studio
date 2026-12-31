import {DAY,DUSK,NIGHT,ROOM,DARK,pr,es,cl,bk,lerp,searchbar,battery,box,grp,cyl,mat,glow} from './engine.js';import * as PR from './props.js';
export {DAY,DUSK,NIGHT,ROOM,DARK,pr,es,cl,bk,lerp,searchbar,battery,box,grp,cyl,mat,glow,PR};export const PI=Math.PI,R='#ff5a4f',Y='#ffcf3f',G='#6bea7c',W='#fff';
export const S=(at,set,li,cam,f,o={})=>({at,set,li,cam,f,pull:1,...o});
export const RM={...ROOM,hi:1.4,si:2.7},NR={...ROOM,hi:.75,si:.9,s:'#9fb8ff',hs:'#8aa0e0',hg:'#3a3a58',pts:[{p:[2.7,5,-6],i:46,c:'#ffb45a',d:18}]},NS={...NIGHT,hi:2.6,si:3.2,pts:[{p:[0,8,2],i:70,c:'#ffe0b8',d:24}]};
// search bar / battery floating over a head
export const bar=(c,n,txt,o={})=>{const p=c.P[n],k=o.k??1;return c.lab('sb'+n,txt,p.g.position.x+(o.dx||0),p.g.position.y+p.top+(o.dy??1.25)+.09*Math.sin(c.T*2.2+p.g.position.x),p.g.position.z+(o.dz||0),{mk:t=>searchbar(t,{h:o.h||1.05,bc:o.bc}),k})};
export const bat=(c,n,v,o={})=>{const p=c.P[n];v=Math.round(v);const bl=v<=5&&v>0&&(c.T*4)%1<.45?.82:1;return c.lab('bt'+n,''+v,p.g.position.x+(o.dx||0),p.g.position.y+(o.y??p.top)+(o.dy??1.15)+.07*Math.sin(c.T*2.4+p.g.position.x),p.g.position.z+(o.dz||0),{mk:t=>battery(t,{h:o.h||1.45}),k:(o.k??1)*bl})};
export const poof=(c,t,x,y,z,sx,sy,sz,cols,n=70)=>{const u=c.T-t;if(u<0||u>1.1)return;c.cubes(n,cols,(i,a,b,d)=>[x+(a-.5)*sx*(1+u),y+b*sy+u*(3+6*d),z+(d-.5)*sz*(1+u),(.25+.55*d)*(1-u/1.1)])};
window.CAPY=1405;
