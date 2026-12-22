"""Langkah 6: render file .blend di GPU Google Colab lewat Colab CLI, lalu unduh videonya.

Jalankan:  python scripts/render_colab.py output/02_jalan.blend --gpu T4 --samples 64
Hasil:     output/02_jalan.mp4

Ini memakai unit komputasi Colab kamu. Sesi GPU selalu dimatikan di akhir, juga kalau ada yang gagal.
"""
import argparse
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

BLENDER = "https://download.blender.org/release/Blender5.3/blender-5.3.1-linux-x64.tar.xz"

parser = argparse.ArgumentParser()
parser.add_argument("blend", type=Path)
parser.add_argument("--gpu", default="T4", choices=["T4", "L4"])
parser.add_argument("--samples", type=int, default=64)
parser.add_argument("--percent", type=int, default=100)
parser.add_argument("--start", type=int, default=0)
parser.add_argument("--end", type=int, default=0)
parser.add_argument("--fps", type=int, default=24)
parser.add_argument("--minutes", type=int, default=60, help="batas waktu, supaya GPU tidak menyala terus")
args = parser.parse_args()
if not args.blend.is_file():
    sys.exit(f"File tidak ada: {args.blend}")

os.environ.setdefault("PYTHONUTF8", "1")            # mencegah error huruf khusus di Windows
session = "render3d"
video = args.blend.with_suffix(".mp4")
began = time.time()


def colab(*command, timeout=60):
    """Satu perintah Colab CLI. Jawaban yang macet dianggap gagal, bukan ditunggu selamanya."""
    try:
        r = subprocess.run(["colab", *map(str, command)], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
        return r.returncode, (r.stdout + r.stderr).strip()
    except subprocess.TimeoutExpired:
        return 99, "tidak ada jawaban"


def say(*text):
    print(f"[{(time.time() - began) / 60:4.1f} mnt]", *text, flush=True)


def run_there(code, timeout=60):
    with tempfile.TemporaryDirectory() as folder:
        file = Path(folder) / "job.py"
        file.write_text(code, encoding="utf-8")
        return colab("exec", "-s", session, "-f", file, timeout=timeout)


frames = (f" --start {args.start}" if args.start else "") + (f" --end {args.end}" if args.end else "")
JOB = f"""set -e
cd /content
apt-get -qq update >/dev/null 2>&1 || true
apt-get -qq install -y libgl1 libxi6 libxrender1 libxkbcommon0 libsm6 ffmpeg >/dev/null 2>&1
echo TAHAP memasang Blender
mkdir -p blender
wget -q {BLENDER} -O blender.tar.xz
tar -xf blender.tar.xz -C blender --strip-components=1
echo TAHAP render
blender/blender -b scene.blend --python-exit-code 1 -P render_frames.py -- --out /content/frames --samples {args.samples} --percent {args.percent}{frames} > render.txt 2>&1
ffmpeg -y -loglevel error -framerate {args.fps} -pattern_type glob -i 'frames/f_*.png' -vf format=yuv420p -c:v libx264 -crf 14 -movflags +faststart video.mp4
echo VIDEO_SIAP
"""
START = f"""import subprocess
open('/content/job.sh', 'w').write({JOB!r})
subprocess.Popen('nohup bash /content/job.sh > /content/log.txt 2>&1 &', shell=True, start_new_session=True)
print('MULAI')
"""
POLL = """import subprocess
print(subprocess.run("tail -n 2 /content/log.txt; grep -E 'PERANGKAT|PROGRES|Error' /content/render.txt 2>/dev/null | tail -n 2; pgrep -f job.sh > /dev/null && echo MASIH_JALAN || echo BERHENTI", shell=True, capture_output=True, text=True).stdout)
"""

ready = False
try:
    for attempt in range(5):                       # GPU kadang sedang kosong, jadi dicoba beberapa kali
        code, text = colab("new", "-s", session, "--gpu", args.gpu, timeout=150)
        if code == 0:
            break
        say("Belum dapat GPU:", text[-120:])
        time.sleep(15)
    else:
        sys.exit("GPU belum tersedia. Coba lagi nanti atau ganti --gpu.")
    say("Dapat GPU", args.gpu)
    for source, target in ((args.blend, "scene.blend"), (Path(__file__).with_name("render_frames.py"), "render_frames.py")):
        code, text = colab("upload", "-s", session, source, f"/content/{target}", timeout=300)
        if code:
            sys.exit(f"Upload gagal: {text[-300:]}")
    code, text = run_there(START, timeout=90)
    say("Pekerjaan dikirim" if "MULAI" in text else f"Belum ada jawaban, lanjut memantau: {text[-120:]}")

    last = ""
    while time.time() - began < args.minutes * 60:
        time.sleep(20)
        code, text = run_there(POLL, timeout=45)   # satu jawaban yang hilang bukan alasan mematikan render
        if code:
            continue
        lines = [x for x in text.splitlines() if x.startswith(("TAHAP", "PERANGKAT", "PROGRES", "Error"))]
        if lines and lines[-1] != last:
            last = lines[-1]
            say(last)
        if "VIDEO_SIAP" in text:
            ready = True
            break
        if "BERHENTI" in text:
            say("Render berhenti sebelum selesai:\n" + text[-800:])
            break
    if ready:
        for attempt in range(4):
            code, text = colab("download", "-s", session, "/content/video.mp4", video, timeout=300)
            if code == 0 and video.exists():
                say("Video tersimpan:", video)
                break
        else:
            ready = False
            say("Unduhan gagal:", text[-300:])
finally:
    for attempt in range(3):
        code, text = colab("stop", "-s", session, timeout=90)
        if code == 0:
            say("Sesi GPU sudah dimatikan")
            break
    else:
        say("PERINGATAN: sesi mungkin masih menyala. Cek dengan: colab sessions")
sys.exit(0 if ready else 1)
