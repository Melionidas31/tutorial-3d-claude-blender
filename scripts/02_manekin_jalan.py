"""Langkah 4: manekin sederhana yang berjalan. Telapak kaki dikunci di lantai, jadi tidak meluncur.

Jalankan:  blender -b -P scripts/02_manekin_jalan.py
Hasil:     output/02_jalan.blend, output/02_preview/*.png, dan output/02_preview.mp4 kalau ada FFmpeg
"""
import math
import shutil
import subprocess
from pathlib import Path

import bpy
from mathutils import Vector

OUT = Path(__file__).resolve().parent.parent / "output"
PREVIEW = OUT / "02_preview"
PREVIEW.mkdir(parents=True, exist_ok=True)

FPS, CYCLE, FRAMES = 24, 24, 72        # satu siklus (dua langkah) = 24 frame
STRIDE = 1.10                          # jarak satu siklus, dalam meter
DUTY = 0.60                            # bagian siklus saat telapak menapak
HIP, ANKLE, BONE = 0.935, 0.08, 0.45    # tinggi pinggul, tinggi pergelangan, panjang paha = betis

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.fps, scene.frame_start, scene.frame_end = FPS, 1, FRAMES


def material(name, color):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    if mat.node_tree is None:
        mat.use_nodes = True
    bsdf = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Base Color"].default_value = (*color, 1)
    bsdf.inputs["Roughness"].default_value = 0.6
    return mat


SKIN, SHIRT, PANTS, HAIR, SHOE, DARK = (material(n, c) for n, c in (
    ("Kulit", (0.80, 0.52, 0.38)), ("Baju", (0.12, 0.36, 0.58)), ("Celana", (0.13, 0.14, 0.20)),
    ("Rambut", (0.16, 0.08, 0.05)), ("Sepatu", (0.75, 0.30, 0.20)), ("Mata", (0.02, 0.02, 0.03))))


def ball(name, parent, joint, center, size, mat):
    """Bola lonjong. `joint` = titik putar (relatif ke induk), `center` = pusat bola dilihat dari titik putar itu."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1)
    obj = bpy.context.object
    obj.name = name
    for v in obj.data.vertices:
        v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2])) + Vector(center)
    obj.data.materials.append(mat)
    bpy.ops.object.shade_smooth()
    obj.parent, obj.location = parent, joint
    return obj


# ---------- badan. Menghadap -Y, tinggi sekitar 1.7 m
hips = ball("Pinggul", None, (0, 0, HIP), (0, 0, 0.03), (0.15, 0.11, 0.12), PANTS)
chest = ball("Dada", hips, (0, 0, 0.10), (0, 0, 0.20), (0.17, 0.11, 0.24), SHIRT)
head = ball("Kepala", chest, (0, 0, 0.45), (0, -0.01, 0.13), (0.095, 0.11, 0.13), SKIN)
ball("Leher", chest, (0, 0, 0.42), (0, 0, 0.03), (0.045, 0.045, 0.07), SKIN)
ball("Rambut", head, (0, 0, 0), (0, 0.018, 0.165), (0.105, 0.115, 0.115), HAIR)
ball("Hidung", head, (0, 0, 0), (0, -0.122, 0.11), (0.013, 0.018, 0.018), SKIN)
limbs = {}
for side, sx in (("L", 1), ("R", -1)):
    ball(f"Mata.{side}", head, (0, 0, 0), (0.036 * sx, -0.108, 0.145), (0.012, 0.010, 0.016), DARK)
    arm = ball(f"Lengan.{side}", chest, (0.195 * sx, 0, 0.36), (0, 0, -0.13), (0.045, 0.045, 0.16), SHIRT)
    fore = ball(f"LenganBawah.{side}", arm, (0, 0, -0.27), (0, 0, -0.12), (0.035, 0.035, 0.14), SKIN)
    ball(f"Tangan.{side}", fore, (0, 0, -0.25), (0, 0, -0.05), (0.025, 0.040, 0.065), SKIN)
    thigh = ball(f"Paha.{side}", hips, (0.09 * sx, 0, 0), (0, 0, -BONE / 2), (0.072, 0.075, 0.25), PANTS)
    shin = ball(f"Betis.{side}", thigh, (0, 0, -BONE), (0, 0, -BONE / 2), (0.050, 0.052, 0.24), PANTS)
    foot = ball(f"Telapak.{side}", shin, (0, 0, -BONE), (0, -0.05, -0.035), (0.045, 0.125, 0.045), SHOE)
    limbs[side] = (arm, fore, thigh, shin, foot)


# ---------- gerakan
def smooth(t):
    return t * t * (3 - 2 * t)


def foot_at(cycles, offset):
    """Posisi telapak: (maju, tinggi, kemiringan). Saat menapak, posisi majunya tidak berubah sama sekali."""
    p = cycles + offset
    n = math.floor(p)
    p -= n
    lead = DUTY * STRIDE / 2                       # telapak mendarat sejauh ini di depan pinggul
    here = (n - offset) * STRIDE + lead
    if p < DUTY:
        return here, 0.0, 0.0
    t = (p - DUTY) / (1 - DUTY)
    return here + STRIDE * smooth(t), 0.10 * math.sin(math.pi * t), 0.45 * math.sin(2 * math.pi * t)


def key(obj, path, frame):
    obj.keyframe_insert(path, frame=frame)


for frame in range(1, FRAMES + 1):
    c = (frame - 1) / CYCLE
    wave = 2 * math.pi * c
    forward = c * STRIDE
    height = HIP - 0.012 - 0.012 * math.cos(2 * wave)          # badan paling rendah saat kedua kaki membuka
    hips.location = (0, -forward, height)
    hips.rotation_euler = (0, 0, 0.09 * math.cos(wave))
    chest.rotation_euler = (0.05, 0, -0.18 * math.cos(wave))   # bahu berlawanan dengan pinggul
    head.rotation_euler = (-0.04, 0, 0.09 * math.cos(wave))    # kepala tetap menghadap depan
    for obj in (hips, chest, head):
        key(obj, "rotation_euler", frame)
    key(hips, "location", frame)

    for side, offset, sign in (("L", 0.0, 1), ("R", 0.5, -1)):
        joint = forward - 0.09 * sign * math.sin(hips.rotation_euler.z)   # pinggul berputar, jadi pangkal paha ikut maju-mundur
        arm, fore, thigh, shin, foot = limbs[side]
        ahead, lift, pitch = foot_at(c, offset)
        a, b = ahead - joint, height - ANKLE - lift
        reach = min(math.hypot(a, b), 2 * BONE * 0.999)
        line, bend = math.atan2(a, b), math.acos(reach / (2 * BONE))   # IK dua tulang yang sama panjang
        thigh.rotation_euler = (-(line + bend), 0, -hips.rotation_euler.z)
        shin.rotation_euler = (2 * bend, 0, 0)
        foot.rotation_euler = (line - bend + pitch, 0, 0)
        swing = -sign * math.cos(wave)                                  # lengan kiri maju bersama kaki kanan
        arm.rotation_euler = (-0.40 * swing, 0.10 * -sign, 0)
        fore.rotation_euler = (-0.35 - 0.20 * swing, 0, 0)
        for obj in (arm, fore, thigh, shin, foot):
            key(obj, "rotation_euler", frame)

# ---------- lantai bergaris: garis yang jelas membuat gerak maju terlihat
bpy.ops.mesh.primitive_plane_add(size=60)
bpy.context.object.data.materials.append(material("Lantai", (0.60, 0.62, 0.65)))
line_mat = material("Garis", (0.22, 0.24, 0.28))
for i in range(-14, 8):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0.5 * i, 0))
    obj = bpy.context.object
    obj.scale = (12, 0.015, 0.003)
    obj.data.materials.append(line_mat)

# ---------- kamera ikut berjalan, lampu ikut kamera
rig = bpy.data.objects.new("Ikut", None)
scene.collection.objects.link(rig)
for frame in (1, FRAMES):
    rig.location = (0, -(frame - 1) / CYCLE * STRIDE, 0)
    key(rig, "location", frame)
layers = rig.animation_data.action.layers
for curve in (fc for layer in layers for strip in layer.strips for bag in strip.channelbags for fc in bag.fcurves):
    for point in curve.keyframe_points:
        point.interpolation = "LINEAR"


def attach(obj, location, target):
    scene.collection.objects.link(obj)
    obj.parent, obj.location = rig, location
    obj.rotation_euler = (Vector(target) - Vector(location)).to_track_quat("-Z", "Y").to_euler()


camera = bpy.data.objects.new("Camera", bpy.data.cameras.new("Camera"))
camera.data.lens = 45
attach(camera, (3.2, -2.6, 1.3), (0, 0, 0.86))
scene.camera = camera
for name, location, size, power in (("Key", (-2.5, -3.5, 4), 2, 160), ("Fill", (4, -2, 2.5), 3, 60), ("Rim", (0.5, 3.5, 3.5), 1.5, 140)):
    data = bpy.data.lights.new(name, "AREA")
    data.size, data.energy = size, power
    attach(bpy.data.objects.new(name, data), location, (0, 0, 0.9))
scene.world = bpy.data.worlds.new("World")
scene.world.color = (0.40, 0.42, 0.45)
scene.view_settings.view_transform = "Standard"      # warna tetap cerah

# ---------- preview cepat dengan Workbench (bukan hasil akhir)
render, shading = scene.render, scene.display.shading
render.resolution_x, render.resolution_y = 960, 540
render.image_settings.file_format = "PNG"
render.engine = "BLENDER_WORKBENCH"
shading.light, shading.color_type, shading.show_shadows = "STUDIO", "MATERIAL", True
bpy.ops.wm.save_as_mainfile(filepath=str(OUT / "02_jalan.blend"))
render.filepath = str(PREVIEW / "f_")
bpy.ops.render.render(animation=True)

if shutil.which("ffmpeg"):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", str(PREVIEW / "f_%04d.png"),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", str(OUT / "02_preview.mp4")], check=True)
print("SELESAI:", OUT / "02_jalan.blend")
