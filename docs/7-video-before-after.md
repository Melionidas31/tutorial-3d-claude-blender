# 7. Video before/after

Supaya perbandingannya enak dilihat, samakan tiga hal: **gerakan, waktu, dan kamera**. Yang beda cukup karakternya.

Contoh ini menaruh preview manekin di kiri dan render akhirnya di kanan. Butuh hasil dari langkah 4 dan 6:

```bash
ffmpeg -framerate 24 -i output/02_preview/f_%04d.png -i output/02_jalan.mp4 -filter_complex "[0:v]crop=540:540[a];[1:v]crop=540:540[b];[a][b]hstack=2,format=yuv420p" -c:v libx264 -crf 18 -movflags +faststart output/before_after.mp4
```

Untuk karaktermu, ganti dua masukannya dengan videomu sendiri. Ukuran keduanya harus sama tinggi.

## Jujur soal labelnya

Tulis apa yang memang dibandingkan. "Mentahan" dan "jadi" itu jelas. Kalau labelnya nama versi AI, pastikan tiap sisi memang dibuat oleh versi itu. Penonton cepat sadar kalau tidak.

## Ide konten lain

- Preview abu-abu di kiri, render akhir di kanan.
- Gambar referensi di kiri, model 3D di kanan.
- Versi 1, 2, 3, dan 4 dari karakter yang sama.

Selesai! Mau lanjut lebih jauh? Lihat [The AI 3D Director Kit](https://lynk.id/zakiramdhan31/v9v1ylrew0v4), kit yang dipakai untuk membuat karakter di video tutorial ini. Beli sekali, update seumur hidup.

Kembali ke [halaman utama](../README.md)
