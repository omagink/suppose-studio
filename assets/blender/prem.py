"""Premium 3D toolkit (Blender Cycles + CC0 Quaternius assets).

Used by assets/blender/scenes/*.py. Run a scene with:
  python assets/blender/scenes/<scene>.py -- <episode_dir> <out_frames_dir> [--preview]
Assets (CC0, see assets/LICENSES.md) are fetched by assets/blender/fetch_assets.sh into ~/.suppose/cc0.
"""
import bpy, math, os, json
from mathutils import Vector

CC0 = os.environ.get("SUPPOSE_CC0", os.path.expanduser("~/.suppose/cc0"))
UAL = os.path.join(CC0, "UAL1.glb")
GLB = os.path.join(CC0, "glb")
FPS = 30


def reset():
    _base.clear()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.fps = FPS
    return sc


# ---------- materials ----------
def mat(name, color, rough=0.45, metal=0.0, emit=None, strength=1.0, coat=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if coat:
        b.inputs["Coat Weight"].default_value = coat
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = strength
    return m


def hexc(h):
    h = h.lstrip("#")
    srgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((c / 12.92) if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in srgb)


# ---------- characters ----------
_base = {}


def _load_ual():
    if _base:
        return _base["arm"], _base["mesh"]
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=UAL)
    new = [o for o in bpy.data.objects if o not in before]
    for o in new:
        if o.type == "MESH" and o.name.startswith("Icosphere"):
            bpy.data.objects.remove(o, do_unlink=True)
    arm = [o for o in bpy.data.objects if o.type == "ARMATURE"][0]
    mesh = [o for o in bpy.data.objects if o.type == "MESH" and o.parent == arm][0]
    ad = arm.animation_data
    for t in list(ad.nla_tracks):
        ad.nla_tracks.remove(t)
    ad.action = None
    arm.hide_render = True
    mesh.hide_render = True
    arm.location = (0, 0, -50)
    _base.update(arm=arm, mesh=mesh)
    return arm, mesh


def character(name, color, loc=(0, 0, 0), rot=0.0, joints=None, rough=0.35, scale=1.0, coat=0.3):
    """A mannequin actor. color/joints are linear RGB tuples. rot in degrees (0 faces -Y, i.e. the camera)."""
    barm, bmesh = _load_ual()
    arm = barm.copy()
    arm.data = barm.data.copy()
    arm.name = name
    arm.animation_data_clear()
    arm.animation_data_create()
    bpy.context.scene.collection.objects.link(arm)
    mesh = bmesh.copy()
    mesh.name = name + "_mesh"
    bpy.context.scene.collection.objects.link(mesh)
    mesh.parent = arm
    for md in mesh.modifiers:
        if md.type == "ARMATURE":
            md.object = arm
    mesh.data = bmesh.data.copy()
    mm = mat(name + "_main", color, rough=rough, coat=coat)
    mj = mat(name + "_joint", joints or tuple(c * 0.55 for c in color), rough=0.5)
    for s in mesh.material_slots:
        s.material = mj if "Joint" in (s.material.name if s.material else "") else mm
    arm.hide_render = False
    mesh.hide_render = False
    arm.location = loc
    arm.rotation_mode = "XYZ"
    arm.rotation_euler = (0, 0, math.radians(rot))
    arm.scale = (scale,) * 3
    return arm


def act(arm, clips, blend=6):
    """clips: list of (action_name, start_frame[, speed=1.0, repeat=None]).
    Each clip plays from start_frame; consecutive clips cross-fade over `blend` frames.
    The last clip holds/loops to the end."""
    ad = arm.animation_data
    for i, c in enumerate(clips):
        name, start = c[0], c[1]
        speed = c[2] if len(c) > 2 else 1.0
        a = bpy.data.actions[name]
        tr = ad.nla_tracks.new()
        st = tr.strips.new(f"{name}_{i}", int(start), a)
        st.scale = 1.0 / speed
        nxt = clips[i + 1][1] if i + 1 < len(clips) else None
        length = (a.frame_range[1] - a.frame_range[0]) / speed
        if len(c) > 3 and c[3]:
            st.repeat = c[3]
        elif nxt is not None:
            st.repeat = max(0.05, (nxt + blend - start) / max(length, 1))
            st.extrapolation = "NOTHING" if i > 0 else "HOLD"
        else:
            st.repeat = max(1.0, 2000 / max(length, 1)) if name.endswith("Loop") else 1.0
        st.blend_in = blend if i > 0 else 0
        if nxt is None:
            st.extrapolation = "HOLD_FORWARD" if i > 0 else "HOLD"
        if i > 0:
            st.blend_type = "REPLACE"
    # higher track wins: make the later strip in an overlap sit on top by ordering influence via blend_in
    return arm


def keyloc(obj, keys, interp="BEZIER"):
    """keys: [(frame, (x,y,z))]"""
    for f, p in keys:
        obj.location = p
        obj.keyframe_insert("location", frame=f)
    _interp(obj, interp)


def keyrot(obj, keys, interp="BEZIER"):
    """keys: [(frame, z_degrees)]"""
    for f, r in keys:
        obj.rotation_euler = (0, 0, math.radians(r))
        obj.keyframe_insert("rotation_euler", frame=f)
    _interp(obj, interp)


def _interp(obj, interp):
    for fc in fcurves(obj):
        for k in fc.keyframe_points:
            k.interpolation = interp


def attach(obj, arm, bone, offset=(0, 0, 0), rot=(0, 0, 0)):
    obj.parent = arm
    obj.parent_type = "BONE"
    obj.parent_bone = bone
    obj.location = offset
    obj.rotation_euler = tuple(math.radians(r) for r in rot)



def fcurves(idb):
    """All F-curves of an ID's action (Blender 4.4+/5.x slotted actions, or legacy)."""
    ad = getattr(idb, "animation_data", None)
    if not ad or not ad.action:
        return []
    a = ad.action
    if hasattr(a, "fcurves") and not hasattr(a, "layers"):
        return list(a.fcurves)
    out = []
    try:
        for lay in a.layers:
            for st in lay.strips:
                for cb in st.channelbags:
                    out.extend(cb.fcurves)
    except Exception:
        pass
    if not out and hasattr(a, "fcurves"):
        out = list(a.fcurves)
    return out

# ---------- props ----------
def prop(path, loc=(0, 0, 0), rot=0.0, height=None, width=None, scale=None, tint=None):
    """Import a CC0 glb (path relative to GLB dir). Returns a parent empty. height/width in metres."""
    full = path if os.path.isabs(path) else os.path.join(GLB, path)
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=full)
    new = [o for o in bpy.data.objects if o not in before]
    root = bpy.data.objects.new(os.path.basename(path), None)
    bpy.context.scene.collection.objects.link(root)
    for o in new:
        if o.parent is None:
            o.parent = root
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(v) for o in new if o.type == "MESH" for v in o.bound_box]
    if pts:
        mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
        mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
        size = mx - mn
        s = 1.0
        if scale:
            s = scale
        elif height:
            s = height / max(size.z, 1e-4)
        elif width:
            s = width / max(size.x, size.y, 1e-4)
        for o in new:
            if o.parent == root:
                o.location = (o.location - Vector(((mn.x + mx.x) / 2, (mn.y + mx.y) / 2, mn.z)))
        root.scale = (s,) * 3
    if tint:
        for o in new:
            if o.type == "MESH":
                for sl in o.material_slots:
                    if sl.material and sl.material.use_nodes:
                        b = sl.material.node_tree.nodes.get("Principled BSDF")
                        if b:
                            b.inputs["Base Color"].default_value = (*tint, 1)
    root.location = loc
    root.rotation_euler = (0, 0, math.radians(rot))
    return root


def plane(size, loc, rot=(0, 0, 0), material=None, name="plane"):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=tuple(math.radians(r) for r in rot))
    o = bpy.context.active_object
    o.name = name
    o.scale = (size[0], size[1], 1)
    if material:
        o.data.materials.append(material)
    return o


def box(dims, loc, material=None, name="box", bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.active_object
    o.name = name
    o.scale = dims
    if bevel:
        md = o.modifiers.new("bev", "BEVEL")
        md.width = bevel
        md.segments = 3
    if material:
        o.data.materials.append(material)
    return o


def room(w=6, d=5, h=2.8, floor=(0.25, 0.16, 0.1), wall=(0.6, 0.58, 0.55), left=True, right=False):
    fm = mat("floor", floor, rough=0.35)
    wm = mat("wall", wall, rough=0.8)
    plane((w * 2, d * 2), (0, d / 2 - 1, 0), material=fm, name="floor")
    plane((w, h), (0, d - 1, h / 2), rot=(90, 0, 0), material=wm, name="backwall")
    if left:
        plane((d, h), (-w / 2, d / 2 - 1, h / 2), rot=(90, 0, 90), material=wm, name="leftwall")
    if right:
        plane((d, h), (w / 2, d / 2 - 1, h / 2), rot=(90, 0, -90), material=wm, name="rightwall")


# ---------- light ----------
def area(name, loc, target, energy, size=1.0, color=(1, 1, 1), shape="DISK"):
    l = bpy.data.lights.new(name, "AREA")
    l.energy = energy
    l.size = size
    l.shape = shape
    l.color = color
    o = bpy.data.objects.new(name, l)
    bpy.context.scene.collection.objects.link(o)
    o.location = loc
    look(o, target)
    return o


def point(name, loc, energy, color=(1, 1, 1), radius=0.1):
    l = bpy.data.lights.new(name, "POINT")
    l.energy = energy
    l.color = color
    l.shadow_soft_size = radius
    o = bpy.data.objects.new(name, l)
    bpy.context.scene.collection.objects.link(o)
    o.location = loc
    return o


def spot(name, loc, target, energy, color=(1, 1, 1), angle=45, blend=0.5, radius=0.05):
    l = bpy.data.lights.new(name, "SPOT")
    l.energy = energy
    l.color = color
    l.spot_size = math.radians(angle)
    l.spot_blend = blend
    l.shadow_soft_size = radius
    o = bpy.data.objects.new(name, l)
    bpy.context.scene.collection.objects.link(o)
    o.location = loc
    look(o, target)
    return o


def world(color=(0.05, 0.05, 0.06), strength=1.0):
    w = bpy.data.worlds.new("w")
    bpy.context.scene.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    bg.inputs[0].default_value = (*color, 1)
    bg.inputs[1].default_value = strength


def look(obj, target):
    d = Vector(target) - obj.location
    obj.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


# ---------- camera ----------
def camera(keys, lens=35, fstop=2.2, shake=0.0):
    """keys: [(frame, (x,y,z) position, (x,y,z) look-at, lens?)]. Smooth bezier moves, DOF on the look-at point."""
    sc = bpy.context.scene
    cd = bpy.data.cameras.new("cam")
    cam = bpy.data.objects.new("cam", cd)
    sc.collection.objects.link(cam)
    sc.camera = cam
    tgt = bpy.data.objects.new("cam_target", None)
    sc.collection.objects.link(tgt)
    c = cam.constraints.new("TRACK_TO")
    c.target = tgt
    c.track_axis = "TRACK_NEGATIVE_Z"
    c.up_axis = "UP_Y"
    cd.lens = lens
    cd.sensor_width = 36
    cd.dof.use_dof = True
    cd.dof.focus_object = tgt
    cd.dof.aperture_fstop = fstop
    cd.clip_start = 0.05
    for k in keys:
        f, pos, at = k[0], k[1], k[2]
        cam.location = pos
        cam.keyframe_insert("location", frame=f)
        tgt.location = at
        tgt.keyframe_insert("location", frame=f)
        if len(k) > 3:
            cd.lens = k[3]
            cd.keyframe_insert("lens", frame=f)
    if shake:
        for o in (cam,):
            for fc in fcurves(o):
                if fc.data_path == "location":
                    md = fc.modifiers.new("NOISE")
                    md.scale = 25
                    md.strength = shake
                    md.phase = fc.array_index * 13
    return cam, tgt


def cut_camera(shots):
    """Hard cuts: shots = [(start_frame, pos, look_at, lens)]; constant interpolation between shots,
    with an optional slow push (pos2) per shot: (start, pos, at, lens, pos2, end)."""
    sc = bpy.context.scene
    cd = bpy.data.cameras.new("cam")
    cam = bpy.data.objects.new("cam", cd)
    sc.collection.objects.link(cam)
    sc.camera = cam
    tgt = bpy.data.objects.new("cam_target", None)
    sc.collection.objects.link(tgt)
    c = cam.constraints.new("TRACK_TO")
    c.target = tgt
    c.track_axis = "TRACK_NEGATIVE_Z"
    c.up_axis = "UP_Y"
    cd.dof.use_dof = True
    cd.dof.focus_object = tgt
    cd.dof.aperture_fstop = 2.0
    cd.sensor_width = 36
    cd.clip_start = 0.05
    for s in shots:
        start, pos, at, lens = s[:4]
        cam.location = pos
        cam.keyframe_insert("location", frame=start)
        tgt.location = at
        tgt.keyframe_insert("location", frame=start)
        cd.lens = lens
        cd.keyframe_insert("lens", frame=start)
        if len(s) > 4:
            pos2, end = s[4], s[5]
            at2 = s[6] if len(s) > 6 else at
            cam.location = pos2
            cam.keyframe_insert("location", frame=end - 1)
            tgt.location = at2
            tgt.keyframe_insert("location", frame=end - 1)
            cd.lens = s[7] if len(s) > 7 else lens
            cd.keyframe_insert("lens", frame=end - 1)
    # starts of shots are hard cuts: make the key before each start CONSTANT
    for o in (cam, tgt, cd):
        for fc in fcurves(o):
            kps = fc.keyframe_points
            for i, k in enumerate(kps):
                k.interpolation = "BEZIER"
                k.handle_left_type = k.handle_right_type = "AUTO_CLAMPED"
            starts = {s[0] for s in shots}
            for i in range(len(kps) - 1):
                if int(round(kps[i + 1].co.x)) in starts:
                    kps[i].interpolation = "CONSTANT"
    return cam, tgt


# ---------- render ----------
def setup_render(out_dir, frames, samples=8, preview=False, res=(432, 768)):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = 4 if preview else samples
    sc.cycles.use_adaptive_sampling = True
    sc.cycles.adaptive_threshold = 0.05
    sc.cycles.use_denoising = True
    try:
        sc.cycles.denoiser = "OPENIMAGEDENOISE"
    except Exception:
        pass
    sc.cycles.max_bounces = 4
    sc.cycles.diffuse_bounces = 2
    sc.cycles.glossy_bounces = 2
    sc.cycles.transmission_bounces = 2
    sc.cycles.transparent_max_bounces = 4
    sc.cycles.caustics_reflective = False
    sc.cycles.caustics_refractive = False
    sc.cycles.blur_glossy = 1.0
    sc.render.use_persistent_data = True
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    sc.render.film_transparent = False
    sc.view_settings.view_transform = "AgX"
    try:
        sc.view_settings.look = "AgX - Medium High Contrast"
    except Exception:
        pass
    sc.render.image_settings.file_format = "JPEG"
    sc.render.image_settings.quality = 95
    sc.frame_start, sc.frame_end = 1, frames
    os.makedirs(out_dir, exist_ok=True)
    sc.render.filepath = os.path.join(out_dir, "f_")


STEP = int(os.environ.get("PREM_STEP", "2"))  # render every 2nd frame (15 fps), ffmpeg interpolates to 30


def render_frames(out_dir, frames_list=None):
    sc = bpy.context.scene
    if os.environ.get("PV_FRAMES"):  # e.g. PV_FRAMES=1,21,45 renders just these (quick look at one shot)
        frames_list = [int(x) for x in os.environ["PV_FRAMES"].split(",")]
    if frames_list is None:
        frames_list = range(sc.frame_start, sc.frame_end + 1, STEP)
    for f in frames_list:
        p = os.path.join(out_dir, f"f_{f:04d}.jpg")
        if os.path.exists(p):
            continue
        sc.frame_set(f)
        sc.render.filepath = p
        bpy.ops.render.render(write_still=True)


def timings(ep):
    """narration.json -> list of (start_s, end_s, text) per line, plus duration."""
    n = json.load(open(os.path.join(ep, "narration.json")))
    return n


def sec(t):
    return int(round(t * FPS)) + 1


# ---------- humans with faces (Quaternius Universal Base Characters, CC0, same skeleton as UAL) ----------
UBC = os.environ.get("SUPPOSE_UBC", os.path.expanduser("~/.suppose/cc0/ubc"))


def _import_new(path):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=path)
    return [o for o in bpy.data.objects if o not in before]


def human(name, sex="male", loc=(0, 0, 0), rot=0.0, hair=None, outfit=None, hair_color=None):
    """A person with a face. sex: male|female. hair: Hair_Buzzed, Hair_SimpleParted, Hair_Long, Hair_Buns,
    Hair_BuzzedFemale, Hair_Beard (or None). outfit: linear RGB to recolour the suit (multiplies the texture)."""
    _load_ual()  # makes sure the UAL actions exist
    f = "Superhero_Male_FullBody.gltf" if sex == "male" else "Superhero_Female_FullBody.gltf"
    new = _import_new(os.path.join(UBC, "Base Characters", f))
    arm = [o for o in new if o.type == "ARMATURE"][0]
    arm.name = name
    meshes = []
    for o in new:
        if o.type == "MESH" and o.name.startswith("Icosphere"):
            bpy.data.objects.remove(o, do_unlink=True)
        elif o.type == "MESH":
            meshes.append(o)
    if hair:
        for hp in ([hair] if isinstance(hair, str) else hair):
            hn = _import_new(os.path.join(UBC, "Hairstyles", "Rigged", hp + ".gltf"))
            harm = [o for o in hn if o.type == "ARMATURE"]
            for o in hn:
                if o.type == "MESH":
                    o.parent = arm
                    for md in o.modifiers:
                        if md.type == "ARMATURE":
                            md.object = arm
                    if not any(md.type == "ARMATURE" for md in o.modifiers):
                        md = o.modifiers.new("arm", "ARMATURE")
                        md.object = arm
                    meshes.append(o)
            for h in harm:
                bpy.data.objects.remove(h, do_unlink=True)
    if outfit:
        for o in meshes:
            for sl in o.material_slots:
                m = sl.material
                if m and "Superhero" in m.name and m.use_nodes:
                    m = m.copy()
                    sl.material = m
                    _dress(m, outfit)
    if hair_color:
        for o in meshes:
            for sl in o.material_slots:
                m = sl.material
                if m and "Hair" in m.name and m.use_nodes:
                    m = m.copy()
                    sl.material = m
                    b = m.node_tree.nodes.get("Principled BSDF")
                    if b and b.inputs["Base Color"].is_linked:
                        src = b.inputs["Base Color"].links[0].from_socket
                        mix = m.node_tree.nodes.new("ShaderNodeMix")
                        mix.data_type = "RGBA"; mix.blend_type = "MULTIPLY"
                        mix.inputs["Factor"].default_value = 1.0
                        m.node_tree.links.new(src, mix.inputs[6])
                        mix.inputs[7].default_value = (*hair_color, 1)
                        m.node_tree.links.new(mix.outputs[2], b.inputs["Base Color"])
                    elif b:
                        b.inputs["Base Color"].default_value = (*hair_color, 1)
    ad = arm.animation_data or arm.animation_data_create()
    for t in list(ad.nla_tracks):
        ad.nla_tracks.remove(t)
    ad.action = None
    arm.location = loc
    arm.rotation_mode = "XYZ"
    arm.rotation_euler = (0, 0, math.radians(rot))
    return arm


def _dress(m, outfit):
    """Paint clothes onto the base body by rest-pose height (Generated coords): shoes / trousers / shirt,
    skin stays on head, hands and forearms. outfit = {"shirt": rgb, "pants": rgb, "shoes": rgb, "sleeve": 0.16, "dress": False}"""
    nt = m.node_tree
    b = nt.nodes.get("Principled BSDF")
    for nm in nt.nodes:
        if nm.type == "NORMAL_MAP":
            nm.inputs["Strength"].default_value = 0.35
    skin = b.inputs["Base Color"].links[0].from_socket if b.inputs["Base Color"].is_linked else None
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])

    def lt(sock, v):
        n = nt.nodes.new("ShaderNodeMath"); n.operation = "LESS_THAN"
        nt.links.new(sock, n.inputs[0]); n.inputs[1].default_value = v
        return n.outputs[0]

    def gt(sock, v):
        n = nt.nodes.new("ShaderNodeMath"); n.operation = "GREATER_THAN"
        nt.links.new(sock, n.inputs[0]); n.inputs[1].default_value = v
        return n.outputs[0]

    def mul(a, b_):
        n = nt.nodes.new("ShaderNodeMath"); n.operation = "MULTIPLY"
        nt.links.new(a, n.inputs[0]); nt.links.new(b_, n.inputs[1])
        return n.outputs[0]

    def mix(fac, a, col):
        n = nt.nodes.new("ShaderNodeMix"); n.data_type = "RGBA"
        nt.links.new(fac, n.inputs["Factor"])
        if hasattr(a, "node"):
            nt.links.new(a, n.inputs[6])
        else:
            n.inputs[6].default_value = a
        n.inputs[7].default_value = (*col, 1)
        return n.outputs[2]

    x = sep.outputs[0]; z = sep.outputs[2]
    ax = nt.nodes.new("ShaderNodeMath"); ax.operation = "SUBTRACT"; nt.links.new(x, ax.inputs[0]); ax.inputs[1].default_value = 0.5
    ab = nt.nodes.new("ShaderNodeMath"); ab.operation = "ABSOLUTE"; nt.links.new(ax.outputs[0], ab.inputs[0])
    sleeve = outfit.get("sleeve", 0.2)
    top = outfit.get("neck", 0.845)
    waist = outfit.get("waist", 0.52)
    shirt = mul(mul(gt(z, waist), lt(z, top)), lt(ab.outputs[0], sleeve))
    pants_lo = outfit.get("hem", 0.30) if outfit.get("dress") else 0.045
    pants = mul(gt(z, pants_lo), lt(z, waist + 0.001))
    shoes = lt(z, 0.045)
    c = skin if skin is not None else (0.6, 0.45, 0.35, 1)
    c = mix(pants, c, outfit.get("shirt", (0.5, 0.5, 0.5)) if outfit.get("dress") else outfit.get("pants", (0.05, 0.06, 0.09)))
    c = mix(shirt, c, outfit.get("shirt", (0.5, 0.5, 0.5)))
    c = mix(shoes, c, outfit.get("shoes", (0.02, 0.02, 0.02)))
    nt.links.new(c, b.inputs["Base Color"])
    # flatten the sculpted muscles under clothes: normal-map strength 0.35 on skin, ~0.05 under shirt/pants
    cloth = nt.nodes.new("ShaderNodeMath"); cloth.operation = "MAXIMUM"
    nt.links.new(shirt, cloth.inputs[0]); nt.links.new(pants, cloth.inputs[1])
    stren = nt.nodes.new("ShaderNodeMath"); stren.operation = "MULTIPLY_ADD"
    nt.links.new(cloth.outputs[0], stren.inputs[0]); stren.inputs[1].default_value = -0.30; stren.inputs[2].default_value = 0.35
    for nm in nt.nodes:
        if nm.type == "NORMAL_MAP":
            nt.links.new(stren.outputs[0], nm.inputs["Strength"])
    rough = nt.nodes.new("ShaderNodeMath"); rough.operation = "ADD"
    nt.links.new(shirt, rough.inputs[0]); rough.inputs[1].default_value = 0.0
    if b.inputs["Roughness"].is_linked:
        pass
