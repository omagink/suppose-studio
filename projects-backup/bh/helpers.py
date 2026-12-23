import skia, json, math, os, sys, random, subprocess, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
FB = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
FM = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
TF_B = skia.Typeface.MakeFromFile(FB); TF_M = skia.Typeface.MakeFromFile(FM)
WHITE = 0xFFF4F1EA; GOLD = 0xFFFFC53D; RED = 0xFFFF4A3D; CYAN = 0xFF4FD6FF; GREEN = 0xFF3DDC84
PURPLE = 0xFFB46CFF; ORANGE = 0xFFFF8A3D; DIM = 0x99F4F1EA

def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def back(x):
    x = clamp(x); c = 1.7
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def col(c, a=1.):
    return skia.Color4f(((c >> 16) & 255) / 255, ((c >> 8) & 255) / 255, (c & 255) / 255, clamp(a) * (((c >> 24) & 255) / 255))
def paint(c, a=1., blur=0, stroke=0, aa=True):
    p = skia.Paint(AntiAlias=aa); p.setColor4f(col(c, a))
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if stroke: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke); p.setStrokeCap(skia.Paint.kRound_Cap)
    return p
_fc = {}
def font(size, bold=True):
    k = (int(size), bold)
    if k not in _fc: _fc[k] = skia.Font(TF_B if bold else TF_M, int(size))
    return _fc[k]
def tw(s, size, bold=True): return font(size, bold).measureText(s)
def text(c, s, x, y, size, color=WHITE, a=1., align='c', bold=True, shadow=True):
    f = font(size, bold); w = f.measureText(s)
    x0 = x - w / 2 if align == 'c' else (x - w if align == 'r' else x)
    if shadow and a > 0.05: c.drawString(s, x0 + 4, y + 6, f, paint(0xFF000000, .55 * a, blur=6))
    c.drawString(s, x0, y, f, paint(color, a))
    return w
def fit(s, size, maxw, bold=True):
    while tw(s, size, bold) > maxw and size > 20: size -= 2
    return size
def rrect(c, x, y, w, h, r, color, a=1., stroke=0, blur=0):
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r), paint(color, a, blur=blur, stroke=stroke))
def glow(c, x, y, r, color, a=1.):
    c.drawCircle(x, y, r * 1.9, paint(color, .22 * a, blur=r * .9))
    c.drawCircle(x, y, r, paint(color, a))
    c.drawCircle(x - r * .3, y - r * .35, r * .32, paint(0xFFFFFFFF, .35 * a, blur=max(1, r * .15)))

