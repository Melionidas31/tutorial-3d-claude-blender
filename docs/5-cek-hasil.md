# 5. Cek hasil sebelum render

Render akhir bisa makan puluhan menit. Semua yang bisa dicek di preview, cek di preview.

## 5.1 Ukur, jangan cuma dilihat

```bash
blender -b output/02_jalan.blend -P scripts/03_cek_kaki.py
```

Hasil yang benar kira-kira begini:

```text
LULUS  Telapak.L: maju 3.27 m, 42 frame menapak, geseran terbesar 0.09 mm/frame
LULUS  Telapak.R: maju 3.30 m, 41 frame menapak, geseran terbesar 0.09 mm/frame
```

Cerita nyata: versi pertama skrip manekin ini **gagal** di tes tersebut. Kakinya bergeser 3 mm per frame karena putaran pinggul lupa dihitung. Di preview nyaris tidak kelihatan, tapi angkanya langsung menunjukkan.

Untuk karaktermu sendiri, minta AI membuat tes serupa:

```text
Buat skrip yang mengukur apakah telapak kaki bergeser saat menapak, apakah ada tulang yang
meloncat antar frame, dan apakah baju menembus badan. Jalankan, dan laporkan angkanya.
```

## 5.2 Lihat lembar frame

Satu gambar berisi banyak frame lebih cepat diperiksa daripada menonton berulang:

```bash
ffmpeg -i output/02_preview.mp4 -vf "select='not(mod(n,6))',scale=320:-2,tile=4x3" -frames:v 1 output/lembar.png
```

## 5.3 Daftar periksa

- [ ] Kaki tidak meluncur dan tidak menembus lantai.
- [ ] Lutut dan siku menekuk ke arah yang benar.
- [ ] Baju tidak tembus saat berjalan dan saat tangan naik.
- [ ] Gigi tidak keluar dari bibir saat mulut terbuka.
- [ ] Mata melihat ke arah yang masuk akal.
- [ ] Wajah cukup besar di layar saat ekspresinya penting.
- [ ] Tepi latar tidak kelihatan di kamera mana pun.

## 5.4 Minta pendapat kedua

AI yang membuat cenderung puas dengan karyanya sendiri. Coba minta AI lain, atau sesi baru, untuk mengkritik videonya. Tapi cek ulang kritiknya, karena reviewer juga bisa salah lihat.

Lanjut: [6. Render di Colab](6-render-colab.md)
