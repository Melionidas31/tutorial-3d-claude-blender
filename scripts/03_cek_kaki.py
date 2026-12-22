"""Langkah 5: ukur apakah telapak meluncur saat menapak. Angka lebih bisa dipercaya daripada kesan mata.

Jalankan:  blender -b output/02_jalan.blend -P scripts/03_cek_kaki.py
"""
import sys

import bpy

LIMIT_MM = 2.0                          # geseran per frame yang masih wajar saat telapak menapak
scene = bpy.context.scene
failed = False

for name in ("Telapak.L", "Telapak.R"):
    foot = bpy.data.objects[name]
    track = []
    for frame in range(scene.frame_start, scene.frame_end + 1):
        scene.frame_set(frame)
        track.append(foot.matrix_world.translation.copy())
    ground = min(p.z for p in track) + 0.004
    slides = [(b.xy - a.xy).length * 1000 for a, b in zip(track, track[1:]) if a.z < ground and b.z < ground]
    travel = (track[-1].xy - track[0].xy).length
    worst = max(slides)
    ok = worst <= LIMIT_MM
    failed |= not ok
    print(f"{'LULUS' if ok else 'GAGAL'}  {name}: maju {travel:.2f} m, {len(slides)} frame menapak, geseran terbesar {worst:.2f} mm/frame")

sys.exit(1 if failed else 0)
