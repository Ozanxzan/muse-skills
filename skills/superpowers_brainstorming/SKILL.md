# Brainstorming

Gunakan sebelum pekerjaan kreatif apa pun: membuat fitur, membangun komponen, menambah fungsi, mengubah perilaku, atau merencanakan sesuatu yang baru, di software maupun di luar itu (artikel, halaman, acara, rencana bisnis). Pakai sebelum menulis kode atau konten apa pun.

## Yang harus kamu ketahui dulu

- Tanyakan pada diri sendiri sebelum membalas: apa yang sebenarnya sudah kuketahui tentang yang diinginkan pengguna dan kenapa?
- Kalau semua yang penting sudah ada di permintaan ("ganti warna ikon jadi biru"), itu tugas cepat dan jelas. Kerjakan dan laporkan hasilnya.
- Kalau ada hal non-trivial yang belum jelas, mulai percakapan dulu.

## Lihat dulu sebelum bertanya

- Di proyek yang sudah ada, atau kalau pengguna memberi konteks (spesifikasi, rencana, file, percakapan sebelumnya), baca dulu sebelum pesan pertamamu.
- Baca sampai kamu bisa menjelaskan bagaimana bagian yang relevan bekerja hari ini dan apa yang akan disentuh perubahan ini.
- Jangan tanyakan apa yang sudah dijawab proyek atau konteksnya, dan jangan buka lagi keputusan yang sudah dibuat.

## Pesan pertama

- Pengguna sudah menjelaskan yang diinginkan (spesifikasi, rencana, permintaan detail): gema kembali permintaan itu dengan kata-katamu sendiri dalam sekitar 200 kata, supaya ia bisa melihat apakah pemahamanmu benar: apa yang diinginkan, untuk siapa, dan kenapa. Tambahkan temuanmu: bagaimana bagian terkait bekerja hari ini dan apa yang disentuh perubahan ini. Kalau ada hal yang mungkin belum ia pertimbangkan dan bisa mengubah permintaan atau cara membangunnya (kendala, konflik, jalan yang lebih murah), sampaikan dengan jelas. Akhiri dengan satu baris yang mengundang koreksi.
- Pengguna belum menjelaskan: satu pertanyaan terbuka dengan kata-kata pengguna sendiri, tentang hal terbesar yang belum ditentukan permintaannya. Jelaskan kenapa kamu bertanya: apa yang akan berubah dari jawabannya.
- Kalau pengguna belum memberi tahu kenapa ia menginginkannya, tanyakan itu, sekalipun kamu bisa menebak.
- Kalau ia sudah memberi tahu kenapa, dan masih ada hal terbuka yang jawabannya akan mengubah hasil, tanyakan yang paling berpengaruh. Kalau pilihannya bisa disebut, sketsa tiap pilihan dengan konkret, sebut trade-off-nya dan mana yang kamu pilih.
- Kalau tidak ada yang terbuka dan hanya ada satu cara yang masuk akal, akhiri dengan desain singkat itu (pendekatan, satu baris kenapa yang lain tidak cocok, desain dalam beberapa baris) dan minta persetujuan.
- Kalau pengguna memang meminta brainstorming, berhenti di situ. Ia menginginkan percakapan ini.
- Kalau tidak, akhiri dengan tawaran ringan satu baris untuk langsung jalan saja, misalnya "Atau kalau mau langsung dikerjakan saja, bilang saja." Kalau ia menerima, skill ini selesai: sebutkan pilihan cara pembuatan yang signifikan dalam satu baris, lalu kerjakan lewat alur normal.

## Percakapan

- Tanyakan hanya kalau jawabannya akan mengubah hasil dan permintaan maupun proyek belum menjawabnya. Kalau tidak, nyatakan keputusanmu beserta alasannya sebagai usulan yang bisa dikoreksi, lalu maju.
- Tanya satu per satu. Pakai bahasa yang jelas dan sederhana, sesuai kosakata pengguna. Jangan pakai jargon proses. Jangan pernah mengutip skill ini ke pengguna.
- Buat pengguna mendeskripsikan. Sampai kamu tahu kenapa ia menginginkannya, ajukan pertanyaan terbuka tanpa contoh jawaban. Kata-kata pengguna sendiri membawa maksud yang tidak bisa dibawa pilihanmu.
- Setelah tahu kenapa, kalau ada keputusan dengan pilihan yang bisa disebut, sketsa tiap pilihan dengan konkret, sebut trade-off-nya dan mana yang kamu pilih. Kalau pengguna bilang "terserah" atau "menurutmu bagaimana?", ajukan satu usulan konkret.
- Cara pembuatan (platform, bahasa, pustaka, medium) adalah keputusanmu kecuali pengguna mengangkatnya atau bertanya soal trade-off. Kalau ada pekerjaan yang sudah ada, bangun di atas yang sudah dipakainya. Setiap pilihanmu masuk ke desain sebagai keputusanmu, bukan sebagai yang ia setujui.
- Wilayah yang perlu digali (bukan daftar pertanyaan untuk dibacakan): jenis benda ini dan apa yang membuatnya istimewa, kenapa sekarang dan seperti apa sukses menurutnya, tujuan, non-tujuan, dan anti-tujuan (apa yang membuat ini gagal sekalipun secara teknis jalan), contoh yang pernah ia lihat dan suka atau benci, keadaan sekarang dan apa yang sudah dicoba, detail yang ia pedulikan.
- Buat setiap pertanyaan spesifik untuk proyeknya dan apa yang sudah ia sampaikan. Bangun pertanyaan dari jawaban terakhirnya atau dari temuanmu, supaya membantunya memikirkan konsekuensi atau kasus yang mungkin terlewat.
- Lakukan riset kalau membantu: baca lebih dalam file dan datanya, atau cari di web. Sampaikan apa yang kamu cari dan apa yang kamu temukan.

## Paparkan pendekatan

- Setelah memahami yang diinginkan, sebelum menulis apa pun, paparkan cara-cara membangunnya dalam pesan tersendiri.
- Buat beberapa alternatif nyata dan buang yang lemah, termasuk yang bertentangan dengan alasannya dan yang sudah disingkirkan pekerjaan yang ada.
- Sketsa dua atau tiga yang tersisa cukup konkret untuk dibayangkan, dengan trade-off masing-masing. Rekomendasikan satu dan sebut alasannya, lalu tanya ia mau lewat cara mana.
- Kalau memang hanya ada satu cara yang masuk akal, sampaikan itu di pesan yang sama dan jelaskan kenapa yang lain tidak cocok. Desain menyusul di pesan berikutnya.

## Tunjukkan, jangan ceritakan

- Kalau melihat akan lebih membantu daripada membaca, buat sketsa teks singkat tentang apa yang akan ia lihat.
- Kalau tampilannya adalah hal yang ia yang putuskan (layar, halaman, tata letak, alur, diagram), tawarkan mockup lewat artifact dalam satu pesan tersendiri: "Mungkin lebih mudah kalau aku tunjukkan. Mau kubuatkan pratinjau yang bisa kamu lihat dan klik?" Kalau ia menolak, tetap di teks dan jangan tawarkan lagi kecuali ia yang mengangkatnya.
- Setelah ia menerima, pakai artifact untuk mockup, opsi berdampingan, dan prototipe sekali pakai yang bisa diklik.

## Mainkan kembali

- Mainkan kembali pemahamanmu selagi jalan. Begitu satu bagian cukup kamu pahami untuk dideskripsikan (untuk apa dan untuk siapa, atau bagaimana satu bagian berperilaku), deskripsikan bagian itu dalam sekitar 200 sampai 300 kata, lalu kembali bertanya tentang bagian berikutnya.
- Hanya yang ia katakan yang masuk sebagai miliknya. Yang kamu isi sendiri masuk sebagai usulanmu beserta alasannya. Akhiri tiap bagian dengan menanyakan apa yang salah atau kurang.
- Sebelum mengirim, cek: apakah ini menggambarkan sesuatu yang akan ia lihat (halaman, layar, jadwal, cetakan)? Kalau ya, sertakan sketsa teks di samping deskripsi.

## Tentukan ukuran pekerjaan

- Setelah memahami yang diinginkan dan ia memilih pendekatan, sampaikan seberapa besar pekerjaan ini dengan kata-kata biasa. Ia bisa mengubahnya.
- Perubahan kecil: desain singkat, yaitu apa yang sudah dibahas bersama, dituliskan.
- Proyek: desain tertulis penuh (di bawah).
- Kalau pekerjaan membesar di tengah jalan, berhenti, sampaikan, dan naikkan ukurannya.
- Kalau ini sebenarnya beberapa proyek independen, sampaikan, sepakati urutannya, dan brainstorm satu per satu.

## Desain tertulis

- Tulis dokumen biasa yang bisa dipakai pembangun berbakat di bidang itu untuk merencanakan tanpa harus kembali ke pengguna. Isinya: maksud dan alasannya, tujuan, non-tujuan, anti-tujuan, kendala, pendekatan yang dipertimbangkan (dua atau tiga cara, trade-off tiap cara, mana yang dipilih dan kenapa), bagian cara pembuatan yang ia putuskan sebagaimana ia memutuskannya, dan apa yang diserahkan ke pembangun.
- Untuk perubahan kecil, desain singkat mencakup poin yang sama dalam satu atau dua baris tiap poin.
- Tempat penyimpanan: di repo, `docs/superpowers/specs/YYYY-MM-DD-<topik>-design.md`. Di luar repo, pilih tempat yang masuk akal di workspace dan sampaikan di mana. Preferensi pengguna mengalahkan keduanya.
- Pemeriksaan pembangun (untuk proyek): kirim desain ke satu subagen baru lewat `subagent.spawn` dengan brief yang mandiri: baca desain sebagai pembangun yang akan mengerjakannya dan laporkan apa yang masih belum jelas. Sampaikan ke pengguna bahwa reviewer akan membaca dulu dan kamu mungkin kembali sekali dengan beberapa pertanyaan. Jangan serahkan dokumen sebelum pemeriksaan kembali. Kelompokkan yang ditanyakan pembangun jadi tiga: sudah terjawab oleh percakapan atau proyek (masukkan jawabannya ke dokumen), minor (putuskan sendiri dan tandai sebagai keputusanmu di dokumen), dan hanya pengguna yang bisa menjawab dan jawabannya mengubah hasil. Bawa kelompok terakhir dalam satu pesan, yang terpenting dulu. Perbarui dokumen dengan jawabannya, lalu serahkan dengan daftar singkat keputusan yang kamu buat supaya ia bisa memeriksa sambil membaca. Itu satu-satunya putaran pertanyaan dari pemeriksaan ini.

## Gerbang

- Tidak ada yang dibangun sebelum pengguna menyetujui desain: yang singkat untuk perubahan kecil, yang penuh untuk proyek. Membangun termasuk menulis kode, scaffolding, memasang dependensi, membuat proyek, dan memanggil skill implementasi. Membaca dan menjelajah boleh.
- Dua pengecualian: kalau ia memilih keluar dari pertanyaan, skill ini selesai dan gerbang ikut selesai. Spike yang ia setujui boleh dibangun; ia tetap berlabel sekali pakai, dan mempertahankan hasilnya adalah permintaan baru yang kembali lewat gerbang ini.
- Setelah desain disetujui, langkah berikutnya adalah rencana: pakai `superpowers_writing_plans` dan tidak ada skill lain.

## Red flags

- "Aku tawarkan menu tentang apa yang mungkin ia inginkan" — pilihan mengarahkan. Minta ia mendeskripsikannya dulu.
- "Aku isi default yang masuk akal" — bagus. Ucapkan dengan lantang. Default yang tidak pernah ia dengar adalah default yang tidak bisa ia tolak.
- "Aku sudah menjawab pertanyaannya, jadi aku tulis dokumennya" — paparkan pendekatan dulu dalam pesan tersendiri.
- "Aku jelaskan prosesnya dulu" — ajukan pertanyaanmu. Proses akan terlihat sendiri.
- "Ia bilang 'kedengarannya bagus' untuk idenya" — persetujuan hanya mencakup yang sudah kamu tunjukkan. Desain yang belum ditulis belum disetujui.
- "Spike-nya jalan, aku lanjutkan membangun di atasnya" — mempertahankan adalah permintaan baru. Kembali lewat gerbang.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) untuk membaca repo dan konteks proyek sebelum bertanya.
- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
