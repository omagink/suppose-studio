"""Doomsday Shorts in diner style. Usage: python3 ds.py A|B sheet out.jpg | render out.mp4 [f0 f1]"""
import math, sys, os, json, subprocess, wave, random
sys.path.insert(0, '/home/claude/bh2'); sys.argv_ = sys.argv; sys.argv = ['x']
import bhd as BHD
sys.argv = sys.argv_
from bhd import (F, skia, W, H, FPS, OUT, col, clamp, lerp, prog, eo_cubic, eo_back, eio, fill, stroke, fs, rr, circ, oval, poly,
                 draw_text, sparkle, character, space, card, clock, zoom, black_hole)
KEY = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
ALL = json.load(open(f'{HERE}/lines.json')); WORDS = json.load(open(f'{HERE}/words.json')) if os.path.exists(f'{HERE}/words.json') else {}
IDX = [i for i, x in enumerate(ALL) if x['k'] == KEY]
def wlen(fn):
    w = wave.open(fn); return w.getnframes() / w.getframerate()
D = [wlen(f'{HERE}/vo/{i:03d}.wav') if os.path.exists(f'{HERE}/vo/{i:03d}.wav') else 3.0 for i in IDX]
LST = []; t = .05
for k in range(len(IDX)): LST.append(t); t += D[k] + .12
DUR = t + .3
HL = {'incursion.', 'incursion', 'universe.', 'you.', 'never', 'thin,', 'destroyed.', 'everyone.', 'everything.', 'one.', 'doomsday.',
      'yours,', 'theirs?', 'avengers', 'reason', 'six', 'worked.', 'came', 'back.', 'branch', 'never', 'trailer,', 'consequences.',
      'multiverse.', 'breaking.', 'time?'}
CAPS = []
for k, i in enumerate(IDX):
    ws = WORDS.get(str(i)) or [[D[k] * q / len(ALL[i]['t'].split()), 0, w] for q, w in enumerate(ALL[i]['t'].split())]
    cur = []
    for n, (a, b, w) in enumerate(ws):
        cur.append((a, w))
        if len(cur) >= 3 or w[-1] in '.?!,' or n == len(ws) - 1:
            CAPS.append([LST[k] + cur[0][0], None, [(x[1].upper(), 1 if x[1].lower() in HL else 0) for x in cur]]); cur = []
for k in range(len(CAPS)): CAPS[k][1] = CAPS[k + 1][0] if k + 1 < len(CAPS) else DUR
CAPS = [tuple(c) for c in CAPS]

YOU = dict()  # default curly guy
VERS = [dict(jacket='#e63946', cuff='#9d0208'), dict(jacket='#9b5de5', cuff='#6a3fb0', hair_c='#e9c46a'), dict(jacket='#f4a261', cuff='#c4733a', glasses=True),
        dict(jacket='#2a9d8f', cuff='#1d6f65', hair='cap', hair_c='#457b9d'), dict(jacket='#f15bb5', cuff='#b8338a', shades=True)]
UCOL = ['#4cc9f0', '#f15bb5', '#fee440', '#7ae582', '#f4a261']

def person(cv, x, y, s, T, style=None, st=None):
    st = dict(dict(larm=10, rarm=-10, look=(0, 0), brow=0, mouth='smile', blink=0, eye_r=1.0, pupil=1.0, sweat=0, tilt=0), **(st or {}))
    cv.save(); cv.translate(x, y); cv.scale(s, s); character(cv, T, st, style); cv.restore()

def universe(cv, x, y, r, c, T, ver=0, crack=0.0, wob=0.0):
    cv.save(); cv.translate(x + math.sin(T * 3 + ver) * wob, y)
    fs(cv, circ(0, 0, r), c, 9)
    cv.drawPath(circ(0, 0, r * .86), fill('#ffffff', 60))
    fs(cv, circ(0, r * .38, r * .42), '#2a9d8f', 7); fs(cv, oval(-r * .14, r * .26, r * .16, r * .08), '#7ae582', 0)
    person(cv, 0, r * .02, r * .00085 * 0.9, T, VERS[ver % len(VERS)] if ver else None, dict(larm=20, rarm=-20))
    q = skia.Path(); q.addArc(skia.Rect.MakeLTRB(-r * .8, -r * .8, r * .8, r * .8), 200, 50); cv.drawPath(q, stroke('#ffffff', r * .07, 200))
    if crack > 0:
        rnd = random.Random(ver + 7)
        for j in range(4):
            p = skia.Path(); x0, y0 = rnd.uniform(-r * .3, r * .3), rnd.uniform(-r * .3, r * .3); p.moveTo(x0, y0); a = rnd.random() * 6.3
            for _ in range(4):
                a += rnd.uniform(-.7, .7); x0 += math.cos(a) * r * .2 * crack; y0 += math.sin(a) * r * .2 * crack; p.lineTo(x0, y0)
            cv.drawPath(p, stroke(OUT, 14)); cv.drawPath(p, stroke('#ffffff', 6))
    cv.restore()

def choice(cv, T, t_in, x, y, num, label, c):
    k = eo_back(prog(T, t_in, t_in + .3))
    if k <= 0: return
    cv.save(); cv.translate(x, y); cv.scale(k, k)
    fs(cv, rr(-200, -70, 200, 70, 26), c, 8)
    fs(cv, circ(-140, 0, 44), '#ffffff', 6); draw_text(cv, str(num), -140, 22, 64, '#1b1b1f')
    draw_text(cv, label, 40, 28, 76, '#1b1b1f'); cv.restore()

def portal(cv, x, y, r, T):
    for i in range(5):
        rr_ = r * (1 - i * .17)
        cv.drawPath(circ(x, y, rr_), stroke(OUT, 22)); cv.drawPath(circ(x, y, rr_), stroke(['#9b5de5', '#4cc9f0', '#f15bb5', '#fee440', '#ffffff'][i], 12))
    for k in range(8):
        a = T * 3 + k * .785; cv.drawPath(circ(x + math.cos(a) * r * .55, y + math.sin(a) * r * .55, 10), fill('#ffffff'))

GEMS = ['#4cc9f0', '#7ae582', '#fee440', '#9b5de5', '#e63946', '#f4a261']
def gem(cv, x, y, s, c):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    fs(cv, poly([(0, -60), (46, -16), (30, 52), (-30, 52), (-46, -16)]), c, 8)
    cv.drawPath(poly([(-12, -40), (6, -40), (-4, 0)]), fill('#ffffff', 170)); cv.restore()

def branch_tree(cv, T, u, grow=True, crack=0.0):
    rnd = random.Random(4); segs = []
    def g(x, y, a, L, d, t0):
        if d > 4: segs.append(('tip', x, y, d, t0)); return
        x2, y2 = x + math.cos(a) * L, y + math.sin(a) * L; segs.append(('seg', x, y, x2, y2, d, t0))
        for s in (-1, 1): g(x2, y2, a + s * (.38 + rnd.random() * .25), L * .72, d + 1, t0 + .45)
    g(540, 1500, -math.pi / 2, 300, 0, 0)
    tips = []
    for sgm in segs:
        if sgm[0] == 'seg':
            _, x, y, x2, y2, d, t0 = sgm; k = eio(clamp((u - t0) / .5)) if grow else 1
            if k <= 0: continue
            xe, ye = x + (x2 - x) * k, y + (y2 - y) * k
            cv.drawLine(x, y, xe, ye, stroke(OUT, 34 - d * 5)); cv.drawLine(x, y, xe, ye, stroke('#7ae582' if d < 2 else '#9b5de5', 22 - d * 4))
        else: tips.append(sgm)
    for j, (_, x, y, d, t0) in enumerate(tips):
        k = eo_back(prog(u, t0, t0 + .35)) if grow else 1
        if k > 0:
            cv.save(); cv.translate(x, y); cv.scale(k, k); universe(cv, 0, 0, 46, UCOL[j % 5], T, j % 5, crack=crack, wob=6 * crack); cv.restore()

def tv(cv, T, u, lines, label):
    fs(cv, rr(90, 430, 990, 1130, 40), '#2b2d42', 10); fs(cv, rr(130, 470, 950, 1050, 20), '#14151f', 6)
    draw_text(cv, label, 540, 540, 54, '#e63946')
    for i, l in enumerate(lines):
        a = int(255 * clamp((u - .3 - i * .35) / .3)); draw_text(cv, l, 540, 680 + i * 105, 82, '#ffffff', a=a)
    fs(cv, rr(380, 1130, 700, 1180, 10), '#2b2d42', 8)

# ------------------------------------------------------------------ shots
def A0(cv, T, u, d):
    space(cv, T); universe(cv, 540, 860, 300, '#4cc9f0', T, 0, crack=prog(u, .4, 1.2))
    card(cv, T, LST[0] + max(.1, D[0] - 1.3), 'INCURSION', 360, '#e63946', '#ffffff', size=120)
def A1(cv, T, u, d):
    space(cv, T)
    pos = [(540, 760, 230), (220, 420, 120), (860, 440, 120), (220, 1180, 120), (860, 1180, 120)]
    for j, (x, y, r) in enumerate(pos):
        k = eo_back(prog(u, j * .45, j * .45 + .35))
        if k > 0: cv.save(); cv.translate(x, y); cv.scale(k, k); universe(cv, 0, 0, r, UCOL[j], T, j); cv.restore()
def A2(cv, T, u, d):
    space(cv, T); universe(cv, 300, 820, 200, UCOL[0], T, 0); universe(cv, 780, 820, 200, UCOL[1], T, 1)
    p = stroke('#ffffff', 8); p.setPathEffect(skia.DashPathEffect.Make([24, 18], T * 30)); cv.drawLine(540, 560, 540, 1080, p)
    card(cv, T, LST[2] + .1, 'THEY NEVER TOUCH', 360, '#7ae582', size=88)
def A3(cv, T, u, d):
    space(cv, T); f = eio(clamp(u / max(d, .1)))
    universe(cv, 300 + 70 * f, 820, 200, UCOL[0], T, 0, wob=10 * f); universe(cv, 780 - 70 * f, 820, 200, UCOL[1], T, 1, wob=10 * f)
    card(cv, T, LST[3] + .5, 'THE WALLS GET THIN', 360, '#fee440', size=88)
def A4(cv, T, u, d):
    space(cv, T); f = eio(clamp(u / 1.4))
    if u < 1.6:
        universe(cv, 370 + 120 * f, 820, 200, UCOL[0], T, 0, crack=f); universe(cv, 710 - 120 * f, 820, 200, UCOL[1], T, 1, crack=f)
    else:
        g = clamp((u - 1.6) / .5)
        cv.drawPath(circ(540, 820, 200 + 700 * g), fill('#ffffff', int(255 * (1 - g))))
        rnd = random.Random(2)
        for j in range(26):
            a = rnd.random() * 6.3; dd = (u - 1.6) * rnd.uniform(250, 600); x, y = 540 + math.cos(a) * dd, 820 + math.sin(a) * dd
            fs(cv, poly([(x, y - 22), (x + 20, y + 14), (x - 18, y + 10)]), UCOL[j % 5], 6)
        card(cv, T, LST[4] + 1.9, 'BOTH DESTROYED', 360, '#e63946', '#ffffff', size=100)
def A5(cv, T, u, d):
    space(cv, T); universe(cv, 540, 1060, 260, UCOL[0], T, 0, crack=1, wob=8)
    person(cv, 540, 760, .42, T, None, dict(mouth='o', eye_r=1.25, pupil=.6, brow=1, sweat=prog(u, .5, 1.5), larm=150, rarm=-150))
    card(cv, T, LST[5] + .1, 'MULTIVERSE OF MADNESS', 300, '#9b5de5', '#ffffff', size=76)
def A6(cv, T, u, d):
    space(cv, T)
    for j in range(5):
        a = j / 5 * 6.283 + T * .4; universe(cv, 540 + math.cos(a) * 300, 900 + math.sin(a) * 300, 110, UCOL[j], T, j, crack=.6, wob=6)
    card(cv, T, LST[6] + .5, 'DOOMSDAY', 900, '#e63946', '#ffffff', size=130)
def A7(cv, T, u, d):
    space(cv, T); person(cv, 540, 1560, .42, T, None, dict(larm=120, rarm=-120, mouth='grin', look=(0, -.5)))
    universe(cv, 250, 560, 150, UCOL[0], T, 0); universe(cv, 830, 560, 150, UCOL[1], T, 1)
    choice(cv, T, LST[7] + 1.6, 270, 880, 1, 'YOURS', '#4cc9f0'); choice(cv, T, LST[7] + 2.0, 810, 880, 2, 'THEIRS', '#f15bb5')
    card(cv, T, LST[7] + .1, 'FULL STORY ON OUR CHANNEL', 260, '#FFD23F', size=66)

def B0(cv, T, u, d):
    space(cv, T); universe(cv, 540, 600, 200, UCOL[0], T, 0, crack=prog(u, 1, 2), wob=6 * prog(u, 1, 2))
    person(cv, 540, 1380, .5, T, None, dict(mouth='o', eye_r=1.2, pupil=.6, brow=1, look=(0, -1), sweat=prog(u, .6, 1.6)))
    card(cv, T, LST[0] + .4, 'THE AVENGERS DID THIS?', 300, '#e63946', '#ffffff', size=76)
def B1(cv, T, u, d):
    space(cv, T); portal(cv, 540, 820, 300, T)
    for j, c in enumerate(GEMS):
        k = eo_back(prog(u, .6 + j * .3, .9 + j * .3))
        if k > 0: a = j / 6 * 6.283 - 1.57; gem(cv, 540 + math.cos(a) * 380, 820 + math.sin(a) * 380, k * .9, c)
    card(cv, T, LST[1] + .2, 'TIME TRAVEL', 300, '#4cc9f0', size=100)
def B2(cv, T, u, d):
    space(cv, T); rnd = random.Random(5)
    for j in range(14):
        x = 120 + (j % 5) * 210; y = 700 + (j // 5) * 330; k = eo_back(prog(u, .2 + j * .1, .5 + j * .1))
        if k > 0: cv.save(); cv.translate(x, y); cv.scale(k, k); person(cv, 0, 0, .26, T, VERS[j % 5] if j % 2 else None, dict(mouth='grin', larm=150, rarm=-150)); cv.restore()
    card(cv, T, LST[2] + .1, 'EVERYONE CAME BACK', 330, '#7ae582', size=88)
def B3(cv, T, u, d):
    space(cv, T); branch_tree(cv, T, u)
    card(cv, T, LST[3] + .6, 'A NEW BRANCH OF REALITY', 260, '#9b5de5', '#ffffff', size=76)
def B4(cv, T, u, d):
    dark_bg_ = F.dark_bg; dark_bg_(cv, '#f6d7a7', '#e9b872')
    fs(cv, rr(-20, 1200, 1100, 1960, 0), '#8ab17d', 0)
    fs(cv, rr(200, 760, 880, 1240, 10), '#f1faee'); fs(cv, poly([(150, 780), (540, 520), (930, 780)]), '#e76f51')
    fs(cv, rr(470, 1000, 610, 1240, 10), '#8b5e3c'); fs(cv, rr(260, 860, 400, 980, 10), '#a8dadc'); fs(cv, rr(680, 860, 820, 980, 10), '#a8dadc')
    person(cv, 360, 1420, .4, T, dict(skin='#f1c27d', hair='fringe', hair_c='#d9d9de', jacket='#457b9d', cuff='#2f5d7e', shirt='#ffffff', pants='#6b705c'), dict(mouth='grin'))
    person(cv, 720, 1420, .39, T, dict(skin='#f1c27d', hair='bun', hair_c='#d9d9de', jacket='#c8557a', cuff='#9c3d5d', shirt='#fbe3ea', pants='#5a4a6a'), dict(mouth='grin'))
    card(cv, T, LST[4] + .3, 'HE STAYED IN THE PAST', 330, '#FFD23F', size=86)
def B5(cv, T, u, d):
    space(cv, T); tv(cv, T, u, ["WE DIDN'T KNOW", 'THOSE CHOICES', 'WOULD HAVE', 'CONSEQUENCES.'], 'DOOMSDAY TRAILER')
def B6(cv, T, u, d):
    space(cv, T); branch_tree(cv, T, 5, grow=False, crack=prog(u, .8, 2.0))
    card(cv, T, LST[6] + 1.2, "NOW IT'S BREAKING", 260, '#e63946', '#ffffff', size=96)
def B7(cv, T, u, d):
    space(cv, T); portal(cv, 540, 700, 230, T)
    person(cv, 540, 1570, .4, T, None, dict(mouth='flat', look=(0, -1), brow=.6))
    choice(cv, T, LST[7] + 2.2, 270, 1040, 1, 'YES', '#7ae582'); choice(cv, T, LST[7] + 2.6, 810, 1040, 2, 'NO', '#e63946')
    card(cv, T, LST[7] + .1, 'FULL BREAKDOWN ON OUR CHANNEL', 260, '#FFD23F', size=62)
SC = {'A': [A0, A1, A2, A3, A4, A5, A6, A7], 'B': [B0, B1, B2, B3, B4, B5, B6, B7]}[KEY]

def frame(cv, T):
    cv.clear(col('#000000'))
    i = max([j for j in range(len(IDX)) if LST[j] - .1 <= T] or [0])
    nxt = LST[i + 1] - .1 if i + 1 < len(IDX) else DUR
    start = LST[i] - .1 if i else 0
    SC[i](cv, T, T - start, nxt - start)
    F.CAPS = CAPS; F.captions(cv, T)

def render(out, f0=0, f1=None):
    f1 = f1 or int(DUR * FPS); tmp = out.replace('.mp4', '.tmp.mp4')
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    surf = skia.Surface(W, H); cv = surf.getCanvas()
    for f in range(f0, f1):
        frame(cv, f / FPS); pr.stdin.write(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    pr.stdin.close()
    if pr.wait() == 0: os.replace(tmp, out)

def sheet(out):
    from PIL import Image
    ims = []
    for k in range(len(IDX)):
        s = skia.Surface(W, H); frame(s.getCanvas(), LST[k] + D[k] * .8)
        ims.append(Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3]).resize((270, 480)))
    sh = Image.new('RGB', (1080, 960))
    for i, im in enumerate(ims): sh.paste(im, ((i % 4) * 270, (i // 4) * 480))
    sh.save(out, quality=88)

if __name__ == '__main__':
    m = sys.argv[2]
    if m == 'sheet': sheet(sys.argv[3])
    elif m == 'render': render(sys.argv[3], *(int(x) for x in sys.argv[4:6]))
    elif m == 'info': print(DUR, int(DUR * FPS))
