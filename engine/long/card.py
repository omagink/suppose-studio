import subprocess,soundfile as sf
O=[('A','c_default.wav'),('B','c_onyx.wav'),('C','c_fenrir.wav'),('D','c_eric.wav'),('E','k_bm_george.wav')]
F='/home/claude/tri/anton.ttf'; L=[]
for n,f in O:
    d=sf.info(f).duration+.7
    subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'color=c=0x1a1440:s=1080x1080:r=30:d={d}','-i',f,'-vf',f"drawtext=fontfile={F}:text='{n}':fontsize=520:fontcolor=0xffc83c:x=(w-tw)/2:y=200,drawtext=fontfile={F}:text='DAD VOICE':fontsize=90:fontcolor=white:x=(w-tw)/2:y=820",'-af','adelay=300|300,loudnorm=I=-15:TP=-2,aresample=48000,apad','-ac','2','-t',str(d),'-c:v','libx264','-pix_fmt','yuv420p','-c:a','aac',f's_{n}.mp4'],check=True); L.append(f"file s_{n}.mp4")
open('s.txt','w').write('\n'.join(L)); subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i','s.txt','-c','copy','-movflags','+faststart','Dad voice samples.mp4'],check=True)
