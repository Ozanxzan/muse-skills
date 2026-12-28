---
name: porting-rust-batch
description: Porting bertahap aplikasi JS/Vue ke Rust batch demi batch dengan agen paralel, parity tests dari test JS asli, verifikasi cargo dan CI, commit dan push tiap batch. Gunakan saat pengguna meminta porting ke Rust, melanjutkan batch porting, atau mengubah repo menjadi full Rust.
---

# Porting Rust Batch

Cara kerja terbukti di OpenTubeX-Rust (22 Des 2026): 29 modul jam 05.51 menjadi 412 modul jam 08.52 dengan 1 koordinator dan 5 pekerja paralel.

## Urutan fase

1. Analisa dulu: inventaris file/baris, arsitektur, test, CI, lisensi, risiko. Tulis rencana migrasi di repo (mis. RUST-MIGRATION.md) dengan target dan definisi selesai tiap fase.
2. Fondasi: workspace Rust, crate core, CI path-filtered, satu modul murni pertama dengan parity tests. Push ke branch khusus, jangan timpa branch utama.
3. Logika murni batch demi batch: modul tanpa dependensi UI/jaringan dulu.
4. Storage/database, lalu networking/API.
5. Shell desktop (Tauri 2) dan renderer (Leptos/WASM) menggantikan komponen UI lama satu per satu.
6. Player/extractor/token: jangan paksa murni Rust. Satu jembatan JS tipis terdokumentasi untuk library yang berubah mengikuti layanan luar (Shaka, youtubei.js, BotGuard); semua logika sekelilingnya Rust. Keputusan ini dicatat di rencana migrasi.
7. Gerbang verifikasi browser (perintah pengguna 22 Des 2026): fase renderer/web tidak selesai hanya dengan cargo hijau atau cek endpoint. Build web Leptos/WASM wajib dibuka dan diuji di browser sungguhan, termasuk tampilan mobile dan jembatan player JS, sebelum domain produksi (mis. yt.nazuaf.com di Cloudflare Pages) diarahkan ke build Rust baru.

## Cara batch

- Satu koordinator, 8-10 pekerja paralel per batch (perintah pengguna 23 Des 2026 09.37 MYT), dibagi scope file/bidang yang tidak tumpang tindih dan dipecah lebih kecil supaya tidak tabrakan file (mis. rentang huruf a-d, e-i, j-n, o-s, t-z untuk modul murni, atau satu file/bidang per pekerja untuk wiring).
- Brief tiap pekerja scope-locked: kerjakan hanya brief ini, jangan ubah file bersama (lib.rs) dan jangan commit; koordinator yang menggabungkan, commit, dan push. Satu run per repo.
- Tiap modul: baca sumber JS dan test JS aslinya, tulis Rust tanpa dependensi baru bila bisa, header sumber dan batas caller di file, parity tests meniru test JS termasuk kasus tepi.
- Kandidat yang ternyata bukan logika murni diganti kandidat lain, dicatat alasannya.
- Verifikasi tiap batch: cargo fmt --check, cargo clippy --all-targets -- -D warnings, cargo test semua lolos. Lalu commit, push, dan cek CI GitHub benar-benar hijau; lokal hijau belum berarti CI hijau (pelajaran 22 Des 2026, CI merah di semua push awal).
- Laporkan hanya saat batch selesai atau ada penghalang yang butuh keputusan pengguna: commit, jumlah modul, jumlah test, sisa fase. Jangan klaim full Rust sebelum parity terbukti per platform.
- Token repo terpisah per organisasi, jangan ganti token lama, jangan tampilkan token.

## Context7 untuk API library luar (perintah pengguna 22 Des 2026)

- Sebelum menulis kode yang memakai library/framework/SDK/API luar, dan sebelum menyatakan fakta soal API, opsi, default, limit, atau versinya, cek Context7 dulu lewat konektor `custom.context7`. Baca `~/workspace/custom-connectors/custom.context7/CONNECTOR.md` sebelum memakai helper-nya.
- Pakai `search-docs` di `~/workspace/custom-connectors/custom.context7/bin/rest.py` untuk pencarian satu panggilan, atau `resolve-library-id` lalu `query-docs` di `~/workspace/custom-connectors/custom.context7/bin/client.py` bila sumber/versi harus dipilih persis. Sertakan `version` bila project mengunci versi. Maks 3 panggilan per pertanyaan, pakai ulang ID dan hasil yang sudah diambil.
- ID Context7 yang sudah terverifikasi 22 Des 2026 untuk OpenTubeX-Rust: Leptos `/leptos-rs/leptos` dan bukunya `/leptos-rs/book`, Tauri `/tauri-apps/tauri`, plugin Tauri `/tauri-apps/plugins-workspace`, Shaka Player `/shaka-project/shaka-player`. Untuk youtubei.js hasil resolve mengarah ke library lain (`/websites/suspiciouslookingowl_github_io_youtubei`), jangan pakai ID itu; pakai repo `LuanRT/YouTube.js` langsung di tool kode atau petunjuk library di `search-docs`.
- Tool kode Context7 (`grep-code`, `glob-code`, `read-code`, `find-symbol`, `diff-code`) untuk memeriksa source library publik pada versi tertentu, `get-upgrade-guide` untuk migrasi versi, `fetch-page` untuk halaman dokumentasi yang belum terindeks.
- Batch logika murni tanpa dependensi luar tidak perlu Context7. Aturan ini berlaku mulai fase storage, networking, shell Tauri, renderer Leptos, dan jembatan player/extractor, termasuk saat memilih crate baru. Tulis aturan ini di brief tiap pekerja yang menyentuh API library luar.
- Tool tulis Context7 (`refresh-library`, `add-*`, `submit-docs-feedback`) hanya atas perintah pengguna.

## Aturan tetap pengguna yang berlaku

Ponytail full, Superpowers, RTK path lengkap untuk output panjang, anti-slop, memori dan skill relevan sebelum kerja, scan repo orang lain sebelum dipakai, backup kode maksimal 10 per project.
