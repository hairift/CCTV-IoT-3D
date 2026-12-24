# CCTV surya • Prototipe mekanik 04

Desain mandiri berdasarkan referensi visual dan skema Max Imagination. Seluruh ukuran dalam mm. Belum dicetak atau diuji dengan perangkat keras. Pakai di tempat kering dan terlindung. Ventilasi dan bukaan optik tidak kedap hujan.

![Rakitan](Foto/Rakitan.png)

## Mulai dengan enam cetakan uji

Buka STL pada ukuran 100%, satuan mm. Pakai material dan setelan yang sama dengan cetakan akhir. Bila ada satu lubang yang meleset, sesuaikan bagian tersebut di salinan model Blender dan cetak ulang sampel. Mengubah skala seluruh casing akan menggeser lubang lain.

| File di Uji | Ukuran rancangan | Apa yang diperiksa |
|---|---|---|
| A_Front | Lensa Ø13, IR Ø20,8 pada jarak 27 ke kiri dan kanan, LED Ø5,3 | Cocokkan 15 dan 17 dengan lubang lensa dan mic. Coba bersama fascia 03. Pastikan lensa sejajar, tidak terhalang dan kabel fleksibel bebas. |
| B_Servo | Jendela 21,6 × 42, empat lubang Ø4 dengan jarak 10 × 49,5 | Coba kedua servo ukuran standar kelas MG996R. Periksa juga kabel, kuping, jarak sumbu keluaran 10 dari pusat bodi dan tinggi horn. Servo mikro memerlukan adaptor atau revisi. |
| C_Side | Ø13 PIR, Ø12,5 sakelar | Cek diameter ulir, mur serta dome. |
| D_Port | Rel 16, tebal dinding 3 | Coba 11–14 dengan kabel dan selongsong sebelum mencetak casing. |
| E_S3Rails | Alur 3,7, baki 3 | Pastikan bagian bawah 16 bisa digeser tanpa memaksa. |
| F_Speaker | Rongga 71,2 × 31 | Coba posisi speaker mendatar dan arah terminal. Cek tinggi nominal 20 serta jarak membran ke atap. |

**Baca [panduan S3 dan audio](S3-Audio.md) sebelum memasang papan.** PCB contoh 27 × 40, dudukan optik terpisah dan lubang pusat lensa tidak bergantung pada tinggi PCB. Jangan memaksa pita kamera yang pendek.

## Cetak

Cetak satu per file di STL. Acuan ukuran 01 adalah 94 × 160 × 77,5. Atap 02 sepanjang 177. Cetak 02 dengan sisi luar di alas cetak dan dua penahan menghadap atas. Periksa tepi miring dan bukaan kisi di slicer. Alas cetak 200 × 200 dan tinggi 200 cukup untuk ukuran nominal tiap bagian tanpa memperhitungkan brim. Mulai dengan PETG, nozzle 0,4, layer 0,2 dan 4 perimeter. Pertimbangkan 6 perimeter dan infill 40–50% untuk 05–10. Periksa pratinjau setiap lapisan terutama lubang melintang, saluran pengikat dan engsel. Orientasi STL awal menaruh bidang datar di Z=0. Gunakan support lokal bila dibutuhkan. Untuk lengan 08 dan 09 pertimbangkan orientasi menyamping dengan support agar lapisan memanjang sepanjang lengan. Periksa kekuatan terhadap beban nyata sebelum pemasangan di dinding.

## Urutan perakitan

1. **Mekanisme tanpa elektronik kamera.** Posisikan kedua servo di tengah gerak. Pasang servo pan dari atas ke 08 dan servo tilt dari sisi dalam ke 06. Gunakan total 8 baut M3 dengan ring dan mur sesuai ketebalan flensa. Arahkan poros pan ke depan dan badan servo ke belakang. Jarak bidang duduk telinga servo ke permukaan kontak horn diasumsikan 12. Ukur saat horn terpasang. Bila lebih pendek, gunakan shim di bawah telinga sesuai selisih. Bila lebih tinggi revisi posisi dudukan.
2. **Horn dan garpu.** Pakai dua horn cakram yang cocok dengan spline servo. Model mengasumsikan Ø25 dengan 4 ulir M3 pada lingkaran Ø20 dan akses tengah Ø9,2. Pasang horn pan di bawah 05 dan horn tilt di luar sisi kiri 01. Gunakan sekrup M3 dari dalam dengan panjang sesuai tebal plastik 6 dan 3 ditambah kedalaman ulir horn. Pastikan ujung tidak menyentuh rumah servo. Kunci sekrup pusat bawaan melalui lubang akses sebelum memasang baterai. Satukan 06 ke 05 memakai tiga M4 × 20 dan mur. Di sisi kanan pasang spacer 07 di antara garpu dan bodi dengan M4 × 20 serta mur pengunci tanpa menjepit gerakan. Sesuaikan ring tipis jika perlu.
3. **Optik.** Rekatkan 03 pada bidang luar 01 sambil mensejajarkan tiga lubang. Pasang dua modul IR dari dalam, LED status, kemudian pasang 15, mic 17 dan sensor. Sambungkan pita sebelum menurunkan baki 16 lewat atas. Tambahkan penahan sesuai modul, isolasi cahaya IR dari lensa dan sediakan pembuangan panas sesuai spesifikasi modul. Dua PIR menghadap ke samping. Dudukannya mengasumsikan papan 23 × 18 dan dome Ø12. Gunakan perekat atau spacer yang sesuai di tepi PCB. IR, PIR dan sakelar latching tidak memiliki pola sekrup PCB khusus.
4. **Belakang.** Pasang kipas 30 × 30 × 10 di dalam dengan empat baut M3 pada pola 24 × 24. Dilihat dari belakang, sakelar di kiri dan port kabel di kanan kipas. Pasang pengikat sebelum elektronik. Ikuti [panduan jalur kabel](Kabel.md) untuk menyusun blok 11–14, memasang selongsong dan menguji kelonggaran pada kedua sumbu. Sisakan akses ke mur sakelar.
5. **Daya.** Masukkan dua pengikat lebar maksimum 4,5 ke terowongan dasar sebelum menempatkan paket baterai berisolasi. Ruang di antara tiang sekitar 47 × 79 dengan tinggi 25,5 sampai bawah baki. Mockup berupa dua sel Ø18,6 × 66. Periksa ukuran paket lengkap beserta proteksi, dudukan, kabel dan pengikat. Gunakan 04 untuk papan daya 33 × 63 dengan alas isolasi dan dua pengikat melalui slot. Sekrup baki dan atap masing-masing 4 sekrup pembentuk ulir plastik Ø3 × 10, lubang awal Ø2,64. Modul latching kecil dapat ditempel di dasar depan, contoh 38 × 16. Pasang amplifier pada sayap 04 serta speaker pada baki 18 di belakang, di atas kipas. Lihat [pemasangan baki](S3-Audio.md#memasang-baki-belakang). Sambungkan kabel lepas speaker dan uji sebelum memasang atap.
6. **Dinding dan panel.** 08 dan 09 dipasang terpisah pada bidang yang sama. Pusat pelat 09 berada 193 di atas pusat pelat 08. Pola empat lubang Ø5,6 masing-masing 62 × 64 dan 52 × 48. Tentukan angkur sesuai material dinding dan beban. Satukan 10 ke 09 dengan M5 × 35, ring dan mur pengunci. Model ditampilkan pada 12°. Periksa engsel dapat menahan panel. Panel contoh 100 × 160, pola 88 × 144, empat lubang slot diagonal lebar 4 untuk M3. Periksa sisi belakang dan jalur kabel sebelum memasang. Jangan mengebor sel surya.
7. **Uji meja.** Putar secara perlahan dahulu dengan daya mati dan tanpa memaksa gear. Cek torsi, panas, kelonggaran, pantulan IR, aliran udara, bidang pandang, tarikan kabel, dan posisi saat boot. Mulai dengan rentang servo kecil. Jangan memasang di atas orang sebelum uji beban dan retensi.

![Interior dengan contoh ukuran elektronik](Foto/Interior.png)

## Firmware dan batas verifikasi

Repo [hairift/CCTV-IoT](https://github.com/hairift/CCTV-IoT/blob/e729718c77d2997501a1b45133b0a88dc93c141a/AI-CCTV-IoT.h#L74) memilih CAMERA_MODEL_ESP32_S3_CAM pada target S3 dan menonaktifkan INCLUDE_AUDIO serta INCLUDE_PERIPH. Untuk servo dan PIR aktifkan fitur itu, kompilasi ulang dan cocokkan konfigurasi pin, microSD, UART, dukungan dua sensor dan sumber daya dengan rangkaian nyata. Firmware tidak diubah. Jangan menganggap keluaran papan daya cukup untuk dua servo, IR dan kamera sekaligus. Ukur kebutuhan arus puncak dan cocokkan dengan spesifikasi perangkat. Acuan [DFR0559](https://wiki.dfrobot.com/dfr0559/) dan [video](https://www.youtube.com/watch?v=Ul0h5Maeoeg).

- Delapan belas STL utama dan enam sampel dibaca ulang dengan trimesh. Masing-masing satu volume tertutup. Seluruh komponen cetak utama juga diperiksa dalam Blender.
- Uji irisan geometri memakai pan −60, −30, 0, 10, 30, 60° dan tilt −15, 0, 8, 15, 20° terhadap netral. Tidak ditemukan benturan di 30 kombinasi tersebut. Nilai ini bukan batas operasi terjamin. Pengujian tidak mencakup semua pengikat, sambungan, kabel, variasi modul atau deformasi.
- Untuk mengecek akses servis, atap, speaker lalu bakinya diangkat secara terpisah 26 mm pada model digital, bertahap setiap 0,5 mm. Tidak terdeteksi benturan dengan bagian kepala yang tersisa. Pemeriksaan ini mengasumsikan sekrup serta kabel sudah dilepas dan ruang di atas kepala tersedia. Lepaskan atau miringkan panel surya jika menghalangi akses.
- Di Blender, koleksi STL berisi komponen cetak. Hardware berisi perkiraan bentuk komponen. Putar objek Fork pada Z dan Head pada X. Solar mengatur engsel pada X relatif terhadap 12°. Posisi awal netral. Lihat [pilihan tampilan](Kabel.md) dan gunakan CCTV-Edit.blend untuk memindah bagian tanpa keyframe.
