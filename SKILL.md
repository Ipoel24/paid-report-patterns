---
name: paid-report-patterns
description: Hunter bug bounty mode dalam dari pola report terbukti berbayar, recon mapping, workflow charter cakupan, rebuttal triager, dan gerbang draf. Pakai saat memilih program, recon, hunt permukaan terautentikasi atau kode, menilai kandidat, variant hunt, dan menyiapkan draf. Fee submit 0 dolar, draf saja tanpa go ahead eksplisit per laporan.
---

# Paid Report Patterns

Skill ini menyimpan pola bug yang terbukti pernah dibayar, disaring dari report disclosed dan dicek ke report aslinya, plus workflow hunt mode dalam. Fondasi sesudah audit status bayar per report 15 Des 2026 adalah 373 report unik terbukti berbayar plus 138 pembanding negatif buat sebelas kelas awal, ditambah sesi 5 dan 6 tujuh kelas baru 290 report terbukti berbayar plus 93 pembanding negatif sebelum dedupe silang cache poisoning dan HTTP smuggling. Rincian awal access control 30, info disclosure 36, business logic 25, auth bypass 35, SSRF 36, RCE 33, SQL injection 36, XSS dan client side 39, file upload dan path traversal 35, race condition 32, crypto dan token 36. Kelas baru GraphQL 38, OAuth dan SAML 33, deserialization XXE SSTI 39, cache poisoning 47, HTTP smuggling 49, subdomain takeover 42, CSRF clickjacking open redirect 42. Report tidak terbukti bayar hanya bukti mekanisme dan tidak ikut hitungan. Kartu pola adalah oracle familiar buat variant hunt dan bentuk bukti, bukan pintu masuk yang menentukan permukaan pertama, supaya hunter tidak terkurung bug lama.

## Kontrak runtime dan ledger request

Gerbang kualifikasi program di atas segalanya. Payout program harus ada dan fee submit harus 0 dolar alias submit gratis, fee di atas 0 atau tanpa payout berarti berhenti sebelum recon. Sebelum hunt pertama di agent mana pun, jalankan preflight dan catat hasilnya. Semua path referensi relatif yang disebut SKILL.md ini ada filenya, satu file referensi kelas dan references/recon-mapping.md bisa dibuka, satu tool recon ringan jalan dan keluarannya terbaca. Satu saja gagal, berhenti dan perbaiki pemasangan dulu, jangan hunt dari ingatan dan jangan mengaku kartu pola sudah dibaca.

Satu permukaan aktif hanya membuka satu file kelas yang relevan. Sebelum request aktif pertama ke permukaan itu, tulis satu baris ledger di catatan cakupan berisi program, aset dan scope, permukaan, aktor dan sel otorisasi atau state, sinyal bayar yang diharapkan, kartu atau invariant yang dipakai, baseline normal, waktu, tool, rate, dan id bukti. Baris itu kosong berarti request belum boleh jalan. Request berikutnya yang mengubah aktor, objek, atau state wajib baris ledger baru.

Dua puluh menit pertama hunt wajib menghasilkan artefak nyata, charter satu halaman, matriks otorisasi atau inventaris permukaan, snapshot permukaan, dan catatan cakupan. Belum ada artefak berarti masih membaca, bukan hunt, persempit program atau permukaan sampai artefaknya bisa dibuat.

## Lapisan eksekusi

Korpus kartu adalah sumber pola dan batas bukti. Script di folder scripts adalah lapisan eksekusinya dan wajib dipakai pada gerbang yang cocok, bukan dibaca sebagai catatan. Urutan dan contoh perintah ada di scripts/README.md.

- scripts/preflight.py sebelum hunt pertama, gagal berarti perbaiki pemasangan dulu.
- scripts/scope_gate.py sebelum recon aktif, fee bukan 0 atau payout kosong atau target luar scope berarti STOP.
- scripts/router.py saat permukaan muncul, hasilnya satu file kelas yang dibuka, sinyal bayar, dan sinyal berhenti.
- scripts/card_lookup.py sesudah router, hasilnya kartu relevan plus batas versi rendahnya.
- scripts/feedback.py sesudah hasil triager keluar, hasil diterima yang dibunuh gerbang membuat cek gagal dan gerbang wajib diperbaiki.
- scripts/ledger.py sebelum request aktif pertama dan tiap ganti aktor objek atau state.
- scripts/novelty.py di jam pertama kandidat, artefaknya diisi hasil pencarian nyata, lalu scripts/novelty_gate.py memeriksa isinya. State hunt dari scope_gate mengikat scope, ledger, dan novelty ke program plus target yang sama, scaffold menolak jalan sebelum novelty PASS.
- scripts/report_scaffold.py sesudah dampak terbukti, rangka drafnya lahir dari kartu terpilih.
- scripts/draft_gate.py sebelum draf disampaikan, HOLD berarti draf belum layak.
- scripts/corpus_index.py saat korpus berubah, kartu kuat URL kurang dari 5 wajib turun atau dilengkapi.

Script tidak mengirim request ke target, tidak submit, dan tidak memutuskan bug valid. Bukti hunt dan kontrol pembanding tetap penentunya.


## Kapan dipakai

- Pakai saat kandidat hunt muncul dan kelasnya salah satu dari delapan belas kelas di bawah. Baca file referensi kelas itu saja, jangan baca semuanya.

- Pakai saat menulis rebuttal triager. Kartu pola kuat menunjukkan bentuk bukti yang pernah dibayar untuk pola yang sama dan batas harga yang pernah diberikan.

- Pakai saat mencari varian. Tiap kartu ditutup checklist tempat pola yang sama biasanya bersembunyi.

- Pakai workflow di references/workflow-v2-draf-final.md saat merencanakan hunt mode dalam, charter, sel cakupan, matriks otorisasi dan state, variant, dan keputusan lanjut atau berhenti. references/workflow.md versi awalnya.

- Pakai references/recon-mapping.md sebelum hunt dan saat memilih program. Isinya peta recon 16 tahap dari scope sampai catatan cakupan, skor peluang bayar lima faktor, setup akun, threat model, code review fuzzing property test, chaining, CVSS laporan dispute, waktu berhenti, memori hunt, urutan hari pertama Hermes, dan celah terbuka berurutan prioritas.

- Pakai references/tools-hunter.md buat tools per tahap, batas rate aman, status tools VM, cek tools Hermes, dan kebutuhan non tools. Scope tertulis dan gerbang fee submit 0 dolar sebelum tool apa pun jalan.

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

- GraphQL ada di references/graphql.md. Risetnya di references/riset-graphql-berbayar-2026-12-15.md dan references/riset-graphql-negatif-2026-12-15.md.

- OAuth dan SAML ada di references/oauth-saml.md. Risetnya di references/riset-oauth-saml-berbayar-2026-12-15.md dan references/riset-oauth-saml-negatif-2026-12-15.md.

- Deserialization XXE SSTI ada di references/deserialization-xxe-ssti.md. Risetnya di references/riset-deserialization-xxe-ssti-berbayar-2026-12-15.md dan references/riset-deserialization-xxe-ssti-negatif-2026-12-15.md.

- Cache poisoning ada di references/cache-poisoning.md. Risetnya di references/riset-cache-poisoning-berbayar-2026-12-15.md dan references/riset-cache-poisoning-negatif-2026-12-15.md.

- HTTP smuggling ada di references/http-smuggling.md. Risetnya di references/riset-http-smuggling-berbayar-2026-12-15.md dan references/riset-http-smuggling-negatif-2026-12-15.md. Pola desync yang sama dengan cache poisoning tidak dobel hitung.

- Subdomain takeover ada di references/subdomain-takeover.md. Risetnya di references/riset-subdomain-takeover-berbayar-2026-12-15.md dan references/riset-subdomain-takeover-negatif-2026-12-15.md.

- CSRF clickjacking open redirect ada di references/csrf-clickjacking-redirect.md. Risetnya di references/riset-csrf-clickjacking-redirect-berbayar-2026-12-15.md dan references/riset-csrf-clickjacking-redirect-negatif-2026-12-15.md.

- Report yang menyentuh dua kelas dicatat di kelas utamanya saja dan silangnya disebut, tidak dobel hitung antar kelas.

- Workflow ada di references/workflow-v2-draf-final.md dan references/workflow.md. Mapping recon dan audit celah hunt ada di references/recon-mapping.md. Tools dan kebutuhan pasang ada di references/tools-hunter.md.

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

- Paket triase 30 detik di halaman pertama draf: aset persis, ringkasan aktor endpoint dampak satu kalimat, reproduksi bernomor, hasil diharapkan lawan aktual, kontrol pembanding, dampak bisnis, justifikasi CVSS per metrik. Self sign up tanpa privilege lain berarti Privileges Required None, ID tidak bisa ditebak berarti Attack Complexity High kecuali cara memperoleh ID dibuktikan andal. Sumber https://docs.hackerone.com/en/articles/8369826-detailed-platform-standards

- Sidik jari root cause dan primitif gadget chain dicatat sebelum draf, sesuai workflow versi 2. Instance trivial dengan perbaikan sama jangan jadi laporan terpisah.

- Draf lama wajib diaudit ulang lawan gerbang ini sebelum submit. Draf yang belum reproduksi latest stable resmi, provenance belum jelas, setup belum bisa diulang, atau dampaknya masih synthetic ditahan dan diperbaiki dulu, bukan dikirim berharap triager memaklumi.

## Websites

- [bugbounty.wiki reports](https://bugbounty.wiki/reports) untuk daftar report disclosed terurut payout tertinggi. Saring per kelas dulu, jangan baca halaman mentah berurutan.

- [bugbounty.wiki access control](https://bugbounty.wiki/class/access-control) untuk lesson dan daftar report kelas access control.

- [bugbounty.wiki business logic](https://bugbounty.wiki/class/business-logic) untuk lesson dan daftar report kelas business logic.

- [bugbounty.wiki info disclosure lesson](https://bugbounty.wiki/lessons/information-disclosure) untuk lesson kelas info disclosure.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
