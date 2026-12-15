# Paid Report Patterns

Calon skill hunter dari pola report bug bounty yang benar benar dibayar, plus pembanding report yang ditolak, duplikat, atau informative.

## Fondasi

390 report berbayar plus 138 pembanding negatif buat 11 kelas, total sementara checkpoint 15 Des 2026. Angka ini turun 6 dari 396 karena audit status bayar access control saja, yang sekarang terhitung 30 report unik terbukti berbayar. Kelas lain belum diaudit status bayar per report, jadi total ini bukan klaim final.

Access control, info disclosure, business logic, auth bypass, SSRF, RCE, SQL injection, XSS dan client side, file upload dan path traversal, race condition, crypto dan token.

Tiap kelas targetnya 30 sampai 50 report berbayar plus 10 sampai 15 pembanding negatif. Kartu pola kuat hanya naik bila muncul di minimal 5 report, minimal 3 program, minimal 3 independen, dan minimal 1 berbayar nominal jelas. Report yang pembayaran atau alasan triager resminya tidak terbaca tidak dihitung sebagai berbayar. Di access control, 10 report kartu awal berstatus tidak terbukti bayar dan hanya dipakai sebagai bukti mekanisme.

## Cara pakai

Mulai dari SKILL.md. File itu pintu masuknya, berisi kapan skill dipakai, urutan kerja, gerbang draf dan lampiran, dan peta referensi kelas. Buka file kelas di references hanya yang relevan dengan target, jangan baca semua 11 kelas tiap hunt. File riset berbayar dan negatif adalah bukti fondasi di belakang kartu pola, dibuka saat perlu memeriksa sumber atau contoh penolakan.

Workflow ada di references/workflow.md dan references/workflow-v2-draf-final.md.

## Batas yang diketahui

Sebaran platform bias HackerOne, Intigriti dan YesWeHack hampir nol terhitung karena nominal dan alasan triager per kasus tidak terbaca sebagai teks resmi. Sebagian pembanding negatif adalah kasus kebijakan program yang ditandai jelas, bukan report individual. Pola dari report dibayar bisa overfit ke program dan era report itu, jadi kartu pola adalah arah periksa, bukan bukti bug.

## Gerbang

Fee submit 0 dolar, tidak ada submit tanpa go ahead eksplisit per laporan, PoC wajib jalan di build atau instance asli, rebuttal triager terkuat ditulis dan dikalahkan bukti langsung sebelum draf, reproduksi latest stable resmi, provenance binary atau commit jelas, setup bisa diulang triager, dampak utuh bukan synthetic saja.
