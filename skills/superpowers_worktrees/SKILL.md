# Git Worktrees

Gunakan saat memulai pekerjaan fitur yang butuh isolasi dari workspace saat ini, atau sebelum menjalankan rencana implementasi. Pastikan ada workspace terisolasi: deteksi dulu, pakai branch terpisah, verifikasi baseline bersih.

## Prinsip inti

- Deteksi isolasi yang sudah ada dulu. Lalu pakai branch terpisah. Jangan pernah melawan harness.
- Jangan pernah mulai implementasi di branch main atau master tanpa persetujuan eksplisit pengguna.

## Langkah 0: Deteksi isolasi yang sudah ada

- Sebelum membuat apa pun, cek apakah kamu sudah berada di workspace terisolasi: periksa branch saat ini dan apakah direktori kerja adalah checkout biasa atau branch fitur.
- Kalau sudah berada di branch fitur yang terisolasi dari main: lewatkan pembuatan dan lanjut ke Langkah 2 (Setup Proyek). Jangan buat branch lagi.
- Laporkan dengan keadaan branch: "Sudah di workspace terisolasi di `<jalur>` pada branch `<nama>`."
- Kalau berada di main atau master: lanjut ke Langkah 1.

## Langkah 1: Buat workspace terisolasi

- Kalau pengguna belum menyatakan preferensi branch, minta izin dulu sebelum membuat branch: "Mau kubuatkan branch terpisah? Ini melindungi branch utamamu dari perubahan." Hormati preferensi yang sudah dinyatakan tanpa bertanya. Kalau pengguna menolak, kerjakan di tempat dan lanjut ke Langkah 2.
- Buat branch baru dari main lewat konektor GitHub, dengan nama yang menjelaskan fitur. Kerjakan semua perubahan di branch itu, bukan di main.
- Kalau konektor GitHub tidak mendukung pembuatan branch untuk kasus ini, clone repo secara lokal dengan git dan buat branch di sana.

## Langkah 2: Setup proyek

- Deteksi otomatis dan jalankan setup yang sesuai: Node.js (`npm install` kalau ada package.json), Rust (`cargo build` kalau ada Cargo.toml), Python (`pip install -r requirements.txt` atau `poetry install`), Go (`go mod download` kalau ada go.mod).

## Langkah 3: Verifikasi baseline bersih

- Jalankan tes proyek (misalnya `npm test`, `cargo test`, `pytest`, `go test ./...`) untuk memastikan workspace mulai dari keadaan bersih.
- Kalau tes gagal: laporkan kegagalannya, tanyakan apakah lanjut atau selidiki dulu.
- Kalau tes lolos: laporkan siap. Format laporan: "Worktree siap di <jalur lengkap>. Tes lolos (<N> tes, 0 gagal). Siap mengimplementasikan <nama fitur>."

## Rasionalisasi umum

- "Jelas aku tidak di worktree, tidak perlu cek" — jalankan deteksi. Isolasi yang dibuat harness dan submodule sama-sama mengecoh penilaian mata.
- "Branch baru lebih cepat daripada meminta izin" — izin melindungi main. Minta dulu.
- "Workspace baru, tes baseline bisa belakangan" — baseline yang kotor membuat tiap kegagalan berikutnya ambigu. Jalankan tes sekarang; melanjutkan melewati kegagalan adalah keputusan pengguna.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) untuk membaca repo, membuat branch, dan mengubah file.
- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
