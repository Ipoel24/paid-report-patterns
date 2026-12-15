# Cadangan access control

File ini berisi pola lemah dan pola tersaring. Kartu lemah belum memenuhi syarat 5 report asli dari 3 program berbeda dengan minimal 1 nominal jelas, jadi tidak boleh jadi dasar keputusan hunt atau argumen rebuttal. Pola tersaring dibuang dari kartu utama karena butuh dua akun atau karena bentuknya IDOR atau BOLA. Pola tersaring tidak dihapus, supaya bisa diangkat lagi kalau aturan solo dan aturan jauhi IDOR BOLA berubah.

## Lemah 1. Revocation tidak efektif dan akses lama hidup lagi

Status: lemah dan tersaring. Bukti yang dibaca baru 2 report dari 2 program, dan pembuktiannya butuh akun kedua sebagai pemicu atau pemilik ruang. Belum cukup untuk kartu kuat dan tidak lolos saring solo.

Report yang dibaca:

1. Vercel, dibayar dengan nominal tidak disebut di halaman yang dibaca. Token kolaborator yang sudah dicabut awalnya ditolak, lalu bekerja lagi setelah kolaborator aktif lain berinteraksi dengan toolbar. https://bugbounty.wiki/r/vercel-revoked-deployment-collaborator-regains-access-to-private-comments-aft
2. Nextcloud TaskProcessing, 150 dolar AS menurut daftar program. Mantan anggota percakapan bisa membuat bot tepercaya memposting ke percakapan yang sudah tidak bisa ia masuki. https://bugbounty.wiki/r/nextcloud-taskprocessing-callback-authorization-bypass-allows-ex-members-to-post

Pola yang terlihat: pencabutan dicatat di satu tempat, tetapi jalur baca, callback, atau sinkronisasi tidak membaca ulang keanggotaan saat aksi terjadi. Aktivitas pihak lain bisa menyegarkan keadaan bersama dan menghidupkan token lama.

Yang kurang untuk naik kelas: minimal 3 report lagi dari program lain, minimal 1 nominal jelas yang terikat langsung ke report revocation, dan bentuk bukti yang bisa dibangun solo di workspace milik sendiri tanpa akun korban.

## Lemah 2. Endpoint publik menerima parameter query yang mengendalikan filter keamanan

Status: lemah. Baru 1 report yang dibaca penuh untuk bentuk ini, jadi belum bisa disebut pola berulang.

Report yang dibaca:

1. WordPress o2, dibayar dengan nominal tidak disebut di halaman yang dibaca. Endpoint polling anonim menerima queryVars dari pemanggil, termasuk penonaktif filter dan meta query status trash, lalu mengembalikan isi draft yang sudah dibuang. https://bugbounty.wiki/r/wordpress-unauthenticated-disclosure-of-trashed-draft-post-content-via-o2-read-a

Pola yang terlihat: endpoint publik yang sah menjadi berbahaya karena parameter pencariannya tidak diizinkan secara sempit. Filter waktu, status, dan ukuran halaman semuanya dikendalikan pemanggil.

Yang kurang untuk naik kelas: report sejenis dari program lain dengan parameter pengendali query yang sama, plus nominal jelas.

## Lemah 3. Integrasi sistem publik menjangkau dokumen internal

Status: lemah. Baru 1 report yang dibaca untuk bentuk ini dan mekanismenya tidak dirinci di report yang dibuka.

Report yang dibaca:

1. HackerOne Confluence, 12.500 dolar AS. Miskonfigurasi sistem support memberi pihak luar akses baca dan ubah terbatas ke dokumentasi internal. https://bugbounty.wiki/r/security-internal-access-to-hackerone-confluence-docs

Pola yang terlihat: permukaan publik seperti help centre, tiket, dan chat sering terhubung ke wiki internal lewat integrasi. Batasnya runtuh di kredensial integrasi atau cek objek yang hilang.

Yang kurang untuk naik kelas: mekanisme yang bisa diulang dari report lain. Tanpa mekanisme, pola ini baru berupa tempat mencari, bukan kartu pola.

## Tersaring 1. IDOR dan BOLA antar akun

Alasan saring: butuh objek milik akun lain dan masuk wilayah IDOR BOLA yang sedang dijauhi. Report di bawah ini nyata dan sebagian berbayar, tetapi tidak masuk kartu utama selama aturan itu berlaku.

Report yang dibaca:

1. Nextcloud Deck, 200 dolar AS. Pengguna biasa menulis konfigurasi board milik admin karena endpoint config tidak mengecek kepemilikan board yang disebut di dalam key. https://bugbounty.wiki/r/nextcloud-arbitrary-board-preference-injection-via-deck-config-api
2. Valve partner CD keys, 20.000 dolar AS menurut daftar tertinggi kelas ini. Partner terautentikasi mengunduh CD key game yang tidak ia miliki haknya dengan parameter yang dimanipulasi. https://bugbounty.wiki/r/valve-getting-all-the-cd-keys-of-any-game

Catatan pakai nanti: bentuk Deck menarik karena identifier objek bersembunyi di dalam string key, bukan di path. Bentuk Valve menarik karena posisi partner sempit sudah realistis. Keduanya tetap menunggu aturan saring berubah.

## Tersaring 2. Handler plugin tanpa cek izin yang hanya terbaca sebagai advisory pendek

Alasan saring: bukan karena polanya salah, tetapi karena bukti yang dibaca masih berupa advisory pendek satu program. Contoh ini sudah terwakili di kartu kuat lewat Jenkins MCP, OpenText, dan GitLab Branch Source. Contoh tambahan di bawah ini tidak menambah program baru.

Report yang dibaca:

1. Jenkins Email Extension Plugin. Pengguna Item Read tanpa Item Workspace menerima file workspace sebagai lampiran email karena watcher tidak dicek izin workspace. Bagian advisory dibaca di https://www.jenkins.io/security/advisory/2026-12-09/

Catatan pakai nanti: advisory plugin seperti ini berguna sebagai daftar tempat berburu sibling handler, tetapi tidak cukup sendirian untuk menaikkan kartu. Kartu tetap butuh program lain dan nominal jelas.

## Belum dinilai. Stub advisory tanpa isi report

Satu halaman stub dibuka tetapi isinya belum cukup untuk menilai pola, jadi tidak dihitung sebagai bukti pola mana pun. Directus Share feature di https://bugbounty.wiki/r/lawebcapsule-d9-d9-directus-allows-privilege-escalation-using-share-feature hanya memberi judul, severity, dan tautan advisory. Advisory aslinya belum dibaca, jadi tidak ada klaim mekanisme dari report ini.
