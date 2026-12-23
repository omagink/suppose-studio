import sys; sys.argv=['x','none']; sys.path.insert(0,'.')
from herc import *
from PIL import Image
def save(s, fn):
    Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3]).resize((1280, 720), Image.LANCZOS).save(fn, quality=92)
def badge(cv, t, x, y, size, c='#d62828'):
    w = F.text_w(t, size) + 70
    fs(cv, rr(x - w / 2 + 8, y - size * .75 + 10, x + w / 2 + 8, y + size * .45 + 10, 30), '#000000', 0)
    fs(cv, rr(x - w / 2, y - size * .75, x + w / 2, y + size * .45, 30), '#ffffff', 10); draw_text(cv, t, x, y + size * .3, size, c)
T = 2.0
for name, right_label in (('A', 'GOD'), ('B', 'AGE 55')):
    s = skia.Surface(W, H); cv = s.getCanvas()
    cv.save(); cv.clipRect(skia.Rect.MakeLTRB(0, 0, 900, H)); greece(cv, T, 'night'); glow(cv, 450, 600, 500, '#7209b7', 160)
    crib(cv, 450, 900, 1.25); person(cv, T, 450, 820, .42, None, CAST['herc'], dict(mouth='grin', larm=160, rarm=-160, brow=-.4))
    for sx in (-1, 1): snake(cv, T, 450 + sx * 330, 420, .55, ang=0 if sx < 0 else 180)
    cv.restore()
    cv.save(); cv.clipRect(skia.Rect.MakeLTRB(900, 0, W, H)); olympus(cv, T); glow(cv, 1420, 420, 600, '#ffd60a', 220)
    who(cv, T, 'herc', 1420, 1900, 1.55, None, dict(mouth='grin', brow=-.5), pelt=True, crown_=(name == 'A')); cv.restore()
    cv.drawLine(900, 0, 900, H, stroke('#ffffff', 16)); cv.drawLine(900, 0, 900, H, stroke('#d62828', 6))
    p = skia.Path(); p.moveTo(820, 540); p.lineTo(990, 540); cv.drawPath(p, stroke(OUT, 44)); cv.drawPath(p, stroke('#ffd60a', 26))
    fs(cv, poly([(980, 480), (1060, 540), (980, 600)]), '#ffd60a', 10)
    badge(cv, 'AGE 0', 450, 140, 130); badge(cv, right_label, 1420, 140, 130, '#d62828' if name == 'B' else '#b8860b')
    save(s, f'thumb_{name}.jpg')
ims = [Image.open(f'thumb_{n}.jpg') for n in 'AB']; c = Image.new('RGB', (1280, 1440)); [c.paste(im, (0, i * 720)) for i, im in enumerate(ims)]; c.save('/tmp/hthumbs.jpg', quality=85)
