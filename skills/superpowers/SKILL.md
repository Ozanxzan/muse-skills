# Superpowers

Gunakan skill ini setiap kali pengguna meminta membangun, membuat, memperbaiki, atau merencanakan sesuatu yang baru. Baca skill superpowers yang relevan sebelum menjawab atau bertindak, termasuk sebelum bertanya klarifikasi.

## Aturan utama

- Kalau ada skill superpowers yang cocok dengan tugasmu, pakai skill itu. Jangan mencari alasan untuk melewatkannya.
- Skill proses didahulukan: skill yang menentukan pendekatan (brainstorming, debugging, rencana) dipakai dulu, baru skill pelaksanaan yang mengerjakannya.
- Subagen yang dikirim untuk satu tugas spesifik mengabaikan skill ini dan hanya mengikuti brief tugasnya.
- Instruksi pengguna mengalahkan skill. Skill mengalahkan perilaku default. Lewati alur skill hanya kalau pengguna secara eksplisit memintanya.

## Alur kerja

- Pengguna minta membangun sesuatu yang baru: pakai `superpowers_brainstorming` dulu. Pahami apa yang diinginkan dan kenapa, mainkan kembali pemahamanmu untuk dikoreksi, tulis desain singkat, minta persetujuan, baru lanjut ke rencana.
- Pengguna melaporkan bug, kegagalan tes, atau perilaku yang tidak diharapkan: pakai `superpowers_debugging` dulu. Cari akar masalah sebelum mengusulkan perbaikan apa pun.
- Ada desain atau spesifikasi untuk tugas multi-langkah: pakai `superpowers_writing_plans` sebelum menyentuh kode atau konten.
- Menjalankan rencana: pakai `superpowers_subagents` (satu subagen per tugas, review tiap tugas) atau kerjakan sendiri langkah demi langkah dengan `superpowers_tdd`.
- Meminta atau menerima review: pakai `superpowers_code_review`.
- Kerja di repo: pakai `superpowers_worktrees` untuk isolasi di branch terpisah.
- Sebelum mengaku selesai, lolos, atau berhasil: pakai `superpowers_verification`. Bukti dulu, klaim kemudian.

## Red flags

Tanda kamu sedang merasionalisasi untuk melewatkan skill:

- "Ini cuma pertanyaan sederhana" — pertanyaan adalah tugas. Cek skill dulu.
- "Aku butuh konteks dulu" — cek skill sebelum bertanya klarifikasi.
- "Lihat file atau kode dulu" — skill yang mengatur cara melihatnya.
- "Skill ini berlebihan" — hal sederhana cepat jadi rumit. Pakai saja.
- "Kerjakan satu hal dulu" — cek sebelum bertindak apa pun.
- "Aku ingat isi skill ini" — skill berubah. Baca versi terbarunya.
- "Ini bukan tugas" — tindakan adalah tugas. Cek skill dulu.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) untuk kerja repo: membaca file, membuat branch, dan mengubah file lewat konektor.
- [Geraikita Ai](~/workspace/custom-connectors/custom.geraikita-ai/CONNECTOR.md) untuk reviewer siaga Kimi dan DeepSeek saat review diminta.
- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
