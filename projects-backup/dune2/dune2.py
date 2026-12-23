"""Everything before Dune: Part Three - 16:9 long-form in the diner cartoon style.
Usage: python3 dune.py sheet out.jpg [line ...] | render out.mp4 f0 f1 | info"""
import math, sys, os, json, subprocess, wave, random
sys.path.insert(0, '/home/claude/suppose-studio/engine/diner')
import full as F
from full import (skia, OUT, col, clamp, lerp, prog, eo_cubic, eo_back, eio, fill, stroke, fs, rr, circ, oval, poly, draw_text, sparkle, character, ANTON)
W, H, FPS = 1920, 1080, 30
HERE = os.path.dirname(os.path.abspath(__file__))
L = json.load(open(f'{HERE}/lines.json'))
WORDS = json.load(open(f'{HERE}/words.json')) if os.path.exists(f'{HERE}/words.json') else {}
def wlen(fn):
    w = wave.open(fn); return w.getnframes() / w.getframerate()
D = [wlen(f'{HERE}/vo/{i:03d}.wav') if os.path.exists(f'{HERE}/vo/{i:03d}.wav') else max(2., len(L[i]['t'].split()) / 2.5) for i in range(len(L))]
LST = []; t = .2
for i in range(len(L)):
    if i and L[i]['ch'] != L[i - 1]['ch']: t += .4
    LST.append(t); t += D[i] + .14
DUR = t + 1.2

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

def OLD(i, T, u, d):
    TS, DD = CUR[0], CUR[1]
    if i == 0:
        desert(cv_g[0], T)
        f = eio(clamp(u / 1.2)); worm(cv_g[0], 980, 1120, .85, T, up=f)
        if u > 1.2: stamp(cv_g[0], T, TS + max(1.2, DD * .55), 'BILLIONS DEAD', 480, 420, RED, 110)
        card(cv_g[0], T, TS + .15, 'ONE BOY. ONE GALAXY.', 960, 150, GOLD, size=80)
    elif i == 1:
        galaxy(cv_g[0], T, u, fire=1.0); card(cv_g[0], T, TS + .1, 'DUNE: PART THREE', 960, 120, GOLD, size=86)
        narrator(cv_g[0], T, 1700, 1080, .5, dict(mouth='grin', rarm=-140))
    elif i == 2:
        space(cv_g[0], T); card(cv_g[0], T, TS + .1, 'THE FAR FUTURE', 960, 220, BLUE, size=100)
        cv = cv_g[0]; k = eo_back(prog(u, 1.6, 2.0))
        if k > 0:
            cv.save(); cv.translate(960, 600); cv.scale(k, k)
            fs(cv, rr(-110, -120, 110, 110, 30), '#adb5bd'); fs(cv, rr(-70, -60, -20, -10, 8), RED, 5); fs(cv, rr(20, -60, 70, -10, 8), RED, 5)
            fs(cv, rr(-60, 30, 60, 60, 8), '#495057', 5); cv.drawLine(-190, -190, 190, 190, stroke(RED, 30)); cv.drawPath(circ(0, 0, 270), stroke(RED, 30)); cv.restore()
            draw_text(cv, 'NO THINKING MACHINES', 960, 950, 64, '#ffffff', outline=OUT, ow=12)
    elif i == 3:
        board(cv_g[0], T); cv = cv_g[0]
        crown(cv, 960, 230, .9 * eo_back(prog(u, .2, .6)))
        draw_text(cv, 'THE EMPEROR', 960, 360, 60, GOLD, outline=OUT, ow=11) if u > .5 else None
        for j, (x, c, lab) in enumerate(((420, GREEN, 'ATREIDES'), (760, BLACK, 'HARKONNEN'), (1160, PURP, 'OTHER HOUSES'), (1500, '#e76f51', ''))):
            k = eo_back(prog(u, 1.4 + j * .3, 1.75 + j * .3))
            if k > 0: piece(cv, x, 830, c, lab, 'king', 1.0 * k)
    elif i == 4:
        space(cv_g[0], T); k = eo_cubic(prog(u, 0, 1.2)); planet(cv_g[0], 960, 560, 160 + 120 * k, 'desert', T)
        card(cv_g[0], T, TS + 1.3, 'ARRAKIS', 960, 150, SAND, size=100); card(cv_g[0], T, TS + DD * .65, 'AKA "DUNE"', 960, 900, GOLD, size=70, rot=2)
    elif i == 5:
        desert(cv_g[0], T); spice_dust(cv_g[0], T, 960, 760); card(cv_g[0], T, TS + 1.1, 'SPICE', 960, 220, SPICE, '#ffffff', size=130)
    elif i == 6:
        desert(cv_g[0], T, sun=False); cv = cv_g[0]; spice_dust(cv, T, 960, 900, 30, 300)
        for j, (fn, lab, x) in enumerate(((lambda: icon_ship(cv, 420, 520, 1.1), 'SPACE TRAVEL', 420), (lambda: icon_heart(cv, 960, 520, 1.6), 'LONGER LIFE', 960), (lambda: icon_eye(cv, 1500, 520, 1.2, T), 'SEE THE FUTURE', 1500))):
            tj = (.2, DD * .45, DD * .72)[j]
            if u > tj: fn(); draw_text(cv, lab, x, 740, 60, '#ffffff', outline=OUT, ow=11)
    elif i == 7:
        desert(cv_g[0], T); spice_dust(cv_g[0], T, 960, 700, 80, 400)
        card(cv_g[0], T, TS + .1, 'CONTROL THE SPICE', 960, 250, SPICE, '#ffffff', size=96)
        card(cv_g[0], T, TS + DD * .55, '= CONTROL EVERYTHING', 960, 420, GOLD, size=86, rot=2)
    elif i == 8:
        desert(cv_g[0], T); f = eio(clamp(u / 1.4)); worm(cv_g[0], 1100, 1160, 1.0, T, up=f, ang=-8)
        crowd(cv_g[0], T, 140, 420, 900, 3, .6); card(cv_g[0], T, TS + .4, 'SANDWORMS', 520, 200, SAND3, '#ffffff', size=96)
    elif i == 9:
        desert(cv_g[0], T); crowd(cv_g[0], T, 260, 1660, 860, 9, 1.1)
        card(cv_g[0], T, TS + .5, 'THE FREMEN', 960, 220, PURP, '#ffffff', size=110)
    elif i == 10:
        board(cv_g[0], T); cv = cv_g[0]; crown(cv, 380, 260, .7); draw_text(cv, 'EMPEROR', 380, 380, 48, GOLD, outline=OUT, ow=9)
        f = eio(clamp((u - .3) / 1.4)); planet(cv, lerp(380, 1180, f), lerp(470, 330, f), 70, 'desert', T)
        for j, (x, kd, lab) in enumerate(((1000, 'king', 'DUKE LETO'), (1300, 'queen', 'JESSICA'), (1600, 'pawn', 'PAUL'))):
            tj = (DD * .3, DD * .5, DD * .75)[j]; k = eo_back(prog(u, tj, tj + .35))
            if k > 0: piece(cv, x, 860, GREEN, lab, kd, k * (.85 if kd == 'pawn' else 1.0))
        card(cv, T, TS + .2, 'HOUSE ATREIDES', 1300, 150, GREEN, '#ffffff', size=76)
    elif i == 11:
        board(cv_g[0], T); cv = cv_g[0]; gift(cv, 960, 640, 1.4, eio(prog(u, DD * .45, DD * .45 + .5)))
        card(cv, T, TS + .1, 'AN HONOR?', 960, 200, GOLD, size=96); stamp(cv, T, TS + DD * .55, "IT'S A TRAP", 960, 330, RED, 110)
    elif i == 12:
        desert(cv_g[0], T, night=True); cv = cv_g[0]
        for j, x in enumerate((1250, 1420, 1590, 1760)):
            f = eio(clamp((u - .8 - j * .15) / 1.4)); piece(cv, lerp(x + 600, x - 300, f), 900, BLACK, 'HARKONNEN' if j == 1 else '', 'pawn', .9)
        for j, (x, kd) in enumerate(((300, 'king'), (480, 'queen'), (640, 'pawn'))): piece(cv, x, 900, GREEN, '', kd, .9 if kd != 'pawn' else .75)
        card(cv, T, TS + DD * .5, 'NIGHT ATTACK', 960, 200, RED, '#ffffff', size=100)
    elif i == 13:
        desert(cv_g[0], T, night=True); cv = cv_g[0]
        piece(cv, 520, 900, GREEN, 'DUKE LETO', 'king', .95, fallen=eio(prog(u, .4, 1.0)))
        f = eio(clamp((u - DD * .5) / 1.6))
        piece(cv, lerp(800, 1500, f), 900 - 80 * f, GREEN, '', 'queen', .8 - .25 * f); piece(cv, lerp(950, 1650, f), 900 - 80 * f, GREEN, '', 'pawn', .65 - .2 * f)
        card(cv, T, TS + DD * .55, 'INTO THE DESERT', 1280, 220, SAND, size=86)
    elif i == 14:
        desert(cv_g[0], T); cv = cv_g[0]; crowd(cv, T, 900, 1700, 880, 6, 1.0)
        piece(cv, 560, 880, GREEN, 'JESSICA', 'queen', .9); piece(cv, 740, 880, GREEN, 'PAUL', 'pawn', .78)
        card(cv, T, TS + DD * .55, 'END OF PART ONE', 960, 200, GOLD, size=96)
    elif i == 15:
        board(cv_g[0], T); piece(cv_g[0], 960, 840, GREEN, 'PAUL', 'pawn', 1.3, glow=1 + .3 * math.sin(T * 4))
        card(cv_g[0], T, TS + .3, 'NOT A NORMAL KID', 960, 200, GOLD, size=96)
    elif i == 16:
        bgfill(cv_g[0], '#3c2a4d', '#1d1430'); cv = cv_g[0]
        for j in range(7):
            a = j / 7 * 6.283 - 1.57; piece(cv, 960 + math.cos(a) * 420, 640 + math.sin(a) * 230, '#7b5ea7', '', 'hood', .8)
        fs(cv, circ(960, 620, 90), PURP, 8); sparkle(cv, 960, 620, 40, '#fff3b0')
        card(cv, T, TS + .2, 'BENE GESSERIT', 960, 150, PURP, '#ffffff', size=90)
        card(cv, T, TS + DD * .6, 'A SECRET SISTERHOOD', 960, 920, GOLD, size=66, rot=2)
    elif i == 17:
        bgfill(cv_g[0], '#3c2a4d', '#1d1430'); cv = cv_g[0]; icon_eye(cv, 960, 560, 2.0, T)
        k = eio(clamp(u / 1.2)); cv.drawLine(760, 560, 760 - 400 * k, 560, stroke(GOLD, 20)); cv.drawLine(1160, 560, 1160 + 400 * k, 560, stroke(GOLD, 20))
        if k > .3: draw_text(cv, 'PAST', 430, 520, 64, GOLD, outline=OUT, ow=11); draw_text(cv, 'FUTURE', 1490, 520, 64, GOLD, outline=OUT, ow=11)
        card(cv, T, TS + DD * .62, 'AND PAUL MIGHT BE HIM', 960, 900, GOLD, size=80)
    elif i == 18:
        bgfill(cv_g[0], '#3c2a4d', '#1d1430'); cv = cv_g[0]
        for j in range(6):
            r = 80 + j * 70 + 30 * math.sin(T * 2 + j); cv.drawPath(circ(960, 560, r), stroke([PURP, SPICE, BLUE][j % 3], 14, 200))
        spice_dust(cv, T, 960, 560, 50, 420); card(cv, T, TS + .3, 'VISIONS', 960, 160, PURP, '#ffffff', size=100)
    elif i == 19:
        galaxy(cv_g[0], T, u, fire=1.0); card(cv_g[0], T, TS + .2, 'A HOLY WAR', 960, 130, RED, '#ffffff', size=100)
    elif i == 20:
        desert(cv_g[0], T); cv = cv_g[0]
        f = eio(clamp((u - DD * .6) / 1.2)); worm(cv, 1350, 1180, .75, T, up=.6 + .4 * f)
        piece(cv, 520, 880, GREEN, 'PAUL', 'pawn', .85); piece(cv, 720, 880, PURP, 'CHANI', 'pawn', .85)
        if u > DD * .35: icon_heart(cv, 620, 560, .8 + .08 * math.sin(T * 6))
        card(cv, T, TS + DD * .65, 'RIDES A SANDWORM', 1350, 180, SAND, size=78)
    elif i == 21:
        desert(cv_g[0], T); cv = cv_g[0]; crowd(cv, T, 200, 1100, 880, 7, 1.0, bow=.6)
        piece(cv, 1500, 880, PURP, 'CHANI', 'pawn', 1.0); card(cv, T, TS + .3, 'THE MESSIAH?', 650, 220, GOLD, size=90)
        stamp(cv, T, TS + DD * .45, 'NOT CHANI', 1500, 420, RED, 90, rot=8)
    elif i == 22:
        bgfill(cv_g[0], '#3c2a4d', '#1d1430'); cv = cv_g[0]
        if u < DD * .5: icon_vial(cv, 960, 620, 2.2); card(cv, T, TS + .2, 'WATER OF LIFE', 960, 180, BLUE, size=96)
        else: piece(cv, 960, 820, GREEN, 'PAUL', 'pawn', 1.4, glow=1.4); card(cv, T, TS + DD * .5, 'FULL POWER', 960, 180, GOLD, size=100)
    elif i in (23, 24):
        board(cv_g[0], T); cv = cv_g[0]
        tree_card(cv, T, 520, 330, 'THE BARON', 'HARKONNEN', BLACK, TS + DD * .5)
        tree_card(cv, T, 960, 620, 'JESSICA', "PAUL'S MOTHER", GREEN, TS + .3)
        tree_card(cv, T, 1400, 900, 'PAUL', '', GREEN, TS + .3)
        if T > TS + DD * .6:
            cv.drawLine(620, 410, 860, 540, stroke('#ffffff', 10)); cv.drawLine(1060, 700, 1300, 820, stroke('#ffffff', 10))
            draw_text(cv, 'DAUGHTER', 820, 460, 44, GOLD, outline=OUT, ow=9)
        if i == 24: stamp(cv, T, TS + .2, 'HIS OWN BLOOD', 1380, 330, RED, 92, rot=-6)
    elif i == 25:
        board(cv_g[0], T); cv = cv_g[0]
        for j, (x, c, kd, lab, tt) in enumerate(((1100, BLACK, 'pawn', 'HARKONNENS', .3), (1350, BLACK, 'king', 'THE BARON', .45), (1620, '#e9c46a', 'king', 'EMPEROR', .72))):
            piece(cv, x, 900, c, lab, kd, .9, fallen=eio(prog(u, DD * tt, DD * tt + .5)))
        piece(cv, 450, 900, GREEN, 'PAUL', 'pawn', 1.0); crowd(cv, T, 150, 330, 930, 3, .7)
    elif i == 26:
        board(cv_g[0], T); cv = cv_g[0]; piece(cv, 760, 900, GREEN, 'PAUL', 'king', 1.0)
        crown(cv, 760, 520, .6 * eo_back(prog(u, .3, .7)))
        piece(cv, 1100, 900, '#e9c46a', 'IRULAN', 'queen', .9 * eo_back(prog(u, DD * .55, DD * .55 + .4)))
        piece(cv, 1560, 900, PURP, 'CHANI', 'pawn', .9)
        k = prog(u, DD * .6, DD * .6 + .4)
        if k > 0:
            cv.save(); cv.translate(1560, 560); icon_heart(cv, 0, 0, 1.0)
            cv.drawPath(poly([(-10, -50), (12, -10), (-8, 10), (10, 55)]), stroke('#1b1b1f', 10)); cv.restore()
    elif i == 27:
        galaxy(cv_g[0], T, u, fire=prog(u, 1.0, 2.0), arrows=u / 1.6); card(cv_g[0], T, TS + DD * .55, 'WAR', 960, 130, RED, '#ffffff', size=110)
    elif i == 28:
        desert(cv_g[0], T); cv = cv_g[0]
        piece(cv, 760, 860, PURP, 'CHANI', 'pawn', .6); worm(cv, 1300, 1160, .7, T, up=eio(clamp((u - 1.0) / 1.4)))
        card(cv, T, TS + .3, 'THE LAST SHOT', 960, 180, GOLD, size=90)
    elif i == 29:
        bgfill(cv_g[0], '#3d405b', '#24263a'); icon_book(cv_g[0], 960, 560, 1.4, 'MESSIAH'); card(cv_g[0], T, TS + .2, 'BASED ON BOOK 2', 960, 140, GOLD, size=84)
    elif i == 30:
        bgfill(cv_g[0], '#3d405b', '#24263a'); cv = cv_g[0]
        n = int(17 * eio(clamp(u / 1.3))); draw_text(cv, f'{n} YEARS', 960, 600, 260, GOLD, outline=OUT, ow=18)
        card(cv, T, TS + DD * .55, '12 IN THE BOOK', 960, 860, BLUE, size=80, rot=2)
    elif i == 31:
        galaxy(cv_g[0], T, u, fire=1.0); crown(cv_g[0], 960, 380, .8)
        stamp(cv_g[0], T, TS + DD * .7, 'BILLIONS DEAD', 960, 900, RED, 110, rot=-4)
        card(cv_g[0], T, TS + .2, 'EMPEROR PAUL', 960, 130, GOLD, size=90)
    elif i == 32:
        board(cv_g[0], T); cv = cv_g[0]; piece(cv, 960, 860, GREEN, 'PAUL', 'king', 1.1)
        for j, x in enumerate((420, 640, 1280, 1500)):
            piece(cv, x + 15 * math.sin(T * 3 + j), 900, '#2b2140', '', 'hood', .9)
            cv.save(); cv.translate(x + 60, 700); cv.rotate(30); fs(cv, poly([(0, -70), (14, 0), (0, 20), (-14, 0)]), '#dee2e6', 5); cv.restore()
        card(cv, T, TS + .3, 'A PLOT', 960, 180, RED, '#ffffff', size=110)
    elif i == 33:
        bgfill(cv_g[0], '#2b2140', '#14101f'); cv = cv_g[0]
        styles = [None, dict(skin='#f1c27d', hair='slick', hair_c='#22201f'), dict(skin='#a86b4a', hair='bun', hair_c='#d9d9de', glasses=True), dict(skin='#e0a98a', hair='cap', hair_c=RED)]
        idx = int(u * 2.2) % 4; st = dict(larm=10, rarm=-10, look=(0, 0), brow=0, mouth='smile', blink=0, eye_r=1.0, pupil=1.0, sweat=0, tilt=0)
        cv.save(); cv.translate(960, 1080); cv.scale(.75, .75); character(cv, T, st, dict(styles[idx] or {}, jacket='#3d405b', cuff='#2b2d42')); cv.restore()
        card(cv, T, TS + DD * .3, 'SCYTALE: FACE DANCER', 960, 140, PURP, '#ffffff', size=80)
        card(cv, T, TS + .1, 'ROBERT PATTINSON', 1560, 900, GOLD, size=60, rot=3)
    elif i == 34:
        bgfill(cv_g[0], '#3d405b', '#24263a'); icon_book(cv_g[0], 960, 600, 1.1, 'THE END?')
        card(cv_g[0], T, TS + .3, "FINISHES PAUL'S STORY", 960, 140, GOLD, size=84)
    elif i == 35:
        bgfill(cv_g[0], '#2b2140', '#14101f'); cv = cv_g[0]
        fs(cv, rr(1060, 300, 1460, 960, 30), '#a8dadc', 10); piece(cv, 700, 860, GREEN, 'PAUL', 'king', 1.2); piece(cv, 1260, 880, RED, '', 'king', 1.1)
        card(cv, T, TS + DD * .45, 'HIS BIGGEST THREAT?', 960, 160, RED, '#ffffff', size=84)
    elif i in (36, 37, 38):
        bgfill(cv_g[0], '#3d405b', '#24263a'); chain(cv_g[0], T, (T - TS) if i == 37 else (99 if i == 38 else -1), DD + .3)
        card(cv_g[0], T, TS + .1, 'DUNE IN ONE BREATH', 960, 140, GOLD, size=84)
        if i == 38: stamp(cv_g[0], T, TS + DD * .45, 'HE STARTED IT', 960, 920, RED, 90, rot=-3)
    elif i == 39:
        bgfill(cv_g[0], '#3d405b', '#24263a'); cv = cv_g[0]; card(cv, T, TS + .1, 'WATCH THESE 2', 960, 150, GOLD, size=96)
        for j, n in enumerate(('DUNE: PART ONE', 'DUNE: PART TWO')):
            k = eo_back(prog(u, .7 + j * .8, 1.0 + j * .8))
            if k > 0:
                cv.save(); cv.translate(960, 420 + j * 230); cv.scale(k, k); fs(cv, rr(-520, -90, 520, 90, 26), SAND, 9)
                fs(cv, circ(-430, 0, 56), '#ffffff', 7); draw_text(cv, str(j + 1), -430, 30, 80, '#1b1b1f'); draw_text(cv, n, 60, 34, 96, '#1b1b1f'); cv.restore()
    elif i == 40:
        desert(cv_g[0], T); cv = cv_g[0]; narrator(cv, T, 960, 1080, .55, dict(mouth='grin', larm=130, rarm=-130))
        for j, (x, n, c) in enumerate(((420, 'HERO', GREEN), (1500, 'VILLAIN', RED))):
            k = eo_back(prog(u, DD * (.45 + j * .25), DD * (.45 + j * .25) + .35))
            if k > 0:
                cv.save(); cv.translate(x, 420); cv.scale(k, k); fs(cv, rr(-260, -90, 260, 90, 26), c, 9)
                fs(cv, circ(-180, 0, 52), '#ffffff', 7); draw_text(cv, str(j + 1), -180, 30, 76, '#1b1b1f'); draw_text(cv, n, 50, 34, 96, '#ffffff', outline=OUT, ow=10); cv.restore()
        card(cv, T, TS + .1, 'COMMENT 1 OR 2', 960, 150, GOLD, size=80)

def NEW(name, T, u, d):
    TS, DD = CUR[0], CUR[1]; cv = cv_g[0]
    if name == 'go':
        desert(cv, T); narrator(cv, T, 960, 1080, .55, dict(mouth='grin', larm=130, rarm=-130)); card(cv, T, TS + .1, 'THE WHOLE STORY', 960, 180, GOLD, size=96)
    elif name == 'scifi':
        space(cv, T); narrator(cv, T, 1500, 1080, .5, dict(mouth='flat', larm=60, rarm=-60, brow=.5)); card(cv, T, TS + .2, 'FORGET SCI-FI', 760, 300, BLUE, size=110)
    elif name == 'mind':
        bgfill(cv, '#3c2a4d', '#1d1430'); narrator(cv, T, 960, 1080, .55, dict(mouth='o', eye_r=1.2, pupil=.7))
        for k in range(8): a = k / 8 * 6.283 + T; sparkle(cv, 960 + math.cos(a) * 260, 470 + math.sin(a) * 120, 24, GOLD)
        card(cv, T, TS + .3, 'TRAINED MINDS', 960, 160, PURP, '#ffffff', size=96)
    elif name == 'sand':
        desert(cv, T); narrator(cv, T, 1450, 1080, .5, dict(mouth='flat', brow=.6, larm=40, rarm=-120)); card(cv, T, TS + .3, 'A PILE OF SAND?', 760, 260, SAND, size=100)
    elif name == 'heat':
        desert(cv, T, sun=False); r = 220 + 20 * math.sin(T * 4); cv.drawPath(circ(1450, 260, r * 1.5), fill('#ff9f1c', 90)); fs(cv, circ(1450, 260, r), '#ffd166', 9)
        fs(cv, rr(380, 300, 460, 760, 40), '#ffffff', 8); fs(cv, rr(398, 320 + 300 * (1 - prog(u, 0, 1.5)), 442, 740, 22), RED, 0); fs(cv, circ(420, 790, 70), RED, 8)
        card(cv, T, TS + .3, 'DEADLY HEAT', 820, 200, RED, '#ffffff', size=100)
        if u > DD * .55: card(cv, T, TS + DD * .55, 'ALMOST NO WATER', 820, 360, BLUE, size=80, rot=2)
    elif name == 'suit':
        desert(cv, T); p = skia.Path(); p.moveTo(960, 330); p.cubicTo(1060, 470, 1080, 560, 960, 640); p.cubicTo(840, 560, 860, 470, 960, 330); p.close(); fs(cv, p, BLUE)
        for k in range(3):
            a = T * 2 + k * 2.09; cv.drawPath(circ(960 + math.cos(a) * 260, 520 + math.sin(a) * 160, 26), fill('#ffffff'))
        cv.drawPath(circ(960, 520, 260), stroke('#ffffff', 10, 140)); card(cv, T, TS + .2, 'STILLSUITS', 960, 160, BLUE, size=100)
        card(cv, T, TS + DD * .5, 'SWEAT + PEE = WATER', 960, 900, GOLD, size=70, rot=2)
    elif name == 'water':
        desert(cv, T); crowd(cv, T, 200, 900, 880, 6, 1.0); p = skia.Path(); p.moveTo(1400, 300); p.cubicTo(1540, 480, 1560, 600, 1400, 700); p.cubicTo(1240, 600, 1260, 480, 1400, 300); p.close(); fs(cv, p, BLUE)
        card(cv, T, TS + .3, 'WATER = EVERYTHING', 1150, 180, BLUE, size=90)
    elif name == 'mistake':
        desert(cv, T); crowd(cv, T, 260, 1660, 860, 9, 1.1); stamp(cv, T, TS + DD * .55, 'HUGE MISTAKE', 960, 330, RED, 110)
    elif name in ('part1', 'part2', 'part3'):
        bgfill(cv, '#3d405b', '#24263a'); k = eo_back(prog(u, 0, .4)); cv.save(); cv.translate(960, 560); cv.scale(k, k)
        draw_text(cv, {'part1': 'PART ONE', 'part2': 'PART TWO', 'part3': 'PART THREE'}[name], 0, 0, 220, GOLD, outline=OUT, ow=18); cv.restore()
        worm(cv, 1700, 1250, .45, T, up=.8)
    elif name == 'honor':
        board(cv, T); planet(cv, 960, 560, 200, 'desert', T); card(cv, T, TS + .2, 'THE RICHEST PLANET', 960, 180, GOLD, size=90)
        if u > DD * .6: stamp(cv, T, TS + DD * .6, 'SOMETHING IS OFF', 1450, 420, RED, 80, rot=-6)
    elif name == 'hark':
        desert(cv, T, night=True)
        for j, x in enumerate((1000, 1200, 1400)): piece(cv, x, 880, BLACK, '', 'pawn', .85)
        piece(cv, 1650, 880, BLACK, 'THE BARON', 'king', 1.05); card(cv, T, TS + .2, 'HOUSE HARKONNEN', 760, 220, BLACK, '#ffffff', size=90)
    elif name == 'scared':
        board(cv, T); cv.save(); cv.translate(560 + 6 * math.sin(T * 30), 400); crown(cv, 0, 0, .9); cv.restore(); draw_text(cv, 'THE EMPEROR', 560, 540, 56, GOLD, outline=OUT, ow=10)
        piece(cv, 1300, 880, GREEN, 'DUKE LETO', 'king', 1.1, glow=1); card(cv, T, TS + .3, 'SECRETLY SCARED', 960, 160, RED, '#ffffff', size=90)
    elif name == 'breed':
        bgfill(cv, '#3c2a4d', '#1d1430')
        for j, (a, b) in enumerate(((300, 700), (700, 1100), (1100, 1500))):
            k = prog(u, j * .5, j * .5 + .5)
            if k > 0: cv.drawLine(a, 500, b, 500, stroke(GOLD, 10, int(255 * k)))
        for j, x in enumerate((300, 700, 1100, 1500)): piece(cv, x, 640, [GREEN, PURP, BLACK, '#e9c46a'][j], '', 'pawn', .8)
        card(cv, T, TS + .4, 'A BREEDING PLAN', 960, 200, PURP, '#ffffff', size=96)
    elif name == 'jess':
        bgfill(cv, '#3c2a4d', '#1d1430'); icon_vial(cv, 620, 640, 1.6); piece(cv, 1300, 880, GREEN, 'JESSICA', 'queen', 1.1, glow=.8)
        card(cv, T, TS + DD * .5, 'REVEREND MOTHER', 960, 180, PURP, '#ffffff', size=86)
    elif name == 'alia':
        bgfill(cv, '#3c2a4d', '#1d1430'); piece(cv, 900, 880, GREEN, 'JESSICA', 'queen', 1.1); sparkle(cv, 900, 620, 40, GOLD); card(cv, T, TS + .3, 'BABY SISTER: ALIA', 960, 180, GOLD, size=86)
    elif name == 'messiah':
        desert(cv, T); crowd(cv, T, 150, 760, 900, 5, 1.0, bow=.8); crowd(cv, T, 1160, 1770, 900, 5, 1.0, bow=.8)
        piece(cv, 960, 860, GREEN, 'PAUL', 'pawn', 1.2, glow=1 + .3 * math.sin(T * 5)); card(cv, T, TS + .3, 'THE MESSIAH', 960, 180, GOLD, size=100)
    elif name == 'storm':
        desert(cv, T, sun=False); bgfill(cv, '#c08552', '#8c5a3c') if False else None
        cv.drawRect(skia.Rect.MakeWH(W, H), fill('#b5835a', 120))
        for k in range(40):
            y = (k * 53 + T * 400) % H; x = (k * 197 + T * 900) % (W + 400) - 200; cv.drawLine(x, y, x + 160, y + 20, stroke('#fff1d6', 6, 150))
        worm(cv, 600, 1150, .55, T); worm(cv, 1300, 1180, .6, T + 1); crowd(cv, T, 820, 1120, 900, 3, .9)
        card(cv, T, TS + .3, 'ATTACK IN A SANDSTORM', 960, 180, SAND3, '#ffffff', size=86)
    elif name == 'trapped':
        board(cv, T); piece(cv, 960, 860, GREEN, 'PAUL', 'king', 1.1)
        for k in range(7): x = 760 + k * 66; cv.drawLine(x, 380, x, 900, stroke('#adb5bd', 14)); cv.drawLine(x, 380, x, 900, stroke(OUT, 4))
        card(cv, T, TS + DD * .5, 'TRAPPED BY POWER', 960, 180, RED, '#ffffff', size=90)
MAP = {0: ('o', 0), 1: ('o', 1), 2: ('n', 'go'), 3: ('n', 'scifi'), 4: ('o', 2), 6: ('n', 'mind'), 7: ('o', 3), 9: ('o', 4), 10: ('n', 'sand'),
       11: ('o', 5), 12: ('o', 6), 14: ('o', 7), 15: ('n', 'heat'), 17: ('n', 'suit'), 18: ('o', 8), 19: ('o', 9), 20: ('n', 'water'),
       21: ('n', 'mistake'), 22: ('n', 'part1'), 23: ('o', 10), 25: ('n', 'honor'), 26: ('n', 'hark'), 28: ('n', 'scared'), 30: ('o', 12),
       31: ('o', 13), 33: ('o', 14), 35: ('o', 15), 36: ('o', 16), 38: ('n', 'breed'), 39: ('o', 17), 41: ('o', 18), 42: ('o', 19),
       45: ('o', 20), 47: ('o', 21), 50: ('n', 'jess'), 51: ('n', 'alia'), 52: ('o', 22), 54: ('o', 23), 55: ('o', 24),
       56: ('n', 'messiah'), 58: ('n', 'storm'), 59: ('o', 25), 61: ('o', 26), 64: ('o', 27), 66: ('o', 28), 67: ('n', 'part3'),
       68: ('o', 29), 69: ('o', 30), 70: ('o', 31), 72: ('n', 'trapped'), 73: ('o', 32), 75: ('o', 33), 76: ('o', 34), 77: ('o', 35),
       78: ('o', 36), 79: ('o', 37), 81: ('o', 38), 82: ('o', 39), 84: ('o', 40)}
KEYS = sorted(MAP)
CUR = [0., 1.]
def S(i, T, u, d):
    k = max(x for x in KEYS if x <= i); kind, v = MAP[k]
    CUR[0] = LST[k]; CUR[1] = sum(D[j] for j in range(k, (KEYS[KEYS.index(k) + 1] if KEYS.index(k) + 1 < len(KEYS) else len(L))))
    uu = T - (LST[k] - .15 if k else 0)
    if kind == 'o': OLD(v, T, uu, CUR[1])
    else: NEW(v, T, uu, CUR[1])
cv_g = [None]

def captions(cv, T):
    i = max([j for j in range(len(L)) if LST[j] <= T] or [0])
    if T > LST[i] + D[i] + .25: return
    ws = [(a + LST[i], b + LST[i], w) for a, b, w in WORDS[str(i)]] if str(i) in WORDS else \
         [(LST[i] + D[i] * q / len(L[i]['t'].split()), LST[i] + D[i] * (q + 1) / len(L[i]['t'].split()), w) for q, w in enumerate(L[i]['t'].split())]
    chunks, cur = [], []
    for w in ws:
        cur.append(w)
        if len(cur) >= 4 or w[2][-1] in '.?!,': chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    ch = None
    for k, c in enumerate(chunks):
        end = chunks[k + 1][0][0] if k + 1 < len(chunks) else c[-1][1] + .25
        if c[0][0] - .05 <= T < end: ch = c; t0 = c[0][0]; break
    if not ch: return
    size = 76; words = [w.upper() for _, _, w in ch]; sp = 20
    tw = sum(F.text_w(w, size) for w in words) + sp * (len(words) - 1)
    k = prog(T, t0, t0 + .12); sc = lerp(.8, 1.0, eo_back(k, 2.0))
    cv.save(); cv.translate(960, 1035); cv.scale(sc, sc); x = -tw / 2
    font = skia.Font(ANTON, size)
    for (a, b, _), w in zip(ch, words):
        cv.drawString(w, x, 0, font, stroke('#111111', 14)); cv.drawString(w, x, 0, font, fill(GOLD if a - .02 <= T < b + .05 else '#ffffff'))
        x += F.text_w(w, size) + sp
    cv.restore()

CHN = {'CH1': '1 / THE WORLD OF DUNE', 'CH2': '2 / THE DESERT', 'CH3': '3 / PART ONE: THE TRAP', 'CH4': '4 / WHO PAUL REALLY IS', 'CH5': '5 / PART TWO: THE RISE', 'CH6': '6 / THE FINAL BATTLE', 'CH7': '7 / PART THREE', 'CH8': '8 / BEFORE YOU GO'}
def chapter_tag(cv, T):
    i = max([j for j in range(len(L)) if LST[j] - .3 <= T] or [0]); name = CHN.get(L[i]['ch'])
    if not name: return
    first = min(j for j in range(len(L)) if L[j]['ch'] == L[i]['ch'])
    k = eio(clamp((T - LST[first] + .5) / .4)) * (1 - eio(clamp((T - LST[first] - 3.5) / .4)))
    if k <= .01: return
    w = F.text_w(name, 44) + 50
    cv.save(); cv.translate(-(1 - k) * 600, 0); fs(cv, rr(30, 28, 30 + w, 100, 18), '#1b1b1f', 6); draw_text(cv, name, 30 + w / 2, 82, 44, GOLD, ); cv.restore()

def frame(cv, T):
    cv.clear(col('#000000')); cv_g[0] = cv
    i = max([j for j in range(len(L)) if LST[j] - .15 <= T] or [0])
    u = T - (LST[i] - .15 if i else 0)
    cv.save(); S(i, T, u, D[i]); cv.restore()
    chapter_tag(cv, T); captions(cv, T)

def render(out, f0, f1):
    tmp = out.replace('.mp4', '.tmp.mp4')
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '19', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    surf = skia.Surface(W, H); cv = surf.getCanvas()
    for f in range(f0, f1):
        frame(cv, f / FPS); pr.stdin.write(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    pr.stdin.close()
    if pr.wait() == 0: os.replace(tmp, out)

def sheet(out, idx):
    from PIL import Image
    ims = []
    for i in idx:
        s = skia.Surface(W, H); frame(s.getCanvas(), LST[i] + D[i] * .8)
        ims.append(Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3]).resize((480, 270)))
    cols = 3; rows = (len(ims) + 2) // 3; sh = Image.new('RGB', (480 * cols, 270 * rows))
    for k, im in enumerate(ims): sh.paste(im, ((k % cols) * 480, (k // cols) * 270))
    sh.save(out, quality=88)

if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'sheet': sheet(sys.argv[2], [int(x) for x in sys.argv[3:]] or range(len(L)))
    elif m == 'render': render(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    elif m == 'info': print(DUR, int(DUR * FPS))
