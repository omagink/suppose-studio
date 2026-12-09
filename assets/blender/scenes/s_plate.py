"""Psychological horror: your mom sets the table for four. There are only three of you."""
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

P.reset()
o = D.build()
empty_chair = o["chairs"][2]          # left side, x=-0.85
food = P.mat("food", P.hexc("#8a4a22"), rough=0.4)
greens = P.mat("greens", P.hexc("#4f8a3a"), rough=0.6)
for (x, y) in [(0, 1.15), (0, 2.05), (-0.45, 1.6), (0.45, 1.6)]:
    P.prop("house_interior_pack/Plate_1.glb", loc=(x, y, 0.765), width=0.28)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06, location=(x - 0.02, y, 0.79))
    m1 = bpy.context.active_object; m1.scale = (1.2, 1, 0.45); m1.data.materials.append(food); bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.035, location=(x + 0.06, y + 0.03, 0.785))
    m2 = bpy.context.active_object; m2.scale = (1, 1, 0.5); m2.data.materials.append(greens); bpy.ops.object.shade_smooth()
P.point("lamp2", (0, 1.6, 1.9), 40, color=P.hexc("#ffcf96"), radius=0.4)

if os.environ.get("FACES"):
    mom = P.human("mom", "female", loc=(-0.35, 2.55, 0), rot=-30, hair=["Hair_Buns", "Eyebrows_Female"],
                  outfit={"shirt": P.hexc("#2f5d8a"), "pants": P.hexc("#2d2a33"), "shoes": P.hexc("#3a2a20"), "sleeve": 0.3},
                  hair_color=P.hexc("#4a2c18"))
    dad = P.human("dad", "male", loc=(0.55, 1.6, 0), rot=-90, hair=["Hair_SimpleParted", "Hair_Beard", "Eyebrows_Regular"],
                  outfit={"shirt": P.hexc("#4f7a5a"), "pants": P.hexc("#23262e"), "sleeve": 0.24}, hair_color=P.hexc("#2a1d14"))
else:
    mom = P.character("mom", P.hexc("#e8a46a"), loc=(-0.35, 2.55, 0), rot=-30, joints=P.hexc("#7a4a26"), rough=0.3)
    dad = P.character("dad", P.hexc("#6fae7b"), loc=(0.55, 1.6, 0), rot=-90, joints=P.hexc("#2f5a38"), rough=0.3)
sit_mom = s[2] + 10
P.act(mom, [("PickUp_Table", 1), ("Idle_Loop", 45), ("Sitting_Enter", sit_mom - 20), ("Sitting_Idle_Loop", sit_mom + 15),
            ("Sitting_Talking_Loop", s[3] - 4), ("Sitting_Idle_Loop", s[4], 0.5)])
P.keyloc(mom, [(1, (-0.35, 2.55, 0)), (sit_mom - 25, (-0.35, 2.55, 0)), (sit_mom - 5, (0.0, 2.32, 0))])
P.keyrot(mom, [(1, -30), (sit_mom - 25, -30), (sit_mom - 5, 0)])
P.act(dad, [("Sitting_Idle_Loop", 1), ("Sitting_Idle03_Loop", s[2])])
hb = mom.pose.bones["Head"]
hb.rotation_mode = "XYZ"
for fr, a in [(sit_mom, 0), (sit_mom + 20, -40), (s[3] - 4, -40), (s[3] + 10, 0), (s[4], 0), (s[4] + 25, -45), (END, -48)]:
    hb.rotation_euler = (0, 0, math.radians(a))
    hb.keyframe_insert("rotation_euler", frame=fr)
# the empty chair slides out by itself at the end
P.keyloc(empty_chair, [(s[4] + 20, (-0.85, 1.6, 0)), (s[4] + 60, (-1.0, 1.52, 0))])
P.keyrot(empty_chair, [(s[4] + 20, math.degrees(empty_chair.rotation_euler[2])), (s[4] + 60, math.degrees(empty_chair.rotation_euler[2]) - 28)])

P.cut_camera([
    (1, (0.25, 0.4, 1.25), (-0.3, 2.2, 0.95), 32, (0.2, 0.55, 1.25), s[1], (-0.3, 2.2, 1.0), 34),
    (s[1], (0.0, -0.4, 1.5), (0, 1.8, 0.85), 18, (0.0, -0.2, 1.48), s[2], (0, 1.8, 0.85), 19),
    (s[2], (-0.25, 1.05, 1.1), (-0.45, 1.6, 0.78), 40, (-0.2, 1.15, 1.05), s[2] + 40, (-0.45, 1.6, 0.8), 44),
    (s[2] + 40, (0.1, 0.45, 1.2), (0, 2.32, 1.05), 40, (0.08, 0.6, 1.2), s[4], (0, 2.32, 1.1), 44),
    # payoff: wide on the table, mom tilting her head at the empty chair as it slides out by itself
    (s[4], (0.86, 0.38, 1.45), (-0.40, 1.98, 0.95), 20, (0.85, 0.40, 1.45), END + 1, (-0.40, 1.98, 0.95), 20),
])
P.setup_render(out, END, preview=preview)
bpy.context.scene.view_settings.exposure = 0.3
if preview:
    P.render_frames(out, [s[4] + 10, s[4] + 60, END - 1] if os.environ.get('PV_END') else [1, s[1] + 20, s[2] + 20, s[3] + 20, s[4] + 10, s[4] + 50, END - 5])
else:
    P.render_frames(out)
