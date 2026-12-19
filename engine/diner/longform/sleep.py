"""Every Weird Thing Your Body Does While You Sleep - 16:9 long-form, diner cartoon style."""
import sys, os, math, random
sys.path.insert(0, '/home/claude/lf')
from frame import *
HERE = os.path.dirname(os.path.abspath(__file__))
ME = dict(jacket='#4361ee', cuff='#3a0ca3', hair='curly', hair_c='#2b1d14', shirt='#f1faee', pants='#3a0ca3')
NIGHT1, NIGHT2 = '#14213d', '#0b132b'

def sky_at(hour):
    # 23..31 (7am). returns gradient colours for the window
    if hour < 29: return '#0b132b', '#1c2541'
    if hour < 30: return '#3a506b', '#f4a261'
    return '#90e0ef', '#ffd6a5'

def room(cv, T, hour=23.0, dark=1.0):
    bg(cv, '#2b2d42' if hour < 30 else '#5c677d', '#1a1b29' if hour < 30 else '#33415c')
    a, b_ = sky_at(hour)
    fs(cv, rr(1320, 130, 1720, 470, 16), a, 10)
    p = skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 140), (0, 460)], [col(a), col(b_)])); cv.drawRect(skia.Rect.MakeLTRB(1330, 140, 1710, 460), p)
    if hour < 29.5: cv.drawPath(circ(1610, 230, 44), fill('#fff3b0')); cv.drawPath(circ(1630, 220, 40), fill(a))
    else: cv.drawPath(circ(1520, 430, 60), fill('#ffb703'))
    cv.drawLine(1520, 130, 1520, 470, stroke(OUT, 10)); cv.drawLine(1320, 300, 1720, 300, stroke(OUT, 10))
    fs(cv, rr(-40, 880, W + 40, 1200, 0), '#3d405b', 0)

def bed(cv, T, x=760, y=830, sleeper=True, pose=None, breathe=True, blanket='#ef476f', eyes='closed', lie_style=None):
    fs(cv, rr(x - 560, y - 40, x + 560, y + 90, 24), '#8d6e63', 9)           # frame
    fs(cv, rr(x - 600, y - 300, x - 520, y + 150, 20), '#6d4c41', 9)          # headboard
    fs(cv, rr(x + 520, y - 160, x + 590, y + 150, 20), '#6d4c41', 9)
    fs(cv, rr(x - 510, y - 140, x - 300, y - 40, 40), '#f8f9fa', 8)           # pillow
    if sleeper:
        st = dict(blink=1 if eyes == 'closed' else 0, mouth='flat', larm=10, rarm=-10, look=(0, 0), brow=0)
        st.update(pose or {})
        cv.save(); cv.translate(x + 150, y - 100); cv.rotate(-90); cv.scale(.55, .55); character(cv, T, st, lie_style or ME); cv.restore()
    k = 1 + (.03 * math.sin(T * 1.6) if breathe else 0)
    cv.save(); cv.translate(x + 60, y - 40); cv.scale(1, k); fs(cv, rr(-300, -150, 480, 20, 40), blanket, 9); cv.restore()

def head_up(cv, T, x, y, s, st=None, style=None):
    """just the character's head (for sleeping faces), drawn via character clipped."""
    cv.save(); cv.clipRect(skia.Rect.MakeLTRB(x - 220 * s, y - 1050 * s, x + 220 * s, y - 640 * s)); person(cv, T, x, y, s, None, style or ME, st); cv.restore()

def wallclock(cv, T, hh, mm, u=0.0):
    clock(cv, T, 300, 260, 110, hh, mm + u * 2)

def hud_time(cv, T, TS, label):
    k = pop(T, TS + .1)
    if k > 0:
        cv.save(); cv.translate(300, 470); cv.scale(k, k); draw_text(cv, label, 0, 0, 70, GOLD, outline=OUT, ow=11); cv.restore()

def brain(cv, T, x, y, s, c='#ffafcc', wash=0.0):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    for dx, dy, r in ((-90, -30, 110), (0, -80, 120), (95, -30, 110), (-50, 50, 100), (60, 50, 100)): fs(cv, circ(dx, dy, r), c, 9)
    for dx, dy, r in ((-90, -30, 110), (0, -80, 120), (95, -30, 110), (-50, 50, 100), (60, 50, 100)): cv.drawPath(circ(dx, dy, r - 9), fill(c))
    for k in range(4):
        p = skia.Path(); p.moveTo(-150 + k * 90, -60); p.quadTo(-120 + k * 90, 0, -150 + k * 90, 60); cv.drawPath(p, stroke('#c9184a', 8))
    if wash > 0:
        for k in range(14):
            yy = -150 + ((T * 160 + k * 37) % 320); xx = -170 + (k * 53) % 340
            cv.drawPath(circ(xx, yy, 14), fill('#4cc9f0', int(220 * wash)))
    cv.restore()

def coffee(cv, x, y, s):
    cv.save(); cv.translate(x, y); cv.scale(s, s); fs(cv, rr(-90, -120, 90, 60, 20), '#ffffff'); fs(cv, rr(-80, -110, 80, -70, 10), '#6f4518', 0)
    cv.drawPath(circ(110, -30, 40), stroke(OUT, 18)); cv.drawPath(circ(110, -30, 40), stroke('#ffffff', 8)); cv.restore()

def thermo(cv, x, y, s, level):
    cv.save(); cv.translate(x, y); cv.scale(s, s); fs(cv, rr(-40, -320, 40, 40, 40), '#ffffff'); fs(cv, circ(0, 60, 75), RED)
    cv.drawPath(rr(-18, -300 + 300 * (1 - level), 18, 40, 18), fill(RED)); cv.restore()

def drop_icon(cv, x, y, s, c='#4cc9f0'):
    p = skia.Path(); p.moveTo(x, y - 60 * s); p.quadTo(x + 50 * s, y, x, y + 30 * s); p.quadTo(x - 50 * s, y, x, y - 60 * s); p.close(); fs(cv, p, c, 6)

def blocks(cv, T, x, y, n, c='#adb5bd', t0=None):
    for i in range(n):
        r, q = divmod(i, 5); bx = x + q * 74 - 148 + (r % 2) * 37; by = y - r * 64
        fs(cv, rr(bx - 34, by - 30, bx + 34, by + 30, 8), c, 6)

def hypnogram(cv, T, u, d, x0=200, y0=300, w=1520, h=420, prog_=1.0, mark=None):
    fs(cv, rr(x0 - 30, y0 - 60, x0 + w + 30, y0 + h + 90, 24), '#1b1b1f', 8)
    labels = ['AWAKE', 'REM', 'LIGHT', 'DEEP']
    for i, lb in enumerate(labels):
        yy = y0 + i * h / 3; cv.drawLine(x0 + 130, yy, x0 + w, yy, stroke('#ffffff', 2, 60)); draw_text(cv, lb, x0 + 60, yy + 14, 32, ['#ffffff', '#c77dff', '#4cc9f0', '#3a86ff'][i])
    pts = [0, 2, 3, 3, 2, 1, 2, 3, 2, 1, 1, 2, 3, 2, 1, 1, 1, 2, 1, 1, 1, 0]
    p = skia.Path(); n = len(pts) - 1; cut = n * prog_
    for k in range(int(cut) + 1):
        xx = x0 + 130 + (w - 130) * k / n; yy = y0 + pts[k] * h / 3
        if k == 0: p.moveTo(xx, yy)
        else: p.lineTo(xx, y0 + pts[k - 1] * h / 3); p.lineTo(xx, yy)
    cv.drawPath(p, stroke(GOLD, 10))
    for k, t in enumerate(['11PM', '1AM', '3AM', '5AM', '7AM']): draw_text(cv, t, x0 + 130 + (w - 130) * k / 4, y0 + h + 60, 34, '#adb5bd')

# ------------------------------------------------------------ scenes (cv, T, u, d, TS, b, **a)
def sc_hook(cv, T, u, d, TS, b):
    room(cv, T, 26); bed(cv, T)
    items = [('PARALYZED ON PURPOSE', '#c77dff'), ('YOUR BRAIN WASHES ITSELF', BLUE), ('FALLING OFF A CLIFF', RED)]
    for i, (t, c) in enumerate(items):
        t0 = TS + (.5 + i * 1.6 if i < 2 else (b[1] if len(b) > 1 else 3.6))
        card(cv, T, t0, t, 960, 170 + i * 150, c, '#ffffff' if i != 1 else '#1b1b1f', size=66, rot=(-2, 2, -1)[i])
    if len(b) > 2: stamp(cv, T, TS + b[2] + .2, "YOU WON'T REMEMBER", 1350, 640, '#ffffff', 64)

def sc_night(cv, T, u, d, TS, b):
    room(cv, T, 23 + clamp(u / max(d, 1)) * 8); bed(cv, T)
    clock(cv, T, 300, 260, 110, 23 + int(u * 1.2) % 9, (u * 60) % 60)
    bigtext(cv, T, TS + .3, 'ONE NIGHT. IN ORDER.', 960, 170, 96, GOLD)
    if len(b) > 1: stamp(cv, T, TS + b[1] + .4, 'LAST ONE = STRANGEST', 1300, 560, RED, 70)

def sc_bed(cv, T, u, d, TS, b, hh=23, mm=0, label='11:00 PM', title=None, sub=None, phone=False):
    room(cv, T, hh + mm / 60); bed(cv, T, eyes='open' if phone else 'closed'); wallclock(cv, T, hh, mm, u); hud_time(cv, T, TS, label)
    if phone:
        k = 1 - clamp((u - d * .5) / .4)
        if k > 0: fs(cv, rr(300, 640, 370, 760, 12), '#1b1b1f', 6); cv.drawPath(rr(308, 650, 362, 745, 6), fill('#90e0ef', int(255 * k)))
    if title: bigtext(cv, T, TS + .4, title, 1100, 160, 84, '#ffffff')
    if sub and len(b) > 1: card(cv, T, TS + b[-1] + .2, sub, 1100, 300, GOLD, size=64)

def sc_temp(cv, T, u, d, TS, b, mode='cool'):
    room(cv, T, 23.2); bed(cv, T)
    if mode == 'cool':
        lvl = lerp(.85, .45, eio(clamp(u / max(d, 1)))); thermo(cv, 1700, 760, 1.0, lvl)
        bigtext(cv, T, TS + .3, 'YOUR TEMPERATURE DROPS', 960, 150, 84, BLUE)
        for k in range(8): sparkle(cv, 300 + k * 160, 500 + 30 * math.sin(T * 2 + k), 10, '#caf0f8')
    elif mode == 'leg':
        thermo(cv, 1700, 760, 1.0, .45); card(cv, T, TS + .3, 'COLD ROOM = FASTER SLEEP', 960, 150, BLUE, '#ffffff', size=68)
        if len(b) > 1 or u > 1: fs(cv, rr(1150, 760, 1420, 820, 30), F.SKIN, 8); bigtext(cv, T, TS + d * .55, 'THE LEG OUT TRICK', 1300, 620, 64, GOLD)
    elif mode == 'heat':
        for k in range(10):
            ph = (T * .8 + k / 10) % 1
            for x0 in (1180, 330):
                cv.drawPath(circ(x0 + 40 * math.sin(k + T), 760 - ph * 380, 14 + 10 * ph), fill('#ff6b35', int(220 * (1 - ph))))
        bigtext(cv, T, TS + .3, 'HEAT LEAVES THROUGH HANDS + FEET', 960, 150, 70, '#ff6b35')
        if len(b) > 1: card(cv, T, TS + b[1] + .2, 'WARM FEET?', 1300, 330, GOLD, size=70)

def sc_melatonin(cv, T, u, d, TS, b):
    bg(cv, '#3a0ca3', '#10002b'); stars(cv, T, 60, 4)
    head_up(cv, T, 960, 1600, 1.3, dict(mouth='smile', eye_r=.6))
    k = pop(T, TS + 1.0)
    if k > 0:
        cv.save(); cv.translate(960, 420); cv.scale(k, k); cv.rotate(3 * math.sin(T * 2))
        cv.drawLine(-120, -150, 0, -240, stroke(OUT, 8)); cv.drawLine(120, -150, 0, -240, stroke(OUT, 8))
        fs(cv, rr(-330, -150, 330, 110, 26), '#ffd166', 10); draw_text(cv, "IT'S NIGHT.", 0, -50, 70, '#1b1b1f'); draw_text(cv, 'START CLOSING UP', 0, 50, 56, '#1b1b1f'); cv.restore()
    card(cv, T, TS + .2, 'MELATONIN', 960, 110, '#c77dff', '#ffffff', size=86)

def sc_adeno(cv, T, u, d, TS, b, mode='pile'):
    studio_bg(cv, T)
    if mode == 'pile':
        brain(cv, T, 960, 470, 1.2)
        n = int(clamp(u / max(d, 1)) * 18) + 2
        cv.save(); cv.translate(0, 0); blocks(cv, T, 960, 820, n); cv.restore()
        card(cv, T, TS + .3, 'ADENOSINE PILES UP', 960, 120, '#adb5bd', size=76)
        if len(b) > 2: stamp(cv, T, TS + b[2] + .2, 'SLEEPY = THE PILE', 1450, 380, RED, 70)
    else:
        blocks(cv, T, 760, 820, 18)
        cof = clamp((u - .3) / 1.0); coffee(cv, 1400, 760, 1.4)
        if cof > 0:
            fs(cv, rr(500, 450, 1020, 870, 30), '#6f4518', 8) if u < (b[2] if len(b) > 2 else 99) else None
            draw_text(cv, 'HIDDEN', 760, 680, 90, '#ffffff', outline=OUT, ow=12) if u < (b[2] if len(b) > 2 else 99) else None
        card(cv, T, TS + .2, "COFFEE DOESN'T REMOVE IT", 960, 120, '#6f4518', '#ffffff', size=70)
        if len(b) > 1 and u > b[-1]: stamp(cv, T, TS + b[-1] + .2, 'CRASH', 760, 400, RED, 140)

def sc_drift(cv, T, u, d, TS, b):
    bg(cv, '#3a0ca3', '#7209b7'); stars(cv, T, 40, 1)
    for k in range(7):
        a = T * .4 + k; x = 960 + math.cos(a) * 600; y = 520 + math.sin(a * 1.3) * 300
        [lambda: coffee(cv, x, y, .5), lambda: icon_heart(cv, x, y, .4, '#ff70a6'), lambda: clock(cv, T, x, y, 50, 3, 20), lambda: drop_icon(cv, x, y, .9), lambda: sparkle(cv, x, y, 30), lambda: icon_eye(cv, x, y, .3), lambda: thermo(cv, x, y, .25, .5)][k]()
    head_up(cv, T, 960, 1550, 1.2, dict(blink=.8, mouth='flat'))
    card(cv, T, TS + .2, '11:20 PM', 960, 110, GOLD, size=80)

def sc_fall(cv, T, u, d, TS, b):
    bg(cv, '#90e0ef', '#caf0f8'); fs(cv, poly([(-50, 400), (520, 400), (560, 1200), (-50, 1200)]), '#7f5539', 9)
    hit = b[1] if len(b) > 1 else d * .7
    k = clamp(u / max(hit, .5))
    if u < hit:
        cv.save(); cv.translate(lerp(560, 1200, k), lerp(380, 1250, k * k)); cv.rotate(k * 120); person(cv, T, 0, 0, .45, None, ME, dict(mouth='o', eye_r=1.3, larm=150, rarm=-150)); cv.restore()
        bigtext(cv, T, TS + .2, 'YOU FALL', 1300, 200, 120, RED)
    else:
        room(cv, T, 23.4); bed(cv, T, eyes='open', breathe=False)
        j = 40 * math.exp(-(u - hit) * 6) * math.sin((u - hit) * 50); cv.translate(0, j)
        flash(cv, T, TS + hit, .3); stamp(cv, T, TS + hit + .1, 'JOLT!', 960, 300, RED, 140)

def sc_hypnic(cv, T, u, d, TS, b):
    studio_bg(cv, T); bigtext(cv, T, TS + .2, 'THE HYPNIC JERK', 960, 140, 100, GOLD)
    for i in range(10):
        r, q = divmod(i, 5); on = i < 7
        k = pop(T, TS + .8 + i * .12)
        if k > 0: person(cv, T, 340 + q * 200, 560 + r * 330, .25 * k, None, dict(jacket=GOLD if on else '#6c757d', hair='curly', hair_c='#2b1d14'), dict(mouth='o' if on else 'smile'))
    draw_text(cv, '7 IN 10 PEOPLE', 1600, 520, 64, GOLD, outline=OUT, ow=10)
    if len(b) > 1: draw_text(cv, '1 IN 10: DAILY', 1600, 700, 56, '#ffffff', outline=OUT, ow=10)

def sc_why(cv, T, u, d, TS, b, mode='idea'):
    studio_bg(cv, T)
    if mode == 'idea':
        bigtext(cv, T, TS + .3, 'NOBODY KNOWS EXACTLY WHY', 960, 300, 80, '#ffffff')
        if len(b) > 1: card(cv, T, TS + b[1] + .2, 'THE LEADING IDEA', 960, 560, GOLD, size=86)
    elif mode == 'misread':
        head_up(cv, T, 520, 1500, 1.1, dict(blink=.7)); brain(cv, T, 1300, 420, .9)
        thought(cv, T, 1300, 760, 120, TS + .6); draw_text(cv, 'LIMP = FALLING?!', 1300, 785, 54, RED)
        if len(b) > 1:
            k = pop(T, TS + b[1]);
            if k > 0:
                for i in range(6): cv.drawLine(1300, 420, 1300 + math.cos(i) * 400 * k, 420 + math.sin(i) * 300 * k, stroke(GOLD, 12))
                stamp(cv, T, TS + b[1] + .2, 'CATCH YOURSELF!', 960, 160, RED, 90)
    elif mode == 'tree':
        bg(cv, '#80ed99', '#38a3a5'); fs(cv, rr(860, 300, 1060, 1100, 30), '#7f5539', 9)
        for x, y, r in ((960, 220, 260), (700, 380, 200), (1220, 380, 200)): fs(cv, circ(x, y, r), '#2d6a4f', 9)
        fs(cv, rr(1000, 520, 1500, 560, 20), '#7f5539', 8)
        slip = .5 + .5 * math.sin(T * 3) if len(b) > 1 and u > b[1] else 0
        person(cv, T, 1250, 520 + slip * 30, .28, None, dict(jacket='#9c6644', hair='fringe', hair_c='#6f4518'), dict(mouth='o' if slip > .5 else 'smile', blink=0 if slip > .5 else 1))
        card(cv, T, TS + .2, 'OUR ANCESTORS', 960, 100, GOLD, size=80)
        if len(b) > 1: bigtext(cv, T, TS + b[1] + .3, 'GRAB ON!', 1500, 820, 100, RED)
    elif mode == 'notree':
        room(cv, T, 23.4); bed(cv, T)
        cv.saveLayerAlpha(None, 110); fs(cv, rr(860, 100, 1060, 900, 30), '#7f5539', 9); fs(cv, circ(960, 160, 230), '#2d6a4f', 9); cv.restore()
        stamp(cv, T, TS + d * .5, "A TREE THAT ISN'T THERE", 1150, 380, GOLD, 70)
    elif mode == 'worse':
        for i, (t, c) in enumerate((('TIRED', '#6c757d'), ('STRESSED', RED), ('LATE CAFFEINE', '#6f4518'))): card(cv, T, TS + .4 + i * .6, t, 520 + i * 440, 420, c, '#ffffff', size=70, rot=(-3, 2, -2)[i])
        bigtext(cv, T, TS + d * .55, '= MORE JERKS', 960, 700, 100, GOLD)

def sc_stages(cv, T, u, d, TS, b, prog_=.3, title=None, mark=None):
    studio_bg(cv, T); p = lerp(prog_ - .15, prog_, eio(clamp(u / 1.5))) if prog_ < 1 else min(1, .3 + u / max(d, 1) * .7)
    hypnogram(cv, T, u, d, prog_=max(.02, p))
    if title: card(cv, T, TS + .2, title, 960, 130, GOLD, size=76)

def sc_deep(cv, T, u, d, TS, b, mode='deep'):
    if mode == 'deep':
        bg(cv, '#03045e', '#000814')
        for k in range(4):
            r = ((u * 120 + k * 200) % 800); cv.drawPath(circ(960, 540, r), stroke('#3a86ff', 10, int(200 * (1 - r / 800))))
        head_up(cv, T, 960, 1500, 1.1, dict(blink=1, mouth='flat')); zzz(cv, T, 1150, 400, 1.3)
        bigtext(cv, T, TS + .3, 'DEEP SLEEP', 960, 160, 120, '#4cc9f0')
    elif mode == 'wake':
        room(cv, T, 23.7); bed(cv, T)
        person(cv, T, 1500, 940, .5, None, dict(jacket='#e76f51', hair='bun', hair_c='#6b3e26'), dict(larm=60, rarm=-120, mouth='o'))
        bigtext(cv, T, TS + .3, 'HARD TO WAKE', 960, 160, 96, '#ffffff')
        if len(b) > 1:
            k = pop(T, TS + b[1])
            if k > 0:
                fs(cv, rr(600, 300, 1100, 420, 20), '#1b1b1f', 8); cv.drawPath(rr(615, 315, 615 + 470 * clamp((u - b[1]) / 2), 405, 12), fill('#7ae582'))
                draw_text(cv, 'REBOOTING...', 850, 480, 60, '#7ae582', outline=OUT, ow=10)

def sc_senses(cv, T, u, d, TS, b, mode='sound'):
    room(cv, T, 23.8); bed(cv, T)
    if mode == 'sound':
        bigtext(cv, T, TS + .2, 'NOT ALL SENSES SWITCH OFF', 960, 150, 80, '#ffffff')
        if len(b) > 1:
            clock(cv, T, 1600, 720, 90, 7, 0)
            for k in range(3):
                r = 120 + ((u * 200 + k * 60) % 180); cv.drawPath(circ(1600, 720, r), stroke(GOLD, 8, int(255 * (1 - (r - 120) / 180))))
            stamp(cv, T, TS + b[1] + .2, 'SOUND WAKES YOU', 1200, 330, GOLD, 80)
    elif mode == 'smell':
        for k in range(10):
            ph = (T * .5 + k / 10) % 1; x = 1700 - ph * 1000; y = 600 + 60 * math.sin(T * 2 + k)
            cv.drawPath(circ(x, y, 30 + 20 * ph), fill('#adb5bd' if k % 2 else '#95d5b2', int(200 * (1 - ph))))
        card(cv, T, TS + .3, 'SMELL? ALMOST NOTHING', 960, 140, '#6c757d', '#ffffff', size=76)
        if len(b) > 1: card(cv, T, TS + b[1] + .2, 'PEPPERMINT + SMOKE SMELL', 960, 290, '#95d5b2', size=60)
        draw_text(cv, 'BROWN UNIVERSITY STUDY', 960, 380, 44, GOLD, outline=OUT, ow=8) if u > .8 else None
        zzz(cv, T, 520, 600)
    elif mode == 'tone':
        bed(cv, T, eyes='open', breathe=False)
        for k in range(3):
            r = 60 + ((u * 200 + k * 60) % 180); cv.drawPath(circ(1600, 600, r), stroke(GOLD, 8, int(255 * (1 - (r - 60) / 180))))
        stamp(cv, T, TS + .3, 'A TONE? AWAKE.', 960, 200, GOLD, 90)
    elif mode == 'alarm':
        fs(cv, rr(1550, 120, 1750, 180, 30), '#f8f9fa', 7); cv.drawPath(circ(1650, 150, 14), fill(RED if int(T * 4) % 2 else '#6c757d'))
        bigtext(cv, T, TS + .3, 'SMOKE ALARMS BEEP', 960, 160, 90, '#ffffff')
        if len(b) > 1: stamp(cv, T, TS + b[1] + .2, 'YOUR NOSE CLOCKS OUT', 960, 330, RED, 76)

def sc_work(cv, T, u, d, TS, b, mode='growth'):
    bg(cv, '#14213d', '#000814'); stars(cv, T, 30, 7)
    if mode == 'shift':
        room(cv, T, 24); bed(cv, T); wallclock(cv, T, 0, 0, u); hud_time(cv, T, TS, 'MIDNIGHT')
        bigtext(cv, T, TS + .4, 'THE NIGHT SHIFT', 1100, 170, 96, GOLD)
    elif mode == 'growth':
        person(cv, T, 960, 980, .62, None, ME, dict(mouth='smile', blink=1))
        for i in range(6):
            ph = (T * .7 + i / 6) % 1; sparkle(cv, 700 + i * 100, 900 - ph * 600, 18 * (1 - ph) + 6, '#7ae582')
        card(cv, T, TS + .2, '1. GROWTH HORMONE', 960, 110, '#7ae582', size=76)
        if len(b) > 1: card(cv, T, TS + b[1] + .2, 'REPAIRS THE DAY', 1500, 420, '#ffffff', size=60)
    elif mode == 'immune':
        for i in range(8):
            a = T * .8 + i * .785; x = 960 + math.cos(a) * 380; y = 540 + math.sin(a) * 260
            fs(cv, circ(x, y, 50), '#4cc9f0', 7); cv.drawPath(circ(x - 14, y - 10, 9), fill('#1b1b1f')); cv.drawPath(circ(x + 14, y - 10, 9), fill('#1b1b1f'))
        icon_heart(cv, 960, 540, .8)
        card(cv, T, TS + .2, '2. IMMUNE SYSTEM', 960, 110, '#4cc9f0', size=76)
        if len(b) > 1: bigtext(cv, T, TS + b[1] + .3, 'NO SLEEP = SICK MORE', 960, 880, 70, RED)

def sc_wash(cv, T, u, d, TS, b, mode='intro'):
    studio_bg(cv, T)
    if mode == 'intro':
        brain(cv, T, 960, 560, 1.4, wash=clamp((u - .8) / .6)); card(cv, T, TS + .2, '3. YOUR BRAIN WASHES ITSELF', 960, 120, BLUE, size=72)
    elif mode == 'waste':
        brain(cv, T, 960, 560, 1.3)
        for i in range(12): fs(cv, circ(760 + (i * 97) % 400, 420 + (i * 61) % 280, 18), '#6c757d', 5)
        card(cv, T, TS + .2, 'WASTE BUILDS UP', 960, 120, '#adb5bd', size=76)
        if len(b) > 1: stamp(cv, T, TS + b[1] + .2, "BODY'S CLEANERS DON'T REACH IT", 960, 900, RED, 56)
    elif mode == 'found':
        brain(cv, T, 960, 600, 1.2, wash=1)
        card(cv, T, TS + .2, '2012: UNIVERSITY OF ROCHESTER', 960, 110, GOLD, size=64)
        bigtext(cv, T, TS + d * .55, 'THE GLYMPHATIC SYSTEM', 960, 300, 80, '#4cc9f0')
    elif mode == 'mice':
        bg(cv, '#3a0ca3', '#10002b')
        cv.save(); cv.translate(700, 760)
        fs(cv, oval(0, 0, 220, 120), '#ced4da', 9); fs(cv, circ(-200, -60, 70), '#ced4da', 9); fs(cv, circ(-230, -130, 40), '#ffafcc', 7); fs(cv, circ(-160, -130, 40), '#ffafcc', 7)
        cv.drawLine(-240, -70, -220, -70, stroke(OUT, 8)); cv.drawLine(-190, -70, -170, -70, stroke(OUT, 8)); cv.restore(); zzz(cv, T, 520, 560)
        brain(cv, T, 1350, 520, .9, wash=1); card(cv, T, TS + .2, '2013: MOSTLY DURING SLEEP', 960, 110, GOLD, size=70)
        draw_text(cv, '(IN MICE)', 700, 960, 56, '#ffffff', outline=OUT, ow=10)
    elif mode == 'flush':
        k = eio(clamp(u / 2))
        for i in range(5):
            x = 400 + i * 280; fs(cv, rr(x - 100 + 20 * k, 300, x + 100 - 20 * k, 760, 40), '#ffafcc', 8)
        for i in range(30):
            yy = 280 + ((T * 260 + i * 41) % 520); xx = 540 + (i % 4) * 280
            cv.drawPath(circ(xx, yy, 16), fill('#4cc9f0', int(230 * k)))
        card(cv, T, TS + .2, 'GAPS OPEN. FLUID RUSHES THROUGH.', 960, 120, BLUE, size=64)
        if len(b) > 1: card(cv, T, TS + b[1] + .2, 'INCL. A PROTEIN LINKED TO ALZHEIMER\'S', 960, 900, '#ffffff', size=52)
    elif mode == 'literal':
        brain(cv, T, 960, 560, 1.3, wash=1); sparkle(cv, 760, 360, 40); sparkle(cv, 1180, 420, 34)
        bigtext(cv, T, TS + .3, '"CLEARS YOUR HEAD"', 960, 150, 96, '#ffffff'); stamp(cv, T, TS + d * .55, 'MAYBE LITERALLY', 960, 860, GOLD, 80)

def sc_tall(cv, T, u, d, TS, b, mode='claim'):
    studio_bg(cv, T)
    if mode == 'claim':
        for x, s, t in ((660, .5, 'NIGHT'), (1260, .53, 'MORNING')): person(cv, T, x, 960, s, t, ME, dict(mouth='smile'))
        cv.drawLine(400, 960 - 1010 * .53, 1500, 960 - 1010 * .53, stroke(GOLD, 6))
        card(cv, T, TS + .2, 'SOUNDS FAKE. ISN\'T.', 960, 110, GOLD, size=76)
    elif mode == 'spine':
        squeeze = 1 - (.25 * eio(clamp(u / 2)) if len(b) < 3 or u < b[-1] else .25 * (1 - eio(clamp((u - b[-1]) / 1.5))))
        for i in range(7):
            y = 230 + i * 100 * (1 if True else 1)
            fs(cv, rr(820, y, 1100, y + 60, 20), '#f1faee', 8)
            fs(cv, rr(840, y + 60, 1080, y + 60 + 40 * squeeze, 16), '#4cc9f0', 6)
        if u < (b[-1] if len(b) > 2 else 99):
            for i in range(3): fs(cv, poly([(560, 300 + i * 200), (620, 380 + i * 200), (500, 380 + i * 200)]), RED, 6)
            draw_text(cv, 'GRAVITY', 560, 880, 70, RED, outline=OUT, ow=10)
        else: draw_text(cv, 'LYING DOWN', 1450, 880, 70, '#7ae582', outline=OUT, ow=10)
        card(cv, T, TS + .2, 'SQUISHY DISCS', 960, 110, BLUE, '#ffffff', size=76)
    elif mode == 'cm':
        person(cv, T, 960, 980, .6, None, ME, dict(mouth='grin'))
        fs(cv, rr(1260, 200, 1330, 980, 6), GOLD, 8)
        for k in range(16): cv.drawLine(1260, 220 + k * 48, 1300 if k % 2 else 1320, 220 + k * 48, stroke(OUT, 5))
        bigtext(cv, T, TS + .4, '~1 CM TALLER', 960, 150, 100, GOLD)
    elif mode == 'astro':
        space(cv, T); cv.save(); cv.translate(960, 760); cv.rotate(15 * math.sin(T)); person(cv, T, 0, 0, .55, None, dict(jacket='#f8f9fa', cuff='#adb5bd', hair='cap', hair_c='#f8f9fa'), dict(larm=120, rarm=-120, mouth='grin')); cv.restore()
        card(cv, T, TS + .2, 'ASTRONAUTS GROW TOO', 960, 110, '#ffffff', size=76); bigtext(cv, T, TS + d * .7, 'FOR A WHILE', 960, 980 - 60, 60, GOLD)

def sc_rem(cv, T, u, d, TS, b, mode='strange'):
    if mode == 'strange':
        room(cv, T, 25); bed(cv, T); wallclock(cv, T, 1, 0, u); hud_time(cv, T, TS, '1:00 AM')
        bigtext(cv, T, TS + .3, 'NOW IT GETS STRANGE', 1100, 170, 90, '#c77dff')
    elif mode == 'wakes':
        bg(cv, '#3c096c', '#10002b'); brain(cv, T, 960, 520, 1.3)
        for k in range(8): cv.drawLine(960, 520, 960 + math.cos(k * .8 + T) * 500, 520 + math.sin(k * .8 + T) * 380, stroke('#e0aaff', 6, int(120 + 100 * math.sin(T * 5 + k))))
        card(cv, T, TS + .2, '~90 MINUTES IN', 960, 110, GOLD, size=76); bigtext(cv, T, TS + d * .6, 'IT WAKES UP. KIND OF.', 960, 850, 70, '#ffffff')
    elif mode == 'eyes':
        bg(cv, '#3c096c', '#10002b')
        for sx in (-1, 1):
            fs(cv, oval(960 + sx * 260, 520, 210, 130), F.SKIN, 10); cv.drawPath(circ(960 + sx * 260 + 90 * math.sin(T * 9), 520, 60), fill('#5c3d2e', 140))
            p = skia.Path(); p.moveTo(960 + sx * 260 - 210, 520); p.quadTo(960 + sx * 260, 600, 960 + sx * 260 + 210, 520); cv.drawPath(p, stroke(OUT, 10))
        card(cv, T, TS + .2, 'REM: RAPID EYE MOVEMENT', 960, 120, '#c77dff', '#ffffff', size=72)
        if len(b) > 1: bigtext(cv, T, TS + b[1] + .2, 'BRAIN LOOKS AWAKE', 960, 880, 80, GOLD)
    elif mode == 'dreams':
        bg(cv, '#7209b7', '#3a0ca3'); stars(cv, T, 50, 3)
        fl = math.sin(T * 2) * 40
        cv.save(); cv.translate(500, 600 + fl); cv.rotate(-70); person(cv, T, 0, 0, .35, None, ME, dict(larm=170, rarm=-170, mouth='grin')); cv.restore()
        person(cv, T, 1000, 900, .35, None, ME, dict(larm=80 * math.sin(T * 10), rarm=-80 * math.sin(T * 10), mouth='o'))
        person(cv, T, 1450, 900, .35, None, dict(ME, **{}), dict(mouth='o', brow=.8))
        for x in (1390, 1510): fs(cv, oval(x, 905, 40, 16), F.SKIN, 6)
        for i, t in enumerate(('FLYING', 'RUNNING', 'NO SHOES')): draw_text(cv, t, [500, 1000, 1450][i], 300, 60, GOLD, outline=OUT, ow=10)
        card(cv, T, TS + .2, 'VIVID DREAMS', 960, 110, '#ffffff', size=80)
    elif mode == 'problem':
        bg(cv, '#7209b7', '#3a0ca3'); thought(cv, T, 1250, 360, 220, TS + .2)
        person(cv, T, 1250, 470, .2, None, ME, dict(larm=90 * math.sin(T * 12), rarm=-90 * math.sin(T * 12), mouth='grin'))
        room_mini = None; bed(cv, T, x=700, y=900)
        if len(b) > 1: stamp(cv, T, TS + b[1] + .2, 'OR WHOEVER IS NEXT TO YOU', 960, 160, RED, 60)
        else: bigtext(cv, T, TS + d * .5, "IF YOUR BODY DID THAT...", 960, 140, 70, '#ffffff')
    elif mode == 'paralyze':
        bg(cv, '#240046', '#10002b'); bed(cv, T, x=960, y=760, breathe=True)
        k = pop(T, TS + d * .45)
        if k > 0:
            for x in (720, 960, 1200):
                cv.save(); cv.translate(x, 650); cv.scale(k, k); fs(cv, rr(-60, -20, 60, 80, 14), GOLD, 8); cv.drawPath(rr(-35, -80, 35, -10, 30), stroke(OUT, 26)); cv.drawPath(rr(-35, -80, 35, -10, 30), stroke('#adb5bd', 14)); cv.restore()
            stamp(cv, T, TS + d * .5, 'IT PARALYZES YOU', 960, 230, RED, 110)
    elif mode == 'switch':
        studio_bg(cv, T); person(cv, T, 960, 980, .62, None, ME, dict(blink=1, mouth='flat'))
        parts = [(760, 700, 'ARMS'), (1160, 700, 'ARMS'), (880, 920, 'LEGS'), (1040, 920, 'LEGS')]
        for i, (x, y, t) in enumerate(parts): xmark(cv, T, TS + .5 + i * .25, x, y, .4)
        card(cv, T, TS + .2, 'MUSCLES: OFF', 960, 110, RED, '#ffffff', size=80)
        if len(b) > 1: card(cv, T, TS + b[1] + .2, 'EXCEPT EYES + BREATHING', 960, 260, '#7ae582', size=62)
    elif mode == 'frozen':
        bg(cv, '#240046', '#10002b'); bed(cv, T, x=960, y=760)
        bigtext(cv, T, TS + .3, 'FROZEN. EVERY NIGHT.', 960, 200, 96, '#caf0f8')
        if len(b) > 1: stamp(cv, T, TS + b[-1] + .2, "UNLESS YOU'RE NOT", 960, 420, RED, 96)

def sc_sp(cv, T, u, d, TS, b, mode='glitch'):
    room(cv, T, 25.5, )
    if mode == 'glitch':
        bed(cv, T, eyes='open', breathe=False)
        if int(T * 8) % 5 == 0: cv.drawRect(skia.Rect.MakeLTRB(0, 400 + (T * 900) % 300, W, 440 + (T * 900) % 300), fill('#ffffff', 60))
        card(cv, T, TS + .2, 'MIND: AWAKE. BODY: STILL OFF.', 960, 130, RED, '#ffffff', size=66)
    elif mode == 'cant':
        bed(cv, T, eyes='open', breathe=False, pose=dict(eye_r=1.3, brow=.9))
        for i, t in enumerate(("CAN'T MOVE", "CAN'T TALK", "CAN'T LIFT A FINGER")): bigtext(cv, T, TS + .6 + i * max(.6, d / 5), t, 1150, 170 + i * 110, 72, '#ffffff')
    elif mode == 'name':
        bed(cv, T, eyes='open', breathe=False); clock(cv, T, 1600, 720, 80, 0, (u * 300) % 60)
        card(cv, T, TS + .2, 'SLEEP PARALYSIS', 960, 130, '#c77dff', '#ffffff', size=86); bigtext(cv, T, TS + d * .6, 'FEELS LIKE FOREVER', 960, 300, 70, GOLD)
    elif mode == 'shadow':
        bed(cv, T, eyes='open', breathe=False, pose=dict(eye_r=1.3, brow=.9))
        a = int(190 + 60 * math.sin(T * 1.5))
        cv.drawPath(circ(1590, 600, 330), fill('#7b2cbf', 70))
        cv.saveLayerAlpha(None, a); fs(cv, rr(1500, 380, 1680, 880, 90), '#000000', 8, '#9d4edd'); fs(cv, circ(1590, 330, 80), '#000000', 8, '#9d4edd'); cv.restore()
        for sx in (-1, 1): cv.drawPath(circ(1590 + sx * 25, 320, 9), fill('#ff006e', a))
        if len(b) > 1: stamp(cv, T, TS + b[-1] + .2, 'A WEIGHT ON YOUR CHEST', 900, 330, RED, 64)
    elif mode == 'history':
        bg(cv, '#7f5539', '#3d2b1f')
        for i, t in enumerate(('DEMONS', 'WITCHES', 'GHOSTS')):
            x = 420 + i * 540; fs(cv, rr(x - 200, 260, x + 200, 760, 20), '#e9c46a', 9); fs(cv, rr(x - 175, 285, x + 175, 735, 14), '#fefae0', 5)
            k = pop(T, TS + .4 + i * .5)
            if k > 0:
                cv.save(); cv.translate(x, 560); cv.scale(k, k); fs(cv, rr(-70, -150, 70, 120, 70), '#3d405b', 7)
                for sx in (-1, 1): cv.drawPath(circ(sx * 25, -60, 12), fill(RED))
                cv.restore()
            draw_text(cv, t, x, 840, 64, '#ffffff', outline=OUT, ow=10)
        card(cv, T, TS + .2, 'FOR CENTURIES', 960, 120, GOLD, size=76)
        if len(b) > 1: bigtext(cv, T, TS + b[1] + .2, 'SAME EXPERIENCE', 960, 960 - 20, 70, '#ffffff')
    elif mode == 'common':
        studio_bg(cv, T)
        for i in range(25):
            r, q = divmod(i, 5); on = i < 2
            person(cv, T, 640 + q * 160, 380 + r * 150, .12, None, dict(jacket='#c77dff' if on else '#6c757d', hair='curly', hair_c='#2b1d14'), dict(mouth='o' if on else 'smile'))
        draw_text(cv, '~8% REPEATEDLY', 1550, 560, 64, '#c77dff', outline=OUT, ow=10); draw_text(cv, '(ONE LARGE REVIEW)', 1550, 640, 40, '#ffffff', outline=OUT, ow=8)
        if len(b) > 1: card(cv, T, TS + b[1] + .2, 'MORE COMMON IN STUDENTS', 1000, 980 - 60, GOLD, size=56)
    elif mode == 'tip':
        studio_bg(cv, T)
        cv.save(); cv.translate(960, 600); s = 1 + .08 * math.sin(T * 6)
        cv.scale(s, s); fs(cv, oval(0, 0, 160, 110), F.SKIN, 10); fs(cv, oval(70, -30, 40, 30), '#ffe5ec', 6); cv.restore()
        card(cv, T, TS + .2, 'NOT DANGEROUS. IT ENDS.', 960, 130, '#7ae582', size=76)
        if len(b) > 1: bigtext(cv, T, TS + b[1] + .2, 'WIGGLE ONE TOE', 960, 880, 90, GOLD)

def sc_cycle(cv, T, u, d, TS, b, mode='loop'):
    if mode == 'loop':
        room(cv, T, 26); bed(cv, T); wallclock(cv, T, 2, 0, u); hud_time(cv, T, TS, '2:00 AM')
        bigtext(cv, T, TS + .4, 'AND AROUND AGAIN', 1100, 170, 90, GOLD)
    elif mode == 'wheel':
        studio_bg(cv, T)
        names = [('LIGHT', '#4cc9f0'), ('DEEP', '#3a86ff'), ('REM', '#c77dff')]
        for i, (t, c) in enumerate(names):
            a0 = i * 120 + u * 40; p = skia.Path(); p.moveTo(760, 560); p.arcTo(skia.Rect.MakeLTRB(460, 260, 1060, 860), a0, 120, False); p.close(); fs(cv, p, c, 8)
            am = math.radians(a0 + 60); draw_text(cv, t, 760 + math.cos(am) * 190, 575 + math.sin(am) * 190, 56, '#ffffff', outline=OUT, ow=10)
        draw_text(cv, '~90 MIN', 1450, 450, 90, GOLD, outline=OUT, ow=12); draw_text(cv, '4-6 LOOPS A NIGHT', 1450, 600, 60, '#ffffff', outline=OUT, ow=10)
    elif mode == 'change':
        sc_stages(cv, T, u, d, TS, b, prog_=1.0, title='DEEP EARLY. REM LATE.')
        if len(b) > 1: stamp(cv, T, TS + b[1] + .2, 'WILDEST DREAMS = RIGHT BEFORE WAKING', 960, 230, RED, 50)
    elif mode == 'forget':
        bg(cv, '#7209b7', '#3a0ca3'); a = int(255 * (1 - clamp((u - .5) / max(d - .5, 1))))
        cv.saveLayerAlpha(None, a); thought(cv, T, 960, 450, 300, TS - 1)
        for i in range(4): sparkle(cv, 760 + i * 130, 450 + 40 * math.sin(T * 3 + i), 30)
        cv.restore(); bigtext(cv, T, TS + .3, 'GONE', 960, 900, 120, '#ffffff')
    elif mode == 'memory':
        studio_bg(cv, T); brain(cv, T, 700, 540, 1.1)
        fs(cv, rr(1200, 300, 1600, 760, 20), '#fefae0', 9)
        for k in range(6): cv.drawLine(1240, 360 + k * 60, 1560, 360 + k * 60, stroke('#adb5bd', 5))
        xmark(cv, T, TS + .8, 1400, 530, .9)
        card(cv, T, TS + .2, 'MEMORY WRITER: OFF', 960, 120, RED, '#ffffff', size=76)
    elif mode == 'clear':
        room(cv, T, 30); bed(cv, T, eyes='open', breathe=False)
        thought(cv, T, 1100, 400, 160, TS + .2)
        cv.saveLayerAlpha(None, int(255 * (1 - clamp((u - d * .5) / 1.0)))); draw_text(cv, 'DREAM', 1100, 425, 80, '#c77dff'); cv.restore()
        if u > d * .5: bigtext(cv, T, TS + d * .55, '5 MINUTES LATER', 1100, 160, 70, GOLD)
    elif mode == 'write':
        room(cv, T, 30.2); bed(cv, T, eyes='open', breathe=False)
        fs(cv, rr(1350, 600, 1650, 860, 14), '#fefae0', 8)
        for k in range(4): cv.drawLine(1380, 650 + k * 50, 1380 + 260 * clamp(u / 2 - k * .25), 650 + k * 50, stroke(OUT, 6))
        card(cv, T, TS + .2, 'WRITE IT DOWN. IMMEDIATELY.', 960, 120, GOLD, size=70)
        if len(b) > 1: stamp(cv, T, TS + b[-1] + .2, 'NOT YOUR PHONE', 960, 330, RED, 80)
    elif mode == 'sort':
        studio_bg(cv, T); brain(cv, T, 960, 360, .8)
        for i, (t, c) in enumerate((('KEEP', '#7ae582'), ('CONNECT', '#4cc9f0'), ('DELETE', RED))):
            x = 460 + i * 500; fs(cv, rr(x - 160, 640, x + 160, 900, 20), c, 9); draw_text(cv, t, x, 800, 64, '#ffffff', outline=OUT, ow=10)
            ph = (T * .6 + i / 3) % 1; fs(cv, rr(lerp(960, x, ph) - 30, lerp(500, 640, ph) - 20, lerp(960, x, ph) + 30, lerp(500, 640, ph) + 20, 6), '#ffd166', 5)
        card(cv, T, TS + .2, 'SLEEP SORTS MEMORIES', 960, 110, GOLD, size=72)
    elif mode == 'answer':
        room(cv, T, 30.5); bed(cv, T, eyes='open', breathe=False, pose=dict(mouth='grin'))
        k = pop(T, TS + d * .45)
        if k > 0:
            cv.save(); cv.translate(560, 420); cv.scale(k, k); fs(cv, circ(0, 0, 90), '#ffd60a', 9); fs(cv, rr(-40, 80, 40, 140, 10), '#adb5bd', 7); cv.restore()
            stamp(cv, T, TS + d * .5, 'NOT A COINCIDENCE', 1150, 300, GOLD, 80)

def sc_noise(cv, T, u, d, TS, b, mode='intro'):
    if mode == 'intro':
        room(cv, T, 27); bed(cv, T); wallclock(cv, T, 3, 0, u); hud_time(cv, T, TS, '3:00 AM')
        bigtext(cv, T, TS + .4, 'STUFF OTHERS NOTICE', 1100, 170, 86, GOLD)
    elif mode == 'snore':
        studio_bg(cv, T)
        w = 60 - 25 * eio(clamp(u / 1.5)); wob = 10 * math.sin(T * 30) if u > 1.5 else 0
        p = skia.Path(); p.moveTo(500, 300); p.quadTo(700 + wob, 540, 500, 800); cv.drawPath(p, stroke('#ffafcc', 40))
        p = skia.Path(); p.moveTo(500 + w * 3, 300); p.quadTo(700 + w * 3 - wob, 540, 500 + w * 3, 800); cv.drawPath(p, stroke('#ffafcc', 40))
        for k in range(5):
            y = 800 - ((T * 400 + k * 100) % 500); cv.drawLine(560 + w, y, 640 + w, y - 30, stroke('#caf0f8', 8))
        card(cv, T, TS + .2, 'SNORING', 960, 110, '#ffafcc', size=86)
        if u > 1.5: bigtext(cv, T, TS + 1.5, 'BZZZZ', 1350, 500, 140, GOLD)
    elif mode == 'side':
        room(cv, T, 27.2); bed(cv, T)
        bigtext(cv, T, TS + .3, 'ON YOUR BACK = WORSE', 1100, 170, 80, RED)
        if len(b) > 0 and u > d * .5: card(cv, T, TS + d * .55, 'ROLL ONTO YOUR SIDE', 1100, 320, '#7ae582', size=64)
        zzz(cv, T, 450, 640, 1.2 if u < d * .5 else .4)
    elif mode == 'talk':
        room(cv, T, 27.4); bed(cv, T, pose=dict(mouth='o' if int(T * 4) % 2 else 'flat'))
        k = pop(T, TS + .4)
        if k > 0:
            cv.save(); cv.translate(700, 450); cv.scale(k, k); fs(cv, rr(-300, -100, 300, 100, 50), '#ffffff', 9); draw_text(cv, 'THE PENGUINS... SOUP...', 0, 22, 54, '#1b1b1f'); cv.restore()
        card(cv, T, TS + .2, 'SLEEP TALKING', 1350, 150, GOLD, size=76)
        if len(b) > 1: stamp(cv, T, TS + b[-1] + .2, 'MOSTLY NONSENSE', 1350, 330, RED, 70)
    elif mode == 'grind':
        studio_bg(cv, T)
        g = 8 * math.sin(T * 25)
        for row, y in enumerate((440, 600)):
            for i in range(6): fs(cv, rr(640 + i * 110 + (g if row else -g), y - 60, 730 + i * 110 + (g if row else -g), y + 60, 20), '#ffffff', 8)
        card(cv, T, TS + .2, 'TEETH GRINDING', 960, 140, '#adb5bd', size=86)
        if len(b) > 1: card(cv, T, TS + b[1] + .2, 'SORE JAW. NO IDEA WHY.', 960, 860, RED, '#ffffff', size=64)
    elif mode == 'walk':
        room(cv, T, 27.6); bed(cv, T, sleeper=False)
        x = 1420 + (u * 90) % 400
        person(cv, T, x, 960, .5, None, ME, dict(blink=1, larm=80, rarm=-80, mouth='flat'))
        card(cv, T, TS + .2, 'SLEEPWALKING', 960, 120, GOLD, size=86)
        if len(b) > 1: bigtext(cv, T, TS + b[1] + .3, 'BODY ON. BRAIN MOSTLY OFF.', 960, 260, 64, '#ffffff')
        if len(b) > 2: stamp(cv, T, TS + b[2] + .2, 'MADE FOOD. REMEMBERED NOTHING.', 960, 400, RED, 56)
    elif mode == 'guide':
        room(cv, T, 27.8); bed(cv, T, sleeper=False)
        person(cv, T, 1480, 960, .5, None, ME, dict(blink=1, mouth='flat'))
        person(cv, T, 1760, 960, .5, None, dict(jacket='#e76f51', hair='bun', hair_c='#6b3e26'), dict(larm=60, rarm=-60, mouth='smile', look=(-1, 0)))
        card(cv, T, TS + .2, "WAKING THEM WON'T HURT", 960, 120, '#7ae582', size=70); bigtext(cv, T, TS + d * .6, 'GENTLY BACK TO BED', 960, 260, 64, GOLD)

def sc_body(cv, T, u, d, TS, b, mode='bath'):
    if mode == 'bath':
        room(cv, T, 28); bed(cv, T); wallclock(cv, T, 4, 0, u); hud_time(cv, T, TS, '4:00 AM')
        bigtext(cv, T, TS + .4, 'NO BATHROOM TRIPS?', 1100, 170, 86, GOLD)
    elif mode == 'kidney':
        studio_bg(cv, T)
        for sx in (-1, 1):
            cv.save(); cv.translate(960 + sx * 260, 520); cv.scale(-sx, 1)
            p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(-130, -200, 130, 200)); fs(cv, p, '#e5989b', 10); fs(cv, oval(110, 0, 50, 70), studio_c, 0) if False else cv.drawPath(oval(120, 0, 45, 70), fill('#2b2d42')); cv.restore()
        drop_icon(cv, 960, 820, 1.2 * (1 - .6 * eio(clamp(u / 2))))
        card(cv, T, TS + .2, 'NIGHT HORMONE: LESS URINE', 960, 110, GOLD, size=70)
        if len(b) > 2: card(cv, T, TS + b[2] + .2, 'UP A LOT TO PEE? ASK A DOCTOR', 960, 980 - 60, '#ffffff', size=50)
    elif mode == 'saliva':
        studio_bg(cv, T)
        fs(cv, oval(960, 560, 420, 240), '#9d0208', 10)
        for i in range(6): fs(cv, rr(640 + i * 108, 330, 720 + i * 108, 420, 16), '#ffffff', 7)
        n = int(3 + clamp(u / max(d, 1)) * 14)
        for i in range(n):
            x = 700 + (i * 97) % 520; y = 520 + (i * 53) % 140 + 8 * math.sin(T * 6 + i)
            fs(cv, circ(x, y, 22), '#7ae582', 6); cv.drawPath(circ(x - 7, y - 4, 4), fill(OUT)); cv.drawPath(circ(x + 7, y - 4, 4), fill(OUT))
        card(cv, T, TS + .2, 'LESS SALIVA', 960, 110, BLUE, '#ffffff', size=80)
        if len(b) > 1: stamp(cv, T, TS + b[1] + .2, 'BACTERIA PARTY', 960, 880, RED, 90)
    elif mode == 'crew':
        studio_bg(cv, T)
        person(cv, T, 1400, 960, .45, 'CLEANUP CREW', dict(jacket='#4cc9f0', hair='cap', hair_c='#4cc9f0'), dict(mouth='smile', rarm=-100))
        bigtext(cv, T, TS + .3, 'MORNING BREATH', 700, 300, 100, '#7ae582'); bigtext(cv, T, TS + d * .5, 'THE CREW WENT HOME', 700, 520, 70, '#ffffff')
    elif mode == 'myth':
        studio_bg(cv, T); bigtext(cv, T, TS + .3, 'FAMOUS SLEEP "FACT"', 960, 160, 90, GOLD)
        if len(b) > 1:
            card(cv, T, TS + b[1] + .2, '8 SPIDERS A YEAR?', 960, 520, '#ffffff', size=100)
    elif mode == 'spider':
        room(cv, T, 28.5); bed(cv, T, pose=dict(mouth='o'))
        x = 1500 + 200 * math.sin(T * 1.2)
        cv.save(); cv.translate(x, 300); fs(cv, circ(0, 0, 40), '#1b1b1f', 6)
        for k in range(4):
            for sx in (-1, 1): cv.drawLine(0, 0, sx * 80, -30 + k * 22 + 10 * math.sin(T * 12 + k), stroke('#1b1b1f', 8))
        cv.restore(); cv.drawLine(x, 0, x, 260, stroke('#ffffff', 3))
        stamp(cv, T, TS + .3, 'MYTH', 960, 260, RED, 160)
        if len(b) > 1: card(cv, T, TS + b[1] + .2, 'SNORING MOUTH = SCARY WINDY CAVE', 960, 460, GOLD, size=56)

def sc_face(cv, T, u, d, TS, b, mode='five'):
    if mode == 'five':
        room(cv, T, 29); bed(cv, T); wallclock(cv, T, 5, 0, u); hud_time(cv, T, TS, '5:00 AM')
        bigtext(cv, T, TS + .4, 'STILL BUSY', 1100, 170, 96, GOLD)
    elif mode == 'eye':
        studio_bg(cv, T); blinking = mode
        open_ = 1 if len(b) < 2 or u < b[1] else 0
        fs(cv, oval(960, 540, 420, 220), F.SKIN, 10)
        if open_:
            fs(cv, oval(960, 540, 300, 150 * (0.1 if int(T * 1.5) % 4 == 0 else 1)), '#ffffff', 8); cv.drawPath(circ(960, 540, 80), fill('#5c3d2e'))
        else:
            p = skia.Path(); p.moveTo(660, 540); p.quadTo(960, 640, 1260, 540); cv.drawPath(p, stroke(OUT, 12))
            for i in range(int(clamp((u - b[1]) / 2) * 6) + 1): fs(cv, circ(680 + (i % 2) * 20, 530 + i * 12, 14), '#f1c40f', 5)
        card(cv, T, TS + .2, 'TEARS + OIL + MUCUS', 960, 120, BLUE, '#ffffff', size=72)
        if not open_: stamp(cv, T, TS + b[1] + .2, 'NO BLINKING', 960, 880, RED, 90)
    elif mode == 'crust':
        studio_bg(cv, T); fs(cv, oval(960, 600, 420, 220), F.SKIN, 10)
        p = skia.Path(); p.moveTo(660, 600); p.quadTo(960, 700, 1260, 600); cv.drawPath(p, stroke(OUT, 12))
        for i in range(7): fs(cv, circ(690 + (i % 3) * 18, 570 + i * 14, 16), '#f1c40f', 5)
        bigtext(cv, T, TS + .3, 'EYE CRUST', 960, 230, 140, '#f1c40f')
    elif mode == 'drool':
        room(cv, T, 29.5); bed(cv, T)
        k = clamp(u / max(d, 1)); fs(cv, oval(330, 760, 40 + 60 * k, 20 + 20 * k), '#90e0ef', 5)
        card(cv, T, TS + .2, 'DROOL', 1100, 150, '#90e0ef', size=90)
        if len(b) > 2: stamp(cv, T, TS + b[-1] + .2, 'GRAVITY WINS', 1100, 330, RED, 90)

def sc_morning(cv, T, u, d, TS, b, mode='six'):
    if mode == 'six':
        room(cv, T, 30); bed(cv, T); wallclock(cv, T, 6, 0, u); hud_time(cv, T, TS, '6:00 AM')
        bigtext(cv, T, TS + .4, 'GETTING READY', 1100, 170, 96, GOLD)
    elif mode == 'hormones':
        studio_bg(cv, T)
        thermo(cv, 420, 760, 1.0, lerp(.45, .8, eio(clamp(u / 2))))
        draw_text(cv, 'TEMP UP', 420, 930, 56, RED, outline=OUT, ow=10); card(cv, T, TS + .2, 'BODY CHEMISTRY FLIPS', 960, 120, GOLD, size=76)
        k = 1 - .7 * eio(clamp(u / 2)); fs(cv, rr(820, 760 - 400 * k, 1000, 760, 14), '#c77dff', 8); draw_text(cv, 'MELATONIN', 910, 930, 50, '#c77dff', outline=OUT, ow=10)
        if len(b) > 1:
            k2 = eio(clamp((u - b[1]) / 2)); fs(cv, rr(1360, 760 - 450 * k2, 1540, 760, 14), GOLD, 8); draw_text(cv, 'CORTISOL', 1450, 930, 50, GOLD, outline=OUT, ow=10)
    elif mode == 'before':
        room(cv, T, 30.3); bed(cv, T, eyes='open', breathe=False, pose=dict(mouth='smile'))
        clock(cv, T, 1600, 700, 100, 6, 59); bigtext(cv, T, TS + .3, '6:59', 1600, 520, 90, GOLD)
        stamp(cv, T, TS + d * .45, 'YOUR BODY COUNTED DOWN', 1050, 250, '#ffffff', 64)
    elif mode == 'dark':
        room(cv, T, 25); bed(cv, T, eyes='open', breathe=False, pose=dict(mouth='flat', brow=.8))
        bigtext(cv, T, TS + .3, 'WAKING IN THE DARK = PAIN', 1100, 170, 78, RED)
        if len(b) > 1: card(cv, T, TS + b[1] + .2, 'BODY NOT READY YET', 1100, 320, '#ffffff', size=60)
    elif mode == 'inertia':
        studio_bg(cv, T); person(cv, T, 960, 980, .62, None, ME, dict(eye_r=.5, mouth='flat', tilt=.15 * math.sin(T * 2)))
        fs(cv, rr(1250, 300, 1700, 400, 20), '#1b1b1f', 8); cv.drawPath(rr(1265, 315, 1265 + 420 * (.1 + .3 * clamp(u / d)), 385, 12), fill(RED))
        card(cv, T, TS + .2, 'SLEEP INERTIA', 960, 120, '#6c757d', '#ffffff', size=86); draw_text(cv, 'BRAIN: LOADING', 1475, 470, 50, RED, outline=OUT, ow=10)

def sc_wake(cv, T, u, d, TS, b, mode='alarm'):
    if mode == 'alarm':
        room(cv, T, 31); bed(cv, T, eyes='open', breathe=False, pose=dict(mouth='o', eye_r=1.2))
        sh = 10 * math.sin(T * 60); clock(cv, T, 1600 + sh, 700, 100, 7, 0)
        for k in range(3):
            r = 110 + ((u * 300 + k * 60) % 180); cv.drawPath(circ(1600, 700, r), stroke(GOLD, 8, int(255 * (1 - (r - 110) / 180))))
        hud_time(cv, T, TS, '7:00 AM'); bigtext(cv, T, TS + .2, 'BEEP BEEP BEEP', 1050, 170, 90, GOLD)
    elif mode == 'strangest':
        studio_bg(cv, T); bigtext(cv, T, TS + .3, 'THE STRANGEST THING', 960, 520, 120, GOLD)
    elif mode == 'switch':
        bg(cv, '#3c096c', '#10002b') if len(b) < 2 or u < b[1] else room(cv, T, 31)
        bed(cv, T, eyes='closed' if len(b) < 2 or u < b[1] else 'open', breathe=False)
        if len(b) < 2 or u < b[1]:
            thought(cv, T, 1150, 380, 200, TS + .2); person(cv, T, 1150, 480, .18, None, ME, dict(larm=170, rarm=-170, mouth='grin'))
            for x in (700, 960, 1220): fs(cv, rr(x - 50, 600, x + 50, 680, 12), GOLD, 7)
        else: flash(cv, T, TS + b[1], .4); stamp(cv, T, TS + b[1] + .2, 'ALL OFF. IN ONE SECOND.', 1050, 250, RED, 80)
    elif mode == 'up':
        room(cv, T, 31); bed(cv, T, sleeper=False)
        person(cv, T, 1620, 960, .55, None, ME, dict(mouth='smile', larm=150, rarm=-150))
        bigtext(cv, T, TS + d * .55, 'LIKE NOTHING HAPPENED', 960, 170, 84, GOLD)
    elif mode == 'list':
        studio_bg(cv, T)
        items = ['FELL OFF A CLIFF', 'BRAIN WASHED ITSELF', 'GOT TALLER', 'FROZEN SOLID', 'DREAMS: FORGOTTEN', 'FACTORY ALL NIGHT']
        step = max(.45, (d - .5) / 6.5)
        for i, t in enumerate(items):
            r, c = divmod(i, 2); card(cv, T, TS + .3 + i * step, t, 560 + c * 800, 250 + r * 220, [RED, BLUE, '#7ae582', '#c77dff', GOLD, '#ffafcc'][i], size=60, rot=(-2 if i % 2 else 2))
    elif mode == 'slept':
        room(cv, T, 31); person(cv, T, 960, 960, .6, None, ME, dict(mouth='smile', rarm=-60))
        bigtext(cv, T, TS + .4, '"I JUST SLEPT"', 960, 200, 120, '#ffffff')

def sc_outro(cv, T, u, d, TS, b, mode='one'):
    if mode == 'one':
        sc_stages(cv, T, u, d, TS, b, prog_=1.0, title='ONE NIGHT. EVERYTHING.')
    elif mode == 'ask':
        studio_bg(cv, T)
        for i, (t, c) in enumerate((('THE FALL', RED), ('THE PARALYSIS', '#c77dff'), ('THE ALARM TRICK', GOLD))): card(cv, T, TS + .4 + i * .7, t, 400 + i * 560, 460, c, '#ffffff' if i < 2 else '#1b1b1f', size=70, rot=(-3, 2, -2)[i])
        bigtext(cv, T, TS + .2, 'WHICH HAVE YOU FELT?', 960, 160, 96, '#ffffff')
    elif mode == 'bye':
        room(cv, T, 23); bed(cv, T); zzz(cv, T, 450, 640, 1.3)
        card(cv, T, TS + .2, 'COMMENT BELOW', 1100, 170, GOLD, size=86)
        if len(b) > 1: bigtext(cv, T, TS + b[1] + .3, 'GOODNIGHT', 1100, 350, 110, '#c77dff')

SH = [
 (0, 'hook', {}), (3, 'night', {}),
 (5, 'bed', dict(hh=23, mm=0, label='11:00 PM', title='LIGHTS OFF', phone=True)), (6, 'temp', dict(mode='cool')), (8, 'temp', dict(mode='leg')), (9, 'temp', dict(mode='heat')),
 (11, 'melatonin', {}), (13, 'adeno', dict(mode='pile')), (16, 'adeno', dict(mode='coffee')),
 (18, 'drift', {}), (19, 'fall', {}), (20, 'hypnic', {}), (22, 'why', dict(mode='idea')), (23, 'why', dict(mode='misread')), (25, 'why', dict(mode='tree')),
 (27, 'why', dict(mode='notree')), (28, 'why', dict(mode='worse')),
 (29, 'stages', dict(prog_=.12, title='SLEEP COMES IN STAGES')), (30, 'stages', dict(prog_=.1, title='LIGHT SLEEP')), (31, 'deep', dict(mode='deep')), (32, 'deep', dict(mode='wake')),
 (34, 'senses', dict(mode='sound')), (36, 'senses', dict(mode='smell')), (38, 'senses', dict(mode='tone')), (39, 'senses', dict(mode='alarm')),
 (40, 'work', dict(mode='shift')), (41, 'work', dict(mode='growth')), (43, 'work', dict(mode='immune')),
 (45, 'wash', dict(mode='intro')), (46, 'wash', dict(mode='waste')), (48, 'wash', dict(mode='found')), (49, 'wash', dict(mode='mice')), (50, 'wash', dict(mode='flush')), (52, 'wash', dict(mode='literal')),
 (53, 'tall', dict(mode='claim')), (55, 'tall', dict(mode='spine')), (58, 'tall', dict(mode='cm')), (59, 'tall', dict(mode='astro')),
 (60, 'rem', dict(mode='strange')), (61, 'rem', dict(mode='wakes')), (62, 'rem', dict(mode='eyes')), (64, 'rem', dict(mode='dreams')), (65, 'rem', dict(mode='problem')),
 (67, 'rem', dict(mode='paralyze')), (68, 'rem', dict(mode='switch')), (70, 'rem', dict(mode='frozen')),
 (72, 'sp', dict(mode='glitch')), (73, 'sp', dict(mode='cant')), (74, 'sp', dict(mode='name')), (75, 'sp', dict(mode='shadow')), (77, 'sp', dict(mode='history')),
 (79, 'sp', dict(mode='common')), (81, 'sp', dict(mode='tip')),
 (83, 'cycle', dict(mode='loop')), (84, 'cycle', dict(mode='wheel')), (85, 'cycle', dict(mode='change')), (87, 'cycle', dict(mode='forget')), (88, 'cycle', dict(mode='memory')),
 (90, 'cycle', dict(mode='clear')), (91, 'cycle', dict(mode='write')), (93, 'cycle', dict(mode='sort')), (95, 'cycle', dict(mode='answer')),
 (96, 'noise', dict(mode='intro')), (97, 'noise', dict(mode='snore')), (99, 'noise', dict(mode='side')), (100, 'noise', dict(mode='talk')), (102, 'noise', dict(mode='grind')),
 (104, 'noise', dict(mode='walk')), (107, 'noise', dict(mode='guide')),
 (108, 'body', dict(mode='bath')), (109, 'body', dict(mode='kidney')), (112, 'body', dict(mode='saliva')), (114, 'body', dict(mode='crew')), (115, 'body', dict(mode='myth')), (117, 'body', dict(mode='spider')),
 (119, 'face', dict(mode='five')), (120, 'face', dict(mode='eye')), (122, 'face', dict(mode='crust')), (123, 'face', dict(mode='drool')),
 (126, 'morning', dict(mode='six')), (127, 'morning', dict(mode='hormones')), (129, 'morning', dict(mode='before')), (131, 'morning', dict(mode='dark')), (133, 'morning', dict(mode='inertia')),
 (135, 'wake', dict(mode='alarm')), (136, 'wake', dict(mode='strangest')), (137, 'wake', dict(mode='switch')), (139, 'wake', dict(mode='up')), (140, 'wake', dict(mode='list')), (142, 'wake', dict(mode='slept')),
 (143, 'outro', dict(mode='one')), (144, 'outro', dict(mode='ask')), (145, 'outro', dict(mode='bye')),
]
def studio_bg(cv, T): bg(cv, '#2b2d42', '#1a1b29'); stars(cv, T, 30, 8)
def bg(cv, a, b_): bgfill(cv, a, b_)
def stars(cv, T, n=120, seed=2):
    random.seed(seed)
    for _ in range(n): cv.drawCircle(random.random() * W, random.random() * H, random.random() * 3 + 1.5, fill('#ffffff', 150))
SCN = dict(hook=sc_hook, night=sc_night, bed=sc_bed, temp=sc_temp, melatonin=sc_melatonin, adeno=sc_adeno, drift=sc_drift, fall=sc_fall, hypnic=sc_hypnic, why=sc_why,
           stages=sc_stages, deep=sc_deep, senses=sc_senses, work=sc_work, wash=sc_wash, tall=sc_tall, rem=sc_rem, sp=sc_sp, cycle=sc_cycle, noise=sc_noise, body=sc_body,
           face=sc_face, morning=sc_morning, wake=sc_wake, outro=sc_outro)
CHN = {'CH1': '1 / LIGHTS OUT', 'CH2': '2 / THE FALL', 'CH3': '3 / GOING UNDER', 'CH4': '4 / THE NIGHT SHIFT', 'CH5': '5 / YOU GET TALLER', 'CH6': '6 / THE PARALYSIS',
       'CH7': '7 / WAKING UP FROZEN', 'CH8': '8 / FORGOTTEN DREAMS', 'CH9': '9 / THE NOISES', 'CH10': '10 / NO PEE, NO SPIT', 'CH11': '11 / CRUST AND DROOL',
       'CH12': '12 / THE COUNTDOWN', 'CH13': '13 / THE ALARM', 'CH14': '14 / BEFORE YOU GO'}
CAPFIX = {'a-denno-seen': 'adenosine', 'hip-nick': 'hypnic', 'glimfatic': 'glymphatic', 'rem': 'REM'}
V = Video(HERE, SH, SCN, CHN, CAPFIX)
if __name__ == '__main__': V.main()
