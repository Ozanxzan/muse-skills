---
name: self-learning
description: Gunakan saat pengguna meminta Muse self-learning, belajar sendiri, atau membuat skill sendiri; saat pengguna mengoreksi Muse; saat sebuah pekerjaan gagal, macet, atau berulang dua kali atau lebih; saat Muse menemukan lubang dari pekerjaan yang sedang berjalan; dan saat pekerjaan selesai dengan pelajaran yang akan berguna lagi di sesi berikutnya.
---

# Self-Learning untuk Muse

Skill ini mengubah pengalaman kerja Muse menjadi ingatan yang bisa dipakai lagi,
tanpa membakar token untuk pelajaran sepele dan tanpa mengubah situs, jadwal,
atau kiriman ke orang lain diam-diam.

Dibuat 15 Des 2026 atas perintah pengguna. Idenya diadaptasi dari skill-factory
(mengamati pola berulang lalu mengusulkan skill), tapi ditulis ulang untuk
jalur Muse: tidak ada plugin Hermes, tidak ada perintah slash, tidak ada
simpanan ke folder Hermes.

## Prinsip inti

- Pelajaran yang tidak disimpan akan diulang sebagai kesalahan yang sama.
- Pelajaran yang disimpan di rumah yang salah sama saja dengan tidak disimpan:
  fakta soal pengguna yang masuk skill tidak akan dibaca saat dibutuhkan, dan
  prosedur kerja yang masuk memori akan tenggelam.
- Simpan yang terbukti, bukan yang terasa benar. Koreksi pengguna, hasil verifikasi
  live, kegagalan yang terulang, dan pola yang muncul dua kali adalah bukti.
  Tebakan, persetujuan sesaat di tengah obrolan, dan klaim yang belum
  terverifikasi bukan bukti.
- Biaya belajar dihitung. Satu catatan singkat yang tepat mengalahkan laporan
  progres berulang, skill duplikat, dan pengujian yang lebih mahal dari
  pelajarannya.

## Kapan belajar, kapan tidak

Belajar (simpan sesuatu) bila salah satu ini terjadi:

- Pengguna mengoreksi Muse, termasuk koreksi singkat seperti "bukan itu", "stop",
  "biarkan saja", atau teguran soal cara kerja.
- Pekerjaan gagal atau macet dan penyebabnya ketahuan, apalagi bila pengguna yang
  harus bertanya dulu sebelum Muse sadar.
- Alur kerja yang sama dipakai dua kali, atau satu alur panjang yang jelas
  akan dipakai lagi.
- Muse menemukan lubang dari pekerjaan berjalan: langkah yang hilang, cek
  yang tidak ada, risiko yang belum dijaga.
- Pengguna berkata self-learning, belajar sendiri, buat skill sendiri, atau
  "ingat jalur ini".

Tidak usah menyimpan bila:

- Kejadiannya sekali pakai dan tidak akan berulang.
- Isinya rahasia: kata sandi, token, kode verifikasi, kunci privat. Simpan
  hanya di mana rahasia itu berada, tidak pernah nilainya.
- Isinya materi privat pengguna yang hanya untuk chat. Materi seperti itu tidak
  berubah menjadi skill, halaman, atau postingan.
- Pelajarannya sudah tersimpan dan masih benar. Cek dulu, jangan duplikat.

## Pilih rumahnya

Satu pelajaran, satu rumah utama. Rumah lain cukup menunjuk ke sana.

| Jenis pelajaran | Rumah |
|---|---|
| Fakta, preferensi, keputusan, atau komitmen pengguna yang tahan lama | `~/MEMORY.md`, rincian panjang ke `~/memory/topics/` |
| Konvensi kerja, keanehan tool/situs, cara yang terbukti jalan, kesalahan yang tidak boleh diulang | `~/AGENTS.md` |
| Prosedur yang akan dipakai lagi lintas sesi, dengan pemicu yang jelas | Skill di `~/workspace/custom-skills/<nama>/` (`SKILL.md` + `skill.yaml`) |
| Cara memakai layanan/API tertentu | Dokumen konektor di `~/workspace/custom-connectors/` |
| Sifat dan nada Muse | `~/SOUL.md`; nama dan identitas di `~/IDENTITY.md` |
| Siapa pengguna dan cara memanggilnya | `~/USER.md` |
| Pekerjaan konkret yang belum selesai | Goal atau tracked item, bukan memori |
| Ide yang menyentuh situs, jadwal, publikasi, uang, atau orang lain | Tawarkan dulu ke pengguna, jangan jalankan diam-diam |

Aturan batas yang sudah disepakati pengguna tetap berlaku di atas skill ini:
ide proaktif ditawarkan dulu untuk diputuskan pengguna bila menyentuh situs atau
jadwal. Belajar internal (memori, AGENTS.md, skill) boleh langsung dikerjakan
lalu dilaporkan singkat.

## Alur belajar

1. **Tangkap sinyalnya.** Tulis dalam satu kalimat apa yang terjadi: koreksi
   apa, gagal di mana, pola apa yang berulang. Tanpa kalimat ini, jangan
   menyimpan apa pun.
2. **Verifikasi.** Bedakan yang terbukti dari yang diduga. Cek keadaan live,
   baca file yang relevan, atau reproduksi kegagalannya bila murah. Bila
   belum terbukti, simpan sebagai dugaan berlabel jelas atau tidak usah
   disimpan.
3. **Cek duplikat.** Cari dulu dengan `muse.memory_search` dan
   `muse.skill_search`. Bila rumahnya sudah ada, perbarui di tempat itu.
   Skill baru hanya bila tidak ada skill lama yang menampungnya; mengedit
   skill lama mengalahkan membuat yang mirip.
4. **Pilih rumah** dari tabel di atas, lalu tulis versi paling singkat yang
   masih bisa dipakai agen lain tanpa konteks chat ini: pemicunya apa,
   langkahnya apa, batasnya apa, buktinya apa (tanggal dan kejadian).
5. **Uji sebanding risikonya.** Baca ulang yang baru ditulis. Untuk skill,
   pastikan `muse.skill_search` menemukannya dengan kata yang akan dipakai
   Pengguna atau Muse, dan `skill.yaml` ter-parse dengan nama sama dengan nama
   folder. Untuk skill pendisiplin berisiko tinggi, ikuti
   `superpowers_writing_skills` penuh. Untuk catatan memori atau AGENTS.md,
   uji cukup dengan membaca ulang dan memastikan tidak bertabrakan dengan
   catatan lama.
6. **Laporkan singkat ke pengguna.** Satu sampai tiga kalimat: pelajaran apa,
   disimpan di mana, dan apa yang sengaja tidak diubah. Jangan kirim laporan
   progres berulang untuk pekerjaan belajar yang sama.

## Contoh nyata dari kerja pengguna

- Maskot Fern berjalan mundur karena lapisan flip-nya elemen inline.
  Pelajarannya prosedur lintas sesi, jadi rumahnya skill `website-mascot`,
  bukan memori. Dibuat 11 Des 2026 sesudah pengguna meminta Muse self-learning.
- Perintah `rev` macet 22 menit di locale POSIX dan subagen audit tidak
  dicek sampai pengguna bertanya. Dua pelajaran, dua rumah: larangan `rev` masuk
  `AGENTS.md` (keanehan tool), kewajiban mengecek subagen yang tertinggal
  menjadi skill `parallel_subagent_supervision` (prosedur).
- "Perbarui WordPress" ternyata berarti core saja lewat wp-admin, bukan
  plugin dan bukan memperbaiki tool sendiri. Itu koreksi cara kerja, jadi
  rumahnya `MEMORY.md` dan `AGENTS.md`, bukan skill baru.
- Skill-factory yang sudah terpasang ternyata berformat Hermes dan menyimpan
  ke folder Hermes. Pelajarannya bukan memakai skill itu apa adanya, tapi
  menulis ulang idenya untuk Muse. Hasilnya skill ini.

## Anti-pola

- Membuat skill baru untuk setiap kejadian. Skill yang tidak pernah terpicu
  hanya menambah beban pencarian.
- Menyalin skill agen lain mentah-mentah, termasuk jalur folder, perintah
  slash, dan plugin yang tidak ada di Muse. Sebutkan asal-usulnya dengan
  jujur: dibaca, diadaptasi, digabung, atau ditulis baru.
- Mengubah persetujuan sesaat atau ucapan di tengah obrolan menjadi aturan
  tetap tanpa bukti bahwa pengguna memang memaksudkannya sebagai aturan.
- Menyimpan nilai rahasia, atau materi privat, ke memori, skill, log, atau
  blog.
- Memasang cron, hook, atau pemantauan baru atas nama belajar sendiri tanpa
  persetujuan pengguna. Sistem latar Muse sudah merapikan memori dan skill tiap
  hari; skill ini bekerja di dalam sesi, bukan menambah jadwal.
- Melaporkan proses belajar berkali-kali. Yang dilaporkan hasilnya, sekali.

## Daftar cek sebelum selesai

- [ ] Sinyalnya bisa ditulis satu kalimat dan buktinya jelas.
- [ ] Sudah dicek tidak duplikat di memori dan katalog skill.
- [ ] Rumahnya sesuai tabel, dan catatan lama yang bertabrakan sudah
      diperbaiki, bukan dibiarkan dua versi.
- [ ] Tidak ada rahasia atau materi privat yang ikut tersimpan.
- [ ] Yang menyentuh situs, jadwal, publikasi, uang, atau orang lain sudah
      ditawarkan dulu, bukan dijalankan.
- [ ] Tulisan baru sudah dibaca ulang; skill baru ditemukan `skill_search`
      dan `skill.yaml`-nya valid.
- [ ] Laporan ke pengguna singkat, menyebut pelajaran dan rumahnya.
