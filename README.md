# CCTV-IoT-3D

Prototipe mekanik kamera surya untuk [CCTV-IoT](https://github.com/hairift/CCTV-IoT) berbasis ESP32-CAM AI Thinker. Dua servo mengatur arah kamera. Panel surya dipasang pada lengan dinding terpisah agar bobotnya tidak ikut diputar servo.

![Rakitan kamera, garpu pan–tilt dan panel surya pada dua lengan dinding](Rakitan.png)

[Unduh paket ZIP](https://github.com/hairift/CCTV-IoT-3D/raw/refs/heads/main/CCTV-3D.zip) · [Model Blender](CCTV.blend) · [Panduan perakitan](Panduan.md) · [Lisensi proprietary](LICENSE)

> **Status prototipe** — Model sudah diperiksa secara digital. Kecocokan komponen, beban servo dan kekuatan cetakan belum diuji secara fisik. Casing berventilasi dan tidak kedap hujan.

## Sebelum mencetak

Untuk perakitan yang sudah mendapat izin, mulai dari [tiga sampel uji](Uji/) pada skala 100% dalam milimeter. Gunakan setelan yang sama dengan cetakan akhir.

| Sampel | Yang perlu dicocokkan |
| --- | --- |
| [A · Depan](Uji/A_Front.stl) | Rel PCB, lensa Ø13 mm, dua modul IR Ø20,8 mm dan LED Ø5,3 mm |
| [B · Servo](Uji/B_Servo.stl) | Servo kelas MG996R, bukaan 21,6 × 42 mm dan pola baut 10 × 49,5 mm |
| [C · Samping](Uji/C_Side.stl) | PIR Ø13 mm, sakelar Ø12,5 mm dan jalur kabel Ø10 mm |

Periksa juga ukuran kipas 30 × 30 × 10 mm, paket dua sel 18650 dan panel surya 100 × 160 mm. Semua ukuran tersebut merupakan asumsi desain. Jika satu bukaan meleset, revisi bukaan itu agar jarak antarbaut tetap sesuai.

## Isi proyek

| Berkas | Fungsi |
| --- | --- |
| [STL 01–04](STL/) | Bodi 94 × 160 × 60 mm, atap, pelat muka dan baki daya |
| [STL 05–08](STL/) | Garpu, dudukan servo tilt, bushing dan lengan kamera |
| [STL 09–10](STL/) | Lengan dan baki panel surya berengsel |
| [CCTV.blend](CCTV.blend) | Rakitan dengan komponen cetak dan contoh ukuran perangkat keras dalam koleksi terpisah |
| [model.py](model.py) dan [studio.py](studio.py) | Pembuatan geometri, ekspor STL, penyusunan rakitan dan render |
| [QA.json](QA.json) dan [check.txt](check.txt) | Hasil pemeriksaan mesh Blender dan catatan pengujian geometri |

![Ruang elektronik dengan atap dilepas](Interior.png)

## Pemeriksaan digital

Ke-13 STL terbaca sebagai volume tertutup. Pada 30 kombinasi sudut yang diuji, tidak ditemukan benturan antara kepala kamera, garpu dan dudukan tetap. Simulasi belum mencakup gerak kabel, semua pengikat atau deformasi akibat beban. Lihat [panduan](Panduan.md) untuk sudut uji, urutan perakitan dan konfigurasi firmware.

## Membuat ulang model

Gunakan Python 3.11 dan Blender 5.3.1. Jalankan dari akar proyek di salinan kerja terpisah karena skrip menulis ulang STL, file Blender dan render. Pastikan perintah blender tersedia di PATH.

```sh
python -m pip install -r requirements.txt
python model.py
blender -b --python-exit-code 1 -P studio.py
```

Skrip pertama menghasilkan scene.json yang dibaca skrip kedua. Setelah mengubah geometri, ulangi pemeriksaan sebelum mencetak. Hasil QA yang disertakan hanya berlaku untuk versi yang diunggah.

## Referensi dan hak penggunaan

Desain mekanik ini dibuat dengan acuan [video Max Imagination](https://www.youtube.com/watch?v=Ul0h5Maeoeg) dan [pratinjau model di Cults3D](https://cults3d.com/en/3d-model/gadget/the-most-equipped-esp32-surveilance-camera-3d-model). Berkas model komersial dan firmware tidak disertakan.

© 2026 hairift. **Proprietary — All rights reserved.** Pencetakan, modifikasi, distribusi dan penggunaan komersial memerlukan izin tertulis sesuai [LICENSE](LICENSE). Permohonan izin dapat diajukan melalui [GitHub Issues](https://github.com/hairift/CCTV-IoT-3D/issues).
