"""Our Diner Day 3 "The Envelope" (owner VO 2026-12-11). Everything timed in VO seconds (VO starts at 0).
Reuses full.py / day2.py / day2_final.py drawing kit. New: old man + envelope + $300 check, 1984 flashback,
man in a suit with a briefcase of cash, recipe locked in the briefcase, keep-vs-sell choice.
Usage:
  python3 day3.py sheet out.jpg T1 T2 ...     -> contact sheet
  python3 day3.py render out.mp4 [f0 f1]      -> silent visuals, 30 fps
  python3 day3.py audio outdir                -> outdir/music.wav, outdir/sfx.wav
"""
import math, random, sys, os, json, subprocess, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import full as F
import day2 as D
import day2_final as P
from full import (skia, W, H, FPS, OUT, col, clamp, lerp, prog, eo_cubic, ei_cubic, eo_back, eio,
                  fill, stroke, fs, rr, circ, oval, poly, draw_text, sparkle, character, burger, dark_bg, side_person, ANTON)
from day2_final import seg, zoom_at, big_register, heart, tag, hand_text, flash

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(HERE, '..', '..', 'episodes', '2026-12-11-our-diner-day3')

# ---- numbers as recorded in the owner's VO (Day 2 IG likes 76; vote IG+YT keep 5 vs change 4)
REG0, LIKES, REG1, REG2 = 234, 76, 310, 88
CUST0, CUST = 35, 74
D.CFG.update(days_from=4, days_to=3)
VO_END = 79.8
END_T = 79.45
DUR = 82.0

BENNY = dict(apron='#ffffff')
OLDMAN = dict(skin='#a86b4a', hair='fringe', hair_c='#d9d9de', jacket='#8b5e3c', cuff='#6b4528', shirt='#f3ead7',
              pants='#4a4f5c', glasses=True, mustache='#d9d9de')
YOUNG = dict(skin='#a86b4a', hair='curly', hair_c='#1d1a1a', jacket='#7d8597', cuff='#5c6370', shirt='#e9e4d8', pants='#4a4f5c')
SUIT = dict(skin='#f1c27d', hair='slick', hair_c='#22201f', jacket='#22252e', cuff='#15171d', shirt='#ffffff', pants='#22252e',
            tie='#c1121f', shades=True)
GRANDMA = F.GRANDMA

def B(**kw):
    s = dict(larm=8, rarm=-8, look=(0, 0), brow=0.0, mouth='smile', blink=0, eye_r=1.0, pupil=1.0, sweat=0, tilt=0); s.update(kw); return s

def talk(T, spans):
    for a, b in spans:
        if a <= T < b: return 'o' if int(T * 8) % 2 == 0 else 'flat'
    return None

# ------------------------------------------------------------------ captions from the real VO words
HL = {'56%', 'keep', 'prices.', '99', 'grandma', 'worked.', '74', 'line', '76', '$76', 'math.', '$4', 'cents.', 'broke.', '$310,',
      '$88.', 'four', 'days', 'old', 'envelope', 'free', '1984,', 'nothing.', 'never', 'check,', '$300.', 'condition,', 'suit',
      '$2,000', '$2,000.', 'recipe.', 'tonight,', 'paid,', 'saved.', 'forever.', '1:', '2:', 'sell', 'follow', 'like', 'three', 'rent'}
def load_words():
    raw = json.load(open(os.path.join(EP, 'words.json')))
    out = []
    for a, b, w in raw:                       # merge whisper's split numbers: "$2" ",000" -> "$2,000" ; "56" "%" -> "56%"
        if out and (w.startswith(',000') or w == '%'):
            pa, pb, pw = out[-1]
            if w.startswith(',000') and not pw.startswith('$'): pw = '$' + pw
            out[-1] = [pa, b, pw + w]; continue
        out.append([a, b, w])
    for x in out:
        lw = x[2].lower()
        if lw == 'one,' and out.index(x) > 0: x[2] = '1:'
        if lw == 'two,': x[2] = '2:'
    return out
def build_caps():
    ws = load_words()
    caps, cur = [], []
    for i, (a, b, w) in enumerate(ws):
        cur.append((a, b, w))
        brk = w[-1] in '.,?' or len(cur) >= 3
        if i + 1 < len(ws) and ws[i + 1][0] - b > 0.6: brk = True
        if w.lower() in ('comment', 'a', 'the', 'an', 'in', 'to'): brk = False
        if w in ('1:', '2:'): brk = False
        if brk or i == len(ws) - 1:
            caps.append([cur[0][0], None, [(x[2].upper(), 1 if x[2].lower() in HL or x[2].lower().strip('.,?!') in HL else 0) for x in cur]])
            cur = []
    for i, c in enumerate(caps):
        nxt = caps[i + 1][0] if i + 1 < len(caps) else c[0] + 1.2
        c[1] = min(nxt, c[0] + 3.0)
    return [tuple(c) for c in caps]
CAPS = build_caps()

# ------------------------------------------------------------------ props
def envelope(cv, x, y, s, open_k=0.0, rot=0):
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(s, s)
    fs(cv, rr(-150, -95, 150, 95, 10), '#f4ecd8', 7)
    if open_k <= 0:
        cv.drawPath(poly([(-150, -95), (0, 15), (150, -95)]), stroke(OUT, 6))
    else:  # flap flips up
        fy = lerp(15, -205, eo_cubic(open_k))
        fs(cv, poly([(-150, -95), (0, fy), (150, -95)]), '#e8dcc0', 6)
    cv.drawPath(poly([(-150, 95), (-10, -5)]), stroke('#d8cbb0', 4)); cv.drawPath(poly([(150, 95), (10, -5)]), stroke('#d8cbb0', 4))
    cv.restore()

def check(cv, x, y, s, T, amt_at=46.72, memo_at=None, rot=-3):
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(s, s)
    fs(cv, rr(-430, -200, 430, 200, 16), '#e3f2e1', 8)
    cv.drawPath(rr(-405, -175, 405, 175, 10), stroke('#9cc59a', 4))
    cv.drawString("FIRST BANK", -380, -125, skia.Font(ANTON, 40), fill('#4f7f68'))
    cv.drawString("No. 1984", 230, -125, skia.Font(ANTON, 36), fill('#4f7f68'))
    cv.drawString("PAY TO", -380, -40, skia.Font(ANTON, 34), fill('#4f7f68'))
    hand_text(cv, "Benny's Diner", -250, -35, 64, '#1d3557')
    cv.drawLine(-260, -20, 160, -20, stroke('#9cc59a', 3))
    fs(cv, rr(190, -90, 400, -5, 10), '#ffffff', 4, '#9cc59a')
    if T >= amt_at:
        k = eo_back(prog(T, amt_at, amt_at + 0.25), 2.3)
        cv.save(); cv.translate(295, -47); cv.scale(lerp(2.2, 1, k), lerp(2.2, 1, k))
        draw_text(cv, "$300.00", 0, 22, 62, '#1d3557'); cv.restore()
    cv.drawString("FOR", -380, 120, skia.Font(ANTON, 34), fill('#4f7f68'))
    cv.drawLine(-300, 128, 60, 128, stroke('#9cc59a', 3))
    if memo_at is not None and T >= memo_at:
        hand_text(cv, "keep her prices", -290, 115, 58, '#b5321f', upto=lerp(0, 15, prog(T, memo_at, memo_at + 1.0)))
    hand_text(cv, "Walter", 150, 115, 66, '#1d3557')
    cv.drawLine(110, 128, 390, 128, stroke('#9cc59a', 3))
    cv.restore()

def cash_stack(cv, x, y, s):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    for i in range(4):
        fs(cv, rr(-110, -40 - i * 26, 110, 0 - i * 26, 8), '#5fae5a', 5)
    fs(cv, rr(-30, -122, 30, -78, 4), '#f2e394', 4)
    draw_text(cv, "$", 0, -88, 40, '#2d6a2d')
    cv.restore()

def briefcase(cv, x, y, s, open_k=0.0, content='cash', T=0.0):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    # handle
    cv.drawPath(rr(-70, -175, 70, -120, 22), stroke(OUT, 26)); cv.drawPath(rr(-70, -175, 70, -120, 22), stroke('#2b1d14', 14))
    if open_k > 0:   # lid swings up behind
        lh = 230 * eo_cubic(open_k)
        fs(cv, rr(-240, -120 - lh, 240, -120, 16), '#4a3326', 7)
        fs(cv, rr(-215, -105 - lh, 215, -125, 10), '#7a1f2b', 0) if lh > 30 else None
    fs(cv, rr(-240, -130, 240, 140, 18), '#5a3d2b', 8)
    if open_k > 0.3:
        fs(cv, rr(-215, -115, 215, 40, 10), '#7a1f2b', 5)
        if content == 'cash':
            for i, cx in enumerate((-130, 0, 130)): cash_stack(cv, cx, 30 - (i % 2) * 6, 0.62)
        elif content == 'recipe':
            pass
    for sx in (-1, 1): fs(cv, rr(sx * 150 - 26, -140, sx * 150 + 26, -105, 6), '#d4a72c', 5)
    cv.drawLine(-240, 60, 240, 60, stroke('#3e2a1d', 6))
    cv.restore()

def recipe_card(cv, x, y, s, rot=-3):
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(s, s)
    fs(cv, rr(-200, -150, 200, 150, 14), '#fdf0d5', 7)
    for i in range(4): cv.drawLine(-180, -70 + i * 50, 180, -70 + i * 50, stroke('#e7c9a9', 3))
    draw_text(cv, "SECRET BURGER", 0, -95, 46, '#7a3e1d')
    for i, ln in enumerate(("1/2 lb beef...", "Butter the bun", "Pinch of love")):
        hand_text(cv, ln, -170, -42 + i * 50, 40, '#5a4a6a')
    cv.restore()

def night(cv, a=120):
    cv.drawRect(skia.Rect.MakeWH(W, H), fill('#0b1030', a))
    for x in (250, 540, 830):
        g = fill('#ffd27a', 70); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 60)); cv.drawPath(circ(x, 260, 120), g)

def vignette(cv, a=170, c=(540, 860)):
    vg = skia.Paint(AntiAlias=True)
    vg.setShader(skia.GradientShader.MakeRadial(skia.Point(*c), 950, [col('#000000', 0), col('#000000', a)]))
    cv.drawRect(skia.Rect.MakeWH(W, H), vg)

def stamp(cv, x, y, text, k, c='#d62828', bg='#ffffff', size=96, rot=-8, w=None):
    if k <= 0: return
    cv.save(); cv.translate(x, y); cv.rotate(rot); kk = eo_back(k, 2.2); cv.scale(lerp(2.0, 1, kk), lerp(2.0, 1, kk))
    ww = (w or D.F.text_w(text, size) + 80) / 2
    fs(cv, rr(-ww, -size * 0.75, ww, size * 0.55, 16), bg, 0)
    cv.drawPath(rr(-ww, -size * 0.75, ww, size * 0.55, 16), stroke(c, 11))
    draw_text(cv, text, 0, size * 0.3, size, c); cv.restore()

def crowd(cv, T, speed=0.22, n=14, seed=21, y=1330, s=0.8):
    rnd = random.Random(seed)
    for i in range(n):
        ph = (T * speed + i / n) % 1.0
        x = lerp(1250, -150, ph)
        side_person(cv, x, y + (i % 2) * 30, s, rnd.choice(F.PALETTE), rnd.choice(F.HAIRS), rnd.choice(F.SKINS))

# ------------------------------------------------------------------ A: vote result (0 - 3.85)
def scene_A(cv, T):
    z = lerp(1.2, 1.0, eo_cubic(prog(T, 0, 0.6)))
    cv.save(); zoom_at(cv, 540, 1150, z)
    D.interior_bg(cv, T)
    m = 'grin' if T >= 2.18 else 'o'
    cv.save(); cv.translate(260, 1420); cv.scale(0.66, 0.66); character(cv, T, B(look=(0.6, -0.4), brow=0.5 if T < 2.18 else -0.2, mouth=m, rarm=-75 if T >= 2.18 else -8), BENNY); cv.restore()
    D.counter(cv, T)
    cv.restore()
    t_out = 3.5
    kout = eo_cubic(prog(T, t_out, t_out + 0.3))
    k = eo_back(prog(T, 0.0, 0.3), 2.2)
    cv.save(); cv.translate(540, 520 - 1100 * kout); cv.rotate(-3); cv.scale(k, k)
    fs(cv, rr(-420, -105, 420, 105, 30), '#FFD23F', 9)
    n = int(round(lerp(0, 56, eo_cubic(prog(T, 0.1, 0.8)))))
    draw_text(cv, f"{n}% OF YOU SAID", 0, -14, 76, '#1b1b1f')
    if T >= 2.18:
        kk = eo_back(prog(T, 2.18, 2.45), 2.4); cv.save(); cv.translate(0, 70); cv.scale(kk, kk)
        draw_text(cv, "KEEP THE PRICES", 0, 0, 66, '#d62828'); cv.restore()
    cv.restore()
    if T >= 0.6:   # top comment pill
        kc = eo_back(prog(T, 0.6, 0.9), 1.8)
        cv.save(); cv.translate(lerp(-500, 640, kc) + 900 * kout, 720); cv.rotate(2)
        fs(cv, rr(-360, -60, 360, 60, 60), '#ffffff', 7)
        fs(cv, circ(-298, 0, 38), '#e76f51', 5); draw_text(cv, "O", -298, 20, 52, '#ffffff')
        cv.drawString("@o_ann_brown_27", -245, -10, skia.Font(ANTON, 34), fill('#8a8f99'))
        cv.drawString("Keep", -245, 38, skia.Font(ANTON, 48), fill('#1b1b1f'))
        F.icon_heart(cv, 260, 0, 0.32); cv.drawString("5", 300, 16, skia.Font(ANTON, 44), fill('#1b1b1f'))
        cv.restore()
    flash(cv, T, 0.0)

# ------------------------------------------------------------------ B: 99c burgers, like Grandma wanted (3.85 - 7.0)
def scene_B(cv, T):
    dark_bg(cv, '#3a2f2b', '#1f1916')
    k = eo_back(prog(T, 3.85, 4.2), 1.6)
    hl = prog(T, 3.95, 4.3)
    s = lerp(1.45, 1.6, prog(T, 3.85, 7.0)) * k
    D.menu_board(cv, 540, lerp(900, 820, eio(prog(T, 5.7, 6.2))), s, highlight=hl)
    if T >= 5.9:   # Grandma's note pinned on
        kk = eo_back(prog(T, 5.9, 6.25), 1.8)
        cv.save(); cv.translate(540, 1330); cv.rotate(-4 + 1.5 * math.sin(T * 2)); cv.scale(kk, kk)
        fs(cv, rr(-320, -95, 320, 115, 12), '#fdf0d5', 7); fs(cv, circ(0, -80, 18), '#d62828', 5)
        hand_text(cv, "Never change the prices.", -285, 0, 72, '#b5321f'); hand_text(cv, "- Grandma", 40, 85, 64, '#b5321f')
        heart(cv, 270, 60, 0.55)
        cv.restore()
    flash(cv, T, 3.85)

# ------------------------------------------------------------------ C1: it worked, 74 customers (7.0 - 10.45)
def scene_C1(cv, T):
    z = lerp(1.0, 1.05, prog(T, 7.0, 10.45))
    cv.save(); zoom_at(cv, 540, 1150, z)
    D.interior_bg(cv, T)
    crowd(cv, T, 0.22, 12, 21, 1330, 0.8)
    D.counter(cv, T)
    cv.save(); cv.translate(830, 1450); cv.scale(0.58, 0.58); character(cv, T, B(look=(-0.6, 0.2), mouth='grin', larm=70 if T > 7.42 else 8, rarm=-70 if T > 7.42 else -8, brow=-0.3), BENNY); cv.restore()
    fs(cv, rr(-100, 1180, W + 100, 1250, 10), '#d94b3d')
    cv.restore()
    if T >= 7.42:
        stamp(cv, 300, 820, "IT WORKED!", prog(T, 7.42, 7.7), c='#2a9d8f', size=84, rot=8)
    # customers pill counts 35 -> 74
    n = int(round(lerp(CUST0, CUST, eo_cubic(prog(T, 8.36, 9.8)))))
    cv.save(); cv.translate(540, 452); cv.scale(0.8, 0.8)
    fs(cv, rr(-330, -75, 330, 75, 75), '#ffffff')
    draw_text(cv, "CUSTOMERS", -80, 32, 80, '#2b2d42')
    pop = 1 + 0.25 * math.exp(-max(0, T - 9.8) * 6) * (T >= 9.8)
    cv.save(); cv.translate(235, 0); cv.scale(pop, pop)
    fs(cv, circ(0, 0, 62), '#2a9d8f', 6); draw_text(cv, str(n), 0, 32, 74, '#ffffff'); cv.restore()
    cv.restore()
    flash(cv, T, 7.0)

# ------------------------------------------------------------------ C2: line out the door (10.45 - 12.0)
def scene_C2(cv, T):
    z = lerp(1.0, 1.06, prog(T, 10.45, 12.0))
    cv.save(); zoom_at(cv, 540, 1200, z)
    F.street_bg(cv, T, sign=False, door=1.0, open_lit=True)
    rnd = random.Random(4)
    for i in range(11):   # queue down the sidewalk, shuffling forward
        x = 650 + i * 95 + (rnd.random() * 10) - 28 * ((T * 1.2) % 1.0)
        side_person(cv, x, 1560 + (i % 2) * 40, 0.95, rnd.choice(F.PALETTE), rnd.choice(F.HAIRS), rnd.choice(F.SKINS))
    cv.restore()
    tag(cv, 760, 1180, "LINE OUT THE DOOR", '#2a9d8f', '#ffffff', 60, eo_back(prog(T, 10.6, 10.9)), rot=-4)
    flash(cv, T, 10.45)

# ------------------------------------------------------------------ D: likes into the register (12.0 - 16.0)
def scene_D(cv, T):
    dark_bg(cv, '#2b2d42', '#14151f')
    g = fill('#FFD23F', 40); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 160)); cv.drawPath(circ(540, 760, 380), g)
    k = eo_back(prog(T, 12.0, 12.3), 1.8)
    amt = lerp(REG0, REG1, eo_cubic(prog(T, 13.9, 15.2)))
    big_register(cv, 540, 760, 1.6 * k, amt)
    if 12.2 <= T < 14.6:
        rnd = random.Random(5)
        for i in range(26):
            t0 = 12.2 + i * 0.07; f = prog(T, t0, t0 + 0.6)
            if 0 < f < 1:
                sx = rnd.choice([-80, W + 80]); sy = rnd.uniform(900, 1500)
                x = lerp(sx, 540, eo_cubic(f)); y = lerp(sy, 760, eo_cubic(f)) - 160 * math.sin(f * math.pi)
                heart(cv, x, y, 0.9 * (1 - 0.5 * f))
    tag(cv, 540, 400, f"+{LIKES} LIKES = +${LIKES}", '#ff3b5c', '#ffffff', 64, eo_back(prog(T, 12.2, 12.5)), rot=-3)
    if T >= 15.18:
        for i in range(6): sparkle(cv, 540 + math.cos(i) * 330 * (0.7 + prog(T, 15.18, 15.8)), 760 + math.sin(i * 1.7) * 200, 26 * (1 - prog(T, 15.18, 15.9)) + 2)
    flash(cv, T, 12.0)

# ------------------------------------------------------------------ E: the math (16.0 - 23.45)
def chalkboard(cv):
    cv.drawRect(skia.Rect.MakeWH(W, H), fill('#3b2a1e'))
    fs(cv, rr(50, 330, 1030, 1420, 20), '#2f4f3e', 14, '#7a4b1e')
    for i in range(30):
        rnd = random.Random(i); cv.drawLine(rnd.uniform(80, 1000), rnd.uniform(360, 1390), rnd.uniform(80, 1000), rnd.uniform(360, 1390), stroke('#ffffff', 2, 10))

def scene_E(cv, T):
    chalkboard(cv)
    k = eo_back(prog(T, 16.0, 16.3))
    cv.save(); cv.translate(540, 450); cv.scale(k, k); draw_text(cv, "BENNY'S MATH", 0, 30, 96, '#f6f1e7'); cv.restore()
    cv.drawLine(260, 500, lerp(260, 820, eo_cubic(prog(T, 16.3, 16.8))), 500, stroke('#f6f1e7', 6))
    # Benny with pencil, little, bottom-left of the board (thinking)
    if T < 18.3:
        cv.save(); cv.translate(540, 1400); cv.scale(0.62 * k, 0.62 * k)
        character(cv, T, B(look=(0.4, -0.7), brow=0.6, mouth='flat', rarm=-80, tilt=6, sweat=prog(T, 17.0, 18.0)), BENNY); cv.restore()
        for i in range(3):
            kk = eo_back(prog(T, 16.6 + i * 0.3, 16.9 + i * 0.3))
            cv.save(); cv.translate(740 + i * 70, 760 - i * 60); cv.scale(kk, kk); draw_text(cv, "?", 0, 0, 110, '#FFD23F', outline=OUT, ow=8); cv.restore()
        return
    # left: burger COSTS $4.00 ; right: SELLS 99c
    kb = eo_back(prog(T, 18.36, 18.7))
    cv.save(); cv.translate(300, 770); cv.scale(kb, kb); burger(cv, 0, 0, 1.25); cv.restore()
    if T >= 19.5:
        kk = prog(T, 19.5, 19.75)
        cv.save(); cv.translate(300, 1010); cv.scale(eo_back(kk, 2.2), eo_back(kk, 2.2))
        draw_text(cv, "COSTS", 0, -20, 58, '#f6f1e7'); draw_text(cv, "$4.00", 0, 80, 120, '#ff6b6b', outline=OUT, ow=8); cv.restore()
    if T >= 21.34:
        ka = eo_back(prog(T, 21.34, 21.6))
        cv.save(); cv.translate(540, 820); cv.scale(ka, ka)
        fs(cv, poly([(-60, -22), (30, -22), (30, -55), (90, 0), (30, 55), (30, 22), (-60, 22)]), '#f6f1e7', 6); cv.restore()
        cv.save(); cv.translate(790, 770); cv.scale(ka, ka)
        fs(cv, circ(0, 0, 120), '#e9c46a', 8); fs(cv, circ(0, 0, 92), '#f4d58d', 5); draw_text(cv, "¢", 0, 40, 120, '#a07c1c'); cv.restore()
    if T >= 21.96:
        kk = prog(T, 21.96, 22.2)
        cv.save(); cv.translate(790, 1010); cv.scale(eo_back(kk, 2.2), eo_back(kk, 2.2))
        draw_text(cv, "SELLS", 0, -20, 58, '#f6f1e7'); draw_text(cv, "99¢", 0, 80, 120, '#7CFF6B', outline=OUT, ow=8); cv.restore()
    if T >= 22.45:
        kk = prog(T, 22.45, 22.7)
        cv.drawLine(200, 1160, lerp(200, 880, eo_cubic(kk)), 1160, stroke('#f6f1e7', 7))
        stamp(cv, 540, 1290, "-$3.01 EVERY BURGER", kk, c='#d62828', bg='#fff3f3', size=78, rot=-4)
    flash(cv, T, 16.0); flash(cv, T, 18.36, '#ffffff', 90)

# ------------------------------------------------------------------ F: busier = broker (23.45 - 30.3)
def scene_F(cv, T):
    tt = T + 1.6 * max(0.0, T - 24.0)            # the line speeds up: busier
    D.interior_bg(cv, T, menu=False)
    crowd(cv, tt, 0.22, 16, 33, 1330, 0.8)
    D.counter(cv, T)
    cv.save(); cv.translate(880, 1460); cv.scale(0.55, 0.55)
    character(cv, T, B(look=(-0.7, -0.5), brow=0.9, mouth='o' if T >= 25.96 else 'flat', sweat=1.0 if T > 24.0 else 0, eye_r=1.2 if T >= 25.96 else 1.0, pupil=0.6 if T >= 25.96 else 1), BENNY); cv.restore()
    fs(cv, rr(-100, 1180, W + 100, 1250, 10), '#d94b3d')
    # register drains 310 -> 88 from 26.36 to 29.2
    r = prog(T, 26.4, 29.2)
    amt = lerp(REG1, REG2, eo_cubic(r))
    red = T >= 26.4
    k = eo_back(prog(T, 23.45, 23.8), 1.8)
    big_register(cv, 540, 640, 1.35 * k, amt, shake=1.0 if 26.4 <= T < 29.2 else 0.0, red=red)
    if 26.4 <= T < 29.8:
        for j in range(18):
            f = prog(T, 26.4 + j * 0.16, 27.3 + j * 0.16)
            if 0 < f < 1: draw_text(cv, "-$3", 540 + (j % 3 - 1) * 200, lerp(860, 1060, f), 76, '#ff5a5a', outline=OUT, ow=8, a=int(255 * (1 - f)))
    if T >= 25.96:
        stamp(cv, 370, 330, "GOING BROKE", prog(T, 25.96, 26.2), size=90, rot=-6)
    flash(cv, T, 23.45)

# ------------------------------------------------------------------ G: rent $1,000, 4 days (30.3 - 33.5)
def scene_G(cv, T):
    dark_bg(cv, '#2b2d42', '#14151f')
    kr = eo_back(prog(T, 30.3, 30.6), 2.0)
    cv.save(); cv.translate(540, lerp(-400, 760, kr)); cv.rotate(-2 + 3 * math.sin((T - 30.3) * 3) * math.exp(-(T - 30.3) * 2))
    fs(cv, rr(-420, -170, 420, 170, 30), '#ffd6d6', 9)
    draw_text(cv, "RENT", -230, -80, 70, '#2b2d42')
    ks = eo_back(prog(T, 30.88, 31.1), 2.4)
    if T >= 30.88:
        cv.save(); cv.translate(0, 40); cv.scale(lerp(1.8, 1, ks), lerp(1.8, 1, ks))
        draw_text(cv, "$1,000", 0, 30, 140, '#d62828', outline='#ffffff', ow=8); cv.restore()
    cv.restore()
    kb = prog(T, 30.7, 31.4)
    cv.save(); cv.translate(540, 1060)
    fs(cv, rr(-420, -36, 420, 36, 36), '#3a3d55', 6)
    fw = -420 + 840 * (REG2 / 1000) * eo_cubic(kb)
    cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-414, -30, max(-380, fw), 30), 30, 30), fill('#ff6b6b'))
    draw_text(cv, f"${REG2} OF $1,000", 0, -60, 52, '#ffffff', outline=OUT, ow=6)
    cv.restore()
    if T >= 31.9:
        stamp(cv, 560, 1290, "4 DAYS LEFT", prog(T, 31.9, 32.15), c='#ffffff', bg='#d62828', size=100, rot=6)
    flash(cv, T, 30.3); flash(cv, T, 31.9, '#ff2a2a', 90, 0.15)

# ------------------------------------------------------------------ H: closing time, the old man and the envelope (33.5 - 38.5)
def scene_H(cv, T):
    z = lerp(1.0, 1.12, eio(prog(T, 33.5, 38.5)))
    cv.save(); zoom_at(cv, 540, 1200, z)
    D.interior_bg(cv, T)
    # CLOSED sign in the window
    cv.save(); cv.translate(140, 700); cv.rotate(3 * math.sin(T * 2)); fs(cv, rr(-110, -45, 110, 45, 10), '#d62828', 6); draw_text(cv, "CLOSED", 0, 22, 60, '#ffffff'); cv.restore()
    # old man walks to the counter (from right) then stands; Benny left wiping counter
    wk = eio(prog(T, 33.6, 35.2))
    x = lerp(1250, 780, wk); feet = 1420 + (-abs(math.sin(T * 9)) * 14 if 33.6 < T < 35.2 else 0)
    om = B(look=(-0.8, 0.3), brow=0.2, mouth='smile', tilt=0)
    cv.save(); cv.translate(x, feet); cv.scale(0.64, 0.64); character(cv, T, om, OLDMAN); cv.restore()
    bst = B(look=(0.8, 0.2), brow=0.2, mouth='smile', larm=8 if T > 35.2 else 30 + 25 * math.sin(T * 6))
    if T >= 37.0: bst.update(look=(0.2, 0.9), brow=0.7, mouth='o')
    cv.save(); cv.translate(260, 1420); cv.scale(0.62, 0.62); character(cv, T, bst, BENNY); cv.restore()
    D.counter(cv, T)
    # envelope slides across the counter 36.1 -> 37.6
    ek = eo_cubic(prog(T, 36.1, 37.5))
    if T >= 35.6:
        envelope(cv, lerp(700, 360, ek), 1195, 0.55, rot=lerp(8, -4, ek))
        fs(cv, circ(lerp(760, 420, ek) if T < 37.5 else lerp(420, 800, eo_cubic(prog(T, 37.5, 38.0))), 1195, 38), OLDMAN['skin'], 6)
    cv.restore()
    night(cv, 115)
    if T >= 37.6:
        g = fill('#FFD23F', int(90 * prog(T, 37.6, 37.9))); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 50))
        cv.drawPath(circ(540 + (360 - 540) * 1.12, 1200 + (1195 - 1200) * 1.12, 150), g)
    flash(cv, T, 33.5)

# ------------------------------------------------------------------ I: old man talks, 1984 flashback (38.5 - 44.75)
def oldman_close(cv, T, cry=False):
    D.interior_bg(cv, T, menu=False)
    st = B(look=(-0.3, 0.2), brow=0.5, mouth=talk(T, [(38.5, 42.6), (43.25, 44.0), (48.2, 50.7)]) or 'smile', tilt=-3)
    if cry: st.update(eye_r=0.9, brow=0.8)
    cv.save(); cv.translate(560, 1650); cv.scale(0.98, 0.98); character(cv, T, st, OLDMAN); cv.restore()
    fs(cv, rr(-100, 1500, W + 100, 1580, 10), '#d94b3d'); fs(cv, rr(-100, 1570, W + 100, H + 50, 0), '#f4efe6')
    night(cv, 105)
    if cry:   # a tear
        f = prog(T, 43.4, 44.6)
        y = lerp(860, 990, f)
        p = skia.Path(); p.moveTo(675, y - 26); p.quadTo(692, y, 675, y + 10); p.quadTo(658, y, 675, y - 26); p.close()
        fs(cv, p, '#8fd3ff', 4)

def flashback1984(cv, T):
    F.sepia_layer(cv)
    z = lerp(1.0, 1.06, prog(T, 39.6, 43.3))
    cv.save(); zoom_at(cv, 540, 1150, z)
    D.interior_bg(cv, T, menu=False)
    cv.save(); cv.translate(280, 1420); cv.scale(0.62, 0.62); character(cv, T, B(look=(0.8, 0.2), mouth='grin', rarm=-60 if T > 40.2 else -8), GRANDMA); cv.restore()
    yst = B(look=(-0.7, 0.4), brow=0.8 if T < 41.0 else -0.2, mouth='flat' if T < 41.0 else 'grin')
    cv.save(); cv.translate(800, 1420); cv.scale(0.6, 0.6); character(cv, T, yst, YOUNG); cv.restore()
    D.counter(cv, T)
    px = lerp(420, 700, eo_cubic(prog(T, 40.2, 40.9)))
    fs(cv, oval(px, 1185, 80, 18), '#ffffff', 5); burger(cv, px, 1150, 0.42)
    if T >= 42.1:   # empty pockets
        draw_text(cv, "$0", 800, 760, 90, '#ffffff', outline=OUT, ow=8, a=int(255 * prog(T, 42.1, 42.3)))
    cv.restore()
    cv.restore()   # end sepia layer
    vignette(cv, 160)
    kk = eo_back(prog(T, 40.46, 40.7), 2.2)
    cv.save(); cv.translate(800, 470); cv.rotate(10); cv.scale(lerp(2, 1, kk) if T >= 40.46 else 0.001, lerp(2, 1, kk) if T >= 40.46 else 0.001)
    fs(cv, rr(-150, -64, 150, 64, 14), '#f6e7c8', 8, '#7a4b1e'); draw_text(cv, "1984", 0, 40, 100, '#7a4b1e'); cv.restore()
    tag(cv, 300, 470, "FREE", '#FFD23F', '#1b1b1f', 80, eo_back(prog(T, 39.86, 40.1)), rot=-8)

def scene_I(cv, T):
    if 39.6 <= T < 43.25:
        flashback1984(cv, T)
        if T < 39.75: cv.drawRect(skia.Rect.MakeWH(W, H), fill('#ffffff', int(200 * (1 - prog(T, 39.6, 39.75)))))
    else:
        oldman_close(cv, T, cry=T >= 43.25)
        if T >= 43.25 and T < 43.4: cv.drawRect(skia.Rect.MakeWH(W, H), fill('#ffffff', int(200 * (1 - prog(T, 43.25, 43.4)))))
    flash(cv, T, 38.5)

# ------------------------------------------------------------------ J: inside, a check, $300; one condition (44.75 - 51.25)
def scene_J(cv, T):
    if T >= 48.2:   # he says the condition
        oldman_close(cv, T)
        check(cv, 540, 430, 0.95, T, amt_at=0, memo_at=49.8, rot=-3)
        stamp(cv, 540, 1130, "ONE CONDITION", prog(T, 48.5, 48.75), c='#d62828', size=80, rot=4)
        flash(cv, T, 48.2)
        return
    dark_bg(cv, '#3a2f2b', '#1f1916')
    g = fill('#FFD23F', 50); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 160)); cv.drawPath(circ(540, 900, 420), g)
    k = eo_back(prog(T, 44.75, 45.05), 1.6)
    ok = prog(T, 44.85, 45.4)
    cy = lerp(1000, 1180, eio(prog(T, 45.7, 46.2)))
    cy_check = lerp(cy, 720, eo_cubic(prog(T, 45.8, 46.5)))
    if T >= 45.8:
        check(cv, 540, cy_check, lerp(0.6, 1.1, eo_cubic(prog(T, 45.8, 46.5))), T, amt_at=46.72, rot=lerp(0, -3, prog(T, 45.8, 46.5)))
    envelope(cv, 540, cy if T < 45.8 else lerp(cy, 1500, eo_cubic(prog(T, 46.0, 46.5))), 1.5 * k, open_k=ok, rot=-2)
    if T >= 46.72:
        for i in range(8):
            kk = prog(T, 46.72, 47.5)
            sparkle(cv, 540 + math.cos(i * 0.8) * 480 * (0.6 + kk * 0.5), 720 + math.sin(i * 1.3) * 260, 30 * (1 - kk) + 3)
    flash(cv, T, 44.75)

# ------------------------------------------------------------------ K: a man in a suit walks in (51.25 - 54.25)
def scene_K(cv, T):
    z = lerp(1.0, 1.06, prog(T, 51.25, 54.25))
    cv.save(); zoom_at(cv, 540, 1150, z)
    D.interior_bg(cv, T)
    wk = eio(prog(T, 52.6, 53.98))
    x = lerp(1300, 760, wk); feet = 1420 + (-abs(math.sin(T * 8)) * 12 if 52.6 < T < 53.98 else 0)
    cv.save(); cv.translate(x, feet); cv.scale(0.7, 0.7); character(cv, T, B(look=(-0.8, 0), brow=-0.6, mouth='flat'), SUIT); cv.restore()
    bst = B(look=(0.9, 0), brow=0.3, mouth='smile')
    if T >= 52.9: bst.update(eye_r=1.25, pupil=0.6, brow=1.0, mouth='o', sweat=prog(T, 53.2, 54.0))
    cv.save(); cv.translate(230, 1420); cv.scale(0.6, 0.6); character(cv, T, bst, BENNY); cv.restore()
    D.counter(cv, T)
    if 51.4 <= T < 52.3:   # door bell
        a = math.sin((T - 51.4) * 40) * 20 * (1 - prog(T, 51.4, 52.3))
        cv.save(); cv.translate(980, 960); cv.rotate(a); fs(cv, oval(0, 15, 30, 24), '#f2c14e', 5); cv.restore()
        draw_text(cv, "DING!", 900, 920, 70, '#ffffff', outline=OUT, ow=9)
    cv.restore()
    night(cv, 135)
    vignette(cv, 120)
    flash(cv, T, 51.25)

# ------------------------------------------------------------------ L: the offer (54.25 - 60.55)
def scene_L(cv, T):
    D.interior_bg(cv, T, menu=False)
    st = B(look=(0, 0.2), brow=-0.7, mouth=talk(T, [(54.25, 57.5), (58.0, 59.6)]) or 'smile', tilt=4)
    cv.save(); cv.translate(560, 1650); cv.scale(0.98, 0.98); character(cv, T, st, SUIT); cv.restore()
    fs(cv, rr(-100, 1500, W + 100, 1580, 10), '#d94b3d'); fs(cv, rr(-100, 1570, W + 100, H + 50, 0), '#f4efe6')
    night(cv, 135)
    # briefcase slams on the counter, opens to cash
    kb = eo_back(prog(T, 54.4, 54.7), 1.8)
    if T >= 54.4:
        by = lerp(-300, 1430, kb)
        briefcase(cv, 540, by, 1.25, open_k=prog(T, 55.2, 55.6))
    if T >= 55.26:
        kk = prog(T, 55.26, 55.5)
        stamp(cv, 540, 560, "$2,000", kk, c='#2d6a2d', bg='#e3f2e1', size=150, rot=-5)
    if 56.58 <= T < 58.0:   # for grandma's recipe
        kk = eo_back(prog(T, 56.58, 56.85))
        cv.save(); cv.translate(200, 800); cv.scale(kk, kk); recipe_card(cv, 0, 0, 0.8, -6); cv.restore()
        draw_text(cv, "FOR THIS?", 200, 980, 60, '#ffffff', outline=OUT, ow=8, a=int(255 * prog(T, 56.7, 56.9)))
    if T >= 58.04:
        stamp(cv, 800, 330, "TONIGHT", prog(T, 58.04, 58.3), c='#ffffff', bg='#d62828', size=96, rot=8)
    flash(cv, T, 54.25); flash(cv, T, 58.98, '#ffffff', 80)

# ------------------------------------------------------------------ M: rent paid, diner saved (60.55 - 63.0)
def scene_M(cv, T):
    dark_bg(cv, '#2a9d8f', '#1d6f66')
    g = fill('#FFD23F', 70); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 160)); cv.drawPath(circ(540, 800, 420), g)
    k = eo_back(prog(T, 60.55, 60.85), 2.0)
    cv.save(); cv.translate(540, 760); cv.scale(k, k); cv.rotate(-2)
    fs(cv, rr(-420, -170, 420, 170, 30), '#ffd6d6', 9)
    draw_text(cv, "RENT", -230, -80, 70, '#2b2d42')
    draw_text(cv, "$1,000", 0, 70, 140, '#d62828', outline='#ffffff', ow=8)
    cv.restore()
    stamp(cv, 600, 950, "PAID", prog(T, 60.88, 61.1), c='#2d6a2d', bg='#e3f2e1', size=150, rot=-10)
    if T >= 61.8:
        tag(cv, 540, 1180, "DINER SAVED!", '#FFD23F', '#1b1b1f', 96, eo_back(prog(T, 61.8, 62.1)), rot=3)
        for i in range(7): sparkle(cv, 140 + i * 135, 1000 + 120 * math.sin(i * 2.1 + T * 3), 22 + 8 * math.sin(T * 8 + i))
    flash(cv, T, 60.55)

# ------------------------------------------------------------------ N: her recipe, his forever (63.0 - 66.4)
def scene_N(cv, T):
    dark_bg(cv, '#1b1b26', '#0b0b12')
    cv.save(); F.sepia_layer(cv) if False else None
    # recipe card slides down into the open briefcase, lid shuts at 64.92
    kc = eio(prog(T, 63.3, 64.6))
    lid = 1.0 - eo_cubic(prog(T, 64.75, 64.95))
    briefcase(cv, 540, 1250, 1.5, open_k=lid if T >= 64.75 else 1.0, content='empty')
    if T < 64.85:
        cv.save()
        clip = skia.Path(); clip.addRect(skia.Rect.MakeLTRB(0, -500, W, 1250 - 115 * 1.5 + 40)); cv.clipPath(clip)
        recipe_card(cv, 540, lerp(620, 1120, kc), 1.25, lerp(-4, 0, kc))
        cv.restore()
    cv.restore()
    vignette(cv, 200, (540, 1100))
    if T >= 64.92:
        stamp(cv, 540, 620, "FOREVER.", prog(T, 64.92, 65.15), c='#ffffff', bg='#d62828', size=130, rot=-6)
    flash(cv, T, 63.0)

# ------------------------------------------------------------------ O: choice (66.4 - 73.4)
def art_check(cv):
    envelope(cv, 0, -40, 0.85, open_k=1.0, rot=-6)
    cv.save(); cv.translate(0, -140); cv.rotate(-4)
    fs(cv, rr(-150, -55, 150, 55, 10), '#e3f2e1', 6); draw_text(cv, "$300", 0, 28, 82, '#1d3557'); cv.restore()
def art_case(cv):
    briefcase(cv, 0, -40, 0.7, open_k=1.0)
    draw_text(cv, "$2,000", 0, -230, 80, '#2d6a2d', outline='#ffffff', ow=8)

def scene_O(cv, T):
    dark_bg(cv)
    hl1 = 1.0 if 66.5 <= T < 70.12 or T >= 72.6 else 0.0
    hl2 = 1.0 if T >= 70.12 else 0.0
    for cx, tin in ((290, 66.5), (790, 70.12)):
        if T < tin:
            cv.drawPath(rr(cx - 235, 980 - 330, cx + 235, 980 + 330, 34), stroke('#ffffff', 6, 90))
            draw_text(cv, "?", cx, 1050, 220, '#ffffff', a=90)
    F.choice_card(cv, T, 290, 980, '1', ("TAKE THE CHECK", "KEEP PRICES"), art_check, 66.5, hl1)
    F.choice_card(cv, T, 790, 980, '2', ("SELL GRANDMA'S", "RECIPE"), art_case, 70.12, hl2)
    if T >= 70.12:
        k = eo_back(prog(T, 70.12, 70.42)); cv.save(); cv.translate(540, 1000); cv.scale(k, k)
        fs(cv, circ(0, 0, 70), '#FFD23F', 8); draw_text(cv, "OR", 0, 32, 84, '#1b1b1f'); cv.restore()
    flash(cv, T, 66.4)

# ------------------------------------------------------------------ P: follow / like / day 4 (73.4 - end)
def scene_P(cv, T):
    D.interior_bg(cv, T); D.counter(cv, T)
    cv.save(); cv.translate(540, 1420); cv.scale(0.6, 0.6)
    character(cv, T, B(look=(0, 0.3), brow=0.6 if T < 77.3 else 0.9, mouth='smile' if T < 77.3 else 'flat', sweat=prog(T, 78.6, 79.2)), BENNY); cv.restore()
    fs(cv, rr(-100, 1180, W + 100, 1250, 10), '#d94b3d')
    cv.drawRect(skia.Rect.MakeWH(W, H), fill('#0b0d18', 60))
    k1 = eo_back(prog(T, 73.48, 73.8)); k2 = eo_back(prog(T, 75.36, 75.68))
    if T >= 73.48:
        cv.save(); cv.translate(290, 820); cv.scale(k1, k1); F.icon_follow(cv, 0, 0, 1.1)
        draw_text(cv, "FOLLOW", 0, 170, 70, '#ffffff', outline=OUT, ow=8); draw_text(cv, "= 1 CUSTOMER", 0, 240, 56, '#7CFF6B', outline=OUT, ow=7); cv.restore()
    if T >= 75.36:
        cv.save(); cv.translate(790, 820); cv.scale(k2, k2); F.icon_heart(cv, 0, 0, 1.0)
        draw_text(cv, "LIKE", 0, 170, 70, '#ffffff', outline=OUT, ow=8); draw_text(cv, "= $1", 0, 240, 56, '#7CFF6B', outline=OUT, ow=7); cv.restore()
    flash(cv, T, 73.4)

SCENES = [(0, 3.85, scene_A, 'hud'), (3.85, 7.0, scene_B, None), (7.0, 10.45, scene_C1, 'hud'), (10.45, 12.0, scene_C2, None),
          (12.0, 16.0, scene_D, None), (16.0, 23.45, scene_E, None), (23.45, 30.3, scene_F, 'rent'), (30.3, 33.5, scene_G, None),
          (33.5, 38.5, scene_H, 'hud'), (38.5, 44.75, scene_I, None), (44.75, 51.25, scene_J, None), (51.25, 54.25, scene_K, 'hud'),
          (54.25, 60.55, scene_L, None), (60.55, 63.0, scene_M, None), (63.0, 66.4, scene_N, None), (66.4, 73.4, scene_O, None),
          (73.4, 999, scene_P, 'hud')]

def reg_at(T):
    if T < 15.2: return REG0
    if T < 29.2: return REG1
    return REG2

def frame(cv, T):
    cv.clear(col('#000000'))
    for a, b, fn, hud in SCENES:
        if a <= T < b: break
    cv.save(); fn(cv, T); cv.restore()
    if hud in ('hud', 'rent'):
        if hud != 'rent': D.register_hud(cv, T, reg_at(T))
        D.rent_sign(cv, T, 78.64 if T >= 73.4 else None)
    if T >= END_T:
        D.end_card(cv, T, END_T)
        # DAY 4 label (end_card says DAY 3) -> overdraw the subtitle
        k = eo_back(prog(T, END_T, END_T + 0.35))
        cv.save(); cv.translate(540, 1090); cv.scale(k, k); cv.rotate(-3)
        fs(cv, rr(-330, 62, 330, 140, 10), '#FFD23F', 0)
        draw_text(cv, "DAY 4 TOMORROW", 0, 110, 72, '#d62828'); cv.restore()
    else:
        F.CAPS = CAPS; F.captions(cv, T)

# ------------------------------------------------------------------ render
def render_png(T, path):
    surf = skia.Surface(W, H); frame(surf.getCanvas(), T); surf.makeImageSnapshot().save(path, skia.kPNG)

def render(out, f0=0, f1=None):
    f1 = f1 or int(DUR * FPS)
    tmp = out.replace('.mp4', '.tmp.mp4')
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    surf = skia.Surface(W, H); cv = surf.getCanvas()
    for f in range(f0, f1):
        frame(cv, f / FPS)
        pr.stdin.write(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    pr.stdin.close()
    if pr.wait() == 0: os.replace(tmp, out)
    else: sys.exit('ffmpeg failed')

# ------------------------------------------------------------------ audio
def audio(outdir):
    import music_tools as M
    SR = M.SR; n = int(SR * DUR); mus = np.zeros(n); sfx = np.zeros(n)
    def add(buf, t, sig, g=1.0):
        i = int(t * SR); j = min(n, i + len(sig))
        if 0 <= i < n: buf[i:j] += sig[:j - i] * g
    def groove(a, b, **kw): add(mus, a, M.groove(b - a, **kw))
    tone, noise, lp, env, w = M.tone, M.noise, M.lp, M.env, M.whoosh()
    slam = lambda: tone(70, 0.4, 0.12, 0.001) * 0.6
    ding = lambda: tone(1568, 0.4, 0.1) * 0.3 + tone(2093, 0.4, 0.1) * 0.2
    bell = lambda t0: [add(sfx, t0 + k * 0.07, tone(2093 + (k % 2) * 300, 0.5, 0.18) * 0.18) for k in range(6)]
    # music
    add(mus, 0.0, M.pad([50, 57, 62], 3.85), 0.25)
    groove(3.85, 7.0, drums=False, keys=1.1, warm=True)
    groove(7.0, 16.0, drums=True, keys=1.0)
    add(mus, 16.0, M.pad([45, 52, 57], 7.45), 0.22)
    groove(23.45, 26.3, drums=True, keys=0.9)
    add(mus, 26.3, M.pad([38, 45, 50], 7.2), 0.3)
    groove(33.5, 38.5, drums=False, keys=0.7, warm=True)
    groove(38.5, 51.25, drums=False, keys=1.1, warm=True)
    add(mus, 51.25, M.pad([37, 44, 49, 52], 9.3), 0.3)
    groove(60.55, 63.0, drums=True, keys=1.1, warm=True)
    add(mus, 63.0, M.pad([38, 45, 50], 3.4), 0.32)
    groove(66.4, 73.4, drums=True, keys=1.0)
    groove(73.4, END_T, drums=True, keys=0.8)
    for k, m in enumerate([53, 57, 60, 64, 69]): add(mus, END_T + k * 0.03, M.epiano(m, 2.4, 0.2))
    # sfx
    add(sfx, 0.0, slam()); add(sfx, 0.65, tone(1320, 0.2, 0.05) * 0.25); add(sfx, 2.18, slam()); add(sfx, 2.2, ding(), 0.6)
    add(sfx, 3.6, w, 0.9); add(sfx, 3.95, tone(1568, 0.3, 0.08) * 0.3)
    add(sfx, 5.9, lp(noise(0.25), 0.4) * env(int(0.25 * SR), 0.002, 0.06), 0.4)            # note pinned
    add(sfx, 6.75, w, 0.9); bell(7.0); add(sfx, 7.42, slam())
    for i in range(14): add(sfx, 8.36 + i * 0.1, tone(880 + i * 40, 0.12, 0.04) * 0.12)     # customers pop
    add(sfx, 10.25, w, 0.8)
    add(sfx, 11.8, w, 0.9)
    for i in range(26): add(sfx, 12.2 + i * 0.07 + 0.55, tone(1568 + (i % 4) * 196, 0.12, 0.04) * 0.12)
    add(sfx, 15.18, ding())
    add(sfx, 15.8, w, 0.9); add(sfx, 16.0, slam())
    for k in range(3): add(sfx, 16.6 + k * 0.3, tone(660 + k * 120, 0.15, 0.05) * 0.2)
    add(sfx, 18.36, w, 0.6); add(sfx, 19.5, slam()); add(sfx, 19.5, M.sting(110, 116), 0.2)
    add(sfx, 21.96, slam()); add(sfx, 22.45, slam() * 1.2); add(sfx, 22.45, M.womp(0.5), 0.2)
    add(sfx, 23.2, w, 0.9)
    for k in range(8): add(sfx, 23.8 + k * 0.25, tone(2093, 0.3, 0.1) * 0.06)
    add(sfx, 25.96, slam())
    for j in range(18): add(sfx, 26.4 + j * 0.16, tone(330 - j * 8, 0.1, 0.04) * 0.15)
    add(sfx, 30.05, w, 0.8); add(sfx, 30.55, slam() * 1.2); add(sfx, 30.88, slam()); add(sfx, 31.9, slam(), 1.1); add(sfx, 31.9, tone(1046, 0.3, 0.06), 0.2)
    add(sfx, 33.3, w, 0.8)
    for k in range(8): add(sfx, 33.6 + k * 0.2, tone(120, 0.08, 0.03, 0.001), 0.25)            # footsteps
    add(sfx, 36.1, lp(noise(1.4), 0.15) * np.linspace(0.2, 1, int(1.4 * SR)) * env(int(1.4 * SR), 0.05, 1.0), 0.35)  # paper slide
    add(sfx, 37.6, tone(1976, 0.8, 0.3) * 0.2)
    add(sfx, 38.3, w, 0.7); add(sfx, 39.55, w, 0.9); add(sfx, 40.46, slam()); add(sfx, 39.86, tone(1320, 0.3, 0.08) * 0.25)
    add(sfx, 43.15, w, 0.8)
    add(sfx, 44.6, w, 0.8); add(sfx, 44.85, lp(noise(0.3), 0.5) * env(int(0.3 * SR), 0.002, 0.08), 0.5)   # envelope tear
    add(sfx, 45.8, w, 0.7); add(sfx, 46.72, ding()); add(sfx, 46.72, tone(2637, 0.8, 0.3) * 0.15)
    add(sfx, 48.0, w, 0.8); add(sfx, 48.5, slam())
    for i in range(12): add(sfx, 49.8 + i * 0.08, lp(noise(0.06), 0.5) * env(int(0.06 * SR), 0.002, 0.02), 0.12)  # pen
    add(sfx, 51.0, w, 0.8); bell(51.4); add(sfx, 52.9, M.sting(98, 103.8), 0.4)
    for k in range(6): add(sfx, 52.6 + k * 0.23, tone(110, 0.08, 0.03, 0.001), 0.35)
    add(sfx, 54.05, w, 0.8); add(sfx, 54.65, slam() * 1.3)
    add(sfx, 55.2, lp(noise(0.2), 0.3) * env(int(0.2 * SR), 0.002, 0.05), 0.5); add(sfx, 55.26, ding()); add(sfx, 56.58, tone(880, 0.25, 0.06) * 0.25)
    add(sfx, 58.04, slam()); add(sfx, 58.98, M.sting(110, 165), 0.3)
    add(sfx, 60.35, w, 0.9); add(sfx, 60.88, slam() * 1.2); add(sfx, 61.8, ding())
    add(sfx, 62.8, w, 0.8); add(sfx, 63.3, lp(noise(1.2), 0.15) * env(int(1.2 * SR), 0.05, 0.8), 0.25)
    add(sfx, 64.9, slam() * 1.5); add(sfx, 64.92, tone(60, 0.6, 0.2, 0.001) * 0.9)
    add(sfx, 66.2, w, 1.0); add(sfx, 66.5, slam()); add(sfx, 66.5, tone(880, 0.4, 0.08), 0.3); add(sfx, 70.12, slam()); add(sfx, 70.12, tone(1046, 0.4, 0.08), 0.3)
    add(sfx, 73.2, w, 0.9); add(sfx, 73.48, tone(880, 0.3, 0.08) * 0.35); add(sfx, 75.36, ding(), 0.8)
    add(sfx, 78.64, M.sting(98, 146.8), 0.35)
    add(sfx, END_T, tone(880, 0.3, 0.08) * 0.35 + tone(1320, 0.3, 0.1) * 0.25)
    def save(buf, path, peak):
        buf = buf / (np.max(np.abs(buf)) + 1e-9) * peak
        fe = int(1.0 * SR); buf[-fe:] *= np.linspace(1, 0, fe)
        st = np.stack([buf, buf], 1)
        with wave.open(path, 'wb') as wf:
            wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((st * 32767).astype('<i2').tobytes())
    os.makedirs(outdir, exist_ok=True)
    save(mus, os.path.join(outdir, 'music.wav'), 0.9); save(sfx, os.path.join(outdir, 'sfx.wav'), 0.85)

if __name__ == '__main__':
    mode = sys.argv[1]
    os.makedirs('/tmp/diner3', exist_ok=True)
    if mode == 'sheet':
        ts = [float(x) for x in sys.argv[3:]]
        paths = []
        for T in ts:
            p = f'/tmp/diner3/f_{T:05.2f}.png'; render_png(T, p); paths.append(p)
        args = ['ffmpeg', '-v', 'error', '-y']
        for p in paths: args += ['-i', p]
        n = len(paths); cols = 6
        fl = ''.join(f'[{i}:v]scale=270:480[s{i}];' for i in range(n))
        fl += ''.join(f'[s{i}]' for i in range(n)) + f'xstack=inputs={n}:layout=' + '|'.join(f'{(i % cols) * 270}_{(i // cols) * 480}' for i in range(n)) + '[o]'
        subprocess.run(args + ['-filter_complex', fl, '-map', '[o]', sys.argv[2]], check=True)
    elif mode == 'render':
        render(sys.argv[2], *(int(x) for x in sys.argv[3:5]))
    elif mode == 'audio':
        audio(sys.argv[2])
