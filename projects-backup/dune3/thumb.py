import sys; sys.argv=['x','none']; sys.path.insert(0,'.')
from dune3 import *
from PIL import Image
def save(s, fn):
    Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3]).resize((1280, 720), Image.LANCZOS).save(fn, quality=92)
def txt(cv, t, x, y, size, c, ow=20):
    draw_text(cv, t, x + 8, y + 10, size, '#000000', outline='#000000', ow=ow)   # drop shadow
    draw_text(cv, t, x, y, size, c, outline=OUT, ow=ow)
T = 2.0
# A: IT WASN'T PAUL  (split face Paul / Face Dancer + shocked Chani)
s = skia.Surface(W, H); cv = s.getCanvas()
grad(cv, [('#3c096c', 0), ('#10002b', 1)]); glow(cv, 1350, 520, 700, '#c77dff', 200); glow(cv, 300, 900, 500, '#f72585', 120)
cv.save(); cv.clipRect(skia.Rect.MakeLTRB(0, 0, 1350, H)); who(cv, T, 'paul', 1350, 1900, 1.75, None, dict(mouth='flat', brow=-.8)); cv.restore()
cv.save(); cv.clipRect(skia.Rect.MakeLTRB(1350, 0, W, H)); who(cv, T, 'scytale', 1350, 1900, 1.75, None, dict(mouth='grin', brow=-.9)); cv.restore()
cv.drawLine(1350, 0, 1350, H, stroke('#ffffff', 14)); cv.drawLine(1350, 0, 1350, H, stroke('#c77dff', 6))
txt(cv, "IT WASN'T", 470, 330, 190, '#ffffff'); txt(cv, 'PAUL', 470, 590, 280, '#ffd60a', 24)
save(s, 'thumb_A.jpg')
# B: HE WALKED AWAY  (scarf close-up, sunset, worm)
s = skia.Surface(W, H); cv = s.getCanvas()
sand(cv, T, 'low', sun=(1450, 160)); big_worm(cv, T, 1650, 1050, .75, rise=1.0)
glow(cv, 700, 520, 520, '#ffffff', 90)
who(cv, T, 'emperor', 700, 2000, 1.75, None, dict(mouth='flat', brow=.6), scarf=True)
txt(cv, 'HE WALKED', 1360, 250, 150, '#ffffff'); txt(cv, 'AWAY', 1360, 470, 230, '#ffd60a', 24)
save(s, 'thumb_B.jpg')
# C: DUNE 3 ENDING (blind eyes, worm mouth behind)
s = skia.Surface(W, H); cv = s.getCanvas()
sand(cv, T, 'storm'); big_worm(cv, T, 1250, 1350, 1.35, rise=1.0)
glow(cv, 620, 500, 560, '#ffd166', 140)
who(cv, T, 'emperor', 620, 2050, 1.8, None, dict(mouth='o', brow=.8), blind=True)
txt(cv, 'DUNE 3', 1420, 260, 210, '#ffffff'); txt(cv, 'ENDING', 1420, 500, 210, '#ffd60a', 24); txt(cv, 'EXPLAINED', 1420, 680, 120, '#ffffff', 16)
save(s, 'thumb_C.jpg')
ims = [Image.open(f) for f in ('thumb_A.jpg', 'thumb_B.jpg', 'thumb_C.jpg')]
c = Image.new('RGB', (1280, 2160)); [c.paste(im, (0, i * 720)) for i, im in enumerate(ims)]; c.save('/tmp/thumbs.jpg', quality=85)
