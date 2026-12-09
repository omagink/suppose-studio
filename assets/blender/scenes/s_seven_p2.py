"""Seven Years PART 2 (same set + same look as the long Part 1). BRANCH=1 play along (box, key, note) | BRANCH=2 ask who
(she laughs, photos turn around). Always FACES.  python s_seven_p2.py -- <episode_dir> <frames_dir> [--preview]"""
import sys, os, json, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
import prem as P
import dining as D
bpy = P.bpy

argv = sys.argv[sys.argv.index("--") + 1:]
ep, out = argv[0], argv[1]
preview = "--preview" in argv
BR = os.environ.get("BRANCH", "1")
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
wax = P.mat("wax", P.hexc("#f3ead8"), rough=0.6)
flame = P.mat("flame", (0, 0, 0), emit=P.hexc("#ffb347"), strength=30)
for x in (-0.18, 0.18):
    P.box((0.05, 0.05, 0.22), (x, 1.6, 0.87), material=wax, name="candle")
    P.box((0.02, 0.02, 0.04), (x, 1.6, 1.0), material=flame, name="flame")
    P.point(f"candle{x}", (x, 1.6, 1.05), 6, color=P.hexc("#ffad5c"), radius=0.02)
for y in (1.15, 2.05):
    P.prop("house_interior_pack/Plate_2.glb", loc=(0, y, 0.765), width=0.28)

her = P.human("her", "female", loc=(0, 2.32, 0), rot=0, hair=["Hair_Long", "Eyebrows_Female"],
              outfit={"shirt": P.hexc("#8c1f2e"), "dress": True, "shoes": P.hexc("#1a1a1a")}, hair_color=P.hexc("#3a2214"))
hb = her.pose.bones["Head"]
hb.rotation_mode = "XYZ"
chand = [x for x in bpy.data.objects if x.name == "chand"][0]


def head(keys):
    """keys: (frame, tilt_deg_z, nod_deg_x)"""
    for fr, z, x in keys:
        hb.rotation_euler = (math.radians(x), 0, math.radians(z))
        hb.keyframe_insert("rotation_euler", frame=fr)


def energy(light, keys, const=False):
    for fr, e in keys:
        light.data.energy = e
        light.data.keyframe_insert("energy", frame=fr)
    if const:
        for fc in P.fcurves(light.data):
            for k in fc.keyframe_points:
                k.interpolation = "CONSTANT"


if BR == "1":
    # ---- PLAY ALONG: a gift box slides at you, inside a key + a note in your handwriting ----
    P.act(her, [("Sitting_Talking_Loop", 1), ("Sitting_Idle_Loop", s[1] - 4, 0.6), ("Sitting_Nodding_Loop", s[3] - 4, 0.5),
                ("Sitting_Idle_Loop", s[4], 0.4)])
    head([(1, 0, 0), (s[3], 0, 0), (s[3] + 20, 14, 4), (END, 18, 5)])
    red = P.mat("giftred", P.hexc("#7a1020"), rough=0.35, coat=0.6)
    gold = P.mat("ribbon", P.hexc("#d4a640"), rough=0.25, metal=0.9)
    inner = P.mat("giftin", P.hexc("#f1e3c8"), rough=0.9)
    gift = bpy.data.objects.new("gift", None)
    bpy.context.scene.collection.objects.link(gift)

    def part(dims, local, m, name, bevel=0.0):
        ob = P.box(dims, (0, 0, 0), material=m, name=name, bevel=bevel)
        ob.parent = gift
        ob.location = local
        return ob
    part((0.16, 0.16, 0.006), (0, 0, 0.003), inner, "gbottom")
    for sx, sy, dx, dy in [(0.16, 0.008, 0, 0.076), (0.16, 0.008, 0, -0.076), (0.008, 0.16, 0.076, 0), (0.008, 0.16, -0.076, 0)]:
        part((sx, sy, 0.06), (dx, dy, 0.03), red, "gwall")
    lid = part((0.17, 0.17, 0.02), (0, 0, 0.07), red, "giftlid", bevel=0.003)
    rib = P.box((0.03, 0.172, 0.022), (0, 0, 0), material=gold, name="ribbon")
    rib.parent = lid
    rib.location = (0, 0, 0.001)
    # slide toward you (frame 1 already moving), stop in front of your plate; lid comes off on line 2
    P.keyloc(gift, [(1, (0, 1.95, 0.765)), (s[1] - 6, (0, 1.38, 0.765))])
    P.keyloc(lid, [(1, (0, 0, 0.07)), (s[1], (0, 0, 0.07)), (s[1] + 4, (0.08, -0.02, 0.11)), (s[1] + 9, (0.2, -0.05, 0.01))])
    # inside: a brass key + a folded note in your handwriting (words added in post by recap extras)
    brass = P.mat("brass", P.hexc("#9a6f1c"), rough=0.45, metal=0.6)
    part((0.08, 0.011, 0.007), (-0.005, -0.03, 0.013), brass, "keyshaft")
    part((0.032, 0.032, 0.007), (-0.055, -0.03, 0.013), brass, "keybow", bevel=0.006)
    part((0.011, 0.014, 0.007), (0.028, -0.039, 0.013), brass, "keytooth")
    paper = P.mat("paper", P.hexc("#efe6d2"), rough=0.9)
    ink = P.mat("ink", P.hexc("#1d2a55"), rough=0.6)
    part((0.12, 0.075, 0.003), (0.0, 0.025, 0.008), paper, "note")
    for i in range(4):  # handwriting scribble lines
        part((0.085 - 0.015 * (i % 2), 0.0035, 0.0008), (-0.005, 0.048 - i * 0.015, 0.0099), ink, f"line{i}")
    P.point("boxglow", (0, 1.3, 1.05), 5, color=P.hexc("#ffd8a0"), radius=0.1)
    energy(chand, [(1, 160), (s[3] - 1, 160), (s[3], 70), (END, 60)], const=True)
    P.cut_camera([
        (1, (0.0, 0.55, 1.22), (0, 1.75, 0.95), 32, (0.0, 0.75, 1.18), s[1], (0, 1.45, 0.86), 40),
        (s[1], (0.0, 1.2, 1.22), (0, 1.38, 0.775), 36, (0.0, 1.25, 1.12), s[2], (0, 1.38, 0.775), 42),
        (s[2], (0.0, 1.30, 1.0), (0.0, 1.405, 0.774), 36, (0.0, 1.35, 0.96), s[3], (0.0, 1.405, 0.774), 44),
        (s[3], (0.0, 1.0, 1.2), (0, 2.32, 1.28), 52, (0.0, 1.25, 1.2), s[4], (0, 2.32, 1.3), 62),
        (s[4], (0.0, 0.45, 1.25), (0, 2.32, 1.2), 34, (0.0, 0.75, 1.22), END + 1, (0, 2.32, 1.22), 42),
    ])
    shots = [s[0] + 10, s[1] + 15, s[2] + 20, s[3] + 30, s[4] + 40]
else:
    # ---- ASK WHO: she laughs way too long; every photo behind her turns around at once; red rim comes up ----
    P.act(her, [("Sitting_Talking_Loop", 1, 1.4), ("Sitting_Talking_Loop", s[1] - 4, 0.8), ("Sitting_Idle_Loop", s[2] - 4, 0.5),
                ("Sitting_Idle_Loop", s[3], 0.4)])
    laugh = [(1, 0, -14)]
    f = 1
    while f < s[1] - 6:  # head thrown back + shaking: the too-long laugh
        f += 5
        laugh.append((f, 6 if (f // 5) % 2 else -6, -16 if (f // 5) % 2 else -8))
    head(laugh + [(s[1], 10, 2), (s[2], 14, 3), (END, 20, 6)])
    rim = P.area("redrim", (0.0, 3.6, 1.9), (0, 2.32, 1.2), 0, size=1.2, color=P.hexc("#ff2a2a"))
    energy(rim, [(1, 20), (s[1], 60), (s[2] + 20, 220), (END, 260)])
    energy(chand, [(1, 160), (s[2] - 1, 160), (s[2], 60), (END, 55)], const=True)
    # photos turn around (staggered 2 frames) on "turns around"
    turn = s[2] + F(1.6) - 1
    for i in range(5):
        fr = [x for x in bpy.data.objects if x.name == f"frame{i}"][0]
        ph = [x for x in bpy.data.objects if x.name == f"photo{i}"][0]
        piv = bpy.data.objects.new(f"piv{i}", None)
        bpy.context.scene.collection.objects.link(piv)
        piv.location = (fr.location.x, 4.22, fr.location.z)
        bpy.context.view_layer.update()
        for c in (fr, ph):
            mw = c.matrix_world.copy()
            c.parent = piv
            c.matrix_world = mw
        t0 = turn + 2 * i
        P.keyrot(piv, [(1, 0), (t0, 0), (t0 + 7, 180)])
    P.cut_camera([
        (1, (0.0, 0.7, 1.2), (0, 2.32, 1.15), 40, (0.0, 1.05, 1.2), s[1], (0, 2.32, 1.22), 50),
        (s[1], (0.05, 1.2, 1.22), (0, 2.32, 1.32), 60, (0.04, 1.35, 1.22), s[2], (0, 2.32, 1.33), 68),
        (s[2], (0.15, 0.45, 1.45), (0.55, 4.2, 1.65), 30, (0.25, 1.0, 1.5), s[3], (0.45, 4.2, 1.6), 34),
        (s[3], (0.0, 0.35, 1.25), (0.2, 3.0, 1.35), 30, (0.0, 0.6, 1.25), END + 1, (0.15, 3.0, 1.35), 34),
    ])
    shots = [s[0] + 10, s[1] + 20, s[2] + 10, turn + 20, s[3] + 30]

P.setup_render(out, END, preview=preview)
bpy.context.scene.view_settings.exposure = 0.3
if preview:
    P.render_frames(out, shots)
else:
    P.render_frames(out)
