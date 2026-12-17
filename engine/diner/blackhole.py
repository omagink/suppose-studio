"""What if you fell into a black hole - diner-style remake. Usage: sheet out.jpg | render out.mp4 [f0 f1]"""
import math, sys, os, json, subprocess, wave, random
ENG = '/home/claude/suppose-studio/engine/diner'
sys.path.insert(0, ENG)
import full as F
from full import (skia, W, H, FPS, OUT, col, clamp, lerp, prog, eo_cubic, eo_back, eio, fill, stroke, fs, rr, circ, oval, poly,
                  draw_text, sparkle, character, dark_bg, ANTON)
BH = '/home/claude/bh'
L = json.load(open(f'{BH}/lines.json')); WORDS = json.load(open(f'{BH}/words.json'))
def wlen(fn):
    w = wave.open(fn); return w.getnframes() / w.getframerate()
D = [wlen(f'{BH}/vo/{i:03d}.wav') for i in range(len(L))]
LST = []; t = 0.05
for i in range(len(L)): LST.append(t); t += D[i] + .12
DUR = t + .25

HL = {'black', 'hole?', 'feet', 'head.', 'noodle.', 'spaghettification.', 'weird', 'never', 'frozen', 'red.', 'normal.', 'blink.',
      'giant,', 'galaxy,', 'no', 'light', 'center.', 'hole?'}
CAPS = []
for i in range(len(L)):
    ws = WORDS[str(i)]; cur = []
    for k, (a, b, w) in enumerate(ws):
        cur.append((a, b, w))
        if len(cur) >= 3 or w[-1] in '.?!,' or k == len(ws) - 1:
            CAPS.append([LST[i] + cur[0][0], None, [(x[2].upper(), 1 if x[2].lower() in HL else 0) for x in cur]]); cur = []
for k in range(len(CAPS)):
    CAPS[k][1] = CAPS[k + 1][0] if k + 1 < len(CAPS) else DUR
CAPS = [tuple(c) for c in CAPS]

# ------------------------------------------------------------------ art
random.seed(3)
STARS = [(random.random() * W, random.random() * 1500, random.random() * 10 + 6, random.random() * 6.3) for _ in range(38)]
DOTS = [(random.random() * W, random.random() * H, random.random() * 3 + 2) for _ in range(160)]
def space(cv, T, tint=None):
    dark_bg(cv, '#262a52', '#10122a')
    for x, y, r in DOTS: cv.drawCircle(x, y, r, fill('#ffffff', 150))
    for x, y, r, ph in STARS:
        s = r * (0.8 + 0.25 * math.sin(T * 3 + ph)); sparkle(cv, x, y, s)

def black_hole(cv, x, y, R, T, lean=0.0):
    cv.save(); cv.translate(x, y); cv.rotate(lean)
    for i, (c, k) in enumerate((('#ff9f1c', 1.75), ('#ffbf69', 1.5), ('#fff3b0', 1.28))):
        fs(cv, circ(0, 0, R * k), c, 7 if i == 0 else 5)
    def disk(back):
        rect = skia.Rect.MakeLTRB(-R * 2.25, -R * .55, R * 2.25, R * .55)
        p = skia.Path(); p.addArc(rect, 180 if back else 0, 180)
        cv.drawPath(p, stroke(OUT, R * .42 + 14)); cv.drawPath(p, stroke('#f77f00', R * .42))
        cv.drawPath(p, stroke('#fcbf49', R * .16))
        for k in range(6):
            a0 = (T * 70 + k * 60) % 360
            if (back and 180 <= a0 < 345) or (not back and 0 <= a0 < 165):
                q = skia.Path(); q.addArc(rect, a0, 14); cv.drawPath(q, stroke('#ffffff', R * .07))
    disk(True)
    fs(cv, circ(0, 0, R), '#08080c', 9)
    cv.drawPath(circ(0, 0, R * 1.07), stroke('#fff3b0', 6))
    disk(False)
    cv.restore()

ASTRO = dict(skin=F.SKIN, hair='curly', hair_c=F.HAIR, jacket='#f1f3f7', cuff='#c9d1de', shirt='#dfe5ee', pants='#f1f3f7')
def astronaut(cv, x, y, s, T, st=None, rot=0.0, sx=1.0, sy=1.0, red=0.0, alpha=255):
    st = dict(dict(larm=20, rarm=-20, look=(0, 0), brow=0, mouth='o', blink=0, eye_r=1.1, pupil=.8, sweat=0, tilt=0), **(st or {}))
    style = dict(ASTRO)
    if red > 0:
        r = lambda a, b: '#%02x%02x%02x' % tuple(int(lerp(int(a[i:i+2], 16), int(b[i:i+2], 16), red)) for i in (1, 3, 5))
        style.update(jacket=r('#f1f3f7', '#e63946'), pants=r('#f1f3f7', '#e63946'), cuff=r('#c9d1de', '#9d0208'))
    if alpha < 255: cv.saveLayerAlpha(None, int(alpha))
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(s * sx, s * sy); cv.translate(0, 500)
    fs(cv, rr(-130, -720, 130, -360, 40), '#b8c2d1')                   # backpack
    character(cv, T, st, style)
    fs(cv, rr(-60, -560, 60, -470, 14), '#4cc9f0', 6)                   # chest panel
    cv.drawPath(circ(-22, -515, 12), fill('#e63946')); cv.drawPath(circ(22, -515, 12), fill('#2a9d8f'))
    hp = circ(0, -850, 245); cv.drawPath(hp, fill('#bde0fe', 70)); cv.drawPath(hp, stroke(OUT, 10))
    q = skia.Path(); q.addArc(skia.Rect.MakeLTRB(-200, -1050, 200, -650), 200, 60); cv.drawPath(q, stroke('#ffffff', 16, 200))
    cv.restore()
    if alpha < 255: cv.restore()

def arrow(cv, x, y, L, w, c):
    fs(cv, rr(x - w / 2, y, x + w / 2, y + L, w / 2), c, 6)
    fs(cv, poly([(x - w * 1.5, y + L - 10), (x + w * 1.5, y + L - 10), (x, y + L + w * 1.7)]), c, 6)

def card(cv, T, t_in, text, y, c='#FFD23F', tc='#1b1b1f', size=92, rot=-2):
    k = eo_back(prog(T, t_in, t_in + .3))
    if k <= 0: return
    w = F.text_w(text, size) + 90
    cv.save(); cv.translate(540, y); cv.scale(k, k); cv.rotate(rot)
    fs(cv, rr(-w / 2, -size * .9, w / 2, size * .45, 22), c, 8)
    draw_text(cv, text, 0, size * .2, size, tc); cv.restore()

def clock(cv, x, y, r, ang, c='#ffffff'):
    fs(cv, circ(x, y, r), c, 9)
    for k in range(12):
        a = k / 12 * 6.283; cv.drawLine(x + math.cos(a) * r * .78, y + math.sin(a) * r * .78, x + math.cos(a) * r * .9, y + math.sin(a) * r * .9, stroke(OUT, 7))
    cv.drawLine(x, y, x + math.cos(ang - 1.57) * r * .7, y + math.sin(ang - 1.57) * r * .7, stroke('#e63946', 12))
    fs(cv, circ(x, y, 12), OUT, 0)

def rocket(cv, x, y, s, T):
    cv.save(); cv.translate(x, y + math.sin(T * 2) * 8); cv.scale(s, s); cv.rotate(-12)
    flame = 40 + 15 * math.sin(T * 25)
    fs(cv, poly([(-50, 150), (50, 150), (0, 150 + flame * 2)]), '#ff9f1c', 6)
    fs(cv, rr(-90, -170, 90, 160, 80), '#f1f3f7')
    fs(cv, poly([(-90, 60), (-150, 160), (-90, 150)]), '#e63946'); fs(cv, poly([(90, 60), (150, 160), (90, 150)]), '#e63946')
    fs(cv, poly([(-70, -140), (0, -260), (70, -140)]), '#e63946')
    fs(cv, circ(0, -30, 62), '#8fd3ff', 8)
    # friend's face in porthole
    fs(cv, circ(0, -20, 44), '#e0a98a', 5)
    for sx in (-1, 1): fs(cv, oval(sx * 16, -28, 9, 12), '#ffffff', 3); cv.drawPath(circ(sx * 16 + 3, -26, 5), fill('#1b1b1f'))
    p = skia.Path(); p.moveTo(-14, 0); p.quadTo(0, 10, 14, 0); cv.drawPath(p, stroke(OUT, 4))
    cv.restore()

def noodle(cv, x, y0, y1, T):
    p = skia.Path(); p.moveTo(x, y0); n = 40
    for i in range(1, n + 1):
        yy = y0 + (y1 - y0) * i / n; p.lineTo(x + math.sin(i * .55 + T * 5) * 34 * (i / n), yy)
    cv.drawPath(p, stroke(OUT, 54)); cv.drawPath(p, stroke('#f1f3f7', 38)); cv.drawPath(p, stroke('#ffffff', 10, 160))

def zoom(cv, s, cx=540, cy=960):
    cv.translate(cx, cy); cv.scale(s, s); cv.translate(-cx, -cy)

# ------------------------------------------------------------------ scenes (u = time since line start)
def s0(cv, T, u, d):
    space(cv, T); cv.save(); zoom(cv, 1 + .08 * u / d)
    black_hole(cv, 540, 1180, 190, T)
    f = eio(clamp(u / max(d, .1)))
    astronaut(cv, 300 + 160 * f, 420 + 260 * f, .5 - .1 * f, T, dict(larm=40 + 20 * math.sin(T * 4), rarm=-40 - 20 * math.sin(T * 4)), rot=-25 + u * 22)
    cv.restore()
def s1(cv, T, u, d):
    space(cv, T); black_hole(cv, 540, 2280, 420, T)
    astronaut(cv, 540, 820, .62, T, dict(larm=160, rarm=-160, brow=.8, look=(0, 1), sweat=prog(u, .8, 2)))
    if u > .7: arrow(cv, 830, 520, 90, 30, '#ffffff'); draw_text(cv, 'HEAD', 830, 500, 64, '#ffffff', outline=OUT, ow=12)
    if u > 1.3: arrow(cv, 830, 1000, 300, 52, '#e63946'); draw_text(cv, 'FEET', 830, 980, 76, '#e63946', outline=OUT, ow=12)
def s2(cv, T, u, d):
    space(cv, T); black_hole(cv, 540, 2280, 420, T)
    f = eio(clamp(u / max(d - .3, .1)))
    astronaut(cv, 540, 900 + 60 * f, .6, T, dict(larm=170, rarm=-170, brow=1, look=(0, 1), sweat=1, eye_r=1.25, pupil=.6), sx=1 - .55 * f, sy=1 + .95 * f)
    card(cv, T, LST[2] + .2, 'STRETCHED', 1250, '#FFD23F', rot=3)
def s3(cv, T, u, d):
    space(cv, T); black_hole(cv, 540, 2280, 420, T)
    noodle(cv, 540, 640, 1360, T)
    cv.save(); cv.translate(540, 600); cv.scale(.32, .32)
    hp = circ(0, 0, 245); fs(cv, circ(0, 10, 170), F.SKIN, 6); cv.drawPath(hp, fill('#bde0fe', 70)); cv.drawPath(hp, stroke(OUT, 12))
    for sx in (-1, 1): fs(cv, oval(sx * 64, 0, 44, 56), '#ffffff', 7); cv.drawPath(circ(sx * 64, 6, 22), fill('#1b1b1f'))
    fs(cv, oval(0, 110, 26, 34), '#7a2632', 7); cv.restore()
    card(cv, T, LST[3] + .3, 'SPAGHETTIFICATION', 330, '#FFD23F', size=84)
def s4(cv, T, u, d):
    space(cv, T); black_hole(cv, 640, 1250, 230, T)
    rocket(cv, 230, 470, .9, T)
    if u > .4: draw_text(cv, 'YOUR FRIEND', 250, 760, 64, '#8fd3ff', outline=OUT, ow=12)
    p = stroke('#8fd3ff', 8); p.setPathEffect(skia.DashPathEffect.Make([26, 20], -T * 60)); cv.drawLine(300, 560, 520, 900, p)
    astronaut(cv, 560, 1000, .26, T, dict(larm=60, rarm=-60), rot=20)
    if u > 1.0: draw_text(cv, 'YOU', 800, 980, 72, '#ffffff', outline=OUT, ow=12)
def s5(cv, T, u, d):
    space(cv, T); black_hole(cv, 540, 1250, 300, T)
    f = clamp(u / max(d, .1))
    astronaut(cv, 540, 860, .36, T, dict(larm=40, rarm=-40, mouth='flat', blink=0), rot=8, red=f, alpha=255 * (1 - .55 * f))
    clock(cv, 540, 470, 120, 6.283 * .55 * (1 - math.exp(-u * 1.4)))
    card(cv, T, LST[5] + .1, "FRIEND'S VIEW: YOU FREEZE", 260, '#8fd3ff', size=70)
def s6(cv, T, u, d):
    space(cv, T); black_hole(cv, 540, 1250, 300, T)
    f = eio(clamp((u - 1.4) / 1.6))
    astronaut(cv, 540, 860 + 380 * f, .36 * (1 - .85 * f), T, dict(larm=-120 + 25 * math.sin(T * 9), rarm=-20, mouth='grin'), rot=8 + 50 * f, alpha=255 * (1 - f * .9))
    clock(cv, 540, 470, 120, u * 6.283 * .8, '#b8f2c6')
    card(cv, T, LST[6] + .1, 'YOUR VIEW: TOTALLY NORMAL', 260, '#7ae582', size=70)
def s7(cv, T, u, d):
    space(cv, T)
    k1 = eo_back(prog(u, 0, .35)); k2 = eo_back(prog(u, 1.4, 1.8))
    if k1 > 0:
        cv.save(); cv.translate(240, 420); cv.scale(k1, k1); black_hole(cv, 0, 0, 70, T); cv.restore()
        draw_text(cv, 'SMALL ONE', 240, 600, 60, '#ffffff', outline=OUT, ow=11)
    if k2 > 0:
        cv.save(); cv.translate(640, 940); cv.scale(k2, k2); black_hole(cv, 0, 0, 190, T); cv.restore()
        card(cv, T, LST[7] + 1.6, 'SAGITTARIUS A*', 1250, '#FFD23F', size=76, rot=2)
        draw_text(cv, '4 MILLION SUNS', 640, 1345, 58, '#ffffff', outline=OUT, ow=11)
    astronaut(cv, 830, 560, .2, T, dict(larm=60, rarm=-130, mouth='grin'), rot=-10)
def s8(cv, T, u, d):
    space(cv, T); black_hole(cv, 540, 1150, 270, T)
    for i in range(6):
        kk = eio(clamp((u - i * .15) / 1.3))
        y0 = 380 + i * 110
        p = skia.Path(); p.moveTo(-40, y0); p.quadTo(380, y0 + 160, 540, 1150)
        m = skia.PathMeasure(p, False); seg = skia.Path(); m.getSegment(0, m.getLength() * kk, seg, True)
        cv.drawPath(seg, stroke(OUT, 26)); cv.drawPath(seg, stroke('#ffe66d', 14))
    card(cv, T, LST[8] + 1.6, 'NOT EVEN LIGHT ESCAPES', 300, '#e63946', '#ffffff', size=78)
def s9(cv, T, u, d):
    z = 1 + 4.0 * eio(clamp(u / max(d - 1.0, .1)))
    space(cv, T); cv.save(); zoom(cv, z, 540, 1180); black_hole(cv, 540, 1180, 190, T); cv.restore()
    if z > 2.6:
        k = eo_back(prog(z, 2.6, 3.4)); cv.save(); cv.translate(540, 1000); cv.scale(k, k)
        draw_text(cv, '???', 0, 0, 260, '#FFD23F', outline=OUT, ow=16); cv.restore()
SC = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]

def frame(cv, T):
    cv.clear(col('#000000'))
    i = max([j for j in range(len(L)) if LST[j] - .1 <= T] or [0])
    if i == len(L) - 1 and T > DUR - .6:
        s0(cv, T, 0.0, D[0])          # last frames match the first frame -> loop
    else:
        nxt = LST[i + 1] - .1 if i + 1 < len(L) else DUR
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
    for i in range(len(L)):
        s = skia.Surface(W, H); frame(s.getCanvas(), LST[i] + D[i] * .75)
        ims.append(Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3]).resize((270, 480)))
    sh = Image.new('RGB', (1350, 960))
    for i, im in enumerate(ims): sh.paste(im, ((i % 5) * 270, (i // 5) * 480))
    sh.save(out, quality=88)

if __name__ == '__main__':
    if sys.argv[1] == 'sheet': sheet(sys.argv[2])
    elif sys.argv[1] == 'render': render(sys.argv[2], *(int(x) for x in sys.argv[3:5]))
