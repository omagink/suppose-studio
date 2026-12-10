import sys, os, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import full as F
import skia

OLD = [0,1.1,1.9,3.0,3.8,5.0,5.3,5.55,6.3,7.5,8.4,8.55,11.0,16.6,17.4,18.8,19.1,19.6,21.6,22.8,22.9,23.9,25.8,27.8,30.0,32.0,34.0,36.0,37.8,38.5,39.3,40.0,41.0,41.8,43.2,44.0,46.0]
NEW = [0,0.88,1.8,2.96,3.54,5.44,5.6,6.14,8.2,9.3,10.52,10.65,12.4,17.5,18.12,19.5,19.8,20.04,22.2,22.86,22.95,23.95,25.9,28.19,31.18,33.15,35.16,36.7,38.25,39.2,39.75,40.28,41.44,42.12,42.9,43.6,45.6]
def to_old(T): return float(np.interp(T, NEW, OLD))
DUR = 45.6

CAPS = [
 (0.00,0.88,[("IMAGINE",0),("YOUR",0),("GRANDMA",1)]),
 (0.88,2.74,[("LEAVES",0),("YOU",0),("HER",0),("DINER",1)]),
 (2.74,3.54,[("WITH",0),("$50",1)]),
 (3.54,5.44,[("IN",0),("THE",0),("REGISTER.",0)]),
 (5.44,6.14,[("RENT",0),("IS",0)]),
 (6.14,8.20,[("$1,000.",1)]),
 (8.20,9.30,[("DUE",0),("SUNDAY.",1)]),
 (9.46,10.52,[("LAST",0),("WEEK?",0)]),
 (10.52,12.40,[("ZERO",1),("CUSTOMERS.",0)]),
 (12.56,13.14,[("BUT",0),("GRANDMA'S",0)]),
 (13.14,14.10,[("SECRET",1),("BURGER",1)]),
 (14.10,15.60,[("WAS",0),("FAMOUS.",1)]),
 (15.60,16.06,[("PEOPLE",0),("LINED",0),("UP",0)]),
 (16.06,17.50,[("AROUND",0),("THE",0),("BLOCK.",1)]),
 (17.68,18.12,[("SO",0),("WHY",1)]),
 (18.12,19.50,[("IS",0),("IT",0),("EMPTY?",1)]),
 (20.04,20.62,[("\"WAIT,",0)]),
 (20.62,21.34,[("MY",0),("DAD",0),("SAID",0)]),
 (21.34,22.14,[("THIS",0),("PLACE",0),("CLOSED",1)]),
 (22.14,23.30,[("YEARS",0),("AGO.\"",0)]),
 (23.56,24.58,[("NOBODY",1),("EVEN",0),("KNOWS",0)]),
 (24.58,25.90,[("YOU'RE",0),("OPEN.",1)]),
 (26.16,26.78,[("YOU",0),("CAN",0),("AFFORD",0)]),
 (26.78,28.19,[("ONE",1),("THING.",0)]),
 (28.19,29.58,[("ONE:",1)]),
 (29.58,31.18,[("GRANDMA'S",0),("SECRET",0),("BURGER.",0)]),
 (31.18,31.64,[("TWO:",1)]),
 (31.64,33.15,[("FIX",0),("THE",0),("SIGN.",0)]),
 (33.28,34.12,[("EVERY",0),("FOLLOW",1)]),
 (34.12,35.16,[("IS",0),("A",0),("CUSTOMER.",0)]),
 (35.16,35.86,[("EVERY",0),("LIKE",1)]),
 (35.86,36.74,[("IS",0),("A",0),("DOLLAR.",0)]),
 (36.74,38.25,[("COMMENT",0),("1",1),("OR",0),("2.",1)]),
 (38.34,39.18,[("THEN",0),("YOUR",0),("PHONE",0)]),
 (39.18,40.20,[("BUZZES.",1)]),
 (40.28,41.44,[("\"ACTUALLY...",0)]),
 (41.44,42.12,[("I",0),("NEED",0),("IT",0)]),
 (42.12,43.60,[("BY",0),("FRIDAY.\"",1)]),
]

orig_caps = F.captions
def frame_new(cv, T):
    F.captions = lambda cv, t: None
    F.frame(cv, to_old(T))
    F.CAPS = CAPS
    orig_caps(cv, T)

def render_range(f0, f1, out):
    W, H = F.W, F.H
    tmp = out.replace('.mp4', '.tmp.mp4')
    pr = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','-',
        '-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',tmp], stdin=subprocess.PIPE)
    surf = skia.Surface(W, H); cv = surf.getCanvas()
    for f in range(f0, f1):
        frame_new(cv, f / 30)
        pr.stdin.write(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    pr.stdin.close()
    if pr.wait() == 0: os.replace(tmp, out)
    else: sys.exit('ffmpeg failed')

if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        for T in map(float, sys.argv[2:]):
            surf = skia.Surface(F.W, F.H); frame_new(surf.getCanvas(), T)
            surf.makeImageSnapshot().save(f'n_{T:05.2f}.png', skia.kPNG)
    else:
        render_range(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
