from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys
F='/usr/share/fonts/opentype/inter/Inter-Black.otf'
def thumb(img, ring, lines, out, accent_idx):
    W,H=1280,720
    im=Image.new('RGB',(W,H),(242,236,224))
    d=ImageDraw.Draw(im)
    # badge
    R=300; cx,cy=360,370
    sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).ellipse((cx-R+14,cy-R+20,cx+R+14,cy+R+20),fill=120)
    im.paste((40,35,30),(0,0),sh.filter(ImageFilter.GaussianBlur(14)))
    d.ellipse((cx-R,cy-R,cx+R,cy+R),fill=(30,30,30))
    d.ellipse((cx-R+12,cy-R+12,cx+R-12,cy+R-12),fill=ring)
    r2=R-48
    pic=Image.open(img).convert('RGB').resize((2*r2,2*r2),Image.LANCZOS)
    m=Image.new('L',(2*r2,2*r2),0); ImageDraw.Draw(m).ellipse((0,0,2*r2,2*r2),fill=255)
    d.ellipse((cx-r2-10,cy-r2-10,cx+r2+10,cy+r2+10),fill=(30,30,30))
    im.paste(pic,(cx-r2,cy-r2),m)
    # text
    x=720; y=150
    for i,t in enumerate(lines):
        size=118
        f=ImageFont.truetype(F,size)
        while d.textlength(t,font=f)>W-x-40: size-=4; f=ImageFont.truetype(F,size)
        col=(214,40,40) if i==accent_idx else (30,35,30)
        d.text((x,y),t,font=f,fill=col)
        y+=size*1.05
    im.save(out,quality=92)
thumb('/home/claude/reflex/img/r07.png',(232,92,170),['THE SUN','MAKES YOU','SNEEZE?'],'B.jpg',2)
thumb('/home/claude/reflex/img/r16.png',(240,160,40),['YOUR','BRAIN','THINKS','YOU FELL'],'C.jpg',3)
