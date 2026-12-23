"""Our Diner Day 4 "The Break-In" (owner VO 2026-12-13). VO seconds. Cold open on the break-in, vote recap after the hook,
re-hook at ~28s, CCTV reveal (Walter), his note, choice police vs hear the truth, fake-recipe callback.
Usage: python3 day4.py sheet out.jpg T...  |  render out.mp4 [f0 f1]  |  audio outdir"""
import math, random, sys, os, json, subprocess, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import full as F
import day2 as D
import day3 as T3
from full import (skia, W, H, FPS, OUT, col, clamp, lerp, prog, eo_cubic, ei_cubic, eo_back, eio,
                  fill, stroke, fs, rr, circ, oval, poly, draw_text, sparkle, character, burger, dark_bg, side_person, ANTON)
from day2_final import seg, zoom_at, big_register, heart, tag, hand_text, flash
from day3 import B, talk, envelope, recipe_card, night, vignette, stamp, BENNY, OLDMAN, SUIT

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(HERE, '..', '..', 'episodes', '2026-12-13-our-diner-day4')
REG0, CHECK, LIKES, REG = 88, 300, 140, 528      # likes: IG 91 + YT 49 on Day 3
D.CFG.update(days_from=3, days_to=2)
END_T = 73.9
DUR = 76.5

# ------------------------------------------------------------------ captions
HL = {'broke', 'night,', 'one', 'thing.', 'twelve', 'earlier,', '95%', 'check.', '$300', '140', '$528', 'suit', 'expensive', 'mistake.',
      'over.', 'break-in', 'craziest', 'smashed.', 'recipe?', 'gone.', 'camera.', '2', 'a.m.', 'walter,', 'note.', 'truth', 'never',
      'police', 'fake', 'remember', 'follow', 'like', 'two', 'days', '1:', '2:'}
def load_words():
    raw = json.load(open(os.path.join(EP, 'words.json'))); out = []
    for a, b, w in raw:
        if out and (w == '%' or w.startswith('-') or w.startswith('.')):
            out[-1] = [out[-1][0], b, out[-1][2] + w.replace(' ', '')]; continue
        out.append([a, b, w])
    for i, x in enumerate(out):
        if i > 0 and out[i - 1][2].lower() == 'comment':
            if x[2].lower().startswith('one'): x[2] = '1:'
            if x[2].lower().startswith('two'): x[2] = '2:'
        if x[2] == '2' and i + 1 < len(out) and out[i + 1][2].lower().startswith('a.'):
            x[2] = '2' ; out[i + 1][2] = 'A.M.'
    return out
def build_caps():
    ws = load_words(); caps, cur = [], []
    for i, (a, b, w) in enumerate(ws):
        cur.append((a, b, w))
        brk = w[-1] in '.,?' or len(cur) >= 3
        if i + 1 < len(ws) and ws[i + 1][0] - b > 0.6: brk = True
        if w.lower() in ('comment', 'a', 'the', 'an', 'in', 'to', '2', 'of') or w in ('1:', '2:'): brk = False
        if brk or i == len(ws) - 1:
            caps.append([cur[0][0], None, [(x[2].upper(), 1 if x[2].lower() in HL or x[2].lower().strip('.,?!') in HL else 0) for x in cur]]); cur = []
    for i, c in enumerate(caps):
        nxt = caps[i + 1][0] if i + 1 < len(caps) else c[0] + 1.2
        c[1] = min(nxt, c[0] + 3.0)
    return [tuple(c) for c in caps]
CAPS = build_caps()

# ------------------------------------------------------------------ props
def open_box(cv, x, y, s, card=False, T=0.0):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    fs(cv, rr(-170, -40, 170, 130, 14), '#a0522d')
    if card:
        cv.save(); cv.translate(0, -120); cv.rotate(-3)
        fs(cv, rr(-150, -110, 150, 60, 10), '#fdf0d5', 7)
        draw_text(cv, "SECRET BURGER", 0, -60, 40, '#7a3e1d'); cv.restore()
        fs(cv, rr(-170, -40, 170, 130, 14), '#a0522d')
    else:   # dark empty inside
        fs(cv, rr(-150, -40, 150, 10, 8), '#3b1f10', 5)
    cv.drawLine(-170, 0, 170, 0, stroke('#6e3a1f', 5))
    draw_text(cv, "RECIPES", 0, 90, 50, '#ffe9c7')
    cv.save(); cv.translate(-230, -60); cv.rotate(-25); fs(cv, rr(-170, -30, 170, 10, 12), '#b5653a'); cv.restore()   # lid knocked aside
    cv.restore()

def lock(cv, x, y, s, broken=0.0):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    sh = lerp(0, -70, eo_back(broken, 2.0)); rot = lerp(0, -28, eo_back(broken, 2.0))
    cv.save(); cv.translate(-40, sh); cv.rotate(rot)
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(-110, -230, 110, -10), 180, 180)
    cv.drawPath(p, stroke(OUT, 46)); cv.drawPath(p, stroke('#b8bec9', 30))
    cv.drawLine(-110, -120, -110, -40, stroke(OUT, 46)); cv.drawLine(-110, -120, -110, -40, stroke('#b8bec9', 30))
    cv.restore()
    cv.drawLine(110, -120, 110, -40, stroke(OUT, 46)); cv.drawLine(110, -120, 110, -40, stroke('#b8bec9', 30))
    fs(cv, rr(-170, -50, 170, 200, 30), '#d4a72c', 9)
    fs(cv, circ(0, 50, 26), '#3e2a1d', 0); fs(cv, poly([(-12, 60), (12, 60), (18, 130), (-18, 130)]), '#3e2a1d', 0)
    if broken > 0.3:
        cv.drawPath(poly([(-120, -40), (-60, 40), (-100, 100), (-30, 190)]), stroke('#3e2a1d', 8))
    cv.restore()

def cctv_on(cv):
    m = [0.33, 0.55, 0.12, 0, 0.02,
         0.38, 0.62, 0.14, 0, 0.05,
         0.30, 0.50, 0.10, 0, 0.0,
         0, 0, 0, 1, 0]
    p = skia.Paint(); p.setColorFilter(skia.ColorFilters.Matrix(m)); cv.saveLayer(None, p)

def cctv_overlay(cv, T, label="CAM 2  -  FRONT COUNTER", clock="02:00"):
    for y in range(0, H, 6): cv.drawLine(0, y, W, y, stroke('#000000', 2, 45))
    rnd = random.Random(int(T * 30))
    for _ in range(140): cv.drawPoint(rnd.uniform(0, W), rnd.uniform(0, H), stroke('#ffffff', 3, 60))
    vignette(cv, 200)
    if int(T * 2) % 2 == 0: cv.drawPath(circ(90, 130, 22), fill('#ff2a2a'))
    cv.drawString("REC", 130, 150, skia.Font(ANTON, 60), fill('#ffffff', 230))
    cv.drawString(label, 60, 230, skia.Font(ANTON, 40), fill('#ffffff', 200))
    s = int((T - 41.0) * 1) if T > 41.0 else 0
    cv.drawString(f"{clock}:{s % 60:02d} AM", 700, 150, skia.Font(ANTON, 60), fill('#ffffff', 230))
    for (x, y, dx, dy) in ((40, 40, 1, 1), (W - 40, 40, -1, 1), (40, H - 40, 1, -1), (W - 40, H - 40, -1, -1)):
        cv.drawLine(x, y, x + 80 * dx, y, stroke('#ffffff', 6, 200)); cv.drawLine(x, y, x, y + 80 * dy, stroke('#ffffff', 6, 200))

# ------------------------------------------------------------------ scenes
def scene_A(cv, T):          # 0 - 5.25 cold open: dark diner, smashed door glass, open box
    z = lerp(1.0, 1.25, eio(prog(T, 0, 5.25)))
    cv.save(); zoom_at(cv, 540, 1150, z)
    D.interior_bg(cv, T, menu=False); D.counter(cv, T)
    open_box(cv, 540, 1110, 1.3)
    # broken window cracks
    for a in range(7):
        ang = a * 0.9 + 0.3; cv.drawLine(130, 750, 130 + math.cos(ang) * 230, 750 + math.sin(ang) * 190, stroke('#ffffff', 5, 200))
    cv.restore()
    night(cv, 140)
    beam = fill('#fff6d0', 110); beam.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 60))
    bx = 540 + 220 * math.sin(T * 0.9)
    cv.drawPath(circ(bx, 1020, 280), beam)
    vignette(cv, 210, (540, 1000))
    if T >= 3.76:
        kk = eo_back(prog(T, 3.76, 4.0), 2.2)
        cv.save(); cv.translate(540, 540); cv.scale(kk, kk); draw_text(cv, "1 THING", 0, 0, 170, '#ff3b3b', outline='#ffffff', ow=10)
        draw_text(cv, "MISSING", 0, 150, 120, '#ffffff', outline=OUT, ow=10); cv.restore()
    flash(cv, T, 0.0, '#ffffff', 200, 0.2)

def scene_B(cv, T):          # 5.25 - 8.15 twelve hours earlier (rewind)
    dark_bg(cv, '#1b1d2e', '#0b0c14')
    k = eo_back(prog(T, 5.3, 5.6))
    cv.save(); cv.translate(540, 820); cv.scale(k, k)
    fs(cv, circ(0, 0, 220), '#fdf0d5', 12)
    for i in range(12):
        a = i / 12 * 2 * math.pi; cv.drawLine(math.sin(a) * 180, -math.cos(a) * 180, math.sin(a) * 200, -math.cos(a) * 200, stroke(OUT, 8))
    ah = -T * 720; am = -T * 2400   # spinning backwards
    cv.save(); cv.rotate(ah); cv.drawLine(0, 0, 0, -110, stroke(OUT, 18)); cv.restore()
    cv.save(); cv.rotate(am); cv.drawLine(0, 0, 0, -165, stroke('#d62828', 10)); cv.restore()
    fs(cv, circ(0, 0, 16), '#1b1b1f', 0); cv.restore()
    if T >= 6.36:
        stamp(cv, 540, 1200, "12 HOURS EARLIER", prog(T, 6.36, 6.6), c='#1b1b1f', bg='#FFD23F', size=96, rot=-4)
    flash(cv, T, 5.25)

def scene_C(cv, T):          # 8.15 - 12.0 vote
    z = lerp(1.15, 1.0, eo_cubic(prog(T, 8.15, 8.7)))
    cv.save(); zoom_at(cv, 540, 1150, z)
    D.interior_bg(cv, T)
    cv.save(); cv.translate(260, 1420); cv.scale(0.66, 0.66)
    character(cv, T, B(look=(0.6, -0.4), mouth='grin' if T >= 12.16 else 'smile', rarm=-75 if T >= 10.42 else -8, brow=-0.2), BENNY); cv.restore()
    D.counter(cv, T)
    if T >= 10.42:   # holds the check
        T3.check(cv, 560, 1120, 0.42, T, amt_at=0, rot=-8)
    cv.restore()
    kout = eo_cubic(prog(T, 11.7, 12.0))
    k = eo_back(prog(T, 8.15, 8.45), 2.2)
    cv.save(); cv.translate(540, 520 - 1100 * kout); cv.rotate(-3); cv.scale(k, k)
    fs(cv, rr(-420, -105, 420, 105, 30), '#FFD23F', 9)
    n = int(round(lerp(0, 95, eo_cubic(prog(T, 8.2, 8.9)))))
    draw_text(cv, f"{n}% OF YOU SAID", 0, -14, 76, '#1b1b1f')
    if T >= 10.42:
        kk = eo_back(prog(T, 10.42, 10.7), 2.4); cv.save(); cv.translate(0, 70); cv.scale(kk, kk)
        draw_text(cv, "TAKE THE CHECK", 0, 0, 66, '#d62828'); cv.restore()
    cv.restore()
    if T >= 8.7:
        kc = eo_back(prog(T, 8.7, 9.0), 1.8)
        cv.save(); cv.translate(lerp(-500, 600, kc) + 900 * kout, 720); cv.rotate(2)
        fs(cv, rr(-410, -60, 410, 60, 60), '#ffffff', 7)
        fs(cv, circ(-348, 0, 38), '#9b5de5', 5); draw_text(cv, "N", -348, 20, 52, '#ffffff')
        cv.drawString("@nonenone024", -295, -10, skia.Font(ANTON, 34), fill('#8a8f99'))
        cv.drawString("1! The people will bless u", -295, 38, skia.Font(ANTON, 44), fill('#1b1b1f'))
        F.icon_heart(cv, 330, 0, 0.3); cv.drawString("7", 362, 16, skia.Font(ANTON, 44), fill('#1b1b1f'))
        cv.restore()
    flash(cv, T, 8.15)

def scene_D(cv, T):          # 12.0 - 19.5 register: +300 check, +140 likes
    dark_bg(cv, '#2b2d42', '#14151f')
    g = fill('#FFD23F', 40); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 160)); cv.drawPath(circ(540, 760, 380), g)
    k = eo_back(prog(T, 12.0, 12.3), 1.8)
    amt = REG0 + CHECK * eo_cubic(prog(T, 13.4, 14.2)) + LIKES * eo_cubic(prog(T, 16.3, 17.4))
    big_register(cv, 540, 760, 1.6 * k, amt)
    if 13.0 <= T < 13.7:   # check flies in
        f = eo_cubic(prog(T, 13.0, 13.6)); T3.check(cv, lerp(-300, 540, f), lerp(1400, 760, f), lerp(0.6, 0.15, f), T, amt_at=0, rot=lerp(-20, 0, f))
    if T >= 13.4: tag(cv, 540, 420, "+$300 CHECK", '#2a9d8f', '#ffffff', 64, eo_back(prog(T, 13.4, 13.7)) * (1 - prog(T, 14.6, 14.8)), rot=-3)
    if 14.8 <= T < 17.2:
        rnd = random.Random(5)
        for i in range(26):
            t0 = 14.8 + i * 0.06; f = prog(T, t0, t0 + 0.6)
            if 0 < f < 1:
                sx = rnd.choice([-80, W + 80]); sy = rnd.uniform(900, 1500)
                heart(cv, lerp(sx, 540, eo_cubic(f)), lerp(sy, 760, eo_cubic(f)) - 160 * math.sin(f * math.pi), 0.9 * (1 - 0.5 * f))
    if T >= 14.8: tag(cv, 540, 420, f"+{LIKES} LIKES", '#ff3b5c', '#ffffff', 64, eo_back(prog(T, 14.8, 15.1)), rot=3)
    if T >= 17.2:
        for i in range(6): sparkle(cv, 540 + math.cos(i) * 330 * (0.7 + prog(T, 17.2, 17.8)), 760 + math.sin(i * 1.7) * 200, 26 * (1 - prog(T, 17.2, 17.9)) + 2)
        kb = prog(T, 17.6, 18.2)
        cv.save(); cv.translate(540, 1180)
        fs(cv, rr(-420, -36, 420, 36, 36), '#3a3d55', 6)
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-414, -30, -414 + 828 * (REG / 1000) * eo_cubic(kb), 30), 30, 30), fill('#7CFF6B'))
        draw_text(cv, f"${REG} OF $1,000 RENT", 0, -60, 52, '#ffffff', outline=OUT, ow=6); cv.restore()
    flash(cv, T, 12.0)

def suit_close(cv, T, mouth_spans):
    D.interior_bg(cv, T, menu=False)
    st = B(look=(0, 0.2), brow=-0.9, mouth=talk(T, mouth_spans) or 'flat', tilt=3)
    cv.save(); cv.translate(560, 1650); cv.scale(0.98, 0.98); character(cv, T, st, SUIT); cv.restore()
    fs(cv, rr(-100, 1500, W + 100, 1580, 10), '#d94b3d'); fs(cv, rr(-100, 1570, W + 100, H + 50, 0), '#f4efe6')

def scene_E(cv, T):          # 19.5 - 25.6 suit: expensive mistake
    z = lerp(1.0, 1.12, eio(prog(T, 19.5, 25.6)))
    cv.save(); zoom_at(cv, 560, 800, z); suit_close(cv, T, [(22.4, 25.2)]); cv.restore()
    cv.drawRect(skia.Rect.MakeWH(W, H), fill('#2a0a0a', int(90 * prog(T, 22.3, 22.8))))
    vignette(cv, 150)
    if T >= 24.48: stamp(cv, 540, 420, "EXPENSIVE MISTAKE", prog(T, 24.48, 24.72), size=84, rot=-5)
    flash(cv, T, 19.5)

def scene_F(cv, T):          # 25.6 - 28.2 he leaves, Benny relieved
    D.interior_bg(cv, T)
    wk = eio(prog(T, 25.7, 27.3)); x = lerp(760, 1300, wk); feet = 1420 - abs(math.sin(T * 8)) * 12 * (25.7 < T < 27.3)
    cv.save(); cv.translate(x, feet); cv.scale(0.7, 0.7); character(cv, T, B(look=(0.9, 0), brow=-0.6, mouth='flat'), SUIT); cv.restore()
    bst = B(look=(0.9, 0), brow=0.5, mouth='flat')
    if T >= 27.1: bst.update(look=(0, 0.2), brow=-0.1, mouth='smile', blink=0.85 if T < 27.6 else 0)
    cv.save(); cv.translate(260, 1420); cv.scale(0.62, 0.62); character(cv, T, bst, BENNY); cv.restore()
    D.counter(cv, T)
    if T >= 27.1: draw_text(cv, "PHEW...", 330, 780, 70, '#ffffff', outline=OUT, ow=8, a=int(255 * prog(T, 27.1, 27.4)))
    flash(cv, T, 25.6)

def scene_G(cv, T):          # 28.2 - 32.25 re-hook
    dark_bg(cv, '#1b1d2e', '#0b0c14')
    k = eo_back(prog(T, 28.96, 29.25), 2.0)
    cv.save(); cv.translate(540, 700); cv.scale(k * (1 + 0.02 * math.sin(T * 9)), k)
    draw_text(cv, "BUT THE BREAK-IN...", 0, 0, 110, '#ffffff', outline=OUT, ow=10); cv.restore()
    if T >= 30.32:
        stamp(cv, 540, 980, "ISN'T EVEN THE", prog(T, 30.32, 30.55), c='#ffffff', bg='#1b1b1f', size=80, rot=3)
    if T >= 30.7:
        stamp(cv, 540, 1180, "CRAZIEST PART", prog(T, 30.7, 30.95), c='#ffffff', bg='#d62828', size=110, rot=-4)
    flash(cv, T, 28.2)

def scene_H(cv, T):          # 32.25 - 39.6 next morning: lock smashed, box open, recipe gone
    if T < 35.15:
        dark_bg(cv, '#5a6b7a', '#2b3440')
        cv.drawRect(skia.Rect.MakeLTRB(0, 1300, W, H), fill('#3a2a20'))
        k = eo_back(prog(T, 32.3, 32.6))
        lock(cv, 540, 900, 1.6 * k, broken=prog(T, 34.08, 34.3))
        if T >= 32.54: tag(cv, 540, 420, "NEXT MORNING", '#FFD23F', '#1b1b1f', 70, eo_back(prog(T, 32.54, 32.8)), rot=-3)
        if T >= 34.08:
            for i in range(5):
                f = prog(T, 34.08, 34.7); sparkle(cv, 540 + math.cos(i * 1.3) * 300 * (0.5 + f), 800 + math.sin(i * 2.1) * 200 * (0.5 + f), 30 * (1 - f) + 2, '#ffffff')
            stamp(cv, 540, 1330, "SMASHED", prog(T, 34.08, 34.3), size=90, rot=6)
        flash(cv, T, 32.25); flash(cv, T, 34.08, '#ffffff', 120)
        return
    z = lerp(1.0, 1.15, eio(prog(T, 35.15, 39.6)))
    cv.save(); zoom_at(cv, 540, 1000, z)
    dark_bg(cv, '#3a2f2b', '#1f1916')
    g = fill('#FFD23F', 50); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 160)); cv.drawPath(circ(540, 1000, 400), g)
    open_box(cv, 540, 1050, 1.8, card=T < 37.75)
    if T >= 37.75:   # the card vanishes in a poof
        f = prog(T, 37.75, 38.3)
        for i in range(10): cv.drawPath(circ(540 + math.cos(i * 0.63) * 260 * f, 830 + math.sin(i * 0.63) * 160 * f, 50 * (1 - f) + 2), fill('#d9d9de', int(200 * (1 - f))))
        if T < 37.95: draw_text(cv, "?", 540, 900, 180, '#ffffff', outline=OUT, ow=10)
    cv.restore()
    if T >= 38.82: stamp(cv, 540, 560, "GONE.", prog(T, 38.82, 39.05), size=180, rot=-6)
    flash(cv, T, 35.15)

def cctv_scene(cv, T):
    D.interior_bg(cv, T, menu=False); D.counter(cv, T)
    open_box(cv, 540, 1110, 1.0, card=T < 44.2)
    # figure walks in at 42.6, at the box at 43.9, turns to camera 45.3
    if T >= 42.4:
        wk = eio(prog(T, 42.5, 43.9)); x = lerp(1300, 700, wk); feet = 1430 - abs(math.sin(T * 7)) * 12 * (42.5 < T < 43.9)
        st = B(look=(-0.9, 0.5), brow=0.2, mouth='flat', rarm=-70 if 43.9 <= T < 45.0 else -8)
        face = T >= 45.32
        if face: st.update(look=(0, -0.2), mouth='flat', brow=0.4)
        hood = dict(OLDMAN); hood.update(jacket='#1e1e24', cuff='#141418', pants='#1e1e24', shirt='#2a2a30')
        cv.save(); cv.translate(x, feet); cv.scale(0.7, 0.7); character(cv, T, st, hood)
        if not face:   # shadowed face until he looks up
            cv.drawPath(rr(-185, -1020, 185, -660, 140), fill('#0b0b10', 235))
        cv.restore()
        if 43.9 <= T < 45.3:   # card lifted out
            f = eo_cubic(prog(T, 43.9, 44.5)); recipe_card(cv, lerp(540, 640, f), lerp(1000, 820, f), 0.45, 8)
    D.counter(cv, T) if False else None
    fs(cv, rr(-100, 1180, W + 100, 1250, 10), '#d94b3d')

def scene_I(cv, T):          # 39.6 - 47.35 security camera
    if T < 41.5:   # Benny at the laptop
        D.interior_bg(cv, T, menu=False)
        cv.save(); cv.translate(540, 1420); cv.scale(0.62, 0.62); character(cv, T, B(look=(0, 0.8), brow=0.6, mouth='flat', sweat=0.5), BENNY); cv.restore()
        D.counter(cv, T)
        cv.save(); cv.translate(540, 1170); fs(cv, rr(-200, -150, 200, 10, 14), '#2b2d42', 7); fs(cv, rr(-180, -130, 180, -10, 6), '#7fb7ff', 0)
        cv.drawPath(circ(-140, -105, 10), fill('#ff2a2a')); cv.drawString("CAM 2", -120, -92, skia.Font(ANTON, 30), fill('#ffffff')); cv.restore()
        tag(cv, 540, 560, "SECURITY CAMERA", '#1b1b1f', '#ffffff', 66, eo_back(prog(T, 40.38, 40.65)), rot=-3)
        flash(cv, T, 39.6); return
    z = 1.0 if T < 45.32 else lerp(1.0, 1.9, eo_cubic(prog(T, 45.32, 46.3)))
    cv.save(); cctv_on(cv); zoom_at(cv, 700, 842, z); cctv_scene(cv, T); cv.restore(); cv.restore()
    cctv_overlay(cv, T)
    if T >= 45.32:
        kk = prog(T, 45.32, 45.5)
        cv.drawPath(rr(400, 520, 1000, 1180, 20), stroke('#ff2a2a', 8, int(255 * kk)))
    if 41.5 <= T < 41.62: cv.drawRect(skia.Rect.MakeWH(W, H), fill('#ffffff', 200))

def scene_J(cv, T):          # 47.35 - 49.9 it's Walter
    cv.save(); cctv_on(cv); zoom_at(cv, 700, 842, 1.9); cctv_scene(cv, 46.3 + (T - 47.35) * 0.2); cv.restore(); cv.restore()
    cctv_overlay(cv, T)
    # freeze-frame color pop on the face
    if T >= 47.7:
        k = eo_back(prog(T, 47.7, 47.95), 2.0)
        cv.save(); cv.translate(540, 520); cv.scale(k, k)
        fs(cv, circ(0, 0, 250), '#FFD23F', 10)
        cv.save(); cv.translate(0, 270); cv.scale(0.52, 0.52); character(cv, T, B(look=(0, 0), brow=0.3, mouth='flat'), OLDMAN); cv.restore()
        cv.restore()
        stamp(cv, 540, 1000, "IT'S WALTER", prog(T, 47.7, 47.95), size=110, rot=-5)
    flash(cv, T, 47.35, '#ffffff', 220, 0.2)

def scene_K(cv, T):          # 49.9 - 55.95 the note
    D.interior_bg(cv, T, menu=False)
    z = lerp(1.0, 1.1, prog(T, 49.9, 55.95))
    cv.save(); zoom_at(cv, 540, 1100, z)
    fs(cv, rr(-100, 1000, W + 100, 1080, 10), '#d94b3d'); fs(cv, rr(-100, 1070, W + 100, H + 50, 0), '#f4efe6')
    k = eo_back(prog(T, 50.0, 50.35))
    cv.save(); cv.translate(540, 900); cv.rotate(-3 + 1.2 * math.sin(T)); cv.scale(k, k)
    fs(cv, rr(-430, -330, 430, 330, 14), '#fdf6e3', 8)
    for i in range(9): cv.drawLine(-400, -220 + i * 70, 400, -220 + i * 70, stroke('#e7d9b9', 3))
    lines = ["She never told you", "the truth about", "this recipe."]
    full_ = sum(len(l) for l in lines); n = lerp(0, full_, prog(T, 52.3, 55.0))
    for i, ln in enumerate(lines):
        take = clamp(n - sum(len(l) for l in lines[:i]), 0, len(ln))
        hand_text(cv, ln, -360, -120 + i * 130, 100, '#1d3557', upto=take)
    if T >= 55.1: hand_text(cv, "- W", 200, 260, 90, '#1d3557')
    cv.restore(); cv.restore()
    night(cv, 70)
    vignette(cv, 160)
    flash(cv, T, 49.9)

def art_police(cv):
    fs(cv, poly([(0, -260), (150, -200), (150, -40), (0, 60), (-150, -40), (-150, -200)]), '#2f4b8c', 8)
    fs(cv, circ(0, -110, 70), '#f2c14e', 7)
    fs(cv, poly([(math.sin(i * math.pi / 5) * (44 if i % 2 == 0 else 18), -110 - math.cos(i * math.pi / 5) * (44 if i % 2 == 0 else 18)) for i in range(10)]), '#2f4b8c', 0)
    for i, c in enumerate(('#e63946', '#3a86ff')): fs(cv, rr(-150 + i * 170, 80, -20 + i * 170, 140, 14), c, 6)
def art_find(cv):
    cv.save(); cv.translate(0, 20); cv.scale(0.33, 0.33); character(cv, 0, B(look=(0, 0), mouth='smile'), OLDMAN); cv.restore()
    cv.save(); cv.translate(80, -140); cv.drawPath(circ(0, 0, 80), stroke(OUT, 22)); cv.drawPath(circ(0, 0, 80), stroke('#b8bec9', 12))
    cv.drawPath(circ(0, 0, 70), fill('#bfe4ff', 90)); cv.drawLine(56, 56, 130, 130, stroke(OUT, 30)); cv.drawLine(56, 56, 130, 130, stroke('#7a4b1e', 18)); cv.restore()

def scene_L(cv, T):          # 55.95 - 63.4 choice
    dark_bg(cv)
    for cx, tin in ((290, 57.02), (790, 60.42)):
        if T < tin:
            cv.drawPath(rr(cx - 235, 980 - 330, cx + 235, 980 + 330, 34), stroke('#ffffff', 6, 90)); draw_text(cv, "?", cx, 1050, 220, '#ffffff', a=90)
    F.choice_card(cv, T, 290, 980, '1', ("CALL THE", "POLICE"), art_police, 57.02, 1.0 if (57.02 <= T < 60.42 or T >= 62.6) else 0.0)
    F.choice_card(cv, T, 790, 980, '2', ("FIND WALTER &", "HEAR THE TRUTH"), art_find, 60.42, 1.0 if T >= 60.42 else 0.0)
    if T >= 60.42:
        k = eo_back(prog(T, 60.42, 60.72)); cv.save(); cv.translate(540, 1000); cv.scale(k, k)
        fs(cv, circ(0, 0, 70), '#FFD23F', 8); draw_text(cv, "OR", 0, 32, 84, '#1b1b1f'); cv.restore()
    flash(cv, T, 55.95)

def pill(cv, x, y, k, user, text, c):
    if k <= 0: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    fs(cv, rr(-400, -55, 400, 55, 55), '#ffffff', 7)
    fs(cv, circ(-340, 0, 36), c, 5); draw_text(cv, user[1].upper(), -340, 19, 48, '#ffffff')
    cv.drawString(user, -290, -8, skia.Font(ANTON, 32), fill('#8a8f99'))
    cv.drawString(text, -290, 36, skia.Font(ANTON, 42), fill('#1b1b1f')); cv.restore()

def scene_M(cv, T):          # 63.4 - 67.95 fake recipe callback
    dark_bg(cv, '#2b2d42', '#14151f')
    k = eo_back(prog(T, 63.5, 63.8))
    cv.save(); cv.translate(540, 1150); cv.scale(k, k); recipe_card(cv, 0, 0, 1.3, -4); cv.restore()
    if T >= 65.48: stamp(cv, 560, 1160, "FAKE?", prog(T, 65.48, 65.7), size=150, rot=-12)
    for i, (u, txt, c, t0) in enumerate((("@HarleenArora", "Tell a wrong recipe for 2000", '#e76f51', 63.64),
                                          ("@EvelynTyrrell", "Number two, but give a wrong recipe", '#2a9d8f', 64.0),
                                          ("@mejustdoingstuffyay", "Wrong recipe", '#9b5de5', 64.4))):
        pill(cv, 540 + (i - 1) * 30, 330 + i * 140, eo_back(prog(T, t0, t0 + 0.3)), u, txt, c)
    if T >= 66.94: tag(cv, 540, 1560, "REMEMBER THAT...", '#FFD23F', '#1b1b1f', 80, eo_back(prog(T, 66.94, 67.2)), rot=3)
    flash(cv, T, 63.4)

def scene_N(cv, T):          # 67.95 - end
    D.interior_bg(cv, T); D.counter(cv, T)
    cv.save(); cv.translate(540, 1420); cv.scale(0.6, 0.6)
    character(cv, T, B(look=(0, 0.3), brow=0.7 if T < 73.1 else 1.0, mouth='flat', sweat=prog(T, 73.1, 73.8)), BENNY); cv.restore()
    fs(cv, rr(-100, 1180, W + 100, 1250, 10), '#d94b3d')
    cv.drawRect(skia.Rect.MakeWH(W, H), fill('#0b0d18', 60))
    k1 = eo_back(prog(T, 68.04, 68.35)); k2 = eo_back(prog(T, 69.72, 70.0))
    if T >= 68.04:
        cv.save(); cv.translate(290, 820); cv.scale(k1, k1); F.icon_follow(cv, 0, 0, 1.1)
        draw_text(cv, "FOLLOW", 0, 170, 70, '#ffffff', outline=OUT, ow=8); draw_text(cv, "= 1 CUSTOMER", 0, 240, 56, '#7CFF6B', outline=OUT, ow=7); cv.restore()
    if T >= 69.72:
        cv.save(); cv.translate(790, 820); cv.scale(k2, k2); F.icon_heart(cv, 0, 0, 1.0)
        draw_text(cv, "LIKE", 0, 170, 70, '#ffffff', outline=OUT, ow=8); draw_text(cv, "= $1", 0, 240, 56, '#7CFF6B', outline=OUT, ow=7); cv.restore()
    flash(cv, T, 67.95)

SCENES = [(0, 5.25, scene_A, None), (5.25, 8.15, scene_B, None), (8.15, 12.0, scene_C, 'hud'), (12.0, 19.5, scene_D, None),
          (19.5, 25.6, scene_E, None), (25.6, 28.2, scene_F, 'hud'), (28.2, 32.25, scene_G, None), (32.25, 39.6, scene_H, None),
          (39.6, 47.35, scene_I, None), (47.35, 49.9, scene_J, None), (49.9, 55.95, scene_K, None), (55.95, 63.4, scene_L, None),
          (63.4, 67.95, scene_M, None), (67.95, 999, scene_N, 'hud')]

def frame(cv, T):
    cv.clear(col('#000000'))
    for a, b, fn, hud in SCENES:
        if a <= T < b: break
    cv.save(); fn(cv, T); cv.restore()
    if hud:
        D.register_hud(cv, T, REG0 if T < 17.2 else REG)
        D.rent_sign(cv, T, 73.1 if T >= 67.95 else None)
    if T >= END_T:
        D.end_card(cv, T, END_T)
        k = eo_back(prog(T, END_T, END_T + 0.35))
        cv.save(); cv.translate(540, 1090); cv.scale(k, k); cv.rotate(-3)
        fs(cv, rr(-330, 62, 330, 140, 10), '#FFD23F', 0); draw_text(cv, "DAY 5 TOMORROW", 0, 110, 72, '#d62828'); cv.restore()
    else:
        F.CAPS = CAPS; F.captions(cv, T)

def render_png(T, path):
    surf = skia.Surface(W, H); frame(surf.getCanvas(), T); surf.makeImageSnapshot().save(path, skia.kPNG)

def render(out, f0=0, f1=None):
    f1 = f1 or int(DUR * FPS); tmp = out.replace('.mp4', '.tmp.mp4')
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    surf = skia.Surface(W, H); cv = surf.getCanvas()
    for f in range(f0, f1):
        frame(cv, f / FPS); pr.stdin.write(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    pr.stdin.close()
    if pr.wait() == 0: os.replace(tmp, out)
    else: sys.exit('ffmpeg failed')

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
    glass = lambda: lp(noise(0.6), 0.9)[:int(0.6 * SR)] * env(int(0.6 * SR), 0.001, 0.15) + np.pad(tone(3520, 0.5, 0.12) * 0.2 + tone(4186, 0.5, 0.08) * 0.15, (0, int(0.1 * SR)))
    # music
    add(mus, 0.0, M.pad([37, 44, 49, 52], 5.25), 0.32)
    for k in range(8): add(mus, 5.3 + k * 0.33, M.tone(1200 - k * 90, 0.15, 0.05) * 0.15)   # rewind ticks
    groove(8.15, 19.5, drums=True, keys=1.0)
    add(mus, 19.5, M.pad([38, 45, 50], 6.1), 0.3)
    groove(25.6, 28.2, drums=False, keys=0.7, warm=True)
    add(mus, 28.9, M.pad([37, 44, 49, 52], 10.7), 0.32)
    add(mus, 39.6, M.pad([36, 43, 48, 51], 10.3), 0.34)
    groove(49.9, 55.95, drums=False, keys=0.8, warm=True)
    groove(55.95, 63.4, drums=True, keys=1.0)
    add(mus, 63.4, M.pad([45, 52, 57], 4.55), 0.25)
    groove(67.95, END_T, drums=True, keys=0.8)
    for k, m in enumerate([53, 57, 60, 64, 69]): add(mus, END_T + k * 0.03, M.epiano(m, 2.4, 0.2))
    # sfx
    add(sfx, 0.0, glass(), 0.8); add(sfx, 0.05, slam(), 1.2); add(sfx, 3.76, M.sting(98, 103.8), 0.4); add(sfx, 3.76, slam())
    add(sfx, 5.05, w, 1.0); add(sfx, 6.36, slam())
    add(sfx, 7.95, w, 0.9); add(sfx, 8.15, slam()); add(sfx, 8.75, tone(1320, 0.2, 0.05) * 0.25); add(sfx, 10.42, ding(), 0.6)
    add(sfx, 11.8, w, 0.9); add(sfx, 13.0, w, 0.6); add(sfx, 13.6, ding())
    for i in range(26): add(sfx, 14.8 + i * 0.06 + 0.55, tone(1568 + (i % 4) * 196, 0.12, 0.04) * 0.12)
    add(sfx, 17.2, ding()); add(sfx, 19.3, w, 0.9); add(sfx, 22.35, M.sting(98, 103.8), 0.35); add(sfx, 24.48, slam() * 1.2)
    add(sfx, 25.4, w, 0.8)
    for k in range(6): add(sfx, 25.7 + k * 0.27, tone(110, 0.08, 0.03, 0.001), 0.35)
    for k in range(6): add(sfx, 27.2 + k * 0.07, tone(2093 + (k % 2) * 300, 0.5, 0.18) * 0.12)   # door bell as he leaves
    add(sfx, 28.0, w, 0.9); add(sfx, 28.96, slam()); add(sfx, 30.32, slam()); add(sfx, 30.7, slam() * 1.3); add(sfx, 30.7, M.sting(110, 116), 0.35)
    add(sfx, 32.05, w, 0.9); add(sfx, 34.08, glass(), 0.6); add(sfx, 34.08, tone(180, 0.3, 0.08, 0.001), 0.8)
    add(sfx, 34.95, w, 0.9); add(sfx, 37.75, lp(noise(0.4), 0.2) * env(int(0.4 * SR), 0.01, 0.15), 0.4); add(sfx, 38.82, slam() * 1.3); add(sfx, 38.82, M.womp(0.5), 0.2)
    add(sfx, 39.4, w, 0.8); add(sfx, 40.38, tone(880, 0.2, 0.05) * 0.3)
    add(sfx, 41.5, lp(noise(0.25), 0.7) * env(int(0.25 * SR), 0.001, 0.08), 0.5)
    add(sfx, 41.5, lp(noise(5.8), 0.9) * 0.04)                                               # CCTV hiss
    for k in range(6): add(sfx, 42.5 + k * 0.24, tone(100, 0.08, 0.03, 0.001), 0.3)
    add(sfx, 43.92, lp(noise(0.2), 0.3) * env(int(0.2 * SR), 0.002, 0.05), 0.4)
    add(sfx, 45.32, M.sting(98, 146.8), 0.45); add(sfx, 45.32, tone(60, 0.6, 0.2, 0.001) * 0.9)
    add(sfx, 47.35, slam() * 1.4); add(sfx, 47.7, M.sting(110, 165), 0.35)
    add(sfx, 49.7, w, 0.8)
    for i in range(26): add(sfx, 52.3 + i * 0.1, lp(noise(0.06), 0.5) * env(int(0.06 * SR), 0.002, 0.02), 0.12)   # pen
    add(sfx, 55.75, w, 1.0); add(sfx, 57.02, slam()); add(sfx, 57.02, tone(880, 0.4, 0.08), 0.3); add(sfx, 60.42, slam()); add(sfx, 60.42, tone(1046, 0.4, 0.08), 0.3)
    add(sfx, 63.2, w, 0.9)
    for k, t0 in enumerate((63.64, 64.0, 64.4)): add(sfx, t0, tone(1320 + k * 200, 0.2, 0.05) * 0.25)
    add(sfx, 65.48, slam()); add(sfx, 66.94, M.sting(110, 116), 0.3)
    add(sfx, 67.75, w, 0.9); add(sfx, 68.04, tone(880, 0.3, 0.08) * 0.35); add(sfx, 69.72, ding(), 0.8)
    add(sfx, 73.1, M.sting(98, 146.8), 0.35)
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
    mode = sys.argv[1]; os.makedirs('/tmp/diner4', exist_ok=True)
    if mode == 'sheet':
        ts = [float(x) for x in sys.argv[3:]]; paths = []
        for T in ts:
            p = f'/tmp/diner4/f_{T:05.2f}.png'; render_png(T, p); paths.append(p)
        args = ['ffmpeg', '-v', 'error', '-y']
        for p in paths: args += ['-i', p]
        n = len(paths); cols = 6
        fl = ''.join(f'[{i}:v]scale=270:480[s{i}];' for i in range(n))
        fl += ''.join(f'[s{i}]' for i in range(n)) + f'xstack=inputs={n}:layout=' + '|'.join(f'{(i % cols) * 270}_{(i // cols) * 480}' for i in range(n)) + '[o]'
        subprocess.run(args + ['-filter_complex', fl, '-map', '[o]', sys.argv[2]], check=True)
    elif mode == 'render': render(sys.argv[2], *(int(x) for x in sys.argv[3:5]))
    elif mode == 'audio': audio(sys.argv[2])
