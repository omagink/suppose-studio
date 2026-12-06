import bpy, time, sys, math
eng = sys.argv[1] if len(sys.argv)>1 else "CYCLES"
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def clay(name,rgb,rough=0.55):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=(*rgb,1); b.inputs["Roughness"].default_value=rough
    b.inputs["Subsurface Weight"].default_value=0.15
    b.inputs["Subsurface Radius"].default_value=(0.3,0.15,0.1)
    # fingerprint bumps
    tex=m.node_tree.nodes.new("ShaderNodeTexNoise"); tex.inputs["Scale"].default_value=60
    bump=m.node_tree.nodes.new("ShaderNodeBump"); bump.inputs["Strength"].default_value=0.12
    m.node_tree.links.new(tex.outputs["Fac"],bump.inputs["Height"]); m.node_tree.links.new(bump.outputs["Normal"],b.inputs["Normal"])
    return m
# floor
bpy.ops.mesh.primitive_plane_add(size=20); bpy.context.object.data.materials.append(clay("floor",(0.85,0.75,0.62)))
# body
bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(0,0,1.1),segments=48,ring_count=32); body=bpy.context.object
body.scale=(1,0.9,1.25); bpy.ops.object.shade_smooth(); body.data.materials.append(clay("body",(0.2,0.55,0.9)))
for x in (-0.35,0.35):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.22,location=(x,-0.82,1.55)); bpy.ops.object.shade_smooth(); bpy.context.object.data.materials.append(clay("eye",(0.97,0.97,0.95),0.3))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.1,location=(x,-1.0,1.55)); bpy.ops.object.shade_smooth(); bpy.context.object.data.materials.append(clay("pupil",(0.03,0.03,0.03),0.2))
# lights & camera
bpy.ops.object.light_add(type='AREA',location=(3,-4,6)); L=bpy.context.object; L.data.energy=900; L.data.size=5; L.rotation_euler=(math.radians(45),0,math.radians(35))
bpy.ops.object.light_add(type='AREA',location=(-4,-2,3)); L2=bpy.context.object; L2.data.energy=250; L2.data.size=4; L2.rotation_euler=(math.radians(60),0,math.radians(-60))
w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(0.95,0.85,0.75,1); w.node_tree.nodes["Background"].inputs[1].default_value=0.4
bpy.ops.object.camera_add(location=(0,-7,2.2),rotation=(math.radians(85),0,0)); sc.camera=bpy.context.object; sc.camera.data.lens=40
sc.render.resolution_x=1080; sc.render.resolution_y=1920
sc.render.engine = "CYCLES" if eng=="CYCLES" else "BLENDER_EEVEE"
if eng=="CYCLES":
    sc.cycles.device="CPU"; sc.cycles.samples=6; sc.cycles.use_adaptive_sampling=True; sc.render.resolution_percentage=50; sc.cycles.denoiser="OPENIMAGEDENOISE"; sc.cycles.use_denoising=True; sc.cycles.max_bounces=4
sc.render.filepath=f"/home/claude/bt/clay_{eng}.png"
bpy.ops.render.render(); t=time.time(); bpy.ops.render.render(write_still=True); print("RENDER_TIME", eng, round(time.time()-t,1))
