"""What If You Were Born as Hercules? - 'Born in Lore' style life story, vivid v2 renderer. Public-domain myth, own designs."""
import sys, os, math, random
sys.path.insert(0, '/home/claude/lf'); sys.path.insert(0, '/home/claude/dune3')
from frame import *
from dune3 import grad, glow, boom2, stars, dune_layer
HERE = os.path.dirname(os.path.abspath(__file__))

CAST = dict(
    herc=dict(jacket='#d62828', cuff='#9d0208', hair='curly', hair_c='#2b1d14', shirt='#fcbf49', pants='#6f1d1b'),
    twin=dict(jacket='#457b9d', cuff='#1d3557', hair='curly', hair_c='#6f4518', shirt='#f1faee'),
    alcmene=dict(jacket='#f4a261', cuff='#e76f51', hair='bun', hair_c='#6f4518', shirt='#fefae0'),
    amph=dict(jacket='#264653', cuff='#1d3557', hair='slick', hair_c='#2b1d14', mustache='#2b1d14'),
    zeus=dict(jacket='#f8f9fa', cuff='#d4af37', hair='fringe', hair_c='#e9ecef', mustache='#e9ecef', shirt='#d4af37'),
    hera=dict(jacket='#7209b7', cuff='#3c096c', hair='bun', hair_c='#2b1d14', shirt='#e0aaff'),
    eury=dict(jacket='#a7c957', cuff='#6a994e', hair='slick', hair_c='#bc6c25', shirt='#f2e8cf'),
    linus=dict(jacket='#6d597a', cuff='#4a3f5a', hair='slick', hair_c='#adb5bd', mustache='#adb5bd'),
    megara=dict(jacket='#ef476f', cuff='#c9184a', hair='bun', hair_c='#2b1d14'),
    iolaus=dict(jacket='#2a9d8f', cuff='#21867a', hair='curly', hair_c='#2b1d14'),
    atlas=dict(jacket='#6c757d', cuff='#495057', hair='fringe', hair_c='#adb5bd', mustache='#adb5bd'),
    hades=dict(jacket='#1b1b1f', cuff='#3a0ca3', hair='slick', hair_c='#1b1b1f', shirt='#3a0ca3'),
    deianira=dict(jacket='#ffafcc', cuff='#f72585', hair='bun', hair_c='#6f4518'),
    athena=dict(jacket='#adb5bd', cuff='#6c757d', hair='cap', hair_c='#d4af37', shirt='#f8f9fa'),
    queen=dict(jacket='#9d0208', cuff='#6a040f', hair='bun', hair_c='#1b1b1f', shirt='#ffba08'),
    phil=dict(jacket='#bc6c25', cuff='#99582a', hair='curly', hair_c='#6f4518'),
    greek=dict(jacket='#e9edc9', cuff='#ccd5ae', hair='curly', hair_c='#6f4518'),
    king=dict(jacket='#3a0ca3', cuff='#240046', hair='slick', hair_c='#adb5bd', mustache='#adb5bd', shirt='#ffd60a'),
)

def who(cv, T, w, x, y, s=.55, label=None, pose=None, flip=False, a=255, lc=GOLD, pelt=False, crown_=False, bolt=False):
    if pelt:   # mane behind the head
        if a < 255: cv.saveLayerAlpha(None, int(a))
        cv.save(); cv.translate(x, y); cv.scale(-s if flip else s, s)
        for k in range(14):
            an = k / 14 * 6.283; fs(cv, circ(math.cos(an) * 215, -850 + math.sin(an) * 215, 75), '#bc6c25', 8)
        fs(cv, circ(0, -850, 230), '#bc6c25', 0); cv.restore()
        if a < 255: cv.restore()
    person(cv, T, x, y, s, label, CAST[w], dict(pose or {}), lc, flip, a)
    if pelt or crown_ or bolt:
        if a < 255: cv.saveLayerAlpha(None, int(a))
        cv.save(); cv.translate(x, y); cv.scale(-s if flip else s, s)
        if pelt:   # lion head as a helmet (above the eyes) + paws knotted on the chest
            hp = skia.Path(); hp.addArc(skia.Rect.MakeLTRB(-205, -1090, 205, -760), 180, 180); hp.close()
            fs(cv, hp, '#e9a23b', 9)
            for sx in (-1, 1): fs(cv, circ(sx * 140, -1060, 48), '#e9a23b', 8); cv.drawPath(circ(sx * 70, -990, 16), fill(OUT))
            fs(cv, oval(0, -945, 40, 26), '#6f1d1b', 5)
            for k in range(5): fs(cv, poly([(-120 + k * 60, -925), (-100 + k * 60, -890), (-80 + k * 60, -925)]), '#ffffff', 4)
            fs(cv, rr(-150, -620, 150, -560, 30), '#e9a23b', 8)
        if crown_:
            fs(cv, poly([(-110, -1000), (-110, -1080), (-60, -1030), (0, -1100), (60, -1030), (110, -1080), (110, -1000)]), '#ffd60a', 8)
        if bolt:
            p = skia.Path(); [p.lineTo(px, py) if i else p.moveTo(px, py) for i, (px, py) in enumerate([(330, -900), (250, -700), (320, -700), (230, -480), (420, -760), (340, -760), (400, -900)])]; p.close()
            cv.drawPath(p, fill('#ffd60a')); cv.drawPath(p, stroke(OUT, 8))
        cv.restore()
        if a < 255: cv.restore()

# ------------------------------------------------------------ worlds
def greece(cv, T, mood='day'):
    if mood == 'day':
        grad(cv, [('#4cc9f0', 0), ('#a2d2ff', .6), ('#fefae0', 1)]); glow(cv, 1600, 180, 500, '#fff3b0', 200); cv.drawPath(circ(1600, 180, 90), fill('#fff8d6'))
        fs(cv, rr(-40, 640, W + 40, 760, 0), '#0077b6', 0)
        for k in range(6): cv.drawLine((k * 330 + T * 40) % W, 690 + k % 2 * 25, (k * 330 + T * 40) % W + 90, 690 + k % 2 * 25, stroke('#caf0f8', 5, 160))
        dune_layer(cv, T, 760, 30, '#a7c957', .03, 21); dune_layer(cv, T, 880, 40, '#6a994e', .05, 22)
        for x in (220, 1700):
            for k in range(3): fs(cv, circ(x + k * 50 - 50, 700 - k % 2 * 40, 60), '#386641', 7)
    elif mood == 'gold':
        grad(cv, [('#ff9e00', 0), ('#ffd166', .6), ('#fefae0', 1)]); glow(cv, 960, 200, 700, '#ffffff', 200)
        dune_layer(cv, T, 800, 40, '#e9c46a', .03, 23); dune_layer(cv, T, 900, 40, '#dda15e', .05, 24)
    elif mood == 'night':
        grad(cv, [('#03045e', 0), ('#3a0ca3', 1)]); stars(cv, T, 120, 3); cv.drawPath(circ(1550, 200, 70), fill('#f1faee')); glow(cv, 1550, 200, 300, '#caf0f8', 120)
        dune_layer(cv, T, 840, 40, '#240046', .03, 25)

def columns(cv, T, n=4, c='#f8f9fa'):
    xs = [160 + i * (W - 320) / (n - 1) for i in range(n)]
    for x in xs:
        fs(cv, rr(x - 55, 160, x + 55, 900, 6), c, 8)
        for k in range(4): cv.drawLine(x - 30 + k * 20, 190, x - 30 + k * 20, 880, stroke('#ced4da', 4))
        fs(cv, rr(x - 85, 130, x + 85, 175, 10), c, 8); fs(cv, rr(x - 85, 880, x + 85, 925, 10), c, 8)
    fs(cv, rr(-40, 920, W + 40, 1200, 0), '#e9ecef', 0)

def palace(cv, T):
    grad(cv, [('#ffb4a2', 0), ('#e5989b', .5), ('#6d6875', 1)]); columns(cv, T, 5, '#fdf0d5')

def olympus(cv, T):
    grad(cv, [('#ffd6ff', 0), ('#bde0fe', .5), ('#fefae0', 1)]); glow(cv, 960, 300, 800, '#ffffff', 220)
    for k in range(9):
        x = (k * 260 + T * 25) % (W + 300) - 150; y = 860 + (k % 3) * 60
        for j in range(4): fs(cv, circ(x + j * 70, y - (j % 2) * 30, 80), '#ffffff', 0)
    columns(cv, T, 4, '#fff3b0') if False else None

def underworld(cv, T):
    grad(cv, [('#10002b', 0), ('#240046', .5), ('#3c096c', 1)]); glow(cv, 960, 1000, 900, '#06d6a0', 70)
    for k in range(30):
        ph = (T * .2 + k * .033) % 1; cv.drawCircle((k * 151) % W, H - ph * H, 3 + k % 3, fill('#80ffdb', int(170 * math.sin(ph * math.pi))))
    p = skia.Path(); p.moveTo(-50, 900)
    for x in range(0, W + 100, 60): p.lineTo(x, 900 + 20 * math.sin(x / 120 + T * 1.5))
    p.lineTo(W + 50, H + 50); p.lineTo(-50, H + 50); p.close(); cv.drawPath(p, fill('#05668d'))

def swamp(cv, T):
    grad(cv, [('#2d6a4f', 0), ('#52b788', .55), ('#1b4332', 1)]); glow(cv, 400, 200, 500, '#d8f3dc', 120)
    for k in range(8): fs(cv, rr(80 + k * 240, 300 + (k % 3) * 60, 110 + k * 240, 900, 10), '#081c15', 0)
    p = skia.Path(); p.moveTo(-50, 860)
    for x in range(0, W + 100, 60): p.lineTo(x, 860 + 14 * math.sin(x / 90 + T * 2))
    p.lineTo(W + 50, H + 50); p.lineTo(-50, H + 50); p.close(); cv.drawPath(p, fill('#40916c'))

def snowy(cv, T):
    grad(cv, [('#a2d2ff', 0), ('#e7ecef', 1)]); dune_layer(cv, T, 700, 120, '#ffffff', .02, 31, '#adb5bd'); dune_layer(cv, T, 860, 60, '#f1faee', .03, 32, '#adb5bd')
    for k in range(50):
        ph = (T * .15 + k * .02) % 1; cv.drawCircle((k * 97 + 40 * math.sin(T + k)) % W, ph * H, 4, fill('#ffffff', 220))

def sky_bg(cv, T):
    grad(cv, [('#03045e', 0), ('#0077b6', .5), ('#90e0ef', 1)]); stars(cv, T, 80, 4)

def delphi(cv, T):
    grad(cv, [('#3c096c', 0), ('#7209b7', .5), ('#f72585', 1)]); columns(cv, T, 4, '#e0aaff')
    for k in range(14):
        ph = (T * .3 + k / 14) % 1; cv.drawCircle(960 + 120 * math.sin(T + k), 900 - ph * 700, 50 + 60 * ph, fill('#e0aaff', int(110 * (1 - ph))))

def fire_bg(cv, T):
    grad(cv, [('#370617', 0), ('#9d0208', .5), ('#f48c06', 1)])
    for k in range(40):
        ph = (T * .6 + k * .025) % 1; cv.drawCircle((k * 61 + 30 * math.sin(T * 2 + k)) % W, H - ph * H, 5, fill('#ffba08', int(230 * (1 - ph))))

def studio(cv, T):
    grad(cv, [('#3a0ca3', 0), ('#240046', .6), ('#10002b', 1)]); glow(cv, 1500, 250, 700, '#f72585', 110); glow(cv, 300, 900, 700, '#4cc9f0', 90); stars(cv, T, 50, 8)

BGS = dict(day=lambda cv, T: greece(cv, T, 'day'), gold=lambda cv, T: greece(cv, T, 'gold'), night=lambda cv, T: greece(cv, T, 'night'), palace=palace, olympus=olympus,
           under=underworld, swamp=swamp, snow=snowy, sky=sky_bg, delphi=delphi, fire=fire_bg, studio=studio)

# ------------------------------------------------------------ creatures & props
def snake(cv, T, x, y, s, c='#38b000', ang=0, dead=False):
    cv.save(); cv.translate(x, y); cv.scale(s, s); cv.rotate(ang)
    p = skia.Path(); p.moveTo(-300, 0)
    for k in range(1, 13):
        xx = -300 + k * 50; p.lineTo(xx, (0 if dead else 40 * math.sin(k * .9 + T * 5)))
    cv.drawPath(p, stroke(OUT, 64)); cv.drawPath(p, stroke(c, 46))
    hx = 300; hy = 0 if dead else 40 * math.sin(12 * .9 + T * 5)
    fs(cv, oval(hx + 30, hy, 70, 48), c, 8)
    if dead:
        for sx in (-1, 1): cv.drawLine(hx + 40 - 14, hy - 16 + sx * 0, hx + 40 + 14, hy - 16 + sx * 14, stroke(OUT, 6))
    else:
        cv.drawPath(circ(hx + 45, hy - 14, 11), fill('#ffd60a')); cv.drawLine(hx + 98, hy, hx + 140, hy + 10 * math.sin(T * 20), stroke(RED, 6))
    cv.restore()

def crib(cv, x, y, s):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    fs(cv, rr(-320, -60, 320, 60, 20), '#bc6c25', 9)
    for k in range(9): cv.drawLine(-280 + k * 70, -60, -280 + k * 70, -260, stroke('#7f5539', 14))
    cv.drawLine(-320, -260, 320, -260, stroke('#7f5539', 18)); cv.restore()

def lion(cv, T, x, y, s, flip=False, gold=True, dead=False):
    cv.save(); cv.translate(x, y); cv.scale(-s if flip else s, s)
    if dead: cv.rotate(90)
    body = '#f4a261' if gold else '#dda15e'
    fs(cv, oval(0, 0, 260, 140), body, 10)
    for lx in (-170, -80, 90, 180): fs(cv, rr(lx - 30, 60, lx + 30, 220, 20), body, 8)
    cv.drawLine(-250, -20, -380, -120 + 20 * math.sin(T * 4), stroke(OUT, 24)); cv.drawLine(-250, -20, -380, -120 + 20 * math.sin(T * 4), stroke(body, 14))
    fs(cv, circ(260, -100, 170), '#bc6c25', 10)
    for k in range(12):
        a = k / 12 * 6.283; fs(cv, circ(260 + math.cos(a) * 150, -100 + math.sin(a) * 150, 50), '#9c6644', 0)
    fs(cv, circ(260, -100, 120), body, 9)
    for sx in (-1, 1): cv.drawPath(circ(260 + sx * 40, -130, 14), fill(OUT))
    fs(cv, oval(270, -70, 40, 26), '#6f1d1b', 5); cv.drawLine(230, -30, 310, -30, stroke(OUT, 8))
    cv.restore()

def hydra(cv, T, x, y, s, heads=5, fire=0.0):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    fs(cv, oval(0, 120, 320, 160), '#2d6a4f', 10)
    for i in range(heads):
        a = -150 + i * (120 / max(heads - 1, 1)); r = 420 + 30 * math.sin(T * 2 + i)
        hx = math.cos(math.radians(a)) * r * .9; hy = 60 + math.sin(math.radians(a)) * r
        p = skia.Path(); p.moveTo(0, 60); p.quadTo(hx * .3, hy * .2 + 40 * math.sin(T * 3 + i), hx, hy)
        cv.drawPath(p, stroke(OUT, 66)); cv.drawPath(p, stroke('#40916c', 48))
        fs(cv, oval(hx, hy, 70, 50), '#52b788', 8); cv.drawPath(circ(hx + 26, hy - 14, 11), fill('#ffd60a'))
        cv.drawLine(hx + 50, hy + 16, hx + 80, hy + 26, stroke(OUT, 6))
        if fire and i == 0:
            for k in range(6): cv.drawCircle(hx + 20 * math.sin(T * 9 + k), hy - 60 - k * 22, 26 - k * 3, fill('#ff6b35' if k % 2 else '#ffd60a', 220))
    cv.restore()

def deer(cv, T, x, y, s, flip=False):
    cv.save(); cv.translate(x, y); cv.scale(-s if flip else s, s); b = math.sin(T * 10) * 15
    fs(cv, oval(0, 0, 200, 90), '#ddb892', 9)
    for lx in (-130, -60, 70, 140): cv.drawLine(lx, 60, lx + b * (1 if lx > 0 else -1), 240, stroke(OUT, 26)); cv.drawLine(lx, 60, lx + b * (1 if lx > 0 else -1), 240, stroke('#b08968', 14))
    fs(cv, rr(150, -160, 220, 20, 30), '#ddb892', 8); fs(cv, oval(240, -180, 80, 55), '#ddb892', 8); cv.drawPath(circ(260, -195, 10), fill(OUT))
    for sx in (-1, 1):
        p = skia.Path(); p.moveTo(220 + sx * 20, -220); p.lineTo(200 + sx * 50, -330); p.lineTo(250 + sx * 70, -380); cv.drawPath(p, stroke(OUT, 22)); cv.drawPath(p, stroke('#ffd60a', 12))
    cv.restore()

def boar(cv, T, x, y, s, flip=False):
    cv.save(); cv.translate(x, y); cv.scale(-s if flip else s, s)
    fs(cv, oval(0, 0, 240, 140), '#6f4518', 10)
    for k in range(9): cv.drawLine(-180 + k * 40, -120, -170 + k * 40, -180, stroke(OUT, 10))
    for lx in (-150, -60, 70, 160): fs(cv, rr(lx - 28, 80, lx + 28, 200, 14), '#6f4518', 8)
    fs(cv, oval(230, -10, 110, 90), '#6f4518', 9); fs(cv, oval(320, 10, 50, 40), '#e5989b', 7)
    for sx in (-1, 1): fs(cv, poly([(290, 40 + sx * 10), (360, -40 + sx * 0), (300, 20)]), '#fefae0', 6)
    cv.drawPath(circ(230, -40, 14), fill(RED)); cv.restore()

def bird(cv, T, x, y, s, k=0):
    f = math.sin(T * 14 + k) * 60
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    for sx in (-1, 1): fs(cv, poly([(0, 0), (sx * 200, -f), (sx * 120, 30)]), '#b08968', 7)
    fs(cv, oval(0, 10, 70, 40), '#cd9777', 7); fs(cv, poly([(60, 0), (120, 15), (60, 30)]), '#ffd60a', 5); cv.restore()

def bull(cv, T, x, y, s, flip=False):
    cv.save(); cv.translate(x, y); cv.scale(-s if flip else s, s)
    fs(cv, oval(0, 0, 260, 150), '#f8f9fa', 10)
    for lx in (-160, -70, 80, 170): fs(cv, rr(lx - 30, 90, lx + 30, 230, 14), '#f8f9fa', 8)
    fs(cv, oval(250, -60, 110, 100), '#f8f9fa', 9)
    for sx in (-1, 1):
        p = skia.Path(); p.moveTo(230 + sx * 60, -130); p.quadTo(230 + sx * 160, -170, 230 + sx * 150, -260); cv.drawPath(p, stroke(OUT, 26)); cv.drawPath(p, stroke('#fefae0', 14))
    for sx in (-1, 1): cv.drawPath(circ(250 + sx * 35, -80, 12), fill(RED))
    for k in range(3): cv.drawCircle(350 + k * 30 + (T * 200 % 40), -10, 14 - k * 4, fill('#ced4da', 180))
    cv.restore()

def horse(cv, T, x, y, s, c='#1b1b1f', flip=False, eyes=RED):
    cv.save(); cv.translate(x, y); cv.scale(-s if flip else s, s); b = math.sin(T * 9) * 10
    fs(cv, oval(0, 0, 230, 110), c, 10)
    for lx in (-150, -70, 80, 160): fs(cv, rr(lx - 22, 70, lx + 22, 260 + (b if lx > 0 else -b), 12), c, 7)
    fs(cv, poly([(170, -40), (230, -260), (330, -230), (260, -20)]), c, 9); fs(cv, oval(320, -210, 70, 50), c, 8)
    cv.drawPath(circ(320, -230, 12), fill(eyes))
    for k in range(5): cv.drawLine(200 + k * 14, -240 + k * 40, 160 + k * 14, -200 + k * 40, stroke('#9d0208', 10))
    cv.restore()

def cerberus(cv, T, x, y, s):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    fs(cv, oval(0, 60, 320, 170), '#1b1b1f', 10)
    for lx in (-200, -100, 100, 200): fs(cv, rr(lx - 35, 150, lx + 35, 320, 18), '#1b1b1f', 8)
    for i, (hx, hy) in enumerate(((-230, -170), (0, -260), (230, -170))):
        fs(cv, oval(hx, hy, 120, 100), '#2b2d42', 9)
        for sx in (-1, 1): fs(cv, poly([(hx + sx * 40, hy - 70), (hx + sx * 90, hy - 170), (hx + sx * 100, hy - 60)]), '#2b2d42', 8)
        for sx in (-1, 1): cv.drawPath(circ(hx + sx * 38, hy - 20, 16), fill('#ff006e' if (int(T * 3) + i) % 2 else '#ffbe0b'))
        fs(cv, rr(hx - 60, hy + 30, hx + 60, hy + 70, 20), '#6a040f', 6)
        for k in range(4): fs(cv, poly([(hx - 45 + k * 30, hy + 30), (hx - 35 + k * 30, hy + 55), (hx - 25 + k * 30, hy + 30)]), '#ffffff', 0)
    cv.restore()

def centaur(cv, T, x, y, s, label=None, flip=False):
    cv.save(); cv.translate(x, y); cv.scale(-s if flip else s, s)
    horse(cv, T, 0, 0, 1.0, '#7f5539', False, OUT) if False else None
    fs(cv, oval(-60, 40, 240, 110), '#7f5539', 10)
    for lx in (-220, -140, 40, 120): fs(cv, rr(lx - 22, 110, lx + 22, 300, 12), '#7f5539', 7)
    cv.restore()
    cv.save(); cv.clipRect(skia.Rect.MakeLTRB(0, 0, W, y - 30 * s))
    person(cv, T, x + (-110 if flip else 110) * s, y + 300 * s, s * 1.0, None, dict(jacket='#7f5539', cuff='#583101', hair='curly', hair_c='#1b1b1f', mustache='#1b1b1f', pants='#7f5539'), dict(mouth='grin', brow=-.6), GOLD, flip)
    cv.restore()
    if label: draw_text(cv, label, x, y - 900 * s, max(36, 56 * s), GOLD, outline=OUT, ow=10)

def apple(cv, x, y, s):
    fs(cv, circ(x, y, 50 * s), '#ffd60a', 7); cv.drawLine(x, y - 50 * s, x + 10 * s, y - 80 * s, stroke('#6f4518', 8 * s)); fs(cv, oval(x + 30 * s, y - 70 * s, 24 * s, 12 * s), '#38b000', 4)

def lyre(cv, x, y, s, ang=0):
    cv.save(); cv.translate(x, y); cv.scale(s, s); cv.rotate(ang)
    p = skia.Path(); p.moveTo(-80, 100); p.quadTo(-120, -60, -70, -140); p.moveTo(80, 100); p.quadTo(120, -60, 70, -140)
    cv.drawPath(p, stroke(OUT, 30)); cv.drawPath(p, stroke('#d4af37', 18)); cv.drawLine(-90, -110, 90, -110, stroke('#d4af37', 14))
    for k in range(4): cv.drawLine(-45 + k * 30, -110, -45 + k * 30, 90, stroke('#ffffff', 4))
    fs(cv, rr(-90, 80, 90, 120, 14), '#d4af37', 7); cv.restore()

def jar(cv, T, x, y, s, peek=1.0):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    if peek > 0:
        person(cv, T, 0, 120 - 160 * peek, .32, None, CAST['eury'], dict(mouth='o', eye_r=1.3, brow=.9))
    fs(cv, poly([(-160, -40), (160, -40), (220, 120), (150, 300), (-150, 300), (-220, 120)]), '#cd7f32', 10)
    cv.drawLine(-190, 60, 190, 60, stroke('#8a5a2b', 10)); cv.restore()

def club(cv, x, y, s, ang=0):
    cv.save(); cv.translate(x, y); cv.rotate(ang); cv.scale(s, s)
    fs(cv, poly([(-20, 0), (20, 0), (50, -300), (-50, -300)]), '#7f5539', 9); fs(cv, circ(0, -300, 55), '#7f5539', 9); cv.restore()

def sky_slab(cv, T, x, y, w, s=1.0):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    cv.drawPath(circ(0, -120, w), fill('#03045e')); cv.drawPath(circ(0, -120, w), stroke(OUT, 10))
    rnd = random.Random(5)
    for k in range(40):
        a = rnd.random() * 6.283; r = rnd.random() * w * .9; cv.drawCircle(math.cos(a) * r, -120 + math.sin(a) * r, 3 + rnd.random() * 4, fill('#ffffff', int(150 + 100 * math.sin(T * 3 + k))))
    cv.restore()

def cup(cv, T, x, y, s):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    fs(cv, poly([(-300, -80), (300, -80), (200, 120), (-200, 120)]), '#ffd60a', 10)
    p = skia.Path(); p.moveTo(-400, 140)
    for xx in range(-400, 401, 40): p.lineTo(xx, 140 + 14 * math.sin(xx / 60 + T * 4))
    cv.drawPath(p, stroke('#90e0ef', 14)); cv.restore()

def pyre(cv, T, x, y, s, fire=0.0):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    for r in range(5):
        for k in range(6 - r): fs(cv, rr(-330 + r * 55 + k * 110, -r * 60 - 50, -230 + r * 55 + k * 110, -r * 60, 20), '#7f5539', 7)
    if fire > 0:
        for j, (fx_, hgt, c) in enumerate(((-220, 300, '#e85d04'), (-110, 420, '#f48c06'), (0, 520, '#ffba08'), (110, 400, '#f48c06'), (220, 310, '#e85d04'), (-50, 280, '#fff3b0'), (60, 260, '#fff3b0'))):
            h = hgt * fire * (1 + .12 * math.sin(T * 9 + j * 1.7)); wv = 18 * math.sin(T * 7 + j)
            p = skia.Path(); p.moveTo(fx_ - 80, -300); p.quadTo(fx_ - 90 + wv, -300 - h * .5, fx_ + wv * 2, -300 - h); p.quadTo(fx_ + 90 + wv, -300 - h * .5, fx_ + 80, -300); p.close()
            cv.drawPath(p, fill(c, 230))
    cv.restore()

def age_badge(cv, T, label, t0, TS):
    k = pop(T, TS + .05, .4) if t0 else 1
    cv.save(); cv.translate(1700, 120); cv.scale(k, k)
    fs(cv, rr(-200, -62, 200, 62, 32), '#ffffff', 10); draw_text(cv, label, 0, 22, 64, '#d62828'); cv.restore()

# ------------------------------------------------------------ composer
def sc_compose(cv, T, u, d, TS, b, bg='day', cast=(), texts=(), fx=(), cols=False):
    BGS[bg](cv, T)
    if cols: columns(cv, T, 4)
    for f in fx:
        n = f[0]
        if n == 'lion': lion(cv, T, f[1], f[2], f[3], flip=f[4] if len(f) > 4 else False)
        elif n == 'hydra': hydra(cv, T, f[1], f[2], f[3], heads=f[4] if len(f) > 4 else 5)
        elif n == 'deer': deer(cv, T, f[1] + (u * 160 % 400 if len(f) > 4 and f[4] else 0), f[2], f[3], True)
        elif n == 'boar': boar(cv, T, f[1], f[2], f[3])
        elif n == 'bull': bull(cv, T, f[1], f[2], f[3])
        elif n == 'horse': horse(cv, T, f[1], f[2], f[3], flip=f[4] if len(f) > 4 else False)
        elif n == 'cerberus': cerberus(cv, T, f[1], f[2], f[3])
        elif n == 'jar': jar(cv, T, f[1], f[2], f[3])
        elif n == 'crib': crib(cv, f[1], f[2], f[3])
        elif n == 'snake': snake(cv, T, f[1], f[2], f[3], ang=f[4] if len(f) > 4 else 0)
        elif n == 'lyre': lyre(cv, f[1], f[2], f[3], f[4] if len(f) > 4 else 0)
        elif n == 'club': club(cv, f[1], f[2], f[3], f[4] if len(f) > 4 else 0)
        elif n == 'apples':
            for k in range(3): apple(cv, f[1] + k * 90, f[2] + 10 * math.sin(T * 2 + k), f[3])
        elif n == 'birds':
            for k in range(7): bird(cv, T, (f[1] + k * 230 + T * 120) % (W + 300) - 150, f[2] + 70 * math.sin(T + k * 1.3), f[3], k)
        elif n == 'centaur': centaur(cv, T, f[1], f[2], f[3], f[4] if len(f) > 4 else None, flip=f[5] if len(f) > 5 else False)
        elif n == 'cup': cup(cv, T, f[1], f[2], f[3])
        elif n == 'pyre': pyre(cv, T, f[1], f[2], f[3], fire=clamp((u - (b[f[4]] if len(f) > 4 and f[4] < len(b) else 0)) / 1.5) if len(f) > 4 else 0)
        elif n == 'sky': sky_slab(cv, T, f[1], f[2], f[3])
        elif n == 'milky':
            k = clamp((u - (b[f[1]] if f[1] < len(b) else 0)) / 2.5)
            p = skia.Path(); p.moveTo(400, 900); p.cubicTo(700, 300, 1200, 200, 1900, 120)
            cv.save(); cv.clipRect(skia.Rect.MakeLTRB(0, 0, 400 + 1500 * k, H)); cv.drawPath(p, stroke('#ffffff', 90, 70)); cv.drawPath(p, stroke('#ffffff', 30, 200))
            for j in range(80): rnd = random.Random(j); t = rnd.random(); cv.drawCircle(400 + 1500 * t, 900 - 780 * t ** .7 + rnd.gauss(0, 40), 3, fill('#ffffff', 220))
            cv.restore()
        elif n == 'bolt':
            if int(T * 7) % 5 == 0: p = skia.Path(); p.moveTo(f[1], 0); p.lineTo(f[1] - 60, 260); p.lineTo(f[1] + 20, 260); p.lineTo(f[1] - 80, 560); cv.drawPath(p, stroke(OUT, 24)); cv.drawPath(p, stroke('#fff3b0', 12))
    for c in cast:
        w, x, y, s = c[0], c[1], c[2], c[3]; o = c[4] if len(c) > 4 else {}
        t0 = o.get('at')
        if t0 is not None:
            k = pop(T, TS + (b[t0] if t0 < len(b) else 0) + o.get('dl', .1))
            if k <= 0: continue
            s *= k
        if 'move' in o:
            x2, y2 = o['move']; e = eio(clamp(u / max(d, 1))); x, y = lerp(x, x2, e), lerp(y, y2, e)
        who(cv, T, w, x, y, s, o.get('label'), o.get('pose'), o.get('flip', False), o.get('a', 255), o.get('lc', GOLD), o.get('pelt', False), o.get('crown', False), o.get('bolt', False))
    for t in texts:
        bi, kind, txt, x, y = t[0], t[1], t[2], t[3], t[4]; c = t[5] if len(t) > 5 else GOLD; sz = t[6] if len(t) > 6 else 80
        if bi >= len(b): continue
        t0 = TS + b[bi] + .25
        if kind == 'card': card(cv, T, t0, txt, x, y, c, '#1b1b1f' if c in (GOLD, '#ffffff', '#ffd166', '#e9c46a', '#7ae582', '#4cc9f0', '#a2d2ff') else '#ffffff', size=sz)
        elif kind == 'stamp': stamp(cv, T, t0, txt, x, y, c, sz)
        else: bigtext(cv, T, t0, txt, x, y, sz, c)

def C(bg, cast=(), texts=(), fx=(), cols=False): return ('compose', dict(bg=bg, cast=cast, texts=texts, fx=fx, cols=cols))
P = lambda **k: k
H_ = lambda **k: dict(pelt=True, **k)

# ------------------------------------------------------------ special scenes
def sc_hook(cv, T, u, d, TS, b):
    greece(cv, T, 'night'); crib(cv, 960, 880, 1.1)
    person(cv, T, 960, 800, .22, None, CAST['herc'], dict(mouth='grin'))
    for i, sx in enumerate((-1, 1)):
        k = eio(clamp(u / 2)); snake(cv, T, 960 + sx * lerp(900, 380, k), 700, .8, ang=0 if sx < 0 else 180)
    bigtext(cv, T, TS + .4, 'AGE: 8 MONTHS', 960, 200, 110, '#ffffff')

def sc_promise(cv, T, u, d, TS, b):
    olympus(cv, T)
    items = [('STRANGLE THE SNAKES', '#38b000'), ('HOLD UP THE SKY', '#3a86ff'), ('WALK INTO THE UNDERWORLD', '#7209b7'), ('BECOME A GOD', GOLD)]
    step = max(.5, (d - .6) / 5)
    for i, (t, c) in enumerate(items):
        k = pop(T, TS + .3 + i * step)
        if k <= 0: continue
        cv.save(); cv.translate(680, 250 + i * 170); cv.scale(k, k); fs(cv, rr(-540, -64, 540, 64, 30), c, 9); draw_text(cv, f'{i + 1}. {t}', 0, 22, 56, '#1b1b1f' if c == GOLD else '#ffffff'); cv.restore()
    who(cv, T, 'herc', 1600, 980, .55, None, dict(mouth='grin', rarm=-150), pelt=True)

def sc_title(cv, T, u, d, TS, b):
    olympus(cv, T); glow(cv, 960, 500, 600, '#ffd60a', 160)
    who(cv, T, 'herc', 960, 1000, .62, None, dict(mouth='grin', larm=150, rarm=-150), pelt=True)
    bigtext(cv, T, TS + .3, 'BORN AS HERCULES', 960, 170, 120, '#d62828')

def sc_baby(cv, T, u, d, TS, b, txt=None, mood='day', with_mom=True, twin=False):
    greece(cv, T, mood); crib(cv, 960, 880, 1.0)
    person(cv, T, 900 if twin else 960, 810, .2, None, CAST['herc'], dict(mouth='grin', blink=0))
    if twin: person(cv, T, 1040, 810, .2, None, CAST['twin'], dict(mouth='o'))
    if with_mom: who(cv, T, 'alcmene', 560, 980, .5, 'ALCMENE', dict(mouth='smile', look=(1, 0)))
    if txt: bigtext(cv, T, TS + .3, txt, 960, 200, 86, '#ffffff')

def sc_snakes(cv, T, u, d, TS, b, mode='attack'):
    greece(cv, T, 'night'); crib(cv, 960, 880, 1.0)
    if mode == 'attack':
        k = eio(clamp(u / max(d, 1.5)))
        person(cv, T, 880, 810, .2, None, CAST['herc'], dict(mouth='smile', blink=1)); person(cv, T, 1040, 810, .2, None, CAST['twin'], dict(blink=1))
        for sx in (-1, 1): snake(cv, T, 960 + sx * lerp(900, 420, k), 710, .75, ang=0 if sx < 0 else 180)
        glow(cv, 960, 300, 400, '#7209b7', 120); card(cv, T, TS + .2, "HERA'S SNAKES", 960, 110, '#7209b7', '#ffffff', size=76)
    elif mode == 'scream':
        person(cv, T, 1040, 810, .22, None, CAST['twin'], dict(mouth='o', eye_r=1.4, brow=.9, larm=150, rarm=-150))
        person(cv, T, 880, 810, .22, None, CAST['herc'], dict(mouth='flat', brow=-.6))
        for sx in (-1, 1): snake(cv, T, 960 + sx * 420, 710, .75, ang=0 if sx < 0 else 180)
        if len(b) > 1: bigtext(cv, T, TS + b[1] + .2, 'AND YOU?', 960, 200, 120, GOLD)
    elif mode == 'squeeze':
        person(cv, T, 960, 820, .3, None, CAST['herc'], dict(mouth='grin', larm=160, rarm=-160, brow=-.5))
        for sx in (-1, 1): snake(cv, T, 960 + sx * 200, 430, .45, ang=90 * sx, dead=u > 1.5)
        flash(cv, T, TS + .6, .3); stamp(cv, T, TS + .8, 'SQUEEZE', 960, 200, '#38b000', 130)
    elif mode == 'found':
        greece(cv, T, 'night'); crib(cv, 960, 880, 1.0)
        person(cv, T, 960, 820, .3, None, CAST['herc'], dict(mouth='grin', larm=160, rarm=-160))
        for sx in (-1, 1): snake(cv, T, 960 + sx * 200, 430, .45, ang=90 * sx, dead=True)
        who(cv, T, 'alcmene', 420, 980, .5, None, dict(mouth='o', eye_r=1.3)); who(cv, T, 'amph', 1500, 980, .52, None, dict(mouth='o', eye_r=1.3, rarm=-160), flip=True)
        for x in (520, 1400): cv.drawPath(circ(x, 420, 30 + 6 * math.sin(T * 9)), fill('#ffba08'))

def sc_linus(cv, T, u, d, TS, b):
    greece(cv, T, 'day'); columns(cv, T, 4)
    hit = b[2] if len(b) > 2 else d * .5
    who(cv, T, 'herc', 760, 960, .42, 'YOU (AGE 12)', dict(mouth='flat', brow=-.7, rarm=-140 if u > hit else -10))
    who(cv, T, 'linus', 1200, 960, .5, 'LINUS', dict(mouth='o' if u > hit else 'flat', brow=.8 if u > hit else -.6), flip=True, a=int(255 * (1 - clamp((u - hit - 1) / 1))))
    lyre(cv, 860 if u > hit else 700, 520 if u > hit else 760, .55, -40 if u > hit else 0)
    if u > hit: flash(cv, T, TS + hit, .3); stamp(cv, T, TS + hit + .1, 'CRACK', 1100, 320, RED, 110)
    card(cv, T, TS + .2, 'LYRE LESSONS', 960, 110, GOLD, size=76)

def sc_crossroads(cv, T, u, d, TS, b):
    greece(cv, T, 'gold')
    fs(cv, poly([(940, 1100), (980, 1100), (400, 600), (360, 600)]), '#dda15e', 0); fs(cv, poly([(940, 1100), (980, 1100), (1560, 600), (1520, 600)]), '#bc6c25', 0)
    who(cv, T, 'herc', 960, 1000, .45, 'YOU (18)', dict(mouth='flat', look=(0, -1)))
    person(cv, T, 420, 760, .4, 'EASY LIFE', dict(jacket='#ffafcc', hair='bun', hair_c='#ffd60a'), dict(mouth='grin'), '#ff70a6')
    person(cv, T, 1500, 760, .4, 'HARD LIFE', dict(jacket='#f8f9fa', hair='bun', hair_c='#1b1b1f'), dict(mouth='flat'), '#ffffff')
    if len(b) > 3: stamp(cv, T, TS + b[3] + .2, 'THE HARD ROAD', 1500, 300, RED, 90)

def sc_madness(cv, T, u, d, TS, b):
    grad(cv, [('#10002b', 0), ('#7209b7', .5), ('#f72585', 1)])
    for k in range(6):
        r = (T * 300 + k * 160) % 1000; cv.drawPath(circ(960, 540, r), stroke('#ff006e', 12, int(200 * (1 - r / 1000))))
    who(cv, T, 'herc', 960 + 10 * math.sin(T * 30), 1000, .55, None, dict(mouth='o', brow=1, eye_r=.4, larm=170, rarm=-170))
    who(cv, T, 'hera', 1650, 700, .4, 'HERA', dict(mouth='grin', brow=-.9), crown_=True, a=170)
    bigtext(cv, T, TS + .4, "HERA'S MADNESS", 960, 160, 100, '#ffffff')

def sc_gone(cv, T, u, d, TS, b):
    grad(cv, [('#212529', 0), ('#000000', 1)]); glow(cv, 960, 600, 600, '#6c757d', 70)
    who(cv, T, 'herc', 960, 1000, .55, None, dict(mouth='flat', brow=.9, look=(0, 1)))
    bigtext(cv, T, TS + d * .5, 'THE DARKEST DAY', 960, 200, 90, '#adb5bd')

def sc_labour_card(cv, T, u, d, TS, b, n=1, name=''):
    grad(cv, [('#d62828', 0), ('#6a040f', 1)]); glow(cv, 960, 540, 700, '#ffba08', 120)
    k = pop(T, TS + .1, .5)
    cv.save(); cv.translate(960, 420); cv.scale(k, k); draw_text(cv, f'LABOUR {n}', 0, 0, 180, '#ffffff', outline=OUT, ow=18); cv.restore()
    bigtext(cv, T, TS + .5, name, 960, 640, 110, GOLD)
    for i in range(12):
        x = 960 + (i - 5.5) * 120; fs(cv, circ(x, 860, 40), GOLD if i < n else '#6a040f', 7)

def sc_choke(cv, T, u, d, TS, b):
    grad(cv, [('#6f4518', 0), ('#3d2314', 1)]); glow(cv, 960, 500, 500, '#ffba08', 120)
    sh = 8 * math.sin(T * 30)
    lion(cv, T, 1000 + sh, 800, .85, flip=True)
    who(cv, T, 'herc', 1200, 980, .5, None, dict(mouth='grin', brow=-.9, larm=120, rarm=-120))
    stamp(cv, T, TS + .4, 'BARE HANDS', 960, 180, RED, 110)

def sc_pelt(cv, T, u, d, TS, b):
    greece(cv, T, 'gold'); glow(cv, 960, 400, 500, '#ffffff', 160)
    who(cv, T, 'herc', 960, 1000, .62, None, dict(mouth='grin', rarm=-150), pelt=True); club(cv, 760, 980, .9, -20)
    bigtext(cv, T, TS + .3, 'THE LOOK', 960, 170, 120, '#ffffff')

def sc_hydra(cv, T, u, d, TS, b, mode='heads'):
    swamp(cv, T)
    if mode == 'heads':
        n = 5 if len(b) < 2 or u < b[1] + .5 else 7
        hydra(cv, T, 1250, 760, .9, heads=n); who(cv, T, 'herc', 500, 980, .5, None, dict(mouth='o', brow=.6, rarm=-150), pelt=True)
        if len(b) > 1: bigtext(cv, T, TS + b[1] + .4, 'CUT 1 = GROW 2', 600, 220, 90, '#ffffff')
    elif mode == 'fire':
        hydra(cv, T, 1250, 760, .9, heads=5)
        who(cv, T, 'herc', 450, 980, .5, None, dict(mouth='grin', rarm=-150), pelt=True); who(cv, T, 'iolaus', 760, 980, .45, 'IOLAUS', dict(mouth='grin', rarm=-160))
        for k in range(5): cv.drawCircle(820 + 14 * math.sin(T * 11 + k), 420 - k * 22, 30 - k * 4, fill('#ff6b35' if k % 2 else '#ffd60a'))
    elif mode == 'arrows':
        grad(cv, [('#081c15', 0), ('#2d6a4f', 1)])
        for k in range(5):
            x = 600 + k * 180; cv.drawLine(x, 800, x + 60, 300, stroke('#6f4518', 12)); fs(cv, poly([(x + 60, 300), (x + 30, 360), (x + 95, 350)]), '#38b000', 6)
            cv.drawCircle(x + 64, 290, 16 + 4 * math.sin(T * 6 + k), fill('#70e000', 200))
        stamp(cv, T, TS + .4, 'REMEMBER THESE', 960, 170, '#70e000', 100)

def sc_stables(cv, T, u, d, TS, b, mode='dirty'):
    greece(cv, T, 'day')
    fs(cv, rr(500, 520, 1420, 940, 10), '#bc6c25', 9); fs(cv, poly([(460, 540), (960, 360), (1460, 540)]), '#9c6644', 9)
    k = 0 if mode == 'dirty' else clamp((u - .3) / max(d - .6, 1))
    for j in range(18): fs(cv, circ(560 + (j * 53) % 820, 900 - (j % 3) * 30, 34), '#6f4518', 0) if k < 1 and (j / 18) > k else None
    if mode == 'river':
        for r in range(2):
            p = skia.Path(); p.moveTo(-50, 950 - r * 60)
            for xx in range(0, int(W * min(1, k * 1.4)) + 1, 40): p.lineTo(xx, 950 - r * 60 + 14 * math.sin(xx / 70 + T * 5))
            cv.drawPath(p, stroke('#0077b6', 50)); cv.drawPath(p, stroke('#90e0ef', 18))
        if k > .9: stamp(cv, T, TS + d * .6, 'ONE DAY', 960, 220, '#0077b6', 120)
    else:
        for j in range(5): fs(cv, oval(600 + j * 170, 780, 80, 50), '#f8f9fa', 7)
        bigtext(cv, T, TS + .3, 'DECADES OF DIRT', 960, 220, 90, '#6f4518')

def sc_atlas(cv, T, u, d, TS, b, who_holds='atlas'):
    sky_bg(cv, T)
    holder = who_holds
    sky_slab(cv, T, 960, 330, 420)
    if holder == 'atlas':
        who(cv, T, 'atlas', 960, 1060, .62, 'ATLAS', dict(larm=170, rarm=-170, mouth='flat'))
        who(cv, T, 'herc', 1550, 980, .45, None, dict(mouth='smile'), pelt=True)
    else:
        sh = 6 * math.sin(T * 20)
        who(cv, T, 'herc', 960 + sh, 1060, .58, 'YOU', dict(larm=170, rarm=-170, mouth='flat', brow=.8), pelt=True)
        who(cv, T, 'atlas', 1580, 980, .48, 'ATLAS', dict(mouth='grin'), flip=True)

def sc_cerb(cv, T, u, d, TS, b, mode='gate'):
    underworld(cv, T)
    if mode == 'gate':
        cerberus(cv, T, 1150, 760, .9); who(cv, T, 'herc', 440, 980, .5, None, dict(mouth='flat', brow=-.6), pelt=True)
    elif mode == 'hades':
        person(cv, T, 1250, 980, .55, 'HADES', CAST['hades'], dict(mouth='flat', brow=-.4, rarm=-80), '#80ffdb'); fs(cv, rr(1150, 380, 1350, 460, 20), '#3a0ca3', 8)
        who(cv, T, 'herc', 600, 980, .5, None, dict(mouth='smile'), pelt=True)
        if len(b) > 1 or u > d * .5: stamp(cv, T, TS + d * .55, 'NO WEAPONS', 960, 220, RED, 100)
    elif mode == 'wrestle':
        sh = 10 * math.sin(T * 25)
        cerberus(cv, T, 1100 + sh, 760, .8); who(cv, T, 'herc', 760 - sh, 980, .52, None, dict(mouth='grin', brow=-.9, larm=150, rarm=-150), pelt=True)
        stamp(cv, T, TS + .3, 'BARE HANDS AGAIN', 960, 170, GOLD, 90)

def sc_shirt(cv, T, u, d, TS, b):
    fire_bg(cv, T)
    who(cv, T, 'herc', 960 + 8 * math.sin(T * 25), 1000, .58, None, dict(mouth='o', brow=1, larm=170, rarm=-170))
    for k in range(12):
        ph = (T + k / 12) % 1; cv.drawCircle(860 + (k * 23) % 200, 760 - ph * 300, 14 + 10 * (1 - ph), fill('#70e000', int(220 * (1 - ph))))
    stamp(cv, T, TS + .4, 'HYDRA POISON', 960, 170, '#70e000', 100)

def sc_rise(cv, T, u, d, TS, b):
    olympus(cv, T); k = eio(clamp(u / max(d, 1)))
    glow(cv, 960, 600 - 300 * k, 500, '#ffd60a', 200)
    who(cv, T, 'herc', 960, lerp(1200, 900, k), .55, None, dict(mouth='smile', larm=120, rarm=-120), pelt=True, a=int(120 + 135 * k))
    for j in range(16):
        a = j / 16 * 6.283 + T; cv.drawLine(960, 500 - 300 * k, 960 + math.cos(a) * 900, 500 - 300 * k + math.sin(a) * 900, stroke('#fff3b0', 6, 90))

def sc_recap(cv, T, u, d, TS, b):
    studio(cv, T)
    items = [('8 MONTHS', 'SNAKES', '#38b000'), ('AGE 18', 'A LION', '#e9a23b'), ('12 LABOURS', 'MONSTERS', RED), ('THE SKY', 'ON YOUR BACK', '#3a86ff'), ('UNDERWORLD', 'AND BACK', '#7209b7'), ('THE END', 'A GOD', GOLD)]
    step = max(.45, (d - .5) / 7)
    for i, (a_, b_, c) in enumerate(items):
        k = pop(T, TS + .3 + i * step)
        if k <= 0: continue
        x = 330 + (i % 3) * 630; y = 330 + (i // 3) * 330
        cv.save(); cv.translate(x, y); cv.scale(k, k); fs(cv, rr(-270, -120, 270, 120, 30), c, 10)
        draw_text(cv, a_, 0, -14, 64, '#ffffff', outline=OUT, ow=10); draw_text(cv, b_, 0, 70, 50, '#1b1b1f'); cv.restore()

def sc_ask(cv, T, u, d, TS, b):
    olympus(cv, T); who(cv, T, 'herc', 960, 1000, .55, None, dict(mouth='grin', rarm=-150), pelt=True)
    card(cv, T, TS + .3, 'WHICH LABOUR WOULD YOU FAIL?', 960, 150, GOLD, size=70)
    if len(b) > 1: card(cv, T, TS + b[1] + .2, 'WHO SHOULD YOU BE BORN AS NEXT?', 960, 320, '#d62828', '#ffffff', size=60)

# ------------------------------------------------------------ shot list
SH = [
 (0, 'hook', {}), (1, 'promise', {}), (3, 'title', {}),
 (4, *C('day', [], [(0, 'big', 'THEBES, ANCIENT GREECE', 960, 200, '#ffffff', 90)], cols=True)),
 (5, *C('day', [('alcmene', 700, 980, .55, P(label='MOM: ALCMENE', pose=dict(mouth='smile'))), ('amph', 1220, 980, .55, P(label='"DAD": AMPHITRYON', flip=True, pose=dict(mouth='smile')))])),
 (6, *C('olympus', [('zeus', 960, 1000, .62, P(label='ZEUS', bolt=True, pose=dict(mouth='grin', rarm=-140)))], [(0, 'stamp', 'YOUR REAL DAD', 960, 180, GOLD, 100)], fx=[('bolt', 1500)])),
 (7, *C('olympus', [('hera', 960, 1000, .62, P(label='HERA', crown=True, pose=dict(mouth='flat', brow=-1)))], [(0, 'stamp', 'FURIOUS', 960, 180, '#7209b7', 120)])),
 (8, *C('olympus', [('hera', 700, 1000, .55, P(crown=True, pose=dict(mouth='grin', brow=-1))), ('zeus', 1260, 1000, .5, P(flip=True, pose=dict(mouth='o')))], [(0, 'big', 'SHE PUNISHES YOU', 960, 180, '#ffffff', 90)])),
 (9, *C('palace', [('zeus', 960, 1000, .55, P(pose=dict(rarm=-140, mouth='grin')))], [(0, 'card', 'NEXT BOY BORN = KING', 960, 130, GOLD, 76)])),
 (10, *C('palace', [('athena', 960, 980, .5, P(label='GODDESS OF CHILDBIRTH', lc='#ffffff', pose=dict(mouth='grin', larm=40, rarm=-40)))], [(0, 'card', 'FINGERS CROSSED. LITERALLY.', 960, 130, '#7209b7', 70)])),
 (11, *C('palace', [('eury', 960, 980, .35, P(label='COUSIN EURYSTHEUS', crown=True, pose=dict(mouth='o', eye_r=1.2)))], [(0, 'stamp', 'BORN FIRST', 960, 180, RED, 110), (1, 'card', 'YOUR FUTURE BOSS', 960, 330, GOLD, 66)])),
 (13, 'baby', dict(txt='YOU + TWIN IPHICLES', twin=True)),
 (14, *C('day', [], [(0, 'big', 'DAY ONE:', 960, 380, '#ffffff', 120), (0, 'stamp', 'KINGDOM LOST', 960, 600, RED, 120)])),
 (15, 'baby', dict(txt='ONE MORE STORY', with_mom=False)),
 (16, *C('day', [('alcmene', 700, 980, .5, P(pose=dict(mouth='flat', brow=.8)))], [(0, 'card', 'LEFT IN A FIELD', 1200, 140, GOLD, 72)])),
 (17, *C('olympus', [('athena', 600, 1000, .5, P(label='ATHENA', pose=dict(mouth='smile'))), ('hera', 1300, 1000, .55, P(label='HERA', crown=True, flip=True, pose=dict(mouth='smile')))], [(1, 'stamp', "SHE DOESN'T KNOW", 960, 180, RED, 90)])),
 (18, *C('sky', [('hera', 600, 1050, .5, P(crown=True, pose=dict(mouth='o', brow=.9)))], [(1, 'big', 'THE MILKY WAY', 1300, 200, '#ffffff', 100)], fx=[('milky', 0)])),
 (20, *C('olympus', [('hera', 960, 1000, .6, P(crown=True, pose=dict(mouth='flat', brow=-1)))], [(0, 'card', 'ENEMY FOR LIFE', 960, 150, '#7209b7', 80)])),
 (21, 'snakes', dict(mode='attack')), (24, 'snakes', dict(mode='scream')), (25, 'snakes', dict(mode='squeeze')), (26, 'snakes', dict(mode='found')),
 (27, *C('delphi', [('linus', 960, 1000, .55, P(label='THE PROPHET', pose=dict(mouth='o', rarm=-150)))], [(0, 'card', 'KILLS MONSTERS', 520, 300, RED, 60), (1, 'card', 'SUFFERS MOST', 1400, 300, '#7209b7', 60), (1, 'card', 'LIVES WITH GODS', 960, 160, GOLD, 64)])),
 (29, *C('day', [('herc', 960, 980, .3, P(pose=dict(mouth='grin', larm=160, rarm=-160)))], [(0, 'stamp', 'NOT A NORMAL CHILD', 960, 200, GOLD, 100)])),
 (30, *C('day', [('herc', 960, 980, .38, P(pose=dict(mouth='smile')))], [(0, 'big', 'THE BEST TEACHERS', 960, 200, '#ffffff', 100)], cols=True)),
 (32, *C('day', [('amph', 400, 980, .45, P(label='CHARIOT', pose=dict(rarm=-90))), ('greek', 960, 980, .45, P(label='WRESTLING', pose=dict(larm=150, rarm=-150))), ('king', 1520, 980, .45, P(label='ARCHERY', pose=dict(rarm=-90)))])),
 (33, 'linus', {}),
 (37, *C('palace', [('herc', 700, 980, .42, P(pose=dict(mouth='flat', brow=.6))), ('king', 1250, 980, .5, P(label='THE JUDGES', flip=True))], [(0, 'card', 'ON TRIAL', 960, 120, RED, 86), (0, 'stamp', 'SET FREE', 960, 300, '#38b000', 90)])),
 (38, *C('gold', [('herc', 960, 980, .5, P(pose=dict(mouth='flat')))], [(0, 'card', 'SENT TO THE CATTLE', 960, 130, GOLD, 76)], fx=[('bull', 400, 880, .4), ('bull', 1520, 900, .35)])),
 (39, *C('gold', [('herc', 960, 1000, .62, P(pose=dict(mouth='grin', larm=150, rarm=-150)))], [(0, 'stamp', 'STRONGEST MAN ALIVE', 960, 180, RED, 90)])),
 (40, *C('day', [('herc', 560, 980, .5, P(label='YOU (18)', pose=dict(mouth='flat', brow=-.6)))], [(0, 'big', 'A LION PROBLEM', 1200, 200, '#ffffff', 90)], fx=[('lion', 1350, 820, .55, True)])),
 (43, *C('gold', [('herc', 960, 980, .55, P(pose=dict(mouth='grin', rarm=-150)))], [(0, 'stamp', 'FIRST KILL', 960, 180, GOLD, 110), (1, 'card', 'EVERYONE KNOWS YOUR NAME', 960, 340, '#ffffff', 64)])),
 (45, 'crossroads', {}),
 (49, *C('gold', [('herc', 960, 980, .5, P(pose=dict(mouth='flat')))], [(0, 'big', 'CAREFUL WHAT YOU CHOOSE', 960, 200, '#ffffff', 90)])),
 (50, *C('day', [('king', 1450, 980, .5, P(label='GREEDY KING', crown=True, pose=dict(mouth='grin', rarm=-100)))], [(1, 'card', 'PAY US EVERY YEAR', 700, 200, RED, 70)], cols=True)),
 (52, *C('day', [('herc', 960, 980, .55, P(pose=dict(mouth='grin', rarm=-160)))], [(0, 'stamp', 'NOPE', 960, 200, RED, 140), (1, 'big', 'WAR. YOU WIN.', 960, 400, GOLD, 100)])),
 (54, *C('palace', [('herc', 760, 980, .5, P(pose=dict(mouth='grin'))), ('megara', 1160, 980, .5, P(label='MEGARA', flip=True, pose=dict(mouth='grin')))], [(0, 'card', 'A WEDDING', 960, 130, '#ef476f', 80)])),
 (55, *C('day', [('herc', 760, 980, .5, P(pose=dict(mouth='grin'))), ('megara', 1160, 980, .5, P(flip=True, pose=dict(mouth='grin')))], [(0, 'big', 'LIFE IS GOOD', 960, 200, '#ffffff', 110)])),
 (57, *C('olympus', [('hera', 960, 1000, .6, P(crown=True, pose=dict(mouth='grin', brow=-1)))], [(0, 'stamp', 'OTHER PLANS', 960, 180, '#7209b7', 120)])),
 (58, 'madness', {}), (60, 'gone', {}),
 (63, *C('delphi', [('herc', 960, 1000, .55, P(pose=dict(mouth='flat', brow=.7)))], [(0, 'card', 'THE ORACLE AT DELPHI', 960, 120, '#e0aaff', 76)])),
 (65, *C('palace', [('eury', 1300, 980, .45, P(label='EURYSTHEUS', crown=True, pose=dict(mouth='grin', brow=-.6))), ('herc', 640, 980, .5, P(pose=dict(mouth='flat', brow=.6)))], [(0, 'card', 'SERVE HIM 12 YEARS', 960, 130, GOLD, 76), (1, 'stamp', 'THEN: IMMORTAL', 960, 300, '#38b000', 90)])),
 (67, *C('palace', [('eury', 760, 980, .45, P(crown=True, pose=dict(mouth='grin'))), ('hera', 1200, 980, .5, P(crown=True, pose=dict(mouth='grin', brow=-1)))], [(0, 'big', 'DESIGNED TO KILL YOU', 960, 200, '#ffffff', 90), (1, 'stamp', 'THE 12 LABOURS', 960, 380, RED, 110)])),
 (69, 'labour', dict(n=1, name='THE NEMEAN LION')),
 (70, *C('gold', [], [(0, 'stamp', 'NOTHING CUTS IT', 960, 180, RED, 100)], fx=[('lion', 1000, 760, .8)])),
 (71, 'choke', {}),
 (72, *C('gold', [('herc', 760, 980, .5, P(pose=dict(mouth='flat', brow=.6)))], [(0, 'big', 'HOW DO YOU SKIN IT?', 960, 200, '#ffffff', 90), (1, 'stamp', 'ITS OWN CLAWS', 960, 380, GOLD, 100)])),
 (74, 'pelt', {}),
 (75, *C('day', [('herc', 560, 980, .5, P(pelt=True, pose=dict(mouth='grin')))], [(0, 'big', 'YOUR BOSS HIDES IN A JAR', 960, 180, '#ffffff', 80)], fx=[('jar', 1350, 720, .9)], cols=False)),
 (76, 'labour', dict(n=2, name='THE HYDRA')), (77, 'hydra', dict(mode='heads')), (79, 'hydra', dict(mode='fire')),
 (81, *C('swamp', [('herc', 700, 980, .5, P(pelt=True, pose=dict(mouth='grin', larm=150, rarm=-150)))], [(0, 'card', 'LAST HEAD: UNDER A ROCK', 960, 130, GOLD, 70)])),
 (82, 'hydra', dict(mode='arrows')),
 (83, *C('palace', [('eury', 960, 980, .5, P(crown=True, pose=dict(mouth='grin', rarm=-120)))], [(0, 'stamp', "DOESN'T COUNT", 960, 200, RED, 110), (0, 'card', 'YOU HAD HELP', 960, 380, '#ffffff', 70)])),
 (84, 'labour', dict(n=3, name='THE GOLDEN DEER')),
 (85, *C('day', [('herc', 400, 980, .45, P(pelt=True, pose=dict(mouth='o', larm=60, rarm=-60)))], [(0, 'card', 'A WHOLE YEAR', 960, 130, GOLD, 80)], fx=[('deer', 900, 860, .6, True)])),
 (86, *C('snow', [('herc', 500, 980, .45, P(pelt=True, pose=dict(mouth='grin', rarm=-150)))], [(0, 'card', 'LABOUR 4: THE BOAR', 960, 130, RED, 80)], fx=[('boar', 1250, 860, .6)])),
 (87, *C('day', [('herc', 600, 980, .5, P(pelt=True, pose=dict(larm=170, rarm=-170, mouth='grin')))], [(0, 'big', 'BACK IN THE JAR', 1250, 200, '#ffffff', 90)], fx=[('jar', 1350, 720, .9)])),
 (88, 'labour', dict(n=5, name='THE STABLES')), (89, 'stables', dict(mode='dirty')), (90, 'stables', dict(mode='river')),
 (91, *C('palace', [('eury', 960, 980, .5, P(crown=True, pose=dict(mouth='grin', rarm=-120)))], [(0, 'stamp', "ALSO DOESN'T COUNT", 960, 200, RED, 100), (1, 'big', '10 LABOURS BECAME 12', 960, 400, GOLD, 90)])),
 (93, *C('swamp', [('herc', 500, 980, .5, P(pelt=True, pose=dict(rarm=-160, mouth='grin')))], [(0, 'card', 'LABOUR 6: BRONZE BIRDS', 960, 120, '#cd9777', 76)], fx=[('birds', 0, 300, .6)])),
 (95, *C('day', [('herc', 560, 980, .5, P(pelt=True, pose=dict(larm=150, rarm=-150, mouth='grin')))], [(0, 'card', 'LABOUR 7: THE CRETAN BULL', 960, 120, GOLD, 76)], fx=[('bull', 1250, 860, .7)])),
 (96, *C('night', [('king', 520, 980, .5, P(label='DIOMEDES', crown=True, pose=dict(mouth='grin', brow=-.8)))], [(0, 'card', 'LABOUR 8: MAN-EATING HORSES', 960, 120, RED, 70)], fx=[('horse', 1250, 820, .6, True), ('horse', 1600, 860, .5, True)])),
 (98, *C('day', [('queen', 1250, 980, .55, P(label='HIPPOLYTA', crown=True, pose=dict(mouth='smile', rarm=-80))), ('herc', 660, 980, .5, P(pelt=True, pose=dict(mouth='smile')))], [(0, 'card', 'LABOUR 9: THE BELT', 960, 120, GOLD, 76), (0, 'stamp', 'SHE SAYS YES', 960, 300, '#38b000', 80)])),
 (99, *C('day', [('hera', 1250, 980, .5, P(label='"AN AMAZON"', pose=dict(mouth='grin', brow=-1), crown=True)), ('herc', 660, 980, .5, P(pelt=True, pose=dict(mouth='o', brow=.8)))], [(0, 'card', 'HERA IN DISGUISE', 960, 120, '#7209b7', 76), (1, 'stamp', 'BATTLE', 960, 320, RED, 110)])),
 (101, *C('olympus', [('hera', 960, 1000, .6, P(crown=True, pose=dict(mouth='grin', brow=-1)))], [(0, 'big', 'ALWAYS HERA', 960, 180, '#7209b7', 110)])),
 (102, 'labour', dict(n=10, name="GERYON'S CATTLE")),
 (103, *C('gold', [('herc', 960, 1000, .55, P(pelt=True, pose=dict(rarm=-170, mouth='flat', brow=-.8)))], [(0, 'big', 'SHOOTING THE SUN', 960, 180, '#ffffff', 100)])),
 (104, *C('day', [('herc', 960, 760, .32, P(pelt=True, pose=dict(mouth='grin')))], [(0, 'card', 'A GOLDEN CUP BOAT', 960, 130, GOLD, 76)], fx=[('cup', 960, 820, .9)])),
 (105, *C('gold', [('herc', 560, 980, .5, P(pelt=True, pose=dict(mouth='grin', rarm=-150)))], [(0, 'stamp', 'CATTLE STOLEN', 1250, 200, GOLD, 100)], fx=[('bull', 1300, 880, .4), ('bull', 1600, 900, .35)])),
 (106, 'labour', dict(n=11, name='THE GOLDEN APPLES')), (107, 'atlas', dict(who_holds='atlas')),
 (108, *C('sky', [('atlas', 1300, 1000, .55, P(label='ATLAS', pose=dict(mouth='grin', rarm=-100))), ('herc', 620, 980, .5, P(pelt=True))], [(0, 'card', '"HOLD THIS FOR ME"', 960, 130, GOLD, 76)])),
 (109, 'atlas', dict(who_holds='herc')),
 (110, *C('sky', [('atlas', 1400, 980, .5, P(label='ATLAS', pose=dict(mouth='grin', brow=-.8), flip=True))], [(0, 'big', '"KEEP HOLDING IT. FOREVER."', 760, 200, '#ffffff', 70)], fx=[('apples', 1300, 560, .9)])),
 (111, 'atlas', dict(who_holds='herc')),
 (112, *C('sky', [('atlas', 960, 1060, .6, P(label='ATLAS', pose=dict(larm=170, rarm=-170, mouth='o', brow=.9))), ('herc', 1600, 980, .45, P(pelt=True, pose=dict(mouth='grin')))], [(0, 'stamp', 'TRICKED', 960, 180, GOLD, 120)], fx=[('sky', 960, 330, 420), ('apples', 1520, 560, .8)])),
 (114, 'labour', dict(n=12, name='CERBERUS')), (115, 'cerb', dict(mode='gate')),
 (116, *C('under', [('herc', 960, 980, .55, P(pelt=True, pose=dict(mouth='flat', brow=-.6)))], [(0, 'big', 'WALKING IN ALIVE', 960, 200, '#80ffdb', 100)])),
 (117, 'cerb', dict(mode='hades')), (118, 'cerb', dict(mode='wrestle')),
 (119, *C('palace', [('herc', 560, 980, .5, P(pelt=True, pose=dict(mouth='grin')))], [(0, 'big', '"TAKE IT BACK!"', 1250, 200, '#ffffff', 96)], fx=[('jar', 1400, 720, .9), ('cerberus', 860, 820, .4)])),
 (120, *C('gold', [('herc', 960, 1000, .6, P(pelt=True, pose=dict(mouth='grin', larm=160, rarm=-160)))], [(0, 'stamp', 'FREE', 960, 200, '#38b000', 160)])),
 (121, *C('day', [('herc', 960, 980, .55, P(pelt=True, pose=dict(mouth='flat')))], [(0, 'big', 'PEACE DOES NOT LAST', 960, 200, '#ffffff', 90)])),
 (122, *C('day', [('herc', 960, 760, .32, P(pelt=True, pose=dict(mouth='grin'))), ('greek', 760, 760, .3), ('iolaus', 1160, 760, .3)], [(0, 'card', 'THE ARGONAUTS', 960, 130, GOLD, 80)], fx=[('cup', 960, 820, .9)])),
 (123, *C('palace', [('queen', 1300, 980, .55, P(label='QUEEN OMPHALE', crown=True, pelt=True, pose=dict(mouth='grin'))), ('herc', 640, 980, .5, P(pose=dict(mouth='flat', brow=.8)))], [(0, 'card', 'SOLD AS A SLAVE', 960, 130, RED, 76)])),
 (125, *C('palace', [('herc', 960, 980, .55, P(pose=dict(mouth='flat', brow=.9)))], [(0, 'big', 'CHORES. IN A DRESS.', 960, 200, '#ff70a6', 100)])),
 (126, *C('day', [('herc', 760, 980, .5, P(pelt=True, pose=dict(mouth='grin'))), ('deianira', 1160, 980, .5, P(label='DEIANIRA', flip=True, pose=dict(mouth='grin')))], [(0, 'card', 'MARRIED AGAIN', 960, 130, '#ff70a6', 76)])),
 (127, *C('day', [('herc', 400, 980, .45, P(pelt=True)), ('deianira', 1300, 760, .35, P(pose=dict(mouth='o')))], [(0, 'card', 'NESSUS THE CENTAUR', 960, 120, GOLD, 76)], fx=[('centaur', 1100, 860, .45)])),
 (129, *C('day', [('herc', 500, 980, .5, P(pelt=True, pose=dict(rarm=-170, mouth='flat', brow=-.9)))], [(0, 'stamp', 'HYDRA ARROW', 1250, 200, '#70e000', 100)], fx=[('centaur', 1350, 860, .45)])),
 (130, *C('night', [('deianira', 760, 980, .5, P(pose=dict(mouth='o')))], [(0, 'card', '"KEEP MY BLOOD..."', 1250, 200, RED, 70), (2, 'stamp', 'A LIE', 1250, 400, RED, 110)], fx=[('centaur', 1300, 900, .4)])),
 (133, *C('night', [('deianira', 960, 980, .55, P(pose=dict(mouth='flat', brow=.8)))], [(0, 'card', 'A RUMOR', 960, 130, '#ff70a6', 76), (1, 'big', 'THE SHIRT GIFT', 960, 300, '#ffffff', 86)])),
 (135, 'shirt', {}),
 (137, *C('swamp', [], [(0, 'big', 'THE HYDRA WINS', 960, 300, '#70e000', 120), (0, 'card', 'DECADES LATER', 960, 520, '#ffffff', 76)], fx=[('hydra', 960, 900, .6)])),
 (138, *C('night', [('deianira', 960, 980, .55, P(pose=dict(mouth='o', brow=.9)))], [])),
 (139, *C('day', [('herc', 960, 980, .5, P(pelt=True, pose=dict(mouth='flat', brow=.7)))], [(0, 'card', 'MOUNT OETA', 960, 130, GOLD, 80)])),
 (140, *C('gold', [('herc', 960, 760, .3, P(pelt=True, pose=dict(mouth='flat', blink=1)))], [(0, 'card', 'A FUNERAL PYRE', 960, 130, RED, 80)], fx=[('pyre', 960, 900, 1.1)])),
 (142, *C('gold', [('phil', 500, 980, .45, P(label='PHILOCTETES', pose=dict(rarm=-120, mouth='flat')))], [(1, 'card', 'GETS YOUR BOW', 960, 130, GOLD, 76)], fx=[('pyre', 1100, 900, 1.0, 0)])),
 (144, *C('fire', [], [(0, 'stamp', 'THUNDER', 960, 220, '#ffffff', 140)], fx=[('pyre', 960, 940, 1.2, 0), ('bolt', 960)])),
 (145, 'rise', {}),
 (147, *C('olympus', [('hera', 760, 1000, .55, P(crown=True, pose=dict(mouth='smile'))), ('herc', 1160, 1000, .55, P(pelt=True, flip=True, pose=dict(mouth='smile')))], [(0, 'stamp', 'PEACE WITH HERA', 960, 180, GOLD, 100)])),
 (148, *C('olympus', [('herc', 760, 1000, .55, P(pelt=True, pose=dict(mouth='grin'))), ('athena', 1160, 1000, .5, P(label='HEBE', pose=dict(mouth='grin'), flip=True))], [(0, 'card', 'MARRIED TO A GODDESS', 960, 130, '#ff70a6', 76)])),
 (149, *C('olympus', [('herc', 960, 1000, .62, P(pelt=True, crown=True, pose=dict(mouth='grin', larm=150, rarm=-150)))], [(0, 'big', 'TOO LATE TO BE KING.', 960, 170, '#ffffff', 80), (0, 'stamp', 'NOW A GOD', 960, 330, GOLD, 120)])),
 (150, *C('day', [], [(0, 'card', 'GREEKS: HERACLES', 960, 300, '#ffffff', 90), (0, 'card', 'ROMANS: HERCULES', 960, 480, GOLD, 90), (1, 'stamp', '"GLORY OF HERA"', 960, 700, '#7209b7', 90)], cols=True)),
 (152, 'title', {}), (153, 'recap', {}), (155, 'ask', {}),
]
SCN = dict(compose=sc_compose, hook=sc_hook, promise=sc_promise, title=sc_title, baby=sc_baby, snakes=sc_snakes, linus=sc_linus, crossroads=sc_crossroads,
           madness=sc_madness, gone=sc_gone, labour=sc_labour_card, choke=sc_choke, pelt=sc_pelt, hydra=sc_hydra, stables=sc_stables, atlas=sc_atlas, cerb=sc_cerb,
           shirt=sc_shirt, rise=sc_rise, recap=sc_recap, ask=sc_ask)
CHN = {'AGE0': 'AGE 0', 'AGE0B': 'AGE 0: THE MILK', 'AGE1': 'AGE 8 MONTHS', 'AGE7': 'AGE 7-15', 'AGE18': 'AGE 18', 'AGE20': 'AGE 20s', 'MAD': 'THE MADNESS',
       'L1': 'LABOUR 1', 'L2': 'LABOUR 2', 'L3': 'LABOURS 3-4', 'L5': 'LABOUR 5', 'L6': 'LABOURS 6-9', 'L10': 'LABOUR 10', 'L11': 'LABOUR 11', 'L12': 'LABOUR 12',
       'AFTER': 'AFTER THE LABOURS', 'NESSUS': 'THE CENTAUR', 'PYRE': 'THE PYRE', 'GOD': 'BECOMING A GOD', 'END': 'BEFORE YOU GO'}
BADGE = {'HOOK': 'AGE 0', 'AGE0': 'AGE 0', 'AGE0B': 'AGE 0', 'AGE1': '8 MONTHS', 'AGE7': 'AGE 12', 'AGE18': 'AGE 18', 'AGE20': 'AGE 20', 'MAD': 'AGE 25?',
         'L1': '1 / 12', 'L2': '2 / 12', 'L3': '4 / 12', 'L5': '5 / 12', 'L6': '9 / 12', 'L10': '10 / 12', 'L11': '11 / 12', 'L12': '12 / 12', 'AFTER': 'FREE', 'NESSUS': 'LATER', 'PYRE': 'THE END', 'GOD': 'GOD', 'END': ''}
BADGE['MAD'] = 'YEARS LATER'
CAPFIX = {'Alk-mee-nee': 'Alcmene', 'Am-fit-ree-on': 'Amphitryon', 'Your-iss-thee-us': 'Eurystheus', 'If-ih-kleez': 'Iphicles', 'Kith-air-on': 'Cithaeron', 'Meg-ah-ra': 'Megara',
          'Eye-oh-lay-us': 'Iolaus', 'Aw-jee-as': 'Augeas', 'Dye-oh-mee-deez': 'Diomedes', 'Hip-pol-ih-ta': 'Hippolyta', 'Jeer-ee-on': 'Geryon', 'Hes-per-ih-deez': 'Hesperides',
          'Sir-ber-us': 'Cerberus', 'Om-fah-lee': 'Omphale', 'Day-ah-nye-ra': 'Deianira', 'Ness-us': 'Nessus', 'Ee-ta': 'Oeta', 'Fill-ok-tee-teez': 'Philoctetes',
          'Hee-bee': 'Hebe', 'Hair-ah-kleez': 'Heracles', 'Theebz': 'Thebes'}

class HercVideo(Video2):
    def frame(self, cv, T):
        super().frame(cv, T)
        i = max([j for j in range(len(self.L)) if self.LST[j] - .3 <= T] or [0]); lab = BADGE.get(self.L[i]['ch'].split()[0], '')
        if lab:
            w = F.text_w(lab, 60) + 60
            cv.save(); cv.translate(W - 40 - w, 36); fs(cv, rr(0, 0, w, 92, 28), '#ffffff', 9); draw_text(cv, lab, w / 2, 68, 60, '#d62828'); cv.restore()

V = HercVideo(HERE, SH, SCN, CHN, CAPFIX, motes='#fff3b0')
if __name__ == '__main__': V.main()
