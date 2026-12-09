"""Shared warm dining-room set for the psychological horror stories (Seven Years, The Fourth Plate)."""
import math
import prem as P

K = "house_interior_pack/"


def build(warm=True, photos=None):
    """Dining room: table centred at (0, 1.6). Returns dict of named objects."""
    P.world(P.hexc("#0a0806"), 1.0)
    P.room(w=7, d=5.5, h=2.8, floor=P.hexc("#6b4a33"), wall=P.hexc("#c9b89c"), left=True, right=True)
    P.plane((8, 7), (0, 1.75, 2.8), rot=(180, 0, 0), material=P.mat("ceil", P.hexc("#e8dcc8"), rough=0.9), name="ceiling")
    o = {}
    o["table"] = P.prop(K + "Table_RoundLarge.glb", loc=(0, 1.6, 0), height=0.76)
    o["chairs"] = []
    for i, (x, y, r) in enumerate([(0, 0.75, 180), (0, 2.45, 0), (-0.85, 1.6, 90), (0.85, 1.6, -90)]):
        o["chairs"].append(P.prop(K + "Chair_1.glb", loc=(x, y, 0), rot=r, height=0.95))
    o["lamp"] = P.prop(K + "Light_Chandelier.glb", loc=(0, 1.6, 2.25), height=0.6)
    P.prop(K + "Kitchen_Cabinet1.glb", loc=(-2.4, 4.0, 0), height=0.95)
    P.prop(K + "Houseplant_1.glb", loc=(2.6, 3.9, 0), height=1.4)
    P.prop(K + "Shelf_Large.glb", loc=(1.6, 4.15, 0), height=1.8)
    P.prop(K + "Carpet_1.glb", loc=(0, 1.6, 0.005), width=3.0)
    P.prop(K + "Curtains_Double.glb", loc=(-1.3, 4.15, 0.6), height=2.0)
    # photo frames on the back wall
    o["frames"] = []
    fm = P.mat("frame", P.hexc("#2a1d14"), rough=0.4, coat=0.3)
    xs = [-0.2, 0.55, 1.3, -0.2, 0.55]
    zs = [1.95, 1.95, 1.95, 1.35, 1.35]
    for i in range(5):
        fr = P.box((0.5, 0.03, 0.4), (xs[i], 4.22, zs[i]), material=fm, name=f"frame{i}", bevel=0.01)
        if photos and i < len(photos):
            img = P.bpy.data.images.load(photos[i])
            m = P.bpy.data.materials.new(f"photo{i}")
            m.use_nodes = True
            nt = m.node_tree
            tex = nt.nodes.new("ShaderNodeTexImage")
            tex.image = img
            b = nt.nodes["Principled BSDF"]
            nt.links.new(tex.outputs["Color"], b.inputs["Base Color"])
            b.inputs["Roughness"].default_value = 0.3
            ph = P.plane((0.42, 0.33), (xs[i], 4.2, zs[i]), rot=(90, 0, 0), material=m, name=f"photo{i}")
            # map the image upright
        o["frames"].append(fr)
    # light: warm chandelier pool + window rim + soft fill
    P.point("chand", (0, 1.6, 2.0), 160, color=P.hexc("#ffb36b"), radius=0.25)
    P.area("window", (-3.2, 3.0, 2.0), (0, 1.6, 1.0), 120, size=1.6, color=P.hexc("#8ea6ff"), shape="RECTANGLE")
    P.area("fill", (1.5, -2.5, 2.2), (0, 1.8, 1.0), 60, size=3.0, color=P.hexc("#ffd9b0"))
    return o


def make_photos(out_dir, pairs):
    """Pre-render small 'photos' of two mannequins posing together on coloured backdrops.
    pairs: list of (bg_hex, actionA, actionB). Returns file paths. Call on an empty scene, then P.reset()."""
    import os
    os.makedirs(out_dir, exist_ok=True)
    paths = []
    for i, (bg, a1, a2) in enumerate(pairs):
        P.reset()
        P.world(P.hexc(bg), 1.2)
        P.plane((10, 10), (0, 0, 0), material=P.mat("g", P.hexc(bg), rough=0.8))
        P.plane((10, 6), (0, 2.0, 2), rot=(90, 0, 0), material=P.mat("b", P.hexc(bg), rough=0.8))
        if os.environ.get("FACES"):
            her = P.human("her", "female", loc=(0.3, 0.5, 0), rot=-10, hair=["Hair_Long", "Eyebrows_Female"],
                          outfit={"shirt": P.hexc("#8c1f2e"), "dress": True}, hair_color=P.hexc("#3a2214"))
            you = P.human("you", "male", loc=(-0.3, 0.5, 0), rot=10, hair=["Hair_SimpleParted", "Eyebrows_Regular"],
                          outfit={"shirt": P.hexc("#3d5a80"), "pants": P.hexc("#2b2b33")}, hair_color=P.hexc("#2a1b12"))
        else:
            her = P.character("her", P.hexc("#f2a6a0"), loc=(0.3, 0.5, 0), rot=-10, joints=P.hexc("#8a4a48"))
            you = P.character("you", P.hexc("#7b8cff"), loc=(-0.3, 0.5, 0), rot=10, joints=P.hexc("#2a2f6b"))
        P.act(her, [(a1, 1)])
        P.act(you, [(a2, 1)])
        P.area("k", (-1.5, -2, 2.5), (0, 0.5, 1.2), 500, size=2)
        P.camera([(1, (0, -2.0, 1.5), (0, 0.5, 1.45), 50)], fstop=8)
        sc = P.bpy.context.scene
        sc.render.engine = "CYCLES"
        sc.cycles.samples = 6
        sc.cycles.use_denoising = True
        sc.render.resolution_x, sc.render.resolution_y = 200, 160
        sc.frame_set(20 + 7 * i)
        p = os.path.join(out_dir, f"photo{i}.png")
        sc.render.filepath = p
        P.bpy.ops.render.render(write_still=True)
        paths.append(p)
    return paths
