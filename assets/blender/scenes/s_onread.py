"""Premium test 5: she left you on read for 3 days, now she posts a story at 2 AM."""
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import prem as P

argv = sys.argv[sys.argv.index("--") + 1:]
ep, out = argv[0], argv[1]
preview = "--preview" in argv
n = json.load(open(os.path.join(ep, "narration.json")))
L = n["lines"]
F = P.sec
END = F(n["duration"] + 1.0)
s = [F(l["start"]) for l in L]

P.reset()
P.world(P.hexc("#05070f"), 1.0)
P.room(w=6, d=5, h=2.7, floor=P.hexc("#2c2420"), wall=P.hexc("#3b4257"), left=True, right=True)
P.plane((8, 6), (0, 1.5, 2.7), rot=(180, 0, 0), material=P.mat("ceil", P.hexc("#2a2f3d"), rough=0.9), name="ceiling")
K = "house_interior_pack/"
P.prop(K + "Bed_Single.glb", loc=(0.0, 2.6, 0), rot=0, height=0.55)
P.prop(K + "NightStand_1.glb", loc=(1.25, 3.4, 0), height=0.55)
P.prop(K + "Light_Desk.glb", loc=(1.25, 3.4, 0.55), height=0.45)
P.prop(K + "Window_Large2.glb", loc=(-1.8, 3.93, 0.9), height=1.4)
P.prop(K + "Houseplant_6.glb", loc=(-2.5, 3.3, 0), height=1.2)
P.prop(K + "Carpet_2.glb", loc=(0, 1.2, 0.005), width=2.4)

me = P.character("me", P.hexc("#7b8cff"), loc=(0.0, 1.85, 0.0), rot=0, joints=P.hexc("#2a2f6b"), rough=0.3)
P.act(me, [("Sitting_Idle_Loop", 1), ("Sitting_Idle03_Loop", s[2] - 4), ("Sitting_Nodding_Loop", s[3] + 20)])

# phone in his right hand: glowing screen lights his face
body = P.mat("phone", P.hexc("#111114"), rough=0.2, coat=0.8)
screen = P.mat("screen", (0, 0, 0), emit=P.hexc("#cfe0ff"), strength=4)
ph = P.box((0.075, 0.012, 0.15), (0, 0, 0), material=body, name="phone", bevel=0.008)
sc_ = P.box((0.066, 0.004, 0.138), (0, -0.007, 0), material=screen, name="screen")
sc_.parent = ph
P.attach(ph, me, "hand_r", offset=(0.0, 0.08, 0.03), rot=(0, 0, 0))
glow = P.point("phoneglow", (0, 0, 0), 6, color=P.hexc("#bcd4ff"), radius=0.05)
glow.parent = ph
glow.location = (0, -0.15, 0)
# notification flash when she posts
em = screen.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
for fr, v in [(s[1] - 1, 4), (s[1] + 2, 14), (s[1] + 14, 5)]:
    em.default_value = v
    em.keyframe_insert("default_value", frame=fr)
    glow.data.energy = v * 2
    glow.data.keyframe_insert("energy", frame=fr)

P.area("moon", (-2.4, 3.6, 2.2), (0, 1.8, 0.8), 180, size=1.4, color=P.hexc("#7f98ff"), shape="RECTANGLE")
P.area("rim", (1.8, 3.6, 2.4), (0, 1.8, 1.1), 90, size=1.0, color=P.hexc("#b27bff"))
P.area("fill", (0, -3.0, 2.0), (0, 1.8, 0.9), 25, size=3, color=P.hexc("#5a6aa8"))

# frame 1: already moving in on him; buzz shake on the notification; end on a tight close-up of face + phone glow
P.camera([
    (1, (0.9, -1.6, 1.35), (0.0, 1.85, 1.0), 32),
    (s[1], (0.7, -0.8, 1.3), (0.0, 1.85, 1.0), 36),
    (s[2], (0.5, -0.2, 1.25), (0.05, 1.8, 1.0), 42),
    (s[3], (0.35, 0.3, 1.2), (0.05, 1.8, 1.0), 50),
    (END, (0.25, 0.6, 1.15), (0.05, 1.8, 1.0), 60),
], fstop=1.6, shake=0.008)
P.setup_render(out, END, preview=preview)
if preview:
    P.render_frames(out, [1, s[1] + 6, s[2] + 20, s[3] + 20, END - 5])
else:
    P.render_frames(out)
