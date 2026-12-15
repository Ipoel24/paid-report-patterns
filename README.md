# Paid Report Patterns

Calon skill hunter dari pola report bug bounty yang benar benar dibayar, plus pembanding report yang ditolak, duplikat, atau informative.

## Fondasi

373 report unik terbukti berbayar plus 138 pembanding negatif buat 11 kelas awal, ditambah 7 kelas baru 290 terbukti berbayar plus 93 negatif sebelum dedupe silang cache poisoning dan HTTP smuggling, total 18 kelas. Kelas baru GraphQL 38, OAuth dan SAML 33, deserialization XXE SSTI 39, cache poisoning 47, HTTP smuggling 49, subdomain takeover 42, CSRF clickjacking open redirect 42. Report tidak terbukti bayar tidak ikut hitungan dan hanya bukti mekanisme.

Access control, info disclosure, business logic, auth bypass, SSRF, RCE, SQL injection, XSS dan client side, file upload dan path traversal, race condition, crypto dan token, GraphQL, OAuth dan SAML, deserialization XXE SSTI, cache poisoning, HTTP smuggling, subdomain takeover, CSRF clickjacking open redirect.

Tiap kelas targetnya 30 sampai 50 report berbayar plus 10 sampai 15 pembanding negatif. Kartu pola kuat hanya naik bila muncul di minimal 5 report, minimal 3 program, minimal 3 independen, dan minimal 1 berbayar nominal jelas. Report yang pembayaran atau alasan triager resminya tidak terbaca tidak dihitung sebagai berbayar.

## Cara pakai

Mulai dari SKILL.md. File itu pintu masuknya, berisi kapan skill dipakai, urutan kerja, gerbang draf dan lampiran, dan peta referensi kelas. Buka file kelas di references hanya yang relevan dengan target, jangan baca semua 18 kelas tiap hunt. File riset berbayar dan negatif adalah bukti fondasi di belakang kartu pola, dibuka saat perlu memeriksa sumber atau contoh penolakan.

Workflow ada di references/workflow-v2-draf-final.md dan references/workflow.md. Mapping recon 16 tahap, skor peluang bayar, urutan hari pertama Hermes, dan celah terbuka ada di references/recon-mapping.md. Tools per tahap, batas rate, dan kebutuhan pasang ada di references/tools-hunter.md.

Lapisan eksekusi ada di scripts. Preflight cek pemasangan, scope gate menjalankan gerbang fee payout dan scope, card lookup mencari kartu dari sinyal permukaan, ledger menulis baris wajib sebelum request aktif, novelty membuat artefak cek duplikat, report scaffold membuat rangka draf dari kartu terpilih, draft gate menahan draf belum lengkap, corpus index mengaudit syarat kartu. Contoh perintah lengkap ada di scripts/README.md.

## Pasang di Hermes

Clone atau salin folder ini utuh dengan nama paid-report-patterns, SKILL.md dan skill.yaml di root folder, references di bawahnya, path referensi relatif dari root skill. skill.yaml include_in_prompt true. Cek tools Hermes pakai perintah di references/tools-hunter.md sebelum install apa pun, prioritas mitmproxy, asciinema, docker atau podman bila belum ada. Scope tertulis, akun tes, dan gerbang fee submit 0 dolar disiapkan sebelum hunt, skill ini mengumpulkan draf saja dan submit tetap go ahead eksplisit per laporan.

## Batas yang diketahui

Sebaran platform bias HackerOne, Intigriti dan YesWeHack hampir nol terhitung karena nominal dan alasan triager per kasus tidak terbaca sebagai teks resmi. Sebagian pembanding negatif adalah kasus kebijakan program yang ditandai jelas, bukan report individual. Pola dari report dibayar bisa overfit ke program dan era report itu, jadi kartu pola adalah arah periksa, bukan bukti bug.

## Gerbang

Fee submit 0 dolar, tidak ada submit tanpa go ahead eksplisit per laporan, PoC wajib jalan di build atau instance asli, rebuttal triager terkuat ditulis dan dikalahkan bukti langsung sebelum draf, reproduksi latest stable resmi, provenance binary atau commit jelas, setup bisa diulang triager, dampak utuh bukan synthetic saja.

Cek sebelum hunt pertama di Hermes: folder skill terbaca, SKILL.md dimuat, satu file referensi kelas dan references/recon-mapping.md bisa dibuka dari path relatif, tools P0 ada atau dicatat belum ada, scope tertulis dan fee submit 0 dolar terbukti, akun tes siap, file catatan cakupan dibuat. Satu saja gagal, perbaiki dulu sebelum hunt, jangan mulai dari scanner. Urutan hari pertama lengkap ada di references/recon-mapping.md bagian urutan pakai besok di Hermes, celah yang belum masuk ada di bagian celah terbuka file yang sama.
