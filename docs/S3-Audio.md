# Posisi ESP32-S3 CAM dan audio

**Dilihat dari depan, lensa berada di tengah dua IR.** Papan S3 berdiri di belakang lensa. Mikrofon menghadap depan melalui lubang kecil di bawah IR kiri. Speaker berada di dalam bodi, tepat di bawah kisi atap bagian belakang. Amplifier dipasang di sebelah kanan papan daya jika dilihat dari depan.

![Posisi modul kamera, S3 dan mikrofon](Foto/Kamera.png)

![Ukuran dan penampang](Foto/Posisi.svg)

## Kamera dan papan S3

1. Cetak [sampel A](../STL/Uji/A_Front.stl), [sampel E](../STL/Uji/E_S3Rails.stl), [dudukan 15](../STL/15_LensSeat.stl) dan [baki 16](../STL/16_S3Tray.stl) terlebih dahulu. A menguji muka, E menguji kaki baki. Keduanya merupakan sampel terpisah. Coba baki dengan pin dan konektor yang benar-benar akan dipakai.
2. Pusatkan dudukan 15 pada sisi dalam panel depan. Celah terbuka menghadap bawah. Arahkan lensa ke luar melewati lubang Ø13 pada 01 dan 03. Sumbu lensa berada 40 mm dari bidang terbawah bodi, 47 mm dari tepi kiri. Jarak ke setiap pusat IR adalah 27 mm. Gunakan perapat hitam tipis di sekeliling lensa dan pita perekat tipis yang dapat dilepas pada tepi kokoh. Dudukan ini tidak mengunci sendiri.
3. Letakkan kepala kamera pada bukaan selebar 14,6 mm. Model memakai sensor contoh 14 × 14 mm dan barrel Ø12,1 mm. Cek pusat sensor, tinggi barrel dan bidang pandang dengan casing terpasang sebelum merekatkan. Jangan tekan kaca atau pita fleksibel.
4. Pasang PCB pada sisi baki 16 yang menghadap lensa, dengan bantalan isolasi pada dua palang. Gunakan pengikat tipis pada pasangan celah 2,6 × 3,6 mm yang bebas komponen atau pengikat tepi yang cocok dengan modul. Dua posisi slot tersedia pada jarak 15,9 dan 23 mm dari sumbu tengah. Pastikan S3 dan soket tidak tertutup. Contoh memakai PCB **27 × 40 × 1,6 mm** dengan USB di bawah, bukan ukuran papan pengguna yang telah dikonfirmasi.
5. Pasang pita ke soket sesuai arah kontak dan mekanisme pengunci papan asli. Pita emas di Blender memperlihatkan arah dari bawah sensor menuju soket. Jarak bidang tengah PCB ke dinding depan bagian dalam sekitar 17,3 mm. Periksa panjang pita dan batas tekuk dari produsennya. Jika pendek, posisi soket berbeda atau kamera melekat langsung pada papan, ubah penyangga dahulu. Jangan menarik pita atau mencetak seluruh casing dengan skala berbeda.
6. Geser baki ke dua rel dari atas. Pastikan kakinya turun sampai dasar alur. Baki tebal 3 mm masuk alur 3,7 mm. Jika perlu, tahan tepi atas baki dengan bantalan lunak di bawah atap. Dua penahan di bawah atap menyisakan celah nominal 1 mm ke tepi baki. Untuk akses USB atau microSD yang tertutup, angkat baki setelah melepas kabel yang menegangkan pita. Tidak ada lubang USB eksternal.

## Mikrofon, penguat dan speaker

![Jalur audio dengan baki speaker disembunyikan](Foto/Audio.png)

| Modul | Lokasi dan cara pasang |
| --- | --- |
| INMP441 bulat Ø14 | Pasang [17](../STL/17_INMP441.stl) di dalam panel depan di balik port Ø4,3 mm. Ceruk Ø15,2 mm. Sejajarkan **lubang akustik PCB** dengan port menggunakan gasket berlubang, lalu pasang bantalan tepi dan perekat lepas. Celah kabel menghadap pusat bodi. Cocokkan jika port PCB tidak di tengah. |
| MAX98357A 18 × 19 | Letakkan di sayap kanan [04](../STL/04_PowerDeck.stl) menggunakan alas isolasi sekitar 2,2 mm dan pita pengikat lewat kedua slot. Terminal speaker menghadap belakang. Jaga jarak dari sekrup sumbu tilt. |
| Speaker kotak 70 × 30 × 20 | Letakkan mendatar pada [baki 18](../STL/18_SpeakerTray.stl). Rongga nominal 71,2 × 31 mm. Arahkan membran ke atas, terminal ke lubang di kanan depan baki. Uji dengan [sampel F](../STL/Uji/F_Speaker.stl). |

Ukurannya mengikuti speaker MrGreat R2 dan Riri, mic bulat yang dikonfirmasi, serta contoh penguat MAX98357 dalam model Riri. Varian speaker bulat Ø50 MrGreat Revisi2027 memerlukan baki berbeda.

### Memasang baki belakang

1. Pasang kipas, kabel PV dan pengikatnya terlebih dahulu. Takikan di belakang baki memberi ruang untuk pengikat atas. Pasang baki sesudah sekrup papan daya dikencangkan.
2. Dudukkan baki di dua ambalan samping. Gunakan dua sekrup pembentuk ulir plastik Ø2,5 × 10 mm, kepala maksimum Ø5 mm. Lubang bebas Ø3 dan pilot Ø2,12 mm. Cek toleransi cetakan dan jangan kencangkan berlebihan.
3. Lewatkan kabel speaker melalui bukaan 13 × 8 mm sebelum meletakkan speaker. Arahkan kabel ke konektor lepas di sisi kanan, lalu ke penguat. Periksa agar terminal tidak tertumpu pada cetakan. Sisakan kelonggaran servis dan hindari kipas.
4. Beri lapisan tipis pada bingkai kaku untuk meredam getaran. Jarak dari alas baki ke bawah atap 21,3 mm, termasuk ruang gerak membran dan toleransi. Cek tinggi aktual speaker termasuk bibirnya. Tekanan atap tidak boleh mengenai membran. Pastikan kisi sejajar sebelum mengencangkan sekrup.
5. Untuk servis, isolasi seluruh sumber daya. Angkat atap tanpa menarik kabel. Lepaskan konektor speaker sebelum mengangkat speaker dan membuka kedua sekrup baki. Baki menutupi sebagian akses ke kipas dan baut papan daya.

## Membaca jalur di Blender

| Koleksi | Jalur mekanik | Panjang kurva contoh |
| --- | --- | ---: |
| K4 merah muda | INMP441 ke area S3 | 22,5 mm |
| K5 ungu | Area S3 ke penguat I²S | 67 mm |
| K6 kuning | Speaker ke konektor, lalu ke amplifier | 29,6 + 12,5 mm |

Angka ini tidak termasuk panjang terminasi atau cadangan servis. Tiap kurva mewakili satu bundel. Warna tidak menunjukkan polaritas. Gunakan frame 20 untuk melihat lensa dan pita, 30 untuk audio, 40 untuk melihat penempatan di dalam bodi, dan 110 untuk membongkar. Pada frame 40 speaker tetap di bodi dan kabelnya tersambung. Gunakan CCTV-Edit.blend untuk menggeser bagian sendiri.

## Integrasi dengan firmware

Pada [header proyek](https://github.com/hairift/CCTV-IoT/blob/e729718c77d2997501a1b45133b0a88dc93c141a/AI-CCTV-IoT.h), target ESP32-S3 memilih CAMERA_MODEL_ESP32_S3_CAM. Pilih profil sesuai [pemetaan pin modul](https://github.com/hairift/CCTV-IoT/blob/e729718c77d2997501a1b45133b0a88dc93c141a/src/camera_pins.h). Skema ESP32-CAM lama dipakai sebagai referensi fungsi. Nomor GPIO-nya tidak otomatis berlaku pada S3.

Untuk integrasi, periksa INCLUDE_AUDIO dan INCLUDE_PERIPH yang masih false pada revisi firmware tersebut. [Implementasi audio](https://github.com/hairift/CCTV-IoT/blob/e729718c77d2997501a1b45133b0a88dc93c141a/src/audio.cpp) menyebut INMP441 dan MAX98357A. Cocokkan clock dan data I²S dengan pin yang tersedia setelah kamera, microSD, PIR, IR dan servo diperhitungkan. Data mic menuju S3 dan data penguat keluar dari S3. Pemetaan daya dan pin fisik tidak diberikan oleh model 3D ini.

Uji pratinjau kamera, rekaman, pemutaran suara dan gerak servo secara terpisah sebelum bersamaan. Dengarkan dengung kipas dan umpan balik speaker. Periksa daya puncak, panas serta kemampuan servo menahan beban tambahan. Kisi atas tidak kedap air.
