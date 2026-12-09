"""Premium test 2: rent is due tomorrow, every roommate (comedy, share bait)."""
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
P.world(P.hexc("#c9d6ea"), 0.35)
P.room(w=7, d=5, h=2.8, floor=P.hexc("#8a5a3c"), wall=P.hexc("#e8dccb"), left=True, right=True)
P.plane((8, 6), (0, 1.5, 2.8), rot=(180, 0, 0), material=P.mat("ceil", P.hexc("#f2ece2"), rough=0.9), name="ceiling")
K = "house_interior_pack/"
P.prop(K + "Couch_Large2.glb", loc=(-0.6, 3.35, 0), height=0.85)
P.prop(K + "Carpet_Round.glb", loc=(0, 1.2, 0.005), width=3.2)
P.prop(K + "Houseplant_5.glb", loc=(-2.9, 3.4, 0), height=1.5)
P.prop(K + "Light_Floor2.glb", loc=(1.2, 3.5, 0), height=1.7)
P.prop(K + "Door_1.glb", loc=(2.55, 3.93, 0), height=2.1)
P.prop(K + "Bookshelf.glb", loc=(-3.3, 1.6, 0), rot=90, height=1.9)
P.prop(K + "Window_Large1.glb", loc=(-1.4, 3.93, 1.0), height=1.3)

C = {
    "paid": P.character("paid", P.hexc("#3ccf6e"), loc=(-1.35, 1.0, 0), rot=10),
    "short": P.character("short", P.hexc("#ffc531"), loc=(-0.45, 1.1, 0), rot=0),
    "gf": P.character("gf", P.hexc("#3f8cff"), loc=(0.45, 1.1, 0), rot=0),
    "cry": P.character("cry", P.hexc("#ff5fa8"), loc=(1.35, 1.0, 0), rot=-10),
}
P.act(C["paid"], [("Idle_Loop", 1), ("Celebration", s[1] - 4), ("Dance_Loop", s[2] + 40)])
P.act(C["short"], [("Idle_LookAround_Loop", 1), ("Idle_Talking_Loop", s[2] - 4)])
P.act(C["gf"], [("Idle_Loop", 1, 1.1), ("Turn90_R", s[3] - 4), ("Jog_Fwd_Loop", s[3] + 14)])
P.keyrot(C["gf"], [(1, 0), (s[3] + 12, 0), (s[3] + 20, 120)])
P.keyloc(C["gf"], [(1, (0.45, 1.1, 0)), (s[3] + 14, (0.45, 1.1, 0)), (s[3] + 40, (1.7, 2.6, 0)), (s[4], (2.55, 4.3, 0))], interp="LINEAR")
P.act(C["cry"], [("Idle_Tired_Loop", 1), ("Crying", s[4] - 4), ("GroundSit_Enter", s[4] + 38), ("GroundSit_Idle_Loop", s[4] + 75)])

P.area("sun", (-3.2, 3.0, 2.4), (0, 1.0, 1.0), 900, size=2.5, color=P.hexc("#ffe2b8"), shape="RECTANGLE")
P.area("fill", (2.5, -3.5, 2.4), (0, 1.0, 1.0), 260, size=4, color=P.hexc("#dfe8ff"))
P.area("rim", (0, 3.6, 2.6), (0, 1.0, 1.2), 300, size=2, color=P.hexc("#ffd6a0"))

H = 1.25
P.cut_camera([
    (1, (0.0, -3.9, 1.35), (0, 1.0, 1.0), 24, (0.0, -3.0, 1.3), s[1]),
    (s[1], (-1.05, -1.6, 1.3), (-1.35, 1.0, 1.05), 36, (-1.2, -0.9, 1.28), s[2]),
    (s[2], (-0.2, -1.6, 1.3), (-0.45, 1.1, 1.05), 36, (-0.35, -0.9, 1.28), s[3]),
    (s[3], (0.0, -1.8, 1.45), (0.7, 1.6, 1.1), 28, (0.3, -1.2, 1.45), s[4], (2.0, 3.0, 1.1), 26),
    (s[4], (1.6, -1.5, 1.2), (1.35, 1.0, 1.05), 34, (1.5, -0.9, 1.0), s[5], (1.35, 1.0, 0.55)),
    (s[5], (0.0, -2.6, 1.3), (0, 1.2, 0.95), 24, (0.0, -3.9, 1.45), END + 1),
])
P.setup_render(out, END, preview=preview)
if preview:
    P.render_frames(out, [1, s[1] + 20, s[2] + 20, s[3] + 30, s[4] + 40, END - 5])
else:
    P.render_frames(out)
