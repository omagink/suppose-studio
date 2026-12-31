import json,subprocess,sys,numpy as np; from PIL import Image,ImageDraw,ImageFont
W=json.load(open('vo/nana.json'))['L'][0]; ws=W['w']; F=ImageFont.truetype('/home/claude/nana/B.ttf',92); gr=[[0,1],[2,3],[4,5],[6,7],[8,9,10],[11,12]]; red={'ate','six','million','museum'}
src=sys.argv[1]; n=106
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000','-c:v','libx264','-crf','15','-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',sys.argv[2]],stdin=subprocess.PIPE)
for i in range(n):
    im=Image.open(f'{src}/{i:04d}.png').convert('RGB').resize((1080,1920),Image.LANCZOS); t=i/24
    for j,g in enumerate(gr):
        a=ws[g[0]][0]; b=ws[gr[j+1][0]][0] if j+1<len(gr) else 9
        if a-.03<=t<b-.03:
            tx=[ws[q][1].upper().strip('.,') for q in g]; pop=1+.16*max(0,1-(t-a)/.10); f=F.font_variant(size=int(92*pop)); d=ImageDraw.Draw(im); sp=26; w=[d.textlength(x,font=f) for x in tx]; k=min(1,960/(sum(w)+sp*(len(w)-1)))
            if k<1: f=F.font_variant(size=int(92*pop*k)); w=[d.textlength(x,font=f) for x in tx]
            x=540-(sum(w)+sp*(len(w)-1))/2
            Y=1325 if t<1.72 else 1500
            for s_ in(1,0):
                xx=x
                for q,ww in zip(tx,w):
                    c=(255,74,60) if q.lower() in red else (255,221,30)
                    if s_: d.text((xx,Y+8),q,font=f,anchor='lm',fill=(0,0,0),stroke_width=15,stroke_fill=(0,0,0))
                    else: d.text((xx,Y),q,font=f,anchor='lm',fill=c,stroke_width=0)
                    xx+=ww+sp
    ff.stdin.write(np.asarray(im).tobytes())
ff.stdin.close(); ff.wait()
