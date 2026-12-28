# Test-Driven Development (TDD)

Gunakan saat mengimplementasikan fitur atau bugfix apa pun, sebelum menulis kode implementasi. Juga saat refactoring dan perubahan perilaku.

## Prinsip inti

- Tulis tes dulu. Lihat tes itu gagal. Tulis kode minimal supaya lolos.
- Kalau kamu tidak melihat tes itu gagal, kamu tidak tahu apakah tes itu menguji hal yang benar.

## Hukum besi

- Tidak ada kode produksi tanpa tes yang gagal dulu.
- Menulis kode sebelum tes? Hapus kode itu. Mulai dari awal. Tanpa pengecualian: jangan simpan sebagai "referensi", jangan "adaptasi" sambil menulis tes, jangan melihatnya. Hapus berarti hapus. Tulis baru dari tes.
- Pengecualian hanya dengan izin pengguna: prototipe sekali pakai, kode yang digenerate, file konfigurasi. Kalau berpikir "lewati TDD sekali ini saja", berhenti. Itu rasionalisasi.

## Siklus RED-GREEN-REFACTOR

### RED: tulis tes yang gagal

- Tulis satu tes minimal yang menunjukkan apa yang seharusnya terjadi.
- Satu perilaku. Nama yang jelas. Kode nyata (tanpa mock kecuali tidak bisa dihindari).
- Nama tes yang baik mendeskripsikan perilaku, misalnya `test('retries failed operations 3 times')`. Nama yang buruk menguji mock, bukan kode.

### Verifikasi RED: lihat tes itu gagal

- Wajib. Jangan pernah lewatkan.
- Jalankan perintah tes, misalnya `npm test path/to/test.test.ts` atau `pytest tests/path/test.py::test_name -v`.
- Pastikan: tes gagal (bukan error), pesan kegagalannya sesuai harapan, dan ia gagal karena fitur belum ada (bukan salah ketik).
- Tes lolos? Kamu sedang menguji perilaku yang sudah ada. Perbaiki tesnya.
- Tes error? Perbaiki errornya, jalankan lagi sampai gagal dengan benar.

### GREEN: kode minimal

- Tulis kode paling sederhana supaya tes lolos. Jangan tambah fitur, jangan refactor kode lain, jangan "memperbaiki" di luar tes.

### Verifikasi GREEN: lihat tes itu lolos

- Wajib. Jalankan tesnya, pastikan tes lolos dan tes lain tetap lolos, dan output bersih (tanpa error atau warning).
- Tes gagal? Perbaiki kodenya, bukan tesnya. Tes lain gagal? Perbaiki sekarang.
- "Tes lain" berarti seluruh suite proyek, bukan hanya filemu. Sebelum menyebut perubahan selesai, jalankan perintah tes proyek (misalnya `pytest`, `npm test`, `cargo test`, apa pun yang dipakai repo) sekalipun tugasmu hanya menyebut satu file tes. Kegagalan apa pun yang muncul di sana, termasuk yang bukan kamu sebabkan, masuk ke laporanmu dengan namanya.

### REFACTOR: bersihkan

- Setelah hijau saja: hapus duplikasi, perbaiki nama, ekstrak helper.
- Jaga tes tetap hijau. Jangan tambah perilaku.

### Ulangi

- Tes gagal berikutnya untuk fitur berikutnya.

## Tes yang baik

- Minimal: satu hal. Ada "dan" di nama tes? Pecah.
- Jelas: nama mendeskripsikan perilaku.
- Menunjukkan maksud: mendemonstrasikan API yang diinginkan.
- Saat menulis atau mengubah tes apa pun: sebut dulu perubahan produksi apa yang akan membuat tes itu gagal, sebelum menulisnya. Assert perilaku nyata, jangan pernah perilaku mock. Pahami efek samping dependensi sebelum memock-nya.

## Integrasi debugging

- Ketemu bug? Tulis tes yang gagal yang mereproduksinya. Ikuti siklus TDD. Tes membuktikan perbaikan dan mencegah regresi. Jangan pernah memperbaiki bug tanpa tes.

## Contoh: perbaikan bug

Bug: email kosong diterima.

- RED: tulis `test('rejects empty email')` yang mengharapkan error 'Email required'. Jalankan: FAIL, expected 'Email required', got undefined.
- GREEN: tambahkan pengecekan `if (!data.email?.trim()) return { error: 'Email required' }`. Jalankan: PASS.
- REFACTOR: ekstrak validasi kalau dipakai banyak field.

## Checklist verifikasi

Sebelum menyebut pekerjaan selesai:

- Setiap fungsi atau metode baru punya tes.
- Setiap tes pernah dilihat gagal sebelum implementasi.
- Setiap tes gagal karena alasan yang diharapkan (fitur belum ada, bukan salah ketik).
- Kode minimal ditulis untuk meloloskan tiap tes.
- Semua tes lolos.
- Output bersih (tanpa error atau warning).
- Tes memakai kode nyata (mock hanya kalau tidak bisa dihindari).
- Edge case dan error tercakup.

Tidak bisa mencentang semuanya? Kamu melewatkan TDD. Mulai dari awal.

## Red flags

- Kode sebelum tes. Tes sesudah implementasi. Tes langsung lolos. Tidak bisa menjelaskan kenapa tes gagal. Tes ditambahkan "nanti".
- "Terlalu sederhana untuk dites" — kode sederhana pun rusak. Tes butuh 30 detik.
- "Aku tes belakangan" — tes yang ditulis belakangan langsung lolos, dan itu tidak membuktikan apa-apa.
- "Sudah kutes manual" — tes manual tidak tercatat dan tidak bisa dijalankan ulang.
- "Hapus kode yang sudah berjam-jam itu sia-sia" — itu sunk cost. Menyimpan kode yang tidak bisa dipercaya adalah pemborosan yang sebenarnya.
- "Simpan sebagai referensi, tulis tes dulu" — kamu akan mengadaptasinya. Itu tes belakangan.
- "TDD memperlambat" — TDD yang menangkap bug sebelum commit adalah jalan yang pragmatis.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) untuk menjalankan tes di repo dan membaca hasilnya.
- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
