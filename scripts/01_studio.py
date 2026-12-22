"""Langkah 2: render pertama. Bikin studio kecil berisi tiga bentuk, lalu simpan satu gambar.

Jalankan:  blender -b -P scripts/01_studio.py
Hasil:     output/01_studio.png dan output/01_studio.blend
"""
from pathlib import Path

import bpy
from mathutils import Vector

OUT = Path(__file__).resolve().parent.parent / "output"
OUT.mkdir(exist_ok=True)


def material(name, color, roughness=0.5):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    if mat.node_tree is None:                      # Blender versi lama perlu ini, versi baru sudah otomatis
        mat.use_nodes = True
    bsdf = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Base Color"].default_value = (*color, 1)
    bsdf.inputs["Roughness"].default_value = roughness
    return mat


def look_at(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()


def area_light(name, location, target, size, power):
    data = bpy.data.lights.new(name, "AREA")
    data.size, data.energy = size, power
    obj = bpy.data.objects.new(name, data)
    bpy.context.scene.collection.objects.link(obj)
    obj.location = location
    look_at(obj, target)
    return obj


bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

# Lantai. Semua benda berdiri di z = 0 dan ukurannya dalam meter.
bpy.ops.mesh.primitive_plane_add(size=40)
bpy.context.object.data.materials.append(material("Lantai", (0.62, 0.64, 0.67), 0.9))

shapes = [
    (bpy.ops.mesh.primitive_uv_sphere_add, dict(radius=0.5, location=(-1.2, 0, 0.5), segments=48, ring_count=24), (0.10, 0.32, 0.55)),
    (bpy.ops.mesh.primitive_cube_add, dict(size=0.9, location=(0, 0.2, 0.45)), (0.85, 0.42, 0.20)),
    (bpy.ops.mesh.primitive_cone_add, dict(radius1=0.5, depth=1.0, location=(1.2, 0, 0.5), vertices=64), (0.20, 0.50, 0.33)),
]
for i, (add, options, color) in enumerate(shapes):
    add(**options)
    obj = bpy.context.object
    obj.data.materials.append(material(f"Warna_{i}", color))
    if i == 0:
        bpy.ops.object.shade_smooth()
    if i == 1:                                     # tepi yang sedikit tumpul bikin benda kelihatan nyata
        bevel = obj.modifiers.new("Bevel", "BEVEL")
        bevel.width, bevel.segments = 0.03, 4

# Tiga lampu: utama, pengisi, dan tepi.
area_light("Key", (-3.0, -3.5, 4.0), (0, 0, 0.5), 2.0, 160)
area_light("Fill", (4.0, -3.0, 2.5), (0, 0, 0.5), 3.0, 60)
area_light("Rim", (1.0, 4.0, 3.5), (0, 0, 0.5), 1.5, 140)
scene.world = bpy.data.worlds.new("World")
scene.world.color = (0.35, 0.37, 0.40)

camera = bpy.data.objects.new("Camera", bpy.data.cameras.new("Camera"))
scene.collection.objects.link(camera)
camera.location, camera.data.lens = (0.6, -5.2, 1.7), 50
look_at(camera, (0, 0, 0.5))
scene.camera = camera

scene.view_settings.view_transform = "Standard"     # warna tetap cerah
render = scene.render
render.engine = "CYCLES"
scene.cycles.samples = 32                          # kecil supaya cepat, naikkan kalau sudah cocok
scene.cycles.use_denoising = True
render.resolution_x, render.resolution_y = 960, 540
render.image_settings.file_format = "PNG"
render.filepath = str(OUT / "01_studio.png")
bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=str(OUT / "01_studio.blend"))
print("SELESAI:", render.filepath)
