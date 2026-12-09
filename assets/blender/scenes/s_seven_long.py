"""Seven Years (long cut, 8 lines): ... the first text is dated tomorrow. Always FACES."""
import sys, os, json, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
import prem as P
import dining as D
bpy = P.bpy

argv = sys.argv[sys.argv.index("--") + 1:]
ep, out = argv[0], argv[1]
preview = "--preview" in argv
n = json.load(open(os.path.join(ep, "narration.json")))
L = n["lines"]
F = P.sec
END = F(n["duration"] + 1.2)
s = [F(l["start"]) for l in L]

photos = D.make_photos("/tmp/seven_photos", [("#8fc3e8", "Celebration", "Idle_Loop"), ("#9fd49a", "Idle_Talking_Loop", "Idle_Loop"),
                                               ("#f0c987", "Dance_Loop", "Idle_LookAround_Loop"), ("#d9a0c8", "Idle_Loop", "Celebration"),
                                               ("#c8c8c8", "Idle_Loop", "Idle_Loop")])
P.reset()
o = D.build(photos=photos)
# candles + wine glasses on the table
wax = P.mat("wax", P.hexc("#f3ead8"), rough=0.6)
flame = P.mat("flame", (0, 0, 0), emit=P.hexc("#ffb347"), strength=30)
for x in (-0.18, 0.18):
    P.box((0.05, 0.05, 0.22), (x, 1.6, 0.87), material=wax, name="candle")
    P.box((0.02, 0.02, 0.04), (x, 1.6, 1.0), material=flame, name="flame")
    P.point(f"candle{x}", (x, 1.6, 1.05), 6, color=P.hexc("#ffad5c"), radius=0.02)
for y in (1.15, 2.05):
    P.prop("house_interior_pack/Plate_2.glb", loc=(0, y, 0.765), width=0.28)

if True:
    her = P.human("her", "female", loc=(0, 2.32, 0), rot=0, hair=["Hair_Long", "Eyebrows_Female"],
                  outfit={"shirt": P.hexc("#8c1f2e"), "dress": True, "shoes": P.hexc("#1a1a1a")}, hair_color=P.hexc("#3a2214"))
else:
    her = P.character("her", P.hexc("#f2a6a0"), loc=(0, 2.32, 0), rot=0, joints=P.hexc("#8a4a48"), rough=0.3)
P.act(her, [("Sitting_Talking_Loop", 1), ("Sitting_Idle02_Loop", s[1] - 4), ("Sitting_Talking_Loop", s[2] - 4), ("Sitting_Idle_Loop", s[4] - 4, 0.5), ("Sitting_Nodding_Loop", s[6] - 4, 0.6), ("Sitting_Idle_Loop", s[7], 0.4)])
hb = her.pose.bones["Head"]
hb.rotation_mode = "XYZ"
for fr, a in [(1, 0), (s[6], 0), (s[6] + 25, 16), (END, 20)]:
    hb.rotation_euler = (0, 0, math.radians(a))
    hb.keyframe_insert("rotation_euler", frame=fr)

# your phone on the table, screen up
pb = P.box((0.075, 0.15, 0.009), (0.3, 1.05, 0.766), material=P.mat("phb", P.hexc("#111114"), rough=0.2, coat=0.8), name="phone", bevel=0.008)
P.box((0.066, 0.138, 0.002), (0.3, 1.05, 0.7715), material=P.mat("phs", (0, 0, 0), emit=P.hexc("#2a3550"), strength=2.5), name="screen")
P.point("phoneglow", (0.3, 1.05, 0.86), 3, color=P.hexc("#bcd4ff"), radius=0.05)
chand = [o for o in bpy.data.objects if o.name == "chand"][0]
for fr, e in [(1, 160), (s[6] - 1, 160), (s[6], 50), (END, 45)]:
    chand.data.energy = e
    chand.data.keyframe_insert("energy", frame=fr)
for fc in P.fcurves(chand.data):
    for k in fc.keyframe_points:
        k.interpolation = "CONSTANT"
# POV seated at the table: on her -> whip to the photo wall on line 4 -> push on the photos -> back to her (closer)
P.cut_camera([
    (1, (0.0, 0.35, 1.2), (0, 2.32, 1.05), 34, (0.0, 0.55, 1.2), s[1], (0, 2.32, 1.1), 36),
    (s[1], (0.15, 0.55, 1.18), (0, 2.32, 1.15), 48, (0.12, 0.7, 1.18), s[3], (0, 2.32, 1.15), 52),
    (s[3], (0.4, 1.0, 1.55), (0.55, 4.2, 1.65), 30, (0.5, 2.0, 1.62), s[4], (0.55, 4.2, 1.65), 38),
    (s[4], (0.22, 0.6, 1.2), (0.3, 1.05, 0.77), 34, (0.27, 0.8, 1.08), s[5], (0.3, 1.05, 0.77), 38),
    (s[5], (0.3, 1.0, 1.05), (0.3, 1.051, 0.77), 40, (0.3, 1.03, 0.98), s[6], (0.3, 1.051, 0.77), 44),
    (s[6], (0.0, 1.2, 1.2), (0, 2.32, 1.3), 55, (0.0, 1.35, 1.2), s[7], (0, 2.32, 1.32), 62),
    (s[7], (0.0, 0.8, 1.2), (0, 2.32, 1.2), 42, (0.0, 1.1, 1.2), END + 1, (0, 2.32, 1.25), 52),
])
P.setup_render(out, END, preview=preview)
bpy.context.scene.view_settings.exposure = 0.3
if preview:
    P.render_frames(out, [s[4] + 20, s[5] + 20, s[6] + 20, s[7] + 30])
else:
    P.render_frames(out)
