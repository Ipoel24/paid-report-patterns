# Paid Report Patterns

Calon skill hunter dari pola report bug bounty yang benar benar dibayar, plus pembanding report yang ditolak, duplikat, atau informative. Statusnya belum dipasang global dan belum terbukti menang tes blind lawan tanpa skill. Tes blind lama seri 5 lawan 5 dan lebih lambat, jadi repo ini bahan tes, bukan klaim kemampuan.

## Fondasi

396 report berbayar plus 138 pembanding negatif buat 11 kelas, checkpoint 15 Des 2026.

Access control, info disclosure, business logic, auth bypass, SSRF, RCE, SQL injection, XSS dan client side, file upload dan path traversal, race condition, crypto dan token.

Tiap kelas targetnya 30 sampai 50 report berbayar plus 10 sampai 15 pembanding negatif. Kartu pola kuat hanya naik bila muncul di minimal 5 report, minimal 3 program, minimal 3 independen, dan minimal 1 berbayar nominal jelas. Report yang payout atau alasan triager resminya tidak terbaca tidak dihitung.

## Cara pakai

Mulai dari SKILL.md. File itu pintu masuknya, berisi kapan skill dipakai, urutan kerja, gerbang draf dan lampiran, dan peta referensi kelas. Buka file kelas di references hanya yang relevan dengan target, jangan baca semua 11 kelas tiap hunt. File riset berbayar dan negatif adalah bukti fondasi di belakang kartu pola, dibuka saat perlu memeriksa sumber atau contoh penolakan.

Workflow ada di references/workflow.md dan references/workflow-v2-draf-final.md. Protokol tes ada di references/protokol-tes-blind.md, brief materi dan prompt controller blind v2 ada di folder yang sama.

## Batas yang diketahui

Sebaran platform bias HackerOne, Intigriti dan YesWeHack hampir nol terhitung karena nominal dan alasan triager per kasus tidak terbaca sebagai teks resmi. Sebagian pembanding negatif adalah kasus kebijakan program yang ditandai jelas, bukan report individual. Pola dari report dibayar bisa overfit ke program dan era report itu, jadi kartu pola adalah arah periksa, bukan bukti bug.

## Gerbang

Fee submit 0 dolar, tidak ada submit tanpa go ahead eksplisit per laporan, PoC wajib jalan di build atau instance asli, rebuttal triager terkuat ditulis dan dikalahkan bukti langsung sebelum draf, reproduksi latest stable resmi, provenance binary atau commit jelas, setup bisa diulang triager, dampak utuh bukan synthetic saja.
