# Subagents

Gunakan saat menjalankan rencana implementasi yang tugas-tugasnya sebagian besar independen. Pilih mode subagen (satu subagen baru per tugas, review tiap tugas) atau mode inline (kerjakan sendiri di sesi ini, satu review di akhir).

## Memilih mode

- Pengguna memilih subagen, atau menginginkan gerbang review di tiap tugas, atau rencana cukup panjang sehingga tugas akhirnya akan berjalan di konteks yang sudah terkompaksi: pakai mode subagen.
- Pengguna memilih inline, atau tugas-tugasnya kecil dan murah: pakai mode inline.
- Tanpa rencana: jangan pakai skill ini. Brainstorm dulu atau tulis rencana dulu.

## Aturan untuk kedua mode

- Jangan berhenti untuk mengecek dengan pengguna di antara tugas. Jalankan semua tugas dari rencana tanpa berhenti. Satu-satunya alasan berhenti ada empat: operasi yang tidak bisa dibatalkan atau destruktif; tindakan yang sensitif keamanan; efek samping di luar pekerjaan ini yang menurut norma ditanyakan dulu (merge, push ke branch bersama, publish); dan rencana yang sangat rusak sehingga setiap jalan ke depan adalah tebakan. Untuk itu, berhenti dan tanyakan.
- Keputusan, bukan kemacetan. Konflik, ambiguitas, cacat rencana: putuskan sendiri. Spesifikasi adalah otoritas yang mengikat, rencana adalah argumennya, dan penilaianmu menyelesaikan apa yang tidak dijawab keduanya. Catat tiap keputusan di ledger sebagai `Ruling: <apa yang diputuskan> — <kenapa> — <apa risikonya kalau salah>`, lalu lanjut.
- Lacak progres di file ledger, bukan hanya di todo. Memori percakapan tidak bertahan melewati kompresi. Tiap rencana punya workspace sendiri di workspace (misalnya `~/workspace/<nama-rencana>/`), dan ledger di sana (`progress.md`) dengan baris pertama `# Ledger — plan: <jalur file rencana>`. Setelah kompresi, percayai ledger dan `git log` lebih dari ingatanmu sendiri.
- Baca rencana sekali, catat konteks dan Global Constraints-nya, dan buat satu todo per tugas. Kalau rencana menyebut Spec, baca itu juga: spesifikasi adalah otoritas yang menjadi argumen rencana, dan konflik di dalam rencana diselesaikan dengan mengacu padanya.
- Sebelum tugas pertama, pindai rencana untuk konflik antar tugas. Blok Interfaces memberitahu di mana mencarinya: untuk tiap tugas yang memakai apa yang dihasilkan tugas sebelumnya, satu baris ledger: dua tugas itu, apa yang dihasilkan satu lawan apa yang dipakai yang lain, dan apa temuanmu. Putuskan tiap konflik dengan spesifikasi sebagai otoritas, catat putusan di samping barisnya, baru mulai tugas pertama.
- Jangan kirim banyak subagen implementasi secara paralel untuk tugas yang saling bergantung (konflik). Tugas paralel hanya untuk tugas independen.

## Mode subagen

- Prinsip inti: subagen baru per tugas, review tugas (kepatuhan spesifikasi dan kualitas) setelah tiap tugas, dan review luas seluruh branch di akhir.
- Satu subagen per tugas: delegasikan ke subagen dengan konteks yang dibuat presisi. Jangan pernah wariskan riwayat sesimu; susun tepat apa yang ia butuhkan. Ini juga menjaga konteksmu sendiri untuk pekerjaan koordinasi.
- Brief tugas harus mandiri dan berisi: satu baris tentang di mana tugas ini berada dalam proyek; persyaratan lengkap tugas itu (jalur file, nilai persis, signature, kasus tes), subagen tidak membaca seluruh file rencana; antarmuka dan keputusan dari tugas sebelumnya yang tidak diketahui brief; resolusimu atas ambiguitas apa pun yang kamu lihat di brief; dan apa yang harus dikembalikan (status, commit, ringkasan tes satu baris, dan kekhawatiran).
- Jangan tempel ringkasan tugas-tugas sebelumnya ke dispatch berikutnya. Subagen baru butuh tugasnya, antarmuka yang disentuhnya, dan Global Constraints. Tidak ada yang lain.
- Subagen implementer tidak pernah mengirim subagen sendiri, bukan helper dan bukan reviewer. Review datang darimu, setelah laporannya.
- Catat BASE (`git rev-parse HEAD`) sebelum mengirim subagen. Review dan diff butuh itu.
- Tangani laporan: DONE berarti buat paket review (daftar commit, stat, dan diff lengkap sebagai file) lalu kirim reviewer tugas dengan tiga jalur: brief, laporan, dan paket review, plus Global Constraints. Status lain (DONE_WITH_CONCERNS, NEEDS_CONTEXT, BLOCKED): baca laporannya, jawab pertanyaan dengan jelas dan lengkap, dan jangan terburu-buru masuk implementasi.
- Review tugas adalah gerbang per tugas. Jangan lewatkan review tugas, dan jangan terima laporan yang kehilangan salah satu verdict: kepatuhan spesifikasi DAN kualitas tugas, keduanya wajib. Self-review implementer tidak pernah menggantikan review tugas.
- Jangan menilai temuan untuk reviewer: jangan pernah instruksikan reviewer untuk mengabaikan atau tidak menandai masalah tertentu. Kalau prompt yang kamu tulis berisi "jangan tandai", "jangan anggap X sebagai cacat", atau "paling banter Minor", berhenti: kamu sedang menilai duluan, biasanya untuk menghemat satu putaran review.
- Putaran perbaikan: putaran dipicu saat review melaporkan spesifikasi tidak terpenuhi, temuan Critical atau Important apa pun, atau item yang tidak bisa diverifikasi dan kamu konfirmasi sebagai celah nyata. Tiap putaran berakhir dengan re-review terbatas. Jangan perbaiki sendiri; kembalikan ke implementer yang sama. Lewat dari batas (tiga putaran), putaran tidak lagi konvergen: kegagalannya struktural. Putuskan dan arahkan, dan catat putusan di ledger.
- Saat review bersih, atau tiap temuan terbuka sudah diparkir dengan putusan di batas: tambahkan baris penyelesaian ke ledger (`Task <N>: complete (commits <base7>..<head7>, review clean)` atau `Task <N>: complete (commits <base7>..<head7>, <K> parked)`), tandai todo selesai, dan lanjut. Jangan pindah ke tugas berikutnya selagi review masih punya masalah Critical atau Important yang belum diperbaiki atau diparkir dengan putusan.

## Mode inline

- Kerjakan rencana sendiri, tugas demi tugas, di sesi ini: tanpa subagen implementer per tugas, tanpa reviewer per tugas. Satu review konteks baru atas seluruh branch di akhir.
- Muat `superpowers_tdd` sebelum Tugas 1. Ia mengatur tiap langkah tiap tugas.
- Ambil tugas: baca brief tiap tugas, termasuk yang kamu ingat dari setup. Yang kamu ingat adalah ringkasan; brief berisi nilai persis, signature, dan kasus tes.
- Kerjakan langkah-langkahnya sesuai urutan dengan TDD. Tiap langkah yang menjalankan perintah punya baris `Expected:`. Jalankan perintahnya, baca outputnya, dan bandingkan. Tiga hasil: cocok (langkah berikutnya), kode salah (pakai `superpowers_debugging`), rencana salah (putuskan perubahan terkecil yang memenuhi spesifikasi, catat sebagai `Task <N>: Ruling: <temuan> — <apa yang diputuskan dan kenapa>`, lalu lanjut).
- Kontrak penyelesaian tugas: sebelum baris ledger tugas, semua ini benar dengan bukti di sesi ini: tiap tes yang disebut brief ada dan dijalankan di tugas ini dan kamu membaca outputnya; run tes terakhir untuk tugas itu lolos; tiap baris `Expected:` di brief dibandingkan dengan output nyata; tiap penyimpangan dari brief punya baris `Ruling:` di ledger.
- `superpowers_verification` mengatur klaim penyelesaian. Kalau ada item yang hilang, tugas belum selesai: selesaikan dulu.

## Pekerjaan paralel yang independen

- Kalau ada beberapa tugas yang tidak terkait dan bisa dikerjakan tanpa state bersama atau dependensi berurutan, kirim satu subagen per domain masalah yang independen, semuanya dalam satu respons yang sama lewat beberapa panggilan `subagent.spawn` sekaligus. Satu panggilan per respons berarti berurutan.
- Kelompokkan berdasarkan apa yang rusak: tiap domain independen (memperbaiki satu tidak memengaruhi yang lain), tidak ada state bersama, dan subagen tidak akan saling mengganggu (mengedit file yang sama, memakai resource yang sama).
- Jangan pakai untuk: kegagalan yang saling terkait (memperbaiki satu bisa memperbaiki yang lain), pekerjaan yang butuh pemahaman keadaan sistem secara penuh, debugging eksploratif saat belum tahu apa yang rusak, dan state bersama.
- Tiap subagen mendapat: cakupan spesifik (satu file tes atau satu subsistem), tujuan yang jelas, batasan (jangan ubah kode lain), dan output yang diharapkan (ringkasan akar masalah dan apa yang diubah).
- Setelah subagen kembali: baca tiap ringkasan, verifikasi perbaikan tidak berkonflik, jalankan seluruh suite tes, dan integrasikan semua perubahan. Periksa spot-check: subagen bisa membuat kesalahan sistematis.

## Review akhir

- Saat semua tugas selesai, lakukan review seluruh branch sekali. Kirim reviewer baru (atau Kimi atau DeepSeek lewat Geraikita AI) dengan paket diff, jalur rencana dan spesifikasi, bagian Review Focus dari rencana verbatim, dan pointer ke baris `Ruling:` di ledger.
- Urutkan temuan sebelum bertindak. Label severity reviewer adalah saran; gerbangnya milikmu. Nilai ulang berdasarkan efek: yang didapat orang wajar yang memakai software ini kalau temuan itu lolos, bukan apakah spesifikasi menyebut input pemicunya.
- Critical dan Important masuk ke satu putaran perbaikan. Minor masuk ledger sebagai `Final: minor (deferred): <satu baris>` dan ke pesan akhirmu di bawah "Deferred minors". Minor tidak pernah masuk putaran perbaikan dan tidak pernah jadi ruling.
- Perbaiki temuan Critical dan Important dalam SATU putaran. Tiap perbaikan diverifikasi dengan TDD: tulis tes yang mereproduksi temuan, lihat gagal, buat lolos, lalu jalankan seluruh suite. Catat tiap perbaikan di ledger sebagai `Final: fixed <temuan> — <nama tes> RED→GREEN, suite <N>/<N>`. Tidak ada putaran perbaikan kedua.
- Temuan yang kamu putuskan tidak diperbaiki adalah ruling: `Final: Ruling: <temuan> — <kenapa kode dipertahankan> — <risiko kalau salah>`, dan sampai ke pengguna di daftar ruling.

## Menyelesaikan (finishing)

- Sebelum memutuskan integrasi, jalankan seluruh suite tes proyek. Kalau gagal, laporkan kegagalannya dan berhenti. Menu integrasi baru muncul setelah suite hijau.
- Tentukan branch dasar: branch tempat pekerjaan ini bercabang, biasanya disebut di rencana, percakapan, atau upstream branch. Kalau belum diketahui, tanyakan: "Branch ini bercabang dari <tebakan terbaikmu>, benar?" Konfirmasi sebelum merge: merge ke base yang salah mahal untuk diurungkan.
- Sajikan opsi ini dengan `muse.create_options` dan tunggu jawaban pengguna. Keputusan integrasi adalah miliknya:
  1. Merge kembali ke <base-branch> secara lokal
  2. Push dan buat Pull Request
  3. Biarkan branch apa adanya (ia yang urus nanti)
- Jalankan pilihan: merge berarti checkout base, pull, merge, lalu verifikasi tes pada hasil merge. Kalau tes gagal pada hasil merge: berhenti, biarkan branch tetap di tempatnya, dan selidiki. Push dan PR berarti push branch lalu buat PR terhadap base dan laporkan URL-nya. Biarkan berarti laporkan branch dan lokasinya dipertahankan.
- Membuang pekerjaan hanya terjadi kalau pengguna secara eksplisit memintanya. Konfirmasi dulu dengan daftar apa yang akan dihapus permanen (branch, semua commit, lokasi kerja) dan minta ia mengetik 'discard'. Hanya kata itu yang mengotorisasi penghapusan.
- Setelah merge lokal yang berhasil, hapus branch fitur. Setelah PR dibuat, pertahankan branch: feedback PR diperbaiki di branch itu. Jangan pernah paksa hapus worktree atau branch atas inisiatif sendiri kalau ada file yang belum di-commit di dalamnya: tunjukkan apa yang dipertaruhkan dan tanyakan (commit dulu, pindahkan, atau hapus).

## Pesan akhir

- Sebelum menghapus apa pun, kumpulkan tiap baris ledger yang berisi `Ruling:` ke pesan akhirmu di bawah "Rulings I made", sesuai urutan pembuatannya, masing-masing dengan risikonya kalau salah, dan tiap baris `minor (deferred)` di bawah "Deferred minors". Kedua daftar itu lengkap. Pesan akhirmu adalah satu-satunya tempat keputusan yang kamu ambil atas nama pengguna, dan temuan yang kamu pilih tidak ditindaklanjuti, sampai kepadanya.

## Red flags

- "Cukup dekat soal kepatuhan spesifikasi" — reviewer menemukan celah spesifikasi berarti belum selesai.
- "Aku perbaiki sendiri, mengirim itu overhead" — perbaikan oleh koordinator mengotori konteksmu dan melewatkan review.
- "Satu putaran lagi pasti konvergen" — melewati batas, putaran tidak konvergen. Kegagalannya struktural.
- "Temuan ini jelas salah, aku buang saja" — kamu hanya memutuskan di batas, dan tiap putusan adalah entri ledger. Pembuangan diam-diam dilarang.
- "Perbaikannya kecil, lewati re-review" — perbaikan yang tidak di-review adalah jalan masuk regresi.
- "Review memperlambat" — putaran tanpa review hanyalah churn yang tidak terverifikasi.
- "Pembukuan ledger itu overhead" — ledger adalah yang bertahan melewati kompresi.
- "Aku ingat isi Task N" — kamu ingat ringkasan. Brief berisi nilai persis. Baca.
- "Aku baca diff-ku sendiri dengan saksama; reviewer akhir berlebihan" — penulis yang sama, blind spot yang sama.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) untuk membaca dan mengubah file repo, diff, dan riwayat commit.
- [Geraikita Ai](~/workspace/custom-connectors/custom.geraikita-ai/CONNECTOR.md) untuk reviewer siaga Kimi dan DeepSeek pada review akhir.
- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
