# Bikin Karakter dan Animasi 3D Pakai Claude Code + Blender

Tutorial bahasa Indonesia, langkah demi langkah. Kamu ngetik perintah, AI yang menulis kode Python dan menjalankan Blender di belakang layar. Jendela Blender tidak perlu dibuka sama sekali.

![Kiri: manekin mentahan. Kanan: karakter jadi. Gerakannya sama.](media/perbandingan.gif)

*Kiri: manekin mentahan, render preview cepat. Kanan: karakter jadi, render Cycles. Gerakan dan setelan kameranya sama, dan dua-duanya dibuat dengan Claude Opus 5.6. [Lihat versi videonya](media/perbandingan.mp4).*

## Alurnya

```text
gambar referensi > model > rig > animasi > preview > cek > render > video
```

Yang bikin hasilnya bagus bukan satu prompt sakti, tapi putarannya: AI bikin, kamu lihat gambarnya, kamu kasih koreksi, ulangi.

## Isi tutorial

| Langkah | Isi | Hasil |
|---|---|---|
| [1. Persiapan](docs/1-persiapan.md) | Pasang Blender, Python, FFmpeg, dan Claude Code | Semua siap dipakai |
| [2. Render pertama](docs/2-render-pertama.md) | Jalankan Blender tanpa membuka jendelanya | Gambar 3D pertama |
| [3. Bikin karakter](docs/3-bikin-karakter.md) | Dari gambar referensi sampai model yang bisa digerakkan | Karakter + rig |
| [4. Animasi](docs/4-animasi.md) | Manekin berjalan, lalu gerakan ke karaktermu | Video preview |
| [5. Cek hasil](docs/5-cek-hasil.md) | Cara menemukan yang salah sebelum render lama | Daftar perbaikan |
| [6. Render di Colab](docs/6-render-colab.md) | Pakai GPU Google, cocok untuk laptop tanpa GPU | Video akhir |
| [7. Video before/after](docs/7-video-before-after.md) | Gabungkan dua video kiri-kanan | Konten siap posting |

Prompt yang tinggal disalin ada di [docs/prompt.md](docs/prompt.md). Kalau ada yang macet, lihat [docs/masalah-umum.md](docs/masalah-umum.md).

## Coba sekarang

Setelah Blender terpasang ([langkah 1](docs/1-persiapan.md)), jalankan dari folder repo ini:

```bash
blender -b -P scripts/01_studio.py
blender -b -P scripts/02_manekin_jalan.py
blender -b output/02_jalan.blend -P scripts/03_cek_kaki.py
```

Hasilnya masuk ke folder `output/`. Skrip di repo ini sudah dites di Blender 5.3.1.

## Yang perlu kamu tahu

- Skrip contoh di sini menghasilkan **manekin sederhana**, bukan karakter berjaket di video. Itu titik mulai supaya kamu paham alurnya.
- Karakter di video dibuat dengan alur yang sama, ditambah **The AI 3D Director Kit** versi pengembangan terbaru (lihat di bawah).
- Hasil AI berbeda tiap kali. Siapkan waktu untuk revisi, terutama di wajah dan tangan.

## Mau langsung lompat ke hasil seperti di video?

**[The AI 3D Director Kit](https://lynk.id/zakiramdhan31/v9v1ylrew0v4)** adalah kit yang dipakai untuk membuat karakter dan animasi di atas. Tutorial ini gratis dan bisa kamu ikuti sampai selesai tanpa kit. Kitnya buat kamu yang mau hemat waktu coba-coba.

Isinya antara lain:

- **Skill siap pasang untuk AI agent**, bisa dipakai di Claude Code, Google Antigravity, Cursor, dan OpenAI Codex.
- **Prompt siap salin** untuk maskot, set dan lighting, iklan produk, kamera, lip-sync, VFX, sampai rakit video.
- **Pengetahuan Blender yang disuling dari lebih dari 100 tutorial**, jadi AI-nya tidak mulai dari nol.
- **Toolkit Python**: cek otomatis, preview 4 sudut, helper kamera dan lighting, plus notebook render Google Colab.
- **Panduan super pemula** dalam bahasa Indonesia dan Inggris.
- **Update seumur hidup**: beli sekali, versi berikutnya ikut dapat.

### [Lihat The AI 3D Director Kit di Lynk](https://lynk.id/zakiramdhan31/v9v1ylrew0v4)

Ada pertanyaan soal kit? DM Instagram [@jakintegral](https://www.instagram.com/jakintegral).

---

Tutorial ini akan diperbarui. Perubahannya dicatat di [CHANGELOG.md](CHANGELOG.md).
