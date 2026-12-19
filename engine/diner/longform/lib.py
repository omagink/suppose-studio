import math, sys, os, json, subprocess, wave, random
sys.path.insert(0, "/home/claude/suppose-studio/engine/diner")
import full as F
from full import (skia, OUT, col, clamp, lerp, prog, eo_cubic, eo_back, eio, fill, stroke, fs, rr, circ, oval, poly, draw_text, sparkle, character, ANTON)
W, H, FPS = 1920, 1080, 30
SAND = '#f4a261'; SAND2 = '#e9c46a'; SAND3 = '#e76f51'; SKY1 = '#ffd6a5'; SKY2 = '#f4a261'
GREEN = '#2a9d8f'; RED = '#e63946'; BLACK = '#2b2d42'; GOLD = '#FFD23F'; PURP = '#9b5de5'; SPICE = '#ff8c42'; BLUE = '#4cc9f0'

# ------------------------------------------------------------------ primitives
def bgfill(cv, a, b):
    p = skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [col(a), col(b)])); cv.drawRect(skia.Rect.MakeWH(W, H), p)

def desert(cv, T, night=False, sun=True):
    bgfill(cv, '#1d2142' if night else SKY1, '#3d3a6b' if night else SKY2)
    if night:
        random.seed(1)
        for _ in range(70): cv.drawCircle(random.random() * W, random.random() * 600, random.random() * 3 + 1.5, fill('#ffffff', 190))
        fs(cv, circ(1550, 200, 70), '#f1faee', 7)
    elif sun: fs(cv, circ(1500, 260, 110), '#fff3b0', 8)
    for k, (y0, c, amp, ph) in enumerate(((640, SAND2 if not night else '#6d597a', 60, 0), (760, SAND if not night else '#5a4a6a', 70, 1.7), (900, SAND3 if not night else '#463b56', 50, 3.1))):
        p = skia.Path(); p.moveTo(-10, H + 10); p.lineTo(-10, y0)
        for x in range(0, W + 61, 60): p.lineTo(x, y0 - amp * math.sin(x / 260 + ph + T * .03) - amp * .4 * math.sin(x / 90 + ph))
        p.lineTo(W + 10, H + 10); p.close(); fs(cv, p, c, 7)

def worm(cv, x, y, s, T, up=1.0, ang=0.0):
    cv.save(); cv.translate(x, y); cv.rotate(ang); cv.scale(s, s)
    n = 9
    for i in reversed(range(n)):
        yy = -i * 70 * up; xx = math.sin(T * 2 + i * .6) * 14 * i / n
        fs(cv, oval(xx, yy + 600 * (1 - up), 150 - i * 4, 70), '#c9a27e' if i % 2 else '#b08968', 8)
    top = -(n - 1) * 70 * up + 600 * (1 - up)
    fs(cv, circ(0, top - 60, 150), '#b08968', 9)
    fs(cv, circ(0, top - 60, 110), '#3a1f1a', 7)
    for k in range(16):
        a = k / 16 * 6.283 + T * .5
        fs(cv, poly([(math.cos(a) * 108, top - 60 + math.sin(a) * 108), (math.cos(a + .12) * 108, top - 60 + math.sin(a + .12) * 108), (math.cos(a + .06) * 70, top - 60 + math.sin(a + .06) * 70)]), '#fff6e0', 4)
    cv.restore()

def card(cv, T, t_in, text, x, y, c=GOLD, tc='#1b1b1f', size=84, rot=-2):
    k = eo_back(prog(T, t_in, t_in + .3))
    if k <= 0: return
    w = F.text_w(text, size) + 80
    cv.save(); cv.translate(x, y); cv.scale(k, k); cv.rotate(rot)
    fs(cv, rr(-w / 2, -size * .92, w / 2, size * .42, 20), c, 8); draw_text(cv, text, 0, size * .2, size, tc); cv.restore()

def stamp(cv, T, t_in, text, x, y, c=RED, size=120, rot=-10):
    k = prog(T, t_in, t_in + .18)
    if k <= 0: return
    sc = lerp(1.8, 1.0, eo_cubic(k)); w = F.text_w(text, size) + 70
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(sc, sc)
    cv.drawPath(rr(-w / 2, -size * .95, w / 2, size * .38, 16), stroke(c, 12, int(255 * k)))
    draw_text(cv, text, 0, size * .15, size, c, a=int(255 * k)); cv.restore()

def piece(cv, x, y, c, label, kind='pawn', s=1.0, a=255, fallen=0.0, glow=0.0):
    if a < 255: cv.saveLayerAlpha(None, int(a))
    cv.save(); cv.translate(x, y); cv.rotate(fallen * 80); cv.scale(s, s)
    if glow > 0: cv.drawPath(circ(0, -120, 150 + 10 * glow), fill('#fff3b0', int(150 * glow)))
    fs(cv, rr(-70, -30, 70, 0, 12), c)
    fs(cv, poly([(-50, -30), (50, -30), (28, -150), (-28, -150)]), c)
    if kind == 'pawn': fs(cv, circ(0, -180, 46), c)
    elif kind == 'queen':
        fs(cv, circ(0, -185, 48), c); fs(cv, poly([(-44, -215), (-30, -265), (-12, -228), (0, -275), (12, -228), (30, -265), (44, -215)]), GOLD, 6)
    elif kind == 'king':
        fs(cv, circ(0, -185, 50), c); fs(cv, rr(-12, -290, 12, -225, 4), GOLD, 6); fs(cv, rr(-34, -272, 34, -250, 4), GOLD, 6)
    elif kind == 'hood':
        fs(cv, poly([(-60, -150), (0, -270), (60, -150)]), c)
    cv.restore()
    if label and not fallen: draw_text(cv, label, x, y + 60 * s, 46 * max(s, .8), '#ffffff', outline=OUT, ow=10)
    if a < 255: cv.restore()

def board(cv, T):
    bgfill(cv, '#3d405b', '#24263a')
    for r_ in range(5):
        for q in range(9):
            if (r_ + q) % 2: continue
            cv.drawRect(skia.Rect.MakeXYWH(150 + q * 180, 560 + r_ * 100 - 40, 180, 100), fill('#ffffff', 22))
    fs(cv, rr(140, 510, 1780, 1030, 20), '#000000', 0) if False else None

def planet(cv, x, y, r, kind, T=0.0, label=None, fire=0.0):
    c = {'desert': SAND, 'ocean': BLUE, 'dark': '#3a3a4a', 'gold': '#e9c46a', 'green': '#7ae582'}[kind]
    fs(cv, circ(x, y, r), c, 8)
    if kind == 'desert':
        for k in range(4): cv.drawPath(oval(x - r * .3 + k * r * .2, y - r * .3 + k * r * .18, r * .35, r * .08), fill(SAND3, 170))
    elif kind == 'ocean':
        fs(cv, oval(x - r * .3, y - r * .2, r * .3, r * .18), '#7ae582', 5); fs(cv, oval(x + r * .35, y + r * .3, r * .22, r * .14), '#7ae582', 5)
    elif kind == 'dark':
        for k in range(5): cv.drawPath(circ(x - r * .4 + k * r * .2, y + r * .1 * math.sin(k), r * .06), fill('#ff6b6b'))
    q = skia.Path(); q.addArc(skia.Rect.MakeLTRB(x - r * .78, y - r * .78, x + r * .78, y + r * .78), 200, 50); cv.drawPath(q, stroke('#ffffff', r * .07, 170))
    if fire > 0:
        for k in range(6):
            a = k * 1.05 + .4; fx, fy = x + math.cos(a) * r * .55, y + math.sin(a) * r * .55; h = r * .35 * fire * (1 + .2 * math.sin(T * 9 + k))
            fs(cv, poly([(fx - h * .4, fy + h * .2), (fx, fy - h), (fx + h * .4, fy + h * .2)]), '#ff6b35', 5)
            fs(cv, poly([(fx - h * .2, fy + h * .15), (fx, fy - h * .5), (fx + h * .2, fy + h * .15)]), GOLD, 0)
    if label: draw_text(cv, label, x, y + r + 62, 48, '#ffffff', outline=OUT, ow=10)

def space(cv, T):
    bgfill(cv, '#262a52', '#10122a'); random.seed(2)
    for _ in range(120): cv.drawCircle(random.random() * W, random.random() * H, random.random() * 3 + 1.5, fill('#ffffff', 160))
    for k in range(14):
        sparkle(cv, (k * 397) % W, (k * 211) % H, 9 + 3 * math.sin(T * 3 + k))

def spice_dust(cv, T, cx, cy, n=60, spread=500):
    rnd = random.Random(7)
    for i in range(n):
        a = rnd.random() * 6.3; d = (rnd.random() * spread + T * 40) % spread
        x = cx + math.cos(a) * d; y = cy + math.sin(a) * d * .6 - (T * 30 + i * 7) % 200
        cv.drawPath(circ(x, y, 6 + 4 * rnd.random()), fill(SPICE, 210))
        if i % 6 == 0: sparkle(cv, x, y, 14, '#ffd166')

def crowd(cv, T, x0, x1, y, n=14, s=1.0, bow=0.0):
    for i in range(n):
        x = x0 + (x1 - x0) * i / max(n - 1, 1); yy = y + math.sin(i * 1.7) * 14
        cv.save(); cv.translate(x, yy); cv.scale(s, s); cv.rotate(bow * 25 * (1 if i % 2 else .8))
        fs(cv, poly([(-34, 0), (34, 0), (14, -110), (-14, -110)]), '#6d597a' if i % 3 else '#7d6b5a', 6)
        fs(cv, circ(0, -130, 30), '#8d5a3b' if i % 2 else '#c68642', 6)
        fs(cv, poly([(-34, -130), (0, -175), (34, -130), (24, -110), (-24, -110)]), '#6d597a' if i % 3 else '#7d6b5a', 6)
        for sx in (-1, 1): cv.drawPath(circ(sx * 11, -132, 6), fill('#4cc9f0'))
        cv.restore()

def narrator(cv, T, x, y, s, st=None):
    st = dict(dict(larm=10, rarm=-10, look=(0, 0), brow=0, mouth='smile', blink=0, eye_r=1.0, pupil=1.0, sweat=0, tilt=0), **(st or {}))
    for bt in (1.3, 4.1, 7.7):
        ph = (T % 9.0)
        if bt <= ph < bt + .14: st['blink'] = 1 - abs((ph - bt) / .07 - 1)
    cv.save(); cv.translate(x, y); cv.scale(s, s); character(cv, T, st); cv.restore()

def icon_ship(cv, x, y, s):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    fs(cv, oval(0, 0, 150, 52), '#e9ecef'); fs(cv, oval(30, -10, 40, 22), BLUE, 6); fs(cv, poly([(-150, 0), (-210, -50), (-200, 40)]), RED, 6); cv.restore()
def icon_heart(cv, x, y, s, c=RED):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    p = skia.Path(); p.moveTo(0, 60); p.cubicTo(-120, -20, -60, -110, 0, -50); p.cubicTo(60, -110, 120, -20, 0, 60); p.close(); fs(cv, p, c); cv.restore()
def icon_eye(cv, x, y, s, T=0.0):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    p = skia.Path(); p.moveTo(-140, 0); p.quadTo(0, -110, 140, 0); p.quadTo(0, 110, -140, 0); p.close(); fs(cv, p, '#ffffff')
    fs(cv, circ(0, 0, 50), BLUE, 6); cv.drawPath(circ(0, 0, 22), fill('#1b1b1f')); cv.drawPath(circ(-12, -14, 9), fill('#ffffff')); cv.restore()
def icon_vial(cv, x, y, s):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    fs(cv, rr(-30, -170, 30, -120, 8), '#adb5bd'); fs(cv, poly([(-30, -120), (30, -120), (80, 60), (-80, 60)]), BLUE)
    cv.drawPath(poly([(-55, -10), (55, -10), (75, 50), (-75, 50)]), fill('#7b2cbf', 200))
    fs(cv, circ(0, 10, 26), '#ffffff', 5); cv.drawPath(circ(-9, 6, 6), fill('#1b1b1f')); cv.drawPath(circ(9, 6, 6), fill('#1b1b1f')); cv.restore()
def icon_book(cv, x, y, s, title):
    cv.save(); cv.translate(x, y); cv.scale(s, s); fs(cv, rr(-170, -230, 170, 230, 14), '#3d405b'); fs(cv, rr(-150, -210, 150, 210, 8), '#e9c46a', 6)
    draw_text(cv, 'DUNE', 0, -40, 96, '#3d405b'); draw_text(cv, title, 0, 60, 70, '#3d405b'); cv.restore()
def crown(cv, x, y, s):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    fs(cv, poly([(-120, 60), (-120, -40), (-60, 10), (0, -80), (60, 10), (120, -40), (120, 60)]), GOLD)
    for k in (-60, 0, 60): fs(cv, circ(k, 30, 16), RED, 5)
    cv.restore()
def gift(cv, x, y, s, open_=0.0):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    fs(cv, rr(-130, -110, 130, 110, 10), GREEN); fs(cv, rr(-22, -110, 22, 110, 0), GOLD, 6)
    cv.save(); cv.translate(-140, -110); cv.rotate(-open_ * 55); fs(cv, rr(0, -50, 280, 0, 8), '#21867a'); fs(cv, rr(118, -50, 162, 0, 0), GOLD, 6); cv.restore()
    if open_ > .3:
        fs(cv, circ(0, -60 - 120 * open_, 60), '#1b1b1f'); cv.drawLine(30, -110 - 120 * open_, 60, -150 - 120 * open_, stroke('#adb5bd', 10))
        sparkle(cv, 66, -160 - 120 * open_, 22, '#ffb703')
    cv.restore()

def tree_card(cv, T, x, y, name, sub, c, t_in):
    k = eo_back(prog(T, t_in, t_in + .3))
    if k <= 0: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    fs(cv, rr(-230, -80, 230, 80, 22), c); draw_text(cv, name, 0, 10, 62, '#ffffff', outline=OUT, ow=8); draw_text(cv, sub, 0, 62, 34, '#1b1b1f')
    cv.restore()

def galaxy(cv, T, u, fire=0.0, arrows=0.0):
    space(cv, T)
    P = [(960, 560, 110, 'desert', 'ARRAKIS'), (420, 300, 70, 'ocean', None), (1500, 300, 75, 'green', None), (380, 820, 65, 'gold', None), (1540, 830, 70, 'dark', None), (720, 180, 45, 'green', None), (1220, 930, 50, 'ocean', None)]
    for i, (x, y, r, kd, lab) in enumerate(P):
        f = fire * clamp((u - i * .25) / .5) if i else 0
        if arrows > 0 and i:
            k = clamp((arrows - i * .12) / .5)
            if k > 0:
                ex, ey = 960 + (x - 960) * k * .78, 560 + (y - 560) * k * .78
                cv.drawLine(960, 560, ex, ey, stroke(OUT, 22)); cv.drawLine(960, 560, ex, ey, stroke(RED, 12))
        planet(cv, x, y, r, kd, T, lab, fire=f)

def chain(cv, T, u, d):
    items = [('A DEADLY GIFT', GREEN), ('THE DESERT', SAND), ('A PROPHET', PURP), ('AN EMPEROR', GOLD), ('A HOLY WAR', RED)]
    step = max(.6, (d - .8) / 5)
    for i, (n, c) in enumerate(items):
        x = 250 + i * 355; y = 520; a = clamp((u - i * step) / .3); k = eo_back(clamp((u - i * step) / .4))
        if a <= 0: continue
        if i: cv.drawLine(x - 355 + 140, y, x - 140, y, stroke('#ffffff', 10, int(200 * a)))
        cv.save(); cv.translate(x, y); cv.scale(k, k); fs(cv, circ(0, 0, 135), c, 9); cv.restore()
        draw_text(cv, n, x, y + 210, 50, '#ffffff', outline=OUT, ow=10)
        if i == 0: gift(cv, x, y + 30, .5)
        elif i == 1: worm(cv, x, y + 105, .2, T)
        elif i == 2: icon_eye(cv, x, y, .65)
        elif i == 3: crown(cv, x, y + 10, .8)
        else: planet(cv, x, y, 70, 'desert', T, fire=1)

# ------------------------------------------------------------------ shots

