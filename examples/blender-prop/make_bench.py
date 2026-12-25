"""A stone bench for a game, made by a script: model, bake, export, check.

    blender -b --factory-startup -P make_bench.py -- out

Blender 4.2 or later. Uses the processor, so it runs without a graphics card.
"""
import os
import sys

import bpy

OUT = os.path.abspath(sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else "out")
SIZE = (1.60, 0.45, 0.48)      # metres: long, deep, high
MAX_TRIANGLES = 6000
TEXTURE = 1024


def box(name, centre, size, bevel=0.025):
    bpy.ops.mesh.primitive_cube_add(size=1, location=centre)
    ob = bpy.context.object
    ob.name, ob.scale = name, size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    m = ob.modifiers.new("bevel", "BEVEL")
    m.width, m.segments = bevel, 3
    return ob


def bench():
    long, deep, high = SIZE
    seat = 0.12
    parts = [box("seat", (0, 0, high - seat / 2), (long, deep, seat))]
    for x in (-1, 1):
        parts.append(box("leg", (x * long * 0.32, 0, (high - seat) / 2), (0.24, deep * 0.8, high - seat)))
    bpy.ops.object.select_all(action="DESELECT")
    for p in parts:
        p.select_set(True)
        bpy.context.view_layer.objects.active = p
        bpy.ops.object.modifier_apply(modifier="bevel")
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.join()
    ob = bpy.context.object
    ob.name = ob.data.name = "SM_Bench"
    bpy.context.scene.cursor.location = (0, 0, 0)          # pivot on the floor
    bpy.ops.object.origin_set(type="ORIGIN_CURSOR")
    bpy.ops.object.shade_smooth_by_angle(angle=0.6)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(island_margin=0.02)
    bpy.ops.object.mode_set(mode="OBJECT")
    return ob


def stone(ob):
    """Stone made of noise. It only exists in Blender: the game gets the baked textures."""
    mat = bpy.data.materials.new("stone")
    mat.use_nodes = True
    n, link = mat.node_tree.nodes, mat.node_tree.links.new
    bsdf = next(x for x in n if x.type == "BSDF_PRINCIPLED")
    coord, noise = n.new("ShaderNodeTexCoord"), n.new("ShaderNodeTexNoise")
    ramp, bump = n.new("ShaderNodeValToRGB"), n.new("ShaderNodeBump")
    noise.inputs["Scale"].default_value, noise.inputs["Detail"].default_value = 14, 10
    ramp.color_ramp.elements[0].color = (0.16, 0.13, 0.10, 1)
    ramp.color_ramp.elements[1].color = (0.62, 0.55, 0.45, 1)
    bump.inputs["Distance"].default_value = 0.02
    bsdf.inputs["Roughness"].default_value = 0.85
    link(coord.outputs["Object"], noise.inputs["Vector"])
    link(noise.outputs[0], ramp.inputs[0])
    link(noise.outputs[0], bump.inputs["Height"])
    link(ramp.outputs[0], bsdf.inputs["Base Color"])
    link(bump.outputs[0], bsdf.inputs["Normal"])
    ob.data.materials.clear()
    ob.data.materials.append(mat)
    return mat


def bake(ob, mat):
    scene = bpy.context.scene
    scene.render.engine, scene.cycles.device, scene.cycles.samples = "CYCLES", "CPU", 8
    scene.render.bake.use_pass_direct = scene.render.bake.use_pass_indirect = False
    nodes = mat.node_tree.nodes
    images = {}
    for name, kind, space in (("color", "DIFFUSE", "sRGB"), ("normal", "NORMAL", "Non-Color")):
        img = bpy.data.images.new(f"T_Bench_{name}", TEXTURE, TEXTURE)
        img.colorspace_settings.name = space
        target = nodes.new("ShaderNodeTexImage")
        target.image = img
        nodes.active = target
        bpy.ops.object.bake(type=kind, margin=6)
        img.filepath_raw = os.path.join(OUT, f"T_Bench_{name}.png")
        img.file_format = "PNG"
        img.save()
        images[name] = img
    return images


def game_material(ob, images):
    mat = bpy.data.materials.new("M_Bench")
    mat.use_nodes = True
    n, link = mat.node_tree.nodes, mat.node_tree.links.new
    bsdf = next(x for x in n if x.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Roughness"].default_value = 0.85
    color, normal, tangent = (n.new(t) for t in ("ShaderNodeTexImage", "ShaderNodeTexImage", "ShaderNodeNormalMap"))
    color.image, normal.image = images["color"], images["normal"]
    link(color.outputs[0], bsdf.inputs["Base Color"])
    link(normal.outputs[0], tangent.inputs["Color"])
    link(tangent.outputs[0], bsdf.inputs["Normal"])
    ob.data.materials.clear()
    ob.data.materials.append(mat)


def check(path):
    """Open the exported file again and measure it. The script saying 'done' proves nothing."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=path)
    bpy.context.view_layer.update()
    ob = next(o for o in bpy.context.scene.objects if o.type == "MESH")
    pts = [ob.matrix_world @ v.co for v in ob.data.vertices]
    size = [max(p[i] for p in pts) - min(p[i] for p in pts) for i in range(3)]
    triangles = sum(len(p.vertices) - 2 for p in ob.data.polygons)
    textures = [i for i in bpy.data.images if i.size[0] == TEXTURE]
    problems = []
    if any(abs(a - b) > 0.005 for a, b in zip(size, SIZE)):
        problems.append(f"size {size}, expected {SIZE}")
    if abs(min(p.z for p in pts)) > 0.005:
        problems.append("it does not stand on the floor")
    if ob.matrix_world.translation.length > 0.005:
        problems.append(f"the pivot is at {tuple(round(v, 2) for v in ob.matrix_world.translation)}, not at the centre of the base")
    if triangles > MAX_TRIANGLES:
        problems.append(f"{triangles} triangles, limit {MAX_TRIANGLES}")
    if not ob.data.uv_layers or len(textures) < 2:
        problems.append("UVs or textures are missing")
    print(f"size {size[0]:.2f} x {size[1]:.2f} x {size[2]:.2f} m, {triangles} triangles, {len(textures)} textures")
    return problems


os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
prop = bench()
game_material(prop, bake(prop, stone(prop)))
glb = os.path.join(OUT, "SM_Bench.glb")
bpy.ops.export_scene.gltf(filepath=glb, export_format="GLB", use_selection=True)
bad = check(glb)
print("FAIL: " + "; ".join(bad) if bad else "ok")
sys.stdout.flush()
os._exit(1 if bad else 0)
