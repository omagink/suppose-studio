"""Shared long-form framework: timing, shot dispatch, captions, chapter tags, render, sheet.
A video module sets V = Video(dir, shots, scenes, chapters, capfix) and calls V.main()."""
import sys, os, json, wave, subprocess, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

def wlen(fn):
    w = wave.open(fn); return w.getnframes() / w.getframerate()

# ---------------------------------------------------------------- extra primitives
def person(cv, T, x, y, s, label=None, style=None, pose=None, lc=GOLD, flip=False, a=255, lie=0.0):
    st = dict(larm=10, rarm=-10, look=(0, 0), brow=0, mouth='smile', blink=0, eye_r=1.0, pupil=1.0, sweat=0, tilt=0)
    st.update(pose or {})
    ph = (T + x * .001) % 6.0
    if 2.0 <= ph < 2.14 and 'blink' not in (pose or {}): st['blink'] = 1 - abs((ph - 2.0) / .07 - 1)
    if a < 255: cv.saveLayerAlpha(None, int(a))
    cv.save(); cv.translate(x, y)
    if lie: cv.rotate(-90 * lie)
    cv.scale(-s if flip else s, s); character(cv, T, st, style); cv.restore()
    if label and not lie: draw_text(cv, label, x, y - 1075 * s, max(34, 56 * s), lc, outline=OUT, ow=10)
    if a < 255: cv.restore()

def pop(T, t_in, dur=.35):
    return eo_back(prog(T, t_in, t_in + dur))

def bigtext(cv, T, t_in, text, x, y, size=110, c='#ffffff', oc=OUT):
    k = pop(T, t_in)
    if k <= 0: return
    cv.save(); cv.translate(x, y); cv.scale(k, k); draw_text(cv, text, 0, 0, size, c, outline=oc, ow=max(10, size // 7)); cv.restore()

def xmark(cv, T, t_in, x, y, s=1.0):
    k = prog(T, t_in, t_in + .25)
    if k <= 0: return
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    cv.drawLine(-90, -90, -90 + 180 * k, -90 + 180 * k, stroke(OUT, 44)); cv.drawLine(-90, -90, -90 + 180 * k, -90 + 180 * k, stroke(RED, 28))
    if k > .5:
        k2 = (k - .5) * 2
        cv.drawLine(90, -90, 90 - 180 * k2, -90 + 180 * k2, stroke(OUT, 44)); cv.drawLine(90, -90, 90 - 180 * k2, -90 + 180 * k2, stroke(RED, 28))
    cv.restore()

def flash(cv, T, t0, dur=.5, c='#ffffff'):
    k = prog(T, t0, t0 + dur)
    if 0 < k < 1: cv.drawRect(skia.Rect.MakeWH(W, H), fill(c, int(255 * (1 - k))))

def clock(cv, T, x, y, r, hh, mm, label=None):
    fs(cv, circ(x, y, r), '#fffaf0', 10)
    for k in range(12):
        a = k / 12 * 6.283; cv.drawLine(x + math.sin(a) * r * .8, y - math.cos(a) * r * .8, x + math.sin(a) * r * .9, y - math.cos(a) * r * .9, stroke(OUT, 8))
    ah = (hh % 12 + mm / 60) / 12 * 6.283; am = mm / 60 * 6.283
    cv.drawLine(x, y, x + math.sin(ah) * r * .5, y - math.cos(ah) * r * .5, stroke(OUT, 16))
    cv.drawLine(x, y, x + math.sin(am) * r * .75, y - math.cos(am) * r * .75, stroke(RED, 10)); cv.drawPath(circ(x, y, 12), fill(OUT))
    if label: draw_text(cv, label, x, y + r + 70, 64, GOLD, outline=OUT, ow=11)

def meter(cv, T, t_in, x, y, w, frac, label, c=RED):
    k = eo_cubic(prog(T, t_in, t_in + 1.2))
    fs(cv, rr(x, y, x + w, y + 70, 35), '#2b2d42', 8)
    if k * frac > .01: cv.drawPath(rr(x + 8, y + 8, x + 8 + (w - 16) * frac * k, y + 62, 27), fill(c))
    draw_text(cv, label, x + w / 2, y - 25, 56, '#ffffff', outline=OUT, ow=10)

def thought(cv, T, x, y, r, t_in=0.0):
    k = pop(T, t_in, .4)
    if k <= 0: return
    for j, (dx, dy, rr_) in enumerate(((-r * .9, r * 1.3, r * .12), (-r * .6, r * 1.05, r * .18))):
        fs(cv, circ(x + dx, y + dy, rr_ * k), '#ffffff', 7)
    fs(cv, oval(x, y, r * 1.35 * k, r * k), '#ffffff', 9)

def zzz(cv, T, x, y, s=1.0):
    for k in range(3):
        ph = (T * .8 + k / 3) % 1
        draw_text(cv, 'Z', x + ph * 120 * s + k * 10, y - ph * 200 * s, (40 + 30 * ph) * s, '#ffffff', outline=OUT, ow=8, a=int(255 * (1 - ph)))

# ---------------------------------------------------------------- framework
class Video:
    def __init__(self, here, shots, scenes, chapters, capfix=None, gap=.14, chgap=.4, cap_y=1035):
        self.here = here; self.L = json.load(open(f'{here}/lines.json'))
        wf = f'{here}/words.json'; self.WORDS = json.load(open(wf)) if os.path.exists(wf) else {}
        L = self.L
        self.D = [wlen(f'{here}/vo/{i:03d}.wav') if os.path.exists(f'{here}/vo/{i:03d}.wav') else max(2., len(L[i]['t'].split()) / 2.7) for i in range(len(L))]
        self.LST = []; t = .2
        for i in range(len(L)):
            if i and L[i]['ch'] != L[i - 1]['ch']: t += chgap
            self.LST.append(t); t += self.D[i] + gap
        self.DUR = t + 1.5
        self.shots = sorted(shots, key=lambda s: s[0]); self.keys = [s[0] for s in self.shots]
        self.scenes = scenes; self.CHN = chapters; self.capfix = capfix or {}; self.cap_y = cap_y

    def shot_at(self, T):
        i = max([j for j in range(len(self.L)) if self.LST[j] - .15 <= T] or [0])
        k = max([n for n, s in enumerate(self.shots) if s[0] <= i] or [0])
        li = self.shots[k][0]; nxt = self.shots[k + 1][0] if k + 1 < len(self.shots) else len(self.L)
        TS = self.LST[li] - (.15 if li else .2); DD = self.LST[nxt - 1] + self.D[nxt - 1] - TS
        return k, TS, DD, i

    def frame(self, cv, T):
        cv.clear(col('#000000'))
        k, TS, DD, i = self.shot_at(T)
        li, name, args = self.shots[k]
        # sub-beat times: start time of each line inside the shot (relative)
        nxt = self.shots[k + 1][0] if k + 1 < len(self.shots) else len(self.L)
        beats = [self.LST[j] - TS for j in range(li, nxt)]
        cv.save(); self.scenes[name](cv, T, T - TS, DD, TS, beats, **args); cv.restore()
        # 0.25 s whoosh-style crossfade from black at a cut
        if T - TS < .12 and li: cv.drawRect(skia.Rect.MakeWH(W, H), fill('#000000', int(255 * (1 - (T - TS) / .12) * .6)))
        self.chapter_tag(cv, T); self.captions(cv, T)

    def fixw(self, w):
        for a, b in self.capfix.items():
            if w.strip('.,?!').lower() == a.lower():
                r = w.lower().replace(a.lower(), b)
                return r if r.strip('.,?!') else ''
        return w

    def captions(self, cv, T):
        L, LST, D = self.L, self.LST, self.D
        i = max([j for j in range(len(L)) if LST[j] <= T] or [0])
        if T > LST[i] + D[i] + .25: return
        tw_ = L[i]['t'].split()
        ws = [(a + LST[i], b + LST[i], w) for a, b, w in self.WORDS[str(i)]] if str(i) in self.WORDS else \
             [(LST[i] + D[i] * q / len(tw_), LST[i] + D[i] * (q + 1) / len(tw_), w) for q, w in enumerate(tw_)]
        ws = [(a, b, self.fixw(w)) for a, b, w in ws]
        ws = [x for x in ws if x[2]]
        chunks, cur = [], []
        for w in ws:
            cur.append(w)
            if len(cur) >= 4 or w[2][-1] in '.?!,': chunks.append(cur); cur = []
        if cur: chunks.append(cur)
        ch = None
        for k, c in enumerate(chunks):
            end = chunks[k + 1][0][0] if k + 1 < len(chunks) else c[-1][1] + .25
            if c[0][0] - .05 <= T < end: ch = c; t0 = c[0][0]; break
        if not ch: return
        size = 76; words = [w.upper() for _, _, w in ch]; sp = 20
        tw = sum(F.text_w(w, size) for w in words) + sp * (len(words) - 1)
        k = prog(T, t0, t0 + .12); sc = lerp(.8, 1.0, eo_back(k, 2.0)) * min(1.0, 1700 / max(tw, 1))
        cv.save(); cv.translate(960, self.cap_y); cv.scale(sc, sc); x = -tw / 2
        font = skia.Font(ANTON, size)
        for (a, b, _), w in zip(ch, words):
            cv.drawString(w, x, 0, font, stroke('#111111', 14)); cv.drawString(w, x, 0, font, fill(GOLD if a - .02 <= T < b + .05 else '#ffffff'))
            x += F.text_w(w, size) + sp
        cv.restore()

    def chapter_tag(self, cv, T):
        L, LST = self.L, self.LST
        i = max([j for j in range(len(L)) if LST[j] - .3 <= T] or [0]); name = self.CHN.get(L[i]['ch'].split()[0])
        if not name: return
        first = min(j for j in range(len(L)) if L[j]['ch'] == L[i]['ch'])
        k = eio(clamp((T - LST[first] + .5) / .4)) * (1 - eio(clamp((T - LST[first] - 3.5) / .4)))
        if k <= .01: return
        w = F.text_w(name, 44) + 50
        cv.save(); cv.translate(-(1 - k) * 900, 0); fs(cv, rr(30, 28, 30 + w, 100, 18), '#1b1b1f', 6); draw_text(cv, name, 30 + w / 2, 82, 44, GOLD); cv.restore()

    def render(self, out, f0, f1):
        tmp = out.replace('.mp4', '.tmp.mp4')
        pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                               '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
        surf = skia.Surface(W, H); cv = surf.getCanvas()
        for f in range(f0, f1):
            self.frame(cv, f / FPS); pr.stdin.write(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        pr.stdin.close()
        if pr.wait() == 0: os.replace(tmp, out)

    def sheet(self, out, idx, at=.7):
        from PIL import Image
        ims = []
        for i in idx:
            s = skia.Surface(W, H); self.frame(s.getCanvas(), self.LST[i] + self.D[i] * at)
            ims.append(Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3]).resize((640, 360)))
        cols = 3; rows = (len(ims) + 2) // 3; sh = Image.new('RGB', (640 * cols, 360 * rows))
        for k, im in enumerate(ims): sh.paste(im, ((k % cols) * 640, (k // cols) * 360))
        sh.save(out, quality=85)

    def main(self):
        m = sys.argv[1]
        if m == 'sheet': self.sheet(sys.argv[2], [int(x) for x in sys.argv[3:]] or [s[0] for s in self.shots])
        elif m == 'render': self.render(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
        elif m == 'info': print(self.DUR, int(self.DUR * FPS))
        elif m == 'shots': print(len(self.shots), 'shots /', len(self.L), 'lines')


# ================================================================ v2: vivid + smooth (camera moves, crossfades, colour grade, 60 fps)
def _sat_matrix(s, c=1.06, b=0.0):
    lr, lg, lb = .2126, .7152, .0722
    m = [lr * (1 - s) + s, lg * (1 - s), lb * (1 - s), 0, 0,
         lr * (1 - s), lg * (1 - s) + s, lb * (1 - s), 0, 0,
         lr * (1 - s), lg * (1 - s), lb * (1 - s) + s, 0, 0,
         0, 0, 0, 1, 0]
    off = (1 - c) * .5 + b
    for r in range(3):
        for q in range(3): m[r * 5 + q] *= c
        m[r * 5 + 4] = off
    return m

class Video2(Video):
    def __init__(self, *a, fps=60, sat=1.22, xf=.4, push=.05, motes=None, **k):
        super().__init__(*a, **k)
        self.fps = fps; self.xf = xf; self.push = push; self.motes = motes
        self.grade = skia.Paint(ColorFilter=skia.ColorFilters.Matrix(_sat_matrix(sat)))
        self.vig = skia.Paint(Shader=skia.GradientShader.MakeRadial((W / 2, H / 2), W * .72, [col('#000000', 0), col('#000000', 0), col('#000000', 120)], [0, .55, 1]))

    def shot_info(self, k):
        li = self.shots[k][0]; nxt = self.shots[k + 1][0] if k + 1 < len(self.shots) else len(self.L)
        TS = self.LST[li] - (.15 if li else .2); DD = self.LST[nxt - 1] + self.D[nxt - 1] - TS
        beats = [self.LST[j] - TS for j in range(li, nxt)]
        return TS, DD, beats

    def draw_shot(self, cv, T, k):
        TS, DD, beats = self.shot_info(k); li, name, args = self.shots[k]
        u = T - TS; e = eio(clamp(u / max(DD, .5)))
        s = 1 + self.push * e; dx = (1 if k % 2 else -1) * 18 * e; dy = -8 * e
        cv.save(); cv.translate(W / 2 + dx, H / 2 + dy); cv.scale(s, s); cv.translate(-W / 2, -H / 2)
        self.scenes[name](cv, T, u, DD, TS, beats, **args); cv.restore()

    def frame(self, cv, T):
        cv.clear(col('#000000'))
        k, TS, DD, i = self.shot_at(T)
        cv.saveLayer(None, self.grade)
        if k > 0 and T - TS < self.xf:
            self.draw_shot(cv, T, k - 1)
            a = eio(clamp((T - TS) / self.xf))
            cv.saveLayerAlpha(None, int(255 * a)); self.draw_shot(cv, T, k); cv.restore()
        else:
            self.draw_shot(cv, T, k)
        if self.motes:
            for j in range(26):
                ph = (T * (.03 + (j % 5) * .008) + j * .137) % 1
                x = (j * 263.7 + 60 * math.sin(T * .5 + j)) % W; y = H - ph * (H + 80)
                cv.drawCircle(x, y, 2.5 + (j % 3) * 1.5, fill(self.motes, int(150 * math.sin(ph * math.pi))))
        cv.restore()
        cv.drawRect(skia.Rect.MakeWH(W, H), self.vig)
        self.chapter_tag(cv, T); self.captions(cv, T)

    def render(self, out, f0, f1):
        tmp = out.replace('.mp4', '.tmp.mp4')
        pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(self.fps), '-i', '-',
                               '-c:v', 'libx264', '-crf', os.environ.get('CRF', '23'), '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
        surf = skia.Surface(W, H); cv = surf.getCanvas()
        for f in range(f0, f1):
            self.frame(cv, f / self.fps); pr.stdin.write(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        pr.stdin.close()
        if pr.wait() == 0: os.replace(tmp, out)

    def main(self):
        if sys.argv[1] == 'info': print(self.DUR, int(self.DUR * self.fps))
        else: super().main()
