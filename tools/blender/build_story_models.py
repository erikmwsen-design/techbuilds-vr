"""
Original procedural models for the homepage scroll story.
Generic thin-bezel tablet on a stand, and a logo-free standalone VR headset.
No third-party meshes, no logos, no brand camera layout.
"""
import math
import os

import bpy
from mathutils import Vector

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT_DIR = os.path.join(ROOT, "assets", "models")
TEX_DASH = os.path.join(os.path.dirname(__file__), "dashboard-screen.jpg")

os.makedirs(OUT_DIR, exist_ok=True)


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def principled(name, color, roughness=0.45, metallic=0.0, emission=None, emission_strength=0.0, coat=0.0, coat_roughness=0.18, specular=0.35):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = coat
        bsdf.inputs["Coat Roughness"].default_value = coat_roughness
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = specular
    if emission is not None:
        bsdf.inputs["Emission Color"].default_value = (*emission, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emission_strength
    return mat


def image_mat(name, path):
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
    bsdf.inputs["Emission Strength"].default_value = 0.55
    bsdf.inputs["Roughness"].default_value = 0.22
    bsdf.inputs["Metallic"].default_value = 0.0
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = 0.35
        bsdf.inputs["Coat Roughness"].default_value = 0.12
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


def bevel(obj, width=0.004, segments=4):
    mod = obj.modifiers.new("Bevel", "BEVEL")
    mod.width = width
    mod.segments = segments
    mod.limit_method = "ANGLE"
    mod.angle_limit = math.radians(35)
    apply_mods(obj)
    smooth(obj)


def cube(name, loc, scale, mat, bevel_w=0.003, segments=4):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    # Blender 5 applies location by default unless the flags are explicit.
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    assign(obj, mat)
    if bevel_w:
        bevel(obj, min(bevel_w, min(scale) * 0.42), segments)
    else:
        smooth(obj)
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
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    assign(obj, mat)
    return obj


def empty(name, loc=(0, 0, 0)):
    obj = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(obj)
    obj.location = loc
    return obj


def parent_keep(child, parent_obj):
    bpy.context.view_layer.update()
    world = child.matrix_world.copy()
    child.parent = parent_obj
    child.matrix_world = world


def curve_front(obj, amount=0.004):
    """Push the front face slightly outward so the visor is gently convex."""
    mesh = obj.data
    ys = [v.co.y for v in mesh.vertices]
    front = min(ys)
    span_x = max(abs(v.co.x) for v in mesh.vertices) or 1.0
    span_z = max(abs(v.co.z) for v in mesh.vertices) or 1.0
    for v in mesh.vertices:
        if v.co.y < front + 0.0035:
            nx = v.co.x / span_x
            nz = v.co.z / span_z
            falloff = max(0.0, 1.0 - (nx * nx * 0.85 + nz * nz))
            v.co.y -= amount * falloff
    mesh.update()


def fabric_strap(name, points, width, thickness, mat, upright=False):
    """Flat fabric band. Upright puts the wide face on the side of the head."""
    profile = bpy.data.curves.new(name + "Profile", "CURVE")
    profile.dimensions = "2D"
    spline = profile.splines.new("POLY")
    hw, ht = width * 0.5, thickness * 0.5
    if upright:
        corners = ((-ht, -hw), (ht, -hw), (ht, hw), (-ht, hw))
    else:
        corners = ((-hw, -ht), (hw, -ht), (hw, ht), (-hw, ht))
    spline.points.add(len(corners) - 1)
    for point, (x, y) in zip(spline.points, corners):
        point.co = (x, y, 0, 1)
    spline.use_cyclic_u = True
    profile_obj = bpy.data.objects.new(name + "Profile", profile)
    bpy.context.collection.objects.link(profile_obj)
    # Keep the wide face of the band upright around the head.
    profile_obj.rotation_euler = (0.0, 0.0, 0.0)

    curve = bpy.data.curves.new(name + "Curve", "CURVE")
    curve.dimensions = "3D"
    curve.resolution_u = 18
    curve.bevel_mode = "OBJECT"
    curve.bevel_object = profile_obj
    curve.use_fill_caps = True
    path = curve.splines.new("BEZIER")
    path.bezier_points.add(len(points) - 1)
    for point, coord in zip(path.bezier_points, points):
        point.co = coord
        point.handle_left_type = "AUTO"
        point.handle_right_type = "AUTO"
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.convert(target="MESH")
    obj = bpy.context.object
    obj.name = name
    assign(obj, mat)
    smooth(obj)
    bpy.data.objects.remove(profile_obj, do_unlink=True)
    return obj


def world_min_z(root):
    bpy.context.view_layer.update()
    lowest = 1e9
    for obj in root.children_recursive:
        if obj.type != "MESH":
            continue
        for corner in obj.bound_box:
            lowest = min(lowest, (obj.matrix_world @ Vector(corner)).z)
    return lowest


def sit_on_floor(root, clearance=0.0):
    root.location.z += clearance - world_min_z(root)
    bpy.context.view_layer.update()


def build_tablet():
    """Thin landscape tablet. Built flat, then leaned on a connected kickstand."""
    root = empty("TabletRoot")
    body_mat = principled("TabletBody", (0.18, 0.19, 0.21), roughness=0.34, metallic=0.78)
    edge_mat = principled("TabletEdge", (0.10, 0.105, 0.115), roughness=0.30, metallic=0.62)
    bezel_mat = principled("TabletBezel", (0.012, 0.013, 0.016), roughness=0.22, metallic=0.08)
    screen_mat = image_mat("TabletScreen", TEX_DASH)
    cam_mat = principled("TabletCam", (0.01, 0.012, 0.016), roughness=0.18, metallic=0.25, coat=0.2)
    stand_mat = principled("TabletStand", (0.20, 0.21, 0.23), roughness=0.36, metallic=0.7)
    foot_mat = principled("TabletFoot", (0.06, 0.062, 0.068), roughness=0.72)

    body = cube("TabletBody", (0, 0, 0), (0.246, 0.166, 0.0056), body_mat, 0.0022, 5)
    lip = cube("TabletLip", (0, 0, 0.0024), (0.244, 0.164, 0.0010), edge_mat, 0.0014, 3)
    bezel = cube("TabletBezel", (0, 0, 0.0030), (0.238, 0.158, 0.0005), bezel_mat, 0.0010, 3)
    screen = plane("TabletScreen", (0, 0, 0.0034), (0.226, 0.141), screen_mat)
    cam = cyl("TabletCam", (0.0, 0.0732, 0.0035), 0.0018, 0.0005, cam_mat, verts=20)

    for obj in (body, lip, bezel, screen, cam):
        parent_keep(obj, root)

    # Kickstand is built in tablet space, behind the screen, then the whole
    # assembly is leaned back. That keeps the stand off the front face.
    hinge_at = Vector((0.0, -0.022, -0.0084))
    foot_at = Vector((0.0, -0.070, -0.078))
    hinge = cyl(
        "StandHinge",
        (hinge_at.x, hinge_at.y, hinge_at.z),
        0.0034,
        0.062,
        stand_mat,
        rot=(0.0, math.radians(90), 0.0),
        verts=24,
    )
    delta = foot_at - hinge_at
    mid = (hinge_at + foot_at) * 0.5
    stand = cube("TabletStand", (mid.x, mid.y, mid.z), (0.048, 0.0052, delta.length), stand_mat, 0.0010, 3)
    stand.rotation_mode = "QUATERNION"
    stand.rotation_quaternion = delta.normalized().to_track_quat("Z", "Y")
    foot = cube("TabletFoot", (foot_at.x, foot_at.y, foot_at.z), (0.072, 0.022, 0.0044), foot_mat, 0.0010, 3)
    for obj in (hinge, stand, foot):
        parent_keep(obj, root)

    # Stand the tablet up, screen toward the camera, leaning back on the kickstand.
    # Keep it level: a sideways roll reads as the tablet falling over.
    root.rotation_euler = (math.radians(76), 0.0, 0.0)
    sit_on_floor(root, 0.0)
    return root


def build_headset():
    """
    Generic standalone headset. Front visor faces -Y, wearer side faces +Y.
    Dark satin faceplate, flush sensor windows, soft facial interface, fabric strap.
    """
    root = empty("HeadsetRoot")

    shell_mat = principled("HeadsetShell", (0.62, 0.64, 0.67), roughness=0.48, metallic=0.0, specular=0.30)
    visor_mat = principled("HeadsetVisor", (0.010, 0.011, 0.014), roughness=0.38, metallic=0.04, coat=0.06, coat_roughness=0.28, specular=0.22)
    sensor_mat = principled("HeadsetSensor", (0.004, 0.005, 0.007), roughness=0.22, metallic=0.18, coat=0.12, coat_roughness=0.18, specular=0.45)
    foam_mat = principled("HeadsetFoam", (0.055, 0.057, 0.062), roughness=0.94, specular=0.10)
    inner_mat = principled("HeadsetInner", (0.010, 0.011, 0.014), roughness=0.86, specular=0.10)
    lens_mat = principled("HeadsetLens", (0.012, 0.014, 0.018), roughness=0.72, metallic=0.0, coat=0.0, specular=0.08)
    rim_mat = principled("HeadsetRim", (0.018, 0.019, 0.022), roughness=0.78, specular=0.10)
    strap_mat = principled("HeadsetStrap", (0.22, 0.23, 0.25), roughness=0.90, specular=0.12)
    pad_mat = principled("HeadsetPad", (0.12, 0.125, 0.14), roughness=0.88, specular=0.10)
    arm_mat = principled("HeadsetArm", (0.56, 0.58, 0.61), roughness=0.46, metallic=0.04, specular=0.28)

    parts = []

    # Main housing: wider than tall, deep enough to read as a visor rather than a disc.
    shell = cube("HeadsetShell", (0, 0.0, 0.0), (0.164, 0.070, 0.084), shell_mat, 0.018, 6)
    parts.append(shell)

    # Dark front visor, inset so a light rim of the shell stays visible.
    visor = cube("HeadsetVisor", (0, -0.034, 0.0), (0.146, 0.007, 0.068), visor_mat, 0.013, 6)
    curve_front(visor, 0.0034)
    parts.append(visor)

    # Flush sensor windows. Generic layout, no logo.
    sensors = (
        ("SensorL", (-0.044, -0.0384, 0.015), 0.0023),
        ("SensorR", (0.044, -0.0384, 0.015), 0.0023),
        ("SensorC", (0.000, -0.0386, 0.018), 0.0017),
        ("SensorBL", (-0.024, -0.0384, -0.015), 0.0019),
        ("SensorBR", (0.024, -0.0384, -0.015), 0.0019),
    )
    for name, loc, radius in sensors:
        glass = cyl(name, loc, radius, 0.0006, sensor_mat, rot=(math.radians(90), 0, 0), verts=20)
        parts.append(glass)

    # Soft facial interface seated on the wearer side. Kept close to the shell
    # so it reads as a cushion, not a separate ring floating in front.
    bpy.ops.mesh.primitive_torus_add(
        major_radius=0.040,
        minor_radius=0.009,
        major_segments=72,
        minor_segments=16,
        location=(0, 0.052, 0.000),
        rotation=(math.radians(90), 0, 0),
    )
    foam = bpy.context.object
    foam.name = "HeadsetFoam"
    foam.scale = (1.28, 1.0, 0.70)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    assign(foam, foam_mat)
    smooth(foam)
    parts.append(foam)

    nose = cube("HeadsetNose", (0, 0.050, -0.026), (0.020, 0.014, 0.014), foam_mat, 0.005, 3)
    parts.append(nose)

    # Dark liner fills the wearer opening so the inside does not read as a white box.
    cavity = cube("HeadsetInner", (0, 0.028, 0.000), (0.128, 0.018, 0.062), inner_mat, 0.010, 4)
    parts.append(cavity)

    for side, x in (("L", -0.023), ("R", 0.023)):
        housing = cube(
            "LensHousing" + side,
            (x, 0.034, 0.002),
            (0.028, 0.008, 0.022),
            rim_mat,
            0.006,
            4,
        )
        lens = cube(
            "Lens" + side,
            (x, 0.0362, 0.002),
            (0.020, 0.0012, 0.015),
            lens_mat,
            0.005,
            4,
        )
        parts.extend((housing, lens))

    arm_l = cube("ArmL", (-0.088, 0.018, 0.0), (0.014, 0.028, 0.016), arm_mat, 0.005, 4)
    arm_r = cube("ArmR", (0.088, 0.018, 0.0), (0.014, 0.028, 0.016), arm_mat, 0.005, 4)
    parts.extend((arm_l, arm_r))

    # Halo strap rises above the shell so the band reads from the front.
    strap = fabric_strap(
        "HeadsetStrap",
        (
            (-0.096, 0.028, 0.006),
            (-0.078, 0.092, 0.048),
            (0.000, 0.138, 0.062),
            (0.078, 0.092, 0.048),
            (0.096, 0.028, 0.006),
        ),
        0.024,
        0.0034,
        strap_mat,
        upright=True,
    )
    parts.append(strap)

    top = fabric_strap(
        "HeadsetTopStrap",
        (
            (0.000, 0.010, 0.040),
            (0.000, 0.070, 0.058),
            (0.000, 0.128, 0.028),
        ),
        0.012,
        0.0024,
        strap_mat,
    )
    parts.append(top)

    pad = cube("HeadsetPad", (0, 0.136, 0.018), (0.042, 0.012, 0.024), pad_mat, 0.005, 4)
    parts.append(pad)

    for obj in parts:
        parent_keep(obj, root)

    sit_on_floor(root, 0.001)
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
        export_jpeg_quality=92,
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
