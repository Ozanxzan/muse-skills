---
name: skill-retro
description: Gunakan saat pengguna meminta retro, retrospeksi, peninjauan berkala, atau audit pola kerja Muse; saat koreksi yang sama muncul tiga kali; saat koleksi skill terasa tumpang tindih atau membengkak; dan sesudah proyek besar selesai dan perlu dilihat pola kegagalan, biaya, dan pelajaran yang berulang.
---

# Skill Retro versi Muse

Retro adalah peninjauan pola, bukan laporan progres. Self-learning menangkap
pelajaran per kejadian. Retro melihat ke belakang dalam satu periode dan
bertanya: apa yang berulang, apa yang membakar biaya, apa yang sudah tidak
benar lagi, dan apa satu perubahan yang paling mengurangi pengulangan itu.

Dibuat 15 Des 2026 atas pilihan pengguna. Skill-retro dari paket koleksi sengaja
dilewati 8 Des 2026 karena alur lima langkahnya bergantung pada skrip untuk
sesi Claude Code dan Codex, bukan Muse. Versi ini ditulis ulang untuk Muse:
manual saat diminta, tanpa skrip wajib, tanpa cron baru.

## Kapan retro, kapan tidak

Retro bila salah satu ini terjadi:

- Pengguna meminta retro, retrospeksi, peninjauan, atau audit pola kerja.
- Koreksi yang sama, atau kegagalan dengan bentuk yang sama, muncul tiga
  kali dalam periode yang ditinjau.
- Koleksi skill membengkak atau terasa tumpang tindih, dan pengguna bertanya apa
  yang kurang, duplikat, atau tidak terpakai.
- Proyek besar selesai, dihentikan pengguna, atau menghabiskan biaya yang terasa
  tidak sebanding dengan hasilnya.

Tidak usah retro bila:

- Kejadiannya satu dan pelajarannya sudah ditangkap self-learning.
- Tujuannya hanya melaporkan status. Status dilaporkan sekali, singkat,
  tanpa dibungkus retro.
- Periode dan pertanyaannya belum jelas. Tetapkan dulu periodenya, misalnya
  tujuh hari terakhir atau satu proyek bernama, sebelum membaca apa pun.

Retro tidak berjalan terjadwal atas inisiatif Muse. Cron, hook, atau
pemantauan baru hanya bila pengguna menyetujuinya sesudah tahu biaya tokennya.
Sistem latar Muse sudah merapikan memori dan skill tiap hari; retro tidak
menduplikasi kerja itu, retro menilai polanya.

## Biaya dulu, baru membaca

Sebelum mulai, sebutkan ke pengguna perkiraan biayanya dalam kata sederhana:
periode yang ditinjau, sumber yang akan dibaca, dan batasnya. Aturan hematnya:

- Mulai dari hitungan murah: jumlah skill, jumlah catatan, tanggal, dan
  pencarian kata kunci. Membaca isi hanya untuk yang ditunjuk hitungan itu.
- Jangan membaca seluruh katalog skill. Pada 15 Des 2026 katalog berisi 232
  skill (57 bawaan + 175 custom); membaca semuanya adalah pembakaran token,
  bukan ketelitian. Sampel dan pencarian yang terarah mengalahkan bacaan
  menyeluruh.
- Jangan membaca seluruh riwayat chat utama. Aturan pengguna tetap berlaku: di
  chat utama hanya 10 pesan terakhir, kecuali pengguna meminta lain. Pakai
  pencarian memori dan file harian dalam periode retro.
- Berhenti membaca bila pola sudah terbukti. Retro selesai saat usulannya
  bisa diputuskan pengguna, bukan saat semua file habis dibaca.

## Sumber bukti

Pakai yang relevan dengan pertanyaan retro, bukan semuanya:

- `~/MEMORY.md` dan `~/AGENTS.md`: aturan dan keputusan yang masih aktif,
  termasuk yang mungkin sudah kedaluwarsa atau bertabrakan.
- File memori harian dalam periode retro, dicari dengan kata kunci koreksi,
  gagal, macet, stop, dan nama proyeknya.
- `~/dreams/alignment/derived/ALIGNMENT_SYNTHESIS.md`: gesekan yang masih
  terbuka dan perbaikan yang belum dianggap selesai oleh pengguna.
- Katalog skill: hitungan folder di `~/workspace/custom-skills/` dan
  `/opt/muse/skills/`, lalu `muse.skill_search` untuk menguji apakah skill
  yang dicurigai tumpang tindih benar-benar berebut pemicu yang sama.
- Catatan kerja latar di `~/workspace/self_improvement/*/NOTES.md` bila
  pertanyaannya soal apa yang diubah sistem belajar latar.
- Goal dan tracked item yang masih terbuka, bila pertanyaannya soal pekerjaan
  yang menggantung.

Catatan soal katalog: tidak adanya `skill.yaml` bukan bukti skill rusak.
Pada 15 Des 2026, 153 dari 175 skill custom tidak punya `skill.yaml` tetapi
tetap ditemukan katalog lewat `SKILL.md`-nya. Uji keterlihatan dengan
pencarian, bukan dengan keberadaan file pendamping.

## Cara menilai pola

1. **Tetapkan periode dan pertanyaan.** Satu retro, satu pertanyaan utama,
   misalnya "koreksi apa yang berulang minggu ini" atau "skill mana yang
   tumpang tindih". Pertanyaan kedua menunggu retro berikutnya.
2. **Kumpulkan kejadian, bukan kesan.** Tiap temuan menunjuk kejadian
   bertanggal: koreksi pengguna, kegagalan, biaya, atau keputusan. Temuan tanpa
   kejadian adalah dugaan, beri label dugaan.
3. **Pola butuh pengulangan atau harga.** Disebut pola bila muncul dua kali
   atau lebih, atau sekali tetapi mahal, misalnya pekerjaan latar yang
   membakar token berhari-hari atau subagen macet yang baru ketahuan karena
   Pengguna bertanya. Sekali dan murah adalah kejadian, serahkan ke self-learning.
4. **Bedakan sebab dari gejala.** "Lambat" bukan sebab. Sebabnya bisa model,
   router, gateway, batas platform, brief yang longgar, atau tidak ada yang
   mengecek. Usulan perbaikan harus menyentuh sebabnya.
5. **Hitung biaya dengan jujur.** Bedakan waktu CPU, waktu menunggu, dan
   token. Proses yang macet membakar CPU, bukan token per menit; yang
   membakar token adalah run, subagen, dan laporan kita sendiri. Bila angka
   per pekerja tidak terlihat, katakan tidak terlihat, jangan dikejar lewat
   catatan yang lebih mahal dari jawabannya.
6. **Nilai koleksi skill dari pemicunya.** Dua skill tumpang tindih bila
   kata pemicu pengguna yang sama menemukan keduanya dan isinya memerintahkan hal
   yang sama atau bertabrakan. Judul mirip saja belum tumpang tindih. Skill
   yang jarang terpicu belum tentu tidak berguna; skill untuk kejadian
   langka yang mahal memang jarang dipakai.
7. **Urutkan usulan dari dampak per biaya.** Usulan teratas adalah perubahan
   terkecil yang mencegah pengulangan termahal. Usulan yang butuh keputusan
   Pengguna dipisah dari yang boleh langsung dikerjakan.

## Batas persetujuan

- Retro menghasilkan usulan, bukan perubahan diam-diam. Menghapus, menggabung,
  atau menonaktifkan skill butuh persetujuan pengguna, sesudah ditunjukkan bukti
  tumpang tindih atau tidak terpakainya.
- Mengubah situs, jadwal, cron, hook, atau publikasi atas nama retro butuh
  persetujuan pengguna, sama seperti aturan self-learning.
- Belajar internal dari hasil retro mengikuti skill `self-learning`: simpan
  ke rumah yang tepat, satu pelajaran satu rumah, laporkan singkat.
- Aturan lama yang ternyata kedaluwarsa tidak dihapus diam-diam dari memori
  atau AGENTS.md. Tunjukkan aturan itu, bukti kedaluwarsanya, dan penggantinya,
  lalu minta keputusan pengguna bila aturan itu berasal dari perintahnya.

## Bentuk laporan ke pengguna

Laporan retro pendek dan bisa diputuskan. Urutannya:

1. Periode dan pertanyaan yang ditinjau, satu kalimat.
2. Pola yang terbukti, paling banyak tiga, masing-masing dengan kejadian
   bertanggal dan biayanya bila ada angka.
3. Yang sehat dan tidak perlu diubah, satu atau dua baris, supaya pengguna tahu
   apa yang sengaja dibiarkan.
4. Usulan urut dampak per biaya, ditandai mana yang boleh langsung
   kukerjakan dan mana yang butuh keputusan pengguna.
5. Satu rekomendasi utama dengan alasannya. Bila tidak ada pola yang terbukti,
   katakan itu apa adanya dan berhenti; retro tanpa temuan bukan kegagalan.

Jangan kirim laporan retro berkali-kali untuk periode yang sama. Satu
laporan, lalu tunggu keputusan pengguna.

## Contoh nyata

- Retro biaya Desember 2026 akan menemukan pola yang sama di dua kejadian
  berbeda: perburuan Wells Fargo yang dihentikan pengguna 13 Des karena laporan
  dan run pemantau membakar token berkali-kali, dan subagen audit Drive yang
  macet 22 menit pada 15 Des tanpa ada yang mengecek. Gejalanya beda,
  sebabnya sama: pekerjaan latar tanpa penanggung jawab yang mengecek pada
  waktunya dan tanpa hitungan biaya pelaporan. Usulan yang menyentuh sebab
  adalah aturan cek terjadwal oleh mandor dan cadence laporan paling jarang,
  bukan menambah pemantau baru.
- Retro katalog 15 Des 2026: 232 skill, 0 tanpa `SKILL.md`, 153 custom tanpa
  `skill.yaml` tetapi tetap terindeks, dan hanya 3 yang selalu tampil di
  prompt. Kesimpulan yang benar bukan "153 rusak", melainkan katalog sehat
  secara struktur dan pertanyaan berikutnya adalah tumpang tindih pemicu,
  yang harus diuji dengan pencarian, bukan hitungan file.

## Anti-pola

- Retro yang membaca semuanya lalu melaporkan semuanya. Itu pembakaran
  token dengan nama peninjauan.
- Mengusulkan cron retro berkala sebelum pengguna tahu dan menyetujui biayanya.
- Menghapus atau menggabung skill karena judulnya mirip, tanpa uji pemicu.
- Menyebut skill tidak terpakai hanya karena tidak muncul di daftar prompt.
  Sebagian besar skill memang hanya muncul saat dicari.
- Mengubah dugaan menjadi temuan, atau satu kejadian murah menjadi pola.
- Mengulang usulan yang sudah ditolak atau disuruh pengguna biarkan. Keputusan
  "biarkan saja" menutup usulan itu sampai pengguna membukanya lagi.

## Daftar cek sebelum selesai

- [ ] Periode dan satu pertanyaan utama sudah ditetapkan sebelum membaca.
- [ ] Biaya dan batas bacaan sudah disebutkan, dan bacaan berhenti saat pola
      terbukti.
- [ ] Tiap pola punya kejadian bertanggal; dugaan berlabel dugaan.
- [ ] Biaya dibedakan antara CPU, waktu menunggu, dan token.
- [ ] Usulan terurut dampak per biaya, dan yang butuh keputusan pengguna terpisah.
- [ ] Tidak ada skill dihapus, jadwal diubah, atau aturan perintah pengguna
      dicabut tanpa persetujuannya.
- [ ] Laporan satu kali, pendek, dengan satu rekomendasi utama.
