import sys; sys.argv=['x','none']
exec(open('dune2.py').read().split("if __name__")[0])
from PIL import Image
s = skia.Surface(W, H); cv = s.getCanvas(); cv_g[0] = cv
desert(cv, 2.0); worm(cv, 520, 1180, 1.25, 2.0); crowd(cv, 2.0, 820, 1000, 960, 2, .9)
draw_text(cv, 'DUNE', 1400, 360, 260, RED, outline=OUT, ow=18)
draw_text(cv, 'THE WHOLE', 1400, 590, 170, '#ffffff', outline=OUT, ow=18)
draw_text(cv, 'STORY', 1400, 800, 200, GOLD, outline=OUT, ow=18)
Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3]).resize((1280, 720), Image.LANCZOS).save('thumb_A.jpg', quality=92)
