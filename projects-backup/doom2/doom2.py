"""Avengers: Doomsday Ending Explained - 16:9 long-form, diner cartoon style (our own generic characters, no Marvel art)."""
import sys, os, math, random
sys.path.insert(0, '/home/claude/lf')
from frame import *
HERE = os.path.dirname(os.path.abspath(__file__))

# ------------------------------------------------------------ cast (generic cartoon people, colour-coded + labelled)
ST = dict(
    steve=dict(jacket='#3a5a9b', cuff='#2a4170', hair='slick', hair_c='#c99a3e', pants='#2b2d42'),
    peggy=dict(jacket='#c1121f', cuff='#8d0d17', hair='bun', hair_c='#6b3e26', pants='#3d405b'),
    james=dict(jacket='#ffb703', cuff='#d99a00', hair='curly', hair_c='#c99a3e'),
    reed=dict(jacket='#1d4e89', cuff='#123764', hair='slick', hair_c='#4a3426', glasses=True),
    sue=dict(jacket='#1d4e89', cuff='#123764', hair='bun', hair_c='#e9c46a'),
    thor=dict(jacket='#6c757d', cuff='#495057', hair='curly', hair_c='#e9c46a', shirt='#c1121f'),
    loki=dict(jacket='#2d6a4f', cuff='#1b4332', hair='slick', hair_c='#1b1b1f'),
    tony=dict(jacket='#9d0208', cuff='#6a040f', hair='slick', hair_c='#2b1d14', mustache='#2b1d14'),
    sam=dict(jacket='#e5e5e5', cuff='#3a5a9b', hair='cap', hair_c='#3a5a9b'),
    xman=dict(jacket='#ffd60a', cuff='#1d3557', hair='curly', hair_c='#1b1b1f', shirt='#1d3557'),
    prof=dict(jacket='#495057', cuff='#343a40', hair='fringe', hair_c='#d9d9de'),
    witch=dict(jacket='#3c096c', cuff='#240046', hair='bun', hair_c='#1b1b1f', shirt='#9d4edd'),
    hero=dict(jacket='#e63946', cuff='#9d0208', hair='curly', hair_c='#1b1b1f'),
)
DOOMC = '#3a3d4a'; WHITE = '#f8f9fa'

def P(cv, T, who, x, y, s=.55, label=None, pose=None, flip=False, a=255, lc=GOLD):
    person(cv, T, x, y, s, label, ST[who], pose, lc, flip, a)

def doom(cv, T, x, y, s=.6, label='DOOM', unmask=0.0, white=False, pose=None, a=255):
    """Generic masked villain: plain grey mask, dark (or white) robe."""
    sty = dict(jacket=WHITE if white else DOOMC, cuff='#adb5bd' if white else '#22242c', hair='slick', hair_c='#2b1d14', shirt='#adb5bd', pants='#22242c')
    po = dict(mouth='flat', brow=-.6); po.update(pose or {})
    if a < 255: cv.saveLayerAlpha(None, int(a))
    person(cv, T, x, y, s, None, sty, po)
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    # hood
    hp = skia.Path(); hp.addArc(skia.Rect.MakeLTRB(-215, -1080, 215, -620), 180, 180); hp.lineTo(215, -640); hp.lineTo(-215, -640); hp.close()
    if unmask < 1:
        cv.save(); cv.translate(0, -unmask * 500); cv.rotate(-unmask * 30)
        fs(cv, rr(-165, -1000, 165, -665, 120), '#9aa0a6', 9)
        for sx in (-1, 1): fs(cv, rr(sx * 64 - 46, -870, sx * 64 + 46, -835, 12), '#1b1b1f', 0)
        cv.drawLine(-40, -760, 40, -760, stroke('#1b1b1f', 10)); cv.restore()
    else:
        for k in range(3): cv.drawLine(-110 + k * 30, -960, -60 + k * 30, -740, stroke('#b5651d', 9, 200))   # scars
    cv.drawPath(hp, stroke('#5c4d7d' if not white else '#d4af37', 18)); cv.restore()
    draw_text(cv, label, x, y - 1120 * s, max(34, 56 * s), RED if not white else GOLD, outline=OUT, ow=10) if label else None
    if a < 255: cv.restore()

# ------------------------------------------------------------ backgrounds
def bg(cv, a, b): bgfill(cv, a, b)
def stars(cv, T, n=120, seed=2):
    random.seed(seed)
    for _ in range(n): cv.drawCircle(random.random() * W, random.random() * H, random.random() * 3 + 1.5, fill('#ffffff', 150))
def house_bg(cv, T):
    bg(cv, '#ffd6a5', '#fdffb6'); fs(cv, rr(-50, 760, W + 50, 1200, 0), '#95d5b2', 0)
    cv.drawPath(circ(1650, 200, 90), fill('#ffb703'))
    fs(cv, rr(1180, 420, 1640, 790, 8), '#f1faee'); fs(cv, poly([(1150, 430), (1410, 250), (1670, 430)]), '#bc4749')
    fs(cv, rr(1360, 600, 1460, 790, 6), '#6b3e26'); fs(cv, rr(1220, 480, 1320, 560, 6), BLUE, 6); fs(cv, rr(1500, 480, 1600, 560, 6), BLUE, 6)
    for k in range(9): fs(cv, rr(40 + k * 120, 690, 70 + k * 120, 800, 6), '#ffffff', 5)
    cv.drawLine(20, 720, 1100, 720, stroke(OUT, 10)); cv.drawLine(20, 720, 1100, 720, stroke('#ffffff', 5))
def castle_bg(cv, T):
    bg(cv, '#3c096c', '#10002b'); stars(cv, T, 60, 5)
    cv.drawPath(circ(1550, 230, 110), fill('#e0aaff', 90))
    fs(cv, poly([(-50, 1100), (300, 760), (700, 700), (1100, 760), (1500, 640), (1980, 820), (1980, 1100)]), '#240046', 0)
    fs(cv, rr(820, 360, 1100, 720, 4), '#3a3d4a', 8)
    for x in (760, 1100): fs(cv, rr(x, 300, x + 90, 720, 4), '#3a3d4a', 8); fs(cv, poly([(x - 15, 300), (x + 45, 210), (x + 105, 300)]), '#5a189a', 8)
    for k in range(3):
        on = .5 + .5 * math.sin(T * 2 + k)
        fs(cv, rr(870 + k * 70, 440, 910 + k * 70, 500, 6), '#ffd60a' if on > .3 else '#7b6d2b', 5)
    draw_text(cv, 'LATVERIA', 960, 820, 64, '#e0aaff', outline=OUT, ow=10)
def tree_bg(cv, T, branches=9, heart=True, fade=0.0):
    bg(cv, '#1b0b3b', '#05010f'); stars(cv, T, 80, 9)
    cx, cy = 960, 980
    cv.drawLine(cx, cy, cx, 520, stroke('#7b2cbf', 60)); cv.drawLine(cx, cy, cx, 520, stroke('#c77dff', 26))
    rnd = random.Random(4)
    for k in range(branches):
        a = -math.pi / 2 + (k - (branches - 1) / 2) * (2.4 / max(branches - 1, 1))
        L1 = 360 + rnd.random() * 120; ex, ey = cx + math.cos(a) * L1, 520 + math.sin(a) * L1 * .9
        p = skia.Path(); p.moveTo(cx, 560); p.quadTo(cx + math.cos(a) * L1 * .3, 470, ex, ey)
        g = .6 + .4 * math.sin(T * 2 + k)
        cv.drawPath(p, stroke('#7b2cbf', 26)); cv.drawPath(p, stroke('#e0aaff', 10, int(255 * g)))
        sparkle(cv, ex, ey, 14 + 4 * math.sin(T * 3 + k), '#e0aaff')
    if heart:
        r = 70 + 6 * math.sin(T * 4)
        cv.drawPath(circ(cx, 560, r * 2.2), fill('#e0aaff', 60)); icon_heart(cv, cx, 560, .7, '#c77dff')
def throne_bg(cv, T):
    bg(cv, '#fffcf2', '#e9d8a6')
    for x in (200, 520, 1400, 1720): fs(cv, rr(x - 50, 120, x + 50, 900, 10), '#f8f9fa', 7); fs(cv, rr(x - 70, 100, x + 70, 140, 8), '#d4af37', 6)
    fs(cv, rr(-50, 880, W + 50, 1200, 0), '#d4af37', 0); fs(cv, rr(760, 380, 1160, 900, 30), '#d4af37', 8); fs(cv, rr(810, 430, 1110, 900, 20), '#fffcf2', 6)
def arena_bg(cv, T, chant=0.0):
    bg(cv, '#f4a261', '#e76f51')
    for row in range(3):
        y = 260 + row * 120; fs(cv, rr(-20, y, W + 20, y + 120, 0), ['#6d597a', '#7d5a50', '#5c4d7d'][row], 6)
        for k in range(22):
            x = 40 + k * 88 + (row % 2) * 40; j = math.sin(T * 9 + k + row) * 14 * chant
            fs(cv, circ(x, y + 30 - abs(j), 26), '#c68642' if (k + row) % 2 else '#8d5a3b', 5)
    fs(cv, oval(960, 1000, 1200, 260), '#e9c46a', 8)
def ocean_bg(cv, T):
    bg(cv, '#48cae4', '#023e8a')
    for k in range(18):
        x = (k * 173 + T * 30) % W; y = (900 - (T * 60 + k * 97) % 900)
        cv.drawPath(circ(x, y, 8 + k % 4 * 3), stroke('#ffffff', 4, 140))
def red_bg(cv, T): bg(cv, '#9d0208', '#370617'); stars(cv, T, 40, 3)
def studio_bg(cv, T): bg(cv, '#2b2d42', '#1a1b29'); stars(cv, T, 30, 8)

def cannon(cv, x, y, ang, s=1.0, fire=0.0, c='#adb5bd'):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    fs(cv, rr(-90, -40, 90, 40, 20), '#495057'); cv.save(); cv.rotate(ang); fs(cv, rr(0, -36, 230, 36, 18), c); fs(cv, rr(200, -46, 250, 46, 10), '#6c757d')
    if fire > 0: cv.drawLine(250, 0, 250 + 1400 * fire, 0, stroke('#4cc9f0', 36, 200)); cv.drawLine(250, 0, 250 + 1400 * fire, 0, stroke('#ffffff', 12))
    cv.restore(); cv.restore()

def earth(cv, T, x, y, r, tag, kind='ocean', fire=0.0, a=255):
    if a < 255: cv.saveLayerAlpha(None, int(a))
    planet(cv, x, y, r, kind, T, None, fire)
    if tag: draw_text(cv, tag, x, y + r + 66, 52, '#ffffff', outline=OUT, ow=10)
    if a < 255: cv.restore()

def boom(cv, T, x, y, t0, s=1.0):
    k = prog(T, t0, t0 + .9)
    if k <= 0 or k >= 1: return
    for i in range(14):
        a = i / 14 * 6.283; d = (80 + 520 * eo_cubic(k)) * s
        cv.drawPath(circ(x + math.cos(a) * d, y + math.sin(a) * d * .8, (60 - 40 * k) * s), fill('#ff6b35' if i % 2 else GOLD, int(255 * (1 - k))))
    cv.drawPath(circ(x, y, (200 + 300 * k) * s), fill('#ffffff', int(230 * (1 - k))))

def ship(cv, T, x, y, s=.5, label=None):
    icon_ship(cv, x, y, s)
    for k in range(3): cv.drawPath(circ(x - 120 * s - k * 40 * s - (T * 200 % 40) * s, y, (16 - k * 4) * s * 2), fill(GOLD, 200 - k * 60))
    if label: draw_text(cv, label, x, y + 90 * s + 30, 44, GOLD, outline=OUT, ow=9)

# ------------------------------------------------------------ scenes  (cv, T, u, d, TS, b, **args)
def sc_spoiler(cv, T, u, d, TS, b):
    red_bg(cv, T); k = 1 + .04 * math.sin(T * 10)
    cv.save(); cv.translate(960, 420); cv.scale(k, k); stamp(cv, T, TS + .05, 'SPOILERS', 0, 0, '#ffffff', 220, -6); cv.restore()
    card(cv, T, TS + b[0] + 1.0, 'THE WHOLE ENDING', 960, 700, GOLD, size=90, rot=2)
    if len(b) > 1:
        narrator(cv, T, 1650, 1080, .45, dict(mouth='grin', rarm=-120, look=(-1, 0)))
        bigtext(cv, T, TS + b[1], 'STILL HERE?', 380, 300, 100, GOLD)

def sc_promise(cv, T, u, d, TS, b):
    studio_bg(cv, T)
    items = [('WHO IS UNDER THE MASK', '#9aa0a6'), ('THE SCENE THAT STARTED IT', BLUE), ("WHO'S LEFT FOR SECRET WARS", GOLD)]
    step = max(1.0, (b[1] if len(b) > 1 else d) / 3.6)
    for i, (t, c) in enumerate(items):
        k = pop(T, TS + .4 + i * step)
        if k <= 0: continue
        cv.save(); cv.translate(700, 250 + i * 220); cv.scale(k, k)
        fs(cv, rr(-560, -80, 560, 80, 30), c, 9); draw_text(cv, f'{i + 1}. {t}', 0, 26, 64, '#1b1b1f'); cv.restore()
    doom(cv, T, 1580, 1000, .62, label=None)
    if len(b) > 1: stamp(cv, T, TS + b[1] + .3, 'ALMOST EVERYONE IS GONE', 960, 900, RED, 74, -4)

def sc_collide(cv, T, u, d, TS, b, tags=('???', '???'), kinds=('green', 'gold'), hit=None, shipx=False, title=None):
    space(cv, T); hit = hit if hit is not None else d * .55
    k = eio(clamp(u / max(hit, .1)))
    if u < hit + .2:
        earth(cv, T, lerp(300, 830, k), 560, 200, tags[0], kinds[0]); earth(cv, T, lerp(1620, 1090, k), 560, 200, tags[1], kinds[1])
    boom(cv, T, 960, 560, TS + hit, 1.4); flash(cv, T, TS + hit, .5)
    if u > hit + .3: stamp(cv, T, TS + hit + .4, 'BOTH GONE', 960, 560, RED, 140)
    if shipx and u > hit + .2:
        f = clamp((u - hit - .2) / 3); ship(cv, T, lerp(1000, 2100, f), lerp(560, 200, f), .45, 'REMEMBER THIS SHIP')
    if title: card(cv, T, TS + .2, title, 960, 120, GOLD, size=78)

def sc_ship(cv, T, u, d, TS, b):
    space(cv, T); f = (u * .25) % 1.4
    ship(cv, T, lerp(-200, 2100, f / 1.4), 560 + 60 * math.sin(u * 2), .9)
    bigtext(cv, T, TS + .4, 'ONE SHIP ESCAPED', 960, 220, 110, GOLD)
    if len(b) > 1: stamp(cv, T, TS + b[1], 'REMEMBER IT', 960, 860, RED, 100)

def sc_xvs(cv, T, u, d, TS, b):
    space(cv, T)
    earth(cv, T, 560, 520, 230, 'X-MEN WORLD', 'green'); earth(cv, T, 1360, 520, 230, 'OLD SPIDER-MAN WORLD', 'ocean')
    for k in range(5):
        x = lerp(830, 1090, k / 4); cv.drawLine(x, 380, x, 660, stroke(RED, 10, int(120 + 100 * math.sin(T * 8 + k))))
    card(cv, T, TS + .2, 'ANOTHER INCURSION', 960, 110, RED, '#ffffff', size=78)

def sc_choice(cv, T, u, d, TS, b):
    space(cv, T); hit = b[2] if len(b) > 2 else d * .6
    earth(cv, T, 520, 540, 230, 'X-MEN WORLD', 'green')
    if u < hit + .2: earth(cv, T, 1400, 540, 230, 'SPIDER-MAN WORLD', 'ocean')
    cannon(cv, 760, 560, 0, 1.0, fire=clamp((u - hit + .5) / .5) if u > hit - .5 else 0)
    boom(cv, T, 1400, 540, TS + hit, 1.2); flash(cv, T, TS + hit, .4, '#ff6b35')
    bigtext(cv, T, TS + .3, 'ONLY ONE SURVIVES', 960, 130, 96, GOLD)
    if len(b) > 3: stamp(cv, T, TS + b[3], 'SPIDER-MAN DIES', 1400, 560, RED, 96)

def sc_nobody(cv, T, u, d, TS, b):
    red_bg(cv, T); narrator(cv, T, 960, 1080, .62, dict(mouth='o', brow=.8, eye_r=1.2, larm=150, rarm=-150))
    bigtext(cv, T, TS + .3, 'FIRST 10 MINUTES', 960, 160, 90, GOLD)
    stamp(cv, T, TS + (b[-1] if b else 0) + .3, 'NOBODY IS SAFE', 960, 420, '#ffffff', 120)

def sc_three(cv, T, u, d, TS, b, drift=0.0, cannons=False, fire=0.0, gone=()):
    space(cv, T)
    pos = [(480, 330, '616 / OURS', 'ocean'), (1440, 330, '10005 / X-MEN', 'green'), (960, 760, '828 / FANTASTIC FOUR', 'gold')]
    for i, (x, y, t, kd) in enumerate(pos):
        if i in gone: continue
        dd = drift * eio(clamp(u / max(d, 1)))
        xx, yy = lerp(x, 960, dd), lerp(y, 520, dd)
        k = pop(T, TS + (b[i + 1] if len(b) > i + 1 and not drift and not cannons else 0) + .1)
        if k <= 0: continue
        cv.save(); cv.translate(xx, yy); cv.scale(k, k); cv.translate(-xx, -yy); earth(cv, T, xx, yy, 140, t, kd); cv.restore()
        if cannons:
            ang = math.atan2(520 - yy, 960 - xx); f = clamp((u - fire) / .6) if fire else 0
            cv.save(); cv.translate(xx + math.cos(ang) * 150, yy + math.sin(ang) * 150); cv.rotate(math.degrees(ang)); cannon(cv, 0, 0, 0, .55, f * .32); cv.restore()
    if not drift and not cannons and len(b) > 1 and u < b[1]: bigtext(cv, T, TS + .2, 'ONLY 3 UNIVERSES LEFT', 960, 540, 110, GOLD)
    if drift:
        for k in range(3):
            a = T * 2 + k * 2.1; cv.drawPath(circ(960 + math.cos(a) * 30, 520 + math.sin(a) * 30, 14), fill(RED))
        stamp(cv, T, TS + d * .45, '3-WAY INCURSION', 960, 160, RED, 100)

def sc_ends(cv, T, u, d, TS, b):
    space(cv, T); boom(cv, T, 960, 540, TS + .2, 2.0); flash(cv, T, TS + .2, .6)
    bigtext(cv, T, TS + .6, 'EVERYTHING ENDS', 960, 560, 140, RED, '#ffffff')

def sc_plan(cv, T, u, d, TS, b):
    studio_bg(cv, T)
    fs(cv, rr(420, 140, 1500, 760, 24), '#1d3557', 10)
    for k in range(12): cv.drawLine(420, 140 + k * 52, 1500, 140 + k * 52, stroke('#457b9d', 3))
    P(cv, T, 'reed', 250, 960, .55, 'REED', dict(rarm=-120, mouth='grin', look=(1, -1)))
    pts = [(620, 330), (1300, 330), (960, 640)]
    for i, (x, y) in enumerate(pts):
        if pop(T, TS + .5 + i * .3) > 0: fs(cv, circ(x, y, 60), [BLUE, '#7ae582', GOLD][i], 7)
    f = clamp((u - (b[1] if len(b) > 1 else 1.5)) / 1.0)
    for x, y in pts:
        if f > 0: cv.drawLine(x, y, lerp(x, 960, f * .7), lerp(y, 450, f * .7), stroke('#ffffff', 10))
    if len(b) > 2:
        g = eio(clamp((u - b[2]) / 1.2))
        for i, (x, y) in enumerate(pts):
            dx, dy = x - 960, y - 450; fs(cv, circ(x + dx * g * .4, y + dy * g * .4, 60), [BLUE, '#7ae582', GOLD][i], 7)
        bigtext(cv, T, TS + b[2] + .3, 'PUSH THEM APART', 960, 880, 90, GOLD)
    else: bigtext(cv, T, TS + .3, 'GIANT CANNONS', 960, 880, 90, GOLD)

def sc_doomfriend(cv, T, u, d, TS, b, flag=False):
    castle_bg(cv, T) if not flag else studio_bg(cv, T)
    P(cv, T, 'reed', 560, 940, .55, 'REED', dict(rarm=-60, mouth='smile', look=(1, 0)))
    doom(cv, T, 1300, 940, .6, 'VICTOR VON DOOM', pose=dict(larm=40, rarm=-40))
    if not flag:
        card(cv, T, TS + (b[1] if len(b) > 1 else .4), 'OLD FRIENDS', 960, 140, GOLD, size=80)
    else:
        for i, w in enumerate(('CALM.', 'CONFIDENT.', 'FRIENDLY?')):
            bigtext(cv, T, TS + .3 + i * .7, w, 960, 160 + i * 0, 80, '#ffffff') if (u > .3 + i * .7 and u < 1 + i * .7 or i == 2) else None
        if len(b) > 1:
            k = pop(T, TS + b[1])
            if k > 0:
                cv.save(); cv.translate(960, 420); cv.scale(k, k); cv.drawLine(0, 150, 0, -200, stroke(OUT, 18)); fs(cv, poly([(0, -200), (230, -140), (0, -70)]), RED, 8); cv.restore()
                bigtext(cv, T, TS + b[1] + .3, 'RED FLAG', 960, 120, 100, RED)

def sc_power(cv, T, u, d, TS, b):
    studio_bg(cv, T)
    items = [('VIBRANIUM CORE', BLUE, 'NAMOR'), ('CEREBRO', '#7ae582', 'X-MEN'), ('NEW YORK SOURCE', GOLD, 'EARTH 828')]
    for i, (t, c, s) in enumerate(items):
        k = pop(T, TS + .4 + i * max(.6, (d - 1) / 4))
        if k <= 0: continue
        x = 400 + i * 560; cv.save(); cv.translate(x, 470); cv.scale(k, k)
        fs(cv, circ(0, 0, 150), c, 9); sparkle(cv, 0, 0, 50 + 8 * math.sin(T * 5 + i)); cv.restore()
        draw_text(cv, t, x, 700, 54, '#ffffff', outline=OUT, ow=10); draw_text(cv, s, x, 770, 40, c, outline=OUT, ow=8)
    bigtext(cv, T, TS + .2, '3 POWER SOURCES', 960, 150, 96, GOLD)

def sc_steve(cv, T, u, d, TS, b, mode='intro'):
    if mode == 'intro':
        studio_bg(cv, T); k = pop(T, TS + (b[1] if len(b) > 1 else .3))
        if k > 0:
            cv.save(); cv.translate(960, 980); cv.scale(k, k); P(cv, T, 'steve', 0, 0, .7, None, dict(mouth='smile')); cv.restore()
            draw_text(cv, 'STEVE ROGERS', 960, 170, 110, BLUE, outline=OUT, ow=14)
        else: bigtext(cv, T, TS + .2, '???', 960, 520, 220, GOLD)
    elif mode == 'past':
        bg(cv, '#d8c3a5', '#a68a64')
        P(cv, T, 'steve', 760, 940, .6, 'STEVE', dict(larm=60, rarm=-60, look=(1, 0)))
        P(cv, T, 'peggy', 1160, 940, .6, 'PEGGY', dict(larm=60, rarm=-60, look=(-1, 0)), flip=True)
        for k in range(6): sparkle(cv, 300 + k * 260, 200 + 60 * math.sin(T + k), 14)
        card(cv, T, TS + .3, 'END OF ENDGAME', 960, 130, GOLD, size=80)
        if len(b) > 1: stamp(cv, T, TS + b[1] + .2, 'A WHOLE LIFE', 960, 420, RED, 100)
    elif mode == 'loki':
        studio_bg(cv, T)
        P(cv, T, 'loki', 1350, 940, .58, 'LOKI', dict(rarm=-120, mouth='flat', look=(-1, 0)), flip=True)
        P(cv, T, 'steve', 520, 940, .55, 'STEVE', dict(look=(1, 0), brow=.6, mouth='o'))
        P(cv, T, 'peggy', 790, 940, .55, 'PEGGY', dict(look=(1, 0), brow=.6, mouth='o'))
        bigtext(cv, T, TS + .5, '"YOU DAMAGED THE TIMELINE"', 960, 160, 70, '#ffffff')
        if len(b) > 1:
            k = eio(clamp((u - b[1]) / 1.5)); cv.drawPath(circ(650, 600, 380 * k), fill('#c77dff', int(120 * k)))
            card(cv, T, TS + b[1] + .5, 'SENT TO EARTH 828', 960, 300, '#c77dff', '#ffffff', size=70)
    elif mode == 'family':
        house_bg(cv, T)
        P(cv, T, 'steve', 420, 940, .55, 'STEVE', dict(mouth='grin'))
        P(cv, T, 'peggy', 700, 940, .55, 'PEGGY', dict(mouth='grin'))
        if len(b) > 2 or u > 2: P(cv, T, 'james', 900, 940, .33, 'JAMES', dict(mouth='grin', rarm=-140))
        card(cv, T, TS + .3, 'A QUIET LIFE', 960, 130, GOLD, size=80)
    elif mode == 'door':
        house_bg(cv, T)
        P(cv, T, 'steve', 900, 940, .55, 'STEVE', dict(mouth='o', brow=.7))
        doom(cv, T, 1560, 940, .58, 'DOOM', pose=dict(rarm=-100))
        P(cv, T, 'reed', 1260, 940, .5, 'REED', dict(look=(-1, 0)))
        bigtext(cv, T, TS + .4, '"WE NEED YOU"', 960, 160, 90, '#ffffff')
    elif mode == 'gave':
        studio_bg(cv, T)
        P(cv, T, 'steve', 960, 960, .62, None, dict(mouth='flat', brow=.4, look=(0, 1)))
        items = ['ALIENS', 'THANOS', 'FROZEN IN ICE', 'THE DANCE']
        for i, t in enumerate(items):
            x = [330, 1590, 330, 1590][i]; y = [260, 260, 620, 620][i]
            card(cv, T, TS + .4 + i * max(.5, d / 6), t, x, y, [RED, '#9d4edd', BLUE, GOLD][i], size=64, rot=(-3 if i % 2 else 3))
    elif mode == 'yes':
        house_bg(cv, T)
        P(cv, T, 'steve', 760, 940, .58, 'STEVE', dict(mouth='smile', rarm=-150))
        P(cv, T, 'peggy', 1120, 940, .52, None, dict(mouth='flat', brow=.6, look=(-1, 0)))
        P(cv, T, 'james', 1320, 940, .32, None, dict(mouth='o', brow=.6, look=(-1, 0)))
        bigtext(cv, T, TS + .3, 'HE SAYS YES', 960, 160, 100, GOLD)
        if len(b) > 1: stamp(cv, T, TS + b[1] + .3, 'FAMILY IN DANGER', 1180, 420, RED, 80)

def sc_teams(cv, T, u, d, TS, b, mode='a'):
    if mode == 'a':
        space(cv, T)
        earth(cv, T, 480, 300, 120, '616 / OURS', 'ocean'); earth(cv, T, 1440, 300, 120, '10005 / X-MEN', 'green')
        for i, (w, x) in enumerate((('thor', 330), ('sam', 520), ('hero', 680))):
            k = pop(T, TS + (b[1] if len(b) > 1 else .3) + i * .3)
            if k > 0: P(cv, T, w, x, 1050, .34 * k, ['THOR', 'SAM', 'THUNDERBOLTS'][i])
        if len(b) > 2: card(cv, T, TS + b[2] + .2, '"NEW AVENGERS"', 520, 150, GOLD, size=60)
        if len(b) > 3:
            for i, (w, x) in enumerate((('hero', 1250), ('peggy', 1420), ('sam', 1590), ('reed', 1760))):
                k = pop(T, TS + b[3] + i * .25)
                if k > 0: P(cv, T, w, x, 1050, .3 * k, ['SHANG-CHI', 'YELENA', 'SAM', 'REED'][i], lc='#ffffff')
        if len(b) > 4:
            for i in range(3): P(cv, T, 'xman', 1250 + i * 190, 660, .2, None, dict(rarm=-140, mouth='grin'))
            stamp(cv, T, TS + b[4] + .2, 'X-MEN JOIN', 1440, 120, '#7ae582', 70)
    else:
        bg(cv, '#90e0ef', '#0077b6')
        for i, w in enumerate(('thor', 'steve', 'sam', 'reed', 'xman', 'sue', 'hero')):
            P(cv, T, w, 220 + i * 245, 1040, .4, None, dict(rarm=-150, larm=150 if i % 2 else 20, mouth='grin'))
        bigtext(cv, T, TS + .3, 'LIKE THE OLD DAYS', 960, 170, 100, GOLD)
        if len(b) > 1:
            red_bg(cv, T) if u > b[1] + .3 else None
            if u > b[1] + .3: narrator(cv, T, 960, 1080, .6, dict(mouth='o', brow=.9, eye_r=1.2)); bigtext(cv, T, TS + b[1] + .35, 'THEN IT FALLS APART', 960, 200, 100, '#ffffff')

def sc_tree(cv, T, u, d, TS, b, mode='refresher'):
    if mode == 'check':
        tree_bg(cv, T); P(cv, T, 'steve', 420, 940, .45, 'STEVE', dict(look=(1, -1))); P(cv, T, 'thor', 1500, 940, .45, 'THOR', dict(look=(-1, -1)), flip=True)
        card(cv, T, TS + .3, 'CHECK ON LOKI', 960, 120, '#c77dff', '#ffffff', size=76)
    elif mode == 'refresher':
        tree_bg(cv, T, branches=9 if len(b) < 3 or u < b[2] else 11, heart=len(b) > 3 and u > b[3])
        card(cv, T, TS + .2, 'QUICK REFRESHER', 960, 110, GOLD, size=70)
        if len(b) > 1: stamp(cv, T, TS + b[1] + .2, 'TIMELINES DYING', 1500, 300, RED, 64) if u < (b[2] if len(b) > 2 else 99) else None
        if len(b) > 2 and u > b[2]: P(cv, T, 'loki', 960, 760, .32, None, dict(larm=150, rarm=-150, mouth='flat'))
        if len(b) > 3: bigtext(cv, T, TS + b[3] + .4, 'EVERY BRANCH = A UNIVERSE', 960, 960, 64, '#ffffff')
        if len(b) > 4: bigtext(cv, T, TS + b[4] + .3, 'LOKI HOLDS IT TOGETHER', 960, 260, 70, GOLD)
    elif mode == 'dead':
        n = 9 if u < (b[1] if len(b) > 1 else d) else 3
        tree_bg(cv, T, branches=n, heart=False)
        cv.drawPath(circ(960, 560, 90), fill('#000000')); stamp(cv, T, TS + .4, 'HEART TORN OUT', 960, 300, RED, 90)
        if len(b) > 1: bigtext(cv, T, TS + b[1] + .2, '3 BRANCHES LEFT', 960, 940, 90, GOLD)

def sc_reveal(cv, T, u, d, TS, b, line='who'):
    studio_bg(cv, T)
    if line == 'who':
        k = clamp((u - .3) / max(d - .4, .5))
        doom(cv, T, 960, 950, .7, None, a=int(60 + 195 * k)); bigtext(cv, T, TS + .2, 'WHO DID IT?', 960, 160, 110, '#ffffff')
        if len(b) > 1: flash(cv, T, TS + b[1], .4, RED); bigtext(cv, T, TS + b[1] + .1, 'DOCTOR DOOM', 960, 160, 130, RED, '#ffffff')
    else:
        red_bg(cv, T); doom(cv, T, 1450, 950, .66, 'DOOM')
        for i, t in enumerate(('EVERY INCURSION', 'EVERY DEAD WORLD', 'IT WAS HIM')):
            card(cv, T, TS + .4 + i * max(.6, d / 5), t, 560, 260 + i * 200, [GOLD, GOLD, RED][i], '#1b1b1f' if i < 2 else '#ffffff', size=76)
        if len(b) > 2: stamp(cv, T, TS + b[2] + .2, 'ONE STEP AHEAD', 560, 900, '#ffffff', 74)

def sc_why(cv, T, u, d, TS, b, mode='lab'):
    if mode == 'hook':
        studio_bg(cv, T); narrator(cv, T, 960, 1080, .62, dict(mouth='flat', brow=.6, larm=40, rarm=-40)); bigtext(cv, T, TS + .3, 'THE REASON', 960, 180, 120, GOLD)
    elif mode == 'lab':
        bg(cv, '#14213d', '#000814')
        for k in range(5): fs(cv, rr(180 + k * 330, 300, 380 + k * 330, 760, 14), '#2b2d42', 7); fs(cv, circ(280 + k * 330, 400, 26), ['#ffd60a', '#4cc9f0', '#7ae582'][k % 3] if (int(T * 3) + k) % 2 else '#495057', 5)
        g = .5 + .5 * math.sin(T * 6); cv.drawPath(circ(960, 520, 140 + 20 * g), fill('#4cc9f0', 120)); fs(cv, circ(960, 520, 90), '#caf0f8', 8)
        doom(cv, T, 560, 950, .5, 'VICTOR', unmask=1.2, pose=dict(mouth='smile', brow=0))
        P(cv, T, 'peggy', 1360, 950, .48, 'HIS WIFE', None, lc='#ffffff') if False else person(cv, T, 1360, 950, .48, 'HIS WIFE', dict(jacket='#7209b7', hair='bun', hair_c='#2b1d14'), dict(mouth='smile'), '#ffffff')
        person(cv, T, 1580, 950, .3, 'HIS SON', dict(jacket='#4cc9f0', hair='curly', hair_c='#2b1d14'), dict(mouth='grin'), '#ffffff')
        card(cv, T, TS + .3, 'YEARS AGO, EARTH 828', 960, 120, GOLD, size=70)
    elif mode == 'arrive':
        bg(cv, '#14213d', '#000814'); fs(cv, circ(600, 520, 110), '#caf0f8', 8)
        k = eio(clamp(u / 1.2)); cv.drawPath(circ(1400, 600, 260 * k), fill('#ffffff', int(160 * k)))
        P(cv, T, 'steve', 1320, 940, .45 * k + .01, 'STEVE'); P(cv, T, 'peggy', 1520, 940, .45 * k + .01, 'PEGGY')
        card(cv, T, TS + .3, 'AT THAT EXACT MOMENT', 960, 120, GOLD, size=70)
    elif mode == 'fail':
        hit = b[1] if len(b) > 1 else .8
        bg(cv, '#14213d', '#000814')
        if u < hit:
            for k in range(6): cv.drawLine(400 + k * 60, 300, 1500 - k * 90, 800, stroke('#4cc9f0', 8, int(200 * (u / hit))))
        boom(cv, T, 960, 520, TS + hit, 1.5); flash(cv, T, TS + hit, .5)
        if u > hit + .4:
            red_bg(cv, T); icon_heart(cv, 960, 480, 1.4, '#6c757d'); cv.drawLine(900, 360, 1020, 600, stroke('#1b1b1f', 16))
            stamp(cv, T, TS + (b[2] if len(b) > 2 else hit + .6), 'HIS FAMILY DIED', 960, 820, '#ffffff', 96)
        bigtext(cv, T, TS + .2, 'CHAIN REACTION', 960, 150, 90, GOLD) if u < hit else None
    elif mode == 'scale':
        studio_bg(cv, T); cv.drawLine(960, 520, 960, 860, stroke(OUT, 20))
        tilt = .2 * eio(clamp(u / 2)); cv.save(); cv.translate(960, 520); cv.rotate(math.degrees(tilt))
        cv.drawLine(-520, 0, 520, 0, stroke(OUT, 20)); cv.restore()
        ly, ry = 520 - 520 * math.sin(tilt), 520 + 520 * math.sin(tilt)
        fs(cv, rr(440 - 170, ly + 40, 440 + 170, ly + 80, 20), GOLD); fs(cv, rr(1480 - 170, ry + 40, 1480 + 170, ry + 80, 20), GOLD)
        P(cv, T, 'steve', 380, ly + 40, .24, None, dict(mouth='grin')); P(cv, T, 'peggy', 470, ly + 40, .26, None, dict(mouth='grin')); P(cv, T, 'james', 540, ly + 40, .16, None, dict(mouth='grin'))
        doom(cv, T, 1480, ry + 40, .3, None)
        draw_text(cv, 'HAPPY ENDING', 440, 940, 64, GOLD, outline=OUT, ow=10); draw_text(cv, 'LOST EVERYTHING', 1480, 940, 64, RED, outline=OUT, ow=10)
        if len(b) > 1: stamp(cv, T, TS + b[1] + .2, '"A STOLEN LIFE"', 960, 160, RED, 90, -3)
    elif mode == 'revenge':
        castle_bg(cv, T); doom(cv, T, 1500, 950, .55, 'DOOM', pose=dict(rarm=-150, larm=150))
        stamp(cv, T, TS + .5, 'REVENGE', 560, 300, RED, 150)
        if len(b) > 1: card(cv, T, TS + b[1] + .2, 'ONE WORLD. HIS.', 560, 560, GOLD, size=90)

def sc_cannons(cv, T, u, d, TS, b, mode='sea'):
    if mode == 'brutal':
        red_bg(cv, T); bigtext(cv, T, TS + .2, 'IT GETS BRUTAL', 960, 520, 140, '#ffffff', RED)
    elif mode == 'sea':
        ocean_bg(cv, T); y = 400 + 380 * eio(clamp(u / max(d * .7, 1)))
        cannon(cv, 960, y, -30, 1.3); boom(cv, T, 960, 800, TS + d * .75, 1.3)
        person(cv, T, 380, 640, .4, 'SHURI', dict(jacket='#3c096c', hair='bun', hair_c='#1b1b1f'), dict(rarm=-140)); person(cv, T, 1550, 640, .4, 'NAMOR', dict(jacket='#2a9d8f', hair='slick', hair_c='#1b1b1f'), dict(rarm=-140), flip=True)
        card(cv, T, TS + .2, 'SUNK UNDERWATER', 960, 110, BLUE, '#ffffff', size=76)
    elif mode == 'ant':
        space(cv, T); earth(cv, T, 960, 1250, 600, None, 'ocean'); cannon(cv, 960, 640, -90, 1.4)
        k = clamp((u - .6) / max(d * .5, 1)); s = lerp(.35, .05, k)
        person(cv, T, 960 - 300 * (1 - k), 640 - 60 * k, s, None if k > .4 else 'SCOTT LANG', dict(jacket='#d00000', hair='slick', hair_c='#4a3426'), dict(rarm=-150))
        boom(cv, T, 960, 560, TS + d * .7, 1.4)
        if len(b) > 1: stamp(cv, T, TS + b[1] + .3, 'THAT ONE HURTS', 960, 220, '#ffffff', 96)
    elif mode == 'sentinel':
        bg(cv, '#7f5539', '#3d2b1f')
        for i in range(3):
            x = 360 + i * 600; y = 700 + 30 * math.sin(T * 2 + i)
            fs(cv, rr(x - 110, y - 420, x + 110, y, 40), '#7b2cbf', 9); fs(cv, rr(x - 90, y - 600, x + 90, y - 420, 50), '#adb5bd', 9)
            for sx in (-1, 1): fs(cv, circ(x + sx * 40, y - 520, 22), '#ff006e' if int(T * 4 + i) % 2 else '#ffd60a', 6)
        for i in range(4): P(cv, T, 'xman', 250 + i * 470, 1060, .26, None, dict(mouth='o', brow=.8, larm=120, rarm=-120))
        card(cv, T, TS + .2, 'SENTINELS', 960, 110, '#ff006e', '#ffffff', size=86)
    elif mode == 'turn':
        space(cv, T); earth(cv, T, 960, 620, 260, 'X-MEN WORLD', 'green')
        cv.save(); cv.translate(1500, 260); cv.rotate(150); cannon(cv, 0, 0, 0, 1.1, fire=clamp((u - d * .5) / .6) * .45); cv.restore()
        doom(cv, T, 1700, 950, .4, 'DOOM')
    elif mode == 'xgone':
        space(cv, T); hit = .3
        if u < hit: earth(cv, T, 960, 560, 260, None, 'green')
        boom(cv, T, 960, 560, TS + hit, 1.7); flash(cv, T, TS + hit, .5)
        if u > hit + .5:
            names = ['MYSTIQUE', 'CYCLOPS', 'NIGHTCRAWLER', 'BEAST']
            for i, n in enumerate(names):
                t0 = TS + (b[1] if len(b) > 1 else 1) + i * .55
                tree_card(cv, T, 480 + (i % 2) * 960, 380 + (i // 2) * 260, n, 'X-MEN', '#6c757d', t0); xmark(cv, T, t0 + .3, 480 + (i % 2) * 960 + 270, 380 + (i // 2) * 260, .45)
            stamp(cv, T, TS + hit + .5, 'EARTH 10005 DESTROYED', 960, 900, RED, 70)
    elif mode == 'two':
        space(cv, T); k = eio(clamp(u / max(d, 1)))
        earth(cv, T, lerp(480, 720, k), 540, 220, '616 / OURS', 'ocean'); earth(cv, T, lerp(1440, 1200, k), 540, 220, '828 / FANTASTIC FOUR', 'gold')
        bigtext(cv, T, TS + .3, 'TWO WORLDS LEFT', 960, 150, 100, GOLD)

def sc_thor(cv, T, u, d, TS, b, mode='power'):
    if mode == 'power':
        bg(cv, '#03045e', '#000814')
        for k in range(7):
            if (int(T * 12) + k) % 3 == 0:
                x = 300 + k * 230; p = skia.Path(); p.moveTo(x, 0); p.lineTo(x + 40, 200); p.lineTo(x - 20, 260); p.lineTo(x + 60, 520); cv.drawPath(p, stroke('#caf0f8', 10))
        g = .5 + .5 * math.sin(T * 8); cv.drawPath(circ(960, 600, 320 + 30 * g), fill('#4cc9f0', 90))
        P(cv, T, 'thor', 960, 950, .66, 'THOR', dict(rarm=-160, larm=160, mouth='grin', brow=-.5))
        card(cv, T, TS + .3, 'THE ODIN FORCE', 960, 120, GOLD, size=80)
    elif mode == 'fight':
        red_bg(cv, T); hit = b[1] if len(b) > 1 else .6
        fall = eio(clamp((u - hit) / .5))
        P(cv, T, 'thor', 620, 950, .6, 'THOR', dict(rarm=-150, mouth='grin'))
        cv.save(); cv.translate(1250, 950); cv.rotate(fall * 50); cv.translate(-1250, -950)
        doom(cv, T, 1250, 950, .6, None, unmask=clamp((u - (b[2] if len(b) > 2 else 99)) / .6)); cv.restore()
        if u > hit: flash(cv, T, TS + hit, .3); stamp(cv, T, TS + hit + .1, 'POW', 1100, 380, GOLD, 120)
        if len(b) > 2: bigtext(cv, T, TS + b[2] + .1, 'THE MASK COMES OFF', 960, 150, 90, '#ffffff')
    elif mode == 'face':
        studio_bg(cv, T)
        doom(cv, T, 960, 1100, .78, None, unmask=1.5, pose=dict(mouth='flat', brow=-.4))
        bigtext(cv, T, TS + .4, 'SCARRED.', 600, 200, 100, '#ffffff'); bigtext(cv, T, TS + d * .55, 'UNMISTAKABLE.', 1320, 200, 100, GOLD)
    elif mode == 'tony':
        bg(cv, '#9d0208', '#370617'); flash(cv, T, TS + .05, .5)
        doom(cv, T, 960, 1100, .78, None, unmask=1.5, pose=dict(mouth='flat', brow=-.4))
        bigtext(cv, T, TS + .2, 'TONY STARK', 960, 170, 150, GOLD, OUT)
    elif mode == 'hesitate':
        red_bg(cv, T); P(cv, T, 'thor', 620, 950, .6, 'THOR', dict(mouth='o', brow=.9, eye_r=1.2))
        doom(cv, T, 1360, 950, .6, 'A TONY VARIANT', unmask=1.5)
        clock(cv, T, 960, 330, 120, 0, int(u * 60) % 60); bigtext(cv, T, TS + .3, 'ONE SECOND', 960, 560, 80, '#ffffff')
    elif mode == 'dies':
        bg(cv, '#212529', '#000000'); hit = .6
        P(cv, T, 'thor', 960, 950, .6, None, dict(mouth='o', brow=.9), a=int(255 * (1 - clamp((u - hit) / 1.0))))
        flash(cv, T, TS + hit, .4, '#9d4edd'); stamp(cv, T, TS + hit + .2, 'THOR IS DEAD', 960, 300, RED, 110)

def sc_final(cv, T, u, d, TS, b, mode='alone'):
    if mode == 'alone':
        red_bg(cv, T); P(cv, T, 'steve', 960, 960, .62, 'STEVE', dict(mouth='flat', brow=.5)); bigtext(cv, T, TS + .3, 'JUST STEVE', 960, 170, 110, '#ffffff')
    elif mode == 'barrier':
        space(cv, T); g = .5 + .5 * math.sin(T * 5)
        cv.drawPath(circ(960, 1500, 1100), stroke('#4cc9f0', 30, int(140 + 100 * g)))
        for i, (n, st_) in enumerate((('NAMOR', dict(jacket='#2a9d8f', hair='slick', hair_c='#1b1b1f')), ('SHANG-CHI', ST['hero']), ('PROFESSOR X', ST['prof']), ('THE SENTRY', dict(jacket='#ffd60a', hair='slick', hair_c='#e9c46a')))):
            k = pop(T, TS + .3 + i * .5)
            if k > 0: person(cv, T, 330 + i * 420, 1060, .36 * k, n, st_, dict(rarm=-150, larm=150))
        card(cv, T, TS + .2, 'ONE LAST TRICK', 960, 110, BLUE, '#ffffff', size=76)
    elif mode == 'witches':
        castle_bg(cv, T)
        for i in range(3):
            x = 520 + i * 440; a = int(140 + 115 * math.sin(T * 3 + i))
            P(cv, T, 'witch', x, 1050, .5, None, dict(mouth='grin', brow=-.6), a=a)
        card(cv, T, TS + .3, 'THE HAAZARETH', 960, 120, '#9d4edd', '#ffffff', size=86)
        bigtext(cv, T, TS + d * .5, 'THEY CAN LOOK LIKE ANYONE', 960, 300, 70, '#ffffff')
    elif mode == 'xdies':
        space(cv, T); hit = b[1] if len(b) > 1 else 1.0
        P(cv, T, 'witch', 520, 950, .5, 'A DISGUISE', dict(mouth='smile'))
        P(cv, T, 'prof', 1300, 950, .5, 'PROFESSOR X', dict(mouth='o', brow=.8), a=int(255 * (1 - clamp((u - hit) / .8))))
        if u > hit: stamp(cv, T, TS + hit + .1, 'KILLED', 1300, 400, RED, 110)
        if len(b) > 2: cv.drawPath(circ(960, 1500, 1100), stroke('#4cc9f0', 30, int(200 * (1 - clamp((u - b[2]) / .4))))); bigtext(cv, T, TS + b[2] + .2, 'BARRIER DOWN', 960, 160, 100, '#ffffff')
    elif mode == 'trick':
        castle_bg(cv, T)
        P(cv, T, 'peggy', 1250, 950, .52, '"PEGGY"', dict(mouth='smile'), flip=True)
        P(cv, T, 'steve', 650, 950, .52, 'STEVE', dict(mouth='smile', look=(1, 0)))
        if len(b) > 1 or u > d * .5:
            P(cv, T, 'witch', 1250, 950, .52, None, dict(mouth='grin', brow=-.7), a=int(255 * clamp((u - d * .4) / .5)))
            stamp(cv, T, TS + d * .45, 'A WITCH', 1250, 360, RED, 100)
    elif mode == 'three':
        studio_bg(cv, T)
        items = [('FINAL INCURSION', BLUE), ("LOKI'S HEART", '#c77dff'), ('A SACRIFICE', RED)]
        for i, (t, c) in enumerate(items):
            k = pop(T, TS + .5 + i * max(.7, d / 4.5))
            if k > 0:
                cv.save(); cv.translate(380 + i * 580, 520); cv.scale(k, k); fs(cv, circ(0, 0, 170), c, 10); draw_text(cv, str(i + 1), 0, 50, 160, '#ffffff', outline=OUT, ow=12); cv.restore()
                draw_text(cv, t, 380 + i * 580, 790, 58, '#ffffff', outline=OUT, ow=10)
        bigtext(cv, T, TS + .2, "DOOM'S SPELL NEEDS", 960, 150, 86, GOLD)
    elif mode == 'beg':
        castle_bg(cv, T)
        P(cv, T, 'steve', 700, 950, .55, 'STEVE', dict(mouth='o', brow=.9, larm=120, rarm=-120, look=(1, 0)))
        doom(cv, T, 1350, 950, .6, 'DOOM')
        bigtext(cv, T, TS + .4, '"TAKE ME INSTEAD"', 960, 170, 90, '#ffffff')
    elif mode == 'sac':
        hit = b[2] if len(b) > 2 else d * .6
        castle_bg(cv, T) if u < hit else space(cv, T)
        if u < hit:
            doom(cv, T, 1350, 950, .6, 'DOOM'); P(cv, T, 'steve', 600, 950, .55, 'STEVE', dict(mouth='o', brow=.9))
            stamp(cv, T, TS + .5, 'NO', 1350, 300, RED, 140)
        else:
            k = eio(clamp((u - hit) / 1.0)); earth(cv, T, lerp(560, 860, k), 520, 200, None, 'ocean'); earth(cv, T, lerp(1360, 1060, k), 520, 200, None, 'gold')
            cv.drawPath(circ(960, 520, 120 * k), fill('#c77dff', int(200 * k)))
            card(cv, T, TS + hit + .3, 'JAMES IS SACRIFICED', 960, 900, RED, '#ffffff', size=76)
    elif mode == 'ends':
        space(cv, T); boom(cv, T, 960, 520, TS + .1, 2.2); flash(cv, T, TS + .1, .8)
        bigtext(cv, T, TS + .6, 'THE MULTIVERSE ENDS', 960, 480, 110, '#ffffff', RED)
        if len(b) > 0 and u > d * .5: bigtext(cv, T, TS + d * .5, 'SOMETHING NEW BEGINS', 960, 650, 80, GOLD)

def battleworld(cv, T, cx, cy, r, label=True):
    fs(cv, circ(cx, cy, r), '#adb5bd', 10)
    cols = ['#e9c46a', '#7ae582', '#4cc9f0', '#f4a261', '#9d4edd', '#e63946']
    cv.save(); cv.clipPath(circ(cx, cy, r - 5), doAntiAlias=True)
    for k in range(6):
        a0 = k * 60 + T * 4; p = skia.Path(); p.moveTo(cx, cy); p.arcTo(skia.Rect.MakeLTRB(cx - r, cy - r, cx + r, cy + r), a0, 60, False); p.close()
        cv.drawPath(p, fill(cols[k])); cv.drawPath(p, stroke(OUT, 8))
    cv.restore(); cv.drawPath(circ(cx, cy, r), stroke(OUT, 10))
    if label: draw_text(cv, 'BATTLEWORLD', cx, cy + r + 80, 74, GOLD, outline=OUT, ow=12)

def sc_bw(cv, T, u, d, TS, b, mode='planet'):
    if mode == 'planet':
        space(cv, T); k = eo_back(prog(u, .2, 1.0)); battleworld(cv, T, 960, 500, 300 * k + 1, k > .9)
        if len(b) > 1: card(cv, T, TS + b[1] + .2, 'PIECES OF DEAD UNIVERSES', 960, 110, '#ffffff', size=64)
        if len(b) > 2: stamp(cv, T, TS + b[2] + .2, 'ALL UNDER DOOM', 960, 520, RED, 100)
    elif mode == 'throne':
        throne_bg(cv, T); doom(cv, T, 960, 900, .55, 'GOD EMPEROR DOOM', white=True)
        crowd(cv, T, 120, 1800, 1100, 14, .9, bow=.6 + .2 * math.sin(T * 2))
    elif mode == 'forget':
        studio_bg(cv, T)
        for i in range(5):
            x = 260 + i * 350; P(cv, T, ['thor', 'hero', 'sue', 'xman', 'sam'][i] if i != 0 else 'hero', x, 1000, .38, None, dict(mouth='flat', eye_r=.7, look=(0, 0)))
            thought(cv, T, x + 60, 340, 80, TS + .5 + i * .2); draw_text(cv, '?', x + 60, 370, 110, '#1b1b1f')
        bigtext(cv, T, TS + .3, 'NOBODY REMEMBERS', 960, 140, 100, RED)
    elif mode == 'herald':
        throne_bg(cv, T); doom(cv, T, 1300, 900, .45, None, white=True)
        P(cv, T, 'reed', 620, 960, .55, 'REED - THE HERALD', dict(rarm=-160, mouth='grin', eye_r=.8))
        card(cv, T, TS + .3, '"HE BUILT THIS WORLD"', 960, 130, GOLD, size=70)
    elif mode == 'ff':
        throne_bg(cv, T)
        person(cv, T, 520, 950, .48, 'SUE', dict(jacket='#1b1b1f', hair='bun', hair_c='#e9c46a', cuff='#000000'), dict(mouth='flat', brow=-.6))
        k = .5 + .5 * math.sin(T * 6)
        person(cv, T, 960, 950, .55, 'THE THING', dict(jacket='#212529', hair='fringe', hair_c='#212529', skin='#343a40', cuff='#ff4d00'), dict(mouth='flat'))
        for i in range(6): cv.drawLine(860 + i * 40, 600, 880 + i * 40, 900, stroke('#ff4d00', 6, int(150 + 100 * k)))
        if len(b) > 1 or u > d * .6:
            person(cv, T, 1400, 950, .48, 'JOHNNY', dict(jacket='#e63946', hair='slick', hair_c='#ffb703'), dict(mouth='flat'))
            for i in range(5): fs(cv, poly([(1420, 500 + i * 40), (1700 + 30 * math.sin(T * 9 + i), 520 + i * 40), (1420, 540 + i * 40)]), '#ff6b35', 0)
        bigtext(cv, T, TS + .2, 'NEW LIVES, NO MEMORIES', 960, 150, 74, '#ffffff')
    elif mode == 'collected':
        throne_bg(cv, T)
        names = ['SCARLET WITCH', 'SPIDER-MAN', 'HULK', 'DOCTOR STRANGE', 'CAPTAIN MARVEL', 'BLACK PANTHER', 'DEADPOOL', 'WOLVERINE']
        cols_ = [RED, '#e63946', '#2d6a4f', '#3a0ca3', '#1d3557', '#212529', '#9d0208', '#ffd60a']
        step = max(.35, (d - 1) / 9)
        for i, n in enumerate(names):
            t0 = TS + .4 + i * step; x = 260 + (i % 4) * 470; y = 330 + (i // 4) * 360
            if pop(T, t0) > 0:
                fs(cv, rr(x - 200, y - 130, x + 200, y + 120, 24), cols_[i], 8); person(cv, T, x, y + 110, .22, None, dict(jacket=cols_[i]), dict(mouth='smile', eye_r=.7))
                draw_text(cv, n, x, y + 160, 40, '#ffffff', outline=OUT, ow=8)
        bigtext(cv, T, TS + .2, 'DOOM COLLECTED THEM', 960, 100, 70, GOLD)
    elif mode == 'except':
        studio_bg(cv, T); P(cv, T, 'steve', 960, 960, .62, 'STEVE', dict(mouth='flat', brow=.7, eye_r=1.15))
        bigtext(cv, T, TS + .3, 'EXCEPT ONE', 960, 170, 120, GOLD)
    elif mode == 'remember':
        red_bg(cv, T); P(cv, T, 'steve', 960, 960, .62, 'STEVE', dict(mouth='flat', brow=.9, eye_r=1.15))
        for i in range(6): icon_eye(cv, 300 + i * 264 + (500 if i > 2 else 0) - (0 if i < 3 else 0), 420, .35) if False else icon_eye(cv, [260, 460, 660, 1260, 1460, 1660][i], 420, .35)
        stamp(cv, T, TS + d * .5, 'HIS PUNISHMENT', 960, 200, '#ffffff', 90)
    elif mode == 'arena':
        arena_bg(cv, T, chant=1.0 if len(b) > 1 and u > b[1] else 0)
        P(cv, T, 'steve', 960, 940, .5, None, dict(larm=40, rarm=-140, mouth='flat', brow=-.4))
        if len(b) > 1:
            for i in range(3): bigtext(cv, T, TS + b[1] + .3 + i * .5, 'NOMAD!', 400 + i * 560, 180 + (i % 2) * 60, 100, GOLD)

def sc_end(cv, T, u, d, TS, b, mode='last'):
    if mode == 'last':
        studio_bg(cv, T); bigtext(cv, T, TS + .2, 'THE LAST SCENE', 960, 520, 140, GOLD)
    elif mode == 'shipback':
        space(cv, T); ship(cv, T, 960 + 200 * math.sin(u), 520, .9); bigtext(cv, T, TS + .3, 'REMEMBER THIS SHIP?', 960, 180, 100, GOLD)
    elif mode == 'crash':
        bg(cv, '#e9c46a', '#f4a261'); hit = 1.2; k = clamp(u / hit)
        if u < hit: ship(cv, T, lerp(300, 1000, k), lerp(100, 760, k), 1.2)
        else:
            cv.save(); cv.translate(1000, 760); cv.rotate(-15); icon_ship(cv, 0, 0, 1.6); draw_text(cv, 'STARK', 0, 30, 90, RED); cv.restore()
            for i in range(5): cv.drawPath(circ(1000 + i * 60 - 120, 700 - (u - hit) * 60 - i * 20, 30 + i * 5), fill('#6c757d', 150))
        flash(cv, T, TS + hit, .4)
        if len(b) > 1: stamp(cv, T, TS + b[1] + .2, 'IT SAYS STARK', 960, 280, RED, 100)
    elif mode == 'tony2':
        bg(cv, '#e9c46a', '#f4a261'); P(cv, T, 'tony', 960, 960, .6, 'ANOTHER TONY STARK', dict(mouth='grin', rarm=-120))
        if len(b) > 1: stamp(cv, T, TS + b[1] + .2, 'DOOM NEVER NOTICED', 960, 200, RED, 84)
    elif mode == 'two':
        battleworld(cv, T, 960, 1500, 1000, False)
        P(cv, T, 'steve', 680, 1000, .55, 'STEVE', dict(mouth='smile', look=(1, 0))); P(cv, T, 'tony', 1240, 1000, .55, 'TONY', dict(mouth='smile', look=(-1, 0)), flip=True)
        bigtext(cv, T, TS + .3, 'ONLY TWO REMEMBER', 960, 160, 100, GOLD)
    elif mode == 'credits':
        bg(cv, '#606c38', '#283618')
        for i in range(3):
            x = 400 + i * 560 + 30 * math.sin(T * 3 + i); y = 820
            fs(cv, oval(x, y, 200, 90), '#7f4f24', 8); fs(cv, rr(x + 120, y - 160, x + 190, y - 30, 30), '#7f4f24', 8); fs(cv, circ(x + 175, y - 180, 55), '#7f4f24', 8)
            person(cv, T, x - 20, y - 60, .22, None, dict(jacket='#9d0208', skin='#d00000', hair='fringe', hair_c='#6a040f'), dict(mouth='grin', brow=-.6))
        card(cv, T, TS + .3, 'AFTER THE CREDITS', 960, 120, GOLD, size=76); bigtext(cv, T, TS + d * .4, 'RED HULKS + DINOSAURS', 960, 300, 80, '#ffffff')
    elif mode == 'darker':
        bg(cv, '#212529', '#000000'); bigtext(cv, T, TS + .3, 'DARKER THAN INFINITY WAR', 960, 380, 90, '#ffffff')
        if len(b) > 1 or u > d * .5: stamp(cv, T, TS + d * .55, 'NO SNAP TO UNDO', 960, 640, RED, 110)

def tomb(cv, T, t0, x, y, s, name, sub):
    k = pop(T, t0)
    if k <= 0: return
    cv.save(); cv.translate(x, y); cv.scale(s * k, s * k)
    p = skia.Path(); p.moveTo(-200, 200); p.lineTo(-200, -120); p.arcTo(skia.Rect.MakeLTRB(-200, -320, 200, 80), 180, 180, False); p.lineTo(200, 200); p.close()
    fs(cv, p, '#6c757d', 10); fs(cv, rr(-260, 180, 260, 230, 10), '#495057', 8)
    draw_text(cv, 'R.I.P.', 0, -150, 64, '#343a40'); draw_text(cv, name, 0, -20, 78 if len(name) < 9 else 56, '#ffffff', outline=OUT, ow=8); draw_text(cv, sub, 0, 70, 40, '#212529')
    cv.restore()

def sc_deaths(cv, T, u, d, TS, b, names=(), sub='', count=None):
    bg(cv, '#212529', '#000000'); stars(cv, T, 40, 6)
    if count:
        bigtext(cv, T, TS + .2, count, 960, 380, 130, RED)
        for i in range(5): tomb(cv, T, TS + .6 + i * .25, 260 + i * 350, 800, .45, '?', '')
    n = len(names)
    if n == 1: tomb(cv, T, TS + .3, 960, 560, 1.15, names[0], sub)
    elif n:
        cols = 3 if n > 4 else n; step = max(.35, (d - .8) / n); gap = 520 if n > 4 else 440
        for i, nm in enumerate(names):
            r, c = divmod(i, cols); x = 960 + (c - (cols - 1) / 2) * gap; y = 420 + r * 330 if n > 4 else 520
            tomb(cv, T, TS + .3 + i * step, x, y, .62 if n > 4 else .7, nm, sub)

def sc_q(cv, T, u, d, TS, b, num='', q='', sub=''):
    studio_bg(cv, T)
    if num: bigtext(cv, T, TS + .1, num, 960, 200, 120, GOLD)
    k = pop(T, TS + .4)
    if k > 0:
        cv.save(); cv.translate(960, 520); cv.scale(k, k); fs(cv, rr(-760, -110, 760, 110, 40), '#ffffff', 10); draw_text(cv, q, 0, 30, 76, '#1b1b1f'); cv.restore()
    if sub: bigtext(cv, T, TS + d * .5, sub, 960, 790, 62, '#ffffff')
    narrator(cv, T, 1750, 1080, .35, dict(mouth='flat', brow=.6, look=(-1, -1)))

def sc_music(cv, T, u, d, TS, b):
    studio_bg(cv, T)
    for i in range(5):
        x = 300 + i * 330 + 20 * math.sin(T * 3 + i); y = 450 + 60 * math.sin(T * 4 + i)
        fs(cv, circ(x, y, 40), GOLD, 7); cv.drawLine(x + 36, y, x + 36, y - 160, stroke(OUT, 10))
    bigtext(cv, T, TS + .3, 'CREDITS: "BACK IN BLACK"', 960, 160, 80, '#ffffff')
    if len(b) > 1: card(cv, T, TS + b[1] + .2, "TONY'S SONG", 960, 760, RED, '#ffffff', size=76)

def sc_critics(cv, T, u, d, TS, b, mode='score'):
    studio_bg(cv, T)
    if mode == 'score':
        bigtext(cv, T, TS + .2, 'CRITICS', 960, 140, 110, '#ffffff')
        if len(b) > 1 or u > 1:
            meter(cv, T, TS + (b[1] if len(b) > 1 else 1), 360, 480, 1200, .44, 'ROTTEN TOMATOES', RED)
            bigtext(cv, T, TS + (b[1] if len(b) > 1 else 1) + 1.2, '44%', 960, 720, 150, RED)
            stamp(cv, T, TS + (b[1] if len(b) > 1 else 1) + 1.6, 'LOWEST MARVEL STUDIOS SCORE', 960, 900, '#ffffff', 60, -3)
    elif mode == 'stalemate':
        card(cv, T, TS + .3, 'ENDGAME', 600, 420, GOLD, size=110, rot=-3); stamp(cv, T, TS + d * .55, 'STALEMATE', 1300, 560, RED, 120)
    elif mode == 'box':
        bigtext(cv, T, TS + .2, 'BUT FANS SHOWED UP', 960, 140, 90, GOLD)
        for i, (h, c) in enumerate(((.55, '#6c757d'), (.7, '#6c757d'), (1.0, GOLD))):
            k = eo_cubic(prog(T, TS + .5 + i * .3, TS + 1.4 + i * .3)); x = 560 + i * 400
            fs(cv, rr(x - 110, 900 - 560 * h * k, x + 110, 900, 14), c, 8)
        draw_text(cv, 'ONE OF THE BIGGEST OPENINGS EVER', 960, 250, 54, '#ffffff', outline=OUT, ow=10)
    elif mode == 'complaints':
        items = ['TOO MANY CHARACTERS', 'DEATHS TOO FAST', 'HALF A STORY']
        for i, t in enumerate(items): card(cv, T, TS + .4 + i * max(.7, d / 4), t, 960, 260 + i * 220, [RED, RED, '#ffffff'][i], '#ffffff' if i < 2 else '#1b1b1f', size=80, rot=(-2, 2, -1)[i])
    elif mode == 'director':
        for i, w in enumerate(('GET ANGRY.', 'ARGUE.', 'MADE FOR THE FANS.')): bigtext(cv, T, TS + .5 + i * max(.6, d / 4), w, 960, 280 + i * 200, 100, [GOLD, GOLD, '#ffffff'][i])
    elif mode == 'sides':
        cv.drawLine(960, 150, 960, 950, stroke('#ffffff', 8))
        draw_text(cv, 'SAW EVERYTHING', 480, 200, 70, '#7ae582', outline=OUT, ow=10); draw_text(cv, 'SKIPPED STUFF', 1440, 200, 70, RED, outline=OUT, ow=10)
        for i, t in enumerate(("STEVE'S CHOICE", "LOKI'S TREE", 'INCURSIONS')): card(cv, T, TS + .5 + i * .5, t, 480, 380 + i * 160, '#7ae582', size=56)
        if len(b) > 2:
            for i, t in enumerate(('DOZENS OF HEROES', '3 EARTHS', 'WITCHES', 'A TREE MADE OF TIME')): card(cv, T, TS + b[2] + .3 + i * .45, t, 1440, 360 + i * 150, RED, '#ffffff', size=52)
        if len(b) > 3: stamp(cv, T, TS + b[3] + .2, 'THAT IS WHY THIS VIDEO EXISTS', 960, 980, GOLD, 56, -2)
    elif mode == 'iw':
        card(cv, T, TS + .3, 'INFINITY WAR: VILLAIN WINS', 960, 300, '#9d4edd', '#ffffff', size=76)
        if len(b) > 1: card(cv, T, TS + b[1] + .2, '1 YEAR LATER: ENDGAME', 960, 520, GOLD, size=76); stamp(cv, T, TS + b[1] + 1.4, 'SAME BET', 960, 780, RED, 110)

def sc_next(cv, T, u, d, TS, b, mode='date'):
    if mode == 'date':
        studio_bg(cv, T); k = pop(T, TS + .4)
        if k > 0:
            cv.save(); cv.translate(960, 560); cv.scale(k, k); fs(cv, rr(-300, -260, 300, 260, 30), '#ffffff', 10); fs(cv, rr(-300, -260, 300, -130, 30), RED, 10)
            draw_text(cv, 'DEC 2027', 0, -170, 70, '#ffffff'); draw_text(cv, '17', 0, 140, 260, '#1b1b1f'); cv.restore()
        bigtext(cv, T, TS + .2, 'SECRET WARS', 960, 140, 110, GOLD)
    elif mode == 'wake':
        battleworld(cv, T, 960, 1500, 1000, False)
        P(cv, T, 'steve', 380, 1000, .45, 'STEVE', dict(rarm=-140, mouth='o')); P(cv, T, 'tony', 620, 1000, .45, 'TONY', dict(rarm=-140, mouth='o'))
        for i in range(4): P(cv, T, ['thor', 'hero', 'sue', 'xman'][i], 1000 + i * 250, 1000, .38, None, dict(mouth='flat', eye_r=.7), flip=True)
        card(cv, T, TS + .3, '1. WAKE EVERYONE UP', 960, 120, GOLD, size=76)
    elif mode == 'beat':
        throne_bg(cv, T); doom(cv, T, 960, 900, .62, 'GOD EMPEROR DOOM', white=True)
        card(cv, T, TS + .3, '2. BEAT SOMEONE WHO WON', 960, 110, RED, '#ffffff', size=72)
    elif mode == 'back':
        space(cv, T); battleworld(cv, T, 960, 560, 230)
        for i in range(6):
            a = T * .5 + i * 1.05; earth(cv, T, 960 + math.cos(a) * 520, 560 + math.sin(a) * 340, 50, None, ['ocean', 'green', 'gold'][i % 3], a=90)
        card(cv, T, TS + .3, '3. CAN THE MULTIVERSE COME BACK?', 960, 110, '#ffffff', size=66)
    elif mode == 'theory':
        studio_bg(cv, T); narrator(cv, T, 1650, 1080, .45, dict(mouth='smile', rarm=-140, look=(-1, -1)))
        card(cv, T, TS + .3, 'MY THEORY', 700, 160, GOLD, size=80)
        card(cv, T, TS + d * .3, 'IT STARTED WITH ONE CHOICE', 700, 420, '#ffffff', size=64)
        if len(b) > 1: card(cv, T, TS + b[1] + .2, 'IT ENDS WITH ANOTHER', 700, 640, RED, '#ffffff', size=64)

def sc_recap(cv, T, u, d, TS, b, mode='breath'):
    if mode == 'breath':
        studio_bg(cv, T); bigtext(cv, T, TS + .2, 'DOOMSDAY IN ONE BREATH', 960, 520, 110, GOLD)
    elif mode == 'chain':
        studio_bg(cv, T)
        items = [('HAPPY ENDING', BLUE), ('DOOM LOSES FAMILY', RED), ('MULTIVERSE CRASHED', '#9d4edd'), ('THOR + JAMES DIE', '#495057'), ('BATTLEWORLD', GOLD)]
        step = max(.5, (d - .6) / 5.5)
        for i, (t, c) in enumerate(items):
            x = 240 + i * 360; k = pop(T, TS + .3 + i * step)
            if k <= 0: continue
            if i: cv.drawLine(x - 360 + 150, 520, x - 150, 520, stroke('#ffffff', 10))
            cv.save(); cv.translate(x, 520); cv.scale(k, k); fs(cv, circ(0, 0, 140), c, 9); draw_text(cv, str(i + 1), 0, 45, 130, '#ffffff', outline=OUT, ow=10); cv.restore()
            draw_text(cv, t, x, 740, 40, '#ffffff', outline=OUT, ow=8)
    elif mode == 'ask':
        studio_bg(cv, T)
        for i, (w, lab) in enumerate((('steve', 'STEVE?'), ('tony', 'TONY?'))): P(cv, T, w, 520 + i * 440, 1000, .45, lab, dict(mouth='smile'))
        bigtext(cv, T, TS + .5, '???', 1450, 620, 200, GOLD); draw_text(cv, 'SOMEONE NEW?', 1450, 860, 60, '#ffffff', outline=OUT, ow=10)
        card(cv, T, TS + .2, 'WHO BEATS DOOM?', 960, 130, GOLD, size=86)
    elif mode == 'outro':
        studio_bg(cv, T); narrator(cv, T, 960, 1080, .6, dict(mouth='grin', rarm=-150))
        card(cv, T, TS + .3, 'COMMENT BELOW', 960, 160, GOLD, size=86)

# ------------------------------------------------------------ shot list: (first line, scene, args)
SH = [
 (0, 'spoiler', {}), (2, 'promise', {}),
 (4, 'collide', dict(shipx=True, title='AN INCURSION')), (6, 'ship', {}), (7, 'xvs', {}), (9, 'choice', {}), (11, 'nobody', {}),
 (12, 'three', {}), (16, 'three', dict(drift=.5)), (17, 'ends', {}),
 (18, 'plan', {}), (21, 'doomfriend', {}), (23, 'doomfriend', dict(flag=True)), (25, 'power', {}),
 (27, 'steve', dict(mode='intro')), (29, 'steve', dict(mode='past')), (31, 'steve', dict(mode='loki')), (33, 'steve', dict(mode='family')),
 (34, 'steve', dict(mode='door')), (35, 'steve', dict(mode='gave')), (37, 'steve', dict(mode='yes')),
 (39, 'teams', dict(mode='a')), (44, 'teams', dict(mode='b')),
 (46, 'tree', dict(mode='check')), (47, 'tree', dict(mode='refresher')), (52, 'tree', dict(mode='dead')),
 (54, 'reveal', dict(line='who')), (56, 'reveal', dict(line='him')),
 (59, 'why', dict(mode='hook')), (60, 'why', dict(mode='lab')), (61, 'why', dict(mode='arrive')), (62, 'why', dict(mode='fail')),
 (63, 'why', dict(mode='scale')), (65, 'why', dict(mode='revenge')),
 (67, 'cannons', dict(mode='brutal')), (68, 'cannons', dict(mode='sea')), (69, 'cannons', dict(mode='ant')), (70, 'cannons', dict(mode='sentinel')),
 (71, 'cannons', dict(mode='turn')), (72, 'cannons', dict(mode='xgone')), (73, 'cannons', dict(mode='two')),
 (74, 'thor', dict(mode='power')), (75, 'thor', dict(mode='fight')), (76, 'thor', dict(mode='face')), (77, 'thor', dict(mode='tony')),
 (78, 'thor', dict(mode='hesitate')), (79, 'thor', dict(mode='dies')),
 (80, 'final', dict(mode='alone')), (81, 'final', dict(mode='barrier')), (82, 'final', dict(mode='witches')), (83, 'final', dict(mode='xdies')),
 (84, 'final', dict(mode='trick')), (85, 'final', dict(mode='three')), (86, 'final', dict(mode='beg')), (87, 'final', dict(mode='sac')), (88, 'final', dict(mode='ends')),
 (89, 'bw', dict(mode='planet')), (92, 'bw', dict(mode='throne')), (93, 'bw', dict(mode='forget')), (94, 'bw', dict(mode='herald')),
 (95, 'bw', dict(mode='ff')), (97, 'bw', dict(mode='collected')), (99, 'bw', dict(mode='except')), (100, 'bw', dict(mode='remember')), (101, 'bw', dict(mode='arena')),
 (102, 'end', dict(mode='last')), (103, 'end', dict(mode='shipback')), (104, 'end', dict(mode='crash')), (105, 'end', dict(mode='tony2')),
 (106, 'end', dict(mode='two')), (107, 'end', dict(mode='credits')), (108, 'end', dict(mode='darker')),
 (109, 'deaths', dict(count='THE BODY COUNT')), (110, 'deaths', dict(names=('LOKI',), sub='THE TREE')), (111, 'deaths', dict(names=('SPIDER-MAN',), sub='OLD WORLD')),
 (112, 'deaths', dict(names=('ANT-MAN',), sub='SCOTT LANG')), (113, 'deaths', dict(names=('MYSTIQUE', 'CYCLOPS', 'NIGHTCRAWLER', 'BEAST'), sub='X-MEN')),
 (114, 'deaths', dict(names=('PROFESSOR X',), sub='X-MEN')), (115, 'deaths', dict(names=('THOR',), sub='AVENGER')), (116, 'deaths', dict(names=('JAMES ROGERS',), sub="STEVE'S SON")),
 (117, 'deaths', dict(names=('MAGNETO', 'NAMOR', 'SHANG-CHI', 'SENTRY', 'GAMBIT', 'BLACK WIDOW'), sub='SEEMINGLY')),
 (119, 'q', dict(q='WHO IS REALLY GONE?', sub='DEATH ON BATTLEWORLD?')),
 (121, 'q', dict(q='THE BIG QUESTIONS')), (122, 'q', dict(num='1', q='WHY IS DOOM A TONY?', sub='SAVED FOR SECRET WARS')),
 (124, 'q', dict(num='2', q='WHERE IS PEGGY?')), (125, 'q', dict(num='3', q='WHO IS THE OTHER TONY?')), (127, 'q', dict(num='4', q='THE RED HULKS?')),
 (128, 'music', {}), (130, 'q', dict(q='MAKE OF THAT WHAT YOU WANT')),
 (131, 'critics', dict(mode='score')), (133, 'critics', dict(mode='stalemate')), (134, 'critics', dict(mode='box')), (135, 'critics', dict(mode='complaints')),
 (137, 'critics', dict(mode='director')), (138, 'critics', dict(mode='sides')), (142, 'critics', dict(mode='iw')),
 (144, 'next', dict(mode='date')), (145, 'next', dict(mode='wake')), (146, 'next', dict(mode='beat')), (148, 'next', dict(mode='back')), (149, 'next', dict(mode='theory')),
 (151, 'recap', dict(mode='breath')), (152, 'recap', dict(mode='chain')), (154, 'recap', dict(mode='ask')), (155, 'recap', dict(mode='outro')),
]
SCN = dict(spoiler=sc_spoiler, promise=sc_promise, collide=sc_collide, ship=sc_ship, xvs=sc_xvs, choice=sc_choice, nobody=sc_nobody, three=sc_three, ends=sc_ends,
           plan=sc_plan, doomfriend=sc_doomfriend, power=sc_power, steve=sc_steve, teams=sc_teams, tree=sc_tree, reveal=sc_reveal, why=sc_why, cannons=sc_cannons,
           thor=sc_thor, final=sc_final, bw=sc_bw, end=sc_end, deaths=sc_deaths, q=sc_q, music=sc_music, critics=sc_critics, next=sc_next, recap=sc_recap)
CHN = {'CH1': '1 / ONLY THREE WORLDS LEFT', 'CH2': '2 / THE PLAN', 'CH3': '3 / STEVE ROGERS', 'CH4': '4 / THE TEAMS', 'CH5': '5 / THE BETRAYAL', 'CH6': '6 / WHY DOOM DID IT',
       'CH7': '7 / THE CANNONS FALL', 'CH8': '8 / THOR VS DOOM', 'CH9': '9 / THE FINAL INCURSION', 'CH10': '10 / BATTLEWORLD', 'CH11': '11 / THE FINAL SHOT',
       'CH12': '12 / EVERY DEATH', 'CH13': '13 / OPEN QUESTIONS', 'CH14': '14 / WHY FANS ARE SPLIT', 'CH15': '15 / SECRET WARS', 'CH16': '16 / BEFORE YOU GO'}
CAPFIX = {'Shang': 'Shang-Chi', 'Chee': '', 'Hazareth': 'Haazareth', 'Serebro': 'Cerebro', 'Lat-veria': 'Latveria', 'Yeh-lena': 'Yelena'}
V = Video(HERE, SH, SCN, CHN, CAPFIX)
if __name__ == '__main__': V.main()
