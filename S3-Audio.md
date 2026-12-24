# Posisi ESP32-S3 CAM dan audio

**Dilihat dari depan, lensa berada di tengah dua IR.** Papan S3 berdiri di belakang lensa. Mikrofon menghadap depan melalui lubang kecil di bawah IR kiri. Speaker berada di atas atap kamera, dengan kisi menghadap ke arah yang sama dengan lensa. Amplifier dipasang di sebelah kanan papan daya jika dilihat dari depan.

![Posisi modul kamera, S3 dan mikrofon](Kamera.png)

![Ukuran dan penampang](Posisi.svg)

## Kamera dan papan S3

1. Cetak [sampel A](Uji/A_Front.stl), [sampel E](Uji/E_S3Rails.stl), [dudukan 15](STL/15_LensSeat.stl) dan [baki 16](STL/16_S3Tray.stl) terlebih dahulu. A menguji muka, E menguji kaki baki. Keduanya merupakan sampel terpisah. Coba baki dengan pin dan konektor yang benar-benar akan dipakai.
2. Pusatkan dudukan 15 pada sisi dalam panel depan. Celah terbuka menghadap bawah. Arahkan lensa ke luar melewati lubang Ø13 pada 01 dan 03. Sumbu lensa berada 40 mm dari bidang terbawah bodi, 47 mm dari tepi kiri. Jarak ke setiap pusat IR adalah 27 mm. Gunakan perapat hitam tipis di sekeliling lensa dan pita perekat tipis yang dapat dilepas pada tepi kokoh. Dudukan ini tidak mengunci sendiri.
3. Letakkan kepala kamera pada bukaan selebar 14,6 mm. Model memakai sensor contoh 14 × 14 mm dan barrel Ø12,1 mm. Cek pusat sensor, tinggi barrel dan bidang pandang dengan casing terpasang sebelum merekatkan. Jangan tekan kaca atau pita fleksibel.
4. Pasang PCB pada sisi baki 16 yang menghadap lensa, dengan bantalan isolasi pada dua palang. Gunakan pengikat tipis pada pasangan celah 2,6 × 3,6 mm yang bebas komponen atau pengikat tepi yang cocok dengan modul. Dua posisi slot tersedia pada jarak 15,9 dan 23 mm dari sumbu tengah. Pastikan S3 dan soket tidak tertutup. Contoh memakai PCB **27 × 40 × 1,6 mm** dengan USB di bawah, bukan ukuran papan pengguna yang telah dikonfirmasi.
5. Pasang pita ke soket sesuai arah kontak dan mekanisme pengunci papan asli. Pita emas di Blender memperlihatkan arah dari bawah sensor menuju soket. Jarak bidang tengah PCB ke dinding depan bagian dalam sekitar 17,3 mm. Periksa panjang pita dan batas tekuk dari produsennya. Jika pendek, posisi soket berbeda atau kamera melekat langsung pada papan, ubah penyangga dahulu. Jangan menarik pita atau mencetak seluruh casing dengan skala berbeda.
6. Geser baki ke dua rel dari atas. Pastikan kakinya turun sampai dasar alur. Baki tebal 3 mm masuk alur 3,7 mm. Jika perlu, tahan tepi atas baki dengan bantalan lunak di bawah atap. Ruang nominalnya 4 mm. Untuk akses USB atau microSD yang tertutup, angkat baki setelah melepas kabel yang menegangkan pita. Tidak ada lubang USB eksternal.

## Mikrofon, penguat dan speaker

![Jalur audio dengan rumah speaker disembunyikan](Audio.png)

| Modul | Lokasi dan cara pasang |
| --- | --- |
| INMP441 bulat Ø14 | Pasang [17](STL/17_INMP441.stl) di dalam panel depan di balik port Ø4,3 mm. Ceruk Ø15,2 mm. Sejajarkan **lubang akustik PCB** dengan port menggunakan gasket berlubang, lalu pasang bantalan tepi dan perekat lepas. Celah kabel menghadap pusat bodi. Cocokkan jika port PCB tidak di tengah. |
| MAX98357A 18 × 19 | Letakkan di sayap kanan [04](STL/04_PowerDeck.stl) menggunakan alas isolasi sekitar 2,2 mm dan pita pengikat lewat kedua slot. Terminal speaker menghadap belakang. Jaga jarak dari sekrup sumbu tilt. |
| Speaker kotak 70 × 30 × 20 | Masukkan dari bawah [18](STL/18_SpeakerPod.stl) ke rongga 71 × 31 × 22 mm dalam urutan lebar, tinggi, kedalaman. Membran menghadap kisi. Terminal di kanan belakang bawah dalam model. Beri gasket di bingkai dan alas tipis untuk mencegah getar. Jangan menekan membran. Uji lebar dan kedalaman dengan [sampel F](Uji/F_Speaker.stl). |

Ukurannya mengikuti speaker MrGreat R2 dan Riri, mic bulat yang dikonfirmasi, serta contoh penguat MAX98357 dalam model Riri. Varian speaker bulat Ø50 MrGreat Revisi2027 memerlukan rumah berbeda.

**Sebelum menutup atap**, arahkan kabel speaker melalui celah 12 × 6 mm pada 02. Pasang rumah speaker ke atap dengan empat sekrup pembentuk ulir plastik Ø3 × 14 dari bawah. Pilih kepala rendah dan periksa kedalaman pilot Ø2,64 mm. Gunakan konektor lepas dua kutub yang muat di jalur atau pasang konektor setelah kabel melewati atap. Sambungkan ke keluaran speaker penguat, sisakan lengkungan servis di sisi kanan, dan jauhkan dari kipas. Saat servis, matikan dan isolasi sumber daya, angkat atap secukupnya lalu lepas konektor sambil menyangga atap.

## Membaca jalur di Blender

| Koleksi | Jalur mekanik | Panjang kurva contoh |
| --- | --- | ---: |
| K4 merah muda | INMP441 ke area S3 | 22,5 mm |
| K5 ungu | Area S3 ke penguat I²S | 67 mm |
| K6 kuning | Speaker ke konektor, lalu ke amplifier | 71,5 + 26,2 mm |

Angka ini tidak termasuk panjang terminasi atau cadangan servis. Tiap kurva mewakili satu bundel. Warna tidak menunjukkan polaritas. Gunakan frame 20 untuk melihat lensa dan pita, 30 untuk audio, 40 untuk melihat penempatan di dalam bodi, dan 110 untuk membongkar. Pada frame 40 kabel speaker ditampilkan terputus pada konektor. Gunakan CCTV-Edit.blend untuk menggeser bagian sendiri.

## Integrasi dengan firmware

Pada [header proyek](https://github.com/hairift/CCTV-IoT/blob/e729718c77d2997501a1b45133b0a88dc93c141a/AI-CCTV-IoT.h), target ESP32-S3 memilih CAMERA_MODEL_ESP32_S3_CAM. Pilih profil sesuai [pemetaan pin modul](https://github.com/hairift/CCTV-IoT/blob/e729718c77d2997501a1b45133b0a88dc93c141a/src/camera_pins.h). Skema ESP32-CAM lama dipakai sebagai referensi fungsi. Nomor GPIO-nya tidak otomatis berlaku pada S3.

Untuk integrasi, periksa INCLUDE_AUDIO dan INCLUDE_PERIPH yang masih false pada revisi firmware tersebut. [Implementasi audio](https://github.com/hairift/CCTV-IoT/blob/e729718c77d2997501a1b45133b0a88dc93c141a/src/audio.cpp) menyebut INMP441 dan MAX98357A. Cocokkan clock dan data I²S dengan pin yang tersedia setelah kamera, microSD, PIR, IR dan servo diperhitungkan. Data mic menuju S3 dan data penguat keluar dari S3. Pemetaan daya dan pin fisik tidak diberikan oleh model 3D ini.

Uji pratinjau kamera, rekaman, pemutaran suara dan gerak servo secara terpisah sebelum bersamaan. Dengarkan dengung kipas dan umpan balik speaker. Periksa daya puncak, panas serta kemampuan servo menahan beban tambahan. Kisi atas tidak kedap air.
