# Jalur kabel dan akses servis

![Jalur belakang](Foto/Kabel.png)

Lihat kamera dari belakang, dengan kipas menghadap Anda. Tiga kabel masuk lewat blok hitam **di kanan kipas**. Tiap warna menandai satu bundel. Warna ini tidak menunjukkan polaritas atau nomor pin.

| Posisi | Jalur | Titik ikat sebelum lengkungan bebas | Tujuan di dalam |
| --- | --- | --- | --- |
| Atas · hijau | K3 · PV | Dua pada lengan panel 09 | J PV → masukan panel pada pengelola daya |
| Tengah · jingga | K2 · TILT | Dua pada tiang servo samping 06 | J TILT → jalur kontrol menuju ESP32 |
| Bawah · biru | K1 · PAN | Satu pada lengan dinding 08 | J PAN → jalur kontrol menuju ESP32 |

Jalur K4–K6 untuk mic, amplifier dan speaker dijelaskan di [panduan S3 dan audio](S3-Audio.md).

![Jalur kabel tanpa casing](Foto/Jalur.png)

## Menelusuri kabel

1. **Pan.** Dari muka motor di bawah garpu, belokkan kabel ke luar mengitari badan motor. Ikuti sisi luar 08 sampai dudukan ikat. Sisakan lengkungan bebas di belakang sebelum masuk ke alur bawah. Jangan lewatkan kabel di antara horn dan dasar garpu.
2. **Tilt.** Turunkan kabel dari ujung motor samping, lalu lewatkan di bawah badan motor mengikuti dua titik ikat pada 06. Putar lengkungannya ke belakang menuju alur tengah. Biarkan bagian setelah ikatan kedua bergerak bersama kepala kamera.
3. **Panel surya.** Turunkan kabel dari sisi bawah panel melalui jendela baki 10 di sisi yang sama dengan port. Buat lengkungan kecil di samping engsel, di luar baut M5. Ikat pada dua titik di 09. Dari titik dekat dinding, arahkan ke bawah dengan lengkungan bebas menuju alur atas. Periksa lokasi kotak sambungan panel fisik sebelum memasang.
4. **Dalam casing.** Pasang pengikat di tiga celah pada tiang bagian dalam. Sambungkan pasangan konektor yang sesuai. Arahkan jalur kontrol servo menyusuri sisi baki menuju bagian depan. Arahkan jalur PV ke papan daya di atas baki. Jauhkan dari baling-baling kipas, rel papan dan ujung sekrup.

Gunakan delapan pengikat lepas-pasang sesuai ukuran celah 5 × 2,2 mm, misalnya pita selebar 3,5 mm dengan kepala di luar celah. Masukkan pita sebelum memasang elektronik. Jangan menjepit isolasi kabel. Pastikan bagian fleksibel bisa bergerak tanpa bergesekan dengan tepi cetakan.

## Blok masuk yang bisa dibuka

![Tampilan port, selongsong dan konektor](Foto/Port.png)

Cetak [D_Port](../STL/Uji/D_Port.stl) dan komponen 11–14 terlebih dahulu. Coba susun pada sampel dengan kabel asli. Lebar bukaan 16 mm, lebar leher blok 15,4 mm dan diameter saluran 6,4 mm. Model mengasumsikan selongsong lunak belah dengan diameter luar 6 mm dan dalam 4,5 mm. Kabel servo pipih atau konektor berbeda mungkin memerlukan perubahan ukuran.

**Urutan dari bawah ke atas**

1. Geser 11_Base ke dasar celah dengan bibir mengapit dinding.
2. Letakkan kabel pan berselongsong di takikan, lalu geser 12_Pan.
3. Letakkan kabel tilt, lalu geser 13_Tilt.
4. Letakkan kabel PV, pasang 14_Cap, lalu tutup atap. Atap menahan tumpukan.

Kabel bisa dimasukkan dari atas tanpa memasukkan konektor melalui lubang kecil. Saat servis, isolasi semua sumber daya termasuk baterai dan panel, angkat atap, cabut konektor speaker dan lepaskan baki 18. Lepaskan konektor dan pengikat dalam, lalu keluarkan susunan dari atas. Untuk mengambil kabel bawah, angkat kedua kabel di atasnya dahulu. Lepas sambungan ke baki sebelum mengangkatnya. Baterai ada di bawah baki. Blok ini tidak kedap air.

![Interior](Foto/Interior.png)

## Panjang awal dan uji gerak

| Bundel | Sumber sampai konektor di dalam | Konektor ke area papan |
| --- | ---: | ---: |
| K1 · PAN | 331 mm | 135 mm |
| K2 · TILT | 249 mm | 139 mm |
| K3 · PV | 336 mm | 46 mm |

Angka merupakan panjang garis tengah kurva saat netral. **Jangan langsung memotong kabel sesuai tabel.** Coba dengan tali atau kabel lebih panjang dan periksa posisi ekstrem, panjang terminasi, radius tekuk menurut spesifikasi kabel serta ruang membuka casing. Uji tiap sumbu perlahan lalu kombinasi keduanya. Bila kabel menegang, menyentuh kipas atau tersangkut, ubah kelonggaran dan batasi gerak sebelum melanjutkan.

Tabel ini mencakup tiga bundel dari luar casing. Jalur servo di dalam menunjukkan arah sinyal. Cabang suplai daya servo, pin, polaritas, sambungan baterai, PIR, kipas dan IR tidak dimodelkan. Titik akhir di papan adalah perkiraan lokasi, bukan petunjuk menyambung daya servo ke GPIO. Periksa skema elektronik dan spesifikasi perangkat masing-masing.

## Membongkar di Blender

| Frame CCTV.blend | Tampilan |
| ---: | --- |
| 1 atau 150 | Rakitan lengkap |
| 20 | Lensa, IR, FPC, S3 dan mic |
| 30 | Audio dan konektor |
| 40 | Casing terbuka, kabel luar dipotong secara visual |
| 70 | Jalur lengkap dengan casing disembunyikan |
| 90 | Blok masuk, pengikat dan tiga konektor |
| 110 | Komponen kepala dipisahkan untuk inspeksi |

Ketik nomor frame di Timeline. Gunakan Home untuk membingkai objek, atau pilih objek lalu tekan titik pada numpad. Buka koleksi K1 hingga K6 di Outliner untuk menyembunyikan masing-masing bundel dengan ikon mata. Pilih kabel dan tekan Tab untuk mengubah titik kurva. Kontrol Fork pada Z, Head pada X dan Solar pada X menggerakkan sebagian titik kabel. Kurva bisa memanjang secara visual dan belum menyimulasikan sifat kabel asli.

![Susunan komponen](Foto/Bongkar.png)

Gunakan **CCTV-Edit.blend** untuk membongkar sendiri. Pilih bagian lalu tekan G dan salah satu sumbu X, Y, Z. Tekan R untuk memutar, H untuk menyembunyikan dan Alt+H untuk menampilkan kembali. Simpan salinan sebelum bereksperimen. Kabel mengikuti kontrol grup, sehingga titik ujung perlu disesuaikan jika motor atau papan digeser sendiri.
