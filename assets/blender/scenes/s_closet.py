"""Premium horror 5: the closet door was closed when you fell asleep (POV from bed)."""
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
P.world(P.hexc("#03050c"), 1.0)
wall = P.mat("wall", P.hexc("#3d4560"), rough=0.85)
P.plane((10, 10), (0, 1, 0), material=P.mat("floor", P.hexc("#2b2320"), rough=0.4), name="floor")
# back wall with a closet opening (door hinged on the left edge)
P.box((2.0, 0.12, 2.7), (-1.55, 3.0, 1.35), material=wall, name="wL")
P.box((2.0, 0.12, 2.7), (1.55, 3.0, 1.35), material=wall, name="wR")
P.box((1.1, 0.12, 0.62), (0, 3.0, 2.39), material=wall, name="wT")
P.box((0.12, 6, 2.7), (2.5, 1.0, 1.35), material=wall, name="side")
P.plane((8, 8), (0, 1, 2.7), rot=(180, 0, 0), material=P.mat("ceil", P.hexc("#232838"), rough=0.9), name="ceil")
# closet interior (pitch dark box)
dark = P.mat("closet", P.hexc("#0b0b0e"), rough=0.9)
P.box((1.2, 0.05, 2.2), (0, 3.9, 1.1), material=dark, name="cback")
P.box((0.05, 0.9, 2.2), (-0.6, 3.45, 1.1), material=dark, name="cL")
P.box((0.05, 0.9, 2.2), (0.6, 3.45, 1.1), material=dark, name="cR")
hinge = bpy.data.objects.new("hinge", None)
bpy.context.scene.collection.objects.link(hinge)
hinge.location = (-0.52, 2.98, 0)
door = P.prop("house_interior_pack/Door_4.glb", loc=(0.52, 0, 0.01), height=2.06, tint=P.hexc("#d9d2c4"))
door.parent = hinge
hinge.rotation_mode = "XYZ"
for fr, a in [(1, -10), (s[1] - 4, -10), (s[1] + 10, -16), (s[2] + 20, -16), (s[2] + 45, -30), (END, -32)]:
    hinge.rotation_euler = (0, 0, math.radians(a))
    hinge.keyframe_insert("rotation_euler", frame=fr)
P.prop("house_interior_pack/Window_Large2.glb", loc=(-2.4, 3.0, 0.9), height=1.4)
P.prop("house_interior_pack/NightStand_2.glb", loc=(1.6, 0.0, 0), height=0.55)
P.prop("house_interior_pack/Light_Desk.glb", loc=(1.6, 0.0, 0.55), height=0.45)
P.prop("house_interior_pack/Carpet_2.glb", loc=(0, 1.5, 0.005), width=2.0)
P.prop("house_interior_pack/Bookshelf.glb", loc=(-1.75, 2.75, 0), height=1.8)
P.prop("house_interior_pack/Houseplant_7.glb", loc=(1.3, 2.7, 0), height=1.1)
inner = P.point("inner", (0.4, 3.2, 2.0), 6, color=P.hexc("#9fb4ff"), radius=0.2)
# blanket edge in the foreground (you are lying in bed)
blanket = P.mat("blanket", P.hexc("#5c6f9e"), rough=0.9)
bl = P.box((2.4, 0.9, 0.3), (0.1, -0.95, 0.66), material=blanket, name="blanket", bevel=0.12)
bl.rotation_euler = (math.radians(-8), 0, 0)

# the thing in the closet: only a shoulder and head lean into the gap
fig = P.character("thing", (0.012, 0.012, 0.014), loc=(0.32, 3.45, 0), rot=-160, joints=(0.05, 0, 0), rough=0.2, coat=0.8)
P.act(fig, [("Idle_Loop", 1, 0.25)])
hb = fig.pose.bones["Head"]
hb.rotation_mode = "XYZ"
for fr, a in [(1, 0), (s[2], 0), (s[2] + 40, 28), (END, 32)]:
    hb.rotation_euler = (math.radians(a * 0.3), 0, math.radians(a))
    hb.keyframe_insert("rotation_euler", frame=fr)
P.keyloc(fig, [(1, (0.32, 3.45, 0)), (s[2], (0.32, 3.45, 0)), (s[2] + 45, (0.38, 3.2, 0)), (END, (0.4, 3.15, 0))])

P.area("moon", (-2.3, 2.6, 1.8), (0.3, 2.6, 0.9), 220, size=1.2, color=P.hexc("#7c96ff"), shape="RECTANGLE")
P.area("fill", (0, -2.0, 2.2), (0, 2.5, 1.0), 18, size=3, color=P.hexc("#4b5a9a"))
red = P.point("eyes", (0.45, 2.95, 1.65), 0, color=P.hexc("#ff1b1b"), radius=0.05)
for fr, e in [(s[2] + 20, 0), (s[2] + 50, 10), (END, 14)]:
    red.data.energy = e
    red.data.keyframe_insert("energy", frame=fr)

# POV from the pillow: tiny breathing drift; slow creep toward the gap
P.camera([
    (1, (0.3, -1.55, 0.88), (0.0, 3.0, 1.05), 26),
    (s[1], (0.28, -1.5, 0.88), (0.0, 3.0, 1.15), 30),
    (s[2], (0.26, -1.45, 0.9), (0.1, 3.1, 1.3), 36),
    (END, (0.26, -1.3, 0.92), (0.33, 3.2, 1.58), 62),
], fstop=1.8, shake=0.005)
P.setup_render(out, END, preview=preview)
bpy.context.scene.view_settings.exposure = 0.5
if preview:
    P.render_frames(out, [1, s[1] + 15, s[2] + 50, END - 5])
else:
    P.render_frames(out)
