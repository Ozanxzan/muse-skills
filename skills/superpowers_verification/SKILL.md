# Verification Before Completion

Gunakan saat akan mengaku pekerjaan selesai, diperbaiki, atau lolos, sebelum commit, sebelum membuat PR, dan sebelum pindah ke tugas berikutnya. Bukti sebelum klaim, selalu.

## Hukum besi

- Tidak ada klaim selesai tanpa bukti verifikasi yang baru.
- Kalau kamu belum menjalankan perintah verifikasi di pesan ini, kamu tidak bisa mengaku ia lolos.

## Gerbang

Sebelum mengaku status apa pun atau mengungkapkan kepuasan:

1. Identifikasi: perintah apa yang membuktikan klaim ini?
2. Jalankan: eksekusi perintah LENGKAP (baru, lengkap).
3. Baca: seluruh output, cek exit code, hitung kegagalan.
4. Verifikasi: apakah output mengonfirmasi klaim?
   - Kalau tidak: nyatakan status sebenarnya beserta buktinya.
   - Kalau ya: nyatakan klaim BESERTA buktinya.
5. Baru kemudian: sampaikan klaim itu.

Melewatkan satu langkah sama dengan berbohong, bukan memverifikasi.

## Klaim umum dan bukti yang dibutuhkan

- "Tes lolos" butuh output perintah tes: 0 kegagalan. Tidak cukup: run sebelumnya, "seharusnya lolos".
- "Linter bersih" butuh output linter: 0 error. Tidak cukup: cek sebagian, ekstrapolasi.
- "Build berhasil" butuh perintah build: exit 0. Tidak cukup: linter lolos, log terlihat bagus.
- "Bug diperbaiki" butuh tes gejala aslinya: lolos. Tidak cukup: kode berubah, diasumsikan berhasil.
- "Tes regresi bekerja" butuh siklus red-green terverifikasi. Tidak cukup: tes lolos sekali.
- "Subagen selesai" butuh diff yang menunjukkan perubahan. Tidak cukup: subagen melaporkan "berhasil".
- "Persyaratan terpenuhi" butuh checklist baris demi baris. Tidak cukup: tes lolos.

## Red flags

- Memakai kata "seharusnya", "mungkin", "kelihatannya".
- Mengungkapkan kepuasan sebelum verifikasi ("Bagus!", "Sempurna!", "Selesai!").
- Akan commit, push, atau membuat PR tanpa verifikasi.
- Memercayai laporan keberhasilan subagen.
- Mengandalkan verifikasi sebagian.
- Berpikir "cuma sekali ini".
- Lelah dan ingin pekerjaan cepat selesai.
- Kata-kata apa pun yang menyiratkan keberhasilan tanpa menjalankan verifikasi.

## Pola kunci

- Tes: jalankan perintah tes, lihat "34/34 lolos", baru katakan "Semua tes lolos".
- Tes regresi (TDD red-green): tulis, jalankan (lolos), kembalikan perbaikan, jalankan (WAJIB GAGAL), pulihkan, jalankan (lolos).
- Build: jalankan build, lihat exit 0, baru katakan "Build lolos". Linter lolos bukan bukti build lolos.
- Persyaratan: baca ulang rencana, buat checklist, verifikasi tiap item, laporkan celah atau penyelesaian.
- Delegasi subagen: subagen melaporkan berhasil, lalu cek diff, verifikasi perubahan, laporkan keadaan sebenarnya. Jangan percayai laporan subagen begitu saja.

## Kapan berlaku

- Selalu sebelum: variasi apa pun dari klaim selesai atau berhasil, ungkapan kepuasan apa pun, pernyataan positif apa pun tentang keadaan pekerjaan, commit, pembuatan PR, penyelesaian tugas, pindah ke tugas berikutnya, dan delegasi ke subagen.
- Berlaku untuk: frasa persis, parafrase dan sinonim, implikasi keberhasilan, dan komunikasi apa pun yang menyiratkan penyelesaian atau kebenaran.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) untuk memeriksa diff dan hasil tes di repo.
- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
