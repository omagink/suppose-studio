import json,subprocess,sys,numpy as np; from PIL import Image,ImageDraw,ImageFont
J=json.load(open('vo2/full.json'))['L']; F=ImageFont.truetype('/home/claude/nana/B.ttf',92); red={'ate','six','million','museum','screamed','alarm','froze','laughing','banana','pocket','millions','paper','art','really'}; grn={'thirty','five','cents','another','one'}
G=[]
for l,L in enumerate(J):
    g=[]
    for w in L['w']:
        t=' '.join(q[1] for q in g+[w])
        if g and (g[-1][1][-1] in ',.' or ((len(g)>=3 or len(t)>16) and not (w[1][-1] in ',.' and len(w[1])<=6 and len(g)<=3))): G.append((l,g)); g=[]
        g=g+[w]
    G.append((l,g))
def fix(l,x):
    x=x.upper().strip('.,'); return x
def Yy(t): return 1325 if t<1.72 else 1500 if t<10.72 else 1290 if t<14.42 else 1500 if t<17.22 else 1058 if t<21.53 else 1500
src,out=sys.argv[1:3]; n=int(sys.argv[3]) if len(sys.argv)>3 else 664; only=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else None
def draw(i):
    im=Image.open(f'{src}/{i:04d}.png').convert('RGB'); w,h=im.size; im=im.resize((1080,1920),Image.LANCZOS); t=i/24; d=ImageDraw.Draw(im); Y=Yy(t)
    for j,(l,g) in enumerate(G):
        a=g[0][0]; b=G[j+1][1][0][0] if j+1<len(G) else 26.95
        if a-.03<=t<b-.03 and t<J[l]['t']+J[l]['d']+.25:
            tx=[fix(l,q[1]) for q in g]
            if 'TWENTY' in tx and l==7: tx=['AND','IN','2023']
            pop=1+.16*max(0,1-(t-a)/.10); f=F.font_variant(size=int(92*pop)); sp=26; W=[d.textlength(x,font=f) for x in tx]; k=min(1,960/(sum(W)+sp*(len(W)-1)))
            if k<1: f=F.font_variant(size=int(92*pop*k)); W=[d.textlength(x,font=f) for x in tx]
            x=540-(sum(W)+sp*(len(W)-1))/2
            for s_ in(1,0):
                xx=x
                for q,ww in zip(tx,W):
                    z=q.lower(); c=(90,235,110) if z in grn and l in(4,6) else (255,74,60) if z in red else (255,221,30)
                    if s_: d.text((xx,Y+8),q,font=f,anchor='lm',fill=(0,0,0),stroke_width=15,stroke_fill=(0,0,0))
                    else: d.text((xx,Y),q,font=f,anchor='lm',fill=c)
                    xx+=ww+sp
    if t>=24.3:
        p=min(1,(t-24.3)/.15); 
        for tx,y,s,c in(('BASED ON A TRUE STORY',196,58,(255,255,255)),('SEOUL, 2023',268,58,(255,221,30))): f=F.font_variant(size=max(8,int(s*(.7+.3*p)))); d.text((540,y),tx,font=f,anchor='mm',fill=c,stroke_width=9,stroke_fill=(0,0,0))
    return im
if only: 
    o=Image.new('RGB',(360*len(only),640)); [o.paste(draw(i).resize((360,640)),(360*k,0)) for k,i in enumerate(only)]; o.save(out); sys.exit()
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-i','mix2.wav','-af','volume=3.1dB,alimiter=limit=0.82:attack=2:release=60:level=false,aresample=48000','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',out],stdin=subprocess.PIPE)
for i in range(n): ff.stdin.write(np.asarray(draw(i)).tobytes())
ff.stdin.close(); ff.wait()
