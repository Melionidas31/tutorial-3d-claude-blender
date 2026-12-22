# 1. Persiapan

## Yang dibutuhkan

| Aplikasi | Untuk apa | Biaya |
|---|---|---|
| [Blender](https://www.blender.org/download/) 5.3 | Mesin 3D-nya | Gratis |
| [Python](https://www.python.org/downloads/) 3.10 ke atas | Menjalankan skrip Colab | Gratis |
| [FFmpeg](https://ffmpeg.org/download.html) | Mengubah gambar jadi video | Gratis |
| [Claude Code](https://code.claude.com/docs/en/setup) | AI yang menulis dan menjalankan kode | Butuh akun Claude berbayar atau API |

AI agent lain yang bisa membaca file dan menjalankan perintah juga bisa dipakai. Contoh di sini memakai Claude Code.

## Pasang

**Windows** (PowerShell):

```powershell
winget install BlenderFoundation.Blender
winget install Python.Python.3.12
winget install Gyan.FFmpeg
```

**Mac** (dengan [Homebrew](https://brew.sh)):

```bash
brew install --cask blender
brew install python ffmpeg
```

Claude Code dipasang lewat [halaman resminya](https://code.claude.com/docs/en/setup). Tutup dan buka lagi terminal setelah semuanya terpasang.

## Supaya perintah `blender` dikenali

Coba ketik `blender --version`. Kalau muncul nomor versi, lanjut ke langkah 2.

Kalau tidak dikenali, buat jalan pintas untuk terminal yang sedang terbuka:

```powershell
# Windows. Sesuaikan angka versinya
Set-Alias blender "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"
```

```bash
# Mac
alias blender="/Applications/Blender.app/Contents/MacOS/Blender"
```

## Ambil repo ini

Klik tombol hijau **Code > Download ZIP**, lalu ekstrak. Kalau sudah punya Git, klik tombol yang sama dan salin alamatnya untuk `git clone`.

Buka terminal di folder hasil ekstraknya, lalu jalankan `claude`.

Lanjut: [2. Render pertama](2-render-pertama.md)
