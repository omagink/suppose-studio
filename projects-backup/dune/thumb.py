import sys; sys.argv=['x','none']
exec(open('dune.py').read().split("if __name__")[0])
from PIL import Image
s = skia.Surface(W, H); cv = s.getCanvas(); cv_g[0] = cv
desert(cv, 2.0); worm(cv, 560, 1180, 1.25, 2.0)
draw_text(cv, 'WATCH', 1400, 330, 200, '#ffffff', outline=OUT, ow=18)
draw_text(cv, 'BEFORE', 1400, 560, 200, GOLD, outline=OUT, ow=18)
draw_text(cv, 'DUNE 3', 1400, 800, 230, RED, outline=OUT, ow=18)
Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3]).resize((1280, 720), Image.LANCZOS).save('thumb_A.jpg', quality=92)
