---
name: youtube-short-subtitle
description: Buat video short vertikal 9:16 (TikTok/Shorts/Reels) dari potongan video YouTube dengan subtitle bersih hasil susunan ulang, hook di atas, latar blur, dan caption tiga versi. Meniru alur Hermes yang hasilnya dipuji pengguna 11-12 Des 2026 (short Ustaz Felix soal alien, subtitle pas). Pakai saat pengguna minta short/clip dari YouTube atau video panjang.
---

# YouTube Short Subtitle (alur Hermes)

Hasil acuan: `~/media-out/kimi_tiktok_short.mp4` (55 dtk, 1080x1920, 9,4 MB).
Kunci kualitasnya bukan render, tapi subtitle: auto-caption YouTube yang kacau
DISUSUN ULANG manual oleh model jadi kalimat bersih yang tetap setia ke kata
yang diucapkan, timing mengikuti napas pembicara, kata kunci dibuat Pop.

## Alur

1. **Pilih potongan.** Dari link + rentang waktu pengguna, atau cari momen paling
   kuat (klaim mengejutkan, punchline di akhir). Target 30-60 detik, akhir di
   punchline, jangan potong di tengah kalimat.
2. **Unduh potongan saja** (hemat, unduhan YouTube dari VM kena throttle
   datacenter ~20 KB/s, jadi jangan unduh video penuh):
   `scripts/download.sh <url> <mulai> <akhir> <dir-kerja>`
   yt-dlp `--download-sections` + `--force-keyframes-at-cuts`, maks 720p.
3. **Ambil teks ucapan.** Urutan: (a) auto-caption YouTube
   (`yt-dlp --write-auto-subs --sub-langs id`), (b) kalau tidak ada/kacau
   total, dengarkan sendiri lewat transkripsi audio klip. Auto-caption hanya
   bahan mentah, JANGAN dibakar apa adanya.
4. **Susun ulang subtitle manual** — ini bagian Hermes-nya:
   - Satu event = satu napas/kalimat, 2-6 detik, maks 2 baris, baris kedua
     pakai `\N`.
   - Rapikan kata pengisi dan pengulangan, tapi jangan mengubah makna atau
     menambah kata yang tidak diucapkan.
   - Kata/frasa kunci (angka, klaim, punchline) huruf besar semua supaya
     kena gaya Pop kuning.
   - Timing mulai tepat saat kata pertama diucapkan, selesai sebelum kalimat
     berikut. Cek dengan memutar klip / gelombang audio kalau ragu.
   - Tulis daftar `(mulai, akhir, teks)` relatif ke awal klip ke file JSON,
     plus satu HOOK 2 baris huruf besar untuk 4,5 detik pertama.
5. **Buat ASS**: `scripts/make_ass.py <lines.json> <out.ass>`
   Gaya persis Hermes: Noto Sans Black, Sub putih 86 outline 7 margin bawah
   330, Pop kuning &H0000E5FF 104, Hook putih 112 outline merah di atas,
   fade 90/140 ms.
6. **Render**: `scripts/render.sh <dir-kerja> <out.mp4>`
   Vertikal 1080x1920, latar = video sama diskala penuh + gblur sigma 42 +
   gelap -0,12, video asli di tengah, subtitle dibakar, loudnorm -14 LUFS,
   fade out audio 2 detik terakhir, x264 crf 21, faststart.
7. **Verifikasi**: ffprobe durasi/resolusi, ekstrak 3 frame (awal/tengah/
   punchline) dan LIHAT sendiri subtitle terbaca dan tidak menutupi wajah.
   Kirim file ke pengguna di chat, bukan cuma path.
8. **Caption**: buat `caption.md` tiga versi hook (penasaran, kontroversial
   ringan, straight) + hashtag, pola caption Hermes di `~/media-out/caption.md`.

## Catatan

- yt-dlp di `~/.local/bin/yt-dlp`, butuh `--js-runtimes node`.
- Unduhan lambat itu throttle datacenter, bukan batas Hermes/Muse; potongan
  pendek mengatasinya.
- Kerja di `~/workspace/...`, jangan /tmp (hilang saat VM ganti).
- Jangan ubah gaya subtitle tanpa pengguna minta; gaya ini yang dia puji.

## Standar baru (perintah pengguna, 12 Des 2026)

- **Timing persis ucapan, bukan perkiraan rata.** Ambil timestamp per kata
  dari auto-caption json3 (`yt-dlp --write-auto-subs --sub-format json3`),
  kurangi offset awal klip, tiap event mulai saat kata pertamanya diucapkan
  dan selesai saat kalimatnya selesai. Verifikasi offset dengan
  silencedetect/RMS klip (jeda hening harus cocok dengan jeda antar kalimat).
  Pecah event yang memuat jeda, tawa, atau selingan pembicara lain.
  Jangan pakai timing bulat berurutan (2,2 / 4,2 / 8,2...) — itu yang
  dikoreksi pengguna.
- **Warna dibedakan per pembicara**, konsisten sepanjang video. Field ke-4
  tiap baris lines.json: `"ustaz"` (putih, Pop kuning untuk kata kunci) atau
  `"pandji"` (cyan terang &H00FFE600, Pop cyan). Untuk video lain: pembicara
  utama putih/kuning, pembicara kedua cyan. Tentukan siapa bicara kapan dari
  konteks + frame video, termasuk selingan pendek ("Iya.").
