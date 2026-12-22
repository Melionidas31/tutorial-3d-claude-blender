"""Render akhir dengan Cycles, satu PNG per frame. Kalau terputus, jalankan lagi: frame yang sudah jadi dilewati.

Jalankan:  blender -b output/02_jalan.blend -P scripts/render_frames.py -- --out output/frames --samples 64
Pilihan:   --start 1 --end 24   --percent 50
"""
import argparse
import os
import sys
import time

import bpy

parser = argparse.ArgumentParser()
parser.add_argument("--out", required=True)
parser.add_argument("--samples", type=int, default=64)
parser.add_argument("--percent", type=int, default=100)
parser.add_argument("--start", type=int)
parser.add_argument("--end", type=int)
args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])

scene = bpy.context.scene
scene.render.engine = "CYCLES"
prefs = bpy.context.preferences.addons["cycles"].preferences
device = "CPU"
for backend in ("OPTIX", "CUDA", "HIP", "METAL", "ONEAPI"):
    try:
        prefs.compute_device_type = backend
    except TypeError:                              # backend ini tidak ada di komputer ini
        continue
    prefs.get_devices()
    if any(d.type == backend for d in prefs.devices):
        for d in prefs.devices:
            d.use = d.type == backend
        device = backend
        break
scene.cycles.device = "CPU" if device == "CPU" else "GPU"
print("PERANGKAT:", device, flush=True)

scene.cycles.samples = args.samples
scene.cycles.use_adaptive_sampling = True
scene.cycles.use_denoising = True
if hasattr(scene.cycles, "denoising_use_gpu"):      # tanpa ini penghalus noise jalan di CPU dan jauh lebih lama
    scene.cycles.denoising_use_gpu = device != "CPU"
scene.render.resolution_percentage = args.percent
scene.render.image_settings.file_format = "PNG"

out = os.path.abspath(args.out)
os.makedirs(out, exist_ok=True)
first, last = args.start or scene.frame_start, args.end or scene.frame_end
started, done = time.time(), 0
for frame in range(first, last + 1):
    target = os.path.join(out, f"f_{frame:04d}.png")
    if os.path.exists(target):
        continue
    scene.frame_set(frame)                         # memindahkan juga kamera yang terpasang di timeline marker
    temp = os.path.join(out, "sedang_dirender.png")
    scene.render.filepath = temp
    bpy.ops.render.render(write_still=True)
    os.replace(temp, target)                       # nama akhir baru muncul setelah gambarnya utuh
    done += 1
    if done <= 2 or done % 10 == 0:
        print(f"PROGRES frame {frame}/{last}, {(time.time() - started) / done:.1f} detik per frame", flush=True)
print("RENDER_SELESAI", flush=True)
