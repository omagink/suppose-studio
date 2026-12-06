import bpy, sys, math
exec(open("/home/claude/bt/clay_fast.py").read().split("sc.render.filepath")[0].replace('eng = sys.argv[1] if len(sys.argv)>1 else "CYCLES"','eng="CYCLES"'))
sc=bpy.context.scene; sc.render.film_transparent=True
bpy.data.objects["Plane"].hide_render=True
mm=bpy.data.materials.new("mouth"); mm.use_nodes=True; mm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(0.12,0.02,0.03,1)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.2,location=(0,-0.86,0.95)); mo=bpy.context.object; bpy.ops.object.shade_smooth(); mo.data.materials.append(mm)
for name,(sx,sz) in {"X":(1.0,0.12),"B":(1.0,0.45),"D":(1.25,1.0),"F":(0.55,0.6)}.items():
    mo.scale=(sx,0.35,sz); sc.render.filepath=f"/home/claude/bt/mouth_{name}.png"; bpy.ops.render.render(write_still=True); print("done",name,flush=True)
