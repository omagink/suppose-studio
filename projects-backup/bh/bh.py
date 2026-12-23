import os, sys, json, math, random, subprocess, wave
import skia
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'helpers.py')).read())
HERE = os.path.dirname(os.path.abspath(__file__))
random.seed(5)
STARS = [(random.random() * W, random.random() * H, random.random() ** 3 * 2.4 + .4, random.random() * 6.28) for _ in range(650)]
def make_bg():
    s = skia.Surface(W, H); c = s.getCanvas(); c.drawPaint(paint(0xFF03040B))
    for (x, y, r, cc, a) in [(200, 300, 500, 0xFF2A1050, .5), (900, 1500, 600, 0xFF0A2A50, .45), (800, 500, 350, 0xFF501A2A, .3)]:
        c.drawCircle(x, y, r, paint(cc, a, blur=r * .55))
    return s.makeImageSnapshot()
BG = make_bg()
def bg(c, T, zoom=1., cx=W / 2, cy=H / 2):
    c.save(); c.translate(cx, cy); c.scale(zoom, zoom); c.translate(-cx, -cy)
    c.drawImage(BG, 0, 0)
    for (x, y, r, ph) in STARS:
        c.drawCircle(x, y, r, paint(0xFFFFFFFF, .35 + .35 * math.sin(T * 1.7 + ph)))
    c.restore()

DISK = [0xFFFFF4D6, 0xFFFFC46B, 0xFFFF8A3D, 0xFFE0482A, 0xFF8A1E1E]
def black_hole(c, cx, cy, R, T, tilt=.28):
    # outer glow
    c.drawCircle(cx, cy, R * 2.4, paint(0xFFFF8A3D, .18, blur=R * .9))
    def disk(back):
        for i in range(26):
            rr = R * (1.35 + i * .055)
            colr = DISK[min(4, i // 6)]
            a = .9 - i * .028
            rect = skia.Rect.MakeLTRB(cx - rr * 1.55, cy - rr * tilt, cx + rr * 1.55, cy + rr * tilt)
            start = 180 if back else 0
            p = paint(colr, max(.05, a), stroke=R * .05)
            c.drawArc(rect, start, 180, False, p)
            # streaks
            for k in range(3):
                ang = (T * (60 - i * 1.5) + k * 120 + i * 37) % 360
                if (back and 180 <= ang <= 360) or (not back and 0 <= ang <= 180):
                    c.drawArc(rect, ang, 18, False, paint(0xFFFFFFFF, .45 * a, stroke=R * .03))
    disk(True)
    # lensed upper arc (light bent over the top)
    for i in range(10):
        rr = R * (1.12 + i * .045)
        c.drawArc(skia.Rect.MakeLTRB(cx - rr, cy - rr, cx + rr, cy + rr), 180, 180, False, paint(DISK[min(4, i // 2)], .75 - i * .06, stroke=R * .045))
    c.drawCircle(cx, cy, R * 1.04, paint(0xFFFFE6B0, .9, stroke=R * .035, blur=R * .02))
    c.drawCircle(cx, cy, R, paint(0xFF000000))
    disk(False)

def astronaut(c, x, y, s, rot=0., sx=1., sy=1., red=0., a=1.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * sx, s * sy)
    suit = 0xFFF2F2F2
    if red > 0:
        r0 = int(242 * (1 - red) + 230 * red); g0 = int(242 * (1 - red) + 60 * red); b0 = int(242 * (1 - red) + 40 * red)
        suit = 0xFF000000 | (r0 << 16) | (g0 << 8) | b0
    dark = 0xFF9AA3B5
    c.saveLayerAlpha(None, int(255 * clamp(a)))
    rrect(c, -46, -40, 92, 46, 16, 0xFFB7BECC)                    # backpack hint
    for side in (-1, 1):                                          # legs
        c.drawRoundRect(skia.Rect.MakeXYWH(side * 22 - 15, 40, 30, 95), 14, 14, paint(suit))
        c.drawRoundRect(skia.Rect.MakeXYWH(side * 22 - 17, 118, 34, 26), 10, 10, paint(dark))
        c.drawRoundRect(skia.Rect.MakeXYWH(side * 62 - 13, -20, 26, 85), 12, 12, paint(suit))  # arms
        c.drawCircle(side * 62, 70, 14, paint(dark))
    rrect(c, -50, -40, 100, 100, 30, suit)                       # torso
    rrect(c, -26, -10, 52, 34, 8, 0xFF4FD6FF)                    # chest panel
    c.drawCircle(-12, 7, 5, paint(RED)); c.drawCircle(4, 7, 5, paint(GREEN))
    c.drawCircle(0, -82, 52, paint(suit))                         # helmet
    c.drawOval(skia.Rect.MakeXYWH(-38, -110, 76, 56), paint(0xFFE0A23A))
    c.drawOval(skia.Rect.MakeXYWH(-26, -104, 30, 18), paint(0xFFFFFFFF, .55))
    c.restore(); c.restore()

def arrow(c, x, y, L, w, colr, a=1.):
    c.drawLine(x, y, x, y + L, paint(colr, a, stroke=w))
    pth = skia.Path(); pth.moveTo(x - w * 1.6, y + L - 4); pth.lineTo(x + w * 1.6, y + L - 4); pth.lineTo(x, y + L + w * 2.2); pth.close()
    c.drawPath(pth, paint(colr, a))

def clock(c, x, y, r, ang, colr=WHITE, a=1.):
    c.drawCircle(x, y, r, paint(0xFF10162E, .9 * a)); c.drawCircle(x, y, r, paint(colr, a, stroke=6))
    for k in range(12):
        q = k / 12 * 6.283; c.drawLine(x + math.cos(q) * r * .82, y + math.sin(q) * r * .82, x + math.cos(q) * r * .93, y + math.sin(q) * r * .93, paint(colr, a, stroke=4))
    c.drawLine(x, y, x + math.cos(ang - 1.57) * r * .75, y + math.sin(ang - 1.57) * r * .75, paint(RED, a, stroke=7))
    c.drawCircle(x, y, 8, paint(colr, a))

def ship(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawOval(skia.Rect.MakeXYWH(-90, -36, 180, 72), paint(0xFFCBD3E0)); c.drawCircle(30, -4, 18, paint(0xFF4FD6FF))
    pth = skia.Path(); pth.moveTo(-90, 0); pth.lineTo(-130, -30); pth.lineTo(-130, 30); pth.close(); c.drawPath(pth, paint(0xFF9AA3B5))
    c.drawCircle(-140, 0, 16, paint(ORANGE, .8, blur=8))
    c.restore()

def label(c, s, y, colr=WHITE, a=1., size=92):
    text(c, s, W / 2, y, fit(s, size, W - 120), colr, a)

# ------------------------------------------------------------------ shots
HX, HY = W / 2, 1020
def shot(c, k, u, d, T):
    if k == 0 or k == 10:
        z = 1 + .25 * ease(u / max(d, 1))
        bg(c, T, z); c.save(); c.translate(HX, HY); c.scale(z, z); c.translate(-HX, -HY)
        black_hole(c, HX, HY, 210, T)
        f = ease(u / max(d, 1))
        astronaut(c, HX - 250 + 180 * f, 380 + 360 * f, .9 - .25 * f, rot=u * .9)
        c.restore()
    elif k == 1:
        bg(c, T)
        black_hole(c, HX, H + 430, 380, T)
        ax, ay = HX, 800 + 20 * math.sin(u * 2)
        astronaut(c, ax, ay, 1.7, rot=math.pi)
        a1 = clamp((u - .6) / .4); a2 = clamp((u - 1.2) / .4)
        arrow(c, ax - 230, ay - 160, 80, 12, WHITE, a1); text(c, 'HEAD', ax - 230, ay - 190, 44, WHITE, a1)
        arrow(c, ax + 230, ay + 40, 300, 22, RED, a2); text(c, 'FEET', ax + 230, ay + 10, 44, RED, a2)
        label(c, 'FEET GET PULLED HARDER', 330, GOLD, clamp((u - .3) / .4), 76)
    elif k == 2:
        bg(c, T)
        black_hole(c, HX, H + 430, 380, T)
        f = ease(u / max(d - .5, 1))
        astronaut(c, HX, 950 + 60 * f, 1.5, rot=math.pi, sx=1 - .7 * f, sy=1 + 2.3 * f)
        label(c, 'STRETCHED', 330, GOLD, clamp(u / .4), 110)
    elif k == 3:
        bg(c, T)
        black_hole(c, HX, H + 430, 380, T)
        pth = skia.Path(); pth.moveTo(HX, 560)
        for i in range(1, 60):
            yy = 560 + i * 16; pth.lineTo(HX + math.sin(i * .5 + u * 6) * 40 * (i / 60), yy)
        c.drawPath(pth, paint(0xFFF2E6C8, 1, stroke=26)); c.drawPath(pth, paint(0xFFFFFFFF, .5, stroke=8))
        k2 = back(u / .5)
        c.save(); c.translate(W / 2, 400); c.scale(k2, k2); text(c, 'SPAGHETTI-', 0, -40, 120, GOLD); text(c, 'FICATION', 0, 90, 130, GOLD); c.restore()
    elif k == 4:
        bg(c, T)
        black_hole(c, 700, 1250, 260, T)
        ship(c, 260, 430, 1.1)
        text(c, 'YOUR FRIEND', 260, 560, 52, CYAN, clamp(u / .4))
        ax, ay = 520, 1000
        astronaut(c, ax, ay, .55, rot=.4)
        c.save(); eff = skia.DashPathEffect.Make([24, 18], u * 40)
        p = paint(CYAN, .7, stroke=5); p.setPathEffect(eff); c.drawLine(300, 470, ax, ay - 40, p); c.restore()
        text(c, 'YOU', ax - 140, ay + 20, 56, WHITE, clamp((u - .5) / .4))
    elif k == 5:
        bg(c, T)
        black_hole(c, HX, 1180, 330, T)
        f = ease(u / max(d, 1))
        astronaut(c, HX, 1180 - 330 * 1.2 - 40, .9 - .1 * f, rot=.15, red=f, a=1 - .6 * f)
        slow = 1 / (1 + 6 * u)
        clock(c, HX, 420, 130, 6.283 * (1 - math.exp(-u * 1.2)) * .6, WHITE)
        label(c, "FRIEND'S VIEW: YOU FREEZE", 230, CYAN, clamp(u / .4), 70)
    elif k == 6:
        bg(c, T)
        black_hole(c, HX, 1180, 330, T)
        f = ease((u - .8) / 1.6)
        astronaut(c, HX, 1180 - 400 + 420 * f, .8 * (1 - .9 * f), rot=.2 + f, a=1 - f)
        clock(c, HX, 420, 130, u * 6.283 * .9, GREEN)
        label(c, 'YOUR VIEW: NORMAL TIME', 230, GREEN, clamp(u / .4), 70)
    elif k == 7:
        bg(c, T)
        a1 = clamp(u / .4); a2 = clamp((u - 1.2) / .5)
        c.saveLayerAlpha(None, int(255 * a1)); black_hole(c, 250, 560, 70, T); c.restore()
        text(c, 'SMALL', 250, 700, 52, WHITE, a1)
        text(c, 'STRETCHED EARLY', 250, 750, 36, DIM, a1, bold=False)
        c.saveLayerAlpha(None, int(255 * a2)); black_hole(c, 720, 1000, 200, T); c.restore()
        text(c, 'SAGITTARIUS A*', 720, 1330, 64, GOLD, a2)
        text(c, '4 MILLION SUNS', 720, 1400, 50, WHITE, a2)
        label(c, 'GIANT = YOU BARELY NOTICE', 300, WHITE, clamp((u - 2) / .4), 66)
    elif k == 8:
        bg(c, T)
        black_hole(c, HX, 1050, 300, T)
        for i in range(9):
            y0 = 520 + i * 70; kk = ease((u - i * .12) / 1.6)
            pth = skia.Path(); pth.moveTo(-20, y0)
            ex = HX; ey = 1050
            pth.quadTo(HX - 150, y0 + (1050 - y0) * .2, ex, ey)
            meas = skia.PathMeasure(pth, False); L = meas.getLength(); seg = skia.Path(); meas.getSegment(0, L * kk, seg, True)
            c.drawPath(seg, paint(0xFFFFF4A0, .85, stroke=6))
        label(c, 'NOT EVEN LIGHT', 300, GOLD, clamp(u / .4), 110)
        label(c, 'ESCAPES', 420, RED, clamp((u - .4) / .4), 120)
    elif k == 9:
        z = 1 + 3.5 * ease(u / max(d - 1.2, 1))
        bg(c, T, z)
        c.save(); c.translate(HX, HY); c.scale(z, z); c.translate(-HX, -HY); black_hole(c, HX, HY, 210, T); c.restore()
        if z > 2.5: text(c, '???', W / 2, HY + 40, 200, WHITE, clamp((z - 2.5) / .8))

# ------------------------------------------------------------------ timing + captions
L = json.load(open(os.path.join(HERE, 'lines.json')))
def wlen(fn):
    w = wave.open(fn); return w.getnframes() / w.getframerate()
D = [wlen(os.path.join(HERE, 'vo', f'{i:03d}.wav')) if os.path.exists(os.path.join(HERE, 'vo', f'{i:03d}.wav')) else 3.0 for i in range(len(L))]
LST = []; t = 0.05
for i in range(len(L)):
    LST.append(t); t += D[i] + .12
TOTAL = t + .25
WORDS = json.load(open(os.path.join(HERE, 'words.json'))) if os.path.exists(os.path.join(HERE, 'words.json')) else {}
def caption(c, T):
    i = max([j for j in range(len(L)) if LST[j] <= T] or [0])
    if str(i) in WORDS: ws = [(a + LST[i], b + LST[i], w) for a, b, w in WORDS[str(i)]]
    else:
        toks = L[i]['t'].split(); n = len(toks); ws = [(LST[i] + D[i] * q / n, LST[i] + D[i] * (q + 1) / n, w) for q, w in enumerate(toks)]
    chunks = []; cur = []
    for w in ws:
        cur.append(w)
        if len(cur) >= 3 or w[2][-1] in '.?!,': chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    ch = None
    for k, cc in enumerate(chunks):
        end = chunks[k + 1][0][0] if k + 1 < len(chunks) else cc[-1][1] + .3
        if cc[0][0] - .05 <= T < end: ch = cc; break
    if not ch: return
    fs = 88; words = [w.upper() for _, _, w in ch]
    full = ' '.join(words); size = fit(full, fs, W - 100); wd = tw(full, size)
    x = W / 2 - wd / 2; y = 1620
    for (a, b, w), wu in zip(ch, words):
        f = font(size); xx = x
        outline = paint(0xFF000000, 1, stroke=16); outline.setStrokeJoin(skia.Paint.kRound_Join)
        c.drawString(wu, xx, y, f, outline)
        c.drawString(wu, xx, y, f, paint(GOLD if a - .02 <= T < b + .05 else WHITE))
        x += tw(wu + ' ', size)

def frame(c, T):
    i = max([j for j in range(len(L)) if LST[j] - .08 <= T] or [0])
    u = T - (LST[i] - .08 if i else 0); d = (LST[i + 1] - .08 if i + 1 < len(L) else TOTAL) - (LST[i] - .08 if i else 0)
    c.clear(0xFF000000)
    k = i
    if i == len(L) - 1 and T > TOTAL - .9:   # loop tail = first frame of shot 0
        shot(c, 0, 0, 1, T)
    else:
        shot(c, k, u, d, T)
    caption(c, T)

def render(out):
    surf = skia.Surface(W, H); tmp = out + '.tmp.mp4'
    pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for f in range(int(TOTAL * FPS)):
        frame(surf.getCanvas(), f / FPS)
        pr.stdin.write(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    pr.stdin.close(); pr.wait()
    if pr.returncode == 0: os.replace(tmp, out)

def sheet(out):
    from PIL import Image
    ims = []
    for i in range(len(L)):
        T = LST[i] + D[i] * .7
        s = skia.Surface(W, H); frame(s.getCanvas(), T)
        ims.append(Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3]).resize((270, 480)))
    sh = Image.new('RGB', (270 * 5, 480 * 2))
    for i, im in enumerate(ims): sh.paste(im, ((i % 5) * 270, (i // 5) * 480))
    sh.save(out, quality=88)

if __name__ == '__main__':
    if sys.argv[1] == 'sheet': sheet(sys.argv[2])
    elif sys.argv[1] == 'render': render(sys.argv[2])
    elif sys.argv[1] == 'info': print(TOTAL)
