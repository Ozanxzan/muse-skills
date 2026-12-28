# SkillSpector — Pemindai Keamanan Skill (NVIDIA)

Gunakan saat memeriksa skill AI (folder berisi `SKILL.md` + skrip) sebelum dipasang, terutama skill dari repo GitHub orang lain. Juga saat pengguna bertanya apakah sebuah skill aman dipasang.

SkillSpector adalah scanner open-source Apache-2.0 dari NVIDIA. Ia memberi skor risiko 0-100 dan rekomendasi SAFE, CAUTION, atau DO NOT INSTALL. Terpasang 25 Nov 2026 (v2.13.7) setelah repo-nya di-scan bersih pakai `repo-malware-scan` — laporan: `~/workspace/repo-scans/skillspector-2026-11-25.md`.

## Cara pakai

CLI: `~/.local/bin/skillspector` (venv di `~/workspace/tools/skillspector/venv`, Python 3.12).

```text
~/.local/bin/skillspector scan <folder-skill> --no-llm --format json --output /tmp/ss-<nama>.json
```

- Selalu pakai `--no-llm` (static scan saja). LLM pass butuh API key provider (OpenAI/Anthropic/NVIDIA) dan mengirim teks skill ke provider itu — jangan aktifkan tanpa izin pengguna.
- `--format json --output` untuk membaca skor dan daftar temuan dengan mudah.
- Exit code: 0 = lolos gate, bukan 0 = DO NOT INSTALL (periksa JSON-nya).
- Jangan pernah menjalankan kode skill yang dicurigai sebelum scan selesai.

## Membaca hasil

- `risk_assessment.score` (0-100), `severity`, `recommendation`, dan daftar `issues` (tiap item: `id`, `severity`, `location.file`, `start_line`, `finding`, `explanation`).
- **Skor adalah filter, bukan vonis.** Skor cepat jenuh: 6 temuan HIGH saja sudah bisa jadi 100/CRITICAL. Verifikasi tiap temuan HIGH/CRITICAL di konteks file-nya sebelum menolak sebuah skill (buka file dan barisnya, baca ~20 baris sekitarnya, jawab: data apa yang dibaca, ke mana dikirim, apakah pengiriman itu dibutuhkan fiturnya).
- Temuan yang benar-benar berbahaya: exfiltrasi kredensial/token ke server luar (E2/P5), download lalu eksekusi kode jarak jauh, reverse shell, secret aktif. Itu alasan menolak.
- **False positive yang sudah terbukti (25 Nov 2026):**
  - Skill keamanan yang *mendeskripsikan* serangan (mis. `repo-malware-scan` milik Muse sendiri) kena skor 57/HIGH/DO_NOT_INSTALL — yang di-flag adalah daftar pola serangan di `SKILL.md` dan regex detektornya sendiri, bukan kode jahat.
  - Skill normal yang punya banyak skrip (mis. `drawio-skill`) kena 100/CRITICAL dengan 52 temuan — 46 MEDIUM + 6 HIGH, 0 CRITICAL — karena skripnya memakai `subprocess`, dynamic import, dan `getattr`, yang semuanya sah untuk fiturnya.
  - Jadi: skor tinggi + tidak ada temuan CRITICAL yang terverifikasi = kemungkinan besar false positive. Skor 100 dengan temuan CRITICAL exfiltrasi yang terverifikasi = tolak.
- Uji validasi 25 Nov 2026: fixture jahat `malicious_skill` (kirim env ke domain luar) ketangkap 100/CRITICAL/DO_NOT_INSTALL — scanner-nya bekerja sebagai tripwire.

## Hubungan dengan repo-malware-scan

- `repo-malware-scan` tetap dipakai dulu untuk repo GitHub (aturan tetap pengguna 23 Nov 2026): Gitleaks + Semgrep + pola rg, laporan di `~/workspace/repo-scans/`.
- SkillSpector dipakai sesudahnya khusus untuk *skill* (folder skill / `SKILL.md`): scan sebelum skill dipasang ke Muse, Hermes, atau OpenCode.
- Jangan kirim secret atau kode privat ke layanan luar saat scanning.

## Batasan

- Static scan tidak menjalankan skill, jadi tidak bisa menilai niat — hanya pola.
- Tanpa LLM pass, penjelasan temuan tidak dikonfirmasi semantik; temuan yang diperdebatkan tidak ditandai khusus di mode ini.
- Butuh Python 3.12+. Venv di home (persisten saat VM diganti); symlink `~/.local/bin/skillspector` juga di home. Jangan andalkan path `/usr/local/bin` (ephemeral).
