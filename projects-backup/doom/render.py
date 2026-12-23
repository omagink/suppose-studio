import skia, json, math, os, sys, random, subprocess, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1920, 1080, 30
FB = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
FM = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
TF_B = skia.Typeface.MakeFromFile(FB); TF_M = skia.Typeface.MakeFromFile(FM)
WHITE = 0xFFF4F1EA; GOLD = 0xFFFFC53D; RED = 0xFFFF4A3D; CYAN = 0xFF4FD6FF; GREEN = 0xFF3DDC84
PURPLE = 0xFFB46CFF; ORANGE = 0xFFFF8A3D; DIM = 0x99F4F1EA

def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def back(x):
    x = clamp(x); c = 1.7
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def col(c, a=1.):
    return skia.Color4f(((c >> 16) & 255) / 255, ((c >> 8) & 255) / 255, (c & 255) / 255, clamp(a) * (((c >> 24) & 255) / 255))
def paint(c, a=1., blur=0, stroke=0, aa=True):
    p = skia.Paint(AntiAlias=aa); p.setColor4f(col(c, a))
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if stroke: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke); p.setStrokeCap(skia.Paint.kRound_Cap)
    return p
_fc = {}
def font(size, bold=True):
    k = (int(size), bold)
    if k not in _fc: _fc[k] = skia.Font(TF_B if bold else TF_M, int(size))
    return _fc[k]
def tw(s, size, bold=True): return font(size, bold).measureText(s)
def text(c, s, x, y, size, color=WHITE, a=1., align='c', bold=True, shadow=True):
    f = font(size, bold); w = f.measureText(s)
    x0 = x - w / 2 if align == 'c' else (x - w if align == 'r' else x)
    if shadow and a > 0.05: c.drawString(s, x0 + 4, y + 6, f, paint(0xFF000000, .55 * a, blur=6))
    c.drawString(s, x0, y, f, paint(color, a))
    return w
def fit(s, size, maxw, bold=True):
    while tw(s, size, bold) > maxw and size > 20: size -= 2
    return size
def rrect(c, x, y, w, h, r, color, a=1., stroke=0, blur=0):
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r), paint(color, a, blur=blur, stroke=stroke))
def glow(c, x, y, r, color, a=1.):
    c.drawCircle(x, y, r * 1.9, paint(color, .22 * a, blur=r * .9))
    c.drawCircle(x, y, r, paint(color, a))
    c.drawCircle(x - r * .3, y - r * .35, r * .32, paint(0xFFFFFFFF, .35 * a, blur=max(1, r * .15)))

# ------------------------------------------------------------------ background (drawn once)
random.seed(4)
STARS = [(random.random() * W, random.random() * H, random.random() ** 3 * 2.2 + .5, random.random() * 6.28, random.random() * .6 + .2) for _ in range(420)]
def make_bg():
    s = skia.Surface(W, H); c = s.getCanvas()
    c.drawPaint(paint(0xFF070A18))
    for (x, y, r, cc, a) in [(300, 250, 520, 0xFF3A1A6E, .55), (1600, 820, 600, 0xFF0E3B6E, .5), (1250, 160, 380, 0xFF6E1A3A, .35), (700, 980, 420, 0xFF14466A, .35)]:
        c.drawCircle(x, y, r, paint(cc, a, blur=r * .55))
    vg = skia.Paint(Shader=skia.GradientShader.MakeRadial((W / 2, H / 2), W * .75, [0x00000000, 0xDD000000]))
    c.drawPaint(vg)
    return s.makeImageSnapshot()
BG = make_bg()
def draw_bg(c, T):
    c.save(); dz = 1 + 0.012 * math.sin(T * .07)
    c.translate(W / 2, H / 2); c.scale(dz, dz); c.translate(-W / 2, -H / 2)
    c.drawImage(BG, 0, 0); c.restore()
    for (x, y, r, ph, sp) in STARS:
        xx = (x - T * sp * 6) % W
        a = .35 + .35 * math.sin(T * 1.3 + ph)
        c.drawCircle(xx, y, r, paint(0xFFFFFFFF, a))

# ------------------------------------------------------------------ shot primitives
def big_title(c, u, d, lines, accent=-1, sub=None, y0=None, size=150):
    n = len(lines); lh = size * 1.02
    y = (y0 or (H / 2 - (n - 1) * lh / 2 + size * .35 - (40 if sub else 0)))
    for i, s in enumerate(lines):
        k = back((u - i * .18) / .45); a = clamp((u - i * .18) / .25)
        sz = fit(s, size, W - 220)
        c.save(); c.translate(W / 2, y + i * lh); sc = .6 + .4 * k; c.scale(sc, sc)
        text(c, s, 0, 0, sz, RED if i == accent else WHITE, a)
        c.restore()
    if sub:
        a = clamp((u - n * .18 - .2) / .4)
        sz = fit(sub, 54, W - 300, bold=False)
        text(c, sub, W / 2, y + n * lh + 10, sz, GOLD, a, bold=False)

def orbs(c, u, d, crack=0., label=None, n=9):
    cx, cy = W / 2, H / 2 + 60
    for i in range(n):
        ang = i / n * 6.283 + u * .12
        R = 300 + 25 * math.sin(u * .8 + i)
        x, y = cx + math.cos(ang) * R * 1.35, cy + math.sin(ang) * R * .72
        hue = [CYAN, PURPLE, GREEN, ORANGE, GOLD, RED, CYAN, PURPLE, GREEN][i % 9]
        fl = 1.
        if crack > 0 and i % 3 == 0:
            fl = .55 + .45 * abs(math.sin(u * 9 + i))
        glow(c, x, y, 38 + 10 * math.sin(i), hue, fl * clamp(u / .4 + i * 0))
        if crack > 0 and i % 3 == 0:
            p = paint(0xFFFFFFFF, .8 * crack, stroke=3)
            pth = skia.Path(); pth.moveTo(x - 20, y - 22); pth.lineTo(x - 4, y - 4); pth.lineTo(x - 12, y + 8); pth.lineTo(x + 6, y + 24)
            c.drawPath(pth, p)
    glow(c, cx, cy, 70, CYAN, .9)
    text(c, 'OUR WORLD', cx, cy + 125, 34, CYAN, clamp(u / .5), bold=False)
    if label: big_title(c, u - .3, d, [label], 0, size=100, y0=170)

def timeline(c, u, d, marks, active=None, caption=None):
    y = H / 2 + 40; x0, x1 = 220, W - 220
    k = ease(u / .7)
    c.drawLine(x0, y, x0 + (x1 - x0) * k, y, paint(WHITE, .7, stroke=6))
    for i, (pos, lab, colr) in enumerate(marks):
        x = x0 + (x1 - x0) * pos; a = clamp((u - .3 - i * .25) / .3)
        glow(c, x, y, 16 if i != active else 24, colr, a)
        text(c, lab, x, y - 50 if i % 2 == 0 else y + 85, 50, colr, a)
    if caption: big_title(c, u - .4, d, [caption], -1, size=96, y0=260)

STONES = [('SPACE', CYAN), ('TIME', GREEN), ('MIND', GOLD), ('POWER', PURPLE), ('REALITY', RED), ('SOUL', ORANGE)]
def stones(c, u, d):
    text(c, '6 STONES', W / 2, 230, 96, WHITE, clamp(u / .4))
    step = max(.45, (d - 1.2) / 6)
    for i, (n, cc) in enumerate(STONES):
        x = 310 + i * 260; y = H / 2 + 40
        k = back((u - .3 - i * step) / .4); a = clamp((u - .3 - i * step) / .25)
        if a <= 0: continue
        c.save(); c.translate(x, y + 10 * math.sin(u * 2 + i)); c.scale(k, k)
        pth = skia.Path(); pth.moveTo(0, -70); pth.lineTo(52, -18); pth.lineTo(34, 62); pth.lineTo(-34, 62); pth.lineTo(-52, -18); pth.close()
        c.drawPath(pth, paint(cc, .35 * a, blur=30)); c.drawPath(pth, paint(cc, a))
        c.drawPath(pth, paint(0xFFFFFFFF, .5 * a, stroke=3))
        c.restore()
        text(c, n, x, y + 140, 40, cc, a)

def dust(c, u, d):
    cols, rows = 24, 10; sx, sy = 66, 52; ox = W / 2 - (cols - 1) * sx / 2; oy = 300
    snap = 2.75
    random.seed(9)
    for r in range(rows):
        for q in range(cols):
            gone = random.random() < .5
            x, y = ox + q * sx, oy + r * sy
            a = 1.
            if gone and u > snap:
                f = clamp((u - snap - random.random() * .8) / .9); a = 1 - f; x += f * 60; y -= f * 40
            if a > 0: c.drawCircle(x, y, 13, paint(GOLD if not gone else WHITE, a * .9))
    if u > snap - .1:
        text(c, 'SNAP.', W / 2, 220, 110, RED, clamp((u - snap + .1) / .2))
    text(c, 'HALF OF ALL LIFE: GONE', W / 2, H - 200, 64, WHITE, clamp((u - snap - 1.3) / .4))

def heist(c, u, d, stay=False):
    y = H / 2 + 120; x0, x1 = 200, W - 200
    def X(year): return x0 + (x1 - x0) * (year - 1940) / (2025 - 1940)
    c.drawLine(x0, y, x1, y, paint(WHITE, .6, stroke=5))
    for yr, lab in ((1970, '1970'), (2013, '2012-2014'), (2023, '')):
        if lab: text(c, lab, X(yr), y + 70, 36, DIM, 1, bold=False)
    text(c, 'NOW', X(2023) + 30, y - 60, 40, CYAN)
    targets = [2012, 2013, 2014, 1970]
    for i, yr in enumerate(targets):
        k = ease((u - .3 - i * .45) / .8)
        if k <= 0: continue
        xa, xb = X(2023), X(yr); mid = (xa + xb) / 2; hh = 140 + 60 * i
        pth = skia.Path(); pth.moveTo(xa, y); pth.quadTo(mid, y - hh * 2, xb, y)
        meas = skia.PathMeasure(pth, False); L = meas.getLength()
        seg = skia.Path(); meas.getSegment(0, L * k, seg, True)
        c.drawPath(seg, paint(GOLD, .9, stroke=5))
        if k >= 1:
            b = ease((u - .3 - i * .45 - .8) / .6)
            c.drawLine(xb, y, xb + 50 * b, y + 120 * b, paint(PURPLE, .9, stroke=4))
            glow(c, xb + 50 * b, y + 120 * b, 10, PURPLE, b)
    if not stay:
        text(c, 'THE TIME HEIST', W / 2, 200, 100, GOLD, clamp(u / .4))
        text(c, 'EVERY TRIP = A NEW BRANCH', W / 2, H - 190, 46, PURPLE, clamp((u - 2.5) / .5), bold=False)
    else:
        X45 = X(1948)
        k = ease(u / 1.2)
        c.drawLine(X(2023), y - 6, X(2023) + (X45 - X(2023)) * k, y - 6, paint(CYAN, .95, stroke=8))
        glow(c, X(2023) + (X45 - X(2023)) * k, y - 6, 18, CYAN)
        text(c, 'STEVE STAYS IN THE PAST', W / 2, 200, 92, CYAN, clamp((u - .8) / .4))
        text(c, 'A WHOLE LIFE WITH PEGGY CARTER', W / 2, 290, 50, WHITE, clamp((u - 1.4) / .4), bold=False)

def quote(c, u, d, q, who):
    a = clamp(u / .4); k = ease(u / .6)
    rrect(c, 180, 260 - 30 * (1 - k), W - 360, 520, 36, 0xFF10162E, .92 * a)
    rrect(c, 180, 260 - 30 * (1 - k), W - 360, 520, 36, GOLD, .8 * a, stroke=4)
    text(c, '“', 260, 420, 200, GOLD, a)
    words = q.split(); lines = []; cur = ''
    for w in words:
        if tw(cur + ' ' + w, 66) > W - 600: lines.append(cur.strip()); cur = w
        else: cur += ' ' + w
    lines.append(cur.strip())
    for i, l in enumerate(lines):
        text(c, l, W / 2, 420 + i * 84, 66, WHITE, clamp((u - .3 - i * .25) / .4))
    text(c, '- ' + who, W / 2, 420 + len(lines) * 84 + 40, 44, GOLD, clamp((u - .8) / .4), bold=False)

def tree(c, u, d, mode='grow', label=None):
    cx, base = W / 2, H - 140
    rnd = random.Random(7)
    branches = []
    def grow(x, y, ang, length, depth, t0):
        if depth > 5: return
        x2, y2 = x + math.cos(ang) * length, y + math.sin(ang) * length
        branches.append((x, y, x2, y2, depth, t0))
        for s in (-1, 1):
            grow(x2, y2, ang + s * (0.35 + rnd.random() * .3), length * (.7 + rnd.random() * .12), depth + 1, t0 + .35)
    grow(cx, base, -math.pi / 2, 230, 0, 0)
    for (x, y, x2, y2, dep, t0) in branches:
        if mode == 'grow': k = ease((u - t0 * .9) / .5)
        elif mode == 'explode': k = 1
        else: k = 1 if dep <= 1 or mode == 'hold' else 1
        if dep >= 2 and mode == 'prune':
            ph = ((u + (x2 * 0.0007)) % 2.6) / 2.6
            k = ease(ph / .45) if ph < .7 else 0.
            if ph >= .55 and ph < .7: colr_override = True
        if k <= 0: continue
        colr = CYAN if dep == 0 else (GREEN if dep < 3 else PURPLE)
        wdt = max(3, 22 - dep * 4)
        if mode == 'explode':
            jig = 8 * math.sin(u * 7 + x)
            x2 += jig * dep * .6; y2 += jig * .4 * dep
            colr = [GREEN, PURPLE, RED, ORANGE, CYAN, GOLD][dep]
        c.drawLine(x, y, x + (x2 - x) * k, y + (y2 - y) * k, paint(colr, .9, stroke=wdt))
        if dep == 5 and k >= 1:
            glow(c, x2, y2, 9, colr, .9)
    if mode == 'explode':
        for i in range(60):
            rr = random.Random(i); ang = rr.random() * 6.28; dist = (u * 160 + rr.random() * 300) % 520
            x, y = cx + math.cos(ang) * dist, base - 420 + math.sin(ang) * dist * .7
            glow(c, x, y, 5 + rr.random() * 6, [PURPLE, GREEN, CYAN, RED][i % 4], .8)
    if mode == 'hold':
        k = ease(u / 1.)
        glow(c, cx, base - 230, 30 + 8 * math.sin(u * 3), GREEN, k)
        c.drawCircle(cx, base - 230, 70 + 10 * math.sin(u * 2), paint(GREEN, .7 * k, stroke=4))
    if mode == 'prune':
        text(c, 'TVA: DELETE', W - 330, 260, 60, RED, clamp((u - .3) / .3))
    if label: text(c, label, W / 2, 170, fit(label, 92, W - 200), WHITE, clamp(u / .4))

def collide(c, u, d):
    t = clamp(u / 2.7); xa = 350 + (W / 2 - 160 - 350) * ease(t); xb = W - 350 - (W - 350 - (W / 2 + 160)) * ease(t)
    y = H / 2 + 20
    if u < 2.7:
        glow(c, xa, y, 150, CYAN); glow(c, xb, y, 150, PURPLE)
        text(c, 'UNIVERSE A', xa, y + 220, 40, CYAN, bold=False); text(c, 'UNIVERSE B', xb, y + 220, 40, PURPLE, bold=False)
    else:
        f = clamp((u - 2.7) / .5)
        c.drawCircle(W / 2, y, 200 + 900 * f, paint(0xFFFFFFFF, (1 - f) * .95, blur=40))
        for i in range(40):
            rr = random.Random(i); ang = rr.random() * 6.28; dist = (u - 2.7) * (200 + rr.random() * 500)
            c.drawCircle(W / 2 + math.cos(ang) * dist, y + math.sin(ang) * dist, 6, paint([CYAN, PURPLE][i % 2], clamp(1 - (u - 2.7) / 2.5)))
        text(c, 'BOTH DESTROYED', W / 2, y + 20, 120, RED, clamp((u - 4.7) / .3))
    text(c, 'INCURSION', W / 2, 200, 110, GOLD)

UNIV = {'616': (W / 2, H / 2 - 10, CYAN, 'EARTH-616', 'OUR WORLD'),
        '10005': (380, 300, ORANGE, 'EARTH-10005', "X-MEN'S WORLD"),
        '828': (W - 380, 300, GOLD, 'EARTH-828', "FANTASTIC FOUR'S WORLD"),
        '838': (380, H - 340, PURPLE, 'EARTH-838', 'ILLUMINATI WORLD'),
        'x': (W - 380, H - 340, GREEN, '???', 'MANY MORE')}
def umap(c, u, d, hi=None, arrow=False, note=None):
    for k, (x, y, cc, n, sub) in UNIV.items():
        a = clamp((u - list(UNIV).index(k) * .15) / .4)
        dim = .35 if (hi and k != hi and k != '616') else 1.
        r = 70 if k == '616' else 54
        if k == hi: r += 10 + 6 * math.sin(u * 3)
        glow(c, x, y, r, cc, a * dim)
        text(c, n, x, y + r + 60, 40, cc, a * dim)
        text(c, sub, x, y + r + 108, 32, WHITE, a * dim * .85, bold=False)
    if arrow:
        k = ease((u - .5) / 2.)
        x0, y0, x1, y1 = UNIV['828'][0], UNIV['828'][1], UNIV['616'][0], UNIV['616'][1]
        x = x0 + (x1 - x0) * k; y = y0 + (y1 - y0) * k - math.sin(k * math.pi) * 120
        for j in range(12):
            kk = max(0, k - j * .015); xx = x0 + (x1 - x0) * kk; yy = y0 + (y1 - y0) * kk - math.sin(kk * math.pi) * 120
            c.drawCircle(xx, yy, 10 - j * .6, paint(GOLD, .7 - j * .05))
        glow(c, x, y, 16, 0xFFFFFFFF)
        text(c, 'A SHIP CROSSES OVER', W / 2, 150, 76, GOLD, clamp((u - .3) / .4))
    if note: text(c, note, W / 2, 150, fit(note, 76, W - 200), WHITE, clamp(u / .4))

def planet_eater(c, u, d, baby=False):
    px, py = W / 2 + 260, H / 2 + 20
    glow(c, px, py, 120, CYAN)
    k = ease(u / 3.)
    gx, gy = W / 2 - 500 + 300 * k, H / 2 - 60
    c.drawCircle(gx, gy, 330, paint(0xFF2A0A3A, .95))
    c.drawCircle(gx, gy, 330, paint(PURPLE, .7, stroke=6))
    for i in range(18):
        ang = i / 18 * 6.28 + u * .3
        c.drawLine(gx + math.cos(ang) * 340, gy + math.sin(ang) * 340, gx + math.cos(ang) * 380, gy + math.sin(ang) * 380, paint(PURPLE, .6, stroke=4))
    text(c, 'GALACTUS', gx, gy + 20, 76, PURPLE)
    text(c, 'THE PLANET EATER', gx, gy + 80, 36, WHITE, bold=False)
    text(c, "THEIR EARTH", px, py + 190, 40, CYAN, bold=False)
    if baby:
        a = clamp(u / .6); bx, by = px + 40, py - 40
        for i in range(3):
            c.drawCircle(bx, by, 30 + ((u * 60 + i * 40) % 120), paint(GOLD, .6 * a * (1 - ((u * 60 + i * 40) % 120) / 120), stroke=4))
        glow(c, bx, by, 18, GOLD, a)
        text(c, 'FRANKLIN: UNLIMITED POWER', W / 2, 140, 70, GOLD, a)

def roster(c, u, d, groups, title=None):
    if title: text(c, title, W / 2, 140 if any(g[0] for g in groups) and max(len(g[2]) for g in groups) > 4 else 190, fit(title, 84, W - 200), WHITE, clamp(u / .4))
    ng = len(groups); colw = (W - 240) / ng
    idx = 0
    for g, (head, cc, names) in enumerate(groups):
        cx = 120 + colw * (g + .5)
        nmax = max(len(gg[2]) for gg in groups)
        if head: text(c, head, cx, H / 2 - (nmax * 110) / 2 - 10, fit(head, 46, colw - 40), cc, clamp((u - g * .2) / .4))
        for i, n in enumerate(names):
            a = clamp((u - .3 - idx * .18) / .3); k = back((u - .3 - idx * .18) / .35); idx += 1
            if a <= 0: continue
            fs = 48; w = tw(n, fs) + 80
            nmax = max(len(gg[2]) for gg in groups); y = H / 2 - (nmax * 110) / 2 + 60 + i * 110
            c.save(); c.translate(cx, y + 34); c.scale(k, k)
            rrect(c, -w / 2, -40, w, 84, 42, 0xFF121A36, .95 * a); rrect(c, -w / 2, -40, w, 84, 42, cc, a, stroke=3)
            text(c, n, 0, 17, fs, WHITE, a, shadow=False)
            c.restore()

def radar(c, u, d):
    cx, cy = W / 2, H / 2 + 10
    for r in (100, 200, 300): c.drawCircle(cx, cy, r, paint(GREEN, .35, stroke=3))
    ang = u * 2.4
    c.drawLine(cx, cy, cx + math.cos(ang) * 300, cy + math.sin(ang) * 300, paint(GREEN, .9, stroke=4))
    text(c, "NED'S SPIDEY TRACKER", W / 2, 150, 64, GREEN)
    if u > 1.6:
        a = clamp((u - 1.6) / .3); bx, by = cx + 250, cy - 210
        glow(c, bx, by, 14 + 4 * math.sin(u * 8), RED, a)
        text(c, 'LOCATION FOUND: OUTER SPACE', W / 2, H - 175, 60, RED, a)

def dossier(c, u, d, rows, shown):
    rrect(c, 260, 170, W - 520, 780, 30, 0xFF0F1530, .95)
    rrect(c, 260, 170, W - 520, 780, 30, GREEN, .9, stroke=4)
    text(c, 'FILE: VICTOR VON DOOM', W / 2, 270, 72, GREEN)
    for i, (k, v) in enumerate(rows[:shown]):
        a = clamp((u - (.2 if i == shown - 1 else -5)) / .35)
        y = 400 + i * 130
        text(c, k, 340, y, 40, DIM, a, align='l', bold=False)
        text(c, v, 760, y, fit(v, 54, W - 1100), WHITE, a, align='l')

def actor(c, u, d):
    text(c, 'ROBERT DOWNEY JR.', W / 2, 220, 96, GOLD, clamp(u / .4))
    rrect(c, 260, 380, 620, 300, 28, 0xFF1A1230, .95 * clamp((u - .3) / .4)); rrect(c, 260, 380, 620, 300, 28, RED, clamp((u - .3) / .4), stroke=4)
    text(c, 'IRON MAN', 570, 510, 76, RED, clamp((u - .3) / .4)); text(c, '2008 - 2019', 570, 590, 44, WHITE, clamp((u - .4) / .4), bold=False)
    a = clamp((u - 1.4) / .4)
    c.drawLine(910, 530, 1010, 530, paint(WHITE, a, stroke=6)); c.drawLine(990, 510, 1012, 530, paint(WHITE, a, stroke=6)); c.drawLine(990, 550, 1012, 530, paint(WHITE, a, stroke=6))
    rrect(c, 1040, 380, 620, 300, 28, 0xFF0F2018, .95 * a); rrect(c, 1040, 380, 620, 300, 28, GREEN, a, stroke=4)
    text(c, 'DOCTOR DOOM', 1350, 510, 70, GREEN, a); text(c, '2026', 1350, 590, 44, WHITE, a, bold=False)
    text(c, 'SAME ACTOR. ON PURPOSE.', W / 2, 840, 62, WHITE, clamp((u - 2.2) / .4))

CHAIN = [('TIME HEIST', GOLD), ('MULTIVERSE', PURPLE), ('WALLS BREAK', CYAN), ('INCURSIONS', RED), ('DOOM', GREEN)]
def chain(c, u, d):
    text(c, 'THE WHOLE STORY', W / 2, 260, 90, WHITE, clamp(u / .4))
    step = max(.5, (d - 1) / 5)
    for i, (n, cc) in enumerate(CHAIN):
        x = 230 + i * 365; y = H / 2
        a = clamp((u - i * step) / .3); k = back((u - i * step) / .4)
        if i:
            c.drawLine(x - 365 + 120, y, x - 120, y, paint(WHITE, .6 * a, stroke=5))
        c.save(); c.translate(x, y); c.scale(max(k, 0.01), max(k, .01))
        c.drawCircle(0, 0, 110, paint(cc, .25 * a, blur=30)); c.drawCircle(0, 0, 105, paint(0xFF10162E, a)); c.drawCircle(0, 0, 105, paint(cc, a, stroke=5))
        c.restore()
        sz = fit(n, 34, 190)
        text(c, n, x, y + 12, sz, cc, a)

def dates(c, u, d):
    for i, (t1, t2, cc) in enumerate([('DEC 18, 2026', 'AVENGERS: DOOMSDAY', RED), ('DEC 17, 2027', 'SECRET WARS', PURPLE)]):
        a = clamp((u - i * 1.4) / .4); x = W / 2 + (i * 2 - 1) * 430
        rrect(c, x - 380, 330, 760, 420, 34, 0xFF10162E, .95 * a); rrect(c, x - 380, 330, 760, 420, 34, cc, a, stroke=5)
        text(c, ['PART 1', 'PART 2'][i], x, 440, 48, DIM, a, bold=False)
        text(c, t1, x, 560, 76, cc, a); text(c, t2, x, 660, fit(t2, 54, 680), WHITE, a)

def watchlist(c, u, d):
    text(c, 'ONLY 3 THINGS TO WATCH', W / 2, 220, 90, GOLD, clamp(u / .4))
    for i, n in enumerate(['ENDGAME', 'LOKI', 'THE FANTASTIC FOUR: FIRST STEPS']):
        a = clamp((u - .6 - i * .9) / .35); y = 390 + i * 170
        rrect(c, 360, y, W - 720, 130, 26, 0xFF10162E, .95 * a); rrect(c, 360, y, W - 720, 130, 26, GOLD, a, stroke=4)
        text(c, str(i + 1), 450, y + 92, 80, GOLD, a)
        text(c, n, 540, y + 88, fit(n, 60, W - 1000), WHITE, a, align='l')

def comment(c, u, d):
    big_title(c, u, d, ['WHO DOESN\'T', 'SURVIVE?'], 1, sub='TELL ME IN THE COMMENTS')

# ------------------------------------------------------------------ shot list per line index
S = {
 0: ('orbs', dict(crack=1., label='THE MULTIVERSE IS DYING')),
 1: ('title', dict(lines=['EVERYTHING', 'BEFORE', 'DOOMSDAY'], accent=2, sub='NO HOMEWORK')),
 2: ('roster', dict(groups=[('2012: THE AVENGERS', GOLD, ['IRON MAN', 'CAPTAIN AMERICA', 'THOR']), ('', GOLD, ['HULK', 'BLACK WIDOW', 'HAWKEYE'])])),
 3: ('timeline', dict(marks=[(.05, '2012', GOLD), (.55, '2018', PURPLE), (.95, '2019', CYAN)], caption='ONE VILLAIN: THANOS')),
 4: ('stones', {}), 5: ('dust', {}),
 6: ('title', dict(lines=['THE AVENGERS', 'LOSE'], accent=1, sub='5 YEARS OF A BROKEN WORLD')),
 7: ('title', dict(lines=['TIME', 'TRAVEL'], accent=0, sub='AVENGERS: ENDGAME')),
 8: ('heist', {}),
 9: ('title', dict(lines=['THANOS: GONE', 'TONY STARK: GONE'], accent=1, sub='HE DIES SAVING EVERYONE')),
 10: ('heist', dict(stay=True)),
 12: ('title', dict(lines=['THE TRAILER', 'CONFIRMED IT'], accent=1)),
 13: ('quote', dict(q="We didn't know those choices would have consequences.", who='STEVE ROGERS, DOOMSDAY TRAILER')),
 14: ('tree', dict(mode='grow', label='NEW BRANCHES OF REALITY')),
 15: ('tree', dict(mode='grow', label='PICTURE A TREE')),
 17: ('tree', dict(mode='hold', label='EVERY BRANCH = A UNIVERSE')),
 18: ('tree', dict(mode='prune', label='SOMEONE WAS CUTTING THEM')),
 20: ('title', dict(lines=['HE WHO', 'REMAINS'], accent=1, sub='KEPT ONLY ONE TIMELINE')),
 22: ('tree', dict(mode='explode', label='THEN HE WAS KILLED')),
 23: ('tree', dict(mode='hold', label='LOKI HOLDS THE WHOLE TREE')),
 25: ('orbs', dict(crack=.5, label='THE WALLS GET THIN')),
 26: ('title', dict(lines=['NO WAY HOME'], sub='VILLAINS FROM OTHER UNIVERSES', size=140)),
 27: ('title', dict(lines=['THE WORLD', 'FORGETS PETER'], accent=1)),
 28: ('title', dict(lines=['THE SCARIEST', 'WORD:'], sub='MULTIVERSE OF MADNESS')),
 29: ('collide', {}),
 30: ('title', dict(lines=['DOCTOR STRANGE', 'CAUSED ONE'], accent=1)),
 31: ('orbs', dict(crack=1., label='WHOLE UNIVERSES ERASED')),
 32: ('map', {}),
 33: ('map', dict(hi='10005', note="THE X-MEN'S WORLD")),
 34: ('map', dict(hi='10005', note='IT WAS DYING. NOW SAVED.')),
 35: ('map', dict(hi='10005', note='ITS HEROES ARE COMING')),
 36: ('map', dict(hi='828', note='A RETRO, 60s EARTH')),
 37: ('eater', {}), 38: ('eater', dict(baby=True)),
 39: ('title', dict(lines=['4 YEARS LATER'], sub='A HOODED STRANGER WITH FRANKLIN... DOCTOR DOOM', size=130)),
 40: ('map', dict(hi='828', arrow=True)),
 41: ('title', dict(lines=['OR SOMEONE', 'TOOK THEIR SHIP'], accent=1)),
 42: ('title', dict(lines=['WHO PROTECTS', 'OUR WORLD?'], accent=1)),
 43: ('roster', dict(title='SAM WILSON = CAPTAIN AMERICA', groups=[('REBUILDING THE AVENGERS', CYAN, ['SAM WILSON', 'JOAQUIN TORRES'])])),
 44: ('title', dict(lines=['"SOMETHING', 'IS COMING"'], accent=1, sub='FROM OTHER WORLDS')),
 45: ('roster', dict(groups=[("CAP'S AVENGERS", CYAN, ['SAM WILSON', 'JOAQUIN TORRES']), ('THE NEW AVENGERS', RED, ['YELENA', 'BUCKY', 'RED GUARDIAN', 'U.S. AGENT', 'GHOST', 'BOB'])], title='TWO TEAMS. ONE NAME.')),
 47: ('roster', dict(title='ALSO STILL OUT THERE', groups=[('', GOLD, ['THOR', 'SHURI', 'NAMOR']), ('', PURPLE, ['SHANG-CHI', 'ANT-MAN', 'LOKI'])])),
 49.44: ('radar', {}),
 51: ('quote', dict(q="I don't even know who half of you are.", who='THOR, DOOMSDAY TRAILER')),
 52: ('title', dict(lines=['THEY HAVE NEVER', 'FOUGHT TOGETHER'], accent=1)),
 53: ('title', dict(lines=['WHO IS', 'DOCTOR DOOM?'], accent=1)),
 54: ('dossier', dict(n=1)), 55: ('dossier', dict(n=2)), 56: ('dossier', dict(n=3)), 57: ('dossier', dict(n=4)),
 58: ('actor', {}),
 60: ('title', dict(lines=['UNDO THE', 'TIME HEIST'], accent=1, sub='WHAT THE TRAILERS SHOW')),
 61: ('eater', dict(baby=True)),
 62: ('chain', {}),
 65: ('dates', {}), 66: ('watch', {}), 67: ('comment', {}),
}
DOSSIER = [('RULES', 'LATVERIA'), ('SKILLS', 'SCIENTIST + SORCERER'), ('GOAL', 'SAVE REALITY... HIS WAY'), ('THINKS HE IS', 'THE ONLY ADULT IN THE ROOM')]
CHAPTERS = {'HOOK': None, 'CH1': '1 / THE INFINITY SAGA', 'CH2': '2 / THE TIME HEIST', 'CH3': '3 / THE MULTIVERSE', 'CH4': '4 / UNIVERSES CRASH',
            'CH5': '5 / THE OTHER WORLDS', 'CH6': '6 / WHO IS LEFT', 'CH7': '7 / DOCTOR DOOM', 'CH8': '8 / WHAT HAPPENS NEXT'}

def draw_shot(c, kind, u, d, p):
    if kind == 'title': big_title(c, u, d, **p)
    elif kind == 'orbs': orbs(c, u, d, **p)
    elif kind == 'roster': roster(c, u, d, **p)
    elif kind == 'timeline': timeline(c, u, d, **p)
    elif kind == 'stones': stones(c, u, d)
    elif kind == 'dust': dust(c, u, d)
    elif kind == 'heist': heist(c, u, d, **p)
    elif kind == 'quote': quote(c, u, d, **p)
    elif kind == 'tree': tree(c, u, d, **p)
    elif kind == 'collide': collide(c, u, d)
    elif kind == 'map': umap(c, u, d, **p)
    elif kind == 'eater': planet_eater(c, u, d, **p)
    elif kind == 'radar': radar(c, u, d)
    elif kind == 'dossier': dossier(c, u, d, DOSSIER, p['n'])
    elif kind == 'actor': actor(c, u, d)
    elif kind == 'chain': chain(c, u, d)
    elif kind == 'dates': dates(c, u, d)
    elif kind == 'watch': watchlist(c, u, d)
    elif kind == 'comment': comment(c, u, d)

# ------------------------------------------------------------------ timing
L = json.load(open(os.path.join(HERE, 'lines.json')))
def durs():
    import wave
    out = []
    for i in range(len(L)):
        fn = os.path.join(HERE, 'vo', f'{i:03d}.wav')
        out.append((lambda w: w.getnframes()/w.getframerate())(wave.open(fn)) if os.path.exists(fn) else max(2.0, len(L[i]['t'].split()) / 2.4))
    return out
D = durs()
LST = []; t = 0.4
for i, x in enumerate(L):
    if i and L[i - 1]['ch'] != x['ch']: t += 0.7
    LST.append(t); t += D[i] + 0.28
TOTAL = t + 1.5
SHOTS = []
keys = sorted(S)
def KT(k):
    i = int(k); return LST[i] + D[i] * (k - i) - (0.25 if k == i else 0)
for j, k in enumerate(keys):
    t0 = KT(k) if k else 0
    t1 = KT(keys[j + 1]) if j + 1 < len(keys) else TOTAL
    SHOTS.append((max(0, t0), t1, S[k][0], S[k][1], k))
WORDS = json.load(open(os.path.join(HERE, 'words.json'))) if os.path.exists(os.path.join(HERE, 'words.json')) else None

def caption(c, T):
    # current line and its word timings
    i = max([j for j in range(len(L)) if LST[j] <= T] or [0])
    if T > LST[i] + D[i] + .2: return
    if WORDS and str(i) in WORDS:
        ws = [(a + LST[i], b + LST[i], w) for a, b, w in WORDS[str(i)]]
    else:
        toks = L[i]['t'].split(); n = len(toks); ws = [(LST[i] + D[i] * q / n, LST[i] + D[i] * (q + 1) / n, w) for q, w in enumerate(toks)]
    # chunks of up to 6 words, break at punctuation
    chunks = []; cur = []
    for w in ws:
        cur.append(w)
        if len(cur) >= 6 or w[2][-1] in '.?!,': chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    ch = None
    for k, cc in enumerate(chunks):
        end = chunks[k + 1][0][0] if k + 1 < len(chunks) else cc[-1][1] + .2
        if cc[0][0] - .05 <= T < end: ch = cc; break
    if not ch: return
    words = [w for _, _, w in ch]; fs = 50
    full = ' '.join(words); wd = tw(full, fs, False)
    y = H - 72
    rrect(c, W / 2 - wd / 2 - 30, y - 52, wd + 60, 76, 20, 0xFF000000, .55)
    x = W / 2 - wd / 2
    for (a, b, w) in ch:
        on = a - .02 <= T
        text(c, w, x, y, fs, GOLD if (a - .02 <= T < b + .05) else WHITE, 1. if on else .55, align='l', bold=False, shadow=False)
        x += tw(w + ' ', fs, False)

def chapter_tag(c, T):
    i = max([j for j in range(len(L)) if LST[j] - .3 <= T] or [0])
    name = CHAPTERS.get(L[i]['ch'].split()[0])
    if not name: return
    first = min(j for j in range(len(L)) if L[j]['ch'] == L[i]['ch'])
    k = ease((T - LST[first] + .6) / .5) * (1 - ease((T - LST[first] - 3.5) / .5))
    if k <= 0.01: return
    w = tw(name, 38) + 52
    rrect(c, 40 - (1 - k) * 400, 34, w, 66, 18, 0xFF000000, .55)
    text(c, name, 66 - (1 - k) * 400, 80, 38, GOLD, align='l', shadow=False)

def frame(c, T):
    draw_bg(c, T)
    cur = [s for s in SHOTS if s[0] <= T < s[1]]
    if cur:
        t0, t1, kind, p, k = cur[-1]
        u = T - t0; d = t1 - t0
        fade = clamp(u / .25) * clamp((t1 - T) / .25)
        c.saveLayerAlpha(None, int(255 * fade))
        zz = 1 + .03 * (u / max(d, 1))
        c.translate(W / 2, H / 2); c.scale(zz, zz); c.translate(-W / 2, -H / 2)
        draw_shot(c, kind, u, d, p)
        c.restore()
    chapter_tag(c, T)
    caption(c, T)

def render(out, f0, f1):
    surf = skia.Surface(W, H)
    tmp = out + '.tmp.mp4'
    pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        c = surf.getCanvas(); c.clear(0xFF000000); frame(c, f / FPS)
        pr.stdin.write(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    pr.stdin.close(); pr.wait()
    if pr.returncode == 0: os.replace(tmp, out)

def sheet(out, times):
    from PIL import Image
    ims = []
    for T in times:
        s = skia.Surface(W, H); frame(s.getCanvas(), T)
        a = s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3]
        ims.append(Image.fromarray(a).resize((640, 360)))
    cols = 3; rows = (len(ims) + cols - 1) // cols
    sh = Image.new('RGB', (640 * cols, 360 * rows))
    for i, im in enumerate(ims): sh.paste(im, ((i % cols) * 640, (i // cols) * 360))
    sh.save(out, quality=88)

if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'info': print('total', TOTAL, 'frames', int(TOTAL * FPS))
    elif m == 'sheet':
        ks = [int(x) for x in sys.argv[3:]]
        sheet(sys.argv[2], [LST[k] + min(D[k] * .7, 3.0) for k in ks])
    elif m == 'render': render(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
