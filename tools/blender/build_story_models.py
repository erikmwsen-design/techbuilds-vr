"""
Original procedural models for the homepage scroll story.
Generic tablet + logo-free VR-bril. No third-party meshes.
"""
import math
import os

import bpy

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT_DIR = os.path.join(ROOT, "assets", "models")
TEX_DASH = os.path.join(os.path.dirname(__file__), "dashboard-screen.jpg")

os.makedirs(OUT_DIR, exist_ok=True)


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def principled(name, color, roughness=0.45, metallic=0.0, emission=None, emission_strength=0.0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    if emission is not None:
        bsdf.inputs["Emission Color"].default_value = (*emission, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emission_strength
    return mat


def image_mat(name, path, roughness=0.28, emission_strength=0.7):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    bsdf = nodes["Principled BSDF"]
    tex = nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(path)
    tex.interpolation = "Cubic"
    links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    links.new(tex.outputs["Color"], bsdf.inputs["Emission Color"])
    bsdf.inputs["Emission Strength"].default_value = emission_strength
    bsdf.inputs["Roughness"].default_value = roughness
    return mat


def assign(obj, mat):
    obj.data.materials.clear()
    obj.data.materials.append(mat)


def smooth(obj):
    for poly in obj.data.polygons:
        poly.use_smooth = True


def apply_mods(obj):
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    for mod in list(obj.modifiers):
        bpy.ops.object.modifier_apply(modifier=mod.name)
    obj.select_set(False)


def bevel(obj, width=0.004, segments=5):
    mod = obj.modifiers.new("Bevel", "BEVEL")
    mod.width = width
    mod.segments = segments
    mod.limit_method = "ANGLE"
    apply_mods(obj)
    smooth(obj)


def cube(name, loc, scale, mat, bevel_w=0.004):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    bpy.ops.object.transform_apply(scale=True)
    assign(obj, mat)
    if bevel_w:
        bevel(obj, bevel_w, 5)
    return obj


def cyl(name, loc, radius, depth, mat, rot=(0, 0, 0), verts=32):
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=verts, radius=radius, depth=depth, location=loc, rotation=rot
    )
    obj = bpy.context.object
    obj.name = name
    assign(obj, mat)
    smooth(obj)
    return obj


def plane(name, loc, size, mat, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=rot)
    obj = bpy.context.object
    obj.name = name
    obj.scale = (size[0], size[1], 1)
    bpy.ops.object.transform_apply(scale=True)
    assign(obj, mat)
    return obj


def empty(name, loc=(0, 0, 0)):
    obj = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(obj)
    obj.location = loc
    return obj


def parent_keep(child, parent_obj):
    child.parent = parent_obj


def build_tablet():
    root = empty("TabletRoot")
    body_mat = principled("TabletBody", (0.09, 0.10, 0.12), roughness=0.34, metallic=0.22)
    bezel_mat = principled("TabletBezel", (0.02, 0.025, 0.03), roughness=0.22)
    screen_mat = image_mat("TabletScreen", TEX_DASH, roughness=0.16, emission_strength=0.85)
    cam_mat = principled("TabletCam", (0.01, 0.01, 0.015), roughness=0.18, metallic=0.5)
    body = cube("TabletBody", (0, 0, 0), (0.292, 0.198, 0.009), body_mat, 0.007)
    bezel = cube("TabletBezel", (0, 0, 0.0048), (0.278, 0.184, 0.0014), bezel_mat, 0.004)
    screen = plane("TabletScreen", (0, 0, 0.0057), (0.262, 0.164), screen_mat)
    cam = cyl("TabletCam", (0.0, 0.086, 0.0058), 0.0034, 0.0012, cam_mat, verts=16)

    for obj in (body, bezel, screen, cam):
        parent_keep(obj, root)
    return root


def build_headset():
    """Generic standalone visor. Front glass faces -Y. No logos, no brand camera layout."""
    root = empty("HeadsetRoot")

    shell_mat = principled("HeadsetShell", (0.93, 0.94, 0.95), roughness=0.36)
    plate_mat = principled("HeadsetPlate", (0.05, 0.055, 0.07), roughness=0.08, metallic=0.45)
    lens_mat = principled(
        "HeadsetLens",
        (0.015, 0.03, 0.05),
        roughness=0.04,
        metallic=0.35,
        emission=(0.08, 0.18, 0.28),
        emission_strength=0.08,
    )
    foam_mat = principled("HeadsetFoam", (0.78, 0.80, 0.83), roughness=0.82)
    inner_mat = principled("HeadsetInner", (0.07, 0.075, 0.085), roughness=0.42)
    strap_mat = principled("HeadsetStrap", (0.62, 0.65, 0.69), roughness=0.62)
    sensor_mat = principled("HeadsetSensor", (0.18, 0.19, 0.21), roughness=0.2, metallic=0.35)
    rim_mat = principled("HeadsetRim", (0.12, 0.13, 0.15), roughness=0.28, metallic=0.2)

    # Soft oval visor
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0, 0.0, 0), segments=48, ring_count=24)
    shell = bpy.context.object
    shell.name = "HeadsetShell"
    shell.scale = (0.092, 0.052, 0.042)
    bpy.ops.object.transform_apply(scale=True)
    assign(shell, shell_mat)
    smooth(shell)

    # Dark front glass, slightly in front of the shell
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0, -0.028, 0), segments=40, ring_count=20)
    plate = bpy.context.object
    plate.name = "HeadsetPlate"
    plate.scale = (0.084, 0.028, 0.036)
    bpy.ops.object.transform_apply(scale=True)
    assign(plate, plate_mat)
    smooth(plate)

    # Single generic sensor window
    sensor = cube("HeadsetSensor", (0, -0.054, 0.012), (0.046, 0.004, 0.008), sensor_mat, 0.0015)

    # Dark inner housing, so the wearer side reads as a visor rather than a flat plate.
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(0, 0.030, 0), segments=40, ring_count=20)
    inner = bpy.context.object
    inner.name = "HeadsetInner"
    inner.scale = (0.078, 0.020, 0.034)
    bpy.ops.object.transform_apply(scale=True)
    assign(inner, inner_mat)
    smooth(inner)

    # Soft oval gasket around the face opening.
    bpy.ops.mesh.primitive_torus_add(
        major_radius=0.058,
        minor_radius=0.009,
        major_segments=48,
        minor_segments=12,
        location=(0, 0.046, 0),
        rotation=(math.radians(90), 0, 0),
    )
    foam = bpy.context.object
    foam.name = "HeadsetFoam"
    foam.scale = (1.18, 0.62, 1.0)
    bpy.ops.object.transform_apply(scale=True)
    assign(foam, foam_mat)
    smooth(foam)

    # Inner lenses, facing +Y (toward the wearer / camera when turned around).
    lens_l = cyl("LensL", (-0.028, 0.050, 0), 0.0165, 0.006, lens_mat, rot=(math.radians(90), 0, 0), verts=32)
    lens_r = cyl("LensR", (0.028, 0.050, 0), 0.0165, 0.006, lens_mat, rot=(math.radians(90), 0, 0), verts=32)
    rim_l = cyl("RimL", (-0.028, 0.047, 0), 0.0195, 0.004, rim_mat, rot=(math.radians(90), 0, 0), verts=32)
    rim_r = cyl("RimR", (0.028, 0.047, 0), 0.0195, 0.004, rim_mat, rot=(math.radians(90), 0, 0), verts=32)

    arm_l = cube("ArmL", (-0.090, 0.018, 0), (0.016, 0.048, 0.024), shell_mat, 0.006)
    arm_r = cube("ArmR", (0.090, 0.018, 0), (0.016, 0.048, 0.024), shell_mat, 0.006)

    bpy.ops.mesh.primitive_torus_add(
        major_radius=0.088,
        minor_radius=0.007,
        major_segments=48,
        minor_segments=12,
        location=(0, 0.086, 0),
        rotation=(math.radians(90), 0, 0),
    )
    strap = bpy.context.object
    strap.name = "HeadsetStrap"
    strap.scale = (1.02, 0.72, 1.0)
    bpy.ops.object.transform_apply(scale=True)
    assign(strap, strap_mat)
    smooth(strap)

    pad = cube("HeadsetPad", (0, 0.158, 0), (0.052, 0.014, 0.030), strap_mat, 0.006)

    for obj in (shell, plate, sensor, inner, foam, lens_l, lens_r, rim_l, rim_r, arm_l, arm_r, strap, pad):
        parent_keep(obj, root)
    return root


def export_glb(path):
    bpy.ops.export_scene.gltf(
        filepath=path,
        export_format="GLB",
        export_apply=True,
        export_texcoords=True,
        export_normals=True,
        export_materials="EXPORT",
        export_image_format="JPEG",
        export_jpeg_quality=84,
        export_cameras=False,
        export_lights=False,
    )
    print("EXPORTED", path, os.path.getsize(path))


def main():
    reset()
    build_tablet()
    build_headset()
    export_glb(os.path.join(OUT_DIR, "product-set.glb"))


if __name__ == "__main__":
    main()
