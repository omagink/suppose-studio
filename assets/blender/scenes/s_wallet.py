"""Premium test 4: a stranger drops $500 and nobody saw (what would you do)."""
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
P.world(P.hexc("#1b2440"), 0.9)          # dusk sky
asph = P.mat("asphalt", P.hexc("#2b2d33"), rough=0.55)
walk = P.mat("sidewalk", P.hexc("#8d8a84"), rough=0.8)
P.plane((40, 60), (0, 20, -0.01), material=asph, name="road")
P.box((3.0, 60, 0.15), (-1.0, 20, 0.075), material=walk, name="sidewalkL")
P.box((3.0, 60, 0.15), (5.5, 20, 0.075), material=walk, name="sidewalkR")
B = "buildings_pack_3/"
row = ["2Story_Sign_Mat.glb", "3Story_Balcony_Mat.glb", "2Story_Wide_Mat.glb", "4Story_Center_Mat.glb", "2Story_Columns_Mat.glb", "3Story_Slim_Mat.glb"]
y = 1.0
for i, b in enumerate(row):
    P.prop(B + b, loc=(-4.6, y + 2.5, 0.15), rot=-90, width=5.0)
    y += 5.6
y = 3.0
for i, b in enumerate(reversed(row)):
    P.prop(B + b, loc=(9.0, y + 2.5, 0.15), rot=90, width=5.0)
    y += 5.6
for yy in (2, 12, 22):
    P.prop("street_pack/Streetlight_Single.glb", loc=(0.3, yy, 0.15), rot=180, height=4.0)
    P.point(f"lamp{yy}", (0.9, yy, 3.7), 160, color=P.hexc("#ffbf6e"), radius=0.3)
P.prop("street_pack/Sign_Stop.glb", loc=(0.2, 15.0, 0.15), height=2.4)

stranger = P.character("stranger", P.hexc("#c9ccd4"), loc=(-0.9, 2.2, 0.15), rot=180, joints=P.hexc("#2b2f3a"), rough=0.3)
P.act(stranger, [("Walk_Formal_Loop", 1, 1.0)])
corner = s[2] + 60
P.keyloc(stranger, [(1, (-0.9, 2.2, 0.15)), (corner, (-0.9, 2.2 + (corner - 1) / 30 * 1.35, 0.15)), (corner + 30, (-3.0, 2.2 + (corner + 29) / 30 * 1.35, 0.15))], interp="LINEAR")
P.keyrot(stranger, [(1, 180), (corner - 6, 180), (corner + 10, 100)])

# the wallet: falls out of his pocket on frame 1, bounces, cash sticking out
leather = P.mat("leather", P.hexc("#4a2a17"), rough=0.4, coat=0.3)
cash = P.mat("cash", P.hexc("#7fbf7a"), rough=0.6)
wallet = P.box((0.11, 0.17, 0.025), (0, 0, 0), material=leather, name="wallet", bevel=0.006)
bills = P.box((0.1, 0.12, 0.012), (0, 0.06, 0.004), material=cash, name="bills")
bills.parent = wallet
P.keyloc(wallet, [(1, (-0.75, 2.0, 1.0)), (10, (-0.8, 1.7, 0.17)), (14, (-0.82, 1.6, 0.23)), (19, (-0.84, 1.52, 0.17))])
wallet.rotation_euler = (0.9, 0.4, 0.2)
wallet.keyframe_insert("rotation_euler", frame=1)
wallet.rotation_euler = (0.0, 0.0, 0.5)
wallet.keyframe_insert("rotation_euler", frame=12)

P.area("moon", (6, -6, 10), (0, 6, 0), 900, size=6, color=P.hexc("#8fa6ff"))
P.area("warmshop", (-3.0, 4.5, 1.6), (-0.8, 4.0, 0.8), 240, size=2.0, color=P.hexc("#ffb36b"))

# low angle on the wallet hitting the floor -> look up the street -> look around -> wallet close-up -> choice
P.cut_camera([
    (1, (-0.55, 0.35, 0.32), (-0.82, 1.6, 0.25), 32, (-0.5, 0.55, 0.4), s[1], (-0.85, 2.6, 0.8)),
    (s[1], (-0.4, -1.2, 1.6), (2.0, 8.0, 1.3), 24, (-0.4, -1.1, 1.6), s[2], (-3.0, 9.0, 1.4)),
    (s[2], (-0.6, -0.8, 1.6), (-0.9, 10.0, 1.2), 30, (-0.6, -0.2, 1.6), s[3] - 10, (-1.5, 12.0, 1.2)),
    (s[3] - 10, (-0.6, 0.9, 0.75), (-0.84, 1.52, 0.17), 40, (-0.7, 1.15, 0.5), s[4], (-0.84, 1.52, 0.17), 50),
    (s[4], (-0.2, 0.2, 1.7), (-0.84, 1.6, 0.2), 28, (0.1, -0.4, 1.9), END + 1, (-0.84, 1.6, 0.2), 26),
])
P.setup_render(out, END, preview=preview)
if preview:
    P.render_frames(out, [1, 15, s[1] + 20, s[2] + 40, s[3] + 20, END - 5])
else:
    P.render_frames(out)
