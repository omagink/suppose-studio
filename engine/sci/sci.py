"""AI-3D science long-form renderer.
python3 sci.py <dir> render <part> <nparts>   -> <dir>/p<part>.mp4
python3 sci.py <dir> final [outname]          -> concat + audio
python3 sci.py <dir> still <t1,t2,...>        -> stills/*.jpg
"""
import sys, os, wave, json, subprocess, importlib
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1920, 1080, 30
SW, SH = 2304, 1296
LEAD, GAP, CHGAP, TAIL, XF = 0.35, 0.14, 0.5, 2.2, 0.35
FONT = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
SHAKE = {"hall", "eyes", "paranoid", "mice", "car"}


def wav_dur(fn):
    w = wave.open(fn); return w.getnframes() / w.getframerate()


class Vid:
    def __init__(self, D):
        self.D = D; sys.path.insert(0, D)
        S = importlib.import_module("script")
        self.S = S; self.L = [t for t, _, _ in S.L]; self.K = [k for _, k, _ in S.L]; self.B = [b for _, _, b in S.L]
        t = LEAD; self.LST = []; self.LEN = []; prevb = None; self.shots = []
        for i in range(len(self.L)):
            if i and self.B[i] != prevb: t += CHGAP; self.shots.append((i,))
            prevb = self.B[i]; self.LST.append(t); d = wav_dur(f"{D}/vo/{i:03d}.wav"); self.LEN.append(d); t += d + GAP
        self.DUR = t + TAIL
        self.starts = [0.0] + self.LST[1:]; self.ends = self.LST[1:] + [self.DUR]
        self.SRC = []; run = 0
        for i, k in enumerate(self.K):
            run = run + 1 if i and k == self.K[i - 1] else 0
            self.SRC.append(i - 1 if run % 2 == 1 else i)
        self.KIND = {}; c = 0
        for j in self.SRC:
            if j not in self.KIND: self.KIND[j] = c % 4; c += 1


def ease(u): u = min(max(u, 0), 1); return u * u * (3 - 2 * u)


def prep(fn):
    im = cv2.cvtColor(cv2.imread(fn), cv2.COLOR_BGR2RGB)
    im = cv2.resize(im, (SW, SH), interpolation=cv2.INTER_LANCZOS4)
    bl = cv2.GaussianBlur(im, (0, 0), 2.2)
    im = cv2.addWeighted(im, 1.55, bl, -0.55, 0)
    return im


def text_rgba(s, size, pad=(34, 14), bg=(10, 14, 28, 175), radius=26, fg=(255, 255, 255, 255), accent=None):
    f = ImageFont.truetype(FONT, size); bb = f.getbbox(s)
    w, h = bb[2] - bb[0] + pad[0] * 2, bb[3] - bb[1] + pad[1] * 2
    im = Image.new("RGBA", (w + 8, h + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if bg: d.rounded_rectangle((4, 4, 4 + w, 4 + h), radius, fill=bg)
    if accent: d.rounded_rectangle((4, 4, 4 + 12, 4 + h), 6, fill=accent)
    d.text((4 + pad[0] - bb[0] + (8 if accent else 0), 4 + pad[1] - bb[1]), s, font=f, fill=fg)
    return np.array(im)


def title_rgba(s, size=150):
    f = ImageFont.truetype(FONT, size); bb = f.getbbox(s)
    w, h = bb[2] - bb[0] + 60, bb[3] - bb[1] + 60
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((30 - bb[0], 30 - bb[1]), s, font=f, fill=(255, 255, 255, 255), stroke_width=10, stroke_fill=(10, 12, 24, 255))
    return np.array(im)


def blend(fr, rgba, x, y, a=1.0):
    h, w = rgba.shape[:2]; x0, y0 = max(x, 0), max(y, 0); x1, y1 = min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0: return
    sub = rgba[y0 - y:y1 - y, x0 - x:x1 - x]
    al = (sub[:, :, 3:4].astype(np.uint16) * int(a * 256)) >> 8
    roi = fr[y0:y1, x0:x1].astype(np.uint16)
    fr[y0:y1, x0:x1] = ((roi * (255 - al) + sub[:, :, :3].astype(np.uint16) * al) // 255).astype(np.uint8)


def make_vig():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    v = np.clip(1.0 - 0.38 * np.clip(r - 0.55, 0, 1) ** 1.6, 0, 1)
    return cv2.merge([(v * 255).astype(np.uint8)] * 3)


class Renderer:
    def __init__(self, V):
        self.V = V; self.cache = {}; self.vig = make_vig()
        self.badges = {b: text_rgba(b, 44, accent=(255, 196, 40, 255)) for b in set(V.B) if b}
        self.titles = {b: title_rgba(b) for b in set(V.B) if b}
        self.chap = {i for (i,) in V.shots}

    def img(self, i):
        if i not in self.cache:
            if len(self.cache) > 4: self.cache.pop(min(self.cache))
            self.cache[i] = prep(f"{self.V.D}/img/{self.V.SRC[i]:03d}.png")
        return self.cache[i]

    def shot(self, i, t):
        V = self.V; j = V.SRC[i]; st = V.starts[j]
        e = j + 1 if j + 1 < len(V.L) and V.SRC[j + 1] == j else j
        en = V.ends[e]; d = en - st + XF; u = ease((t - st) / d)
        kind = V.KIND[j]; k = V.K[i]
        if kind == 0: z = 1.0 + 0.10 * u; cx, cy = SW / 2, SH / 2
        elif kind == 1: z = 1.10 - 0.09 * u; cx, cy = SW / 2, SH / 2 - 20
        else:
            z = 1.07; m = SW / 2 - W / (2 * z) - 4; s = -1 if kind == 2 else 1
            cx, cy = SW / 2 + s * m * (2 * u - 1) * 0.9, SH / 2
        if k in SHAKE:
            cx += 5 * np.sin(t * 7.1) + 3 * np.sin(t * 13.3); cy += 4 * np.cos(t * 6.3)
        mx = SW / 2 - W / (2 * z); my = SH / 2 - H / (2 * z)
        cx = min(max(cx, SW / 2 - mx), SW / 2 + mx); cy = min(max(cy, SH / 2 - my), SH / 2 + my)
        M = np.float32([[z, 0, W / 2 - z * cx], [0, z, H / 2 - z * cy]])
        return cv2.warpAffine(self.img(i), M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

    def frame(self, t):
        V = self.V; n = len(V.L)
        i = max(j for j in range(n) if V.starts[j] <= t)
        fr = self.shot(i, t)
        if i + 1 < n and V.SRC[i + 1] != V.SRC[i] and t > V.ends[i] - XF:
            a = ease((t - (V.ends[i] - XF)) / XF)
            fr = cv2.addWeighted(fr, 1 - a, self.shot(i + 1, t), a, 0)
        fr = cv2.multiply(fr, self.vig, scale=1 / 255)
        b = V.B[i]
        if b:
            blend(fr, self.badges[b], 56, 44)
            if i in self.chap or i == 0:
                dt = t - V.starts[i]
                if dt < 1.6:
                    a = min(1, dt / .2) * min(1, (1.6 - dt) / .35); sc = 0.85 + 0.15 * ease(dt / .35)
                    tr = self.titles[b]; tr2 = cv2.resize(tr, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA)
                    blend(fr, tr2, W // 2 - tr2.shape[1] // 2, int(H * 0.74) - tr2.shape[0] // 2, a)
        if t > V.DUR - 1.2: fr = (fr * max(0, (V.DUR - t) / 1.2)).astype(np.uint8)
        if t < 0.25: fr = (fr * (t / 0.25)).astype(np.uint8)
        return fr


def enc(out):
    return subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                             "-c:v", "libx264", "-preset", "veryfast", "-crf", os.environ.get("CRF", "21"), "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)


if __name__ == "__main__":
    D, cmd = sys.argv[1], sys.argv[2]; V = Vid(D); R = Renderer(V)
    NF = int(round(V.DUR * FPS))
    if cmd == "render":
        p, P = int(sys.argv[3]), int(sys.argv[4]); a, b = NF * p // P, NF * (p + 1) // P
        out = f"{D}/p{p}.mp4"; tmp = f"{D}/p{p}.part.mp4"; pr = enc(tmp)
        for f in range(a, b):
            pr.stdin.write(R.frame((f + .5) / FPS).tobytes())
            if f % 900 == 0: print(p, f, b, flush=True)
        pr.stdin.close()
        if pr.wait() == 0: os.replace(tmp, out); print("PART DONE", p, flush=True)
    elif cmd == "still":
        os.makedirs(f"{D}/stills", exist_ok=True)
        for s in sys.argv[3].split(","):
            t = float(s); cv2.imwrite(f"{D}/stills/{t:07.2f}.jpg", cv2.cvtColor(R.frame(t), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 88])
    elif cmd == "final":
        name = sys.argv[3]; P = int(sys.argv[4]) if len(sys.argv) > 4 else 2
        open(f"{D}/cat.txt", "w").write("".join(f"file 'p{p}.mp4'\n" for p in range(P)))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{D}/cat.txt", "-c", "copy", f"{D}/v.mp4"], check=True)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{D}/v.mp4", "-i", f"{D}/mix.m4a", "-map", "0:v", "-map", "1:a", "-c", "copy",
                        "-shortest", "-movflags", "+faststart", f"{D}/{name}"], check=True)
        print("FINAL", name, V.DUR)
    elif cmd == "info":
        print(len(V.L), round(V.DUR, 1)); print(json.dumps({"chapters": [[V.B[i], round(V.LST[i], 1)] for (i,) in [(0,)] + V.shots]}))
