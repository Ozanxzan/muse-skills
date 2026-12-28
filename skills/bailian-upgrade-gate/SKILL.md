---
name: bailian-upgrade-gate
description: "Gunakan saat mengganti atau meng-upgrade skill atau tool yang sudah terpasang dan bekerja, saat menilai apakah versi baru benar-benar lebih baik dari versi lama, atau saat memutuskan simpan versus rollback sesudah upgrade."
---

# Bailian Upgrade Gate (versi ringan Muse)

Adaptasi metode Bailian dari Jonnyhlkw/muse-skill-fusion (MIT), di-scan 14 Des 2026, laporan `~/workspace/repo-scans/muse-skill-fusion-2026-12-14.md`. Skrip `merge_gate.py` aslinya sengaja tidak disalin: ia menjalankan kode target dan perintah shell tanpa sandbox. Gerbang keamanan di sini memakai skill yang sudah ada, `repo-malware-scan` dan `skillspector`.

Satu kalimat: **yang lama dipertahankan, bungkus jangan ganti, simpan hanya bila terbukti lebih baik, rollback bila tidak menang.**

Bukan untuk: memasang skill/tool yang benar-benar baru tanpa pendahulu (cukup scan keamanan), perbaikan bug kecil, atau refactor murni tanpa perubahan perilaku.

## Alur

### 1. Preregistrasi, sebelum menyentuh versi baru

Tulis dulu, sebelum pengujian apa pun:

- Celah yang mau ditutup, satu kalimat yang bisa diverifikasi. Tidak ada celah nyata, tidak ada upgrade.
- Tugas nyata untuk uji kemampuan, kasus lama untuk uji regresi, dan metrik utama perbandingan (keberhasilan, waktu, biaya token, cakupan) beserta toleransi penurunan dan lantai derau tiap metrik.
- Rencana pasangan uji: satuan pasangan dan jumlahnya. Klaim "lebih baik" butuh minimal 8 pasangan; di bawah itu hanya laporkan angka deskriptif dan sebut buktinya belum cukup untuk vonis menang.
- Kriteria masa observasi sesudah simpan: metrik yang dipantau, lama jendela, batas gagal yang memicu usulan rollback.

Kriteria yang ditulis sesudah melihat hasil uji adalah kecurangan. Dilarang.

### 2. Gerbang keamanan

- Repo orang lain: scan `repo-malware-scan` dulu, lalu `skillspector --no-llm` untuk folder skill. Temuan HIGH/CRITICAL diverifikasi konteksnya sebelum menolak; skor SkillSpector adalah triase, bukan vonis.
- Periksa lisensi, aktivitas terakhir, kebutuhan akun/berbayar, dan ke mana data dikirim. Klaim README dan benchmark vendor adalah laporan sendiri, bukan bukti.
- Jangan menjalankan kode kandidat sebelum scan selesai. Kode tak tepercaya tidak dijalankan di mesin yang memegang kredensial hanya karena dibungkus subprocess; itu bukan sandbox.

### 3. Staging terpisah, versi lama utuh

- Versi baru hanya masuk folder staging atau salinan nonaktif. Dilarang menimpa versi terpasang.
- Cadangkan versi lama utuh dengan nama bertanggal, catat lokasi dan versinya. Tanpa cadangan, tidak mulai.
- Instalasi terisolasi: venv sendiri untuk Python, `--ignore-scripts` untuk npm. Smoke test minimal satu panggilan nyata; gagal sekali, berhenti dan laporkan titik macetnya, jangan retry cara yang sama.

### 4. Uji tiga lapis

1. **Kemampuan**: tugas nyata dari preregistrasi, bukan soal sintetis saja. Output mencapai standar yang ditulis di langkah 1.
2. **Regresi**: semua kasus lama tetap lolos. Satu kasus lama merah berarti regresi, berhenti di sini.
3. **Perbandingan berpasangan**: tugas yang sama dijalankan versi lama dan baru. Versi baru menang hanya bila tidak ada metrik yang jatuh melewati toleransi dan minimal satu metrik unggul melewati lantai derau. Seri berarti rollback, kecuali tambahan murni tanpa regresi dan tanpa biaya naik, yang boleh disimpan dengan label "tambahan, bukan kemenangan".

Bukti ditulis sebagai perintah dan output nyata, bukan kata "sudah dites". Bukti dari tes yang hasilnya berubah-ubah antar run (flaky) tidak boleh masuk penilaian; stabilkan atau isolasi dulu. Penilaian oleh juri model tunggal tanpa kalibrasi ditandai "belum terkalibrasi" dan tidak cukup untuk vonis menang.

### 5. Latihan rollback, sebelum simpan

Rollback bukan soal punya cadangan. Di staging, benar-benar lakukan: pasang keadaan baru, jalankan smoke test, pulihkan cadangan dengan cara yang sama seperti rollback sungguhan, verifikasi perilaku lama kembali dan sisa versi baru hilang, catat waktunya. Latihan gagal berarti rencana rollback tidak layak, versi baru tidak boleh disimpan.

### 6. Keputusan, observasi, catatan

- Laporkan ke pengguna: hasil tiga lapis uji, angka perbandingan, hasil latihan rollback, dan rekomendasi simpan atau rollback. Keputusan simpan adalah milik pengguna.
- Sesudah simpan, versi lama tetap disimpan sampai masa observasi preregistrasi selesai tanpa regresi. Penghapusan versi lama butuh persetujuan pengguna lagi.
- Selama observasi, metrik yang gagal mencapai batas preregistrasi berarti usulkan rollback ke pengguna dengan buktinya. **Tidak ada rollback otomatis**; yang otomatis hanya pemantauan dan laporan.
- Catat di memori atau laporan: versi lama dan baru, commit atau versi kandidat, hasil uji, lokasi cadangan, dan tanggal akhir observasi. Rollback yang terjadi dicatat alasannya; rollback adalah hasil normal, menyembunyikannya yang dilarang.

## Definisi "terbukti lebih baik"

Lima-limanya harus terpenuhi:

1. Kemampuan mencapai standar preregistrasi pada tugas nyata.
2. Regresi nol pada kasus lama.
3. Menang perbandingan berpasangan sesuai aturan langkah 4, dengan jumlah pasangan yang cukup.
4. Biaya (token, waktu, permukaan perawatan) di dalam toleransi, atau kenaikannya tertutup keuntungan yang ditulis angkanya.
5. Lolos gerbang keamanan, dan tujuan data kandidat jelas.

## Rasionalisasi yang harus ditolak

| Dalih | Jawaban |
|---|---|
| "README-nya bilang jauh lebih bagus" | Itu klaim, bukan bukti. Uji berpasangan yang menentukan. |
| "Pengguna buru-buru, langsung ganti saja" | Buru-buru adalah alasan staging dan cadangan, bukan alasan melewatkannya. |
| "Hapus yang lama biar bersih" | Versi lama adalah jalur rollback. Hapus hanya sesudah observasi dan persetujuan pengguna. |
| "Sudah dites, aman" | Tunjukkan perintah dan outputnya, atau anggap belum dites. |
| "Seri saja, simpan yang baru" | Seri berarti rollback, kecuali tambahan murni berlabel jelas. |
| "Nanti kalau regresi tinggal install ulang" | Itu rollback yang belum dilatih. Latih dulu di langkah 5. |
| "Kriterianya disesuaikan saja dengan hasil" | Kriteria ditulis sebelum uji. Menggesernya sesudah hasil keluar membatalkan penilaian. |

## Red flags

- Menimpa versi terpasang sebelum uji selesai.
- Menghapus versi lama sebelum masa observasi berakhir.
- Vonis "lebih baik" dari kurang dari 8 pasangan, dari satu juri tak terkalibrasi, atau dari tes flaky.
- Menjalankan kode kandidat tak tepercaya dengan alasan "sudah di subprocess".
- Rollback otomatis tanpa keputusan pengguna.
- Upgrade tanpa celah nyata yang tertulis.
