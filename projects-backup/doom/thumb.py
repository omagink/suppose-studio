import sys; sys.argv=['x','none']
exec(open('render.py').read().split("# ------------------------------------------------------------------ shot list")[0])
from PIL import Image
def save(s, fn):
    a = s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3]
    Image.fromarray(a).resize((1280, 720), Image.LANCZOS).save(fn, quality=92)
# A: cracked world + WATCH BEFORE DOOMSDAY
s = skia.Surface(W, H); c = s.getCanvas(); draw_bg(c, 3)
cx, cy, r = 520, 560, 330
c.drawCircle(cx, cy, r * 1.5, paint(RED, .35, blur=140))
glow(c, cx, cy, r, CYAN)
rnd = random.Random(3)
for k in range(7):
    p = skia.Path(); x, y = cx + rnd.uniform(-60, 60), cy + rnd.uniform(-60, 60); p.moveTo(x, y)
    ang = rnd.random() * 6.28
    for j in range(6):
        ang += rnd.uniform(-.6, .6); x += math.cos(ang) * 60; y += math.sin(ang) * 60; p.lineTo(x, y)
    c.drawPath(p, paint(RED, .9, stroke=16, blur=10)); c.drawPath(p, paint(0xFFFFE0C0, 1, stroke=6))
for i in range(30):
    a = rnd.random() * 6.28; d = r + rnd.uniform(20, 260)
    c.drawCircle(cx + math.cos(a) * d, cy + math.sin(a) * d, rnd.uniform(6, 22), paint([CYAN, RED, 0xFFFFE0C0][i % 3], .9))
text(c, 'WATCH', 1390, 330, 190, WHITE)
text(c, 'BEFORE', 1390, 530, 190, GOLD)
text(c, 'DOOMSDAY', 1390, 760, fit('DOOMSDAY', 230, 1000), RED)
save(s, 'thumb_A.jpg')
# B: branching tree + THE AVENGERS CAUSED IT
s = skia.Surface(W, H); c = s.getCanvas(); draw_bg(c, 5)
c.save(); c.translate(-380, 60); tree(c, 3, 4, 'explode'); c.restore()
text(c, 'THE', 1350, 300, 170, WHITE); text(c, 'AVENGERS', 1350, 500, fit('AVENGERS', 200, 1000), WHITE)
text(c, 'CAUSED IT', 1350, 740, fit('CAUSED IT', 220, 1000), RED)
save(s, 'thumb_B.jpg')
