import sys; sys.argv=['x','none']; sys.path.insert(0,'.')
from doom2 import *
from PIL import Image
s = skia.Surface(W, H); cv = s.getCanvas()
red_bg(cv, 1.0); boom(cv, 3.0, 1450, 300, 2.6, 1.2)
doom(cv, 2.0, 560, 1200, 1.05, None, unmask=.35)
draw_text(cv, 'DOOMSDAY', 1360, 330, 210, '#ffffff', outline=OUT, ow=18)
draw_text(cv, 'ENDING', 1360, 560, 220, GOLD, outline=OUT, ow=18)
draw_text(cv, 'EXPLAINED', 1360, 770, 170, '#ffffff', outline=OUT, ow=18)
stamp(cv, 9, 0, 'SPOILERS', 1360, 960, '#ffffff', 110, -4)
Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3]).resize((1280, 720), Image.LANCZOS).save('thumb_A.jpg', quality=92)
