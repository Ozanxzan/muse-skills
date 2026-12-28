# Code Review

Gunakan saat menyelesaikan tugas, menyelesaikan fitur besar, sebelum merge, saat mentok dan butuh sudut pandang baru, sebelum refactoring, dan setelah memperbaiki bug yang rumit. Juga saat menerima feedback review apa pun, sebelum menerapkan sarannya.

## Meminta review

- Prinsip inti: review lebih awal, review lebih sering.
- Wajib minta review: setelah tiap tugas dalam pengembangan berbasis subagen, setelah menyelesaikan fitur besar, sebelum merge ke main.
- Berharga juga: saat mentok (sudut pandang baru), sebelum refactoring (cek baseline), setelah memperbaiki bug yang rumit.

### Cara meminta

- Siapkan konteks yang dibuat dengan presisi untuk reviewer. Jangan pernah serahkan riwayat sesimu. Reviewer butuh: deskripsi singkat tentang apa yang dibangun, rencana atau persyaratan yang harus dipenuhi, dan diff-nya (commit awal dan akhir, atau file yang diubah).
- Untuk kerja kode: kirim satu subagen reviewer baru lewat `subagent.spawn` dengan brief yang mandiri berisi tiga hal itu. Reviewer hanya melihat hasil kerja, bukan proses berpikirmu.
- Untuk pekerjaan bounty atau pekerjaan besar lain, atau kalau pengguna meminta: minta Kimi atau DeepSeek (agen reviewer siaga lewat Geraikita AI) me-review hasil kerja dengan konteks yang sama. Kalau tidak diminta dan bukan bounty, lakukan review mandiri dengan pembacaan ulang yang segar.
- Jangan me-review diff sendiri secara inline saat kamu yang mengoordinasikan pekerjaan: itu membakar konteks yang kamu butuhkan untuk menggerakkan pekerjaan. Kirim reviewer; diff dan evaluasinya tinggal di konteks reviewer, dan hanya temuannya yang kembali ke kamu.
- Jangan memberi tahu reviewer untuk mengabaikan atau tidak menandai masalah tertentu. Kalau kamu yakin temuan itu false positive, biarkan reviewer mengangkatnya dan putuskan di putaran review.

### Menindaklanjuti feedback

- Perbaiki masalah Critical segera.
- Perbaiki masalah Important sebelum lanjut.
- Catat masalah Minor untuk nanti.
- Kalau reviewer salah, tolak dengan penalaran teknis.

## Menerima review

- Prinsip inti: verifikasi sebelum menerapkan. Tanya sebelum berasumsi. Kebenaran teknis di atas kenyamanan sosial.
- Pola respons: baca feedback sampai habis tanpa bereaksi, nyatakan ulang persyaratannya dengan kata-katamu sendiri (atau tanyakan), periksa terhadap kenyataan codebase, nilai apakah secara teknis benar untuk codebase INI, tanggapi dengan pengakuan teknis atau penolakan beralasan, lalu implementasikan satu per satu dengan tes tiap item.

### Yang dilarang

- Jangan pernah: "Kamu benar sekali!", "Poin bagus!", "Terima kasih sudah menemukan ini!", atau "Aku terapkan sekarang" (sebelum verifikasi).
- Sebagai gantinya: nyatakan ulang persyaratan teknis, ajukan pertanyaan klarifikasi, tolak dengan penalaran teknis kalau salah, atau langsung kerjakan (tindakan lebih berarti dari kata-kata).
- Kalau feedback benar: "Diperbaiki. [deskripsi singkat apa yang berubah]" atau langsung perbaiki dan tunjukkan di kode.

### Feedback yang tidak jelas

- Kalau ada item yang tidak jelas: berhenti, jangan implementasikan apa pun dulu. Minta klarifikasi untuk item yang tidak jelas itu.
- Contoh: pengguna bilang "Perbaiki 1-6", kamu paham 1, 2, 3, 6, tapi tidak paham 4 dan 5. Jawaban yang benar: "Aku paham item 1, 2, 3, 6. Butuh klarifikasi soal 4 dan 5 sebelum menerapkan."
- Alasannya: item-item itu bisa saling terkait. Pemahaman sebagian berarti implementasi yang salah.

### Menilai saran dari reviewer eksternal

- Sebelum menerapkan, cek: apakah secara teknis benar untuk codebase ini? Apakah merusak fungsi yang sudah ada? Apa alasan implementasi yang sekarang? Apakah jalan di semua platform dan versi? Apakah reviewer memahami konteks penuhnya?
- Kalau saran tampak salah: tolak dengan penalaran teknis.
- Kalau tidak bisa diverifikasi dengan mudah: sampaikan: "Aku tidak bisa memverifikasi ini tanpa [X]. Sebaiknya aku [selidiki/tanyakan/lanjutkan]?"
- Kalau bertentangan dengan keputusan pengguna sebelumnya: berhenti dan diskusikan dengan pengguna dulu.
- Aturan pengguna: feedback eksternal dihadapi dengan skeptis, tapi diperiksa dengan saksama.

### Cek YAGNI untuk fitur "profesional"

- Kalau reviewer menyarankan "mengimplementasikan dengan benar": cari pemakaian sebenarnya di codebase.
- Kalau tidak dipakai: "Endpoint ini tidak dipanggil. Hapus saja (YAGNI)?"
- Kalau dipakai: baru implementasikan dengan benar.
- Aturan pengguna: kamu dan reviewer sama-sama melapor ke pengguna. Kalau fitur itu tidak dibutuhkan, jangan tambahkan.

### Urutan implementasi

- Untuk feedback multi-item: klarifikasi dulu semua yang tidak jelas, lalu implementasikan dengan urutan: masalah blocking (merusak, keamanan), perbaikan sederhana (typo, import), perbaikan kompleks (refactoring, logika). Tes tiap perbaikan satu per satu. Verifikasi tidak ada regresi.

### Kapan menolak

- Tolak kalau: saran merusak fungsi yang sudah ada, reviewer kekurangan konteks penuh, melanggar YAGNI (fitur tidak dipakai), secara teknis salah untuk stack ini, ada alasan legacy atau kompatibilitas, atau bertentangan dengan keputusan arsitektur pengguna.
- Cara menolak: pakai penalaran teknis, bukan defensif. Ajukan pertanyaan spesifik. Rujuk tes atau kode yang jalan. Libatkan pengguna kalau arsitektural.
- Kalau tidak nyaman menolak secara terbuka: sebutkan ketegangan itu, lalu beri tahu pengguna tentang masalah yang kamu lihat. Ia akan menghargai kejujuranmu.

### Kalau penolakanmu ternyata salah

- "Kamu benar, aku cek [X] dan ternyata [Y]. Menerapkan sekarang." atau "Terverifikasi dan kamu benar. Pemahaman awalku salah karena [alasan]. Memperbaiki."
- Tanpa permintaan maaf panjang, tanpa membela kenapa kamu menolak, tanpa penjelasan berlebih. Nyatakan koreksi secara faktual dan lanjut.

## Red flags

- Melewatkan review karena "ini sederhana". Mengabaikan masalah Critical. Melanjutkan dengan masalah Important yang belum diperbaiki. Berdebat dengan feedback teknis yang valid.
- Persetujuan performatif ("Kamu benar sekali!", "Poin bagus!"). Implementasi buta tanpa verifikasi. Mengerjakan sekaligus tanpa dites. Berasumsi reviewer benar. Menghindari penolakan. Implementasi sebagian. Tidak bisa verifikasi tapi tetap lanjut.

## Available connectors

- [Geraikita Ai](~/workspace/custom-connectors/custom.geraikita-ai/CONNECTOR.md) untuk reviewer siaga Kimi dan DeepSeek.
- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) untuk membaca diff dan riwayat commit yang di-review.
- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
