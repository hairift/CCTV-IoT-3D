# CCTV-IoT-3D

Prototipe mekanik kamera surya untuk [CCTV-IoT](https://github.com/hairift/CCTV-IoT) berbasis ESP32-S3 CAM dengan mikrofon INMP441, penguat MAX98357A dan speaker 70 × 30 × 20 mm. Dua servo mengatur arah kamera. Panel surya dipasang pada lengan dinding terpisah agar bobotnya tidak ikut diputar servo.

![Rakitan kamera, garpu pan–tilt dan panel surya pada dua lengan dinding](Rakitan.png)

[Unduh paket ZIP](https://github.com/hairift/CCTV-IoT-3D/raw/refs/heads/main/CCTV-3D.zip) · [Model Blender](CCTV.blend) · [Panduan perakitan](Panduan.md) · [Lisensi proprietary](LICENSE)

> **Status prototipe** — Model sudah diperiksa secara digital. Kecocokan komponen, beban servo dan kekuatan cetakan belum diuji secara fisik. Casing berventilasi dan tidak kedap hujan.

## Letak kamera dan audio

Lensa masuk ke lubang tengah di antara dua IR. Sensor duduk di 15 dan pita fleksibel menuju PCB pada baki lepas 16. Ukuran contoh PCB 27 × 40 mm. Periksa varian S3 dan pita sebelum mencetak bodi.

![Penempatan lensa dan papan ESP32-S3](Kamera.png)

Lihat [gambar ukuran](Posisi.svg) dan [panduan S3 dan audio](S3-Audio.md) untuk urutan memasang lensa, mikrofon di bawah IR kiri, amplifier pada baki daya dan speaker di atas atap.

**Jika sudah mencetak revisi 02**, ganti bagian 01, 02 dan 04, lalu tambah 15–18. Bagian 03 dan 05–14 tetap dipakai.

## Jalur kabel dan bongkar pasang

![Posisi tiga kabel pada sisi belakang](Kabel.png)

Dari atas ke bawah, blok masuk menampung **panel surya hijau**, **tilt jingga**, lalu **pan biru**. Empat keping blok dapat diangkat setelah atap dibuka. Kabel dengan konektor terpasang bisa dikeluarkan dari atas. [Lihat jalur, panjang awal dan urutan servis](Kabel.md).

- **[CCTV.blend](CCTV.blend)** — Isi nomor frame di Timeline. Pilih 1 untuk rakitan, 20 untuk kamera S3, 30 untuk audio, 40 untuk interior, 70 untuk kabel, 90 untuk port, 110 untuk bongkar dan 150 untuk merakit kembali.
- **[CCTV-Edit.blend](CCTV-Edit.blend)** — Versi tanpa keyframe. Pilih komponen dan tekan G untuk menggeser, R untuk memutar atau H untuk menyembunyikan.

![Bongkar komponen kepala kamera](Bongkar.png)

## Sebelum mencetak

Untuk perakitan yang sudah mendapat izin, mulai dari [enam sampel uji](Uji/) pada skala 100% dalam milimeter. Gunakan setelan yang sama dengan cetakan akhir.

| Sampel | Yang perlu dicocokkan |
| --- | --- |
| [A · Depan](Uji/A_Front.stl) | Dudukan mic, lensa Ø13 mm, dua modul IR Ø20,8 mm dan LED Ø5,3 mm |
| [B · Servo](Uji/B_Servo.stl) | Servo kelas MG996R, bukaan 21,6 × 42 mm dan pola baut 10 × 49,5 mm |
| [C · Samping](Uji/C_Side.stl) | PIR Ø13 mm dan sakelar Ø12,5 mm |
| [D · Port](Uji/D_Port.stl) | Coba keping 11–14 pada rel 16 mm dengan selongsong dan kabel asli |
| [E · Rel S3](Uji/E_S3Rails.stl) | Baki 16 pada dua alur 3,7 mm |
| [F · Speaker](Uji/F_Speaker.stl) | Penampang bawah rongga modul 70 × 30 × 20 mm |

Periksa juga ukuran kipas 30 × 30 × 10 mm, paket dua sel 18650 dan panel surya 100 × 160 mm. Semua ukuran tersebut merupakan asumsi desain. Jika satu bukaan meleset, revisi bukaan itu agar jarak antarbaut tetap sesuai.

## Isi proyek

| Berkas | Fungsi |
| --- | --- |
| [STL 01–04](STL/) | Bodi 94 × 160 × 60 mm, atap, pelat muka dan baki daya |
| [STL 05–08](STL/) | Garpu, dudukan servo tilt, bushing dan lengan kamera |
| [STL 09–10](STL/) | Lengan dan baki panel surya berengsel |
| [STL 11–14](STL/) | Blok masuk tiga jalur yang bisa dilepas |
| [STL 15–18](STL/) | Dudukan sensor, baki S3, dudukan INMP441 dan rumah speaker |
| [CCTV.blend](CCTV.blend) | Rakitan dengan komponen cetak dan contoh ukuran perangkat keras dalam koleksi terpisah |
| [model.py](model.py), [harness.py](harness.py), [studio.py](studio.py) dan [edit.py](edit.py) | Pembuatan geometri, ekspor STL, penyusunan rakitan dan render |
| [QA.json](QA.json) dan [check.txt](check.txt) | Hasil pemeriksaan mesh Blender dan catatan pengujian geometri |

![Ruang elektronik dengan atap dilepas](Interior.png)

## Pemeriksaan digital

Ke-24 STL terbaca sebagai volume tertutup. Pada 30 kombinasi sudut yang diuji, tidak ditemukan benturan antara kepala kamera, garpu dan dudukan tetap. Sampel garis tengah sepuluh kurva pada posisi netral diperiksa terhadap permukaan komponen dan bundel lain. Entri CONTACT di check.txt menandai ujung yang terhubung. Simulasi sudut belum mencakup gerak kabel, semua pengikat atau deformasi akibat beban. Lihat [panduan](Panduan.md) untuk sudut uji, urutan perakitan dan konfigurasi firmware.

## Membuat ulang model

Gunakan Python 3.11 dan Blender 5.3.1. Jalankan dari akar proyek di salinan kerja terpisah karena skrip menulis ulang STL, file Blender dan render. Pastikan perintah blender tersedia di PATH.

```sh
python -m pip install -r requirements.txt
python model.py
blender -b --python-exit-code 1 -P studio.py
blender -b CCTV.blend --python-exit-code 1 -P edit.py
```

model.py menghasilkan scene.json dan routes.json untuk studio.py. edit.py membuat versi tanpa keyframe. Setelah mengubah geometri, ulangi pemeriksaan sebelum mencetak. Hasil QA yang disertakan hanya berlaku untuk versi yang diunggah.

## Referensi dan hak penggunaan

Desain mekanik ini dibuat dengan acuan [video Max Imagination](https://www.youtube.com/watch?v=Ul0h5Maeoeg) dan [pratinjau model di Cults3D](https://cults3d.com/en/3d-model/gadget/the-most-equipped-esp32-surveilance-camera-3d-model). Berkas model komersial dan firmware tidak disertakan.

© 2026 hairift. **Proprietary — All rights reserved.** Pencetakan, modifikasi, distribusi dan penggunaan komersial memerlukan izin tertulis sesuai [LICENSE](LICENSE). Permohonan izin dapat diajukan melalui [GitHub Issues](https://github.com/hairift/CCTV-IoT-3D/issues).
