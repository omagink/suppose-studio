"""Our Diner Day 2: animation DRAFT on the nominal timeline (built 2026-12-10 in the 11:00 test run,
before the owner's VO exists). Two layers, per the vote-driven rule in CLAUDE.md:
  opener 'burger' or 'sign' (0 .. OPEN_END)  +  shared body (OPEN_END .. TOTAL)
Timings follow the draft script in analytics/reports/2026-12-10-morning.md. When the VO arrives:
  1. faster-whisper word times -> write OLD/NEW anchor lists (copy fit_to_vo_day1.py's pattern)
  2. rewrite CAPS from the real VO words; set CFG numbers (real like total, real vote %, real top comment)
Usage:
  python day2.py stills burger 0.5 3 7 ...      -> /tmp/diner2/<opener>_<t>.png
  python day2.py sheet burger out.jpg            -> 16-frame contact sheet
  python day2.py render burger f0 f1 out.mp4     -> frames f0..f1 (30 fps, nominal timeline)
"""
import math, random, sys, os, subprocess, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import full as F
from full import (skia, W, H, FPS, OUT, col, clamp, lerp, prog, eo_cubic, ei_cubic, eo_back, eio,
                  fill, stroke, fs, rr, circ, oval, poly, draw_text, text_w, sparkle,
                  street_bg, character, burger, dark_bg, choice_card, side_person, ANTON)

# ---- numbers that must be REAL at build time (fill from Windsor reads; never estimate) ----
CFG = dict(
    # per opener: vote share of that option (one vote per username) + its top real comment (most likes).
    # IG tally 12-10 08:30 ET: 1 BURGER 3 (_2tink, sunlit.shayx, thehoodluv) vs 2 SIGN 2 (harris_8th_, jackstauber.fan)
    burger=dict(pct=60, pct_label="SECRET BURGER", top_user="@sunlit.shayx", top_text="Burger recipe"),
    sign=dict(pct=40, pct_label="FIX THE SIGN", top_user="@harris_8th_", top_text="2"),
    register=50,                                   # $50 + likes at build time (Day 1 IG likes 144 at 08:30 ET 12-10 -> 194)
    customers=1,                                   # customers HUD value (see notes: follows since Day 1, or 1 = first walk-in)
    days_from=5, days_to=4,
)
OPEN_END = 6.0
TOTAL = 40.0

CUSTOMER = dict(skin='#c68642', hair='cap', hair_c='#457b9d', jacket='#e9c46a', cuff='#c9a227', shirt='#ffffff', pants='#3d405b')
YOU = None  # default style from full.py

# ------------------------------------------------------------------ shared HUD
def register_hud(cv, t, amount, t_in=0.0, from_amt=None):
    if t < t_in: return
    k = prog(t, t_in, t_in + 0.28)
    sc = lerp(1.6, 1.0, eo_back(k, 2.2)) if k < 1 else 1.0
    cv.save(); cv.translate(255, 300); cv.rotate(-4); cv.scale(sc * 0.82, sc * 0.82)
    fs(cv, rr(-215, -105, 215, 120, 26), '#2e3440')
    fs(cv, rr(-235, -150, 235, -78, 18), '#e63946')
    draw_text(cv, "CASH IN REGISTER", 0, -95, 52, '#ffffff', outline=OUT, ow=6)
    fs(cv, rr(-190, -60, 190, 95, 14), '#16301f', 6)
    amt = amount
    if from_amt is not None:
        r = prog(t, t_in + 0.1, t_in + 0.9); amt = lerp(from_amt, amount, eo_cubic(r))
    s = f"${amt:,.0f}"
    glow = fill('#7CFF6B', 140); glow.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
    font = skia.Font(ANTON, 120); w = font.measureText(s)
    cv.drawString(s, -w / 2, 60, font, glow); cv.drawString(s, -w / 2, 60, font, fill('#9dff8f'))
    cv.restore()

def rent_sign(cv, t, t_hot=None):
    hot = t_hot is not None and t >= t_hot
    ang = 4 * math.sin(t * 1.3)
    if hot: tt = t - t_hot; ang += 10 * math.exp(-2.5 * tt) * math.sin(11 * tt)
    cv.save(); cv.translate(830, -10); cv.rotate(ang); cv.scale(0.82, 0.82)
    for sx in (-1, 1):
        for j in range(7): cv.drawPath(oval(sx * 140, 20 + j * 30, 9, 15), stroke('#5b5f66', 6))
    fs(cv, rr(-200, 215, 200, 470, 22), '#ffd6d6' if hot else '#f2a541')
    cv.drawPath(rr(-182, 233, 182, 452, 14), stroke('#d62828' if hot else '#b8731a', 5))
    for sx in (-1, 1): fs(cv, circ(sx * 140, 236, 12), '#5b5f66', 5)
    draw_text(cv, "RENT DUE IN", 0, 295, 52, '#2b2d42')
    d = CFG['days_to'] if hot else CFG['days_from']
    sc = lerp(1.6, 1.0, eo_back(prog(t, t_hot, t_hot + 0.25), 2.2)) if hot else 1.0
    cv.save(); cv.translate(0, 350); cv.scale(sc, sc)
    draw_text(cv, f"{d} DAYS", 0, 35, 96, '#d62828', outline='#ffffff', ow=8)
    cv.restore()
    draw_text(cv, "$1,000", 0, 442, 46, '#2b2d42')
    cv.restore()

def customers_pill(cv, t, n, t_in, pos=(540, 470), pop_at=None):
    if t < t_in: return
    k = prog(t, t_in, t_in + 0.25)
    sc = (lerp(0.3, 1.0, eo_back(k, 2.4)) if k < 1 else 1.0) * 0.8
    cv.save(); cv.translate(*pos); cv.scale(sc, sc)
    fs(cv, rr(-290, -70, 290, 70, 70), '#ffffff')
    draw_text(cv, "CUSTOMERS", -70, 30, 76, '#2b2d42')
    shown = n if (pop_at is None or t >= pop_at) else 0
    wob = 0
    if pop_at is not None and t >= pop_at: wob = math.sin((t - pop_at) * 18) * 10 * math.exp(-(t - pop_at) * 2.5)
    cv.save(); cv.translate(200, 0); cv.rotate(wob)
    fs(cv, circ(0, 0, 54), '#2a9d8f' if shown else '#d62828', 6)
    draw_text(cv, str(shown), 0, 34, 92 if shown < 10 else 70, '#ffffff')
    cv.restore(); cv.restore()
    if pop_at is not None:
        f = prog(t, pop_at, pop_at + 0.9)
        if 0 < f < 1: draw_text(cv, "+1", pos[0] + 200, pos[1] - 90 - 120 * f, 90, '#7CFF6B', outline=OUT, ow=10, a=int(255 * (1 - f)))

# ------------------------------------------------------------------ captions (nominal; rewrite from VO words)
CAPS = {
 'burger': [
  (0.00, 1.30, [("60%", 1), ("OF", 0), ("YOU", 0), ("SAID...", 0)]),
  (1.30, 2.40, [("THE", 0), ("SECRET", 1), ("BURGER.", 0)]),
  (2.40, 3.60, [("GRANDMA'S", 0), ("RECIPE", 1), ("BOX.", 0)]),
  (3.60, 4.70, [("ONE", 0), ("CARD,", 0), ("TAPED", 1), ("SHUT.", 0)]),
  (4.70, 6.00, [("\"EMERGENCIES", 1), ("ONLY.\"", 0)]),
 ],
 'sign': [
  (0.00, 1.50, [("YOU", 0), ("SAID", 0), ("FIX", 0), ("THE", 0), ("SIGN.", 1)]),
  (1.50, 3.20, [("ONE", 0), ("KICK...", 1)]),
  (3.20, 6.00, [("AND", 0), ("THE", 0), ("WHOLE", 0), ("STREET", 1), ("CAN", 0), ("SEE", 0), ("US.", 0)]),
 ],
 'body': [
  (6.00, 7.00, [("DOORS", 0), ("OPEN.", 1)]),
  (7.00, 8.60, [("ONE", 1), ("CUSTOMER.", 0)]),
  (8.60, 10.20, [("HE", 0), ("SITS", 0), ("DOWN,", 0)]),
  (10.20, 11.60, [("READS", 0), ("THE", 0), ("MENU...", 1)]),
  (11.60, 12.80, [("AND", 0), ("LAUGHS.", 1)]),
  (12.80, 14.40, [("GRANDMA'S", 0), ("PRICES.", 1)]),
  (14.40, 15.60, [("FROM", 0), ("1984.", 1)]),
  (15.60, 17.20, [("A", 0), ("BURGER:", 0), ("99", 1), ("CENTS.", 1)]),
  (17.20, 19.20, [("KEEP", 0), ("THEM,", 0), ("EVERYONE", 0), ("COMES", 0), ("BACK...", 1)]),
  (19.20, 21.60, [("WE", 0), ("LOSE", 1), ("MONEY", 1), ("ON", 0), ("EVERY", 0), ("PLATE.", 0)]),
  (21.60, 23.20, [("RAISE", 1), ("THEM...", 0)]),
  (23.20, 24.60, [("WE", 0), ("MIGHT", 0), ("LOSE", 1), ("HIM.", 0)]),
  (24.60, 26.80, [("1:", 1), ("KEEP", 0), ("GRANDMA'S", 0), ("PRICES.", 0)]),
  (26.80, 29.20, [("2:", 1), ("CHARGE", 0), ("WHAT", 0), ("IT'S", 0), ("WORTH.", 0)]),
  (29.20, 31.00, [("COMMENT", 0), ("1", 1), ("OR", 0), ("2.", 1)]),
  (31.00, 32.60, [("AND", 0), ("THE", 0), ("LANDLORD", 1)]),
  (32.60, 33.80, [("JUST", 0), ("TEXTED.", 0)]),
  (34.20, 35.60, [("FRIDAY...", 1)]),
  (35.60, 37.80, [("IS", 0), ("NOW", 0), ("IN", 0), ("FOUR", 1), ("DAYS.", 1)]),
 ],
}
def captions(cv, t, opener):
    F.CAPS = CAPS[opener] + CAPS['body']
    F.captions(cv, t)

# ------------------------------------------------------------------ banner: "60% OF YOU SAID" + top comment
def vote_banner(cv, t, t_out=2.3, opener='burger', y=520):
    V = CFG[opener]
    if t > t_out + 0.3: return
    k = eo_back(prog(t, 0.0, 0.25), 2.2); kout = eo_cubic(prog(t, t_out, t_out + 0.3))
    cv.save(); cv.translate(540, y - 1100 * kout); cv.rotate(-3); cv.scale(k, k)
    fs(cv, rr(-400, -95, 400, 95, 30), '#FFD23F', 9)
    draw_text(cv, f"{V['pct']}% OF YOU SAID", 0, -10, 74, '#1b1b1f')
    draw_text(cv, V['pct_label'], 0, 70, 64, '#d62828')
    cv.restore()
    # comment bubble slides in at 0.5 s
    kc = eo_back(prog(t, 0.5, 0.8), 1.8)
    if t >= 0.5:
        cv.save(); cv.translate(lerp(-500, 540, kc) + 900 * kout, y + 180); cv.rotate(2)
        fs(cv, rr(-330, -60, 330, 60, 60), '#ffffff', 7)
        fs(cv, circ(-268, 0, 38), '#9b5de5', 5)
        draw_text(cv, V['top_user'][1:2].upper(), -268, 20, 52, '#ffffff')
        cv.drawString(V['top_user'], -215, -10, skia.Font(ANTON, 34), fill('#8a8f99'))
        cv.drawString(V['top_text'], -215, 38, skia.Font(ANTON, 48), fill('#1b1b1f'))
        F.icon_heart(cv, 280, 0, 0.32)
        cv.restore()

# ------------------------------------------------------------------ interior
def interior_bg(cv, t, menu=True, price=None):
    # wall + checker floor
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 1300)], [col('#fff3dc'), col('#f6dfb8')]))
    cv.drawRect(skia.Rect.MakeLTRB(-300, -300, W + 300, 1330), p)
    cv.drawRect(skia.Rect.MakeLTRB(-300, 1000, W + 300, 1060), fill('#2a9d8f'))
    cv.drawLine(-300, 1000, W + 300, 1000, stroke(OUT, 6)); cv.drawLine(-300, 1060, W + 300, 1060, stroke(OUT, 6))
    for i in range(-4, 16):
        for j in range(8):
            x = i * 110 + (j % 2) * 0; y = 1330 + j * 110
            if (i + j) % 2 == 0: cv.drawRect(skia.Rect.MakeLTRB(x, y, x + 110, y + 110), fill('#1b1b1f'))
            else: cv.drawRect(skia.Rect.MakeLTRB(x, y, x + 110, y + 110), fill('#fbfbf6'))
    # window with street (left)
    fs(cv, rr(-60, 560, 330, 940, 10), '#9fd4e8')
    cv.drawPath(poly([(10, 930), (70, 930), (200, 570), (140, 570)]), fill('#ffffff', 110))
    # pendant lamps
    for x in (250, 540, 830):
        cv.drawLine(x, -300, x, 140, stroke('#5b5f66', 5))
        pth = skia.Path(); pth.moveTo(x - 70, 210); pth.quadTo(x, 100, x + 70, 210); pth.close()
        fs(cv, pth, '#d94b3d', 6)
        g = fill('#fff3b0', 60); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 40))
        cv.drawPath(circ(x, 240, 90), g)
    # menu board (right wall)
    if menu: menu_board(cv, 830, 650, 0.64, price=price)

def menu_board(cv, cx, cy, s, highlight=0.0, prices=("99¢", "49¢", "79¢"), stamp=0.0, price=None):
    cv.save(); cv.translate(cx, cy); cv.scale(s, s)
    fs(cv, rr(-250, -230, 250, 230, 18), '#2b2d42', 9)
    fs(cv, rr(-230, -210, 230, 210, 10), '#3a3d55', 0)
    draw_text(cv, "MENU", 0, -140, 70, '#FFD23F')
    rows = (("BURGER", prices[0]), ("FRIES", prices[1]), ("SHAKE", prices[2]))
    for i, (a, b) in enumerate(rows):
        y = -50 + i * 82
        cv.drawString(a, -195, y, skia.Font(ANTON, 58), fill('#ffffff'))
        hl = i == 0 and highlight > 0
        if i == 0 and price is not None:      # price = flip progress 0..1 (99c -> $9)
            sx = max(0.05, abs(math.cos(price * math.pi)))
            cv.save(); cv.translate(160, y - 22); cv.scale(1.25 * sx, 1.25)
            fs(cv, rr(-62, -38, 62, 38, 8), '#FFD23F' if price >= 0.5 else '#3a3d55', 5)
            draw_text(cv, "$9" if price >= 0.5 else b, 0, 24, 62, '#d62828' if price >= 0.5 else '#7CFF6B')
            cv.restore(); continue
        draw_text(cv, b, 160, y, 64 + 20 * highlight * (i == 0), '#7CFF6B' if not hl else '#FFD23F', align='c')
    draw_text(cv, "PRICES SINCE 1984", 0, 196, 34, '#b8bccc')
    if stamp > 0:
        cv.save(); cv.translate(0, -20); cv.rotate(-12); k = eo_back(stamp, 2.2); cv.scale(lerp(2, 1, k), lerp(2, 1, k))
        fs(cv, rr(-210, -60, 210, 60, 14), '#ffffff', 0, )
        cv.drawPath(rr(-210, -60, 210, 60, 14), stroke('#d62828', 10))
        draw_text(cv, "LOSING MONEY", 0, 24, 66, '#d62828')
        cv.restore()
    cv.restore()

def counter(cv, t):
    fs(cv, rr(-100, 1180, W + 100, 1250, 10), '#d94b3d')
    fs(cv, rr(-100, 1240, W + 100, 1420, 0), '#f4efe6')
    cv.drawRect(skia.Rect.MakeLTRB(-100, 1300, W + 100, 1320), fill('#b8bec9'))
    for x in (130, 400, 940):
        fs(cv, rr(x - 60, 1420, x + 60, 1450, 12), '#d94b3d')
        fs(cv, rr(x - 10, 1450, x + 10, 1620, 4), '#b8bec9', 5)
        fs(cv, oval(x, 1625, 55, 14), '#8a8f99', 5)

def recipe_box(cv, t, x, y, s, open_k=0.0, rip=None):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    fs(cv, rr(-170, -40, 170, 130, 14), '#a0522d')
    cv.drawLine(-170, 0, 170, 0, stroke('#6e3a1f', 5))
    draw_text(cv, "RECIPES", 0, 90, 50, '#ffe9c7')
    # lid opens
    lk = eo_cubic(open_k)   # lid pops off and flies out to the left
    cv.save(); cv.translate(-700 * lk, -40 - 260 * math.sin(lk * math.pi * 0.8)); cv.rotate(-35 * lk)
    fs(cv, rr(-170, -30, 170, 10, 12), '#b5653a'); cv.restore()
    # card rises
    if open_k > 0:
        up = 260 * eo_back(prog(open_k, 0.3, 1.0), 1.6)
        cv.save(); cv.translate(0, -up); cv.rotate(-4 + 4 * math.sin(t * 3))
        fs(cv, rr(-150, -150, 150, 60, 10), '#fdf0d5', 7)
        cv.drawLine(-120, -100, 120, -100, stroke('#e07a5f', 3))
        draw_text(cv, "SECRET BURGER", 0, -110, 40, '#7a3e1d')
        for i in range(3): cv.drawLine(-120, -60 + i * 34, 90 - i * 30, -60 + i * 34, stroke('#8d909a', 4))
        rk = 0.0 if rip is None else prog(t, rip, rip + 0.35)
        if rk < 1:   # tape across the card
            cv.save(); cv.translate(lerp(0, 260, ei_cubic(rk)), lerp(0, -200, ei_cubic(rk))); cv.rotate(lerp(-14, 40, rk))
            fs(cv, rr(-190, -48, 190, 48, 4), '#f2e394', 4)
            draw_text(cv, "EMERGENCIES ONLY", 0, 16, 40, '#d62828')
            cv.restore()
        else:
            g = fill('#fff3b0', 120); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 30))
            cv.drawPath(rr(-160, -160, 160, 70, 14), g)
        cv.restore()
    cv.restore()

# ------------------------------------------------------------------ openers
def opener_burger(cv, t):
    z = lerp(1.25, 1.0, eo_cubic(prog(t, 0, 0.6))) * lerp(1.0, 1.08, prog(t, 0.6, 6.0))
    cv.save(); cv.translate(540, 1150); cv.scale(z, z); cv.translate(-540, -1150)
    interior_bg(cv, t, menu=False)
    st = dict(larm=8, rarm=-8, look=(0.7, 0.5), brow=0.4, mouth='o', blink=0, eye_r=1.1, pupil=0.8, sweat=0, tilt=4)
    if t >= 4.9: st.update(mouth='grin', look=(0.7, 0.1), brow=0.1, eye_r=1.2, pupil=1.1)
    cv.save(); cv.translate(230, 1400); cv.scale(0.72, 0.72); character(cv, t, st, dict(apron='#ffffff')); cv.restore()
    counter(cv, t)
    recipe_box(cv, t, 640, 1150, 1.25, open_k=prog(t, 2.3, 3.4), rip=4.9)
    if 4.9 <= t < 5.6:
        kk = prog(t, 4.9, 5.6)
        for dx, dy in ((-160, -330), (150, -380), (190, -200), (-170, -150)):
            sparkle(cv, 640 + dx * (0.6 + kk), 1000 + dy * (0.4 + kk * 0.5), 30 * (1 - kk) + 3)
    cv.restore()

def opener_sign(cv, t):
    on = 'on' if t >= 2.15 and not (2.3 < t < 2.4 or 2.55 < t < 2.6) else 'off'
    z = lerp(1.25, 1.0, eo_cubic(prog(t, 0, 0.6)))
    if t >= 3.2: z = lerp(1.0, 0.92, eio(prog(t, 3.2, 6.0)))
    cv.save(); cv.translate(540, 1100); cv.scale(z, z); cv.translate(-540, -1100)
    street_bg(cv, t, sign=on, open_lit=(on == 'on'))
    if on == 'on':
        g = fill('#ff5fa2', 50); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 120))
        cv.drawPath(rr(100, 300, 980, 1300, 200), g)
    # you, kicking the pole: body leans + impact star at 2.1
    st = dict(larm=30, rarm=-40, look=(0.9, 0.5), brow=0.8, mouth='flat', blink=0, eye_r=1.0, pupil=1.0, sweat=0, tilt=-6)
    lean = 0
    if 1.6 <= t < 2.15: lean = 14 * eo_cubic(prog(t, 1.6, 2.1))
    if t >= 2.15: st.update(mouth='grin', look=(0.6, -0.8), brow=0.1, larm=10, rarm=-75, tilt=lean - 3); lean = 14 * (1 - eo_cubic(prog(t, 2.15, 2.6)))
    # power box on the sidewalk
    fs(cv, rr(600, 1230, 780, 1470, 14), '#8a94a6')
    fs(cv, rr(620, 1250, 760, 1330, 8), '#FFD23F', 5); draw_text(cv, "POWER", 690, 1308, 44, '#1b1b1f')
    cv.drawLine(690, 1230, 690, 1080, stroke('#3b3d50', 10)); cv.drawLine(690, 1080, 700, 600, stroke('#3b3d50', 6))
    if t >= 2.15:
        g = fill('#FFD23F', int(200 * clamp(1 - (t - 2.15) / 0.6))); g.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 18))
        cv.drawLine(690, 1230, 700, 600, g)
    cv.save(); cv.translate(300, 1880); cv.rotate(lean); cv.scale(0.8, 0.8); character(cv, t, st); cv.restore()
    if 2.1 <= t < 2.5:
        k = prog(t, 2.1, 2.5)
        cv.save(); cv.translate(660, 1380); cv.scale(lerp(0.5, 1.4, k), lerp(0.5, 1.4, k))
        pts = []
        for i in range(16):
            r = 90 if i % 2 == 0 else 40; a = i * math.pi / 8
            pts.append((r * math.cos(a), r * math.sin(a)))
        fs(cv, poly(pts), '#FFD23F', 6); cv.restore()
        draw_text(cv, "BONK!", 690, 1210, 90, '#ffffff', outline=OUT, ow=10, a=int(255 * (1 - k)))
    # people turning to look (after it lights)
    if t >= 3.2:
        rnd = random.Random(3)
        for i in range(5):
            x = 830 + i * 70 - (i % 2) * 20; kk = eo_back(prog(t, 3.2 + i * 0.12, 3.5 + i * 0.12))
            side_person(cv, x, 1330 + (i % 2) * 40, 0.6 * kk, rnd.choice(F.PALETTE), rnd.choice(F.HAIRS), rnd.choice(F.SKINS))
    cv.restore()

# ------------------------------------------------------------------ body
def body_walkin(cv, t):          # 6.0 - 12.8: door bell, customer walks in, sits, reads, laughs
    z = lerp(1.0, 1.06, prog(t, 6.0, 12.8))
    cv.save(); cv.translate(540, 1150); cv.scale(z, z); cv.translate(-540, -1150)
    interior_bg(cv, t)
    # customer: walks from the right to the stool at x=400, then sits (drops 120 px)
    wk = eio(prog(t, 6.4, 8.6))
    x = lerp(1250, 480, wk); feet = 1390 + (-abs(math.sin(t * 9)) * 14 if 6.4 < t < 8.6 else 0)
    if t >= 8.6: feet = 1390 + 70 * eo_cubic(prog(t, 8.6, 9.0))
    st = dict(larm=8, rarm=-8, look=(-0.8, 0), brow=0.2, mouth='smile', blink=0, eye_r=1.0, pupil=1.0, sweat=0, tilt=0)
    if t >= 9.0: st.update(look=(0.9, -0.6), rarm=-60)            # reading the menu
    if t >= 11.6:
        st.update(mouth='grin', brow=-0.2, eye_r=0.6, look=(0, 0), tilt=math.sin(t * 22) * 5)
    cv.save(); cv.translate(x, feet); cv.scale(0.66, 0.66); character(cv, t, st, CUSTOMER); cv.restore()
    # you, left, behind the counter
    yst = dict(larm=8, rarm=-70 if 7.0 < t < 8.6 else -8, look=(0.8, 0.1), brow=0.3, mouth='grin' if t >= 7.0 else 'smile', blink=0, eye_r=1.0, pupil=1.0, sweat=0, tilt=0)
    if t >= 11.6: yst.update(mouth='flat', brow=0.8, look=(0.9, 0.2), sweat=prog(t, 11.8, 12.6))
    cv.save(); cv.translate(150, 1420); cv.scale(0.6, 0.6); character(cv, t, yst, dict(apron='#ffffff')); cv.restore()
    counter(cv, t)
    # door bell ding
    if 6.0 <= t < 6.8:
        a = math.sin((t - 6.0) * 40) * 20 * (1 - prog(t, 6.0, 6.8))
        cv.save(); cv.translate(980, 960); cv.rotate(a); fs(cv, oval(0, 15, 30, 24), '#f2c14e', 5); cv.restore()
        draw_text(cv, "DING!", 900, 920, 70, '#ffffff', outline=OUT, ow=9)
    if t >= 11.6:
        for i, (dx, dy) in enumerate(((-120, -40), (110, -90), (0, -150))):
            kk = eo_back(prog(t, 11.6 + i * 0.15, 11.9 + i * 0.15))
            cv.save(); cv.translate(x + dx, 700 + dy); cv.rotate(-8 + i * 8); cv.scale(kk, kk)
            draw_text(cv, "HA!", 0, 0, 80, '#FFD23F', outline=OUT, ow=10); cv.restore()
    cv.restore()

def body_menu(cv, t):            # 12.8 - 17.2: close-up menu, 99c slams
    dark_bg(cv, '#3a2f2b', '#1f1916')
    k = eo_back(prog(t, 12.8, 13.2), 1.6)
    hl = prog(t, 15.6, 15.9)
    s = lerp(1.4, 1.75, prog(t, 12.8, 17.2)) * k
    menu_board(cv, 540, 1000, s, highlight=hl)
    if t >= 14.4:   # 1984 stamp
        kk = eo_back(prog(t, 14.4, 14.65), 2.2)
        cv.save(); cv.translate(800, 600); cv.rotate(10); cv.scale(lerp(2, 1, kk), lerp(2, 1, kk))
        fs(cv, rr(-150, -64, 150, 64, 14), '#f6e7c8', 8, '#7a4b1e'); draw_text(cv, "1984", 0, 40, 100, '#7a4b1e'); cv.restore()

def body_lose(cv, t):            # 17.2 - 21.6: crowd + plates, register bleeds
    z = lerp(1.0, 1.05, prog(t, 17.2, 21.6))
    cv.save(); cv.translate(540, 1150); cv.scale(z, z); cv.translate(-540, -1150)
    interior_bg(cv, t); counter(cv, t)
    rnd = random.Random(9)
    for i in range(7):   # more customers pile in at the counter
        kk = eo_back(prog(t, 17.3 + i * 0.18, 17.6 + i * 0.18))
        if kk <= 0: continue
        side_person(cv, 80 + i * 150, 1320, 0.9 * kk, rnd.choice(F.PALETTE), rnd.choice(F.HAIRS), rnd.choice(F.SKINS))
    counter(cv, t) if False else None
    fs(cv, rr(-100, 1180, W + 100, 1250, 10), '#d94b3d')   # counter top over their bodies
    for i in range(5):   # plates slide along the counter
        px = lerp(-200, 140 + i * 200, eo_cubic(prog(t, 18.0 + i * 0.25, 18.5 + i * 0.25)))
        fs(cv, oval(px, 1185, 80, 18), '#ffffff', 5); burger(cv, px, 1150, 0.42)
    cv.restore()
    if t >= 19.2:   # each plate loses money
        for i in range(5):
            f = prog(t, 19.2 + i * 0.25, 20.4 + i * 0.25)
            if 0 < f < 1:
                draw_text(cv, "-$3", 140 + i * 200, lerp(1100, 980, eo_cubic(f)), 72, '#ff5a5a', outline=OUT, ow=9, a=int(255 * (1 - f * f)))
        kk = eo_back(prog(t, 19.4, 19.7), 2.2)
        cv.save(); cv.translate(540, 900); cv.rotate(-8); cv.scale(lerp(2, 1, kk), lerp(2, 1, kk))
        fs(cv, rr(-330, -80, 330, 80, 16), '#ffffff', 10, '#d62828'); draw_text(cv, "LOSING MONEY", 0, 34, 100, '#d62828'); cv.restore()

def body_raise(cv, t):           # 21.6 - 24.6: price flips to $9, customer frowns, edges toward door
    z = lerp(1.0, 1.12, eio(prog(t, 21.6, 24.6)))
    cv.save(); cv.translate(540, 1150); cv.scale(z, z); cv.translate(-540, -1150)
    interior_bg(cv, t, price=prog(t, 21.7, 22.1))
    lean = 0
    st = dict(larm=8, rarm=-8, look=(0.9, -0.5), brow=-0.6, mouth='flat', blink=0, eye_r=1.0, pupil=1.0, sweat=0, tilt=0)
    if t >= 22.3: st.update(eye_r=1.15, pupil=0.6, mouth='o', brow=0.9)
    if t >= 23.2: st.update(look=(1.0, 0.1), mouth='flat', brow=-0.5); lean = 12 * eo_cubic(prog(t, 23.2, 23.8))
    x = lerp(480, 580, eo_cubic(prog(t, 23.2, 24.4)))
    cv.save(); cv.translate(x, 1460); cv.rotate(lean); cv.scale(0.66, 0.66); character(cv, t, st, CUSTOMER); cv.restore()
    counter(cv, t)
    if t >= 23.2:   # arrow to the door
        a = int(255 * prog(t, 23.3, 23.6))
        draw_text(cv, "EXIT ->", 900, 1140, 70, '#ffffff', outline=OUT, ow=9, a=a)
    cv.restore()

def art_keep(cv):
    menu_board(cv, 0, -80, 0.62)
def art_raise(cv):
    fs(cv, rr(-150, -200, 150, 40, 20), '#FFD23F', 7)
    draw_text(cv, "$9", 0, -20, 190, '#d62828', outline='#ffffff', ow=8)
    sparkle(cv, -150, -210, 24); sparkle(cv, 150, 30, 18)

def body_choice(cv, t):          # 24.6 - 31.0
    dark_bg(cv)
    hl1 = 1.0 if 24.6 <= t < 26.8 or t >= 29.2 else 0.0
    hl2 = 1.0 if 26.8 <= t < 29.2 or t >= 29.2 else 0.0
    for cx, tin in ((290, 24.6), (790, 26.8)):
        if t < tin:
            cv.drawPath(rr(cx - 235, 980 - 330, cx + 235, 980 + 330, 34), stroke('#ffffff', 6, 90))
            draw_text(cv, "?", cx, 1050, 220, '#ffffff', a=90)
    choice_card(cv, t, 290, 980, '1', ("KEEP GRANDMA'S", "PRICES"), art_keep, 24.6, hl1)
    choice_card(cv, t, 790, 980, '2', ("CHARGE WHAT", "IT'S WORTH"), art_raise, 26.8, hl2)
    if t >= 26.8:
        k = eo_back(prog(t, 26.8, 27.1)); cv.save(); cv.translate(540, 1000); cv.scale(k, k)
        fs(cv, circ(0, 0, 70), '#FFD23F', 8); draw_text(cv, "OR", 0, 32, 84, '#1b1b1f'); cv.restore()

def body_phone(cv, t):           # 31.0 - 40.0
    interior_bg(cv, t); counter(cv, t)
    cv.drawRect(skia.Rect.MakeWH(W, H), fill('#0b0d18', 170))
    k = eo_cubic(prog(t, 31.0, 31.5)); y0 = lerp(H + 100, 560, k)
    bx = math.sin(t * 120) * 12 if 31.6 <= t < 32.4 else 0
    cv.save(); cv.translate(540 + bx, y0)
    fs(cv, rr(-300, 0, 300, 1000, 70), '#1b1b1f', 8)
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 30), skia.Point(0, 976)], [col('#5b6ee1'), col('#c86dd7')]))
    cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-276, 24, 276, 976), 52, 52), p)
    cv.drawPath(rr(-70, 40, 70, 78, 19), fill('#1b1b1f'))
    draw_text(cv, "7:12", 0, 260, 150, '#ffffff', a=220)
    draw_text(cv, "FRIDAY", 0, 320, 44, '#ffffff', a=200)
    if t >= 32.4:
        kn = eo_back(prog(t, 32.4, 32.7)); cv.save(); cv.translate(0, 470); cv.scale(kn, kn)
        h2 = 120 if t < 34.2 else 290
        fs(cv, rr(-255, -70, 255, h2, 34), '#ffffff', 6)
        fs(cv, circ(-195, -10, 38), '#d62828', 5); draw_text(cv, "L", -195, 12, 56, '#ffffff')
        cv.drawString("LANDLORD", -140, 6, skia.Font(ANTON, 48), fill('#1b1b1f'))
        cv.drawString("now", 160, 2, skia.Font(ANTON, 32), fill('#8a8f99'))
        if t < 34.2:
            for i in range(3):
                a = 0.5 + 0.5 * math.sin(t * 10 - i); cv.drawPath(circ(-130 + i * 34, 70, 11), fill('#8a8f99', int(120 + 120 * a)))
        else:
            cv.drawString("Change of plans.", -230, 85, skia.Font(ANTON, 52), fill('#2b2d42'))
            cv.drawString("Rent is due in", -230, 165, skia.Font(ANTON, 52), fill('#2b2d42'))
            if t >= 36.2:
                kf = eo_back(prog(t, 36.2, 36.45), 2.5); cv.save(); cv.translate(-230, 260); cv.scale(kf, kf)
                cv.drawString(f"{CFG['days_to']} DAYS.", 0, 0, skia.Font(ANTON, 90), fill('#d62828')); cv.restore()
        cv.restore()
    cv.restore()

def end_card(cv, t, t0=38.0):
    k = eo_back(prog(t, t0, t0 + 0.35))
    cv.drawRect(skia.Rect.MakeWH(W, H), fill('#0b0d18', 120))
    cv.save(); cv.translate(540, 1090); cv.scale(k, k); cv.rotate(-3)
    fs(cv, rr(-380, -150, 380, 150, 40), '#FFD23F', 10)
    draw_text(cv, "1 OR 2?", 0, 0, 150, '#1b1b1f'); draw_text(cv, "DAY 3 TOMORROW", 0, 110, 72, '#d62828')
    cv.restore()

# ------------------------------------------------------------------ frame
CUTS = (OPEN_END, 12.8, 17.2, 21.6, 24.6, 31.0)
def frame(cv, t, opener):
    cv.clear(col('#000000'))
    show_hud = True
    if t < OPEN_END: (opener_burger if opener == 'burger' else opener_sign)(cv, t)
    elif t < 12.8: body_walkin(cv, t)
    elif t < 17.2: body_menu(cv, t); show_hud = False
    elif t < 21.6: body_lose(cv, t)
    elif t < 24.6: body_raise(cv, t)
    elif t < 31.0: body_choice(cv, t); show_hud = False
    else: body_phone(cv, t)
    if show_hud:
        register_hud(cv, t, CFG['register'])
        rent_sign(cv, t, 36.2 if t >= 31.0 else None)
        if OPEN_END <= t < 12.8: customers_pill(cv, t, CFG['customers'], OPEN_END, pop_at=7.0)
    if t < OPEN_END:
        if opener == 'burger': vote_banner(cv, t, 2.3, 'burger', 520)
        else: vote_banner(cv, t, 1.5, 'sign', 860)
    if t >= 38.0: end_card(cv, t)
    else: captions(cv, t, opener)
    for c in CUTS:
        if c <= t < c + 0.12: cv.drawRect(skia.Rect.MakeWH(W, H), fill('#ffffff', int(190 * (1 - (t - c) / 0.12))))
    if 36.2 <= t < 36.35: cv.drawRect(skia.Rect.MakeWH(W, H), fill('#ff2a2a', int(110 * (1 - (t - 36.2) / 0.15))))

def render_png(t, path, opener):
    surf = skia.Surface(W, H); cv = surf.getCanvas(); frame(cv, t, opener)
    surf.makeImageSnapshot().save(path, skia.kPNG)

def render_range(f0, f1, out, opener):
    tmp = out.replace('.mp4', '.tmp.mp4')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = skia.Surface(W, H); cv = surf.getCanvas()
    for f in range(f0, f1):
        frame(cv, f / FPS, opener)
        pr.stdin.write(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    pr.stdin.close()
    if pr.wait() == 0: os.replace(tmp, out)
    else: sys.exit('ffmpeg failed')

# ------------------------------------------------------------------ retime to the VO
# anchors json (write it from the VO's word times): {"opener": "burger", "dur": 41.3,
#   "old": [0, 1.3, ...], "new": [0, 1.1, ...],             # nominal beat times -> VO times (same length, increasing)
#   "caps": [[t0, t1, [["WORD", 0|1], ...]], ...],           # captions in VO time, from the real words
#   "cfg": {"register": 194, ...}}                            # optional CFG overrides (REAL numbers only)
def load_anchors(path):
    A = json.load(open(path))
    import numpy as np
    for k, v in (A.get('cfg') or {}).items(): CFG[k] = v
    to_old = lambda T: float(np.interp(T, A['new'], A['old']))
    caps = [(c[0], c[1], [tuple(w) for w in c[2]]) for c in A['caps']]
    return A, to_old, caps

def frame_vo(cv, T, A, to_old, caps):
    global captions
    keep = captions
    captions = lambda cv, t, o: None
    try: frame(cv, to_old(T), A['opener'])
    finally: captions = keep
    if to_old(T) < 38.0:
        F.CAPS = caps; F.captions(cv, T)

def render_vo(anchors, out):
    A, to_old, caps = load_anchors(anchors)
    tmp = out.replace('.mp4', '.tmp.mp4')
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    surf = skia.Surface(W, H); cv = surf.getCanvas()
    for f in range(int(A['dur'] * FPS)):
        frame_vo(cv, f / FPS, A, to_old, caps)
        pr.stdin.write(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    pr.stdin.close()
    if pr.wait() == 0: os.replace(tmp, out)
    else: sys.exit('ffmpeg failed')

if __name__ == '__main__':
    mode, opener = sys.argv[1], sys.argv[2]
    if mode == 'vo':            # python3 day2.py vo anchors.json visuals.mp4
        render_vo(opener, sys.argv[3]); sys.exit(0)
    if mode == 'vostills':      # python3 day2.py vostills anchors.json 0.5 3 ...
        A, to_old, caps = load_anchors(opener)
        for T in map(float, sys.argv[3:]):
            surf = skia.Surface(W, H); frame_vo(surf.getCanvas(), T, A, to_old, caps)
            surf.makeImageSnapshot().save(f'/tmp/diner2/vo_{T:05.2f}.png', skia.kPNG)
        sys.exit(0)
    os.makedirs('/tmp/diner2', exist_ok=True)
    if mode == 'stills':
        for t in map(float, sys.argv[3:]): render_png(t, f'/tmp/diner2/{opener}_{t:05.2f}.png', opener)
    elif mode == 'sheet':
        ts = [float(x) for x in sys.argv[4:]] or [0.1, 1.0, 2.2, 3.5, 5.2, 6.5, 8.0, 11.0, 12.2, 14.8, 16.0, 18.5, 20.0, 22.6, 23.8, 25.5, 28.0, 30.0, 33.0, 36.6, 38.6]
        paths = []
        for t in ts:
            p = f'/tmp/diner2/{opener}_{t:05.2f}.png'; render_png(t, p, opener); paths.append(p)
        args = ['ffmpeg', '-v', 'error', '-y']
        for p in paths: args += ['-i', p]
        n = len(paths); cols = 7; rows = (n + cols - 1) // cols
        fl = ''.join(f'[{i}:v]scale=270:480[s{i}];' for i in range(n))
        fl += ''.join(f'[s{i}]' for i in range(n)) + f'xstack=inputs={n}:layout=' + '|'.join(f'{(i % cols) * 270}_{(i // cols) * 480}' for i in range(n)) + '[o]'
        subprocess.run(args + ['-filter_complex', fl, '-map', '[o]', sys.argv[3]], check=True)
    else:
        render_range(int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], opener)
