# Tropical Luxury Villa

[English / All languages](README.md)

Proyek arsitektur prosedural di Blender oleh ap2332 dan OpenAI Codex. Proyek ini memuat kode, model, dan render yang dihasilkan AI.

![Kolam renang dan vila](renders/Swimming_Pool.png)

[Unduh proyek Blender](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa.blend) · [Tonton atau unduh gerakan kamera 15 detik](https://github.com/ap2332/blender1/releases/download/v1.0.0/Tropical_Luxury_Villa_Golden_Hour.mp4) · [Enam hasil render](renders/)

## Melihat adegan

Buka proyek di Blender 5.3.1. Adegan mencakup vila dua lantai, tiga kamar tidur, ruang keluarga dan makan terbuka, kolam renang tanpa batas, dan taman tropis. Materialnya prosedural, jadi tidak perlu mengunduh aset eksternal.

- Bingkai 1–360 menampilkan gerakan kamera memutari vila saat golden hour pada 24 fps. Tekan Numpad 0 untuk tampilan kamera dan Spasi untuk memutar.
- Lompat ke bingkai 400 untuk melihat pratinjau pencahayaan malam. Bingkai ini berada di luar rentang video.
- Pilih kamera lain dalam koleksi “09 | Photography”, lalu tekan Ctrl + Numpad 0 untuk mengganti komposisi.

## Membangun ulang

Letakkan skrip di folder kosong yang terpisah, lalu jalankan perintah di bawah di folder tersebut. Skrip akan menimpa berkas bernama sama; cadangkan versi yang telah diubah terlebih dahulu.

```sh
blender -b --factory-startup -P Blender_Build_Script.py -- build
```

Hapus `-- build` di akhir untuk turut mengekspor enam PNG berukuran 1920 × 1080. Skrip membuat bingkai kunci kamera; video dirender per bingkai dengan Cycles dan dikodekan sebagai H.264. Video rilis menggunakan 12 sampel dan pengurangan derau OptiX; pengaturan bawaan proyek adalah 96 sampel.

## Lisensi

[MIT-0](LICENSE-mit-0.md) OR [0BSD](LICENSE-0bsd.md) OR [CC0-1.0](LICENSE-cc0.md)
