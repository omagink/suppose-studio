import math, random, sys, subprocess, os
import numpy as np
import skia

W, H, FPS = 1080, 1920, 30
DUR = 10.0
FONT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
ANTON = skia.Typeface.MakeFromFile(f"{FONT_DIR}/Anton-Regular.ttf")

OUT = (27, 27, 31)          # outline color
SW = 7                       # outline width

# ---------- helpers ----------
def rgb(h):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def col(c, a=255):
    if isinstance(c, str): c = rgb(c)
    return skia.ColorSetARGB(a, *c)
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def lerp(a, b, t): return a + (b - a) * t
def prog(t, t0, t1): return clamp((t - t0) / (t1 - t0))
def eo_cubic(x): return 1 - (1 - x) ** 3
def ei_cubic(x): return x ** 3
def eo_back(x, s=1.9):
    x -= 1; return x * x * ((s + 1) * x + s) + 1
def eio(x): return 3 * x * x - 2 * x * x * x

def fill(c, a=255):
    return skia.Paint(Color=col(c, a), AntiAlias=True, Style=skia.Paint.kFill_Style)
def stroke(c=OUT, w=SW, a=255):
    p = skia.Paint(Color=col(c, a), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w)
    p.setStrokeJoin(skia.Paint.kRound_Join); p.setStrokeCap(skia.Paint.kRound_Cap)
    return p
def fs(cv, path, c, w=SW, outline=OUT):
    cv.drawPath(path, fill(c))
    if w: cv.drawPath(path, stroke(outline, w))
def rr(l, t, r, b, rad):
    p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(l, t, r, b), rad, rad)); return p
def circ(x, y, r):
    p = skia.Path(); p.addCircle(x, y, r); return p
def oval(cx, cy, rx, ry):
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry)); return p
def poly(pts):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); return p

def text_w(s, size): return skia.Font(ANTON, size).measureText(s)
def draw_text(cv, s, x, y, size, c, align='c', outline=None, ow=0, a=255):
    font = skia.Font(ANTON, size)
    w = font.measureText(s)
    if align == 'c': x -= w / 2
    elif align == 'r': x -= w
    if outline is not None and ow:
        cv.drawString(s, x, y, font, stroke(outline, ow, a))
    cv.drawString(s, x, y, font, fill(c, a))
    return w

def sparkle(cv, x, y, r, c='#fff6b0'):
    p = skia.Path(); p.moveTo(x, y - r)
    p.quadTo(x, y, x + r, y); p.quadTo(x, y, x, y + r)
    p.quadTo(x, y, x - r, y); p.quadTo(x, y, x, y - r); p.close()
    fs(cv, p, c, 4)

# ---------- street scene ----------
SKIN = '#8d5a3b'
HAIR = '#1d1a1a'

def building(cv, l, t, r, b, wall, trim, win_cols=2, win_rows=3, seed=0):
    fs(cv, rr(l, t, r, b, 0), wall)
    fs(cv, rr(l - 6, t - 26, r + 6, t + 6, 4), trim)
    ww = (r - l) / win_cols
    for i in range(win_cols):
        for j in range(win_rows):
            x0 = l + i * ww + ww * 0.22; x1 = l + (i + 1) * ww - ww * 0.22
            y0 = t + 60 + j * 160; y1 = y0 + 105
            if y1 > b - 40: continue
            fs(cv, rr(x0, y0, x1, y1, 6), '#bfe3f2', 5)
            cv.drawPath(poly([(x0 + 10, y1 - 14), (x0 + 30, y1 - 14), (x1 - 12, y0 + 12), (x1 - 32, y0 + 12)]), fill('#ffffff', 120))
            fs(cv, rr(x0 - 8, y1 - 4, x1 + 8, y1 + 10, 3), trim, 5)

def neon_sign(cv, t, force=None):
    # flicker pattern: lit, flicker, die at ~0.75s
    lit = 0.0
    if force == 'on': lit = 1.0
    elif force == 'off': lit = 0.0
    elif t < 0.75:
        if t < 0.30 or 0.38 < t < 0.48 or 0.56 < t < 0.62: lit = 1.0
        elif 0.30 <= t <= 0.38: lit = 0.35
    # poles
    for x in (330, 750):
        fs(cv, rr(x - 10, 560, x + 10, 610, 3), '#6b7078', 5)
    fs(cv, rr(205, 410, 875, 575, 26), '#2b2d42')
    inner = rr(222, 427, 858, 558, 18)
    cv.drawPath(inner, stroke('#4a4d6a', 4))
    tube = '#ff5fa2' if lit > 0.5 else ('#a6607e' if lit > 0 else '#8d909a')
    if lit > 0:
        g = fill('#ff5fa2', int(200 * lit))
        g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22))
        font = skia.Font(ANTON, 92)
        s = "GRANDMA'S DINER"; w = font.measureText(s)
        cv.drawString(s, 540 - w / 2, 528, font, g)
    font = skia.Font(ANTON, 92)
    s = "GRANDMA'S DINER"; w = font.measureText(s)
    cv.drawString(s, 540 - w / 2, 528, font, stroke('#3a2033' if lit else '#3b3d50', 12))
    cv.drawString(s, 540 - w / 2, 528, font, fill(tube))
    if lit > 0.5:
        cv.drawString(s, 540 - w / 2, 528, font, stroke('#ffd1e6', 2))
    # sparks when dying
    if force is None and 0.62 < t < 0.95:
        k = prog(t, 0.62, 0.95)
        rnd = random.Random(7)
        for i in range(7):
            ang = rnd.uniform(-2.6, -0.5); sp = rnd.uniform(120, 260)
            x = 830 + math.cos(ang) * sp * k; y = 440 + math.sin(ang) * sp * k + 300 * k * k
            sparkle(cv, x, y, 14 * (1 - k) + 4, '#ffe066')

def diner(cv, t, sign=None, door=0.0, open_lit=False):
    # wall
    fs(cv, rr(140, 600, 940, 1200, 0), '#f4efe6')
    # chrome band + checker
    fs(cv, rr(140, 1100, 940, 1200, 0), '#d94b3d')
    for i in range(int(800 / 40)):
        x = 140 + i * 40
        cv.drawRect(skia.Rect.MakeLTRB(x, 1080, x + 20, 1100), fill('#1b1b1f'))
        cv.drawRect(skia.Rect.MakeLTRB(x + 20, 1080, x + 40, 1100), fill('#ffffff'))
    cv.drawRect(skia.Rect.MakeLTRB(140, 1080, 940, 1100), stroke(OUT, 5))
    # awning
    n = 10; aw = 840 / n
    for i in range(n):
        x0 = 120 + i * aw
        c = '#d94b3d' if i % 2 == 0 else '#ffffff'
        p = skia.Path(); p.moveTo(x0, 640); p.lineTo(x0 + aw, 640); p.lineTo(x0 + aw, 715)
        p.quadTo(x0 + aw / 2, 760, x0, 715); p.close()
        cv.drawPath(p, fill(c))
    p = skia.Path(); p.moveTo(120, 640); p.lineTo(960, 640); p.lineTo(960, 715)
    for i in range(n - 1, -1, -1):
        x0 = 120 + i * aw; p.quadTo(x0 + aw / 2, 760, x0, 715)
    p.close(); cv.drawPath(p, stroke(OUT, SW))
    # window
    fs(cv, rr(190, 800, 610, 1060, 10), '#9fd4e8')
    for x in (260, 360, 460, 560):   # empty stools inside
        cv.drawPath(rr(x - 26, 960, x + 26, 978, 9), fill('#5f7f8c'))
        cv.drawPath(rr(x - 5, 978, x + 5, 1040, 3), fill('#5f7f8c'))
    cv.drawPath(rr(200, 930, 600, 945, 4), fill('#6d8f9c'))
    cv.drawPath(poly([(230, 1050), (290, 1050), (430, 810), (370, 810)]), fill('#ffffff', 110))
    cv.drawPath(poly([(320, 1050), (345, 1050), (485, 810), (460, 810)]), fill('#ffffff', 90))
    cv.drawPath(rr(190, 800, 610, 1060, 10), stroke(OUT, SW))
    draw_text(cv, "EST. 1984", 400, 892, 40, '#ffffff', outline=OUT, ow=6)
    # door
    if door <= 0:
        fs(cv, rr(665, 800, 855, 1200, 8), '#2a9d8f')
        fs(cv, rr(695, 835, 825, 990, 8), '#9fd4e8', 6)
        fs(cv, circ(830, 1030, 11), '#f2c14e', 5)
    else:
        fs(cv, rr(665, 800, 855, 1200, 4), '#3a2f2b')
        cv.drawPath(rr(675, 1100, 845, 1200, 0), fill('#5a4a42'))
        sw_ = 190 * (1 - 0.78 * door)
        fs(cv, poly([(855 - sw_, 812), (855, 800), (855, 1200), (855 - sw_, 1186)]), '#2a9d8f')
    # bell
    fs(cv, oval(760, 790, 20, 16), '#f2c14e', 5)
    # tiny closed-looking OPEN sign (unlit)
    if door <= 0:
        fs(cv, rr(712, 905, 808, 960, 8), '#3b3d50' if not open_lit else '#2b2d42', 5)
        draw_text(cv, "OPEN", 760, 947, 40, '#8d909a' if not open_lit else '#ff5fa2')
    # trims
    cv.drawRect(skia.Rect.MakeLTRB(140, 600, 940, 1200), stroke(OUT, SW))
    neon_sign(cv, t, sign)

def street_bg(cv, t, sign=None, door=0.0, open_lit=False):
    shader = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 900)], [col('#7cc8f2'), col('#d4efff')])
    p = skia.Paint(AntiAlias=True); p.setShader(shader)
    cv.drawRect(skia.Rect.MakeLTRB(-600, -900, W + 600, H), p)
    # clouds
    for cx, cy, s in ((180, 230, 1.0), (900, 150, 0.8)):
        x = cx + (t * 12) % 60
        for dx, dy, r in ((0, 0, 50), (55, -20, 62), (115, 0, 48)):
            cv.drawPath(circ(x + dx * s, cy + dy * s, r * s), fill('#ffffff'))
    # far skyline
    for i, (l, top, c) in enumerate(((-40, 300, '#a9c3e8'), (110, 360, '#b9cdee'), (330, 250, '#a9c3e8'), (560, 330, '#b9cdee'), (780, 280, '#a9c3e8'), (960, 350, '#b9cdee'))):
        cv.drawRect(skia.Rect.MakeLTRB(l, top, l + 230, 700), fill(c))
    # neighbour buildings
    building(cv, -220, 470, 140, 1200, '#e07a5f', '#b4533a', 2, 4)
    building(cv, 940, 420, 1300, 1200, '#81b29a', '#4f7f68', 2, 4)
    # neighbour storefront hints
    fs(cv, rr(-40, 950, 110, 1200, 6), '#4a5560')
    fs(cv, rr(970, 950, 1120, 1200, 6), '#4a5560')
    # sidewalk
    cv.drawRect(skia.Rect.MakeLTRB(-50, 1200, W + 50, H), fill('#e8dcc4'))
    cv.drawRect(skia.Rect.MakeLTRB(-50, 1200, W + 50, 1222), fill('#cdbf9f'))
    for i in range(-2, 14):
        x0 = i * 150
        cv.drawLine(x0, 1222, x0 - 260, H, stroke('#cdbf9f', 5))
    for y in (1420, 1700):
        cv.drawLine(-50, y, W + 50, y, stroke('#cdbf9f', 5))
    cv.drawLine(-50, 1200, W + 50, 1200, stroke(OUT, SW))
    diner(cv, t, sign, door, open_lit)

def arm(cv, px, py, ang, sleeve, hand_scale=1.0, palm_up=False, cuff='#22795a', skin=None):
    skin = skin or SKIN
    cv.save(); cv.translate(px, py); cv.rotate(ang)
    fs(cv, rr(-40, -20, 40, 255, 38), sleeve)
    fs(cv, rr(-44, 205, 44, 250, 14), cuff, 6)      # cuff
    if palm_up:
        fs(cv, oval(0, 285, 46 * hand_scale, 40 * hand_scale), skin)
    else:
        fs(cv, circ(0, 285, 42 * hand_scale), skin)
    cv.restore()

DEFAULT_STYLE = dict(skin=SKIN, hair='curly', hair_c=HAIR, jacket='#2f9e6e', cuff='#22795a', shirt='#f6f1e7', pants='#2c3e66', glasses=False, apron=None)
def character(cv, t, st, style=None):
    S = dict(DEFAULT_STYLE); S.update(style or {})
    SK = S['skin']
    # feet at (0,0)
    bob = math.sin(t * 2.4) * 4
    # legs
    for sx in (-1, 1):
        fs(cv, rr(sx * 52 - 42, -340, sx * 52 + 42, -40, 20), S['pants'])
        cv.drawLine(sx * 52 + sx * 10, -300, sx * 52 + sx * 10, -70, stroke('#3d5488', 5))
        # shoes
        fs(cv, rr(sx * 60 - 72, -62, sx * 60 + 72, 6, 30), '#ffffff')
        cv.drawPath(rr(sx * 60 - 72, -14, sx * 60 + 72, 6, 10), fill('#e63946'))
        cv.drawPath(rr(sx * 60 - 72, -62, sx * 60 + 72, 6, 30), stroke(OUT, SW))
    cv.save(); cv.translate(0, bob)
    # torso
    fs(cv, rr(-160, -650, 160, -300, 70), S['jacket'])
    fs(cv, poly([(-55, -650), (55, -650), (30, -330), (-30, -330)]), S['shirt'], 6)
    if S.get('tie'):
        fs(cv, poly([(-20, -645), (20, -645), (30, -420), (0, -385), (-30, -420)]), S['tie'], 5)
    fs(cv, rr(-170, -340, 170, -298, 18), S['cuff'], 6)          # waistband
    if S['apron']:
        fs(cv, rr(-110, -560, 110, -250, 30), S['apron'], 6)
        fs(cv, rr(-60, -430, 60, -370, 10), '#ffffff', 5)
    # collar
    fs(cv, poly([(-95, -660), (-20, -650), (-70, -590)]), S['cuff'], 6)
    fs(cv, poly([(95, -660), (20, -650), (70, -590)]), S['cuff'], 6)
    # arms
    arm(cv, -138, -615, st['larm'], S['jacket'], cuff=S['cuff'], skin=SK)
    arm(cv, 138, -615, st['rarm'], S['jacket'], palm_up=st['rarm'] < -30, cuff=S['cuff'], skin=SK)
    if st.get('hold'): st['hold'](cv)
    # neck
    fs(cv, rr(-38, -700, 38, -640, 12), SK)
    # head
    hx, hy = st.get('head_dx', 0), -840
    cv.save(); cv.translate(hx, hy); cv.rotate(st.get('tilt', 0))
    for sx in (-1, 1):
        fs(cv, circ(sx * 168, 10, 34), SK)
    fs(cv, rr(-170, -170, 170, 175, 150), SK)
    # hair (curly cap)
    hp2 = None
    if S['hair'] == 'curly':
        pts = [(-150, -70, 52), (-110, -130, 58), (-50, -165, 60), (20, -172, 60), (85, -150, 58), (140, -100, 54), (160, -40, 40), (-165, -10, 38)]
        hp2 = skia.Path(); hp2.addRect(skia.Rect.MakeLTRB(-150, -150, 150, -70))
        for x, y, r in pts: hp2 = skia.Op(hp2, circ(x, y, r), skia.PathOp.kUnion_PathOp)
        fs(cv, hp2, S['hair_c'])
    elif S['hair'] == 'bun':
        fs(cv, circ(0, -200, 62), S['hair_c'])
        hp2 = skia.Path(); hp2.addArc(skia.Rect.MakeLTRB(-178, -182, 178, 120), 180, 180); hp2.close()
        hp2 = skia.Op(hp2, rr(-178, -60, -120, 40, 30), skia.PathOp.kUnion_PathOp)
        hp2 = skia.Op(hp2, rr(120, -60, 178, 40, 30), skia.PathOp.kUnion_PathOp)
        fs(cv, hp2, S['hair_c'])
    elif S['hair'] == 'fringe':      # bald on top, side tufts (old man)
        for sx in (-1, 1):
            fs(cv, oval(sx * 150, -55, 38, 66), S['hair_c'])
    elif S['hair'] == 'slick':       # slicked-back hair with a side part (suit)
        hp2 = skia.Path(); hp2.addArc(skia.Rect.MakeLTRB(-178, -196, 178, 30), 180, 180); hp2.close()
        hp2 = skia.Op(hp2, rr(-178, -90, -136, 10, 20), skia.PathOp.kUnion_PathOp)
        hp2 = skia.Op(hp2, rr(136, -90, 178, 10, 20), skia.PathOp.kUnion_PathOp)
        fs(cv, hp2, S['hair_c'])
        p = skia.Path(); p.moveTo(-60, -175); p.quadTo(-40, -130, -70, -88); cv.drawPath(p, stroke('#555a66', 6))
    elif S['hair'] == 'cap':
        hp2 = skia.Path(); hp2.addArc(skia.Rect.MakeLTRB(-176, -190, 176, 60), 180, 180); hp2.close()
        fs(cv, hp2, S['hair_c'])
        fs(cv, rr(-20, -80, 230, -50, 14), S['hair_c'])
        fs(cv, circ(0, -186, 18), '#ffffff', 5)
    # brows
    br = st.get('brow', 0)       # positive = raised/worried
    for sx in (-1, 1):
        y0 = -58 - br * 18
        inner = 10 * br * 1.0
        cv.drawLine(sx * 30, y0 - inner, sx * 100, y0 + inner * 0.3, stroke('#2a2222' if S['hair_c'] != '#d9d9de' else '#9a9aa2', 16))
    # eyes
    blink = st.get('blink', 0)
    er = st.get('eye_r', 1.0)
    lx, ly = st.get('look', (0, 0))
    for sx in (-1, 1):
        ex, ey = sx * 64, 5
        ry = max(5, 50 * er * (1 - blink))
        fs(cv, oval(ex, ey, 40 * er, ry), '#ffffff', 6)
        if blink < 0.7:
            pr = 20 * st.get('pupil', 1.0)
            cv.drawPath(circ(ex + lx * 14, ey + ly * 18, pr), fill('#1b1b1f'))
            cv.drawPath(circ(ex + lx * 14 - 6, ey + ly * 18 - 7, pr * 0.3), fill('#ffffff'))
    if S['glasses']:
        for sx in (-1, 1): cv.drawPath(circ(sx * 64, 5, 58), stroke(OUT, 9))
        cv.drawLine(-8, 0, 8, 0, stroke(OUT, 9))
    if S.get('shades'):
        for sx in (-1, 1): fs(cv, rr(sx * 64 - 58, -32, sx * 64 + 58, 40, 22), '#15161c', 7)
        cv.drawLine(-8, 0, 8, 0, stroke(OUT, 9))
        for sx in (-1, 1): cv.drawLine(sx * 64 - 34, -18, sx * 64 - 10, -18, stroke('#ffffff', 6, 140))
    # nose
    p = skia.Path(); p.moveTo(-12, 62); p.quadTo(0, 80, 14, 62)
    cv.drawPath(p, stroke('#5e3a25', 6))
    # mouth
    m = st.get('mouth', 'smile')
    if m == 'smile':
        p = skia.Path(); p.moveTo(-48, 104); p.quadTo(0, 145, 48, 104)
        cv.drawPath(p, stroke(OUT, 8))
    elif m == 'grin':
        p = skia.Path(); p.moveTo(-62, 98); p.quadTo(0, 170, 62, 98); p.close()
        fs(cv, p, '#7a2632', 7)
        cv.drawPath(rr(-44, 100, 44, 116, 6), fill('#ffffff'))
    elif m == 'flat':
        p = skia.Path(); p.moveTo(-40, 120); p.quadTo(0, 112, 40, 122)
        cv.drawPath(p, stroke(OUT, 8))
    elif m == 'o':
        fs(cv, oval(0, 122, 22, 30), '#7a2632', 7)
    if S.get('mustache'):
        for sx in (-1, 1): fs(cv, oval(sx * 30, 92, 38, 15), S['mustache'], 5)
    # sweat
    sw = st.get('sweat', 0)
    if sw > 0:
        y = -40 + sw * 50
        p = skia.Path(); p.moveTo(150, y - 34); p.quadTo(170, y, 150, y + 12); p.quadTo(130, y, 150, y - 34); p.close()
        fs(cv, p, '#8fd3ff', 5)
    cv.restore()
    cv.restore()

def key_shape(cv, x, y, rot, sc=1.0):
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(sc, sc)
    # string + tag
    cv.drawLine(-30, -20, -70, -70, stroke('#e63946', 5))
    fs(cv, poly([(-110, -110), (-62, -86), (-80, -48), (-128, -72)]), '#fdf0d5', 5)
    ring = skia.Path(); ring.addCircle(-20, 0, 34)
    hole = skia.Path(); hole.addCircle(-20, 0, 14)
    r2 = skia.Op(ring, hole, skia.PathOp.kDifference_PathOp)
    fs(cv, r2, '#f2c14e', 6)
    fs(cv, rr(10, -11, 120, 11, 6), '#f2c14e', 6)
    fs(cv, poly([(85, 8), (100, 8), (100, 34), (85, 34)]), '#f2c14e', 5)
    fs(cv, poly([(104, 8), (118, 8), (118, 26), (104, 26)]), '#f2c14e', 5)
    cv.restore()

# ---------- HUD ----------
def register_hud(cv, t, t_in=3.0):
    if t < t_in: return
    k = prog(t, t_in, t_in + 0.28)
    sc = lerp(1.9, 1.0, eo_back(k, 2.2)) if k < 1 else 1.0
    cx, cy = 255, 290
    cv.save(); cv.translate(cx, cy); cv.rotate(lerp(-10, -4, eo_cubic(k))); cv.scale(sc, sc)
    # body
    fs(cv, rr(-215, -105, 215, 120, 26), '#2e3440')
    fs(cv, rr(-235, -150, 235, -78, 18), '#e63946')
    draw_text(cv, "CASH IN REGISTER", 0, -95, 52, '#ffffff', outline=OUT, ow=6)
    fs(cv, rr(-190, -60, 190, 95, 14), '#16301f', 6)
    # digits roll from 5000 to 50
    r = prog(t, t_in + 0.05, t_in + 0.75)
    amt = 50 + (5000 - 50) * (1 - eo_cubic(r)) ** 2 if r < 1 else 50
    s = f"${amt:,.2f}"
    glow = fill('#7CFF6B', 140); glow.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
    size = 120 if len(s) <= 6 else 96
    font = skia.Font(ANTON, size); w = font.measureText(s)
    cv.drawString(s, -w / 2, 60, font, glow)
    cv.drawString(s, -w / 2, 60, font, fill('#9dff8f'))
    cv.restore()

def rent_sign(cv, t, t_in=5.3):
    if t < t_in: return
    k = prog(t, t_in, t_in + 0.35)
    drop = lerp(-520, 0, eo_cubic(k))
    tt = max(0.0, t - t_in - 0.2)
    ang = 14 * math.exp(-2.2 * tt) * math.cos(9 * tt) if t > t_in + 0.2 else 14
    px, py = 830, -10 + drop
    cv.save(); cv.translate(px, py); cv.rotate(ang)
    for sx in (-1, 1):
        for j in range(7):
            cv.drawPath(oval(sx * 140, 20 + j * 30, 9, 15), stroke('#5b5f66', 6))
    fs(cv, rr(-200, 215, 200, 470, 22), '#f2a541')
    cv.drawPath(rr(-182, 233, 182, 452, 14), stroke('#b8731a', 5))
    for sx in (-1, 1): fs(cv, circ(sx * 140, 236, 12), '#5b5f66', 5)
    draw_text(cv, "RENT DUE IN", 0, 295, 52, '#2b2d42')
    draw_text(cv, "7 DAYS", 0, 385, 96, '#d62828', outline='#ffffff', ow=8)
    draw_text(cv, "$1,000", 0, 442, 46, '#2b2d42')
    cv.restore()

def customers_hud(cv, t, t_in=8.55):
    if t < t_in: return
    k = prog(t, t_in, t_in + 0.25)
    sc = lerp(0.3, 1.0, eo_back(k, 2.4)) if k < 1 else 1.0
    cv.save(); cv.translate(540, 560); cv.scale(sc, sc)
    fs(cv, rr(-290, -70, 290, 70, 70), '#ffffff')
    draw_text(cv, "CUSTOMERS", -70, 30, 76, '#2b2d42')
    wob = math.sin((t - t_in) * 18) * 8 * math.exp(-(t - t_in) * 2.5)
    cv.save(); cv.translate(200, 0); cv.rotate(wob)
    fs(cv, circ(0, 0, 54), '#d62828', 6)
    draw_text(cv, "0", 0, 34, 92, '#ffffff')
    cv.restore()
    cv.restore()

# ---------- captions ----------
CAPS = [
    (0.00, 1.10, [("IMAGINE", 0), ("YOUR", 0), ("GRANDMA", 1)]),
    (1.10, 2.60, [("LEAVES", 0), ("YOU", 0), ("HER", 0), ("DINER", 1)]),
    (2.60, 3.80, [("WITH", 0), ("FIFTY", 1), ("DOLLARS", 0)]),
    (3.80, 5.00, [("IN", 0), ("THE", 0), ("REGISTER.", 0)]),
    (5.00, 5.55, [("RENT", 0), ("IS", 0)]),
    (5.55, 6.30, [("$1,000.", 1)]),
    (6.30, 7.50, [("DUE", 0), ("SUNDAY.", 1)]),
    (7.50, 8.40, [("LAST", 0), ("WEEK?", 0)]),
    (8.40, 10.01, [("ZERO", 1), ("CUSTOMERS.", 0)]),
]
def captions(cv, t):
    for t0, t1, words in CAPS:
        if not (t0 <= t < t1): continue
        size = 128
        space = 26
        # wrap into lines of max width 900
        lines, cur, cw = [], [], 0
        for w, hl in words:
            ww = text_w(w, size)
            if cur and cw + space + ww > 900:
                lines.append(cur); cur, cw = [], 0
            cur.append((w, hl, ww)); cw += (space if len(cur) > 1 else 0) + ww
        if cur: lines.append(cur)
        k = prog(t, t0, t0 + 0.13)
        sc = lerp(0.72, 1.0, eo_back(k, 2.0))
        base_y = 1590 - (len(lines) - 1) * 70
        cv.save(); cv.translate(540, base_y); cv.scale(sc, sc)
        for li, line in enumerate(lines):
            tw = sum(x[2] for x in line) + space * (len(line) - 1)
            x = -tw / 2; y = li * 140
            for w, hl, ww in line:
                font = skia.Font(ANTON, size)
                sh = fill('#000000', 110); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6))
                cv.drawString(w, x + 4, y + 10, font, sh)
                cv.drawString(w, x, y, font, stroke('#111111', 16))
                cv.drawString(w, x, y, font, fill('#FFD23F' if hl else '#ffffff'))
                x += ww + space
        cv.restore()

# ---------- overhead scene ----------
def top_person(cv, x, y, body, hair, s=1.6):
    fs(cv, oval(x, y, 17 * s, 11 * s), body, 4)
    fs(cv, circ(x, y - 2 * s, 9 * s), hair, 4)

def roof(cv, l, t, r, b, c, label=None, lc='#ffffff', seed=0):
    fs(cv, rr(l, t, r, b, 6), c)
    cv.drawPath(rr(l + 16, t + 16, r - 16, b - 16, 4), stroke('#000000', 4, 50))
    rnd = random.Random(seed)
    for x, y in ((l + 36, t + 34), (r - 112, t + 34)):
        fs(cv, rr(x, y, x + 70, y + 55, 6), '#c9ccd2', 5)
        cv.drawPath(circ(x + 35, y + 27, 16), stroke('#8a8f99', 4))
    if label:
        draw_text(cv, label, (l + r) / 2, (t + b) / 2 + 60, 92, lc, outline=OUT, ow=8)

PALETTE = ['#e63946', '#f4a261', '#2a9d8f', '#457b9d', '#9b5de5', '#f15bb5', '#00bbf9', '#fee440', '#43aa8b']
HAIRS = ['#1d1a1a', '#5a3825', '#e9c46a', '#8d5524', '#c0c0c0']

def overhead(cv, t):
    lt = t - 7.5
    z = lerp(2.5, 1.0, eo_cubic(prog(lt, 0.0, 1.2)))
    cv.save()
    cv.translate(540, 980); cv.scale(z, z); cv.translate(-540, -980)
    cv.drawRect(skia.Rect.MakeLTRB(-200, -200, W + 200, H + 200), fill('#565c66'))
    # top row
    cv.drawRect(skia.Rect.MakeLTRB(-200, 0, W + 200, 600), fill('#8cc084'))
    for i, (l, r, c) in enumerate(((-40, 300, '#b7b7d9'), (330, 640, '#e9c46a'), (670, 1120, '#a3c4bc'))):
        roof(cv, l, 120, r, 560, c, seed=i + 10)
    cv.drawRect(skia.Rect.MakeLTRB(-200, 560, W + 200, 650), fill('#d8cfbd'))
    # middle row (shops)
    roof(cv, -20, 680, 360, 1160, '#2a9d8f', 'BURGERS', seed=1)
    roof(cv, 380, 740, 700, 1160, '#e04f3f', 'DINER', seed=2)
    roof(cv, 720, 680, 1100, 1160, '#f2c14e', 'TACOS', lc='#ffffff', seed=3)
    for l, r, a in ((-20, 360, '#ffffff'), (380, 700, '#ffffff'), (720, 1100, '#ffffff')):
        n = 8; aw = (r - l) / n
        for i in range(n):
            cv.drawRect(skia.Rect.MakeLTRB(l + i * aw, 1160, l + (i + 1) * aw, 1188), fill('#d94b3d' if i % 2 == 0 else a))
        cv.drawRect(skia.Rect.MakeLTRB(l, 1160, r, 1188), stroke(OUT, 5))
    # sidewalk front
    cv.drawRect(skia.Rect.MakeLTRB(-200, 1188, W + 200, 1300), fill('#d8cfbd'))
    for x in range(-200, W + 200, 90):
        cv.drawLine(x, 1188, x, 1300, stroke('#c6bca6', 3))
    # road
    cv.drawRect(skia.Rect.MakeLTRB(-200, 1300, W + 200, 1530), fill('#4b5058'))
    for x in range(-200, W + 200, 140):
        cv.drawRect(skia.Rect.MakeLTRB(x, 1408, x + 70, 1422), fill('#f1f1f1'))
    cv.drawLine(-200, 1300, W + 200, 1300, stroke(OUT, 6)); cv.drawLine(-200, 1530, W + 200, 1530, stroke(OUT, 6))
    cv.drawRect(skia.Rect.MakeLTRB(-200, 1530, W + 200, 1630), fill('#d8cfbd'))
    cv.drawRect(skia.Rect.MakeLTRB(-200, 1630, W + 200, H + 200), fill('#8cc084'))
    for i, (l, r, c) in enumerate(((-40, 420, '#cdb4db'), (460, 1120, '#ffafcc'))):
        roof(cv, l, 1680, r, 2050, c, seed=i + 20)
    for x in (120, 500, 900):
        fs(cv, circ(x, 1580, 34), '#4f9d55', 5); cv.drawPath(circ(x - 10, 1570, 12), fill('#7cc47f'))
    # cars
    cars = [(1360, 260, '#e63946', 1), (1360, -180, '#457b9d', 1), (1470, 210, '#f4a261', -1), (1470, -150, '#9b5de5', -1)]
    for y, sp, c, d in cars:
        x = ((lt * sp * d + (0 if d > 0 else 1200)) % 1500) - 200
        x = x if d > 0 else 1300 - x
        fs(cv, rr(x - 70, y - 34, x + 70, y + 34, 16), c)
        fx = x + 32 * d
        cv.drawPath(rr(fx - 16, y - 26, fx + 16, y + 26, 6), fill('#bfe3f2'))
        cv.drawPath(rr(x - 40 * d - 10, y - 26, x - 40 * d + 10, y + 26, 5), fill('#bfe3f2'))
    # queues
    rnd = random.Random(42)
    def queue(x0, dx, n, y0):
        for i in range(n):
            x = x0 + i * dx; row = i // 9
            jit = math.sin(lt * 3 + i) * 2
            top_person(cv, x + jit, y0 + (i % 2) * 8 + row * 0, rnd.choice(PALETTE), rnd.choice(HAIRS))
    queue(330, -52, 9, 1218)    # burgers line going left
    queue(250, -52, 7, 1268)
    queue(750, 52, 9, 1218)     # tacos line going right
    queue(830, 52, 7, 1268)
    # pedestrians walking past the diner on far sidewalk
    for i in range(6):
        x = ((lt * 90 + i * 230) % 1400) - 150
        top_person(cv, x, 1575 + (i % 2) * 22, PALETTE[i % len(PALETTE)], HAIRS[i % 5])
    # tumbleweed past the empty diner front
    tk = prog(t, 8.7, 10.6)
    if 8.7 <= t:
        x = lerp(330, 760, tk); y = 1245 - abs(math.sin(tk * 9)) * 18
        cv.save(); cv.translate(x, y); cv.rotate(tk * 720)
        fs(cv, circ(0, 0, 40), '#c9a06b', 5)
        for a in range(0, 360, 45):
            cv.drawLine(0, 0, 37 * math.cos(math.radians(a)), 37 * math.sin(math.radians(a)), stroke('#8a6239', 4))
        cv.restore()
    cv.restore()
    # light vignette
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(540, 960), 1200, [col('#000000', 0), col('#000000', 90)]))
    cv.drawRect(skia.Rect.MakeWH(W, H), p)

# ---------- character state ----------
def char_state(t):
    st = dict(larm=8, rarm=-8, look=(0, 0), brow=0, mouth='smile', blink=0, eye_r=1.0, pupil=1.0, sweat=0, tilt=0)
    # blink at a couple of times
    for bt in (0.9, 4.4, 6.9):
        if bt <= t < bt + 0.14: st['blink'] = 1 - abs((t - bt) / 0.07 - 1)
    # raise hand for key
    r = eo_cubic(prog(t, 0.9, 1.3))
    st['rarm'] = lerp(-8, -72, r)
    if 1.1 <= t < 1.95: st['look'] = (0.7, -0.9); st['brow'] = 0.5; st['mouth'] = 'o'
    if 1.95 <= t < 3.0: st['look'] = (0.9, 0.3); st['mouth'] = 'grin'; st['brow'] = 0.2
    if t >= 3.0:
        st['look'] = (-0.9, -0.9); st['brow'] = 1.0; st['mouth'] = 'flat'; st['tilt'] = -4
        st['eye_r'] = 1.1; st['pupil'] = 0.8
        st['sweat'] = prog(t, 3.5, 4.6)
    if t >= 5.3:
        st['look'] = (0.8, -0.8); st['mouth'] = 'o'; st['eye_r'] = 1.18; st['pupil'] = 0.55; st['tilt'] = 3
        st['sweat'] = prog(t, 5.6, 6.8)
    if t >= 3.0 and t < 3.0 + 0.2: st['tilt'] = -4 + math.sin((t - 3.0) * 60) * 3
    return st

def shake(t):
    s = 0
    for t0, amp in ((3.05, 14), (5.62, 10), (8.55, 6)):
        if t0 <= t < t0 + 0.22:
            k = (t - t0) / 0.22
            s = amp * (1 - k)
    return (math.sin(t * 97) * s, math.cos(t * 83) * s)

def frame(cv, t):
    cv.clear(col('#000000'))
    sx, sy = shake(t)
    cv.save(); cv.translate(sx, sy)
    if t < 7.5:
        z = lerp(1.0, 1.08, eio(prog(t, 0, 7.5)))
        cv.save(); cv.translate(540, 1250); cv.scale(z, z); cv.translate(-540, -1250)
        street_bg(cv, t)
        st = char_state(t)
        cv.save(); cv.translate(410, 1840)
        character(cv, t, st)
        cv.restore()
        # key: falls from above into raised hand (hand world pos computed)
        bob = math.sin(t * 2.4) * 4
        th = math.radians(st['rarm'])
        hx = 410 + 138 + (-285 * math.sin(th)); hy = 1840 - 615 + bob + 285 * math.cos(th)
        if t >= 1.25:
            k = prog(t, 1.25, 1.9)
            if k < 1:
                x = hx + 10; y = lerp(-150, hy - 38, ei_cubic(k))
                key_shape(cv, x, y, lerp(-260, 15, k), 1.0)
            else:
                b = math.sin(min(1, (t - 1.9) / 0.25) * math.pi) * 18 * math.exp(-(t - 1.9) * 3)
                key_shape(cv, hx + 10, hy - 38 - b, 15, 1.0)
                if t < 2.5:
                    kk = prog(t, 1.9, 2.5)
                    for i, (dx, dy) in enumerate(((-90, -70), (80, -100), (110, 10), (-60, 40))):
                        sparkle(cv, hx + dx * (0.6 + kk), hy - 38 + dy * (0.6 + kk), 26 * (1 - kk) + 2)
        cv.restore()
    else:
        overhead(cv, t)
    cv.restore()
    register_hud(cv, t)
    rent_sign(cv, t)
    customers_hud(cv, t)
    captions(cv, t)
    # quick white flash at cut
    if 7.5 <= t < 7.62:
        cv.drawRect(skia.Rect.MakeWH(W, H), fill('#ffffff', int(200 * (1 - (t - 7.5) / 0.12))))

def render_png(t, path):
    surf = skia.Surface(W, H); cv = surf.getCanvas(); frame(cv, t)
    surf.makeImageSnapshot().save(path, skia.kPNG)

def render_range(f0, f1, out):
    tmp = out.replace('.mp4', '.tmp.mp4')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = skia.Surface(W, H); cv = surf.getCanvas()
    for f in range(f0, f1):
        frame(cv, f / FPS)
        arr = surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
        pr.stdin.write(arr.tobytes())
    pr.stdin.close()
    if pr.wait() == 0: os.replace(tmp, out)
    else: sys.exit('ffmpeg failed')


# ================= FULL EPISODE =================
TOTAL = 46.0
CAPS = [
    (0.00, 1.10, [("IMAGINE", 0), ("YOUR", 0), ("GRANDMA", 1)]),
    (1.10, 2.60, [("LEAVES", 0), ("YOU", 0), ("HER", 0), ("DINER", 1)]),
    (2.60, 3.80, [("WITH", 0), ("FIFTY", 1), ("DOLLARS", 0)]),
    (3.80, 5.00, [("IN", 0), ("THE", 0), ("REGISTER.", 0)]),
    (5.00, 5.55, [("RENT", 0), ("IS", 0)]),
    (5.55, 6.30, [("$1,000.", 1)]),
    (6.30, 7.50, [("DUE", 0), ("SUNDAY.", 1)]),
    (7.50, 8.40, [("LAST", 0), ("WEEK?", 0)]),
    (8.40, 10.60, [("ZERO", 1), ("CUSTOMERS.", 0)]),
    (11.00, 11.90, [("BUT", 0), ("GRANDMA'S", 0)]),
    (11.90, 12.90, [("SECRET", 1), ("BURGER", 1)]),
    (12.90, 14.00, [("WAS", 0), ("FAMOUS.", 1)]),
    (14.00, 15.20, [("PEOPLE", 0), ("LINED", 0), ("UP", 0)]),
    (15.20, 16.60, [("AROUND", 0), ("THE", 0), ("BLOCK.", 1)]),
    (16.60, 17.40, [("SO", 0), ("WHY", 1)]),
    (17.40, 18.80, [("IS", 0), ("IT", 0), ("EMPTY?", 1)]),
    (19.60, 20.60, [("\"MY", 0), ("DAD", 0), ("SAID", 0)]),
    (20.60, 21.60, [("THIS", 0), ("PLACE", 0), ("CLOSED", 1)]),
    (21.60, 22.80, [("YEARS", 0), ("AGO.\"", 0)]),
    (23.20, 24.40, [("NOBODY", 1), ("EVEN", 0), ("KNOWS", 0)]),
    (24.40, 25.80, [("YOU'RE", 0), ("OPEN.", 1)]),
    (25.80, 26.80, [("YOU", 0), ("CAN", 0), ("AFFORD", 0)]),
    (26.80, 27.80, [("ONE", 1), ("THING.", 0)]),
    (27.80, 28.80, [("1:", 1), ("GRANDMA'S", 0)]),
    (28.80, 30.00, [("SECRET", 0), ("BURGER.", 0)]),
    (30.00, 30.70, [("2:", 1), ("FIX", 0)]),
    (30.70, 32.00, [("THE", 0), ("SIGN.", 0)]),
    (32.00, 32.90, [("EVERY", 0), ("FOLLOW", 1)]),
    (32.90, 34.00, [("IS", 0), ("A", 0), ("CUSTOMER.", 0)]),
    (34.00, 34.80, [("EVERY", 0), ("LIKE", 1)]),
    (34.80, 36.00, [("IS", 0), ("A", 0), ("DOLLAR.", 0)]),
    (36.00, 37.80, [("COMMENT", 0), ("1", 1), ("OR", 0), ("2.", 1)]),
    (37.80, 38.60, [("THEN", 0), ("YOUR", 0), ("PHONE", 0)]),
    (38.60, 39.80, [("BUZZES.", 1)]),
    (40.00, 41.00, [("\"ACTUALLY...", 0)]),
    (41.00, 41.80, [("I", 0), ("NEED", 0), ("IT", 0)]),
    (41.80, 44.00, [("BY", 0), ("FRIDAY.\"", 1)]),
]

GRANDMA = dict(skin='#a86b4a', hair='bun', hair_c='#d9d9de', jacket='#c8557a', cuff='#9c3d5d', shirt='#fbe3ea', pants='#5a4a6a', glasses=True, apron='#ffffff')
KID = dict(skin='#e0a98a', hair='cap', hair_c='#e63946', jacket='#f4a261', cuff='#d9823b', shirt='#ffffff', pants='#457b9d')

def rent_sign(cv, t, t_in=5.3):
    if t < t_in: return
    k = prog(t, t_in, t_in + 0.35)
    drop = lerp(-520, 0, eo_cubic(k))
    tt = max(0.0, t - t_in - 0.2)
    ang = 14 * math.exp(-2.2 * tt) * math.cos(9 * tt) if t > t_in + 0.2 else 14
    T2 = 43.2
    if t >= T2:
        tt2 = t - T2; ang += 10 * math.exp(-2.5 * tt2) * math.sin(11 * tt2)
    px, py = 830, -10 + drop
    cv.save(); cv.translate(px, py); cv.rotate(ang)
    for sx in (-1, 1):
        for j in range(7):
            cv.drawPath(oval(sx * 140, 20 + j * 30, 9, 15), stroke('#5b5f66', 6))
    hot = t >= T2
    fs(cv, rr(-200, 215, 200, 470, 22), '#f2a541' if not hot else '#ffd6d6')
    cv.drawPath(rr(-182, 233, 182, 452, 14), stroke('#b8731a' if not hot else '#d62828', 5))
    for sx in (-1, 1): fs(cv, circ(sx * 140, 236, 12), '#5b5f66', 5)
    draw_text(cv, "RENT DUE IN", 0, 295, 52, '#2b2d42')
    days = "7 DAYS" if not hot else "5 DAYS"
    sc = 1.0
    if hot: sc = lerp(1.6, 1.0, eo_back(prog(t, T2, T2 + 0.25), 2.2))
    cv.save(); cv.translate(0, 350); cv.scale(sc, sc)
    draw_text(cv, days, 0, 35, 96, '#d62828', outline='#ffffff', ow=8)
    cv.restore()
    draw_text(cv, "$1,000", 0, 442, 46, '#2b2d42')
    cv.restore()

def customers_hud(cv, t, t_in=8.55, pos=(540, 560), sc0=1.0):
    if t < t_in: return
    k = prog(t, t_in, t_in + 0.25)
    sc = (lerp(0.3, 1.0, eo_back(k, 2.4)) if k < 1 else 1.0) * sc0
    cv.save(); cv.translate(*pos); cv.scale(sc, sc)
    fs(cv, rr(-290, -70, 290, 70, 70), '#ffffff')
    draw_text(cv, "CUSTOMERS", -70, 30, 76, '#2b2d42')
    wob = math.sin((t - t_in) * 18) * 8 * math.exp(-(t - t_in) * 2.5)
    cv.save(); cv.translate(200, 0); cv.rotate(wob)
    fs(cv, circ(0, 0, 54), '#d62828', 6)
    draw_text(cv, "0", 0, 34, 92, '#ffffff')
    cv.restore(); cv.restore()

def burger(cv, x, y, s=1.0):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    p = skia.Path(); p.moveTo(-110, 10); p.quadTo(-110, -95, 0, -95); p.quadTo(110, -95, 110, 10); p.close()
    fs(cv, p, '#e9a23b')
    for sx, sy in ((-50, -55), (-10, -70), (35, -52), (60, -30), (-75, -25), (5, -35)):
        cv.drawPath(oval(sx, sy, 7, 4), fill('#fff4d6'))
    wav = skia.Path(); wav.moveTo(-118, 10)
    for i in range(12): wav.quadTo(-108 + i * 20, 32, -98 + i * 20, 12)
    wav.lineTo(118, 22); wav.lineTo(-118, 22); wav.close()
    fs(cv, wav, '#6cc24a', 5)
    fs(cv, poly([(-115, 18), (115, 18), (80, 45), (60, 25), (20, 50), (-10, 25), (-50, 48), (-80, 25)]), '#ffd23f', 5)
    fs(cv, rr(-112, 26, 112, 64, 18), '#7a3e1d')
    fs(cv, rr(-108, 62, 108, 100, 16), '#e9a23b')
    cv.restore()

def wrench(cv, x, y, ang, s=1.0):
    cv.save(); cv.translate(x, y); cv.rotate(ang); cv.scale(s, s)
    fs(cv, rr(-16, -20, 16, 170, 14), '#b8bec9')
    head = skia.Op(circ(0, -40, 46), rr(-14, -100, 14, -40, 4), skia.PathOp.kDifference_PathOp)
    fs(cv, head, '#b8bec9')
    cv.restore()

def side_person(cv, x, feet, s, body, hair, skin):
    cv.save(); cv.translate(x, feet); cv.scale(s, s)
    for sx in (-1, 1): fs(cv, rr(sx * 22 - 16, -120, sx * 22 + 16, 0, 10), '#2c3e66', 5)
    fs(cv, rr(-55, -250, 55, -110, 30), body, 5)
    fs(cv, circ(0, -300, 58), skin, 5)
    hp = skia.Path(); hp.addArc(skia.Rect.MakeLTRB(-60, -362, 60, -250), 180, 180); hp.close()
    fs(cv, hp, hair, 5)
    for sx in (-1, 1): cv.drawPath(circ(sx * 20, -296, 7), fill('#1b1b1f'))
    cv.restore()

SKINS = ['#8d5a3b', '#e0a98a', '#c68642', '#f1c27d', '#5c3a21']

def sepia_layer(cv):
    o, q = 0.4, 0.6
    m = [o + q*1.12*.299, q*1.12*.587, q*1.12*.114, 0, 0.02,
         q*.97*.299, o + q*.97*.587, q*.97*.114, 0, 0.0,
         q*.74*.299, q*.74*.587, o + q*.74*.114, 0, -0.02,
         0, 0, 0, 1, 0]
    p = skia.Paint(); p.setColorFilter(skia.ColorFilters.Matrix(m))
    cv.saveLayer(None, p)

def flashback(cv, t):
    lt = t - 11.0
    sepia_layer(cv)
    z = lerp(1.0, 1.07, prog(lt, 0, 5.6))
    cv.save(); cv.translate(540, 1100); cv.scale(z, z); cv.translate(-540, -1100)
    street_bg(cv, t, sign='on', open_lit=True)
    # the line: people from the door going left, two rows
    rnd = random.Random(5)
    for i in range(16):
        x = 740 - i * 58; feet = 1300 + (i % 2) * 18
        bob = abs(math.sin(lt * 5 + i)) * 6
        side_person(cv, x, feet - bob, 0.62, rnd.choice(PALETTE), rnd.choice(HAIRS), rnd.choice(SKINS))
    for i in range(14):
        x = 1100 - i * 70; feet = 1420
        side_person(cv, x, feet - abs(math.sin(lt * 4 + i * 1.3)) * 6, 0.78, rnd.choice(PALETTE), rnd.choice(HAIRS), rnd.choice(SKINS))
    # grandma serving the burger
    st = dict(larm=8, rarm=-70, look=(0.4, -0.2), brow=0.1, mouth='grin', blink=0, eye_r=1.0, pupil=1.0, sweat=0, tilt=2)
    if 2.1 < lt < 2.24: st['blink'] = 1
    cv.save(); cv.translate(420, 1880); cv.scale(0.95, 0.95)
    th = math.radians(-70)
    hx = 138 - 285 * math.sin(th); hy = -615 + 285 * math.cos(th)
    st['hold'] = lambda c: burger(c, hx + 20, hy - 80, 0.95 + 0.04 * math.sin(lt * 6))
    character(cv, t, st, GRANDMA)
    cv.restore()
    cv.restore()
    cv.restore()
    # old-film overlay
    rnd = random.Random(int(t * 30))
    for _ in range(26):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        cv.drawPath(circ(x, y, rnd.uniform(1, 3)), fill('#fff8e8', rnd.randint(40, 120)))
    if rnd.random() < 0.5:
        x = rnd.uniform(80, 1000); cv.drawLine(x, 0, x + rnd.uniform(-20, 20), H, stroke('#fff8e8', 2, 60))
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(540, 960), 1150, [col('#000000', 0), col('#2b1a0a', 120)]))
    cv.drawRect(skia.Rect.MakeWH(W, H), p)
    # stamp
    k = prog(lt, 0.1, 0.35)
    cv.save(); cv.translate(540, 250); cv.rotate(-6); cv.scale(lerp(1.8, 1, eo_back(k)), lerp(1.8, 1, eo_back(k)))
    fs(cv, rr(-230, -75, 230, 75, 16), '#f6e7c8', 8, '#7a4b1e')
    draw_text(cv, "1984", 0, 50, 140, '#7a4b1e')
    cv.restore()

def present(cv, t):
    lt = t - 16.6
    door = eo_cubic(prog(t, 18.8, 19.15))
    zk = eio(prog(t, 22.9, 23.9))
    z = lerp(1.0, 1.55, zk)
    fx, fy = lerp(540, 540, zk), lerp(1250, 500, zk)
    cv.save(); cv.translate(540, lerp(1250, 830, zk)); cv.scale(z, z); cv.translate(-fx, -fy)
    sign = 'off'
    if 24.9 < t < 25.05 or 25.12 < t < 25.18: sign = 'on'
    street_bg(cv, t, sign=sign, door=door)
    # kid in doorway
    if t >= 19.1:
        kk = eo_back(prog(t, 19.1, 19.45))
        kst = dict(larm=8, rarm=10, look=(-0.9, 0.1), brow=0.3, mouth='smile', blink=0, eye_r=1.0, pupil=1.0, sweat=0, tilt=lerp(-25, -6, kk))
        if 19.6 <= t < 22.8:
            kst['mouth'] = 'o' if int((t - 19.6) / 0.13) % 2 == 0 else 'flat'
        cv.save()
        cv.clipRect(skia.Rect.MakeLTRB(665, 760, 860, 1200))
        cv.translate(lerp(900, 735, kk), 1200); cv.scale(0.38, 0.38)
        character(cv, t, kst, KID)
        cv.restore()
        # redraw door slab on top (it is in front of the kid's right side)
        sw_ = 190 * (1 - 0.78 * door)
        fs(cv, poly([(855 - sw_, 812), (855, 800), (855, 1200), (855 - sw_, 1186)]), '#2a9d8f')
    # bell wiggle
    if 18.8 <= t < 19.6:
        a = math.sin((t - 18.8) * 40) * 20 * (1 - prog(t, 18.8, 19.6))
        cv.save(); cv.translate(760, 775); cv.rotate(a); fs(cv, oval(0, 15, 22, 18), '#f2c14e', 5); cv.restore()
        for i in range(3):
            cv.drawLine(800 + i * 6, 760 - i * 18, 830 + i * 10, 750 - i * 24, stroke(OUT, 5))
    st = dict(larm=8, rarm=-8, look=(0, 0), brow=0.6, mouth='flat', blink=0, eye_r=1.0, pupil=1.0, sweat=0, tilt=0)
    if t < 18.8:
        st['look'] = (math.sin(lt * 4) * 0.9, -0.2); st['brow'] = 0.8
    else:
        st['look'] = (1.0, -0.1); st['tilt'] = 5
    if t >= 21.6:
        st['eye_r'] = 1.2; st['pupil'] = 0.45; st['mouth'] = 'o'; st['sweat'] = prog(t, 21.8, 22.8)
    cv.save(); cv.translate(410, 1840); character(cv, t, st); cv.restore()
    # question mark
    if 17.4 <= t < 18.8:
        k = eo_back(prog(t, 17.4, 17.65))
        cv.save(); cv.translate(560, 760); cv.rotate(10 + math.sin(t * 6) * 6); cv.scale(k, k)
        draw_text(cv, "?", 0, 60, 200, '#FFD23F', outline=OUT, ow=12)
        cv.restore()
    cv.restore()

def dark_bg(cv, a='#2b2d42', b='#1a1b29'):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, H)], [col(a), col(b)]))
    cv.drawRect(skia.Rect.MakeWH(W, H), p)
    for i in range(0, 14):
        cv.drawLine(-200 + i * 120, H, 200 + i * 120, 0, stroke('#ffffff', 2, 12))

def choice_card(cv, t, cx, cy, num, label, art, t_in, hl=0.0):
    if t < t_in: return
    k = eo_back(prog(t, t_in, t_in + 0.3), 2.0)
    pulse = 1 + 0.03 * math.sin(t * 7) * hl
    cv.save(); cv.translate(cx, cy); cv.scale(k * pulse, k * pulse); cv.rotate(-3 if num == '1' else 3)
    fs(cv, rr(-235, -330, 235, 330, 34), '#fdf0d5', 9)
    fs(cv, rr(-205, -300, 205, 160, 22), '#ffe3b0' if num == '1' else '#cfe8ef', 6)
    art(cv)
    draw_text(cv, label[0], 0, 232, 64, '#2b2d42')
    draw_text(cv, label[1], 0, 300, 64, '#d62828')
    fs(cv, circ(-190, -300, 70), '#d62828' if num == '1' else '#2a9d8f', 8)
    draw_text(cv, num, -190, -258, 120, '#ffffff')
    cv.restore()

def art_burger(cv): burger(cv, 0, -80, 1.45)
def art_sign(cv):
    fs(cv, rr(-170, -200, 170, -60, 20), '#2b2d42')
    font = skia.Font(ANTON, 84); w = font.measureText("DINER")
    cv.drawString("DINER", -w / 2, -95, font, fill('#8d909a'))
    wrench(cv, 40, 20, 40, 1.0)
    sparkle(cv, -120, 60, 26); sparkle(cv, 140, -10, 18)

def choice_scene(cv, t):
    dark_bg(cv)
    hl1 = 1.0 if 27.8 <= t < 30.0 or t >= 36.0 else 0.0
    hl2 = 1.0 if 30.0 <= t < 32.0 or t >= 36.0 else 0.0
    # empty slots before reveal
    for cx in (290, 790):
        if t < (27.8 if cx == 290 else 30.0):
            cv.drawPath(rr(cx - 235, 980 - 330, cx + 235, 980 + 330, 34), stroke('#ffffff', 6, 90))
            draw_text(cv, "?", cx, 1050, 220, '#ffffff', a=90)
    choice_card(cv, t, 290, 980, '1', ("GRANDMA'S", "SECRET BURGER"), art_burger, 27.8, hl1)
    choice_card(cv, t, 790, 980, '2', ("FIX THE", "NEON SIGN"), art_sign, 30.0, hl2)
    if t >= 27.8:
        k = eo_back(prog(t, 30.0, 30.3))
        if t >= 30.0:
            cv.save(); cv.translate(540, 1000); cv.scale(k, k)
            fs(cv, circ(0, 0, 70), '#FFD23F', 8)
            draw_text(cv, "OR", 0, 32, 84, '#1b1b1f')
            cv.restore()

def icon_follow(cv, x, y, s):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    fs(cv, circ(0, 0, 90), '#ffffff', 8)
    fs(cv, circ(-10, -22, 30), '#2b2d42', 0)
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(-62, 12, 42, 100), 180, 180); p.close(); fs(cv, p, '#2b2d42', 0)
    fs(cv, circ(52, 40, 32), '#e63946', 6)
    cv.drawLine(52, 24, 52, 56, stroke('#ffffff', 9)); cv.drawLine(36, 40, 68, 40, stroke('#ffffff', 9))
    cv.restore()

def icon_heart(cv, x, y, s):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    p = skia.Path(); p.moveTo(0, 70); p.cubicTo(-120, -10, -70, -110, 0, -50); p.cubicTo(70, -110, 120, -10, 0, 70); p.close()
    fs(cv, p, '#e63946', 9)
    cv.drawPath(oval(-40, -40, 16, 10), fill('#ffffff', 160))
    cv.restore()

def mechanic_scene(cv, t):
    dark_bg(cv, '#26314a', '#151a28')
    k1 = eo_back(prog(t, 32.0, 32.3)); k2 = eo_back(prog(t, 34.0, 34.3))
    if t >= 32.0:
        cv.save(); cv.translate(0, 0)
        icon_follow(cv, 260, 820, k1 * 1.2)
        draw_text(cv, "=", 470, 860, 120, '#ffffff', a=int(255 * clamp(k1)))
        cv.save(); cv.translate(760, 820); cv.scale(k1, k1)
        fs(cv, rr(-230, -80, 230, 80, 80), '#ffffff')
        draw_text(cv, "1 CUSTOMER", 0, 32, 84, '#2b2d42')
        cv.restore(); cv.restore()
        # +1 float
        f = prog(t, 32.4, 33.4)
        if 0 < f < 1:
            draw_text(cv, "+1", 840, 700 - 140 * f, 100, '#7CFF6B', outline=OUT, ow=10, a=int(255 * (1 - f)))
    if t >= 34.0:
        icon_heart(cv, 260, 1130, k2 * 1.25)
        draw_text(cv, "=", 470, 1170, 120, '#ffffff', a=int(255 * clamp(k2)))
        cv.save(); cv.translate(760, 1130); cv.scale(k2, k2)
        fs(cv, rr(-230, -80, 230, 80, 80), '#9dff8f')
        draw_text(cv, "$1", 0, 32, 96, '#16301f')
        cv.restore()
        # coin flies to register
        f = prog(t, 34.4, 35.1)
        if 0 < f < 1:
            x = lerp(760, 255, eio(f)); y = lerp(1130, 290, eio(f)) - math.sin(f * math.pi) * 200
            fs(cv, circ(x, y, 42), '#f2c14e', 7)
            draw_text(cv, "$", x, y + 26, 70, '#b8731a')

def phone_scene(cv, t):
    # dim present street behind
    present_static(cv, t)
    cv.drawRect(skia.Rect.MakeWH(W, H), fill('#0b0d18', 170))
    k = eo_cubic(prog(t, 37.85, 38.35))
    y0 = lerp(H + 100, 520, k)
    bx = 0
    if 38.5 <= t < 39.5:
        bx = math.sin(t * 120) * 12 * (1 if int((t - 38.5) / 0.25) % 2 == 0 else 0.2)
    cv.save(); cv.translate(540 + bx, y0)
    fs(cv, rr(-300, 0, 300, 1000, 70), '#1b1b1f', 8)
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 30), skia.Point(0, 976)], [col('#5b6ee1'), col('#c86dd7')]))
    cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-276, 24, 276, 976), 52, 52), p)
    cv.drawPath(rr(-70, 40, 70, 78, 19), fill('#1b1b1f'))
    draw_text(cv, "6:47", 0, 260, 150, '#ffffff', a=220)
    draw_text(cv, "THURSDAY", 0, 320, 44, '#ffffff', a=200)
    # notification
    if t >= 39.3:
        kn = eo_back(prog(t, 39.3, 39.6))
        cv.save(); cv.translate(0, 470); cv.scale(kn, kn)
        h2 = 120 if t < 41.0 else (210 if t < 41.8 else 290)
        fs(cv, rr(-255, -70, 255, h2, 34), '#ffffff', 6)
        fs(cv, circ(-195, -10, 38), '#d62828', 5)
        draw_text(cv, "L", -195, 12, 56, '#ffffff')
        cv.drawString("LANDLORD", -140, 6, skia.Font(ANTON, 48), fill('#1b1b1f'))
        cv.drawString("now", 160, 2, skia.Font(ANTON, 32), fill('#8a8f99'))
        if t < 40.0:
            for i in range(3):
                a = 0.5 + 0.5 * math.sin(t * 10 - i)
                cv.drawPath(circ(-130 + i * 34, 70, 11), fill('#8a8f99', int(120 + 120 * a)))
        else:
            cv.drawString("Actually...", -230, 85, skia.Font(ANTON, 58), fill('#2b2d42'))
            if t >= 41.0:
                cv.drawString("I need it by", -230, 170, skia.Font(ANTON, 58), fill('#2b2d42'))
                if t >= 41.8:
                    kf = eo_back(prog(t, 41.8, 42.05), 2.5)
                    cv.save(); cv.translate(-230, 260); cv.scale(kf, kf)
                    cv.drawString("FRIDAY.", 0, 0, skia.Font(ANTON, 90), fill('#d62828'))
                    cv.restore()
        cv.restore()
    cv.restore()

def present_static(cv, t):
    street_bg(cv, t, sign='off')
    st = dict(larm=8, rarm=-8, look=(0.2, 0.6), brow=1.0, mouth='o', blink=0, eye_r=1.2, pupil=0.5, sweat=1.0, tilt=0)
    cv.save(); cv.translate(410, 1840); character(cv, t, st); cv.restore()

def end_card(cv, t):
    k = eo_back(prog(t, 44.0, 44.35))
    cv.drawRect(skia.Rect.MakeWH(W, H), fill('#0b0d18', 120))
    cv.save(); cv.translate(540, 1090); cv.scale(k, k); cv.rotate(-3)
    fs(cv, rr(-380, -150, 380, 150, 40), '#FFD23F', 10)
    draw_text(cv, "1 OR 2?", 0, 0, 150, '#1b1b1f')
    draw_text(cv, "DAY 2 TOMORROW", 0, 110, 72, '#d62828')
    cv.restore()

def char_state_open(t):
    return char_state(t)

def shake2(t):
    s = 0
    for t0, amp in ((3.05, 14), (5.62, 10), (8.55, 6), (21.6, 8), (43.2, 16)):
        if t0 <= t < t0 + 0.22:
            s = amp * (1 - (t - t0) / 0.22)
    return (math.sin(t * 97) * s, math.cos(t * 83) * s)

def frame(cv, t):
    cv.clear(col('#000000'))
    sx, sy = shake2(t)
    cv.save(); cv.translate(sx, sy)
    show_hud = True; cust = None
    if t < 7.5:
        z = lerp(1.0, 1.08, eio(prog(t, 0, 7.5)))
        cv.save(); cv.translate(540, 1250); cv.scale(z, z); cv.translate(-540, -1250)
        street_bg(cv, t)
        st = char_state(t)
        cv.save(); cv.translate(410, 1840); character(cv, t, st); cv.restore()
        bob = math.sin(t * 2.4) * 4
        th = math.radians(st['rarm'])
        hx = 410 + 138 + (-285 * math.sin(th)); hy = 1840 - 615 + bob + 285 * math.cos(th)
        if t >= 1.25:
            k = prog(t, 1.25, 1.9)
            if k < 1:
                key_shape(cv, hx + 10, lerp(-150, hy - 38, ei_cubic(k)), lerp(-260, 15, k), 1.0)
            else:
                b = math.sin(min(1, (t - 1.9) / 0.25) * math.pi) * 18 * math.exp(-(t - 1.9) * 3)
                key_shape(cv, hx + 10, hy - 38 - b, 15, 1.0)
                if t < 2.5:
                    kk = prog(t, 1.9, 2.5)
                    for dx, dy in ((-90, -70), (80, -100), (110, 10), (-60, 40)):
                        sparkle(cv, hx + dx * (0.6 + kk), hy - 38 + dy * (0.6 + kk), 26 * (1 - kk) + 2)
        cv.restore()
    elif t < 11.0:
        overhead(cv, t); cust = ((540, 560), 1.0)
    elif t < 16.6:
        flashback(cv, t); show_hud = False
    elif t < 25.8:
        present(cv, t)
    elif t < 32.0:
        choice_scene(cv, t)
    elif t < 36.0:
        mechanic_scene(cv, t); cust = ((540, 610), 0.85)
    elif t < 37.8:
        choice_scene(cv, t)
    else:
        phone_scene(cv, t)
    cv.restore()
    if show_hud:
        register_hud(cv, t)
        rent_sign(cv, t)
        if cust: customers_hud(cv, t, 8.55 if t < 11 else 32.0, cust[0], cust[1])
    if t >= 44.0: end_card(cv, t)
    if t < 44.0: captions(cv, t)
    # flashes at hard cuts
    for c in (7.5, 11.0, 16.6, 25.8):
        if c <= t < c + 0.12:
            cv.drawRect(skia.Rect.MakeWH(W, H), fill('#ffffff', int(190 * (1 - (t - c) / 0.12))))
    if 43.2 <= t < 43.35:
        cv.drawRect(skia.Rect.MakeWH(W, H), fill('#ff2a2a', int(110 * (1 - (t - 43.2) / 0.15))))

def render_png(t, path):
    surf = skia.Surface(W, H); cv = surf.getCanvas(); frame(cv, t)
    surf.makeImageSnapshot().save(path, skia.kPNG)

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'stills':
        for t in map(float, sys.argv[2:]):
            render_png(t, f'/home/claude/diner/f_{t:05.2f}.png')
    else:
        render_range(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
