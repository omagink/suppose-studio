"""Premium test 3: rock paper scissors against the viewer (game-show studio)."""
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
shoot = s[2]          # "Shoot!"
reveal = s[3]         # "Paper! ..."

P.reset()
P.world(P.hexc("#0b0820"), 1.0)
floor = P.mat("stage", P.hexc("#1a1238"), rough=0.28, coat=0.5)
P.plane((20, 20), (0, 0, 0), material=floor, name="floor")
P.plane((20, 8), (0, 4.0, 3.0), rot=(90, 0, 0), material=P.mat("back", P.hexc("#140c2e"), rough=0.7), name="back")
# glowing stage ring + light bars behind the player
ring = P.mat("ring", (0, 0, 0), emit=P.hexc("#ff3cac"), strength=6)
bpy = P.bpy
bpy.ops.mesh.primitive_torus_add(major_radius=1.2, minor_radius=0.025, location=(0, 1.2, 0.02))
bpy.context.active_object.data.materials.append(ring)
for i, x in enumerate([-2.4, -1.6, 1.6, 2.4]):
    col = P.hexc("#3ec5ff") if i % 2 == 0 else P.hexc("#ff3cac")
    P.box((0.12, 0.12, 3.2), (x, 3.6, 1.6), material=P.mat(f"bar{i}", (0, 0, 0), emit=col, strength=8), name=f"bar{i}")

hero = P.character("hero", P.hexc("#f4f1ea"), loc=(0, 1.2, 0), rot=0, joints=P.hexc("#ff3cac"), rough=0.25, coat=0.6)
P.act(hero, [
    ("Idle_Loop", 1),
    ("Idle_Rock", s[1] - 6),
    ("Idle_Paper", shoot - 2),
    ("Celebration", reveal + 20),
    ("Idle_Talking_Loop", s[4] - 4),
])
P.area("key", (-2.0, -2.0, 3.0), (0, 1.2, 1.2), 700, size=2.0, color=P.hexc("#fff2e6"))
P.area("rimL", (-2.5, 3.0, 2.2), (0, 1.2, 1.3), 500, size=1.0, color=P.hexc("#3ec5ff"))
P.area("rimR", (2.5, 3.0, 2.2), (0, 1.2, 1.3), 500, size=1.0, color=P.hexc("#ff3cac"))
flash = P.point("flash", (0, -0.5, 2.5), 0, color=(1, 1, 1), radius=0.5)
for fr, e in [(shoot - 1, 0), (shoot, 1500), (shoot + 8, 0)]:
    flash.data.energy = e
    flash.data.keyframe_insert("energy", frame=fr)

# camera: crash zoom on frame 1, punch-ins on each count, hand close-up at the reveal, pull back
c1 = F(L[1]["start"])
dur1 = (F(L[1]["end"]) - c1)
beats = [c1, c1 + dur1 // 3, c1 + 2 * dur1 // 3]
try:
    W = json.load(open(os.path.join(ep, "captions.words.json")))
    nums = [F(w["s"]) for w in W if w["w"].lower().strip(",.!?") in ("three", "two", "one") and w["s"] > 3.0][:3]
    if len(nums) == 3:
        beats = nums
except Exception:
    pass
bpy.context.scene.frame_set(shoot + 12)
bpy.context.view_layer.update()
from mathutils import Vector
hand = hero.matrix_world @ hero.pose.bones["hand_r"].head
print("HAND", hand)
hx, hy, hz = hand.x, hand.y, hand.z
P.cut_camera([
    (1, (0.0, -6.0, 1.6), (0, 1.2, 1.35), 30, (0.0, -2.6, 1.45), s[1]),
    (beats[0], (0.0, -2.6, 1.45), (0, 1.2, 1.4), 34, (0.0, -2.5, 1.45), beats[1]),
    (beats[1], (0.0, -2.1, 1.45), (0, 1.2, 1.45), 38, (0.0, -2.0, 1.45), beats[2]),
    (beats[2], (0.0, -1.6, 1.45), (0, 1.2, 1.5), 42, (0.0, -1.5, 1.45), shoot),
    (shoot, (0.25, -1.1, 1.35), (0.0, 1.2, 1.15), 38, (0.2, -0.8, 1.3), reveal + 20, (0.0, 1.2, 1.15), 40),
    (reveal + 20, (0.0, -3.2, 1.5), (0, 1.2, 1.2), 30, (0.0, -3.8, 1.55), END + 1),
])
P.setup_render(out, END, preview=preview)
if preview:
    P.render_frames(out, [1, beats[1] + 4, shoot + 10, reveal + 40, END - 5])
else:
    P.render_frames(out)
