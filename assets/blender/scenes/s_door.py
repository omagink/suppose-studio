"""Premium horror 2: 2 AM knock, the neighbor through the peephole is out of town."""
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
P.world(P.hexc("#03040a"), 1.0)
wall = P.mat("wall", P.hexc("#4a4f5e"), rough=0.85)
P.plane((10, 10), (0, 0, 0), material=P.mat("floor", P.hexc("#3b2f27"), rough=0.4), name="floor")
# inside: hallway wall with the front door (door sits in a gap in the wall)
P.box((1.6, 0.12, 2.8), (-1.3, 2.0, 1.4), material=wall, name="wL")
P.box((1.6, 0.12, 2.8), (1.3, 2.0, 1.4), material=wall, name="wR")
P.box((1.0, 0.12, 0.6), (0, 2.0, 2.4), material=wall, name="wTop")
P.box((0.12, 4, 2.8), (-1.8, 0.0, 1.4), material=wall, name="sideL")
P.plane((6, 6), (0, 0, 2.8), rot=(180, 0, 0), material=P.mat("ceil", P.hexc("#2a2d36"), rough=0.9), name="ceil")
door = P.prop("house_interior_pack/Door_2.glb", loc=(0, 2.0, 0.02), height=2.08, tint=P.hexc("#5a3a26"))
# light leaking under the door: 3 segments so the middle ones can go dark (feet outside)
leak = []
for i, x in enumerate([-0.34, -0.11, 0.11, 0.34]):
    m = P.mat(f"leak{i}", (0, 0, 0), emit=P.hexc("#ffd8a0"), strength=6)
    b = P.box((0.22, 0.03, 0.012), (x, 1.93, 0.006), material=m, name=f"leak{i}")
    leak.append(m)
P.point("leakglow", (0, 1.8, 0.03), 6, color=P.hexc("#ffcf8f"), radius=0.2)
P.prop("house_interior_pack/Houseplant_4.glb", loc=(-1.45, 1.75, 0), height=1.0)
P.prop("house_interior_pack/Drawer_2.glb", loc=(1.45, 1.75, 0), height=0.85)
P.prop("house_interior_pack/Light_Desk.glb", loc=(1.45, 1.75, 0.85), height=0.4)
P.point("lamp", (1.4, 1.6, 1.2), 25, color=P.hexc("#ffb36b"), radius=0.1)
P.prop("house_interior_pack/Carpet_1.glb", loc=(0, 0.7, 0.005), width=1.6)
P.area("moon", (-1.5, -1.5, 2.5), (0, 2, 1), 160, size=1.5, color=P.hexc("#7c8fd6"))

# outside corridor (only seen through the peephole)
P.box((6, 0.1, 3), (0, 6.0, 1.5), material=P.mat("corr", P.hexc("#6b6a5c"), rough=0.8), name="corrback")
P.box((0.1, 4, 3), (-1.4, 4.0, 1.5), material=P.mat("corrL", P.hexc("#5e5d52"), rough=0.8), name="corrL")
P.box((0.1, 4, 3), (1.4, 4.0, 1.5), material=P.mat("corrR", P.hexc("#5e5d52"), rough=0.8), name="corrR")
tube = P.point("tube", (0.0, 4.4, 2.7), 0, color=P.hexc("#d9ffe8"), radius=0.4)
import random
random.seed(9)
f = 1
while f < END:
    tube.data.energy = random.choice([90, 90, 90, 35, 50])
    tube.data.keyframe_insert("energy", frame=f)
    f += random.choice([3, 5, 8, 12])
for fc in P.fcurves(tube.data):
    for k in fc.keyframe_points:
        k.interpolation = "CONSTANT"
if os.environ.get("FACES"):
    nb = P.human("neighbor", "male", loc=(0.02, 2.62, 0), rot=0, hair=["Hair_Buzzed", "Hair_Beard", "Eyebrows_Regular"],
                 outfit={"shirt": P.hexc("#33402f"), "pants": P.hexc("#2a2d36"), "sleeve": 0.3, "neck": 0.862}, hair_color=P.hexc("#3b2a1c"))
else:
    nb = P.character("neighbor", P.hexc("#9aa3b5"), loc=(0.02, 2.62, 0), rot=0, joints=P.hexc("#3a3f4c"), rough=0.35)
P.act(nb, [("Idle_Loop", 1, 0.35)])
# cold light from the corridor ceiling just outside the door so his face reads through the peephole
P.spot("faceL", (0.15, 2.2, 2.25), (0.02, 2.62, 1.6), 60, color=P.hexc("#d9ffe8"), angle=40, blend=0.8, radius=0.1)
# head tilt via a pose bone keyframe for the "too close" creep
hb = nb.pose.bones["Head"]
hb.rotation_mode = "XYZ"
for fr, a in [(s[1], 0), (s[1] + 40, 14)]:
    hb.rotation_euler = (0, 0, math.radians(a))
    hb.keyframe_insert("rotation_euler", frame=fr)

# feet shadow: middle leak segments go dark on "he's out of town"
for m in leak[1:3]:
    e = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    for fr, v in [(s[2] - 1, 6), (s[2] + 3, 0.15)]:
        e.default_value = v
        e.keyframe_insert("default_value", frame=fr)

# door knocks: tiny jolts
def knock(fr):
    for d, (yy, r) in enumerate([(0, 0), (0.012, 0.6), (0, 0), (0.008, -0.4), (0, 0)]):
        door.location = (0, 2.0 + yy, 0.02)
        door.keyframe_insert("location", frame=fr + d)
        door.rotation_euler = (0, 0, math.radians(r))
        door.keyframe_insert("rotation_euler", frame=fr + d)
for kf in [1, 9, 17, F(L[0]["end"]) - 10, s[3] + 15, s[3] + 23, s[3] + 31]:
    knock(kf)

# cameras: inside POV (cuts) + fisheye peephole camera outside the door looking at the neighbor
cam, tgt = P.cut_camera([
    (1, (0.0, -0.6, 1.5), (0, 2.0, 1.15), 30, (0.0, 0.35, 1.55), s[1], (0, 2.0, 1.35), 32),
    (s[2], (0.0, 1.0, 0.16), (0, 1.95, 0.02), 28, (0.0, 1.25, 0.14), s[3]),
    (s[3], (0.0, -0.2, 1.6), (0, 2.0, 1.3), 30, (0.0, 0.85, 1.6), END + 1, (0, 2.0, 1.45), 32),
])
pc = bpy.data.cameras.new("peep")
pc.type = "PANO"
try:
    pc.panorama_type = "FISHEYE_EQUISOLID"
    pc.fisheye_fov = math.radians(175)
    pc.fisheye_lens = 7
except Exception:
    pc.cycles.panorama_type = "FISHEYE_EQUISOLID"
peep = bpy.data.objects.new("peep", pc)
bpy.context.scene.collection.objects.link(peep)
peep.location = (0.0, 2.2, 1.62)
peep.rotation_euler = (math.radians(90), 0, 0)
for fr, y in [(s[1], 2.2), (s[2] - 1, 2.26)]:
    peep.location = (0, y, 1.62)
    peep.keyframe_insert("location", frame=fr)
sc = bpy.context.scene
for fr, c in [(1, cam), (s[1], peep), (s[2], cam)]:
    mk = sc.timeline_markers.new(f"m{fr}", frame=fr)
    mk.camera = c

P.setup_render(out, END, preview=preview)
bpy.context.scene.view_settings.exposure = 0.8
if preview:
    P.render_frames(out, [1, s[1] + 20, s[2] + 20, s[3] + 20, END - 5])
else:
    P.render_frames(out)
