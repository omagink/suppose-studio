"""Premium horror 4: the streetlights behind you go out one by one, someone gets closer."""
import sys, os, json, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import prem as P
bpy = P.bpy

argv = sys.argv[sys.argv.index("--") + 1:]
ep, out = argv[0], argv[1]
preview = "--preview" in argv
n = json.load(open(os.path.join(ep, "narration.json")))
L = n["lines"]
F = P.sec
END = F(n["duration"] + 1.2)
s = [F(l["start"]) for l in L]

P.reset()
P.world(P.hexc("#060a18"), 1.0)
asph = P.mat("asphalt", P.hexc("#22242a"), rough=0.35, coat=0.3)  # damp road
walk = P.mat("sidewalk", P.hexc("#6f6c67"), rough=0.7)
P.plane((40, 80), (0, 30, -0.01), material=asph, name="road")
P.box((3.0, 80, 0.15), (-1.2, 30, 0.075), material=walk, name="sidewalkL")
P.box((3.0, 80, 0.15), (6.2, 30, 0.075), material=walk, name="sidewalkR")
B = "buildings_pack_3/"
row = ["2Story_Sign_Mat.glb", "3Story_Balcony_Mat.glb", "2Story_Wide_Mat.glb", "4Story_Center_Mat.glb", "2Story_Columns_Mat.glb", "3Story_Slim_Mat.glb", "2Story_Mat.glb"]
y = -2.0
for b in row:
    P.prop(B + b, loc=(-5.0, y + 2.5, 0.15), rot=-90, width=5.0, tint=None)
    y += 5.6
y = 0.0
for b in reversed(row):
    P.prop(B + b, loc=(10.0, y + 2.5, 0.15), rot=90, width=5.0)
    y += 5.6

LY = [5, 11, 17, 23, 29, 35]
lamps = []
for yy in LY:
    P.prop("street_pack/Streetlight_Single.glb", loc=(0.1, yy, 0.15), rot=180, height=4.2)
    sp = P.spot(f"lamp{yy}", (0.9, yy, 4.0), (0.9, yy, 0), 900, color=P.hexc("#ffb866"), angle=80, blend=0.6, radius=0.15)
    bulb = P.box((0.25, 0.25, 0.05), (0.9, yy, 4.05), material=P.mat(f"bulb{yy}", (0, 0, 0), emit=P.hexc("#ffcf8a"), strength=20), name=f"bulb{yy}")
    lamps.append((yy, sp, bulb))

# lights die from far to near
dies = {35: 1 + 12, 29: 1 + 30, 23: s[1] - 14, 17: s[2] + 12, 11: END + 100, 5: END + 100}
for yy, sp, bulb in lamps:
    t = dies[yy]
    em = bulb.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    seq = [(1, 1), (t - 5, 1), (t - 4, 0.2), (t - 3, 1), (t - 1, 0.1), (t, 0)]
    if yy == 11:
        seq = [(1, 1)]
    if yy == 5:
        seq = [(1, 1), (s[3] + 10, 1), (s[3] + 11, 0.3), (s[3] + 14, 1), (s[3] + 30, 1), (s[3] + 31, 0.15), (s[3] + 33, 1)]
    for fr, v in seq:
        sp.data.energy = 900 * v
        sp.data.keyframe_insert("energy", frame=fr)
        em.default_value = 20 * v
        em.keyframe_insert("default_value", frame=fr)
    for idb in (sp.data, bulb.data.materials[0].node_tree):
        for fc in P.fcurves(idb):
            for k in fc.keyframe_points:
                k.interpolation = "CONSTANT"

# the figure: under the last lit light (17), then under 11, then under 5 (blinks closer while the light is out)
fig = P.character("figure", (0.01, 0.01, 0.012), loc=(0.8, 17.0, 0.15), rot=180, joints=(0.04, 0, 0), rough=0.2, coat=0.8, scale=1.06)
P.act(fig, [("Idle_Loop", 1, 0.3)])
fig.location = (0.8, 60, 0.15)
fig.keyframe_insert("location", frame=1)
fig.location = (0.8, 17.0, 0.15)
fig.keyframe_insert("location", frame=s[1] - 1)
fig.location = (0.8, 11.0, 0.15)
fig.keyframe_insert("location", frame=s[2] + 12)
fig.location = (0.85, 6.2, 0.15)
fig.keyframe_insert("location", frame=s[3] + 31)
for fc in P.fcurves(fig):
    for k in fc.keyframe_points:
        k.interpolation = "CONSTANT"

P.area("sky", (5, 20, 25), (2, 20, 0), 1500, size=20, color=P.hexc("#5068b8"))
for i, (wx, wy, wz) in enumerate([(-2.45, 8, 3.2), (-2.45, 14, 1.6), (-2.45, 25, 3.0), (7.45, 6, 1.6), (7.45, 19, 3.2), (7.45, 30, 1.6)]):
    P.point(f"win{i}", (wx + (0.4 if wx < 0 else -0.4), wy, wz), 40, color=P.hexc("#ffd89a"), radius=0.4)
# you: turned around on the sidewalk, looking back down the street; breathing handheld camera
P.camera([
    (1, (0.4, -1.5, 1.65), (0.9, 30, 1.3), 26),
    (s[1], (0.4, -1.2, 1.65), (0.85, 17, 1.2), 32),
    (s[2], (0.45, -1.0, 1.62), (0.85, 11, 1.25), 34),
    (s[3], (0.45, -0.7, 1.62), (0.85, 7, 1.35), 38),
    (END, (0.45, -0.3, 1.62), (0.85, 6.2, 1.45), 46),
], fstop=2.2, shake=0.01)
P.setup_render(out, END, preview=preview)
bpy.context.scene.view_settings.exposure = 0.6
if preview:
    P.render_frames(out, [1, s[1] + 15, s[2] + 25, END - 5])
else:
    P.render_frames(out)
