"""python3 thumb.py <dir> "<TEXT A>" "<TEXT B>"  -> <dir>/thumb_A.jpg, thumb_B.jpg (1280x720)"""
import sys, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
FONT = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
D = sys.argv[1]
SIDES = (sys.argv[4] if len(sys.argv) > 4 else "right,left").split(",")
for tag, text, side in (("A", sys.argv[2], SIDES[0]), ("B", sys.argv[3], SIDES[1])):
    im = cv2.cvtColor(cv2.imread(f"{D}/img/thumb{tag}.png"), cv2.COLOR_BGR2RGB)
    im = cv2.resize(im, (1280, 720), interpolation=cv2.INTER_LANCZOS4)
    bl = cv2.GaussianBlur(im, (0, 0), 2); im = cv2.addWeighted(im, 1.5, bl, -0.5, 0)
    hsv = cv2.cvtColor(im, cv2.COLOR_RGB2HSV).astype(np.int16); hsv[..., 1] = np.clip(hsv[..., 1] * 1.25, 0, 255)
    im = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB)
    pil = Image.fromarray(im).convert("RGBA")
    # dark gradient behind text side
    g = Image.new("L", (1280, 720), 0); gd = ImageDraw.Draw(g)
    for x in range(640):
        a = int(170 * (1 - x / 640) ** 1.5); xx = 1279 - x if side == "right" else x
        gd.line([(xx, 0), (xx, 720)], fill=a)
    pil = Image.composite(Image.new("RGBA", (1280, 720), (0, 0, 0, 255)), pil, g)
    d = ImageDraw.Draw(pil); words = text.split()
    lines = [" ".join(words[:len(words) // 2 or 1]), " ".join(words[len(words) // 2 or 1:])] if len(words) > 2 else [text]
    lines = words if len(words) == 2 else [l for l in lines if l]
    size = 150
    while True:
        f = ImageFont.truetype(FONT, size)
        if max(d.textlength(l, font=f) for l in lines) < 450 or size < 70: break
        size -= 6
    y = 360 - len(lines) * size * 0.58
    for i, l in enumerate(lines):
        w = d.textlength(l, font=f); x = 1280 - 50 - w if side == "right" else 50
        col = (255, 214, 40) if i == len(lines) - 1 else (255, 255, 255)
        d.text((x, y), l, font=f, fill=col, stroke_width=12, stroke_fill=(0, 0, 0))
        y += size * 1.1
    pil.convert("RGB").save(f"{D}/thumb_{tag}.jpg", quality=90)
print("thumbs ok")
