"""Premium horror 3: your reflection moves a second too late (first person, bathroom mirror)."""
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
P.world(P.hexc("#05060a"), 1.0)
tile = P.mat("tile", P.hexc("#9fb3b8"), rough=0.25, coat=0.4)
tile2 = P.mat("tile2", P.hexc("#93a6ab"), rough=0.3)
floor = P.mat("floor", P.hexc("#2e3436"), rough=0.3)
# real bathroom: wall at y=1.0 with a mirror opening (1.0 x 1.1) at z 1.05..2.15
P.plane((8, 8), (0, -1, 0), material=floor, name="floor")
P.box((1.6, 0.1, 2.7), (-1.3, 1.0, 1.35), material=tile, name="wL")
P.box((1.6, 0.1, 2.7), (1.3, 1.0, 1.35), material=tile, name="wR")
P.box((1.0, 0.1, 1.05), (0, 1.0, 0.525), material=tile, name="wB")
P.box((1.0, 0.1, 0.55), (0, 1.0, 2.425), material=tile, name="wT")
frame = P.mat("frame", P.hexc("#c9b27a"), rough=0.25, metal=1.0)
for d, l, xx, zz in [((1.08, 0.06, 0.05), "fb", 0, 1.03), ((1.08, 0.06, 0.05), "ft", 0, 2.17), ((0.05, 0.06, 1.16), "fl", -0.52, 1.6), ((0.05, 0.06, 1.16), "fr", 0.52, 1.6)]:
    P.box(d, (xx, 0.94, zz), material=frame, name=l)
P.prop("house_interior_pack/Bathroom_Sink.glb", loc=(0, 0.7, 0), height=0.9)
P.prop("house_interior_pack/Bathroom_Towel.glb", loc=(-0.9, 0.93, 1.2), height=0.6)
# faint glass: barely-there reflective film
glass = P.mat("glass", P.hexc("#b9c8cc"), rough=0.05)
gb = glass.node_tree.nodes["Principled BSDF"]
gb.inputs["Alpha"].default_value = 0.03
P.plane((1.0, 1.1), (0, 0.97, 1.6), rot=(90, 0, 0), material=glass, name="glass")

# the "reflected" room behind the mirror: mirror image of the space behind you
P.plane((4, 4), (0, 3.0, 0), material=floor, name="rfloor")
P.box((4, 0.1, 2.7), (0, 4.6, 1.35), material=tile2, name="rback")
P.box((0.1, 3.6, 2.7), (-1.5, 2.8, 1.35), material=tile2, name="rL")
P.box((0.1, 3.6, 2.7), (1.5, 2.8, 1.35), material=tile2, name="rR")
P.plane((4, 4), (0, 3.0, 2.7), rot=(180, 0, 0), material=P.mat("rceil", P.hexc("#7d8c90"), rough=0.9), name="rceil")
P.prop("house_interior_pack/Door_3.glb", loc=(0.7, 4.53, 0), height=2.05)
P.prop("house_interior_pack/Bathroom_Shower1.glb", loc=(-0.95, 3.9, 0), height=2.0)
P.prop("house_interior_pack/Light_Ceiling1.glb", loc=(0, 3.0, 2.45), height=0.3)

if os.environ.get("FACES"):
    me = P.human("reflection", "male", loc=(0, 2.35, 0), rot=0, hair=["Hair_SimpleParted", "Eyebrows_Regular"],
                 outfit={"shirt": P.hexc("#2e3a4f"), "pants": P.hexc("#1f2124"), "sleeve": 0.26, "neck": 0.862}, hair_color=P.hexc("#2a1b12"))
else:
    me = P.character("reflection", P.hexc("#e6d9c8"), loc=(0, 2.35, 0), rot=0, joints=P.hexc("#7a6a58"), rough=0.3)
late = max(30, F(L[1]["end"]) - s[1] - 30)
P.act(me, [
    ("Spell_Simple_Enter", 1),          # reflection starts reaching for the glass on its own while the camera punches in
    ("Idle_LookAround_Loop", 34, 0.7),
    ("Idle_Loop", s[1] - 10, 0.8),
    ("Spell_Simple_Enter", s[1] + late),
    ("Spell_Simple_Idle_Loop", s[1] + late + 30),
    ("Idle_Loop", s[2] + 10, 0.5),
    ("Walk_Loop", s[3], 0.55),
    ("Idle_Loop", s[4] + 15, 0.3),
])
P.keyloc(me, [(1, (0, 2.35, 0)), (s[3], (0, 2.35, 0)), (s[4] + 15, (0, 1.45, 0)), (END, (0, 1.4, 0))], interp="LINEAR")
hb = me.pose.bones["Head"]
hb.rotation_mode = "XYZ"
for fr, a in [(s[3], 0), (s[3] + 30, 18), (END, 22)]:
    hb.rotation_euler = (0, 0, math.radians(a))
    hb.keyframe_insert("rotation_euler", frame=fr)

# light: warm vanity over the real sink, cold light in the reflection that turns red when it stops copying you
P.area("vanity", (0, 0.3, 2.5), (0, 1.5, 1.3), 160, size=0.8, color=P.hexc("#ffe2bd"))
rl = P.point("rlight", (0, 2.8, 2.3), 55, color=P.hexc("#d8ecff"), radius=0.3)
for fr, e, c in [(1, 55, "#d8ecff"), (s[3] - 1, 55, "#d8ecff"), (s[3] + 1, 10, "#ff2a2a"), (s[3] + 4, 80, "#ff2a2a"), (s[3] + 7, 12, "#ff2a2a"), (s[3] + 10, 90, "#ff2a2a")]:
    rl.data.energy = e
    rl.data.color = P.hexc(c)
    rl.data.keyframe_insert("energy", frame=fr)
    rl.data.keyframe_insert("color", frame=fr)
for fc in P.fcurves(rl.data):
    for k in fc.keyframe_points:
        k.interpolation = "CONSTANT"

# first-person camera at your eye height, standing at the sink; slow drift in, flinch back on "it doesn't"
P.camera([
    (1, (0.05, -0.75, 1.62), (0, 2.35, 1.3), 24),       # zoom-punch in over the first 8 frames
    (9, (0.05, -0.42, 1.62), (0, 2.35, 1.3), 29),
    (s[1], (0.03, -0.2, 1.62), (0, 2.35, 1.35), 30),
    (s[3], (0.0, 0.1, 1.6), (0, 2.2, 1.5), 34),
    (s[3] + 8, (0.06, -0.2, 1.63), (0, 2.0, 1.52), 34),
    (END, (0.0, 0.25, 1.6), (0, 1.5, 1.55), 40),
], fstop=2.0, shake=0.006)
P.setup_render(out, END, preview=preview)
if preview:
    P.render_frames(out, [1, s[1] + late + 30, s[3] + 12, END - 5])
else:
    P.render_frames(out)
