"""Dune: Part Three Ending Explained - vivid v2 style (60 fps, camera moves, crossfades). Own generic characters only."""
import sys, os, math, random
sys.path.insert(0, '/home/claude/lf')
from frame import *
HERE = os.path.dirname(os.path.abspath(__file__))

CAST = dict(
    paul=dict(jacket='#1b263b', cuff='#0d1b2a', hair='curly', hair_c='#2b1d14', shirt='#415a77', pants='#0d1b2a'),
    emperor=dict(jacket='#1b1b1f', cuff='#d4af37', hair='curly', hair_c='#2b1d14', shirt='#d4af37', pants='#1b1b1f'),
    chani=dict(jacket='#9c6644', cuff='#7f5539', hair='curly', hair_c='#3d2314', shirt='#ddb892', pants='#7f5539'),
    leto=dict(jacket='#bc6c25', cuff='#99582a', hair='curly', hair_c='#2b1d14', shirt='#fefae0'),
    ghanima=dict(jacket='#dda15e', cuff='#bc6c25', hair='bun', hair_c='#2b1d14', shirt='#fefae0'),
    alia=dict(jacket='#1b1b1f', cuff='#9d0208', hair='bun', hair_c='#1b1b1f', shirt='#9d0208'),
    irulan=dict(jacket='#e9c46a', cuff='#c9a227', hair='bun', hair_c='#f1e3a0', shirt='#fff3b0'),
    stilgar=dict(jacket='#6b4226', cuff='#4a2c1a', hair='fringe', hair_c='#5c5c5c', mustache='#5c5c5c'),
    scytale=dict(jacket='#5a189a', cuff='#3c096c', hair='slick', hair_c='#1b1b1f', shirt='#c77dff'),
    hayt=dict(jacket='#2a9d8f', cuff='#21867a', hair='slick', hair_c='#1b1b1f', mustache='#1b1b1f'),
    mohiam=dict(jacket='#1b1b1f', cuff='#3a3a3a', hair='bun', hair_c='#adb5bd'),
    jessica=dict(jacket='#3c096c', cuff='#240046', hair='bun', hair_c='#9c6644'),
    fremen=dict(jacket='#a68a64', cuff='#7f5539', hair='cap', hair_c='#7f5539'),
)
BLUE_SCARF = '#3a86ff'

# ------------------------------------------------------------ figures
def who(cv, T, w, x, y, s=.55, label=None, pose=None, flip=False, a=255, lc=GOLD, blind=False, scarf=False, neck_scarf=False):
    st = CAST[w]
    po = dict(pose or {})
    if blind or scarf: po.setdefault('blink', 1)
    person(cv, T, x, y, s, label, st, po, lc, flip, a)
    if blind or scarf or neck_scarf:
        if a < 255: cv.saveLayerAlpha(None, int(a))
        cv.save(); cv.translate(x, y); cv.scale(-s if flip else s, s)
        if blind and not scarf:
            for sx in (-1, 1): fs(cv, circ(sx * 64, -852, 40), '#1b1b1f', 6)
        if scarf:
            fs(cv, rr(-178, -912, 178, -800, 40), BLUE_SCARF, 9)
            p = skia.Path(); p.moveTo(170, -860); p.quadTo(260 + 20 * math.sin(T * 3), -780, 230 + 30 * math.sin(T * 2.4), -640); cv.drawPath(p, stroke(OUT, 44)); cv.drawPath(p, stroke(BLUE_SCARF, 28))
        if neck_scarf:
            fs(cv, rr(-150, -660, 150, -590, 30), BLUE_SCARF, 8)
        cv.restore()
        if a < 255: cv.restore()

def shifter(cv, T, x, y, s, w_from, w_to, k, label=None):
    """Face Dancer morph: cross-dissolve two looks with purple ripples."""
    if k < 1: who(cv, T, w_from, x, y, s, None, dict(mouth='flat'), a=int(255 * (1 - k)))
    if k > 0: who(cv, T, w_to, x, y, s, None, dict(mouth='flat'), a=int(255 * k))
    if 0 < k < 1:
        for j in range(3):
            r = (100 + 400 * ((k + j / 3) % 1)) * s / .55
            cv.drawPath(oval(x, y - 840 * s, r, r * 1.1), stroke('#c77dff', 10, int(220 * (1 - (k + j / 3) % 1))))
    if label: draw_text(cv, label, x, y - 1075 * s, max(34, 56 * s), '#c77dff', outline=OUT, ow=10)

# ------------------------------------------------------------ vivid backgrounds
def grad(cv, stops, y0=0, y1=H):
    cols = [col(c) for c, _ in stops]; pos = [p for _, p in stops]
    cv.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, y0), (0, y1)], cols, pos)))

def glow(cv, x, y, r, c, a=160):
    cv.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial((x, y), r, [col(c, a), col(c, 0)])))

def dune_layer(cv, T, y, amp, c, speed, seed, oc=None):
    p = skia.Path(); p.moveTo(-50, H + 50); rnd = random.Random(seed)
    ph = [rnd.random() * 6 for _ in range(3)]
    for k in range(0, W + 101, 40):
        x = k; yy = y + amp * (math.sin(x / 260 + ph[0] + T * speed) * .6 + math.sin(x / 140 + ph[1]) * .3 + math.sin(x / 520 + ph[2]) * .5)
        p.lineTo(x, yy)
    p.lineTo(W + 50, H + 50); p.close(); cv.drawPath(p, fill(c))
    if oc: cv.drawPath(p, stroke(oc, 5, 120))

def sand(cv, T, mood='day', sun=(1500, 300)):
    if mood == 'day':
        grad(cv, [('#ff9e00', 0), ('#ffd166', .45), ('#ffe8a3', 1)]); glow(cv, sun[0], sun[1], 520, '#fff3b0', 230)
        cv.drawPath(circ(sun[0], sun[1], 110), fill('#fffbe6'))
        dune_layer(cv, T, 640, 60, '#f4a259', .05, 1); dune_layer(cv, T, 760, 70, '#e76f51', .08, 2); dune_layer(cv, T, 900, 60, '#d1495b', .12, 3)
    elif mood == 'low':      # sunset: 'so beautiful when the sun is low'
        grad(cv, [('#3a0ca3', 0), ('#f72585', .45), ('#ff9e00', .8), ('#ffd166', 1)]); glow(cv, sun[0], sun[1] + 260, 620, '#ffb703', 220)
        cv.drawPath(circ(sun[0], sun[1] + 300, 140), fill('#ffdd00'))
        dune_layer(cv, T, 700, 55, '#b5179e', .04, 4); dune_layer(cv, T, 820, 60, '#7209b7', .07, 5); dune_layer(cv, T, 940, 50, '#3a0ca3', .1, 6)
    elif mood == 'night':
        grad(cv, [('#03045e', 0), ('#0077b6', .7), ('#48cae4', 1)]); stars(cv, T, 120, 3)
        cv.drawPath(circ(1550, 220, 70), fill('#f1faee')); glow(cv, 1550, 220, 300, '#caf0f8', 120)
        dune_layer(cv, T, 720, 60, '#023e8a', .04, 7); dune_layer(cv, T, 860, 55, '#03045e', .08, 8)
    elif mood == 'storm':
        grad(cv, [('#9d0208', 0), ('#dc2f02', .5), ('#f48c06', 1)])
        for k in range(40):
            ph = (T * .5 + k * .071) % 1; cv.drawLine((k * 97 + T * 400) % W, ph * H, (k * 97 + T * 400) % W - 120, ph * H + 30, stroke('#ffba08', 4, 120))
        dune_layer(cv, T, 800, 70, '#6a040f', .15, 9)

def stars(cv, T, n=120, seed=2):
    rnd = random.Random(seed)
    for k in range(n):
        tw = .6 + .4 * math.sin(T * 2 + k)
        cv.drawCircle(rnd.random() * W, rnd.random() * H * .8, rnd.random() * 2.5 + 1.2, fill('#ffffff', int(200 * tw)))

def throne(cv, T, mood='gold'):
    grad(cv, [('#1b1b1f', 0), ('#3d2b1f', .6), ('#7f5539', 1)])
    for i, x in enumerate((180, 480, 1440, 1740)):
        fs(cv, rr(x - 60, 80, x + 60, 960, 10), '#2b2118', 8); glow(cv, x, 300, 160, '#ffb703', 70)
        fs(cv, poly([(x - 30, 240), (x, 160 + 10 * math.sin(T * 6 + i)), (x + 30, 240)]), '#ffb703', 0)
    fs(cv, rr(-40, 900, W + 40, 1200, 0), '#4a3424', 0)
    fs(cv, rr(760, 300, 1160, 900, 40), '#d4af37', 10); fs(cv, rr(810, 360, 1110, 900, 26), '#9d0208', 6)

def space_v(cv, T, c1='#10002b', c2='#3c096c'):
    grad(cv, [(c1, 0), (c2, 1)]); stars(cv, T, 160, 11); glow(cv, 400, 300, 600, '#7209b7', 90); glow(cv, 1600, 800, 600, '#f72585', 60)

def vision(cv, T):
    grad(cv, [('#03045e', 0), ('#7209b7', .6), ('#f72585', 1)]); stars(cv, T, 60, 5)
    for k in range(6):
        r = (T * 120 + k * 180) % 1100; cv.drawPath(circ(960, 540, r), stroke('#4cc9f0', 6, int(160 * (1 - r / 1100))))

def studio(cv, T):
    grad(cv, [('#3a0ca3', 0), ('#240046', .6), ('#10002b', 1)]); glow(cv, 1500, 250, 700, '#f72585', 110); glow(cv, 300, 900, 700, '#4cc9f0', 90); stars(cv, T, 50, 8)

def arrakis_planet(cv, T, x, y, r, a=255):
    cv.saveLayerAlpha(None, a)
    glow(cv, x, y, r * 1.6, '#ff9e00', 120)
    cv.drawPath(circ(x, y, r), skia.Paint(Shader=skia.GradientShader.MakeRadial((x - r * .4, y - r * .4), r * 1.6, [col('#ffd166'), col('#e76f51'), col('#9d0208')]), AntiAlias=True))
    for k in range(5):
        a0 = T * 6 + k * 70; cv.drawArc(skia.Rect.MakeLTRB(x - r * (.3 + k * .13), y - r * (.2 + k * .1), x + r * (.3 + k * .13), y + r * (.2 + k * .1)), a0, 80, False, stroke('#9c6644', 8, 150))
    cv.drawPath(circ(x, y, r), stroke(OUT, 8)); cv.restore()

def big_worm(cv, T, x, y, s, rise=1.0, open_=1.0, flip=False):
    """Vivid sandworm: segmented body arcing out of the sand, ringed mouth with teeth."""
    cv.save(); cv.translate(x, y); cv.scale(-s if flip else s, s)
    n = 9
    for i in range(n, -1, -1):
        t = i / n; px = -520 + 520 * t; py = 260 - 520 * math.sin(t * math.pi * .55) * rise + 15 * math.sin(T * 3 + i)
        r = 70 + 60 * t
        fs(cv, circ(px, py, r), '#9c6644' if i % 2 else '#b08968', 8)
        cv.drawArc(skia.Rect.MakeLTRB(px - r * .8, py - r * .8, px + r * .8, py + r * .8), 200, 80, False, stroke('#ddb892', 8, 160))
    mx, my = 0, 260 - 520 * math.sin(.55 * math.pi) * rise
    fs(cv, circ(mx + 40, my, 170), '#7f5539', 10)
    cv.drawPath(circ(mx + 40, my, 130 * open_), fill('#370617'))
    for k in range(16):
        a = k / 16 * 6.283; cv.drawLine(mx + 40 + math.cos(a) * 130 * open_, my + math.sin(a) * 130 * open_, mx + 40 + math.cos(a) * 90 * open_, my + math.sin(a) * 90 * open_, stroke('#fefae0', 8))
    cv.restore()
    for k in range(18):
        ph = (T * .7 + k / 18) % 1; cv.drawCircle(x + (k * 61 % 600 - 300) * s, y + 260 * s - ph * 200 * s, (14 - 10 * ph) * s * 2, fill('#e9c46a', int(200 * (1 - ph))))

def ship_v(cv, T, x, y, s, label=None, hit=0.0):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    fs(cv, oval(0, 0, 260, 80), '#6c757d', 10); fs(cv, rr(-160, -110, 160, -40, 40), '#adb5bd', 9)
    for k in range(4): fs(cv, circ(-150 + k * 100, 0, 18), '#ffd60a' if int(T * 6 + k) % 2 else '#495057', 5)
    for sx in (-1, 1): cv.drawLine(sx * 120, 80, sx * 150, 160 + 10 * math.sin(T * 9), stroke('#4cc9f0', 14, 200))
    if hit: boom2(cv, 0, 0, hit, 1.0)
    cv.restore()
    if label: draw_text(cv, label, x, y - 150 * s, 48, '#ffffff', outline=OUT, ow=9)

def boom2(cv, x, y, k, s):
    if k <= 0 or k >= 1: return
    for i in range(16):
        a = i / 16 * 6.283; d = (60 + 380 * eo_cubic(k)) * s
        cv.drawPath(circ(x + math.cos(a) * d, y + math.sin(a) * d * .8, (60 - 40 * k) * s), fill('#ff6b35' if i % 2 else '#ffd60a', int(255 * (1 - k))))
    cv.drawPath(circ(x, y, (160 + 240 * k) * s), fill('#ffffff', int(220 * (1 - k))))

def chute(cv, T, x, y, s, w, t0, TSv, flipc=False):
    k = eio(clamp((T - TSv - t0) / 2.2))
    if k <= 0: return
    yy = lerp(y, y - 160, k); xx = x + 40 * math.sin(T * 1.5)
    top, bot = yy - 900 * s, yy - 560 * s
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(xx - 230 * s, top, xx + 230 * s, bot + (bot - top)), 180, 180); p.close()
    cv.drawPath(p, fill('#e63946' if not flipc else '#3a86ff')); cv.drawPath(p, stroke(OUT, 8))
    for q in range(1, 4): cv.drawLine(xx - 230 * s + q * 115 * s, bot, xx, top, stroke('#ffffff', 5, 150))
    for sx in (-1, -.5, .5, 1): cv.drawLine(xx + sx * 230 * s, bot, xx + sx * 40 * s, yy - 470 * s, stroke(OUT, 4))
    who(cv, T, w, xx, yy, s * .55, None, dict(larm=160, rarm=-160, mouth='o'))

def ring(cv, T, x, y, s=1.0):
    cv.save(); cv.translate(x, y); cv.scale(s, s); cv.rotate(15 * math.sin(T))
    glow(cv, 0, 0, 0, '#ffffff', 0)
    cv.drawPath(oval(0, 0, 110, 90), stroke(OUT, 54)); cv.drawPath(oval(0, 0, 110, 90), stroke('#ffd60a', 36))
    fs(cv, rr(-60, -150, 60, -70, 20), '#ffd60a', 9); draw_text(cv, 'A', 0, -92, 56, '#9d0208'); cv.restore()

def navigator(cv, T, x, y, s=1.0, a=255):
    cv.saveLayerAlpha(None, a); cv.save(); cv.translate(x, y); cv.scale(s, s)
    fs(cv, rr(-180, -520, 180, 40, 60), '#023e8a', 10); cv.drawPath(rr(-150, -490, 150, 10, 50), fill('#ff9e00', 140))
    for k in range(8): cv.drawCircle(-100 + (k * 47) % 200, -60 - ((T * 80 + k * 70) % 420), 10, fill('#ffd166', 180))
    fs(cv, oval(0, -260, 90, 120), '#e5989b', 8)
    for sx in (-1, 1): cv.drawPath(circ(sx * 34, -280, 18), fill('#03045e'))
    cv.restore(); cv.restore()

def stoneburner(cv, T, x, y, k):
    if k <= 0: return
    r = 40 + 1600 * eo_cubic(k)
    glow(cv, x, y, r, '#ffffff', int(255 * min(1, k * 2)))
    for j in range(16):
        a = j / 16 * 6.283; cv.drawLine(x, y, x + math.cos(a) * r, y + math.sin(a) * r, stroke('#fff3b0', 14, int(200 * (1 - k))))

def emblem(cv, T, x, y, s, kind):
    """Faction badges for the conspiracy board."""
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    if kind == 'bg':
        fs(cv, circ(0, 0, 120), '#1b1b1f', 9); fs(cv, poly([(-50, 60), (0, -80), (50, 60)]), '#adb5bd', 0); cv.drawPath(circ(0, -10, 22), fill('#c77dff'))
    elif kind == 'guild':
        fs(cv, circ(0, 0, 120), '#023e8a', 9); cv.drawPath(circ(0, 0, 70), stroke('#ff9e00', 14)); cv.drawPath(circ(0, 0, 24), fill('#ff9e00'))
    elif kind == 'irulan':
        fs(cv, circ(0, 0, 120), '#e9c46a', 9); crown(cv, 0, 20, .7)
    elif kind == 'face':
        fs(cv, circ(0, 0, 120), '#5a189a', 9)
        for sx in (-1, 1): fs(cv, oval(sx * 30, -10, 40, 56), '#e0aaff' if sx < 0 else '#c77dff', 6)
    elif kind == 'chani':
        fs(cv, circ(0, 0, 120), '#9c6644', 9); fs(cv, rr(-80, -20, 80, 20, 20), BLUE_SCARF, 6)
    cv.restore()

# ------------------------------------------------------------ generic composed scene
def sc_compose(cv, T, u, d, TS, b, bg='day', cast=(), texts=(), fx=()):
    BG = dict(day=lambda: sand(cv, T, 'day'), low=lambda: sand(cv, T, 'low'), night=lambda: sand(cv, T, 'night'), storm=lambda: sand(cv, T, 'storm'),
              throne=lambda: throne(cv, T), space=lambda: space_v(cv, T), vision=lambda: vision(cv, T), studio=lambda: studio(cv, T))
    BG[bg]()
    for f in fx:
        name = f[0]
        if name == 'planet': arrakis_planet(cv, T, f[1], f[2], f[3])
        elif name == 'worm': big_worm(cv, T, f[1], f[2], f[3], rise=eio(clamp((u - (f[4] if len(f) > 4 else 0)) / 1.2)))
        elif name == 'ship': ship_v(cv, T, f[1] + 30 * math.sin(T), f[2] + 12 * math.sin(T * 2), f[3], f[4] if len(f) > 4 else None)
        elif name == 'nav': navigator(cv, T, f[1], f[2], f[3])
        elif name == 'ring': ring(cv, T, f[1], f[2], f[3] * pop(T, TS + (b[f[4]] if len(f) > 4 and f[4] < len(b) else 0) + .2))
        elif name == 'crowd': crowd(cv, T, f[1], f[2], f[3], f[4], f[5], bow=f[6] if len(f) > 6 else 0)
        elif name == 'spice': spice_dust(cv, T, f[1], f[2], f[3], f[4])
        elif name == 'emblem':
            k = pop(T, TS + (b[f[5]] if f[5] < len(b) else 0) + f[6])
            if k > 0: emblem(cv, T, f[1], f[2], f[3] * k, f[4])
    for c in cast:
        w, x, y, s = c[0], c[1], c[2], c[3]; o = c[4] if len(c) > 4 else {}
        t0 = o.get('at')
        if t0 is not None:
            k = pop(T, TS + (b[t0] if t0 < len(b) else 0) + o.get('dl', .1))
            if k <= 0: continue
            s *= k
        who(cv, T, w, x, y, s, o.get('label'), o.get('pose'), o.get('flip', False), o.get('a', 255), o.get('lc', GOLD), o.get('blind', False), o.get('scarf', False), o.get('neck', False))
    for t in texts:
        bi, kind, txt, x, y = t[0], t[1], t[2], t[3], t[4]; c = t[5] if len(t) > 5 else GOLD; sz = t[6] if len(t) > 6 else 80
        if bi >= len(b): continue
        t0 = TS + b[bi] + .25
        if kind == 'card': card(cv, T, t0, txt, x, y, c, '#1b1b1f' if c in (GOLD, '#ffffff', '#ffd166', '#e9c46a', '#7ae582', '#4cc9f0') else '#ffffff', size=sz)
        elif kind == 'stamp': stamp(cv, T, t0, txt, x, y, c, sz)
        else: bigtext(cv, T, t0, txt, x, y, sz, c)

def C(bg, cast=(), texts=(), fx=()): return ('compose', dict(bg=bg, cast=cast, texts=texts, fx=fx))

# ------------------------------------------------------------ special scenes
def sc_spoil(cv, T, u, d, TS, b):
    sand(cv, T, 'storm'); k = 1 + .03 * math.sin(T * 8)
    cv.save(); cv.translate(960, 420); cv.scale(k, k); stamp(cv, T, TS + .05, 'SPOILERS', 0, 0, '#ffffff', 230, -6); cv.restore()
    card(cv, T, TS + .9, 'DUNE: PART THREE ENDING', 960, 700, GOLD, size=84, rot=2)

def sc_promise(cv, T, u, d, TS, b):
    sand(cv, T, 'low')
    items = [("WHO REALLY KILLED CHANI", RED, '#ffffff'), ('WHY PAUL WALKED AWAY', BLUE_SCARF, '#ffffff'), ('WHAT HAPPENS TO THE TWINS', GOLD, '#1b1b1f')]
    for i, (t, c, tc) in enumerate(items):
        if i >= len(b): break
        k = pop(T, TS + b[i] + (.9 if i == 0 else .1))
        if k <= 0: continue
        cv.save(); cv.translate(700, 230 + i * 190); cv.scale(k, k); fs(cv, rr(-560, -72, 560, 72, 30), c, 9); draw_text(cv, f'{i + 1}. {t}', 0, 24, 60, tc); cv.restore()
    who(cv, T, 'paul', 1600, 980, .55, None, dict(mouth='flat'), scarf=True)

def sc_billions(cv, T, u, d, TS, b):
    space_v(cv, T, '#370617', '#9d0208')
    n = 0
    for k in range(int(clamp(u / max(d, 1)) * 60) + 6):
        rnd = random.Random(k); x = rnd.random() * W; y = rnd.random() * H * .8; fs(cv, circ(x, y, 10 + rnd.random() * 30), '#e85d04', 4)
    stamp(cv, T, TS + .2, 'NOT MILLIONS', 960, 380, '#ffffff', 100); bigtext(cv, T, TS + d * .5, 'BILLIONS', 960, 640, 200, GOLD)

def sc_vision_kill(cv, T, u, d, TS, b):
    vision(cv, T)
    who(cv, T, 'paul', 760, 980, .55, 'PAUL', dict(mouth='flat', brow=.6, look=(1, 0)))
    who(cv, T, 'chani', 1180, 980, .55, 'CHANI', dict(mouth='o', brow=.8, look=(-1, 0)), flip=True, neck_scarf=True)
    card(cv, T, TS + .3, "PAUL'S VISION", 960, 110, '#4cc9f0', size=80)
    if len(b) > 2: stamp(cv, T, TS + b[2] + .2, 'BY HIS HAND', 960, 420, RED, 110)

def sc_leave(cv, T, u, d, TS, b):
    sand(cv, T, 'day'); k = eio(clamp(u / max(d, 1)))
    who(cv, T, 'paul', lerp(900, 1700, k), 980, .5, 'PAUL', dict(mouth='flat', look=(1, 0)))
    who(cv, T, 'chani', 520, 980, .5, None, dict(mouth='flat', brow=.6, look=(1, 0)), neck_scarf=True)
    who(cv, T, 'leto', 300, 980, .32, None, dict(mouth='o')); who(cv, T, 'ghanima', 700, 980, .3, None, dict(mouth='o'))
    if len(b) > 0 and u > (b[1] if len(b) > 1 else d * .6): bigtext(cv, T, TS + (b[1] if len(b) > 1 else d * .6), 'HE LEAVES', 960, 200, 120, '#ffffff')

def sc_board(cv, T, u, d, TS, b, upto=5):
    studio(cv, T); card(cv, T, TS + .2, 'WHO WANTS PAUL GONE', 960, 100, GOLD, size=76)
    items = [('bg', 'BENE GESSERIT'), ('guild', 'SPACING GUILD'), ('irulan', 'IRULAN'), ('face', 'SCYTALE'), ('chani', 'CHANI + REBELS')][:upto]
    for i, (k_, t) in enumerate(items):
        x = 260 + i * 350; k = pop(T, TS + .4 + i * .18)
        if k <= 0: continue
        emblem(cv, T, x, 460, k, k_); draw_text(cv, t, x, 650, 44, '#ffffff', outline=OUT, ow=9)
    who(cv, T, 'paul', 960, 1060, .3, None, dict(mouth='o', brow=.6)) if upto < 0 else None

def sc_face(cv, T, u, d, TS, b, frm='scytale', to='mohiam', label='SCYTALE', title=None):
    studio(cv, T); k = clamp((u - .6) / 1.2) if math.sin(u * 1.2) >= 0 or u < 2 else 1 - clamp((u - 3) / 1.2)
    k = .5 - .5 * math.cos(u * 1.6)
    shifter(cv, T, 960, 1000, .62, frm, to, k, label)
    if title: card(cv, T, TS + .2, title, 960, 110, '#c77dff', '#ffffff', size=76)

def sc_monopoly(cv, T, u, d, TS, b, steal=False):
    space_v(cv, T); arrakis_planet(cv, T, 560, 560, 260)
    draw_text(cv, 'ARRAKIS', 560, 900, 70, GOLD, outline=OUT, ow=11)
    if not steal:
        for i in range(10):
            a = i / 10 * 6.283 + T * .2; x = 1350 + math.cos(a) * 330; y = 540 + math.sin(a) * 300
            fs(cv, circ(x, y, 40), ['#4cc9f0', '#7ae582', '#e0aaff', '#ffd166'][i % 4], 6)
            cv.drawLine(810, 560, x, y, stroke('#ffb703', 4, 90))
        card(cv, T, TS + .2, 'SPICE = POWER', 1350, 110, GOLD, size=76)
    else:
        k = eio(clamp(u / max(d * .7, 1)))
        fs(cv, circ(1500, 560, 160), '#7ae582', 9); draw_text(cv, 'ANOTHER WORLD', 1500, 790, 54, '#ffffff', outline=OUT, ow=10)
        cv.save(); cv.translate(lerp(620, 1430, k), lerp(420, 480, k)); cv.rotate(-20 + 40 * k); big_worm(cv, T, 0, 0, .18); cv.restore()
        card(cv, T, TS + .2, 'STEAL A WORM', 960, 110, RED, '#ffffff', size=80)

def sc_ghola(cv, T, u, d, TS, b):
    studio(cv, T)
    k = clamp((u - .4) / 2.2)
    fs(cv, rr(720, 260, 1200, 1000, 60), '#caf0f8', 10); cv.drawPath(rr(740, 280, 1180, 980, 50), fill('#90e0ef', 120))
    for j in range(10): cv.drawCircle(780 + (j * 41) % 380, 960 - ((T * 120 + j * 87) % 680), 10, fill('#ffffff', 160))
    who(cv, T, 'hayt', 960, 960, .55 * (.3 + .7 * k) + .01, None, dict(blink=1 if k < .9 else 0, mouth='flat'), a=int(255 * k))
    card(cv, T, TS + .2, 'A GHOLA', 960, 110, '#4cc9f0', size=86)

def sc_burner(cv, T, u, d, TS, b):
    hit = b[1] if len(b) > 1 else .8
    sand(cv, T, 'night')
    who(cv, T, 'emperor', 960, 980, .55, 'PAUL', dict(mouth='o' if u > hit else 'flat', brow=.8, eye_r=1.2))
    stoneburner(cv, T, 960, 300, clamp((u - hit) / 1.4))
    if u < hit: card(cv, T, TS + .2, 'A STONE BURNER', 960, 110, RED, '#ffffff', size=80)

def sc_blind(cv, T, u, d, TS, b):
    grad(cv, [('#1b1b1f', 0), ('#370617', 1)]); glow(cv, 960, 480, 600, '#9d0208', 110)
    who(cv, T, 'emperor', 960, 1120, .82, None, dict(mouth='flat', brow=.4), blind=True)
    stamp(cv, T, TS + d * .4, 'BLINDED', 960, 180, '#ffffff', 120)

def sc_sees(cv, T, u, d, TS, b):
    vision(cv, T)
    for j in range(5):
        a = int(60 + 40 * math.sin(T * 2 + j)); who(cv, T, 'emperor', 400 + j * 280, 980, .4, None, dict(rarm=-100 + j * 20, mouth='flat'), a=a, blind=True)
    who(cv, T, 'emperor', 960, 1000, .55, None, dict(rarm=-140, mouth='flat'), blind=True)
    for sx in (-1, 1): glow(cv, 960 + sx * 35, 1000 - 852 * .55, 90, '#4cc9f0', 220)
    card(cv, T, TS + .2, 'HE SEES WITHOUT EYES', 960, 110, '#4cc9f0', size=76)

def sc_battle(cv, T, u, d, TS, b, mode='ride'):
    sand(cv, T, 'storm' if mode == 'chaos' else 'day')
    if mode in ('ride', 'chaos'):
        wx = 960 + 120 * math.sin(T * .8)
        big_worm(cv, T, wx, 760, .9, rise=1.0)
        top = 260 - 520 * math.sin(.55 * math.pi)
        who(cv, T, 'paul', wx + 40 * .9, 760 + top * .9 - 120, .34, None, dict(rarm=-150, larm=150, mouth='grin'), blind=True)
        if mode == 'chaos':
            for j in range(2): big_worm(cv, T, 300 + j * 1300, 980, .45, rise=.8 + .2 * math.sin(T + j), flip=j == 0)
            ship_v(cv, T, 1500, 220 + 20 * math.sin(T * 2), .6)
            for j in range(5):
                ph = (T * 1.3 + j * .2) % 1; cv.drawLine(1500 - ph * 900, 260 + ph * 300, 1500 - ph * 900 - 60, 260 + ph * 300 + 20, stroke('#4cc9f0', 12))
    elif mode == 'ship':
        ship_v(cv, T, 1100, 380, 1.0, 'THE WORM SHIP', hit=clamp((u - (b[1] if len(b) > 1 else d * .6)) / .9))
        cv.drawLine(1100, 460, 1100, 700, stroke('#6c757d', 12)); big_worm(cv, T, 1250, 1000, .4, rise=.6)
        for j in range(6):
            ph = (T * 1.5 + j / 6) % 1; cv.drawLine(1100 - ph * 700, 420 + ph * 420, 1100 - ph * 700 - 50, 420 + ph * 420 + 30, stroke(RED, 12))
        if len(b) > 1 and u > b[1] + .5: stamp(cv, T, TS + b[1] + .6, 'HEIST FAILED', 960, 180, RED, 100)

def sc_chutes(cv, T, u, d, TS, b, who_=('hayt',)):
    sand(cv, T, 'day'); big_worm(cv, T, 1500, 900, .5, rise=.7)
    for i, w in enumerate(who_):
        chute(cv, T, 520 + i * 360, 1000, .6, w, .2 + i * .5, TS, i % 2 == 1)
    card(cv, T, TS + .2, 'HE SAVES THEM', 960, 100, GOLD, size=80)

def sc_stab(cv, T, u, d, TS, b, mode='seen'):
    sand(cv, T, 'night')
    if mode == 'seen':
        who(cv, T, 'paul', 820, 980, .55, 'PAUL?', dict(mouth='flat', brow=-.6, look=(1, 0)))
        who(cv, T, 'chani', 1160, 980, .55, 'CHANI', dict(mouth='o', brow=.9, eye_r=1.2, look=(-1, 0)), flip=True, neck_scarf=True)
        flash(cv, T, TS + .4, .4, '#9d0208')
        if len(b) > 1: bigtext(cv, T, TS + b[1] + .2, "THAT'S WHO SHE SEES", 960, 180, 90, '#ffffff')
    else:
        k = .5 - .5 * math.cos(clamp(u / 2.5) * math.pi)
        shifter(cv, T, 820, 980, .55, 'paul', 'scytale', k, 'SCYTALE' if k > .5 else 'PAUL?')
        who(cv, T, 'chani', 1160, 980, .55, 'CHANI', dict(mouth='o', brow=.9), flip=True, neck_scarf=True)
        stamp(cv, T, TS + 2.2, 'A FACE DANCER', 960, 200, '#c77dff', 100)

def sc_irony(cv, T, u, d, TS, b):
    studio(cv, T)
    steps = [('VISION: CHANI DIES', '#4cc9f0'), ('PAUL LEAVES', GOLD), ('DISTANCE', '#ffd166'), ('FAKE PAUL GETS CLOSE', '#c77dff'), ('VISION COMES TRUE', RED)]
    for i, (t, c) in enumerate(steps):
        x = 260 + i * 350; k = pop(T, TS + .3 + i * max(.5, d / 7))
        if k <= 0: continue
        if i: cv.drawLine(x - 350 + 150, 520, x - 150, 520, stroke('#ffffff', 10))
        cv.save(); cv.translate(x, 520); cv.scale(k, k); fs(cv, circ(0, 0, 135), c, 9); draw_text(cv, str(i + 1), 0, 45, 120, '#1b1b1f'); cv.restore()
        draw_text(cv, t, x, 720, 36, '#ffffff', outline=OUT, ow=8)
    bigtext(cv, T, TS + d * .7, 'THE TRAP WAS HIS OWN PLAN', 960, 150, 70, GOLD)

def sc_kids_fake(cv, T, u, d, TS, b):
    sand(cv, T, 'night')
    who(cv, T, 'chani', 560, 980, .5, None, dict(mouth='smile', blink=.4), neck_scarf=True)
    k = .5 - .5 * math.cos(clamp(u / 2) * math.pi)
    shifter(cv, T, 1200, 980, .45, 'scytale', 'leto', k); shifter(cv, T, 1480, 980, .42, 'scytale', 'ghanima', k)
    if len(b) > 1 or u > d * .6: stamp(cv, T, TS + d * .6, 'NOT REALLY THEM', 1340, 200, '#c77dff', 80)

def sc_offer(cv, T, u, d, TS, b, mode='offer'):
    grad(cv, [('#10002b', 0), ('#3c096c', 1)]); glow(cv, 1300, 500, 500, '#c77dff', 120)
    who(cv, T, 'emperor', 560, 1000, .55, 'PAUL', dict(mouth='flat', brow=.6), blind=True)
    if mode in ('offer', 'face'):
        k = 1.0 if mode == 'face' else 0.0
        shifter(cv, T, 1320, 1000, .55, 'scytale', 'chani', .5 - .5 * math.cos(clamp(u / 2.5) * math.pi) if mode == 'face' else 0, 'SCYTALE')
        if mode == 'offer':
            card(cv, T, TS + .3, 'CHANI BACK AS A GHOLA', 1320, 160, '#c77dff', '#ffffff', size=60)
            if len(b) > 1: card(cv, T, TS + b[1] + .2, 'PRICE: THE THRONE', 1320, 300, GOLD, size=60)
    elif mode == 'no':
        shifter(cv, T, 1320, 1000, .55, 'chani', 'scytale', 1)
        stamp(cv, T, TS + .2, 'NO.', 960, 380, RED, 200)
    elif mode == 'rest':
        k = 1 - clamp(u / 1.5); shifter(cv, T, 1320, 1000, .55, 'scytale', 'scytale', 0) if k > .95 else None
        if k < .95:
            cv.saveLayerAlpha(None, int(255 * k)); who(cv, T, 'scytale', 1320, 1000, .55, None, dict(mouth='o')); cv.restore()
        bigtext(cv, T, TS + .8, 'HE LETS HER REST', 960, 180, 96, '#ffffff')

def sc_ring_scene(cv, T, u, d, TS, b):
    sand(cv, T, 'day')
    who(cv, T, 'alia', 620, 980, .55, 'ALIA', dict(rarm=-90, mouth='flat'))
    who(cv, T, 'leto', 1180, 980, .42, 'LETO', dict(mouth='o', eye_r=1.2)); who(cv, T, 'ghanima', 1440, 980, .4, 'GHANIMA', dict(mouth='o', eye_r=1.2))
    k = eio(clamp((u - .5) / 1.5)); ring(cv, T, lerp(780, 1300, k), lerp(480, 420, k), .7)
    if len(b) > 1: card(cv, T, TS + b[1] + .2, "THEY'RE ATREIDES", 960, 110, GOLD, size=84)
    else: card(cv, T, TS + .2, 'THE FREMEN ARE FREE', 960, 110, '#7ae582', size=76)

def sc_walk(cv, T, u, d, TS, b, worm_at=None, text=None, sub=None):
    sand(cv, T, 'low')
    k = clamp(u / max(d + 4, 1)); x = lerp(760, 1180, k); s = lerp(.5, .36, k)
    who(cv, T, 'emperor', x, 980 - 60 * k, s, None, dict(mouth='flat', larm=10, rarm=-10), scarf=True)
    for j in range(8):
        cv.drawPath(oval(lerp(560, x, j / 8) - 6, 1000 - 60 * k * j / 8 + (j % 2) * 12, 16, 7), fill('#3a0ca3', 150))
    if worm_at is not None and len(b) > worm_at:
        wk = eio(clamp((u - b[worm_at]) / 2.5)); big_worm(cv, T, 1650, 1050, .5, rise=wk * .9, flip=False) if wk > 0 else None
    if text: bigtext(cv, T, TS + .5, text, 960, 170, 84, '#ffffff')
    if sub: card(cv, T, TS + d * .45, sub, 960, 300, GOLD, size=64)

def sc_quote(cv, T, u, d, TS, b):
    sand(cv, T, 'low')
    k = clamp((u - .2) / max(d - .4, 1)); txt = '"MY PLANET IS SO BEAUTIFUL WHEN THE SUN IS LOW."'
    n = int(len(txt) * k); draw_text(cv, txt[:n], 960, 380, 70, '#ffffff', outline=OUT, ow=11)
    who(cv, T, 'emperor', 960, 1000, .36, None, dict(mouth='flat'), scarf=True)

def sc_twins(cv, T, u, d, TS, b, text=None):
    sand(cv, T, 'low')
    fs(cv, oval(960, 1040, 760, 200), '#7209b7', 0)
    who(cv, T, 'leto', 880, 940, .42, None, dict(mouth='flat', brow=.8, larm=60, rarm=-40, look=(1, 0)))
    who(cv, T, 'ghanima', 1040, 940, .4, None, dict(mouth='flat', brow=.8, larm=40, rarm=-60, look=(-1, 0)), flip=True)
    if text: bigtext(cv, T, TS + .4, text, 960, 170, 84, '#ffffff')

def sc_numbered(cv, T, u, d, TS, b, n='1', title='', bg='vision', cast=(), sub=None):
    sc_compose(cv, T, u, d, TS, b, bg=bg, cast=cast)
    k = pop(T, TS + .15)
    if k > 0:
        cv.save(); cv.translate(200, 200); cv.scale(k, k); fs(cv, circ(0, 0, 110), GOLD, 10); draw_text(cv, n, 0, 42, 130, '#1b1b1f'); cv.restore()
    bigtext(cv, T, TS + .35, title, 1060, 210, 80, '#ffffff')
    if sub and len(b) > 1: card(cv, T, TS + b[1] + .2, sub, 1060, 360, GOLD, size=60)

def sc_arc(cv, T, u, d, TS, b):
    studio(cv, T)
    parts = [('PART ONE', 'LOST EVERYTHING', '#4cc9f0'), ('PART TWO', 'BECAME A LEADER', GOLD), ('PART THREE', 'THE COST', RED)]
    for i, (a_, b_, c) in enumerate(parts):
        if i >= len(b): break
        k = pop(T, TS + b[i] + .1)
        if k <= 0: continue
        x = 360 + i * 600; cv.save(); cv.translate(x, 500); cv.scale(k, k)
        fs(cv, rr(-250, -180, 250, 180, 30), c, 10); draw_text(cv, a_, 0, -60, 64, '#1b1b1f'); draw_text(cv, b_, 0, 60, 50, '#1b1b1f'); cv.restore()
        who(cv, T, 'paul' if i < 2 else 'emperor', x, 1000, .26 + .06 * i, None, dict(mouth=['o', 'grin', 'flat'][i]), blind=i == 2)

def sc_critics(cv, T, u, d, TS, b, mode='split'):
    studio(cv, T)
    if mode == 'split':
        meter(cv, T, TS + .4, 360, 460, 1200, .77, 'LOWEST OF THE TRILOGY (CRITICS)', '#e76f51')
        for i, (t, c) in enumerate((('"MESSY"', RED), ('"STUNNING"', '#7ae582'))):
            if i + 1 < len(b) or u > 2: card(cv, T, TS + (b[i + 1] if i + 1 < len(b) else 1.5 + i) + .2, t, 560 + i * 800, 760, c, '#ffffff' if i == 0 else '#1b1b1f', size=90)
    elif mode == 'epilogue':
        card(cv, T, TS + .3, 'CHAPTER 3?', 600, 420, '#adb5bd', size=96, rot=-3); stamp(cv, T, TS + d * .5, 'EPILOGUE', 1300, 560, GOLD, 130)
    elif mode == 'praise':
        big_worm(cv, T, 1500, 1000, .5, rise=.9)
        for i, t in enumerate(('THE VISUALS', 'THE WORM BATTLE', 'NO HAPPY ENDING')): card(cv, T, TS + .4 + i * max(.6, d / 5), t, 640, 260 + i * 200, GOLD, size=72)
    elif mode == 'weekend':
        arrakis_planet(cv, T, 620, 520, 200); draw_text(cv, 'DUNE 3', 620, 820, 70, GOLD, outline=OUT, ow=11)
        fs(cv, circ(1300, 520, 200), '#3a0ca3', 10); draw_text(cv, '?', 1300, 600, 220, '#ffffff', outline=OUT, ow=14); draw_text(cv, 'DOOMSDAY', 1300, 820, 70, '#e0aaff', outline=OUT, ow=11)
        bigtext(cv, T, TS + .3, 'SAME WEEKEND', 960, 150, 96, '#ffffff')

def sc_next(cv, T, u, d, TS, b, mode='end'):
    if mode == 'end':
        sand(cv, T, 'low'); bigtext(cv, T, TS + .3, 'THE END OF DUNE?', 960, 480, 140, '#ffffff')
    elif mode == 'books':
        studio(cv, T)
        for i, (t, c) in enumerate((('DUNE', '#e76f51'), ('DUNE MESSIAH', '#7209b7'), ('CHILDREN OF DUNE', GOLD))):
            k = pop(T, TS + .3 + i * .4)
            if k > 0: cv.save(); cv.translate(480 + i * 480, 540); cv.scale(k, k); icon_book(cv, 0, 0, 1.5, ''); cv.restore(); draw_text(cv, t, 480 + i * 480, 820, 52, c, outline=OUT, ow=10)
        if len(b) > 1: stamp(cv, T, TS + b[1] + .2, 'NEXT BOOK', 1440, 260, RED, 80)
    elif mode == 'twins_power':
        vision(cv, T)
        who(cv, T, 'leto', 820, 980, .55, 'LETO', dict(mouth='grin', rarm=-150)); who(cv, T, 'ghanima', 1120, 980, .5, 'GHANIMA', dict(mouth='grin', larm=150))
        glow(cv, 960, 500, 500, '#ffd60a', 120); bigtext(cv, T, TS + .3, 'EVEN MORE POWERFUL', 960, 150, 86, GOLD)
    elif mode == 'strange':
        sand(cv, T, 'night'); big_worm(cv, T, 1250, 1000, .55, rise=.8)
        who(cv, T, 'leto', 640, 980, .5, 'LETO', dict(mouth='flat', eye_r=1.2))
        bigtext(cv, T, TS + .4, '???', 1250, 300, 160, GOLD)

def sc_recap(cv, T, u, d, TS, b, mode='breath'):
    if mode == 'breath': sand(cv, T, 'low'); bigtext(cv, T, TS + .2, 'DUNE 3 IN ONE BREATH', 960, 480, 110, '#ffffff')
    elif mode == 'ask':
        studio(cv, T); who(cv, T, 'emperor', 960, 1000, .55, None, dict(mouth='flat'), scarf=True)
        for i, (t, c) in enumerate((('HERO?', '#7ae582'), ('VILLAIN?', RED), ('BOTH?', GOLD))): card(cv, T, TS + .4 + i * .6, t, [400, 1520, 960][i], [420, 420, 160][i], c, '#1b1b1f' if i != 1 else '#ffffff', size=96)
    elif mode == 'outro':
        sand(cv, T, 'day'); big_worm(cv, T, 1300, 1000, .6, rise=.9)
        card(cv, T, TS + .3, 'FULL DUNE STORY: ON THE CHANNEL', 760, 200, GOLD, size=64)

# ------------------------------------------------------------ shot list
P = lambda **k: k
SH = [
 (0, 'spoil', {}), (1, 'promise', {}),
 (4, *C('day', [('paul', 960, 980, .55, P(pose=dict(mouth='flat')))], [(0, 'big', 'WHERE NOBODY EXPECTED', 960, 180, '#ffffff', 84)])),
 (5, *C('throne', [('paul', 720, 980, .5, P(label='PAUL', pose=dict(look=(1, 0)))), ('jessica', 1200, 980, .5, P(label='LADY JESSICA', flip=True, pose=dict(look=(-1, 0))))],
        [(1, 'card', 'HER ONLY SCENE', 960, 120, GOLD, 72)])),
 (7, *C('space', [('irulan', 1600, 980, .45, P(label='IRULAN', pose=dict(mouth='o')))], [(0, 'big', 'YEARS LATER', 760, 480, GOLD, 140)], [('planet', 760, 560, 200)])),
 (8, *C('day', [('paul', 960, 980, .55, P(pose=dict(rarm=-160, mouth='grin')))], [(0, 'card', 'END OF PART TWO: HOLY WAR', 960, 120, RED, 70)], [('crowd', 120, 1800, 960, 14, .5)])),
 (9, *C('space', [], [(0, 'big', 'THE WAR SWALLOWED THE UNIVERSE', 960, 180, '#ffffff', 74)], [('planet', 960, 600, 260)])),
 (10, *C('throne', [('emperor', 960, 900, .5, P(label='EMPEROR PAUL', pose=dict(mouth='flat')))], [(0, 'card', 'NOT A SCARED KID ANYMORE', 960, 110, GOLD, 70)])),
 (11, *C('throne', [('emperor', 820, 900, .5, P(pose=dict(mouth='flat'))), ('alia', 1140, 900, .45, P(label='ALIA', pose=dict(mouth='flat', brow=-.5)))], [(0, 'card', 'ALIA AT HIS SIDE', 960, 110, GOLD, 70)])),
 (12, 'billions', {}),
 (13, *C('day', [('stilgar', 960, 980, .55, P(label='STILGAR', pose=dict(rarm=-150, mouth='grin')))], [(0, 'big', '"MUAD\'DIB!"', 960, 200, GOLD, 120)], [('crowd', 100, 1820, 960, 14, .5, .4)])),
 (14, *C('space', [], [(0, 'card', 'EVERY PLANET BOWS', 960, 110, GOLD, 74)], [('planet', 960, 560, 240), ('spice', 960, 560, 80, 520)])),
 (15, *C('throne', [('emperor', 960, 900, .5, P(pose=dict(mouth='grin', rarm=-140)))], [(0, 'stamp', 'WON EVERYTHING', 960, 200, GOLD, 100)])),
 (16, *C('vision', [('emperor', 960, 1000, .55, P(pose=dict(mouth='flat', brow=.7)))], [(0, 'big', 'HE NEVER WANTED THIS', 960, 170, '#ffffff', 90), (1, 'card', 'HE SAW IT COMING', 960, 320, '#4cc9f0', 64)])),
 (18, *C('throne', [('emperor', 960, 900, .5, P(pose=dict(mouth='flat', brow=.8)))], [(0, 'stamp', 'TRAPPED', 960, 220, RED, 140)])),
 (19, *C('night', [], [(0, 'big', 'NOT EVERYONE BOWS', 960, 480, '#ffffff', 120)])),
 (20, *C('night', [('fremen', 420 + i * 270, 980, .4, P(pose=dict(mouth='flat', brow=-.6))) for i in range(5)], [(0, 'card', 'THE REBELLION', 960, 110, RED, 80), (1, 'big', '"THE SAND SPIDER"', 960, 300, GOLD, 90)])),
 (22, *C('night', [('chani', 960, 990, .6, P(label='CHANI', pose=dict(mouth='flat', brow=-.6), neck=True))], [(0, 'stamp', 'THE TWIST', 960, 200, RED, 110)])),
 (23, *C('day', [('paul', 640, 980, .5, P(pose=dict(rarm=-160, mouth='grin'))), ('chani', 1320, 980, .5, P(flip=True, pose=dict(mouth='flat', brow=.6), neck=True))],
         [(0, 'card', 'END OF PART TWO', 960, 110, GOLD, 70), (1, 'big', 'SHE WALKED AWAY', 960, 260, '#ffffff', 80)], [('crowd', 100, 1820, 960, 14, .45)])),
 (25, *C('storm', [('chani', 960, 990, .6, P(label='CHANI', pose=dict(rarm=-150, mouth='grin', brow=-.7), neck=True))], [(0, 'stamp', 'AT WAR WITH PAUL', 960, 200, '#ffffff', 100)])),
 (26, *C('night', [('chani', 960, 990, .55, P(neck=True)), ('leto', 660, 990, .4, P(label='LETO', at=0, dl=1.6)), ('ghanima', 1260, 990, .38, P(label='GHANIMA', at=0, dl=2.6))], [(1, 'card', 'TWINS', 960, 120, GOLD, 90), (1, 'big', 'PAUL IS THEIR DAD', 960, 280, RED, 84)])),
 (28, *C('night', [('leto', 760, 990, .45, P(pose=dict(mouth='o'))), ('ghanima', 1160, 990, .43, P(pose=dict(mouth='o')))], [(0, 'stamp', "THEY DON'T KNOW", 960, 220, '#ffffff', 100)])),
 (29, *C('studio', [], [(0, 'big', 'HOW?', 960, 500, GOLD, 200)])),
 (30, *C('low', [('paul', 800, 980, .5, P(pose=dict(mouth='smile', look=(1, 0)))), ('chani', 1120, 980, .5, P(flip=True, pose=dict(mouth='smile', look=(-1, 0)), neck=True))], [(0, 'card', 'THEY MADE PEACE', 960, 110, GOLD, 76), (1, 'big', 'LONG ENOUGH FOR TWINS', 960, 260, '#ffffff', 74)])),
 (32, 'vision_kill', {}),
 (33, *C('vision', [('paul', 960, 1000, .55, P(pose=dict(mouth='flat', brow=.8)))], [(0, 'card', 'HIS VISIONS COME TRUE', 960, 110, '#4cc9f0', 72)])),
 (34, 'leave', {}),
 (37, *C('day', [('paul', 1500, 980, .4, P(pose=dict(mouth='flat'))), ('chani', 480, 980, .45, P(neck=True)), ('leto', 300, 980, .3), ('ghanima', 660, 980, .28)], [(0, 'big', 'DISTANCE = SAFETY?', 960, 180, '#ffffff', 90), (1, 'stamp', 'THIS SETS UP EVERYTHING', 960, 360, RED, 70)])),
 (39, 'board', dict(upto=0)), (41, 'board', dict(upto=5)),
 (42, *C('studio', [('mohiam', 960, 1000, .58, P(label='REVEREND MOTHER MOHIAM', lc='#e0aaff', pose=dict(mouth='flat', brow=-.6)))], [(0, 'card', '1. BENE GESSERIT', 960, 110, '#adb5bd', 76), (1, 'stamp', 'PAUL SLIPPED AWAY', 960, 300, RED, 80)])),
 (44, *C('space', [], [(0, 'card', '2. SPACING GUILD', 960, 110, '#4cc9f0', 76), (1, 'big', 'HIDES THINGS FROM VISIONS', 960, 260, '#ffffff', 70)], [('nav', 960, 900, 1.0)])),
 (46, *C('throne', [('irulan', 960, 900, .55, P(label='PRINCESS IRULAN', pose=dict(mouth='flat', brow=.6)))], [(0, 'card', '3. HIS WIFE (IN NAME ONLY)', 960, 110, GOLD, 70)])),
 (47, 'face', dict(frm='scytale', to='scytale', label='SCYTALE', title='4. THE FACE DANCER')),
 (48, 'face', dict(frm='scytale', to='paul', label='CAN LOOK LIKE ANYONE')),
 (49, 'face', dict(frm='scytale', to='mohiam', label='FAKE MOHIAM', title='TESTING IRULAN')),
 (50, *C('throne', [('irulan', 960, 900, .55, P(label='IRULAN', pose=dict(mouth='grin', brow=-.6)))], [(0, 'stamp', 'SHE JOINS', 960, 200, RED, 110)])),
 (51, 'board', dict(upto=5)),
 (52, *C('studio', [], [(0, 'big', 'THE PLAN', 960, 480, GOLD, 160)])),
 (53, 'monopoly', {}), (55, 'monopoly', dict(steal=True)),
 (57, *C('throne', [('emperor', 960, 900, .5, P(pose=dict(mouth='o', brow=.7)))], [(0, 'big', 'HIS GRIP SLIPS', 960, 180, '#ffffff', 96), (1, 'card', 'STEAL THE MONOPOLY', 960, 320, GOLD, 70)])),
 (59, *C('night', [('chani', 700, 990, .5, P(neck=True, pose=dict(mouth='flat', brow=-.6)))], [(0, 'card', 'OUTLAWED WORM TRAPS', 1250, 140, RED, 66)], [('worm', 1350, 1000, .5, .8)])),
 (60, *C('throne', [('emperor', 960, 900, .5, P(pose=dict(mouth='flat')))], [(0, 'card', 'A GIFT', 960, 130, GOLD, 96)], [('crowd', 120, 1800, 960, 10, .45)])),
 (62, 'ghola', {}),
 (64, *C('studio', [('hayt', 960, 1000, .6, P(label='HAYT', pose=dict(mouth='flat')))], [(0, 'card', 'LOOKS EXACTLY LIKE DUNCAN', 960, 110, '#2a9d8f', 70)])),
 (65, *C('throne', [('emperor', 700, 900, .5, P(pose=dict(rarm=-120, mouth='o', brow=-.8))), ('irulan', 1200, 900, .45, P(pose=dict(mouth='o', brow=.9, eye_r=1.2)))], [(0, 'big', 'THE VOICE', 960, 170, RED, 120)])),
 (66, *C('throne', [('alia', 960, 900, .55, P(label='ALIA', pose=dict(mouth='grin', brow=-.9)))], [(0, 'stamp', 'MOST GUESTS: GONE', 960, 200, RED, 90)])),
 (67, *C('throne', [('emperor', 760, 900, .5, P(pose=dict(mouth='smile'))), ('hayt', 1160, 900, .5, P(label='HAYT', pose=dict(mouth='smile')))], [(0, 'big', 'HE KEEPS HIM', 960, 180, '#ffffff', 96), (1, 'card', 'HIS FRIEND, BACK', 960, 330, GOLD, 70)])),
 (69, *C('night', [], [(0, 'big', 'THE CONSPIRACY MOVES', 960, 480, RED, 110)])),
 (70, 'burner', {}), (72, 'blind', {}),
 (73, *C('day', [('fremen', 400, 980, .4, P(pose=dict(rarm=-120)))], [(0, 'card', 'FREMEN LAW: THE BLIND GO TO THE DESERT', 960, 120, GOLD, 56)])),
 (74, 'sees', {}),
 (76, *C('vision', [('emperor', 960, 1000, .55, P(blind=True, pose=dict(mouth='flat')))], [(0, 'big', 'COOL. AND TERRIFYING.', 960, 180, '#ffffff', 90), (0, 'stamp', 'LIVING INSIDE THE PROPHECY', 960, 340, '#c77dff', 62)])),
 (77, *C('day', [], [(0, 'big', 'THE BIGGEST SEQUENCE', 960, 200, '#ffffff', 100)], [('worm', 960, 1000, .7, .2)])),
 (78, *C('day', [('chani', 520, 980, .45, P(label='CHANI', neck=True)), ('scytale', 820, 980, .45, P(label='SCYTALE'))], [(0, 'card', 'THE WORM HEIST', 960, 110, RED, 80)], [('ship', 1400, 380, .8, 'WAITING SHIP')])),
 (80, 'battle', dict(mode='ride')), (81, 'battle', dict(mode='chaos')), (83, 'battle', dict(mode='ship')),
 (84, *C('day', [('emperor', 960, 980, .55, P(blind=True, pose=dict(mouth='flat')))], [(0, 'big', 'HE SAVES PEOPLE', 960, 180, GOLD, 110)])),
 (85, 'chutes', dict(who_=('hayt',))), (86, 'chutes', dict(who_=('leto', 'ghanima', 'chani'))),
 (87, *C('storm', [('leto', 700, 990, .45, P(pose=dict(rarm=-150, brow=-.8, mouth='grin'))), ('ghanima', 1220, 990, .42, P(flip=True, pose=dict(larm=150, brow=-.8, mouth='grin')))], [(0, 'big', 'HIS KIDS ATTACK HIM', 960, 180, '#ffffff', 86)])),
 (88, *C('low', [('emperor', 760, 980, .5, P(blind=True, pose=dict(rarm=-80, mouth='smile'))), ('chani', 1180, 980, .5, P(flip=True, neck=True, pose=dict(mouth='o')))], [(0, 'big', '"IT\'S YOURS NOW."', 960, 180, '#ffffff', 100), (1, 'card', 'ARRAKIS BACK TO THE FREMEN', 960, 330, GOLD, 64)])),
 (90, *C('low', [('emperor', 820, 980, .5, P(blind=True, pose=dict(mouth='smile'))), ('chani', 1100, 980, .5, P(flip=True, neck=True, pose=dict(mouth='smile')))], [(0, 'big', 'MAYBE IT WORKS OUT', 960, 180, '#ffffff', 90)])),
 (91, *C('low', [('emperor', 880, 980, .5, P(blind=True, pose=dict(mouth='smile', larm=60))), ('chani', 1040, 980, .5, P(flip=True, neck=True, pose=dict(mouth='grin', rarm=-60)))], [(0, 'card', 'THE TRUTH', 960, 110, GOLD, 80), (1, 'big', 'THEY REUNITE', 960, 260, '#ffffff', 96)])),
 (93, *C('low', [('emperor', 880, 980, .5, P(blind=True, pose=dict(mouth='smile'))), ('chani', 1040, 980, .5, P(flip=True, neck=True, pose=dict(mouth='smile')))], [(0, 'big', 'DID HE CHANGE THE FUTURE?', 960, 180, '#ffffff', 80), (1, 'stamp', 'NO.', 960, 420, RED, 200)])),
 (95, 'stab', dict(mode='seen')), (97, 'stab', dict(mode='reveal')),
 (99, *C('vision', [], [(0, 'big', 'THE VISION CAME TRUE', 960, 300, '#ffffff', 100), (0, 'card', "JUST NOT PAUL'S HAND", 960, 520, RED, 76)])),
 (100, 'irony', {}),
 (102, 'kids_fake', {}),
 (105, 'offer', dict(mode='offer')), (108, *C('studio', [('emperor', 700, 1000, .5, P(blind=True)), ('hayt', 1220, 1000, .5, P(label='HAYT'))], [(0, 'big', 'HE KNOWS IT WORKS', 960, 180, '#ffffff', 90)])),
 (110, 'offer', dict(mode='face')), (111, 'offer', dict(mode='no')), (112, 'offer', dict(mode='rest')),
 (113, *C('vision', [('chani', 960, 1000, .55, P(neck=True, a=120, pose=dict(mouth='smile')))], [(0, 'big', "WOULDN'T REALLY BE HER", 960, 180, '#ffffff', 86), (1, 'card', 'NO POWER FOR HER KILLERS', 960, 330, RED, 66)])),
 (115, *C('low', [], [(0, 'big', "HERE'S HOW IT ENDS", 960, 480, '#ffffff', 120)])),
 (116, 'ring_scene', {}),
 (118, *C('day', [('stilgar', 960, 980, .58, P(label='STILGAR', pose=dict(mouth='flat', brow=.8)))], [(0, 'card', '"LOVE THEM AS YOUR OWN"', 960, 120, GOLD, 70)])),
 (119, 'walk', dict(text="CHANI'S BLUE SCARF")), (120, 'walk', dict(sub='FREMEN LAW')), (121, 'walk', dict(worm_at=0)),
 (122, 'walk', dict(text='HER FIRST WORDS')), (123, 'quote', {}),
 (124, 'walk', dict(text='A MAN. NOT A GOD.', worm_at=0)),
 (125, 'twins', dict(text='THE LAST SHOT')),
 (126, *C('studio', [], [(0, 'big', '5 THINGS YOU MISSED', 960, 480, GOLD, 120)])),
 (127, 'numbered', dict(n='1', title='ALIA KILLS THE NAVIGATOR', cast=[('alia', 1600, 1000, .5, P(pose=dict(mouth='grin', brow=-.9)))], sub='SCARIER THAN EXPECTED')),
 (129, 'numbered', dict(n='2', title='HAYT = A DISTRACTION', cast=[('hayt', 1600, 1000, .5, P(pose=dict(mouth='smile')))], sub='LOOK THE WRONG WAY')),
 (131, 'numbered', dict(n='3', title='THE PARACHUTES', bg='day', cast=[('emperor', 1600, 980, .5, P(blind=True))], sub='STILL HUMAN')),
 (134, 'numbered', dict(n='4', title='THE BLUE SCARF', bg='low', cast=[('chani', 1300, 980, .5, P(neck=True)), ('emperor', 1650, 980, .5, P(scarf=True))], sub='CARRYING HER WITH HIM')),
 (136, 'numbered', dict(n='5', title='FIRST LINE = LAST LINE', bg='low', cast=[('chani', 1600, 980, .5, P(neck=True, pose=dict(mouth='smile')))], sub='STARTS AND ENDS WITH HER')),
 (138, *C('studio', [], [(0, 'big', 'WHAT DOES IT MEAN?', 960, 480, GOLD, 130)])),
 (139, *C('day', [('paul', 960, 980, .55, P(pose=dict(rarm=-160, mouth='grin')))], [(0, 'card', '"THE CHOSEN ONE"', 960, 110, GOLD, 80)], [('crowd', 100, 1820, 960, 14, .5, .6)])),
 (140, *C('studio', [], [(0, 'big', 'A WARNING.', 960, 380, RED, 150), (0, 'card', 'NOT A CELEBRATION', 960, 620, '#ffffff', 80)])),
 (141, 'arc', {}),
 (144, 'walk', dict(text='HE GIVES IT UP')),
 (145, *C('low', [('emperor', 960, 980, .5, P(scarf=True))], [(0, 'card', 'FREES THE FREMEN', 520, 220, '#7ae582', 64), (0, 'card', 'REFUSES FAKE CHANI', 1400, 360, '#c77dff', 64)])),
 (146, *C('low', [('chani', 960, 990, .62, P(label='CHANI', neck=True, pose=dict(mouth='smile')))], [(0, 'stamp', 'SHE WAS RIGHT', 960, 200, GOLD, 110), (2, 'card', 'THE LAST WORD', 960, 360, '#ffffff', 70)])),
 (149, 'critics', dict(mode='split')), (152, 'critics', dict(mode='epilogue')), (154, 'critics', dict(mode='praise')), (156, 'critics', dict(mode='weekend')),
 (158, 'next', dict(mode='end')),
 (159, *C('studio', [], [(0, 'card', "VILLENEUVE'S LAST DUNE?", 960, 300, GOLD, 90)])),
 (160, 'next', dict(mode='books')), (161, 'twins', dict(text='LETO + GHANIMA')), (162, 'next', dict(mode='twins_power')), (163, 'next', dict(mode='strange')),
 (165, 'twins', dict(text='A BEGINNING?')),
 (167, 'recap', dict(mode='breath')),
 (168, 'irony', {}), (169, 'walk', dict(text='A MAN, NOT A GOD')), (170, 'twins', dict(text='HOLDING THE FUTURE')),
 (171, 'recap', dict(mode='ask')), (172, 'recap', dict(mode='outro')),
]
SCN = dict(compose=sc_compose, spoil=sc_spoil, promise=sc_promise, billions=sc_billions, vision_kill=sc_vision_kill, leave=sc_leave, board=sc_board, face=sc_face,
           monopoly=sc_monopoly, ghola=sc_ghola, burner=sc_burner, blind=sc_blind, sees=sc_sees, battle=sc_battle, chutes=sc_chutes, stab=sc_stab, irony=sc_irony,
           kids_fake=sc_kids_fake, offer=sc_offer, ring_scene=sc_ring_scene, walk=sc_walk, quote=sc_quote, twins=sc_twins, numbered=sc_numbered, arc=sc_arc,
           critics=sc_critics, next=sc_next, recap=sc_recap)
CHN = {'CH1': '1 / EMPEROR OF THE UNIVERSE', 'CH2': '2 / THE SAND SPIDER', 'CH3': '3 / WHY PAUL LEFT', 'CH4': '4 / THE CONSPIRACY', 'CH5': '5 / STEAL A WORM', 'CH6': '6 / THE GIFT',
       'CH7': '7 / THE STONE BURNER', 'CH8': '8 / THE WORM BATTLE', 'CH9': '9 / THE REUNION', 'CH10': '10 / WHO KILLED CHANI', 'CH11': '11 / THE OFFER', 'CH12': '12 / INTO THE DESERT',
       'CH12B': '13 / DETAILS YOU MISSED', 'CH13': '14 / WHAT IT MEANS', 'CH14': '15 / WHY FANS ARE SPLIT', 'CH15': '16 / WHAT HAPPENS NEXT', 'CH16': '17 / BEFORE YOU GO'}
CAPFIX = {'Mwah-deeb': "Muad'Dib", 'Gah-nee-ma': 'Ghanima', 'Sigh-tail': 'Scytale', 'Tlay-lax-oo': 'Tleilaxu', 'go-la': 'ghola', 'Hate': 'Hayt'}
V = Video2(HERE, SH, SCN, CHN, CAPFIX, motes='#ffe8a3')
if __name__ == '__main__': V.main()
