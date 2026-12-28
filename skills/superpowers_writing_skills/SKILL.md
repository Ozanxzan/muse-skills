# Writing Skills

Gunakan saat membuat skill baru, mengedit skill yang sudah ada, atau memverifikasi skill bekerja sebelum dipakai. Menulis skill adalah TDD yang diterapkan pada dokumentasi proses.

## Prinsip inti

- Kalau kamu tidak melihat agen gagal tanpa skill itu, kamu tidak tahu apakah skill itu mengajarkan hal yang benar.
- Pahami dulu `superpowers_tdd` sebelum memakai skill ini. Skill itu mendefinisikan siklus RED-GREEN-REFACTOR yang menjadi dasar skill ini.

## Apa itu skill

- Skill adalah panduan referensi untuk teknik, pola, atau tool yang terbukti. Skill membantu agen di masa depan menemukan dan menerapkan pendekatan yang efektif.
- Skill adalah: teknik yang bisa dipakai ulang, pola, dan panduan referensi.
- Skill bukan: narasi tentang bagaimana kamu menyelesaikan satu masalah sekali.

## Kapan membuat skill

- Buat kalau: teknik itu tidak intuitif, kamu akan merujuknya lagi di proyek lain, polanya berlaku luas (bukan spesifik proyek), orang lain akan terbantu.
- Jangan buat untuk: solusi sekali pakai, praktik standar yang sudah terdokumentasi baik di tempat lain, konvensi spesifik proyek (masukkan ke file instruksi), dan batasan mekanis (kalau bisa ditegakkan dengan regex atau validasi, otomatiskan saja; dokumentasi disimpan untuk keputusan yang butuh penilaian).

## Jenis skill

- Teknik: metode konkret dengan langkah yang diikuti.
- Pola: cara berpikir (misalnya model mental).
- Referensi: dokumentasi API, panduan sintaks, dokumentasi tool.

## Struktur file

- Skill disimpan di `~/workspace/custom-skills/<nama-skill>/` dengan dua file: `SKILL.md` (referensi utama, wajib) dan `skill.yaml` (nama, title, description, category, include_in_prompt).
- Namespace datar: semua skill dalam satu namespace yang bisa dicari.
- File terpisah hanya untuk: referensi berat (100 baris lebih, misalnya dokumentasi API), dan tool yang bisa dipakai ulang (skrip, utilitas, template). Simpan skrip di `scripts/` dan panggil lewat interpreter-nya (`bash scripts/tool.sh`, `node scripts/tool.js`), jangan lewat jalur mentah.
- Simpan inline: prinsip dan konsep, pola kode (di bawah 50 baris), dan semua yang lain.

## Menulis SKILL.md

- Description hanya berisi kapan skill dipakai: kondisi pemicu dan gejala, diawali "Gunakan saat...". Ia tidak pernah merangkum alur kerja skill, karena agen yang membaca ringkasan alur kerja akan mengikutinya tanpa membaca skill.
- Nama hanya memakai huruf, angka, dan hyphen. Frontmatter YAML wajib berisi `name` dan `description`.
- Description ditulis orang ketiga, berisi kata kunci yang bisa dicari (error, gejala, tool).
- Satu contoh yang sangat baik mengalahkan banyak contoh biasa-biasa saja. Pilih bahasa yang paling relevan. Contoh harus lengkap dan bisa dijalankan, dengan komentar yang menjelaskan KENAPA, dari skenario nyata, dan siap diadaptasi. Jangan implementasikan dalam 5 bahasa atau lebih. Jangan buat template isi-kosong.
- Kecocokkan bentuk dengan kegagalan: kalau kegagalan baseline adalah pelanggaran aturan di bawah tekanan, bentuk yang benar adalah larangan plus tabel rasionalisasi plus daftar red flags. Kalau output punya bentuk yang salah, bentuk yang benar adalah resep positif: nyatakan output ITU apa, bagian-bagiannya, berurutan. Kalau elemen wajib hilang dari sesuatu yang sudah dihasilkan, bentuk yang benar adalah struktural: field atau slot WAJIB di template. Kalau perilaku harus bergantung pada kondisi, bentuk yang benar adalah kondisional yang dikunci pada predikat yang bisa diamati.
- Aturan bentuk apa pun yang dipilih: tanpa klausa nuansa ("Jangan X kecuali penting") karena itu membuka negosiasi. Nyatakan pengecualian nyata sebagai kondisionalnya sendiri pada predikat yang bisa diamati.

## Hukum besi

- Tidak ada skill tanpa tes yang gagal dulu. Berlaku untuk skill BARU dan EDIT skill yang sudah ada.
- Menulis skill sebelum menguji? Hapus. Mulai dari awal. Mengedit skill tanpa menguji? Pelanggaran yang sama. Tanpa pengecualian: bukan untuk "tambahan sederhana", bukan untuk "cuma menambah satu bagian", bukan untuk "update dokumentasi". Jangan simpan perubahan yang belum dites sebagai "referensi". Hapus berarti hapus.

## RED-GREEN-REFACTOR untuk skill

- RED: tulis tes yang gagal (baseline). Jalankan skenario tekanan dengan subagen TANPA skill. Dokumentasikan perilaku persisnya: pilihan apa yang dibuat, rasionalisasi apa yang dipakai (verbatim), tekanan apa yang memicu pelanggaran. Inilah "melihat tes gagal": kamu harus melihat apa yang agen lakukan secara alami sebelum menulis skill.
- GREEN: tulis skill minimal. Tulis skill yang menangani rasionalisasi spesifik itu. Jangan tambah konten untuk kasus hipotetis. Jalankan skenario yang sama DENGAN skill. Agen sekarang harus patuh.
- REFACTOR: tutup celah. Agen menemukan rasionalisasi baru? Tambahkan penangkal eksplisit. Tes ulang sampai kedap.

## Menguji tiap jenis skill

- Skill pendisiplin (aturan dan persyaratan): uji dengan pertanyaan akademis (apakah paham aturan?), skenario tekanan (apakah patuh di bawah tekanan?), dan beberapa tekanan sekaligus (waktu, sunk cost, kelelahan). Kriteria sukses: agen mengikuti aturan di bawah tekanan maksimal.
- Skill teknik (panduan cara): uji dengan skenario aplikasi (bisakah menerapkan teknik dengan benar?), skenario variasi (bisakah menangani edge case?), dan tes informasi hilang (apakah instruksi punya celah?). Kriteria sukses: agen berhasil menerapkan teknik ke skenario baru.
- Skill pola (model mental): uji dengan skenario pengenalan (apakah mengenali kapan pola berlaku?), skenario aplikasi, dan contoh tandingan (apakah tahu kapan TIDAK berlaku?). Kriteria sukses: agen mengidentifikasi kapan dan bagaimana memakai pola dengan benar.
- Skill referensi (dokumentasi dan API): uji dengan skenario retrieval (bisakah menemukan informasi yang tepat?) dan skenario aplikasi. Kriteria sukses: agen menemukan dan menerapkan informasi referensi dengan benar.

## Uji mikro untuk wording

- Sebelum skenario tekanan penuh yang lambat dan mahal: verifikasi wording-nya dulu dengan uji mikro.
- Satu sampel konteks baru per panggilan: subagen satu tembakan dengan system prompt berisi konteks realistis tempat panduan itu akan tinggal (skill lengkap atau template prompt, bukan panduan yang berdiri sendiri), dan pesan pengguna berisi tugas yang menggoda kegagalan itu.
- Selalu sertakan kontrol tanpa panduan. Kalau kontrol tidak menunjukkan kegagalan, tidak ada yang perlu diperbaiki. Berhenti, jangan menulis panduan.
- 5 repetisi atau lebih per varian. Satu sampel menipu.
- Baca manual tiap kecocokan yang ditandai. Hitungan otomatis saja melebih-lebihkan kegagalan maupun keberhasilan.
- Variansi adalah metrik. Saat panduan bekerja, repetisi konvergen ke bentuk yang sama. Lima interpretasi berbeda dalam lima repetisi berarti wording tidak mengikat: ketatkan bentuknya sebelum menambah kata.
- Uji mikro memverifikasi wording; ia tidak menggantikan skenario tekanan untuk skill pendisiplin.

## Checklist pembuatan skill

Buat satu todo untuk tiap item checklist di bawah.

- Fase RED: buat skenario tekanan (3 tekanan gabungan atau lebih untuk skill pendisiplin). Jalankan skenario TANPA skill dan dokumentasikan perilaku baseline verbatim. Identifikasi pola rasionalisasi dan kegagalan.
- Fase GREEN: nama hanya memakai huruf, angka, hyphen. YAML frontmatter dengan field `name` dan `description` wajib. Description diawali "Gunakan saat..." dan berisi pemicu dan gejala spesifik. Description ditulis orang ketiga. Kata kunci di seluruh dokumen untuk pencarian. Gambaran jelas dengan prinsip inti. Menangani kegagalan baseline spesifik yang teridentifikasi di RED. Bentuk panduan cocok dengan jenis kegagalan. Untuk panduan pembentuk perilaku: wording sudah diuji mikro dengan kontrol tanpa panduan (5 repetisi atau lebih, tiap kecocokan dibaca manual). Kode inline ATAU tautan ke file terpisah. Satu contoh yang sangat baik. Jalankan skenario DENGAN skill dan verifikasi agen sekarang patuh.
- Fase REFACTOR: identifikasi rasionalisasi BARU dari pengujian. Tambahkan penangkal eksplisit (kalau skill pendisiplin). Bangun tabel rasionalisasi dari semua iterasi pengujian. Buat daftar red flags. Tes ulang sampai kedap.
- Pemeriksaan kualitas: flowchart kecil hanya kalau keputusan tidak jelas. Tabel referensi cepat. Bagian kesalahan umum. Tanpa narasi storytelling. File pendukung hanya untuk tool atau referensi berat.
- Deployment: simpan skill di `~/workspace/custom-skills/<nama-skill>/` sebagai `SKILL.md` dan `skill.yaml`. Validasi `skill.yaml` (parse YAML dan cek nama sama dengan nama folder). Uji dengan satu skenario nyata sebelum dipakai.

## Rasionalisasi umum untuk melewatkan pengujian

- "Skill ini jelas sekali" — jelas bagimu belum tentu jelas bagi agen lain. Uji.
- "Ini cuma referensi" — referensi pun bisa punya celah. Uji retrieval-nya.
- "Pengujian berlebihan" — skill yang belum dites selalu bermasalah. Pengujian 15 menit menghemat berjam-jam.
- "Aku tes kalau ada masalah" — masalah berarti agen tidak bisa memakai skill. Tes SEBELUM dipakai.
- "Terlalu membosankan" — menguji lebih ringan daripada debugging skill buruk di produksi.
- "Aku yakin ini bagus" — terlalu percaya diri menjamin masalah. Tes tetap.
- "Review akademis sudah cukup" — membaca bukan memakai. Tes aplikasinya.
- Semua ini berarti: tes sebelum dipakai. Tanpa pengecualian.

## Berhenti: sebelum pindah ke skill berikutnya

- Setelah menulis skill APA PUN, berhenti dan selesaikan proses deployment. Jangan membuat beberapa skill sekaligus tanpa menguji tiap skill. Jangan pindah ke skill berikutnya sebelum skill yang sekarang terverifikasi. Jangan lewatkan pengujian dengan alasan "batching lebih efisien".
- Skill yang belum dites sama dengan kode yang belum dites. Itu pelanggaran standar kualitas.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
