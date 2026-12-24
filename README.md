# CCTV-IoT-3D

Prototipe mekanik kamera surya untuk [CCTV-IoT](https://github.com/hairift/CCTV-IoT) berbasis ESP32-S3 CAM dengan mikrofon INMP441, penguat MAX98357A dan speaker 70 × 30 × 20 mm. Dua servo mengatur arah kamera. Panel surya dipasang pada lengan dinding terpisah agar bobotnya tidak ikut diputar servo.

![Rakitan kamera, garpu pan–tilt dan panel surya pada dua lengan dinding](docs/Foto/Rakitan.png)

[Unduh Blender dan STL (ZIP)](https://github.com/hairift/CCTV-IoT-3D/raw/refs/heads/main/CCTV-3D.zip) · [Model Blender](CCTV.blend) · [Galeri foto](docs/Foto/) · [Panduan perakitan](docs/Panduan.md) · [Lisensi proprietary](LICENSE)

> **Status prototipe** — Model sudah diperiksa secara digital. Kecocokan komponen, beban servo dan kekuatan cetakan belum diuji secara fisik. Casing berventilasi dan tidak kedap hujan.

## Revisi 04 · Atap rata

Speaker berada di atas kipas, di bagian belakang bodi. Suara keluar melalui kisi yang rata dengan atap. Kabel speaker tetap di bodi saat atap diangkat. Mikrofon INMP441 menghadap depan lewat lubang kecil di bawah IR kiri.

![Posisi speaker di dalam casing](docs/Foto/Interior.png)

Jika revisi 03 sudah dicetak, ganti **01, 02, 14 dan 18**. Bodi bertambah tinggi 17,5 mm. Gunakan baki speaker internal 18_SpeakerTray. Simpan komponen lainnya.

## Letak kamera dan audio

Lensa masuk ke lubang tengah di antara dua IR. Sensor duduk di 15 dan pita fleksibel menuju PCB pada baki lepas 16. Ukuran contoh PCB 27 × 40 mm. Periksa varian S3 dan pita sebelum mencetak bodi.

![Penempatan lensa dan papan ESP32-S3](docs/Foto/Kamera.png)

Lihat [gambar ukuran](docs/Foto/Posisi.svg) dan [panduan S3 dan audio](docs/S3-Audio.md) untuk urutan memasang lensa, mikrofon di bawah IR kiri, amplifier pada baki daya dan speaker di belakang.

## Jalur kabel dan bongkar pasang

![Posisi tiga kabel pada sisi belakang](docs/Foto/Kabel.png)

Dari atas ke bawah, blok masuk menampung **panel surya hijau**, **tilt jingga**, lalu **pan biru**. Empat keping blok dapat diangkat setelah atap dibuka. Kabel dengan konektor terpasang bisa dikeluarkan dari atas. [Lihat jalur, panjang awal dan urutan servis](docs/Kabel.md).

- **[CCTV.blend](CCTV.blend)** — Isi nomor frame di Timeline. Pilih 1 untuk rakitan, 20 untuk kamera S3, 30 untuk audio, 40 untuk interior, 70 untuk kabel, 90 untuk port, 110 untuk bongkar dan 150 untuk merakit kembali.
- **[CCTV-Edit.blend](CCTV-Edit.blend)** — Versi tanpa keyframe. Pilih komponen dan tekan G untuk menggeser, R untuk memutar atau H untuk menyembunyikan.

![Bongkar komponen kepala kamera](docs/Foto/Bongkar.png)

## Sebelum mencetak

Untuk perakitan yang sudah mendapat izin, mulai dari [enam sampel uji](STL/Uji/) pada skala 100% dalam milimeter. Gunakan setelan yang sama dengan cetakan akhir.

| Sampel | Yang perlu dicocokkan |
| --- | --- |
| [A · Depan](STL/Uji/A_Front.stl) | Dudukan mic, lensa Ø13 mm, dua modul IR Ø20,8 mm dan LED Ø5,3 mm |
| [B · Servo](STL/Uji/B_Servo.stl) | Servo kelas MG996R, bukaan 21,6 × 42 mm dan pola baut 10 × 49,5 mm |
| [C · Samping](STL/Uji/C_Side.stl) | PIR Ø13 mm dan sakelar Ø12,5 mm |
| [D · Port](STL/Uji/D_Port.stl) | Coba keping 11–14 pada rel 16 mm dengan selongsong dan kabel asli |
| [E · Rel S3](STL/Uji/E_S3Rails.stl) | Baki 16 pada dua alur 3,7 mm |
| [F · Speaker](STL/Uji/F_Speaker.stl) | Uji dasar baki dan posisi terminal speaker 70 × 30 × 20 mm |

Periksa juga ukuran kipas 30 × 30 × 10 mm, paket dua sel 18650 dan panel surya 100 × 160 mm. Semua ukuran tersebut merupakan asumsi desain. Jika satu bukaan meleset, revisi bukaan itu agar jarak antarbaut tetap sesuai.

## Isi proyek

| Berkas | Fungsi |
| --- | --- |
| [STL 01–04](STL/) | Bodi 94 × 160 × 77,5 mm, atap, pelat muka dan baki daya |
| [STL 05–08](STL/) | Garpu, dudukan servo tilt, bushing dan lengan kamera |
| [STL 09–10](STL/) | Lengan dan baki panel surya berengsel |
| [STL 11–14](STL/) | Blok masuk tiga jalur yang bisa dilepas |
| [STL 15–18](STL/) | Dudukan sensor, baki S3, dudukan INMP441 dan baki speaker |
| [CCTV.blend](CCTV.blend) | Rakitan dengan komponen cetak dan contoh ukuran perangkat keras dalam koleksi terpisah |

## Pemeriksaan digital

Ke-24 STL terbaca sebagai volume tertutup. Pada 30 kombinasi sudut yang diuji, tidak ditemukan benturan antara kepala kamera, garpu dan dudukan tetap. Sampel garis tengah sepuluh kurva pada posisi netral diperiksa terhadap permukaan komponen dan bundel lain. Simulasi sudut belum mencakup gerak kabel, semua pengikat atau deformasi akibat beban. Lihat [panduan](docs/Panduan.md) untuk sudut uji, urutan perakitan dan konfigurasi firmware.

## Referensi dan hak penggunaan

Desain mekanik ini dibuat dengan acuan [video Max Imagination](https://www.youtube.com/watch?v=Ul0h5Maeoeg) dan [pratinjau model di Cults3D](https://cults3d.com/en/3d-model/gadget/the-most-equipped-esp32-surveilance-camera-3d-model). Berkas model komersial dan firmware tidak disertakan.

© 2026 Muhammad Arif Triyana. **Seluruh hak dilindungi.** Pencetakan, modifikasi, distribusi dan penggunaan komersial memerlukan izin tertulis sesuai [LICENSE](LICENSE). Lihat [NOTICE](NOTICE) untuk atribusi dan [kontak pemegang hak](https://github.com/hairift) untuk permohonan izin.
