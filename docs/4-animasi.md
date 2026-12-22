# 4. Animasi

## 4.1 Mulai dari manekin

Gerakan dites di badan sederhana dulu. Rendernya hitungan detik, jadi salahnya cepat ketahuan.

```bash
blender -b -P scripts/02_manekin_jalan.py
```

![Manekin berjalan](../media/02_jalan.gif)

Hasilnya `output/02_jalan.blend`, dan `output/02_preview.mp4` kalau FFmpeg terpasang.

Yang dilakukan skrip itu:

- **Telapak dikunci di lantai.** Posisi telapak ditentukan dulu, baru sudut paha dan betis dihitung (namanya IK). Kalau dibalik, kaki kelihatan meluncur.
- **Bahu berlawanan arah dengan pinggul**, dan tangan kiri maju bersama kaki kanan.
- **Badan naik turun sedikit**, paling rendah saat kedua kaki terbuka.
- **Lantainya bergaris**, supaya gerak majunya kelihatan.

## 4.2 Angka yang bisa dipakai

Untuk video 24 frame per detik:

| Gerakan | Angka awal |
|---|---|
| Satu langkah jalan santai | 12 frame |
| Mata melirik sebelum kepala menoleh | 4 sampai 6 frame lebih dulu |
| Kedip | Di tengah tolehan, saat kepala paling cepat |
| Rambut | Mulai bergerak sekitar 4 frame setelah kepala |
| Gestur tangan | Naik 11 sampai 12 frame, lalu tahan sebentar |
| Dua tangan | Beda 3 sampai 4 frame, jangan kembar |

## 4.3 Tulis adegannya sebelum dianimasikan

```text
Animasikan karakter di karakter_v1.blend, 12 detik, 24 fps:
0-3 dtk   jalan masuk lalu berhenti (kamera samping, ikut berjalan)
3-5 dtk   menoleh ke kiri lalu kembali (kamera dekat wajah)
5-9 dtk   menjelaskan dengan dua tangan, lalu satu tangan (kamera setengah badan)
9-12 dtk  sedih, lalu girang (kamera dekat wajah)

Mata bergerak sebelum kepala. Dua tangan jangan kembar. Saat diam, badan tetap bernapas.
Buat preview dengan Workbench dulu, jangan render Cycles. Tunjukkan lembar frame-nya.
```

## 4.4 Emosi bukan cuma wajah

Urutan pengaruhnya: badan, kepala, arah mata, baru mulut. Orang sedih bahunya turun dan kepalanya jatuh. Kalau cuma mulutnya yang diubah, hasilnya kaku.

Kamera juga ikut menentukan. Ekspresi yang bagus tidak akan terbaca kalau karakternya direkam seluruh badan.

Lanjut: [5. Cek hasil](5-cek-hasil.md)
