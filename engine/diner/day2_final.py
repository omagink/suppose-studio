"""Our Diner Day 2 FINAL (owner VO v3, 2026-12-10 evening). Everything is timed in VO seconds (VO trimmed to start
on "Open", because the vote ended 5-5 and "Most of you said" would not be true). Reuses day2.py's drawing kit and
maps its nominal scenes onto the VO with per-scene anchor lists; new beats (likes/follows count-up, rent vs register,
Grandma's handwritten note, the bite-and-freeze, telling friends, register draining) are drawn here.
Usage:
  python3 day2_final.py stills T1 T2 ...      -> /tmp/diner2f/f_<T>.png
  python3 day2_final.py sheet out.jpg [T...]  -> contact sheet
  python3 day2_final.py render out.mp4        -> silent visuals, 30 fps
  python3 day2_final.py audio outdir          -> outdir/music.wav, outdir/sfx.wav
"""
import math, random, sys, os, json, subprocess, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import full as F
import day2 as D
from full import (skia, W, H, FPS, OUT, col, clamp, lerp, prog, eo_cubic, ei_cubic, eo_back, eio,
                  fill, stroke, fs, rr, circ, oval, poly, draw_text, sparkle, character, burger, dark_bg, side_person, ANTON)

HERE = os.path.dirname(os.path.abspath(__file__))
CAVEAT = skia.Typeface.MakeFromFile(os.path.join(HERE, 'fonts', 'Caveat.ttf'))
EP = os.path.join(HERE, '..', '..', 'episodes', '2026-12-10-our-diner-day2')

# ---- REAL numbers (Windsor, 2026-12-10 ~19:30 ET). Never estimate.
# Vote (IG + YT, one per username): 1 BURGER 5 (IG _2tink, sunlit.shayx, thehoodluv; YT RobertMartinez27-j7x, Iota-cirxia)
#   vs 2 SIGN 5 (IG harris_8th_, jackstauber.fan; YT PouriaGaming-g2w, NilabhRawat, IronFalconWTM) -> TIE -> funnier = burger.
# Likes on Day 1: IG 148 + YT 36 = 184 -> register $50 + 184 = $234.
# Follows since the last read before Day 1 (12-09 07:20 ET: IG 40 + YT 164 = 204) -> now IG 61 + YT 178 = 239 -> +35.
REG0, LIKES, REG = 50, 184, 234
FOLLOWS = 35
VOTE = (5, 5)
D.CFG.update(register=REG, customers=FOLLOWS, days_from=5, days_to=4)

DUR = 73.5
TRIM = 1.68                      # seconds cut from the start of the owner's VO ("Most of you said,")

# ------------------------------------------------------------------ helpers
def seg(T, pairs):               # VO time -> nominal day2.py time, piecewise linear
    a = [p[0] for p in pairs]; b = [p[1] for p in pairs]
    return float(np.interp(T, a, b))

def zoom_at(cv, cx, cy, z):
    cv.translate(cx, cy); cv.scale(z, z); cv.translate(-cx, -cy)

def big_register(cv, cx, cy, s, amount, shake=0.0, label="CASH IN REGISTER", red=False):
    cv.save(); cv.translate(cx + shake * math.sin(cx + amount * 7.1) * 10, cy); cv.scale(s, s)
    fs(cv, rr(-215, -105, 215, 120, 26), '#2e3440')
    fs(cv, rr(-235, -150, 235, -78, 18), '#e63946')
    draw_text(cv, label, 0, -95, 52, '#ffffff', outline=OUT, ow=6)
    fs(cv, rr(-190, -60, 190, 95, 14), '#16301f', 6)
    s_ = f"${amount:,.0f}"
    c1, c2 = ('#ff6b6b', '#ff9b9b') if red else ('#7CFF6B', '#9dff8f')
    glow = fill(c1, 140); glow.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
    font = skia.Font(ANTON, 120); w = font.measureText(s_)
    cv.drawString(s_, -w / 2, 60, font, glow); cv.drawString(s_, -w / 2, 60, font, fill(c2))
    cv.restore()

def heart(cv, x, y, s, a=255):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    p = skia.Path(); p.moveTo(0, 30); p.cubicTo(-60, -10, -30, -60, 0, -28); p.cubicTo(30, -60, 60, -10, 0, 30); p.close()
    pf = fill('#ff3b5c', a); cv.drawPath(p, pf); cv.drawPath(p, stroke(OUT, 6, a)); cv.restore()

def tag(cv, x, y, text, c='#FFD23F', tc='#1b1b1f', size=60, k=1.0, rot=-4):
    if k <= 0: return
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(k, k)
    w = D.F.text_w(text, size) + 60
    fs(cv, rr(-w / 2, -size * 0.75, w / 2, size * 0.55, 20), c, 7)
    draw_text(cv, text, 0, size * 0.28, size, tc); cv.restore()

def hand_text(cv, s, x, y, size, c, upto=None):
    font = skia.Font(CAVEAT, size); font.setEmbolden(True)
    if upto is not None: s = s[:max(0, int(upto))]
    cv.drawString(s, x, y, font, fill(c))

def flash(cv, T, at, c='#ffffff', a=190, d=0.12):
    if at <= T < at + d: cv.drawRect(skia.Rect.MakeWH(W, H), fill(c, int(a * (1 - (T - at) / d))))

# ------------------------------------------------------------------ captions from the real VO words
HL = {'secret', 'recipe', 'emergencies', 'only', '$200', '30', 'regulars', 'thousand', 'friday', 'emergency', 'rip', 'never',
      'prices', 'stranger', 'new', 'bite', 'chewing', 'laughs', 'menu', '1984', '99', 'cents', 'friends', 'seven', '$3',
      'shrinking', 'raise', 'back', '1:', '2:', 'four', 'days', 'landlord', 'charge'}
FIX = {'one,': '1:', 'two,': '2:'}
def build_caps():
    words = json.load(open(os.path.join(EP, 'words.json')))
    ws = []
    for i, (a, b, w) in enumerate(words):
        if a < TRIM - 0.05: continue
        lw = w.lower()
        if lw == 'changed' and i > 0 and words[i - 1][2].lower() == 'never': w = 'change'
        w = FIX.get(w.lower(), w)
        ws.append([a - TRIM, b - TRIM, w])
    caps, cur = [], []
    for i, (a, b, w) in enumerate(ws):
        cur.append((a, b, w))
        brk = w[-1] in '.,?' or len(cur) >= 3
        if i + 1 < len(ws) and ws[i + 1][0] - b > 0.6: brk = True
        if w.lower() in ('comment',): brk = False
        if brk or i == len(ws) - 1:
            t0 = cur[0][0]; caps.append([t0, None, [(x[2].upper(), 1 if x[2].lower().strip('.,?!"') in HL or x[2].lower() in HL else 0) for x in cur]])
            cur = []
    for i, c in enumerate(caps):
        nxt = caps[i + 1][0] if i + 1 < len(caps) else c[0] + 1.2
        c[1] = min(nxt, c[0] + 3.0)
    return [(a, b, w) for a, b, w in caps]
CAPS = build_caps()

# ------------------------------------------------------------------ scene A: open the recipe box (0 - 8.3)
def banner_tie(cv, T, t_out=2.55):
    if T > t_out + 0.3: return
    k = eo_back(prog(T, -0.08, 0.2), 2.2); kout = eo_cubic(prog(T, t_out, t_out + 0.3))
    cv.save(); cv.translate(540, 520 - 1100 * kout); cv.rotate(-3); cv.scale(k, k)
    fs(cv, rr(-410, -95, 410, 95, 30), '#FFD23F', 9)
    draw_text(cv, f"YOU TIED IT {VOTE[0]}-{VOTE[1]}!", 0, -10, 74, '#1b1b1f')
    draw_text(cv, "TIEBREAK: SECRET BURGER", 0, 70, 58, '#d62828')
    cv.restore()
    kc = eo_back(prog(T, 0.45, 0.75), 1.8)
    if T >= 0.45:
        cv.save(); cv.translate(lerp(-500, 690, kc) + 900 * kout, 690); cv.rotate(2)
        fs(cv, rr(-330, -60, 330, 60, 60), '#ffffff', 7)
        fs(cv, circ(-268, 0, 38), '#9b5de5', 5)
        draw_text(cv, "S", -268, 20, 52, '#ffffff')
        cv.drawString("@sunlit.shayx", -215, -10, skia.Font(ANTON, 34), fill('#8a8f99'))
        cv.drawString("Burger recipe", -215, 38, skia.Font(ANTON, 48), fill('#1b1b1f'))
        F.icon_heart(cv, 280, 0, 0.32)
        cv.restore()

def recipe_scene(cv, T, z_extra=1.0, you_state=None, rip=None, open_at=1.2):
    z = lerp(1.25, 1.0, eo_cubic(prog(T, 0, 0.5)))
    cv.save(); zoom_at(cv, 540, 1150, z); zoom_at(cv, 640, 880, z_extra)
    D.interior_bg(cv, T, menu=False)
    st = dict(larm=8, rarm=-8, look=(0.7, 0.5), brow=0.4, mouth='o', blink=0, eye_r=1.1, pupil=0.8, sweat=0, tilt=4)
    if you_state: st.update(you_state)
    cv.save(); cv.translate(230, 1400); cv.scale(0.72, 0.72); character(cv, T, st, dict(apron='#ffffff')); cv.restore()
    D.counter(cv, T)
    D.recipe_box(cv, T, 640, 1150, 1.25, open_k=prog(T, open_at, open_at + 1.0), rip=rip)
    cv.restore()

def scene_A(cv, T):
    ze = 1.0 + 0.3 * eio(prog(T, 2.8, 4.6)) + 0.12 * eio(prog(T, 6.3, 7.0))
    you = dict(brow=0.4 + 0.5 * prog(T, 2.8, 3.2), mouth='o' if T < 2.8 else 'flat', sweat=prog(T, 6.4, 7.6), look=(0.7, -0.3) if T > 2.8 else (0.7, 0.5))
    recipe_scene(cv, T, ze, you)
    if T >= 6.38:   # EMERGENCIES ONLY pulse ring
        k = prog(T, 6.38, 7.2)
        cv.drawPath(rr(540 - 420 * (1 + k * 0.3), 760 - 120 * (1 + k * 0.3), 540 + 420 * (1 + k * 0.3), 760 + 120 * (1 + k * 0.3), 40),
                    stroke('#d62828', 10, int(255 * (1 - k))))
    banner_tie(cv, T)

# ------------------------------------------------------------------ scene B: likes + follows vs rent (8.3 - 17.2)
def scene_B(cv, T):
    dark_bg(cv, '#2b2d42', '#14151f')
    # soft spotlight
    g = fill('#FFD23F', 40); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 160)); cv.drawPath(circ(540, 640, 380), g)
    k = eo_back(prog(T, 8.3, 8.6), 1.8)
    amt = lerp(REG0, REG, eo_cubic(prog(T, 9.0, 10.8)))
    rent_k = prog(T, 14.3, 14.6)
    ry = lerp(620, 430, eio(rent_k))
    big_register(cv, 540, ry, 1.55 * k * lerp(1, 0.85, eio(rent_k)), amt, shake=0.0)
    # hearts fly into the register
    if 8.5 <= T < 11.0:
        rnd = random.Random(5)
        for i in range(26):
            t0 = 8.5 + i * 0.08; f = prog(T, t0, t0 + 0.6)
            if 0 < f < 1:
                sx = rnd.choice([-80, W + 80]); sy = rnd.uniform(900, 1500)
                x = lerp(sx, 540, eo_cubic(f)); y = lerp(sy, ry, eo_cubic(f)) - 160 * math.sin(f * math.pi)
                heart(cv, x, y, 0.9 * (1 - 0.5 * f))
    if T >= 9.0:
        tag(cv, 540, ry - 330 * (1 if rent_k == 0 else lerp(1, 0.85, rent_k)), f"+{LIKES} LIKES  (IG + YT)", '#ff3b5c', '#ffffff', 56,
            eo_back(prog(T, 9.0, 9.3)) * (1 - prog(T, 14.2, 14.4)), rot=-3)
    # follows -> regulars
    if T >= 11.8:
        kf = eo_back(prog(T, 11.8, 12.1))
        n = int(round(lerp(0, FOLLOWS, eo_cubic(prog(T, 11.95, 13.3)))))
        py = lerp(1010, 760, eio(rent_k))
        cv.save(); cv.translate(540, py); cv.scale(kf * 0.95, kf * 0.95)
        fs(cv, rr(-330, -75, 330, 75, 75), '#ffffff')
        draw_text(cv, "REGULARS", -90, 32, 80, '#2b2d42')
        fs(cv, circ(230, 0, 60), '#2a9d8f', 6); draw_text(cv, str(n), 230, 34, 80 if n < 10 else 66, '#ffffff')
        cv.restore()
        if rent_k == 0:
            rnd = random.Random(11)
            for i in range(10):
                kk = eo_back(prog(T, 12.0 + i * 0.12, 12.3 + i * 0.12))
                if kk > 0:
                    side_person(cv, 110 + i * 96, 1420 + (i % 2) * 30, 0.55 * kk, rnd.choice(F.PALETTE), rnd.choice(F.HAIRS), rnd.choice(F.SKINS))
            tag(cv, 540, 1160, f"+{FOLLOWS} FOLLOWS", '#2a9d8f', '#ffffff', 56, eo_back(prog(T, 12.0, 12.3)), rot=3)
    # rent slams in
    if T >= 14.3:
        kr = eo_back(prog(T, 14.3, 14.6), 2.0)
        cv.save(); cv.translate(540, lerp(-400, 1120, kr)); cv.rotate(-2 + 3 * math.sin((T - 14.3) * 3) * math.exp(-(T - 14.3) * 2))
        fs(cv, rr(-420, -170, 420, 170, 30), '#ffd6d6', 9)
        draw_text(cv, "RENT", -230, -80, 70, '#2b2d42')
        ks = eo_back(prog(T, 15.0, 15.25), 2.4)
        cv.save(); cv.translate(0, 40); cv.scale(lerp(1.8, 1, ks) if T >= 15.0 else 0.001, lerp(1.8, 1, ks) if T >= 15.0 else 0.001)
        draw_text(cv, "$1,000", 0, 30, 140, '#d62828', outline='#ffffff', ow=8); cv.restore()
        cv.restore()
        # progress bar register vs rent
        if T >= 15.3:
            kb = prog(T, 15.3, 15.9)
            cv.save(); cv.translate(540, 1380)
            fs(cv, rr(-420, -36, 420, 36, 36), '#3a3d55', 6)
            fw = -420 + 840 * (REG / 1000) * eo_cubic(kb)
            cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-414, -30, fw, 30), 30, 30), fill('#7CFF6B'))
            draw_text(cv, f"${REG} OF $1,000", 0, -60, 52, '#ffffff', outline=OUT, ow=6)
            cv.restore()
        if T >= 16.18:
            kd = eo_back(prog(T, 16.18, 16.4), 2.4)
            cv.save(); cv.translate(770, 985); cv.rotate(8); cv.scale(lerp(2, 1, kd), lerp(2, 1, kd))
            fs(cv, rr(-200, -62, 200, 62, 14), '#d62828', 8, '#ffffff'); draw_text(cv, "DUE FRIDAY", 0, 26, 72, '#ffffff'); cv.restore()
    flash(cv, T, 8.3); flash(cv, T, 16.18, '#ff2a2a', 90, 0.15)

# ------------------------------------------------------------------ scene B2: "if this isn't an emergency..." (17.2 - 20.45)
def scene_B2(cv, T):
    ze = lerp(1.25, 1.45, eio(prog(T, 17.2, 20.45)))
    you = dict(brow=0.9, mouth='flat', sweat=1.0, look=(0.8, -0.5), eye_r=1.15)
    if T >= 19.4: you.update(brow=-0.3, mouth='grin', rarm=-75, look=(0.9, -0.6), sweat=0)
    recipe_scene(cv, T + 100, ze, you, open_at=-50)   # box already open (open_at far in the past)
    flash(cv, T, 17.2)

# ------------------------------------------------------------------ scene C: rip + Grandma's note (20.45 - 26.6)
NOTE = "Never change the prices."
def scene_C(cv, T):
    if T < 22.1:
        ze = lerp(1.45, 1.3, eo_cubic(prog(T, 20.45, 21.0)))
        you = dict(brow=-0.3, mouth='grin', rarm=-75, look=(0.9, -0.6), eye_r=1.2, pupil=1.1)
        recipe_scene(cv, T + 100, ze, you, rip=20.84 + 100, open_at=-50)
        if 20.84 <= T < 21.6:
            kk = prog(T, 20.84, 21.6)
            for dx, dy in ((-200, -330), (180, -380), (230, -160), (-210, -120)):
                sparkle(cv, 640 + dx * (0.6 + kk), 820 + dy * (0.4 + kk * 0.5), 34 * (1 - kk) + 3)
            draw_text(cv, "RRRIP!", 760, 520, 110, '#ffffff', outline=OUT, ow=11, a=int(255 * (1 - kk)))
        flash(cv, T, 20.45)
        return
    # full-screen card
    dark_bg(cv, '#3a2f2b', '#1f1916')
    k = eo_back(prog(T, 22.1, 22.45), 1.6)
    s = k * lerp(1.0, 1.08, prog(T, 22.1, 26.6))
    py = lerp(0, -170, eio(prog(T, 22.5, 23.4)))          # slide up to the bottom of the card
    cv.save(); cv.translate(540, 960 + py); cv.scale(s, s); cv.rotate(-2 + 0.6 * math.sin(T * 1.5))
    fs(cv, rr(-430, -560, 430, 600, 22), '#fdf0d5', 9)
    for i in range(14): cv.drawLine(-400, -420 + i * 72, 400, -420 + i * 72, stroke('#e7c9a9', 3))
    cv.drawLine(-330, -560, -330, 600, stroke('#e07a5f', 3))
    draw_text(cv, "SECRET BURGER", 0, -470, 76, '#7a3e1d')
    lines = ["1/2 lb beef, hand-pressed", "Butter the bun. Always.", "Grill hot. Flip once.", "Pinch of love on top"]
    for i, ln in enumerate(lines):
        hand_text(cv, ln, -300, -330 + i * 108, 66, '#5a4a6a')
    # torn tape scraps at the top corners
    for sx in (-1, 1):
        cv.save(); cv.translate(sx * 360, -560); cv.rotate(sx * 30); fs(cv, rr(-70, -24, 70, 24, 4), '#f2e394', 4); cv.restore()
    # the note, written letter by letter on the VO
    if T >= 22.7:
        cv.drawPath(rr(-400, 240, 400, 560, 26), fill('#fff3b0', int(150 * prog(T, 22.7, 23.2))))
        hand_text(cv, "P.S.", -360, 320, 70, '#b5321f')
        n = lerp(0, len(NOTE), prog(T, 24.7, 26.0))
        hand_text(cv, NOTE, -360, 430, 92, '#b5321f', upto=n)
        if T >= 26.0:
            hand_text(cv, "- Grandma", 60, 530, 78, '#b5321f')
            heart(cv, 395, 470, 0.7)
            cv.drawLine(-360, 450, lerp(-360, 380, eo_cubic(prog(T, 26.0, 26.3))), 450, stroke('#b5321f', 6))
    cv.restore()
    flash(cv, T, 22.1)

# ------------------------------------------------------------------ scene D: the stranger walks in (26.6 - 31.55)
def scene_D(cv, T):
    t = seg(T, [(26.6, 6.0), (27.9, 6.4), (29.45, 8.6), (31.55, 9.0)])
    D.body_walkin(cv, t)
    # NEW FACE tag over him
    if T >= 29.55:
        wk = eio(prog(t, 6.4, 8.6)); x = lerp(1250, 480, wk)
        kk = eo_back(prog(T, 29.55, 29.85), 2.2)
        cv.save(); zoom_at(cv, 540, 1150, lerp(1.0, 1.06, prog(t, 6.0, 12.8)))
        tag(cv, x, 640, "NEW FACE", '#9b5de5', '#ffffff', 64, kk, rot=-6)
        if T >= 30.46: sparkle(cv, x + 190, 590, 26 * (1 - prog(T, 30.46, 31.2)) + 4)
        cv.restore()
    flash(cv, T, 26.6)

# ------------------------------------------------------------------ scene E: one bite... and he stops chewing (31.55 - 34.9)
STRANGER = D.CUSTOMER
def scene_E(cv, T):
    frozen = T >= 33.5
    z = lerp(1.0, 1.06, prog(T, 31.55, 33.5)) * (1.18 if frozen else 1.0) * (lerp(1.08, 1.0, eo_cubic(prog(T, 33.5, 33.7))) if frozen else 1)
    cv.save(); zoom_at(cv, 540, 820, z)
    D.interior_bg(cv, T)
    # you in the back, watching
    yst = dict(larm=8, rarm=-8, look=(0.9, -0.2), brow=0.6, mouth='flat', blink=0, eye_r=1.0, pupil=1.0, sweat=prog(T, 33.6, 34.3), tilt=0)
    cv.save(); cv.translate(120, 1420); cv.scale(0.52, 0.52); character(cv, T if not frozen else 33.5, yst, dict(apron='#ffffff')); cv.restore()
    D.counter(cv, T)
    # stranger close-up, seated behind the counter, burger in hand
    chew = 32.6 <= T < 33.5
    m = ('o' if int(T * 7) % 2 == 0 else 'flat') if chew else ('smile' if T < 32.3 else 'o')
    st = dict(larm=8, rarm=-8, look=(0.2, 0.3), brow=0.1, mouth=m, blink=0, eye_r=1.0, pupil=1.0, sweat=0, tilt=0)
    if frozen: st.update(eye_r=1.35, pupil=0.45, brow=1.0, mouth='o', look=(0, 0))
    tt = T if not frozen else 33.5
    cv.save(); cv.translate(600, 1600); cv.scale(0.95, 0.95); character(cv, tt, st, STRANGER)
    # burger: rises to the mouth at 32.3, bite at 32.46, comes back with a bite out of it
    up = eo_cubic(prog(T, 31.9, 32.4)) * (1 - eo_cubic(prog(T, 32.5, 32.8)))
    bx, by = lerp(230, 70, up), lerp(-560, -700, up)
    cv.save(); cv.translate(bx, by); burger(cv, 0, 0, 1.2)
    if T >= 32.46: cv.drawPath(circ(-95, -40, 52), fill('#fff3dc')); cv.drawPath(circ(-70, 10, 40), fill('#fff3dc'))
    cv.restore()
    fs(cv, circ(lerp(220, 80, up) + 10, by + 70, 42), STRANGER['skin'], 6)   # hand
    cv.restore()
    if chew:
        for i, (dx, dy) in enumerate(((-260, -150), (250, -210))):
            kk = eo_back(prog(T, 32.6 + i * 0.25, 32.85 + i * 0.25))
            if T < 33.45: tag(cv, 600 + dx, 760 + dy, "CHOMP", '#ffffff', '#1b1b1f', 58, kk, rot=-8 + i * 16)
    cv.restore()
    if frozen:
        cv.drawRect(skia.Rect.MakeWH(W, H), fill('#0b0d18', int(90 * prog(T, 33.5, 33.6))))
        vg = skia.Paint(AntiAlias=True)
        vg.setShader(skia.GradientShader.MakeRadial(skia.Point(540, 820), 900, [col('#000000', 0), col('#000000', 170)]))
        cv.drawRect(skia.Rect.MakeWH(W, H), vg)
        kk = eo_back(prog(T, 33.55, 33.8), 2.2)
        cv.save(); cv.translate(540, 480); cv.scale(kk, kk); draw_text(cv, ". . .", 0, 0, 160, '#ffffff', outline=OUT, ow=10); cv.restore()
    flash(cv, T, 31.55)

# ------------------------------------------------------------------ scene F: he laughs... at the menu (34.9 - 39.1)
def scene_F(cv, T):
    t = seg(T, [(34.9, 10.6), (35.66, 11.6), (39.1, 12.79)])
    D.body_walkin(cv, t)
    if T >= 36.56 and T < 37.9:   # not at the burger: burger with a red X
        kk = eo_back(prog(T, 36.56, 36.85))
        cv.save(); cv.translate(260, 620); cv.scale(kk, kk); burger(cv, 0, 0, 1.0)
        cv.drawLine(-110, -90, 110, 90, stroke('#d62828', 22)); cv.drawLine(110, -90, -110, 90, stroke('#d62828', 22)); cv.restore()
    if T >= 37.9:                 # at the menu: arrow + glow on the board
        kk = eo_back(prog(T, 37.9, 38.2), 2.0)
        z = lerp(1.0, 1.06, prog(t, 6.0, 12.8))
        cv.save(); zoom_at(cv, 540, 1150, z)
        g = fill('#FFD23F', int(120 * kk)); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 40))
        cv.drawPath(rr(830 - 190, 650 - 170, 830 + 190, 650 + 170, 30), g)
        D.menu_board(cv, 830, 650, 0.64 * lerp(1, 1.12, kk))
        bob = math.sin(T * 10) * 14
        cv.save(); cv.translate(560 + bob, 470); cv.rotate(25); cv.scale(kk, kk)
        fs(cv, poly([(-120, -30), (40, -30), (40, -75), (140, 0), (40, 75), (40, 30), (-120, 30)]), '#FFD23F', 8); cv.restore()
        cv.restore()
    flash(cv, T, 34.9)

# ------------------------------------------------------------------ scene G: Grandma's prices, 1984, 99c (39.1 - 44.9)
def scene_G(cv, T):
    t = seg(T, [(39.1, 12.8), (40.94, 14.4), (43.42, 15.6), (44.9, 17.2)])
    D.body_menu(cv, t)
    flash(cv, T, 39.1)

# ------------------------------------------------------------------ scene H1: he tells his friends (44.9 - 47.2)
def scene_H1(cv, T):
    z = lerp(1.0, 1.08, prog(T, 44.9, 47.2))
    cv.save(); zoom_at(cv, 540, 1100, z)
    D.interior_bg(cv, T); D.counter(cv, T)
    st = dict(larm=8, rarm=-8, look=(0.6, 0.6), brow=-0.2, mouth='grin', blink=0, eye_r=1.0, pupil=1.0, sweat=0, tilt=-4)
    cv.save(); cv.translate(480, 1460); cv.scale(0.66, 0.66); character(cv, T, st, STRANGER)
    # phone held up in front of the chest
    cv.save(); cv.translate(110, -560); cv.rotate(-10)
    fs(cv, rr(-60, -110, 60, 110, 18), '#1b1b1f', 6); cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-48, -96, 48, 96), 10, 10), fill('#7fb7ff'))
    cv.restore(); fs(cv, circ(100, -470, 40), STRANGER['skin'], 6)
    cv.restore()
    cv.restore()
    msgs = ["99¢ BURGERS!!", "GET HERE NOW", "trust me lol"]
    for i, m in enumerate(msgs):
        t0 = 45.15 + i * 0.5; f = prog(T, t0, t0 + 1.3)
        if 0 < f:
            x = lerp(560, 330 + i * 40, eo_cubic(min(1, f * 1.4))); y = lerp(900, 470 + i * 115, eo_cubic(min(1, f * 1.4)))
            a = 255 if f < 0.85 else int(255 * (1 - (f - 0.85) / 0.15))
            if f >= 1: a = 0
            cv.save(); cv.translate(x, y)
            wd = D.F.text_w(m, 54) + 60
            fs(cv, rr(-wd / 2, -50, wd / 2, 40, 30), '#2f80ed', 6, ) if a > 0 else None
            if a > 0: draw_text(cv, m, 0, 12, 54, '#ffffff')
            cv.restore()
    flash(cv, T, 44.9)

# ------------------------------------------------------------------ scene H2: seven more walk in, -$3 a plate (47.2 - 51.95)
def scene_H2(cv, T):
    t = seg(T, [(47.2, 17.25), (48.84, 18.0), (50.2, 19.2), (51.1, 19.4), (51.95, 21.6)])
    D.body_lose(cv, t)
    flash(cv, T, 47.2)

# ------------------------------------------------------------------ scene I: keep the prices... register shrinks (51.95 - 57.95)
def scene_I(cv, T):
    D.interior_bg(cv, T)
    # endless line of customers walking in from the right
    rnd = random.Random(21)
    for i in range(14):
        ph = (T * 0.22 + i / 14.0) % 1.0
        x = lerp(1250, -150, ph)
        side_person(cv, x, 1330 + (i % 2) * 30, 0.8, rnd.choice(F.PALETTE), rnd.choice(F.HAIRS), rnd.choice(F.SKINS))
    D.counter(cv, T)
    # Grandma's note pinned up
    cv.save(); cv.translate(300, 330); cv.rotate(-5 + 2 * math.sin(T * 1.7))
    fs(cv, rr(-210, -80, 210, 90, 10), '#fdf0d5', 6); fs(cv, circ(0, -70, 14), '#d62828', 4)
    hand_text(cv, "Never change", -170, -5, 64, '#b5321f'); hand_text(cv, "the prices.", -170, 60, 64, '#b5321f')
    cv.restore()
    # register drains (story: IF we keep them, every plate costs $3)
    ticks = int(max(0, (T - 55.86)) / 0.11) if T >= 55.86 else 0
    ticks = min(ticks, 15)
    amt = REG - 3 * ticks
    k = eo_back(prog(T, 51.95, 52.3), 1.8)
    big_register(cv, 380, 620, 1.2 * k, amt, shake=1.0 if 55.86 <= T < 57.6 else 0.0, label="IF WE KEEP THEM", red=T >= 55.86)
    if T >= 55.86:
        for j in range(ticks):
            f = prog(T, 55.86 + j * 0.11, 56.66 + j * 0.11)
            if 0 < f < 1: draw_text(cv, "-$3", 380 + (j % 3 - 1) * 140, lerp(820, 1000, f), 70, '#ff5a5a', outline=OUT, ow=8, a=int(255 * (1 - f)))
        kk = eo_back(prog(T, 56.9, 57.2))
        cv.save(); cv.translate(380, 900); cv.scale(kk, kk)
        fs(cv, poly([(-50, -70), (50, -70), (50, 10), (95, 10), (0, 110), (-95, 10), (-50, 10)]), '#ff5a5a', 7); cv.restore()
    flash(cv, T, 51.95)

# ------------------------------------------------------------------ scene J: raise them... (57.95 - 61.6)
def scene_J(cv, T):
    t = seg(T, [(57.95, 21.6), (58.06, 21.7), (59.3, 22.3), (60.0, 23.2), (61.6, 24.6)])
    D.body_raise(cv, t)
    flash(cv, T, 57.95)

# ------------------------------------------------------------------ scene K: choice (61.6 - 66.2)
def scene_K(cv, T):
    t = seg(T, [(61.6, 24.5), (61.72, 24.6), (64.06, 26.8), (65.5, 29.2), (66.2, 31.0)])
    D.body_choice(cv, t)
    flash(cv, T, 61.6)

# ------------------------------------------------------------------ scene L: landlord (66.2 - end)
def scene_L(cv, T):
    t = seg(T, [(66.2, 31.0), (66.5, 32.4), (67.4, 34.2), (70.16, 36.2), (71.0, 38.0), (73.5, 40.5)])
    D.body_phone(cv, t)
    flash(cv, T, 66.2)
    if 70.16 <= T < 70.31: cv.drawRect(skia.Rect.MakeWH(W, H), fill('#ff2a2a', int(110 * (1 - (T - 70.16) / 0.15))))

SCENES = [(0, 8.3, scene_A, 'hud'), (8.3, 17.2, scene_B, None), (17.2, 20.45, scene_B2, 'hud'), (20.45, 26.6, scene_C, 'hud_c'),
          (26.6, 31.55, scene_D, 'hud_d'), (31.55, 34.9, scene_E, 'hud'), (34.9, 39.1, scene_F, 'hud'), (39.1, 44.9, scene_G, None),
          (44.9, 47.2, scene_H1, 'hud'), (47.2, 51.95, scene_H2, 'hud'), (51.95, 57.95, scene_I, 'rent'), (57.95, 61.6, scene_J, 'hud'),
          (61.6, 66.2, scene_K, None), (66.2, 99, scene_L, 'hud')]

def frame(cv, T):
    cv.clear(col('#000000'))
    for a, b, fn, hud in SCENES:
        if a <= T < b: break
    fn(cv, T)
    if hud in ('hud', 'hud_d', 'rent') or (hud == 'hud_c' and T < 22.1):
        if hud != 'rent':
            D.register_hud(cv, T, REG0 if T < 8.3 else REG)
        D.rent_sign(cv, T, 70.16 if T >= 66.2 else None)
        if hud == 'hud_d': D.customers_pill(cv, T, FOLLOWS, 26.7, pos=(540, 470))
    if T >= 71.0: D.end_card(cv, seg(T, [(71.0, 38.0), (73.5, 40.5)]))
    else:
        F.CAPS = CAPS; F.captions(cv, T)

# ------------------------------------------------------------------ render
def render_png(T, path):
    surf = skia.Surface(W, H); frame(surf.getCanvas(), T); surf.makeImageSnapshot().save(path, skia.kPNG)

def render(out, f0=0, f1=None):
    f1 = f1 or int(DUR * FPS)
    tmp = out.replace('.mp4', '.tmp.mp4')
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    surf = skia.Surface(W, H); cv = surf.getCanvas()
    for f in range(f0, f1):
        frame(cv, f / FPS)
        pr.stdin.write(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    pr.stdin.close()
    if pr.wait() == 0: os.replace(tmp, out)
    else: sys.exit('ffmpeg failed')

# ------------------------------------------------------------------ audio (music bed + SFX in VO time)
def audio(outdir):
    import music_tools as M
    SR = M.SR; n = int(SR * DUR); mus = np.zeros(n); sfx = np.zeros(n)
    def add(buf, t, sig, g=1.0):
        i = int(t * SR); j = min(n, i + len(sig))
        if 0 <= i < n: buf[i:j] += sig[:j - i] * g
    def groove(a, b, **kw): add(mus, a, M.groove(b - a, **kw))
    tone, noise, lp, env, w = M.tone, M.noise, M.lp, M.env, M.whoosh()
    slam = lambda: tone(70, 0.4, 0.12, 0.001) * 0.6
    # music: follows the beats (drops out on reveals, warm for Grandma, drone for tension)
    add(mus, 0.0, M.pad([50, 57, 62], 8.3), 0.25)                       # suspense: the taped card
    groove(8.3, 14.2, drums=True, keys=1.0)                               # likes + follows pour in
    add(mus, 14.2, M.pad([38, 45, 50], 6.2), 0.3)                         # rent: low tension
    groove(20.84, 26.6, drums=False, keys=1.1, warm=True)                 # Grandma's card: warm
    groove(26.6, 31.55, drums=True)                                       # stranger walks in
    # 31.55-33.5 light, then SILENCE on the freeze (33.5-35.6)
    groove(31.55, 33.5, drums=False, keys=0.6)
    groove(35.6, 39.1, drums=True, keys=1.0)                              # laugh
    groove(39.1, 44.9, drums=False, keys=1.2, warm=True)                  # Grandma's prices
    groove(44.9, 51.0, drums=True, keys=1.0)                              # rush
    add(mus, 51.0, M.pad([38, 45, 50], 10.6), 0.3)                        # losing money / might lose him
    groove(61.6, 66.2, drums=True, keys=1.0)                              # choice
    add(mus, 66.2, M.pad([37, 44, 49, 52], 4.8), 0.3)                     # landlord drone
    for k, m in enumerate([53, 57, 60, 64, 69]): add(mus, 71.0 + k * 0.03, M.epiano(m, 2.2, 0.2))
    # sfx
    add(sfx, 0.0, slam()); add(sfx, 0.45, tone(1320, 0.2, 0.05) * 0.25)
    add(sfx, 1.2, lp(noise(0.3), 0.3)[:int(0.3 * SR)] * env(int(0.3 * SR), 0.002, 0.08), 0.5); add(sfx, 1.5, w, 0.6)   # lid pops
    add(sfx, 6.38, M.sting(110, 116), 0.25)
    add(sfx, 8.05, w, 0.9)
    for i in range(26): add(sfx, 8.5 + i * 0.08 + 0.55, tone(1568 + (i % 4) * 196, 0.12, 0.04) * 0.12)  # hearts land
    add(sfx, 10.8, tone(1568, 0.4, 0.1) * 0.3 + tone(2093, 0.4, 0.1) * 0.2)                          # ka-ching
    for i in range(10): add(sfx, 12.0 + i * 0.12, tone(880 + i * 60, 0.12, 0.04) * 0.12)              # regulars pop
    add(sfx, 14.3, w, 0.8); add(sfx, 14.55, slam() * 1.2); add(sfx, 15.0, slam())
    add(sfx, 16.18, slam(), 1.1); add(sfx, 16.18, tone(1046, 0.3, 0.06), 0.2)
    add(sfx, 17.0, w, 0.8)
    add(sfx, 20.84, lp(noise(0.35), 0.6) * env(int(0.35 * SR), 0.001, 0.12), 0.8)                 # RIP
    add(sfx, 20.95, tone(1976, 0.8, 0.3) * 0.25 + tone(2637, 0.8, 0.2) * 0.15)
    add(sfx, 21.9, w, 0.8)
    for i in range(12): add(sfx, 24.75 + i * 0.1, lp(noise(0.06), 0.5) * env(int(0.06 * SR), 0.002, 0.02), 0.12)   # pen scratch
    add(sfx, 26.35, w, 0.9)
    for k in range(6): add(sfx, 26.6 + k * 0.07, tone(2093 + (k % 2) * 300, 0.5, 0.18) * 0.18)  # door bell
    add(sfx, 29.55, tone(880, 0.3, 0.08) * 0.35 + tone(1320, 0.3, 0.06) * 0.2)
    add(sfx, 31.3, w, 0.8)
    for k in range(5): add(sfx, 32.46 + k * 0.21, tone(140, 0.08, 0.03, 0.001), 0.5); add(sfx, 32.46 + k * 0.21, lp(noise(0.06), 0.4) * env(int(0.06 * SR), 0.001, 0.02), 0.3)  # chomp
    t_ = np.arange(int(0.35 * SR)) / SR                                                                # record scratch on the freeze
    add(sfx, 33.5, np.sin(2 * np.pi * np.cumsum(900 - 700 * t_ / 0.35) / SR) * lp(noise(0.35), 0.5) * np.exp(-t_ / 0.15) * 2.5, 0.5)
    add(sfx, 35.66, tone(660, 0.25, 0.06) * 0.25)
    add(sfx, 36.56, M.womp(0.35), 0.15); add(sfx, 37.9, tone(1046, 0.25, 0.06) * 0.3)
    add(sfx, 38.85, w, 1.0); add(sfx, 40.94, slam()); add(sfx, 43.42, tone(1568, 0.3, 0.08) * 0.3)
    add(sfx, 44.65, w, 0.9)
    for i in range(3): add(sfx, 45.15 + i * 0.5, tone(1760, 0.12, 0.04) * 0.25 + tone(2349, 0.12, 0.03) * 0.15)   # message sent
    add(sfx, 46.95, w, 0.9)
    for k in range(7): add(sfx, 47.3 + k * 0.18, tone(2093, 0.3, 0.1) * 0.08)
    for k in range(5): add(sfx, 48.84 + k * 0.25, lp(noise(0.12), 0.4) * env(int(0.12 * SR), 0.002, 0.04), 0.3)
    for k in range(5): add(sfx, 50.2 + k * 0.25, M.womp(0.4), 0.15)
    add(sfx, 51.1, slam() * 1.15); add(sfx, 51.7, w, 0.8)
    for j in range(15): add(sfx, 55.86 + j * 0.11, tone(330 - j * 8, 0.1, 0.04) * 0.15)              # register drains
    add(sfx, 57.7, w, 0.9)
    add(sfx, 58.06, tone(1200, 0.15, 0.04) * 0.3); add(sfx, 58.3, tone(1600, 0.15, 0.04) * 0.3)
    add(sfx, 59.3, M.sting(110, 116), 0.3)
    add(sfx, 61.4, w, 1.0); add(sfx, 61.72, slam()); add(sfx, 61.72, tone(880, 0.4, 0.08), 0.3); add(sfx, 64.06, slam()); add(sfx, 64.06, tone(1046, 0.4, 0.08), 0.3)
    add(sfx, 66.0, w, 0.8); add(sfx, 66.3, M.phone_buzz(), 1.0); add(sfx, 66.55, M.phone_buzz(), 1.0)
    add(sfx, 66.5, tone(1568, 0.3, 0.08) * 0.3 + tone(2093, 0.3, 0.06) * 0.2); add(sfx, 67.4, tone(1200, 0.15, 0.04) * 0.25)
    add(sfx, 70.16, M.sting(98, 146.8), 0.4); add(sfx, 70.2, tone(60, 0.5, 0.18, 0.001) * 0.9)
    add(sfx, 71.0, tone(880, 0.3, 0.08) * 0.35 + tone(1320, 0.3, 0.1) * 0.25)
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
    os.makedirs('/tmp/diner2f', exist_ok=True)
    if mode == 'stills':
        for T in map(float, sys.argv[2:]): render_png(T, f'/tmp/diner2f/f_{T:05.2f}.png')
    elif mode == 'sheet':
        ts = [float(x) for x in sys.argv[3:]]
        paths = []
        for T in ts:
            p = f'/tmp/diner2f/f_{T:05.2f}.png'; render_png(T, p); paths.append(p)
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
