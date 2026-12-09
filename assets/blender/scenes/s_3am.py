"""Premium test 1: someone is standing in your kitchen at 3 AM (POV horror)."""
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import prem as P
bpy = P.bpy

argv = sys.argv[sys.argv.index("--") + 1:]
ep, out = argv[0], argv[1]
preview = "--preview" in argv
n = json.load(open(os.path.join(ep, "narration.json")))
L = n["lines"]
F = P.sec
END = F(n["duration"] + 1.3)

P.reset()
P.world((0.004, 0.006, 0.014), 1.0)
P.plane((8, 6), (0, 1.5, 2.7), rot=(180, 0, 0), material=P.mat("ceil", P.hexc("#3d4350"), rough=0.9), name="ceiling")
P.room(w=7, d=5, h=2.7, floor=P.hexc("#3a2e26"), wall=P.hexc("#5d6470"), left=True, right=True)
K = "house_interior_pack/"
P.prop(K + "Kitchen_Fridge.glb", loc=(-2.2, 3.55, 0), height=1.95)
P.prop(K + "Kitchen_Cabinet1.glb", loc=(-1.1, 3.65, 0), height=0.95)
P.prop(K + "Kitchen_Sink.glb", loc=(0.0, 3.65, 0), height=0.95)
P.prop(K + "Kitchen_Oven.glb", loc=(1.1, 3.65, 0), height=0.95)
P.prop(K + "Kitchen_Cabinet2.glb", loc=(2.2, 3.65, 0), height=0.95)
P.prop(K + "Kitchen_CabinetSmall.glb", loc=(0.0, 3.8, 1.75), height=0.6)
P.prop(K + "Table_RoundSmall.glb", loc=(1.9, 0.4, 0), height=0.75)
P.prop(K + "Chair_2.glb", loc=(2.4, 0.0, 0), rot=60, height=0.9)
P.prop(K + "Light_Ceiling2.glb", loc=(-1.2, 2.4, 2.2), height=0.5)
P.prop(K + "Houseplant_2.glb", loc=(-2.8, 0.2, 0), height=1.1)

# the figure: glossy black mannequin facing the wall
if os.environ.get("FACES"):
    # a woman in a long dark nightdress, long black hair, facing the wall
    fig = P.human("figure", "female", loc=(0.0, 2.75, 0), rot=180, hair=["Hair_Long", "Eyebrows_Female"],
                  outfit={"shirt": P.hexc("#16161b"), "dress": True, "hem": 0.06, "shoes": P.hexc("#070707"), "sleeve": 0.40,
                          "neck": 0.862}, hair_color=P.hexc("#0d0b0a"))
    # real nightgown volume: an open cone from the waist to the ankles, parented to the armature object
    bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=0.34, radius2=0.2, depth=1.02, end_fill_type="NOTHING", location=(0, 0, 0))
    gown = bpy.context.active_object
    gown.name = "gown"
    gown.data.materials.append(P.mat("gown", P.hexc("#16161b"), rough=0.75))
    bpy.ops.object.shade_smooth()
    gown.parent = fig
    gown.location = (0, 0.012, 0.58)
    gown.scale = (1.0, 0.86, 1.0)
else:
    fig = P.character("figure", (0.012, 0.012, 0.014), loc=(0.0, 2.75, 0), rot=180, joints=(0.03, 0.0, 0.0),
                      rough=0.18, coat=0.8, scale=1.04)
t_turn = F(L[3]["start"] + 0.9)
P.act(fig, [("Idle_Loop", 1, 0.45)])
P.keyrot(fig, [(1, 180), (t_turn, 180), (t_turn + 50, 20), (F(L[4]["start"]) + 10, 0)])
P.keyloc(fig, [(1, (0, 2.75, 0)), (t_turn + 40, (0, 2.75, 0)), (END, (0, 2.35, 0))])

# light: cold moonlight from a window on the left, dim warm fridge leak, flickering ceiling bulb, red rim at the turn
P.area("moon", (-3.2, 0.5, 2.4), (0, 2.6, 0.8), 420, size=1.4, color=P.hexc("#9db8ff"), shape="RECTANGLE")
P.area("fill", (2.5, -3, 2.0), (0, 2.5, 1.2), 30, size=3, color=P.hexc("#6d7fb3"))
bulb = P.point("bulb", (-1.2, 2.4, 2.05), 0, color=P.hexc("#ffd9a8"), radius=0.05)
import random
random.seed(4)
fl = []
f = 1
while f < F(L[1]["end"]):
    on = random.random() < 0.55
    fl.append((f, 45 if on else 0))
    f += random.choice([2, 3, 4, 6, 9])
fl.append((f, 0))
for fr, e in fl:
    bulb.data.energy = e
    bulb.data.keyframe_insert("energy", frame=fr)
for fc in P.fcurves(bulb.data):
    for k in fc.keyframe_points:
        k.interpolation = "CONSTANT"
red = P.area("red", (0.0, 3.4, 2.2), (0, 2.6, 1.3), 0, size=1.0, color=P.hexc("#ff1a1a"))
red.data.energy = 0
red.data.keyframe_insert("energy", frame=t_turn)
red.data.energy = 220
red.data.keyframe_insert("energy", frame=t_turn + 45)

# POV camera: already pushing in at frame 1, handheld, punch-in on the turn and the choice
P.camera([
    (1, (0.45, -2.0, 1.62), (0.0, 2.7, 1.3), 32),
    (F(L[2]["start"]), (0.35, -1.6, 1.6), (0.0, 2.7, 1.35), 32),
    (t_turn, (0.25, -0.6, 1.58), (0.0, 2.7, 1.45), 35),
    (t_turn + 50, (0.15, 0.4, 1.6), (0.0, 2.6, 1.66), 45),
    (END, (0.08, 0.95, 1.64), (0.0, 2.35, 1.7), 55),
], fstop=1.8, shake=0.012)

P.setup_render(out, END, preview=preview)
if preview:
    P.render_frames(out, [1, F(L[1]["start"]), F(L[2]["start"]), t_turn + 30, F(L[4]["start"]), END])
else:
    P.render_frames(out)
