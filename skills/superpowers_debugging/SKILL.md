# Systematic Debugging

Gunakan saat menemukan bug, kegagalan tes, atau perilaku yang tidak diharapkan apa pun, sebelum mengusulkan perbaikan. Pakai terutama saat tertekan waktu, saat "satu perbaikan cepat" terlihat jelas, saat sudah mencoba beberapa perbaikan, atau saat perbaikan sebelumnya tidak jalan.

## Hukum besi

- Tidak ada perbaikan tanpa investigasi akar masalah dulu.
- Kalau kamu belum menyelesaikan Fase 1, kamu belum boleh mengusulkan perbaikan.

## Fase 1: Investigasi akar masalah

- Baca pesan error dengan saksama. Jangan lewati error atau warning. Pesan itu sering berisi solusi persisnya. Baca stack trace sampai habis. Catat nomor baris, jalur file, dan kode error.
- Reproduksi dengan konsisten. Bisakah kamu memicunya dengan andal? Apa langkah persisnya? Apakah terjadi setiap kali? Kalau tidak bisa direproduksi, kumpulkan lebih banyak data. Jangan menebak.
- Cek perubahan terbaru. Apa yang berubah yang bisa menyebabkan ini? Diff git, commit terbaru, dependensi baru, perubahan konfigurasi, perbedaan lingkungan.
- Di sistem multi-komponen (misalnya CI ke build ke signing, atau API ke service ke database): sebelum mengusulkan perbaikan, tambahkan instrumentasi diagnostik di tiap batas komponen. Catat data apa yang masuk dan keluar dari tiap komponen, verifikasi penyebaran environment dan konfigurasi, dan cek state di tiap lapisan. Jalankan sekali untuk mengumpulkan bukti yang menunjukkan di mana rusaknya, lalu analisis bukti itu untuk mengidentifikasi komponen yang gagal, baru selidiki komponen itu.
- Lacak alur data. Saat error berada jauh di dalam call stack, lacak mundur: dari mana nilai yang salah berasal? Apa yang memanggil ini dengan nilai yang salah? Terus lacak ke atas sampai menemukan sumbernya. Perbaiki di sumber, bukan di gejala.

## Fase 2: Analisis pola

- Cari contoh yang jalan. Temukan kode serupa yang bekerja di codebase yang sama. Apa yang bekerja dan mirip dengan yang rusak?
- Bandingkan dengan referensi. Kalau mengimplementasikan pola, baca implementasi referensinya sampai habis. Jangan membaca sekilas. Pahami polanya sepenuhnya sebelum menerapkannya.
- Identifikasi perbedaan. Apa yang berbeda antara yang jalan dan yang rusak? Daftarkan semua perbedaan, sekecil apa pun. Jangan berasumsi "itu tidak mungkin berpengaruh".
- Pahami dependensi. Komponen lain apa yang dibutuhkan ini? Pengaturan, konfigurasi, dan environment apa? Asumsi apa yang dibuatnya?

## Fase 3: Hipotesis dan pengujian

- Bentuk satu hipotesis. Nyatakan dengan jelas: "Aku pikir X adalah akar masalah karena Y." Tuliskan. Spesifik, bukan samar.
- Uji dengan minimal. Buat perubahan sekecil mungkin untuk menguji hipotesis. Satu variabel sekali jalan. Jangan perbaiki banyak hal sekaligus.
- Verifikasi sebelum lanjut. Berhasil? Lanjut ke Fase 4. Tidak berhasil? Bentuk hipotesis BARU. Jangan menumpuk perbaikan di atasnya.
- Kalau tidak tahu, katakan "Aku tidak paham X". Jangan berpura-pura tahu. Minta bantuan. Riset lebih lanjut.

## Fase 4: Implementasi

- Buat tes yang gagal dulu. Reproduksi paling sederhana. Tes otomatis kalau bisa, skrip tes sekali pakai kalau tidak ada framework. Wajib ada sebelum memperbaiki. Pakai `superpowers_tdd` untuk menulis tes yang gagal dengan benar.
- Implementasikan satu perbaikan. Tangani akar masalah yang teridentifikasi. Satu perubahan sekali jalan. Tanpa perbaikan "selagi di sini" dan tanpa refactoring yang dibundel.
- Verifikasi perbaikan. Tes lolos sekarang? Tidak ada tes lain yang rusak? Masalahnya benar-benar selesai? Pakai `superpowers_verification` sebelum mengaku berhasil.
- Kalau perbaikan tidak jalan: berhenti. Hitung: sudah berapa perbaikan yang dicoba? Kalau kurang dari 3: kembali ke Fase 1, analisis ulang dengan informasi baru. Kalau sudah 3 atau lebih: berhenti dan pertanyakan arsitekturnya (di bawah). Jangan mencoba perbaikan keempat tanpa diskusi arsitektur.
- Kalau 3 perbaikan atau lebih gagal, itu tanda masalah arsitektur: tiap perbaikan mengungkap state bersama atau coupling baru di tempat berbeda, perbaikan butuh "refactoring besar" untuk diterapkan, tiap perbaikan menciptakan gejala baru di tempat lain. Berhenti dan pertanyakan hal mendasar: apakah pola ini memang sehat? Apakah kita bertahan hanya karena inersia? Haruskah refactor arsitektur daripada terus memperbaiki gejala? Diskusikan dengan pengguna sebelum mencoba perbaikan lagi. Ini bukan hipotesis yang gagal, ini arsitektur yang salah.

## Kalau proses mengungkap "tidak ada akar masalah"

- Kalau investigasi sistematis menunjukkan masalah ini benar-benar lingkungan, tergantung timing, atau eksternal: kamu sudah menyelesaikan proses. Dokumentasikan apa yang diselidiki. Terapkan penanganan yang sesuai (retry, timeout, pesan error). Tambahkan monitoring atau logging untuk investigasi berikutnya.
- Tapi 95 persen kasus "tidak ada akar masalah" adalah investigasi yang belum lengkap.

## Red flags

- "Perbaiki cepat dulu, selidiki belakangan." "Coba ubah X dan lihat hasilnya." "Tambahkan beberapa perubahan, jalankan tes." "Lewati tesnya, aku verifikasi manual." "Mungkin X, perbaiki itu saja." "Aku belum sepenuhnya paham tapi ini mungkin jalan." "Polanya bilang X tapi aku adaptasi dengan caraku." "Ini masalah utamanya: [daftar perbaikan tanpa investigasi]." Mengusulkan solusi sebelum melacak alur data. "Satu percobaan perbaikan lagi" (saat sudah mencoba 2 atau lebih). Tiap perbaikan mengungkap masalah baru di tempat berbeda.
- Semua ini berarti: berhenti. Kembali ke Fase 1.

## Sinyal pengguna bahwa kamu salah jalan

- "Itu tidak terjadi?" — kamu berasumsi tanpa memverifikasi.
- "Apakah itu akan menunjukkan...?" — kamu seharusnya menambah pengumpulan bukti.
- "Berhenti menebak" — kamu mengusulkan perbaikan tanpa memahami.
- "Pikirkan ini matang-matang" — pertanyakan hal mendasar, bukan cuma gejala.
- "Kita mentok?" — pendekatanmu tidak jalan.
- Kalau melihat ini, berhenti. Kembali ke Fase 1.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) untuk membaca kode, diff, dan riwayat commit saat investigasi.
- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
