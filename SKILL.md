# Paid Report Patterns

Skill ini menyimpan pola bug yang terbukti pernah dibayar, disaring dari report disclosed di bugbounty.wiki dan dicek ke report aslinya. Sesi 1 pada 15 Des 2026 memperdalam tiga kelas awal access control, info disclosure, dan business logic, sumbernya lintas HackerOne, Bugcrowd, Google VRP, Microsoft, dan YesWeHack. Audit status bayar access control sesudahnya mengoreksi kelas itu jadi 30 report unik terbukti berbayar, dari 8 report kartu awal, 18 report riset tambahan, dan 4 report cadangan lemah, sedangkan 10 report kartu awal berstatus tidak terbukti bayar tidak ikut hitungan. Sesi 2 pada hari yang sama menambah tiga kelas baru satu satu dengan standar sama. Auth bypass 35 report berbayar dari 21 program dan 12 pembanding negatif. SSRF 36 report berbayar dari 17 program dan 13 pembanding negatif, isinya 7 report individual plus 6 kasus kebijakan program yang ditandai jelas. RCE 33 report berbayar dari 20 program dan 12 pembanding negatif. Sesi 3 pada hari yang sama menambah tiga kelas lagi dengan standar sama. SQL injection 36 report berbayar dan 12 pembanding negatif. XSS dan client side 39 report berbayar dan 12 pembanding negatif. File upload dan path traversal 35 report berbayar dan 11 pembanding negatif. Sesi 4 pada hari yang sama menambah dua kelas sisa dengan standar sama. Race condition 32 report berbayar dan 14 pembanding negatif. Crypto dan token 36 report berbayar dan 12 pembanding negatif. Fondasi total sementara sekarang 390 report berbayar plus 138 pembanding negatif buat sebelas kelas, turun 6 dari 396 karena koreksi access control saja. Kelas lain belum diaudit status bayar per report, jadi total ini sementara dan bukan klaim final.

## Kapan dipakai

- Pakai saat kandidat hunt muncul dan kelasnya salah satu dari sebelas kelas di bawah. Baca file referensi kelas itu saja, jangan baca semuanya.

- Pakai saat menulis rebuttal triager. Kartu pola kuat menunjukkan bentuk bukti yang pernah dibayar untuk pola yang sama dan batas harga yang pernah diberikan.

- Pakai saat mencari varian. Tiap kartu ditutup checklist tempat pola yang sama biasanya bersembunyi.

- Pakai draf workflow di references/workflow.md saat merencanakan hunt dan saat memutuskan kandidat lanjut atau berhenti.

## Peta referensi

- Access control ada di references/access-control.md. Catatan prosesnya di references/proses-access-control.md. Pola lemah dan tersaring di references/cadangan-access-control.md.

- Info disclosure ada di references/info-disclosure.md. Catatan prosesnya di references/proses-info-disclosure.md. Pola lemah dan tersaring di references/cadangan-info-disclosure.md.

- Business logic ada di references/business-logic.md. Catatan prosesnya di references/proses-business-logic.md. Pola lemah dan tersaring di references/cadangan-business-logic.md.

- Auth bypass ada di references/auth-bypass.md. Risetnya di references/riset-auth-bypass-berbayar-2026-12-15.md dan references/riset-auth-bypass-negatif-2026-12-15.md. Batasnya menembus autentikasi itu sendiri, beda dari access control yang usernya sudah login sah lalu keluar dari haknya.

- SSRF ada di references/ssrf.md. Risetnya di references/riset-ssrf-berbayar-2026-12-15.md dan references/riset-ssrf-negatif-2026-12-15.md.

- RCE ada di references/rce.md. Risetnya di references/riset-rce-berbayar-2026-12-15.md dan references/riset-rce-negatif-2026-12-15.md.

- SQL injection ada di references/sql-injection.md. Risetnya di references/riset-sql-injection-berbayar-2026-12-15.md dan references/riset-sql-injection-negatif-2026-12-15.md.

- XSS dan client side ada di references/xss-client-side.md. Risetnya di references/riset-xss-client-side-berbayar-2026-12-15.md dan references/riset-xss-client-side-negatif-2026-12-15.md.

- File upload dan path traversal ada di references/file-upload-path-traversal.md. Risetnya di references/riset-file-upload-path-traversal-berbayar-2026-12-15.md dan references/riset-file-upload-path-traversal-negatif-2026-12-15.md.

- Race condition ada di references/race-condition.md. Risetnya di references/riset-race-condition-berbayar-2026-12-15.md dan references/riset-race-condition-negatif-2026-12-15.md. Batasnya balapan dan ketiadaan atomicity, beda dari business logic murni tanpa request paralel.

- Crypto dan token ada di references/crypto-token.md. Risetnya di references/riset-crypto-token-berbayar-2026-12-15.md dan references/riset-crypto-token-negatif-2026-12-15.md. Batasnya inti kripto atau token, beda dari auth bypass biasa tanpa verifikasi tanda tangan, kunci, enkripsi, atau randomness token.

- Report yang menyentuh dua kelas dicatat di kelas utamanya saja dan silangnya disebut, tidak dobel hitung antar kelas.

- Draf workflow ada di references/workflow.md.

## Aturan kartu pola

- Kartu masuk file utama hanya bila dicek ke minimal 5 report asli dari minimal 3 program berbeda, minimal 1 berbayar dengan nominal jelas, rentang nominal dicatat, dan URL kelima report dicantumkan.

- Kartu di bawah syarat itu ditandai lemah dan tinggal di file cadangan. Kartu lemah tidak boleh jadi dasar keputusan hunt atau argumen rebuttal.

- Pola yang butuh dua akun dan pola IDOR atau BOLA tinggal di file cadangan dengan alasan saringnya, selama aturan solo only dan aturan jauhi IDOR BOLA masih berlaku. Jangan hapus pola itu.

- Tiap kartu berisi root cause, posisi pihak yang menyerang, batas keamanan yang ditembus, bentuk bukti yang dibayar, batas versi yang cuma dihargai rendah atau informasional, dan checklist variant hunt.

- Ringkasan pola ditulis dengan kata sendiri. Jangan menyalin teks writeup orang. URL sumber asli selalu dicantumkan.

## Aturan catatan proses

- Untuk writeup yang menjelaskan proses, catat titik awal, sinyal yang bikin curiga, langkah pembuktian, dan jalan buntu.

- Kolom yang tidak diceritakan writeupnya ditulis tidak diceritakan. Jangan mengarang jalan buntu atau sinyal yang tidak ada di sumbernya. Banyak writeup memang tidak menceritakan jalan buntu, itu wajar dan dicatat apa adanya.

- Tiap langkah di draf workflow wajib berlabel sumber, persis dari write-up plus URL, atau dari riwayat kita. Langkah tanpa label tidak boleh masuk workflow.

- Workflow dipakai sebagai urutan kerja, kartu pola sebagai arah periksa dan variant hunt, bukan pintu masuk yang menentukan permukaan pertama.

## Gerbang awal sebelum menggali dalam

- Rumuskan hipotesis dampak dalam satu kalimat sebelum PoC dalam. Siapa pihaknya, mulai dari posisi apa yang realistis dicapai, batas apa yang ditembus, hasil konkretnya apa.

- Cek novelty, known issue, dan by design di jam pertama dengan artefak query, tanggal, sumber, jumlah hasil. Satu gagal berarti berhenti.

- Naik tangga pembuktian dari mekanisme ke dampak terbukti. Berhenti di mekanisme berarti kandidat belum layak draf.

- Tulis rebuttal triager terkuat dari kebijakan program dan known issue. Kandidat yang rebuttalnya tidak dikalahkan bukti langsung dibuang, bukan dibungkus jadi draf.

- Gerbang ini wajib lolos kontrol positif. Temuan kita yang diterima atau In intake harus lolos gerbang yang sama. Gerbang yang membunuh temuan yang diterima itu gerbang yang salah dan wajib diperbaiki.

## Gerbang draf dan lampiran

Gerbang ini masuk 15 Des 2026 sesudah dua laporan mati payout 0 di intake. Mekanisme yang benar saja tidak cukup. Draf yang buktinya tidak bisa diulang triager dari nol akan mati di intake walau bugnya nyata.

- Reproduksi wajib di latest stable resmi produknya. Versi lama, branch master, atau build tidak resmi hanya boleh jadi catatan tambahan, bukan bukti utama. Sebut versi persis yang diuji dan tanggal rilisnya bila terbaca.

- Provenance binary atau commit wajib jelas. Tulis sumber unduhan atau commit persisnya, cara buildnya bila build sendiri, dan config yang dipakai. Config default adalah patokan. Config nondefault yang jadi prasyarat ditulis di depan, bukan disembunyikan di lampiran.

- Setup wajib lengkap dan bisa diulang triager tanpa menebak. Langkah dari instalasi bersih sampai PoC jalan ditulis urut, termasuk akun uji, data uji, dan perintah persisnya. Lampiran adalah bukti pendukung, bukan pengganti langkah reproduksi di badan draf.

- Ekstraksi atau dampak wajib utuh, bukan synthetic saja. Bukti berhenti di penanda buatan, record uji, atau respons mekanis tanpa data atau aksi nyata di baliknya dinilai belum menembus batas. Tunjukkan hasil akhir yang melintasi batas kepercayaan, dengan data uji milik sendiri dan tanpa mengambil data pengguna asli.

- Draf lama wajib diaudit ulang lawan gerbang ini sebelum submit. Draf yang belum reproduksi latest stable resmi, provenance belum jelas, setup belum bisa diulang, atau dampaknya masih synthetic ditahan dan diperbaiki dulu, bukan dikirim berharap triager memaklumi.

## Websites

- [bugbounty.wiki reports](https://bugbounty.wiki/reports) untuk daftar report disclosed terurut payout tertinggi. Saring per kelas dulu, jangan baca halaman mentah berurutan.

- [bugbounty.wiki access control](https://bugbounty.wiki/class/access-control) untuk lesson dan daftar report kelas access control.

- [bugbounty.wiki business logic](https://bugbounty.wiki/class/business-logic) untuk lesson dan daftar report kelas business logic.

- [bugbounty.wiki info disclosure lesson](https://bugbounty.wiki/lessons/information-disclosure) untuk lesson kelas info disclosure.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
