# 2. Render pertama

```bash
blender -b -P scripts/01_studio.py
```

- `-b` artinya Blender jalan di belakang layar, tanpa jendela.
- `-P` artinya jalankan file Python ini.

Hasilnya `output/01_studio.png`:

![Hasil render pertama](../media/01_studio.png)

## Kenapa lewat Python?

AI tidak pandai mengklik tombol, tapi pandai menulis kode. Semua yang ada di Blender bisa diatur lewat Python, jadi AI bisa bikin scene, merender, melihat gambarnya, lalu memperbaiki sendiri.

## Coba ubah lewat Claude Code

Buka `claude` di folder ini, lalu ketik:

```text
Baca scripts/01_studio.py. Buat salinannya dengan nama scripts/latihan_studio.py.
Ganti kubusnya jadi mug kopi dengan gagang, warna krem. Jalankan dengan Blender,
buka gambar hasilnya, dan perbaiki kalau bentuknya belum mirip mug.
```

Kalimat terakhir itu penting. **Minta AI membuka gambar hasilnya sendiri**, jangan cuma menulis kode. Tanpa itu, AI bisa bilang selesai padahal gagangnya melayang.

## Tiga aturan yang bikin render kelihatan bagus

1. **Pakai ukuran nyata.** Meja 0,75 m, orang 1,7 m. Cahaya jadi masuk akal.
2. **Tumpulkan tepi benda.** Di dunia nyata tidak ada sudut yang benar-benar tajam.
3. **Pakai tiga lampu:** utama, pengisi, dan tepi. Skrip contoh sudah begitu.

Lanjut: [3. Bikin karakter](3-bikin-karakter.md)
