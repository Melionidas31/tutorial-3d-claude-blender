# Masalah umum

**`blender` tidak dikenali**
Buat jalan pintas seperti di [langkah 1](1-persiapan.md), atau tulis alamat lengkap file `blender.exe`.

**Skrip error setelah update Blender**
Perintah Python Blender kadang berubah antar versi. Salin pesan error-nya ke Claude Code dan sebutkan versi Blender yang kamu pakai.

**Tidak ada file MP4**
FFmpeg belum terpasang atau belum dikenali. Gambar per frame tetap ada di `output/02_preview/`.

**Render di laptop lama sekali**
Kecilkan dulu: `--percent 50 --samples 16`. Kalau baris `PERANGKAT` tertulis `CPU`, Blender tidak menemukan GPU yang cocok. Pakai [Colab](6-render-colab.md).

**"Belum dapat GPU" di Colab**
GPU sedang habis. Skripnya mencoba beberapa kali. Kalau tetap gagal, coba lagi nanti atau ganti `--gpu`.

**Colab terputus di tengah jalan**
Jalankan `colab sessions`. Kalau `render3d` masih ada, matikan dengan `colab stop -s render3d`, lalu mulai lagi.

**Kaki kelihatan meluncur padahal lulus tes**
Biasanya kameranya ikut bergerak dan lantainya polos. Beri garis atau tekstur di lantai.

**Karakternya tidak mirip referensi**
Minta AI menaruh render dan referensi berdampingan dari sudut yang sama, lalu menyebutkan perbedaannya satu per satu. Perintah "bikin lebih mirip" terlalu umum.

**AI bilang selesai padahal jelek**
Minta dia membuka gambarnya dan menyebutkan 5 hal yang masih kurang.
