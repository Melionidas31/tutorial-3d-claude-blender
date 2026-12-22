# 6. Render di Google Colab

Render Cycles berat untuk laptop tanpa GPU. Solusinya, pinjam GPU Google lewat Colab CLI. Laptopmu cuma mengirim file dan mengunduh hasilnya.

## 6.1 Pasang dan masuk

```bash
pip install google-colab-cli
colab sessions
```

Perintah kedua membuka browser untuk masuk ke akun Google. Kalau sudah berhasil, jawabannya `No active sessions`.

> **Soal biaya:** GPU memakai unit komputasi Colab, dan tidak semua akun mendapat GPU. Contoh di sini dites dengan Colab Pro. Cek sisa unitmu dengan `colab usage`.

## 6.2 Tes dulu beberapa frame

```bash
python scripts/render_colab.py output/02_jalan.blend --gpu T4 --samples 32 --percent 50 --start 1 --end 5
```

Kalau hasilnya benar, baru jalankan semuanya:

```bash
python scripts/render_colab.py output/02_jalan.blend --gpu T4 --samples 48
```

Hasilnya `output/02_jalan.mp4`. Yang dikerjakan skrip itu:

1. Menyalakan sesi GPU.
2. Mengirim file `.blend` dan memasang Blender di sana.
3. Merender semua frame, lalu menggabungkannya jadi video.
4. Mengunduh videonya.
5. **Mematikan sesi GPU**, juga kalau ada yang gagal di tengah jalan.

Jangan matikan atau tidurkan laptop selama skrip berjalan, karena dia yang memantau dan mengunduh.

## 6.3 Berapa lama?

Manekin contoh (72 frame, 960x540, 48 sampel) selesai sekitar **3 menit** di T4, sudah termasuk memasang Blender dan mengunduh videonya. Per frame sekitar 1,2 detik.

Contoh nyata dari karakter di video, ukuran 960x1080, 64 sampel, 300 frame (12,5 detik):

| GPU | Per frame | Total render |
|---|---|---|
| T4 | 4,7 detik | sekitar 23 menit |
| L4 | 2,3 detik | sekitar 12 menit (perkiraan dari potongan yang sempat dirender) |

L4 lebih cepat, tapi lebih sering habis. Kalau lama tidak dapat, pakai T4.

## 6.4 Pakai file `.blend` sendiri

Tekstur harus ikut di dalam filenya, kalau tidak hasilnya jadi ungu. Minta ke Claude Code:

```text
Buka karakter_v1.blend, masukkan semua tekstur dan file luar ke dalamnya (pack all),
lalu simpan sebagai karakter_v1_colab.blend. Buka lagi file itu dan pastikan tidak ada yang hilang.
```

Lalu kirim file barunya:

```bash
python scripts/render_colab.py karakter_v1_colab.blend --gpu T4 --minutes 90
```

`--minutes` adalah batas waktu, supaya GPU tidak menyala terus kalau ada masalah.

## 6.5 Punya GPU sendiri?

Render langsung di komputermu. Kalau terputus, jalankan lagi dan frame yang sudah jadi akan dilewati:

```bash
blender -b output/02_jalan.blend -P scripts/render_frames.py -- --out output/frames --samples 48
ffmpeg -framerate 24 -i output/frames/f_%04d.png -c:v libx264 -crf 16 -pix_fmt yuv420p output/02_jalan.mp4
```

Lanjut: [7. Video before/after](7-video-before-after.md)
