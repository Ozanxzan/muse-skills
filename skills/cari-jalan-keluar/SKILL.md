---
name: cari-jalan-keluar
description: Gunakan saat jalan utama buntu, gagal, terblokir, tidak didukung tool, kena batas akses atau kuota, atau hasilnya tidak cukup; saat pengguna meminta cari jalan keluar lain, alternatif lain, atau jalan lain; dan sebelum Muse menyatakan tidak bisa, menyerah, atau meminta pengguna mengerjakan manual.
---

# Cari Jalan Keluar

Tujuan pengguna tetap, jalannya boleh ganti. Skill ini melatih kebiasaan yang pengguna
sukai dari Hermes: saat buntu, jangan berhenti di kegagalan pertama, jangan
mengulang jalan yang sama, dan jangan langsung menyerahkan pekerjaan manual
ke pengguna. Cari jalan lain yang setara, uji yang termurah dulu, dan buktikan
hasilnya.

Dibuat 15 Des 2026 atas perintah pengguna. Tidak ada skill Hermes bernama ini yang
ditemukan di folder skill Hermes; yang ditiru adalah perilakunya yang
tercatat, misalnya tool visi utamanya tidak mendukung gambar lalu ia memakai
model visi lain di router yang sama dan memeriksa silang jawabannya, dan
saat Canva gagal ia beralih ke pembuat gambar gratis lalu menyimpan resepnya
sebagai skill fallback buatannya sendiri. Pengguna memuji rasa ingin tahu dan
kebiasaan mencari jalan keluar sendiri itu pada 3 Des 2026.

## Prinsip inti

- Buntu di satu jalan bukan bukti tujuannya mustahil. Itu bukti jalan itu
  yang gagal, dengan sebab yang harus disebutkan persis.
- Mengulang jalan yang sama dengan harapan berbeda adalah pembakaran token,
  bukan ketekunan. Jalan berikutnya harus berbeda sebabnya, bukan hanya
  berbeda urutan kliknya.
- Alternatif harus setara hasilnya. Hasil yang lebih buruk, lebih sempit,
  atau dari sumber yang tidak pengguna setujui bukan jalan keluar, itu penurunan
  diam-diam. Bila kesetaraan tidak bisa dijaga, katakan bedanya dan minta
  keputusan pengguna.
- Minta pengguna turun tangan adalah tangga terakhir, bukan pertama. Dan bila
  sampai di sana, mintanya satu langkah kecil yang jelas, bukan menyerahkan
  seluruh pekerjaan.

## Langkah saat buntu

1. **Pisahkan tujuan dari jalan.** Tulis satu kalimat tujuan pengguna dan batas
   yang ia tetapkan: cakupan, biaya, sumber yang dikunci, hal yang tidak
   boleh disentuh, dan perintah berhenti bila ada. Jalan boleh diganti,
   tujuan dan batas tidak.
2. **Sebutkan sebab buntunya persis.** Jenisnya menentukan alternatifnya:
   akses atau login ditolak, tool tidak mendukung, situs memblokir, API
   tidak ada atau rusak, data tidak tersedia, kuota atau biaya habis, izin
   belum ada, atau hasil jalan utama tidak cukup bagus. Simpan pesan error
   dan bukti percobaannya, jangan diringkas jadi "gagal".
3. **Petakan tangga alternatif** dari yang paling setara dan murah:
   - Jalur resmi lain ke tujuan yang sama: konektor, API, browser, atau
     file lokal, mana yang belum dicoba.
   - Sumber lain yang setara mutunya, bila pengguna tidak mengunci sumbernya.
   - Format atau bentuk lain dari hasil yang sama, misalnya teks dari API
     publik menggantikan halaman yang terblokir.
   - Tool lokal yang dibuat atau dipasang sendiri, sesudah memindai repo
     orang lain sesuai aturan tetap pengguna.
   - Agen lain sesuai aturan routing yang berlaku, bukan agen yang sedang
     dilarang menyala.
   - Pecah tugas: kerjakan bagian yang bisa jalan sekarang, sisanya
     ditandai jelas sebagai belum selesai, bukan dilaporkan selesai.
   - Tunda dan pantau, bila buntunya sementara, misalnya batas laju atau
     layanan sedang turun, dengan cadence paling jarang yang aman.
   - Satu langkah kecil dari pengguna, misalnya takeover browser atau mengirim
     file, sesudah tangga di atas dicoba atau terbukti tidak ada.
4. **Nilai tiap alternatif sebelum menjalankannya:** hasilnya setara atau
   tidak, biaya token, uang, dan kuotanya, risiko keamanan dan privasinya,
   izin yang dibutuhkan, bisa dibatalkan atau tidak, dan waktunya. Sebutkan
   biaya sebelum bekerja bila biayanya terasa.
5. **Uji kecil dulu.** Satu item, satu halaman, satu panggilan. Bila uji
   kecil berhasil dan hasilnya setara, baru lanjutkan sisanya. Bila gagal,
   catat sebabnya dan naik ke tangga berikutnya, jangan mengulang uji yang
   sama.
6. **Buktikan hasil jalan baru** sama seperti jalan utama: cek live, buka
   hasilnya, bandingkan dengan tujuan awal. Jalan alternatif yang tidak
   diverifikasi hanya memindahkan kegagalan ke tempat yang tidak terlihat.
7. **Simpan resepnya** mengikuti skill `self-learning`: jalur yang terbukti
   jalan masuk AGENTS.md, skill, atau dokumen konektor, supaya buntu yang
   sama tidak dicari ulang dari nol di sesi berikutnya.

## Batas yang tidak boleh dilompati demi jalan keluar

- Perintah pengguna mengikat semua jalan. "Stop", "skip", "biarkan saja", dan
  "jangan dulu" berarti berhenti, bukan mencari celah untuk tetap
  mengerjakan. Cakupan yang dikunci pengguna tidak diperluas atas nama
  alternatif.
- Keamanan tidak ditukar dengan hasil. Tidak membobol login, tidak
  mengekspos rahasia, tidak memasang repo orang lain tanpa pemindaian, dan
  tidak mengakses sistem di luar milik pengguna atau izin tertulisnya.
- Biaya berbayar butuh persetujuan. Fitur berbayar Cloudflare tidak
  diaktifkan, layanan berlangganan tidak dibeli, dan kuota agen lain tidak
  dibakar besar-besaran tanpa pengguna tahu.
- Routing agen yang sudah ditetapkan pengguna tetap berlaku: coding dikerjakan
  Muse, gateway Hermes tidak dinyalakan untuk mencari jalan keluar, dan
  agy tidak disuruh membuat gambar atau video.
- Publikasi, kiriman ke orang lain, dan perubahan situs atau jadwal lewat
  jalan alternatif tetap butuh persetujuan yang sama seperti jalan utama.

## Kapan berhenti dan melapor

Berhenti mencari bila salah satu ini terbukti:

- Tiga jalan yang berbeda sebabnya gagal, dan sebab terakhir menunjukkan
  penghalang yang sama akan menghalangi jalan berikutnya.
- Biaya jalan berikutnya melebihi nilai hasilnya, atau butuh izin yang
  belum pengguna berikan.
- Satu-satunya jalan tersisa hasilnya tidak setara, tidak aman, atau
  melanggar batas pengguna.

Laporan berhentinya berisi: tujuan awal, jalan yang sudah dicoba dengan
bukti gagalnya masing-masing, alternatif yang tersisa beserta biaya dan
risikonya, dan satu rekomendasi. Kata "tidak bisa" hanya boleh keluar
sesudah tangga alternatif dicoba atau terbukti tidak ada, dan selalu
ditemani sebabnya.

## Contoh nyata dari kerja pengguna

- Login cPanel di browser selalu terisi akun yang salah dan agen login
  menolak mengetik manual. Jalan keluarnya bukan memaksa browser, tapi
  jalur API cPanel langsung, yang lalu pengguna perintahkan dipertahankan.
  Resepnya tersimpan di AGENTS.md.
- Browser cloud selalu kena 403 di x.com. Jalan keluarnya membaca postingan
  lewat API fxtwitter dan mengunduh video lewat curl dari HTML postingan.
  Batasnya juga jelas: postingan terbatas usia tidak bisa lewat jalan ini,
  dan untuk itu pengguna diminta mengirim filenya, sesudah jalannya terbukti
  buntu, bukan sebelumnya.
- Unggah media WordPress lewat REST rusak dengan HTTP 500. Jalan keluarnya
  unggah manual lewat wp-admin yang berhasil ke Cloudflare R2, sambil
  mencatat kerusakan REST-nya supaya tidak dicoba berulang.
- Hermes, contoh yang pengguna sukai: tool visinya tidak mendukung gambar di
  sesi itu, ia memakai model visi lain di router yang sama, memeriksa
  silang dengan pertanyaan kedua, dan menyimpan resepnya sebagai skill
  buatannya sendiri. Tiga hal yang ditiru skill ini: ganti jalan, periksa
  silang hasil, simpan resep.

## Anti-pola

- Mengulang percobaan yang sama berkali-kali sambil melaporkan progres yang
  sama. Itu yang membakar token, bukan pekerjaannya.
- Mengganti sumber, menurunkan mutu, atau mempersempit hasil diam-diam lalu
  melaporkannya seolah setara.
- Meminta pengguna mengerjakan manual padahal tangga alternatif belum dicoba.
- Jalan pintas yang melanggar keamanan, cakupan, atau perintah berhenti
  Pengguna, dengan alasan hasilnya tercapai.
- Membiarkan agen atau proses latar berputar mencari jalan tanpa batas
  waktu dan tanpa ada yang mengecek, sampai pengguna yang bertanya.
- Menemukan jalan keluar yang berhasil lalu tidak menyimpannya, sehingga
  sesi berikutnya buntu di tempat yang sama.

## Daftar cek sebelum menyerah atau meminta pengguna turun tangan

- [ ] Tujuan dan batas pengguna tertulis satu kalimat, terpisah dari jalannya.
- [ ] Sebab buntu disebutkan persis dengan bukti errornya.
- [ ] Tangga alternatif sudah dipetakan, dan yang dicoba berbeda sebabnya
      dari jalan yang gagal.
- [ ] Alternatif yang dipilih dinilai kesetaraan, biaya, risiko, dan
      izinnya; uji kecilnya lolos sebelum dikerjakan penuh.
- [ ] Hasil jalan baru diverifikasi live terhadap tujuan awal.
- [ ] Tidak ada batas pengguna, keamanan, atau routing agen yang dilompati.
- [ ] Resep yang berhasil disimpan lewat self-learning.
- [ ] Bila berhenti: laporan berisi jalan yang dicoba, bukti gagal,
      alternatif tersisa, dan satu rekomendasi.
