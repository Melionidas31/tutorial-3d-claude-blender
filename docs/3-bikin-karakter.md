# 3. Bikin karakter

Ini bagian paling lama, dan yang paling banyak revisinya.

## 3.1 Siapkan gambar referensi

Ini yang paling menentukan. Tanpa gambar, AI menebak. Siapkan empat gambar:

1. Badan polos dari depan, samping, dan belakang.
2. Baju dan sepatu, tiap bagian terpisah.
3. Wajah dari depan, 3/4, dan samping, plus beberapa ekspresi.
4. Karakter lengkap berpakaian dari depan, samping, dan belakang.

Tipsnya:

- Tangan sedikit terbuka dari badan (pose A), jangan menempel.
- Tinggi karakter sama di semua sudut.
- Latar polos, tanpa bayangan keras.
- Pakai gambar buatanmu sendiri atau yang kamu punya izinnya.

Simpan di folder `refs/`.

## 3.2 Minta rencana dulu

```text
Lihat semua gambar di folder refs/. Jangan bikin apa pun dulu.
Tulis ukuran penting karakternya (tinggi total, tinggi dagu, bahu, pinggang, lutut),
daftar bagian yang perlu dibuat, dan urutan kerjanya. Tandai bagian yang kamu ragu.
```

Kalau AI salah baca gambar, ketahuannya di sini, bukan setelah semuanya jadi.

## 3.3 Bangun per bagian, satu file per bagian

| Urutan | Bagian | Yang dicek |
|---|---|---|
| 1 | Badan dan kepala | Siluet sama dengan referensi dari depan dan samping |
| 2 | Mata, alis, mulut, gigi | Lihat dari dekat, bukan dari jauh |
| 3 | Rambut | Tidak ada helai yang melayang |
| 4 | Baju: celana, kaus, jaket, sepatu | Lapisan luar tidak ditembus lapisan dalam |
| 5 | Rig (tulang) dan ekspresi wajah | Tekuk siku, lutut, dan leher, lalu lihat bentuknya |

Badan tidak harus dari nol. Blender Studio menyediakan [Human Base Meshes](https://www.blender.org/download/demo-files/#assets) dengan lisensi CC0, dan karakter di video mulai dari situ.

Contoh prompt untuk satu bagian:

```text
Kerjakan bagian badan dan kepala saja, di file build_badan.py.
Satuan meter, telapak kaki di z = 0, menghadap -Y.
Setelah jadi, render dari depan, samping, dan belakang tanpa perspektif,
taruh di sebelah gambar referensi, lalu sebutkan 5 perbedaan terbesar.
Perbaiki, dan ulangi sampai perbedaannya kecil. Tunjukkan gambarnya ke saya.
```

## 3.4 Supaya bisa digerakkan

Minta ini **sebelum** rig dibuat, karena sulit ditambahkan belakangan:

- Tulang untuk setiap jari.
- Tulang untuk mata, jadi lirikan bisa diatur.
- Beberapa tulang di rambut, supaya ikut berayun.
- Kedip kiri dan kanan terpisah.
- Bentuk mulut A, I, U, E, O, dan mulut tertutup.

## 3.5 Simpan versi

Minta AI menyimpan sebagai `karakter_v1.blend`, `karakter_v2.blend`, dan seterusnya, jangan menimpa. Kadang versi lama ternyata lebih bagus.

Lanjut: [4. Animasi](4-animasi.md)
