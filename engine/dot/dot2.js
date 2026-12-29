export default o=>{const{A,g,T,J,lp,sm,eo,cl,back,girl,phoneShot,chat,planUI,PINS,notif,door,bubble,card,vign,BEDB,txt,noise,floorPhone,bedUnder,room,K}=o;
const s=l=>J.L[l].s,B=4,isA=/A/.test(K);
const dadc=(t,m,ty,z,y,x)=>phoneShot(t,chat(t,{title:'Dad',sub:'Private message',who:['dad'],clock:'11:55',msgs:m,typing:ty}),{z,y:y||300,sh:x||0});
const openA=[
{a:0,cut:0,f(t,u,p){const k=T(0,'so');door(t,{z:lp(1.08,1.2,u),kn:[.05,.3],feet:t<k+.35?1:0,open:.0+sm((t-k-.45)/.85)});if(t<k)bubble(t,0,'Let me in.',540,560)}},
{a:T(1),f(t,u,p){door(t,{z:lp(1.2,1.34,sm(u)),open:1,inside(){A.rr(g,592,1420,84,34,8);g.fillStyle='#0a0c18';g.fill();g.fillStyle='#bfe8ff';g.fillRect(600,1424,68,20)}})}},
{a:T(2),f(t,u,p){floorPhone(t,lp(.8,.95,u),0)}},
{a:T(3),f(t,u,p){floorPhone(t,lp(.95,1.1,u),1);return{flash:.2-p}}}];
const b0={from:'zoe',text:'theres someone at my door',at:0};
const openB=[
{a:0,cut:0,f(t,u,p){girl(t,{s:lp(1.4,1.5,u),y:930,bg:BEDB,mood:'fear',look:t<.7?'door':'phone',lookFrom:'door',lt:t-.7,type:1,noblink:1});for(const q of[.05,.3,.55])if(t>q&&t<q+.4)txt(g,'KNOCK',260+q*1120,440+(q==.3?80:0),130,`rgba(255,90,100,${1-(t-q)/.4})`,'center','AN');vign(.7)}},
{a:T(1),f(t,u,p){phoneShot(t,chat(t,{title:'Dad',sub:'Private message',who:['dad'],clock:'11:54',msgs:[{...b0,at:T(1,'at')}],draft:['theres someone at my door',T(1)-.15,T(1,'at')-.05],typing:[['dad',s(1)+.05,99]]}),{z:lp(1,1.06,u)})}},
{a:T(2),f(t,u,p){dadc(t,[b0,{from:'dad',text:'DON’T open it.',at:T(2,"don't")-.05,nn:1},{from:'dad',text:'That’s not Theo.',at:T(2,"that's")-.05,nn:1,hot:T(2,"that's")+.2}],[['dad',0,T(2,"don't")-.06]],lp(1.06,1.14,u),lp(300,280,u),t>T(2,"that's")&&t<T(2,"that's")+.25?Math.sin(t*90)*7:0)}},
{a:T(3),f(t,u,p){const k=sm((t-T(3,'stops')-.1)/.35);door(t,{z:lp(1.15,1.4,sm(u)),feet:1-k,kn:[T(3)-.1]})}}];
const noMom=PINS.filter(q=>q[0]!='mom');
const body=[
{a:T(B),f(t,u,p){const k=T(B,'gone'),q=cl((t-k)/.3);phoneShot(t,planUI(t,{z:lp(1.05,1.2,u),cx:lp(450,600,u),cy:lp(640,560,u),n:t>k+.1?4:5,clock:'11:55',pins:[PINS[0],PINS[1],PINS[2]],dot:q<1?[735,650]:null,ds:1.25*(1-q),hot:{hall:1-q}}),{z:1.02})}},
{a:T(B+1),f(t,u,p){phoneShot(t,chat(t,{title:'Mom',sub:'Private message',who:['mom'],clock:'11:55',msgs:[{from:'zoe',text:'did you see who that was??',at:T(B+1,'was')+.1,read:s(B+1)+.2,rt:'Read'},{from:'mom',text:'See who?',at:T(B+2,'see')-.05,nn:1,hot:T(B+2,'who')+.1}],draft:['did you see who that was??',T(B+1,'did')-.1,T(B+1,'was')],typing:[['mom',s(B+1)+.1,T(B+2,'see')-.07]]}),{z:lp(1,1.12,u)})}},
{a:T(B+3),f(t,u,p){girl(t,{s:lp(1.3,1.36,u),y:920,bg:BEDB,mood:'annoy',from:'worry',mt:p,type:1,tilt:-.03});vign()}},
{a:T(B+3,"mom's")-.03,f(t,u,p){dadc(t,[{from:'zoe',text:'moms being so weird rn',at:T(B+3,'weird')}],[['dad',s(B+3)+.15,99]],lp(1,1.3,sm(u)),lp(300,150,sm(u)))}},
{a:T(B+5),f(t,u,p){const w=T(B+5,"mom's");dadc(t,[{from:'zoe',text:'moms being so weird rn',at:0},{from:'dad',text:'Zoe.',at:T(B+5,'zoe')-.05,nn:1},{from:'dad',text:'Mom’s with me too.',at:w-.05,nn:1,hot:w+.15}],[['dad',0,T(B+5,'zoe')-.06],['dad',T(B+5,'zoe')+.15,w-.06]],lp(1.02,1.14,u),lp(300,270,u),t>w&&t<w+.3?Math.sin(t*90)*7:0);return{flash:t>w?.25-(t-w)*1.3:0}}},
{a:s(B+5)+.1,f(t,u,p){girl(t,{s:1.6+u*.06,y:890,bg:BEDB,mood:'shock',from:'worry',mt:p,look:'cam',lookFrom:'phone',lt:p,pop:p});vign(.8)}},
{a:T(B+6),f(t,u,p){const k=T(B+7,'mine'),c=sm((t-s(B+6)-.1)/.7),h=t>k?1:0;phoneShot(t,planUI(t,{n:4,clock:'11:56',z:lp(1.5,1.75,c)+(t>k?sm((t-k)/.8)*.35:0),cx:lp(290,720,c),cy:lp(330,360,c),py:660,pins:[...noMom,['mom',662,330,1,'Mom']],hot:{zoe:h}}),{z:1.05,sh:t>k&&t<k+.3?Math.sin(t*90)*8:0});return{flash:t>k?.3-(t-k)*1.3:0}}},
{a:T(B+8),f(t,u,p){girl(t,{s:lp(1.45,1.6,sm(u)),y:lp(960,910,u),bg:BEDB,mood:'fear',look:'up',lookFrom:'phone',lt:0,noblink:1,...(p<.5?{look:'phone'}:{look:t>T(B+8,'really')?'cam':'phone'}),...(t>T(B+8,'really')?{lookFrom:'phone',lt:(t-T(B+8,'really'))*.25}:{})});vign(.85)}},
{a:T(B+9),f(t,u,p){room(t,lp(420,960,sm(u)),900,1.12)}},
{a:T(B+10),f(t,u,p){const b=T(B+10,'buzzes');girl(t,{s:lp(1.2,1.28,u),y:990,mood:'fear',look:t>b+.1?'phone':'cam',lookFrom:'cam',lt:t-b-.1,buzz:t>b-.05&&t<b+.5});notif(t,b,{icon:'mom',title:'Mom',body:t>T(B+11,'look')-.05?'Look down.':'...'});vign()}},
{a:T(B+11,'down')-.02,f(t,u,p){const c=s(B+11)+1.15;bedUnder(t,p,sm((p-.55)/.25));if(t>c){const q=g.createLinearGradient(0,700,0,900);g.fillStyle=`rgba(8,8,34,${.45*cl((t-c)/.3)})`;g.fillRect(0,0,1080,1920);card(t,c,60,300,'A','LOOK','Lean over. Slowly.','#ff5a4a');card(t,c+.25,60,572,'B','RUN','Jump. Don’t look back.','#4a6cf0');if(t>c+.6){const k=back((t-c-.6)/.3)*(1+.03*Math.sin(t*8));g.save();g.translate(540,925);g.scale(k,k);g.font='76px AN';g.lineJoin='round';g.textAlign='center';g.strokeStyle='#05060f';g.lineWidth=22;g.strokeText('COMMENT A OR B',0,0);g.fillStyle='#ffc83c';g.fillText('COMMENT A OR B',0,0);g.restore()}}return{flash:p>.55?.3-(p-.55)*1.2:0,cap:t>s(B+11)+.1?0:1}}}];
return{shots:[...(isA?openA:openB),...body]}};
