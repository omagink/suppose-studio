import sys; sys.argv=['x','none']; sys.path.insert(0,'.')
from sleep import *
from PIL import Image
s = skia.Surface(W, H); cv = s.getCanvas()
room(cv, 1.0, 25); 
cv.drawPath(circ(1640, 560, 360), fill('#7b2cbf', 90))
fs(cv, rr(1540, 330, 1740, 900, 100), '#000000', 8, '#9d4edd'); fs(cv, circ(1640, 270, 90), '#000000', 8, '#9d4edd')
for sx in (-1, 1): cv.drawPath(circ(1640 + sx * 28, 260, 12), fill('#ff006e'))
cv.save(); cv.translate(-80, 120); cv.scale(1.15, 1.15); bed(cv, 1.0, x=700, y=740, eyes='open', breathe=False, pose=dict(eye_r=1.4, brow=.9)); cv.restore()
draw_text(cv, 'WHILE YOU', 700, 210, 170, '#ffffff', outline=OUT, ow=18)
draw_text(cv, 'SLEEP...', 700, 400, 190, GOLD, outline=OUT, ow=18)
Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3]).resize((1280, 720), Image.LANCZOS).save('thumb_A.jpg', quality=92)
