# Writing Plans

Gunakan saat ada spesifikasi atau persyaratan untuk tugas multi-langkah, sebelum menyentuh kode atau konten. Tulis rencana implementasi untuk pelaksana yang belum melihat codebase atau spesifikasi ini.

## Gambaran

- Asumsikan pelaksana menulis kode yang idiomatis begitu ia tahu antarmuka yang persis dan tes yang persis. Yang tidak ia ketahui adalah keputusanmu: file mana, nama dan signature apa, nilai mana dari spesifikasi, tes mana yang membuktikan tiap tugas. Dokumentasikan itu.
- Berikan seluruh rencana sebagai tugas-tugas kecil. DRY. YAGNI. TDD. Commit sering.
- Simpan rencana di: di repo, `docs/superpowers/plans/YYYY-MM-DD-<nama-fitur>.md`. Di luar repo, pilih tempat yang masuk akal di workspace. Preferensi pengguna mengalahkan default ini.

## Cek cakupan

- Kalau spesifikasi mencakup beberapa subsistem independen, seharusnya sudah dipecah jadi spesifikasi sub-proyek saat brainstorming. Kalau belum, usulkan memecahnya jadi rencana terpisah, satu per subsistem. Tiap rencana harus menghasilkan sesuatu yang jalan dan bisa dites sendiri.

## Struktur file

- Sebelum menentukan tugas, petakan file mana yang dibuat atau diubah dan tanggung jawab masing-masing. Di sinilah keputusan dekomposisi dikunci.
- Rancang unit dengan batas yang jelas dan antarmuka yang terdefinisi. Tiap file satu tanggung jawab yang jelas.
- File yang berubah bersama sebaiknya tinggal bersama. Pisah berdasarkan tanggung jawab, bukan lapisan teknis.
- Di codebase yang sudah ada, ikuti pola yang sudah mapan. Kalau file yang kamu ubah sudah terlalu besar, memasukkan pemecahan ke dalam rencana itu wajar.

## Ukuran tugas

- Satu tugas adalah unit terkecil yang membawa siklus tesnya sendiri dan layak digerbang reviewer baru.
- Lipat setup, konfigurasi, scaffolding, dan dokumentasi ke dalam tugas yang hasilnyalah yang membutuhkannya. Pisah hanya di mana reviewer bisa menolak satu tugas sambil menyetujui tetangganya.
- Tiap tugas berakhir dengan hasil yang bisa dites sendiri.

## Granularitas langkah

- Tiap langkah adalah satu tindakan dengan hasil yang bisa diperiksa: "Tulis tes yang gagal", "Jalankan untuk memastikan ia gagal", "Tulis kode minimal supaya tes lolos", "Jalankan tes dan pastikan lolos", "Commit".

## Header dokumen rencana

Setiap rencana diawali header ini:

```markdown
# [Nama Fitur] Implementation Plan

**Goal:** [Satu kalimat tentang apa yang dibangun]

**Architecture:** [2-3 kalimat tentang pendekatan]

**Tech Stack:** [Teknologi atau pustaka utama]

**Spec:** [jalur ke dokumen desain atau spesifikasi yang diimplementasikan rencana ini]

## Global Constraints

[Persyaratan lintas proyek dari spesifikasi: batas versi, batas dependensi, aturan penamaan dan teks, persyaratan platform. Satu baris tiap item, dengan nilai persis disalin verbatim dari spesifikasi.]

## Review Focus

[Lima kelas input atau mode kegagalan yang disiratkan spesifikasi tapi tidak ada tes tugas yang melatihnya, yang paling mungkin menggigit pengguna. Satu baris tiap item: sebut input atau kondisinya dan perilaku yang diharapkan orang wajar. Lalu, untuk tiap baris, tambahkan tes yang menguncinya ke tugas yang memiliki kode itu.]
```

## Struktur tugas

```markdown
### Task N: [Nama Komponen]

**Files:**
- Create: `jalur/persis/ke/file.py`
- Modify: `jalur/persis/ke/file-yang-ada.py:123-145`
- Test: `tests/jalur/persis/ke/test.py`

**Interfaces:**
- Consumes: [apa yang dipakai tugas ini dari tugas sebelumnya, signature persis]
- Produces: [apa yang dipakai tugas berikutnya, nama fungsi, parameter, dan tipe kembalian persis]

- [ ] **Step 1: Tulis tes yang gagal**
  (nama tes dan assertion-nya sebagai kode, dengan nilai persis dari spesifikasi)

- [ ] **Step 2: Jalankan tes untuk memastikan ia gagal**
  Perintah: `pytest tests/jalur/test.py::nama_tes -v`
  Diharapkan: FAIL dengan "function not defined"

- [ ] **Step 3: Implementasikan `function(input: InputType) -> ResultType` di `jalur/persis/ke/file.py`**
  Satu baris tentang pendekatan kalau signature dan tes menyisakan pilihan. Blok kode hanya untuk algoritma yang tidak ditentukan keduanya.

- [ ] **Step 4: Jalankan tes untuk memastikan ia lolos**
  Perintah: `pytest tests/jalur/test.py::nama_tes -v`
  Diharapkan: PASS

- [ ] **Step 5: Commit**
```

## Apa isi satu langkah

- Satu langkah selesai kalau pelaksana bisa menulis tepat satu hal yang masuk akal darinya. Itu seluruh persyaratannya: tidak ambigu, bukan lengkap.
- Langkah tes: nama tes dan assertion-nya sebagai kode, dengan nilai persis dari spesifikasi.
- Langkah kode: signature persis (nama, parameter, tipe kembalian), file tempatnya, dan nilai spesifik yang dikunci spesifikasi. Pelaksana yang menulis badannya. Badan hanya muncul untuk algoritma yang tidak ditentukan signature dan tes, atau teks persis yang ditetapkan spesifikasi.
- Langkah verifikasi: perintah yang dijalankan dan output yang berarti lolos.
- Rencana adalah kumpulan keputusan yang tidak bisa dibuat pelaksana sendiri. Rencana yang lebih panjang dari kode yang dijelaskannya berarti sudah menulis kodenya. Baris yang tidak memutuskan apa-apa ("TBD", "tangani edge case", "tambah validasi yang sesuai", "tulis tes untuk di atas") adalah kegagalan sebaliknya, dan self-review menangkap keduanya.

## Self-review

Setelah menulis rencana lengkap, lihat spesifikasi dengan mata segar dan periksa rencana terhadapnya. Ini checklist yang kamu jalankan sendiri, bukan lewat subagen.

- Cakupan spesifikasi: telusuri tiap bagian atau persyaratan di spesifikasi. Bisakah kamu menunjuk tugas yang mengimplementasikannya? Daftarkan celahnya.
- Pindai langkah: tiap langkah harus membiarkan pelaksana menulis tepat satu hal yang masuk akal, dan tidak ada langkah yang membawa lebih dari itu. Perbaiki baris yang tidak memutuskan apa-apa maupun badan fungsi yang sudah ditentukan signature dan tes.
- Konsistensi tipe: apakah tipe, signature metode, dan nama properti yang kamu pakai di tugas belakangan cocok dengan yang kamu definisikan di tugas awal?
- Review Focus: untuk tiap kelas input atau mode kegagalan yang disiratkan spesifikasi, adakah tugas yang tesnya melatihnya? Bagian yang kosong berarti kamu sudah memeriksa dan tidak menemukan apa-apa, bukan kamu melewatkan pemeriksaan.
- Proporsi: bandingkan panjang rencana dengan spesifikasi. Rencana yang beberapa kali lebih panjang dari spesifikasinya adalah transkrip program, bukan rencana. Kalau blok kode mendominasi dokumen, ganti badan dengan signature, nama tes dan assertion, dan cek tiap langkah tetap tidak ambigu.
- Kalau menemukan masalah, perbaiki langsung. Tidak perlu review ulang. Kalau menemukan persyaratan spesifikasi tanpa tugas, tambahkan tugasnya.

## Serah terima eksekusi

- Setelah menyimpan dan me-review sendiri rencana, bagikan tautannya supaya pengguna bisa membacanya. Minta ia me-review rencana dan memilih cara eksekusi sebelum implementasi.
- Kalau pengguna sudah secara eksplisit memberi cara eksekusi, minta ia me-review rencana dan mengonfirmasi rencana itu menangkap yang ia inginkan, lalu pakai cara yang sudah ia beri.
- Kalau belum, tanyakan pilihannya: Subagen (subagen baru mengerjakan tiap tugas dan reviewer baru memeriksa sebelum tugas berikutnya, lalu review seluruh branch di akhir; paling teliti) atau Inline (kamu kerjakan semua tugas sendiri di sesi ini, lalu satu reviewer baru memeriksa seluruh branch di akhir; paling murah dan cepat). Rekomendasikan satu dan sebut alasannya dalam satu kalimat dari rencana: seberapa bergantung tugas-tugas pada antarmuka satu sama lain, berapa banyak tugasnya, dan apa harga kesalahan yang lolos.
- Kalau Subagen dipilih: pakai `superpowers_subagents`. Kalau Inline dipilih: kerjakan sendiri langkah demi langkah dengan `superpowers_tdd`.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) untuk membaca repo dan menyimpan rencana di repo.
- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
