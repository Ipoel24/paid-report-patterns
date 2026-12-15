# Mapping recon dan audit celah hunt

Recon bukan daftar subdomain. Recon adalah peta permukaan yang bisa dijelaskan kenapa dipilih, dengan bukti scope, artefak tiap tahap, dan sinyal berhenti yang jujur. Endpoint yang tidak ditemukan tidak akan dites, aset di luar scope yang disentuh membatalkan kerja sebaik apa pun. Urutannya pasif dulu, aktif sempit, manual sesudahnya. Scanner belakangan, hipotesis dulu.

## Gerbang sebelum recon apa pun

- Scope tertulis dibaca dari halaman program resmi, bukan mirror. Catat aset persis, wildcard atau daftar tetap, out of scope aset dan kelas, aturan scanner, batas rate, header wajib, akun tes yang diminta, safe harbour, kelas yang tidak dibayar.
- Fee submit 0 dolar terbukti dari form login sebelum predive. Fee belum terbukti berarti recon berhenti di baca policy.
- Aset pihak ketiga yang dipakai target, CDN, payment page, help desk, SaaS pendukung, dianggap luar scope sampai policy menyebutnya masuk.
- Batas rate program menang atas patokan tool. Patokan konservatif skill ini 1 sampai 5 request per detik per host, concurrency 2 sampai 5, satu host aktif, berhenti saat 429 atau 403 beruntun.
- Dilarang brute force, credential stuffing, password spraying, DoS, scanner agresif, enumerasi data pengguna asli, social engineering. Akun tes sendiri saja.
- Tiap artefak recon dicatat tanggal, sumber, perintah atau query, jumlah hasil. Artefak tanpa sumber tidak masuk catatan cakupan.

## Audit celah skill sebelum file ini

Sudah masuk kuat: kartu pola 11 kelas dengan status bayar, workflow charter sel cakupan matriks otorisasi state, variant root cause, sidik jari novelty, gerbang draf lampiran, paket triase CVSS per metrik, tools per tahap batas rate.

Tipis sebelum file ini: recon hanya snapshot delta dan daftar tool pasif, pemilihan program hanya sinyal perubahan, setup akun hanya disebut, threat model tersebar di invariant, code review hanya operator pencarian, chaining hanya primitif gadget, dispute belum ada, manajemen waktu hanya alokasi persen, keamanan operasional akun tes hanya password tidak dicatat.

Belum masuk sebelum file ini: peta recon tahap demi tahap dengan artefak dan sinyal berhenti, skor peluang bayar pemilihan program, fuzzing dan property test, komunikasi triager dan dispute, memori hunt antar sesi, urutan hari pertama yang bisa langsung dijalankan agent.

Yang ditambahkan malam ini ada di file ini dan sambungan SKILL workflow README. Sisa celah terbuka berurutan prioritas ada di bagian akhir file ini, jangan dianggap sudah beres.

## Peta recon tahap demi tahap

Format tiap tahap sama. Tujuan, input, output artefak, tools gratis, sinyal lanjut, sinyal berhenti. Gerbang scope dan fee di atas berlaku di semua tahap.

### 1. Scope dan aturan program

- Tujuan: tahu persis apa yang boleh disentuh dan apa yang dibayar.
- Input: halaman program resmi, policy, daftar aset, tabel reward, aturan disclosure.
- Output: file scope tertulis berisi aset masuk, aset keluar, kelas keluar, rate, header, akun tes, safe harbour, fee submit terbukti 0.
- Tools: browser, catatan Markdown. Mirror seperti bugbounty.fyi hanya buat menemukan program, verifikasi tetap ke sumber resmi.
- Sinyal lanjut: wildcard atau aset jelas, fee 0 terbukti, kelas target dibayar.
- Sinyal berhenti: fee belum terbukti, scope kabur, program mewajibkan paspor atau KYC bayar, signal akun tidak cukup buat submit.

### 2. Aset domain subdomain DNS sertifikat

- Tujuan: daftar host kandidat tanpa menyentuh target dulu.
- Input: domain akar dari scope, wildcard bila diizinkan.
- Output: subdomains.txt mentah per sumber, daftar gabungan unik, catatan sumber tiap host.
- Tools gratis: subfinder mode pasif, crt.sh certificate transparency, dig buat record A AAAA CNAME MX TXT NS, dnsx resolusi saja.
- Sinyal lanjut: host baru yang namanya menunjukkan fungsi, api, admin, staging, beta, internal, upload, webhook.
- Sinyal berhenti: scope daftar tetap tanpa wildcard, host hasil recon di luar daftar itu dicatat saja tidak disentuh. DNS brute force diskip kecuali policy eksplisit mengizinkan.

### 3. IP port layanan

- Tujuan: tahu layanan apa yang hidup di host in scope, tanpa port scan luas.
- Input: host teresolusi dari tahap 2 yang masuk scope.
- Output: resolved.txt berisi host IP CNAME, live hosts dengan status title teknologi, port web umum yang menjawab.
- Tools gratis: dnsx, httpx rate kecil port 80 443 8080 8443, curl header, openssl s_client buat sertifikat host sendiri yang in scope.
- Sinyal lanjut: layanan nonstandar di host in scope, panel login, API gateway, halaman default server.
- Sinyal berhenti: IP milik CDN atau cloud bersama, port scan luas dan masscan diskip kecuali scope eksplisit, layanan pihak ketiga berhenti.

### 4. Teknologi fingerprint

- Tujuan: stack menentukan kelas bug dan wordlist yang relevan.
- Input: live hosts, header, cookie, halaman error, aset statis.
- Output: tabel host teknologi versi sinyalnya, dua sinyal independen sebelum versi dipercaya.
- Tools gratis: httpx tech detect, curl header, browser DevTools, whatweb bila ada.
- Sinyal lanjut: framework atau CMS dikenal, versi lama, plugin pihak ketiga, header debug, stack trace.
- Sinyal berhenti: versi saja bukan temuan. Fingerprint berhenti saat stack cukup buat memilih permukaan, bukan koleksi banner.

### 5. URL endpoint parameter

- Tujuan: inventaris semua pintu masuk, halaman, API, parameter, form, header, cookie, body.
- Input: live hosts, crawl sempit, traffic manual akun tes, arsip URL.
- Output: urls.txt unik, endpoints.txt method path parameter, params.txt per endpoint, daftar form dan upload.
- Tools gratis: katana depth 2 rate kecil, gau URL lama pasif, arjun satu URL sesudah crawl dan baca JS, ffuf wordlist kecil terarah dari inventaris.
- Sinyal lanjut: endpoint tidak dipanggil UI, versi API lama, parameter ID, filter, sort, redirect, callback, file.
- Sinyal berhenti: crawl menyentuh logout dan aksi destruktif dimatikan, ffuf wordlist besar diskip, parameter guessing massal diskip.

### 6. JS bundle source map API tersembunyi

- Tujuan: frontend membawa peta API yang tidak diiklankan UI.
- Input: daftar JS dari crawl dan arsip, halaman utama tiap host prioritas.
- Output: js.txt, endpoints dari JS yang selisihnya lawan crawl, feature flag, nama role, route admin, versi API lama.
- Tools gratis: curl, rg pola api v1 v2 internal admin token key secret auth, browser DevTools Sources pretty print, gitleaks mode redaksi.
- Sinyal lanjut: route JS tidak dipanggil UI, source map terlink resmi di bundle, endpoint internal disebut client.
- Sinyal berhenti: source map tidak terlink jangan ditebak massal, secret yang ketemu diredaksi dan tidak dipakai login, kunci publik yang memang dirancang terbuka bukan temuan.

### 7. Arsip web

- Tujuan: permukaan lama yang masih hidup atau memberi petunjuk struktur.
- Input: domain in scope, URL historis.
- Output: wayback urls unik, path lama yang masih menjawab, file backup atau config yang terindeks, perubahan route antar waktu.
- Tools gratis: gau, waybackurls bila ada, pencarian mesin dengan operator site dan inurl.
- Sinyal lanjut: path lama masih 200, endpoint versi lama, file sensitif terindeks di host in scope.
- Sinyal berhenti: arsip pihak ketiga tidak disentuh aktif, isi arsip lama bukan bukti kondisi sekarang, verifikasi live sempit dulu.

### 8. Repo publik dan secret exposure

- Tujuan: kode dan konfigurasi publik yang terhubung resmi ke target.
- Input: organisasi repo yang disebut scope atau ditautkan situs resmi, package name, nama SDK.
- Output: daftar repo relevan, commit dan rilis terakhir, secret teredaksi dengan lokasi, dependensi dan versi.
- Tools gratis: git log diff blame, rg, gitleaks, semgrep rule terarah, trivy atau osv-scanner dependensi.
- Sinyal lanjut: repo resmi aktif, secret hidup formatnya, endpoint internal di config contoh, fix commit parsial.
- Sinyal berhenti: repo orang lain yang tidak terhubung scope tidak dikloning, secret tidak dipakai login atau transaksi, CVE dependensi saja bukan temuan tanpa jalur eksploitasi.

### 9. Mobile dan API

- Tujuan: permukaan yang tidak terlihat dari web, API versi lain, skema, websocket, GraphQL.
- Input: aplikasi resmi bila scope menyebutnya, traffic akun tes, skema OpenAPI atau GraphQL yang diterbitkan target.
- Output: daftar base URL API, versi, operasi skema, subscription websocket, field yang menerima ID dan filter.
- Tools gratis: proxy mitmproxy traffic akun tes sendiri, curl jq, rg di bundle dan repo resmi, introspeksi GraphQL hanya bila policy dan skema mengizinkan.
- Sinyal lanjut: API mobile lebih longgar dari web, versi lama masih hidup, operasi bulk dan export, field otoritatif dari client.
- Sinyal berhenti: aplikasi di luar scope tidak dibongkar, traffic pengguna asli tidak diambil, introspeksi yang dilarang policy berhenti.

### 10. Auth permukaan login reset MFA OAuth

- Tujuan: peta siklus hidup identitas sebelum probe apa pun.
- Input: halaman login daftar reset verifikasi email MFA OAuth SSO undangan, akun tes sendiri.
- Output: tabel flow auth, token yang diterbitkan, masa hidup, rotasi sesudah reset dan ganti password, binding OAuth state dan redirect.
- Tools gratis: browser, proxy akun tes, curl ulang request persis, openssl token sendiri.
- Sinyal lanjut: reset token bisa dipakai ulang, token lama hidup sesudah ganti password, OAuth redirect longgar, email belum terverifikasi dipercaya.
- Sinyal berhenti: brute force dan spraying dilarang, akun orang lain tidak disentuh, OTP dan password tidak masuk chat catatan laporan.

### 11. Role tenant objek

- Tujuan: siapa boleh apa terhadap objek siapa, ditulis sebelum probe.
- Input: akun tes solo dulu, role yang bisa dibuat sendiri, objek yang dibuat akun tes.
- Output: matriks aktor kali fitur kali data, daftar objek ID dan cara memperolehnya, tenant dan project boundary.
- Tools gratis: proxy repeater ubah satu variabel, curl script kontrol dulu, catatan matriks.
- Sinyal lanjut: sibling handler beda cek, export dan bulk lebih longgar, property level bocor, 403 tapi state berubah.
- Sinyal berhenti: lintas akun hanya dua dummy sendiri dan hanya bila disetujui, IDOR BOLA ditahan sesuai aturan solo yang berlaku, data asli tidak dibaca.

### 12. Flow uang

- Tujuan: state dan transisi tempat nilai dibuat, dipindah, dicairkan.
- Input: checkout, kupon, saldo, kuota, seat, payout, refund, undangan berbayar, akun tes.
- Output: gambar state transisi sah, field nilai dari client, titik idempotency, kriteria keuntungan dan kapan dicek ulang.
- Tools gratis: proxy repeater, Python script flow objek sendiri, curl urutan kontrol.
- Sinyal lanjut: harga atau poin dari client, kupon tetap hidup sesudah ambang berubah, capture dan void tidak idempotent, lompat langkah diterima.
- Sinyal berhenti: transaksi uang asli dan payout asli tidak dilakukan, nominal uji terkecil, flow pihak ketiga payment di luar scope berhenti di batasnya.

### 13. Fitur baru dan delta rilis

- Tujuan: permukaan termuda paling sedikit diburu dan paling mungkin salah guard.
- Input: changelog, rilis repo resmi, blog produk, scope yang baru diperluas, snapshot recon lama.
- Output: daftar delta host route fitur integrasi, tanggal perubahan, selisih snapshot lama lawan baru.
- Tools gratis: git log diff rilis, gau, subfinder pasif ulang, httpx host baru saja, catatan snapshot bertanggal.
- Sinyal lanjut: fitur integrasi webhook import export baru, scope baru ditambah, route JS baru tidak ada di UI.
- Sinyal berhenti: delta hanya metadata tanpa permukaan baru dicatat dan lewat, jangan recon ulang semua host tiap hari.

### 14. Disclosed dan known issue

- Tujuan: novelty dan duplikat dicek sebelum waktu habis.
- Input: disclosed report program, advisory, CVE, issue tracker, dokumentasi perilaku, kebijakan kelas keluar.
- Output: artefak novelty query tanggal sumber jumlah hasil, daftar root cause lama, sibling yang belum tertutup fix.
- Tools gratis: pencarian platform, bugbounty.wiki per kelas, rg di repo resmi, catatan sidik jari root cause.
- Sinyal lanjut: fix parsial, sibling handler tidak ikut diperbaiki, kelas yang sama di komponen baru.
- Sinyal berhenti: root cause sama dan perbaikan sama berarti duplikat, by design terdokumentasi berarti berhenti, satu gerbang novelty gagal berarti kandidat dibuang.

### 15. Prioritas permukaan

- Tujuan: 5 sampai 10 permukaan yang bisa dijelaskan kenapa dipilih, bukan semua host disapu rata.
- Input: semua artefak tahap 1 sampai 14.
- Output: peringkat permukaan dengan alasan, charter per permukaan, alokasi waktu, pemicu kunjungan ulang.
- Skor cepat tiap permukaan 0 sampai 2 per faktor: jangkauan penyerang, selisih privilege, kebaruan delta, kompleksitas logika, nilai objek atau uang, sedikitnya disclosed, kejelasan scope. Total tertinggi jalan dulu. Skor nol di kejelasan scope berarti tidak jalan walau total tinggi.
- Sinyal lanjut: permukaan baru, auth dan tenant jelas, flow uang atau objek bernilai, disclosed sedikit.
- Sinyal berhenti: permukaan ramai diburu tanpa delta, stack generik tanpa fitur khas, scope kabur, semua sel cakupan ditolak benar.

### 16. Catatan cakupan dan snapshot

- Tujuan: sesi berikut tidak mengulang dan vonis berhenti bisa diaudit.
- Input: artefak semua tahap, charter, probe, jalan buntu.
- Output: file catatan per program berisi scope, snapshot host route teknologi bertanggal, sel cakupan status, kata pencarian, sibling dibandingkan, sink tersentuh, jalan buntu alasan, belum dicek, pemicu kunjungan ulang.
- Tools gratis: Markdown, git lokal catatan, sha256sum artefak bukti.
- Sinyal lanjut: sel anomali, delta baru, aktor baru, gadget chain baru.
- Sinyal berhenti: vonis zonk final wajib ledger waktu kerja, akun atau instance aktif, peta role objek flow, minimal tiga lane dalam dites dengan artefak, disclosed dan diff dibaca, dead end spesifik. Tanpa ledger statusnya permukaan atau belum selesai.

## Pemilihan program dan skor peluang bayar

Lima faktor, satu nol total nol. Fee dan eligibility, fee submit 0 terbukti, signal cukup, KYC gratis hanya sesudah temuan. Permukaan aktif, akun bisa dibuat, fitur khas hidup, delta atau subsistem dalam ada. Novelty, disclosed sedikit atau sudut dalam belum ramai, prediksi duplikat di atas 30 persen buang kecuali High bukti live satu sesi tertulis. Dampak yang dibayar, kelas target masuk tabel reward dan batas negatifnya jelas. Jalur submit, slot tersedia, triage hidup, payout pernah terbukti. Fresh 30 sampai 60 hari hanya bonus, program lama boleh bila subsistem dalam belum ramai. Scout satu kandidat utama plus satu cadangan, predive maksimal 2 jam, setup maksimal 1 jam sebelum bukti permukaan aktif.

## Setup akun role dan keamanan operasional

Akun tes solo dulu, email alias program bila diminta, nama dan data uji jelas dummy, password tes hanya file mode 600 tidak masuk chat log laporan. Dua dummy sendiri hanya kelas lintas akun yang disetujui. Catat akun mana aktor mana di matriks, jangan campur sesi proxy antar aktor tanpa label. Header identifikasi sesuai policy. Bukti diredaksi Authorization cookie token password sebelum disimpan. Secret yang ketemu tidak dipakai. Stack uji dibersihkan sesudah zonk, bukti dan catatan tetap. Submit tetap go ahead eksplisit per laporan, skill mengumpulkan draf saja.

## Threat model ringkas sebelum probe

Tulis aktor, posisi awal realistis, aset, batas kepercayaan, entrypoint, sink, guard yang seharusnya ada, dampak satu kalimat. Charter anti pola mengurung tetap berlaku, satu charter model produk dan aliran uang, satu delta atau permukaan terlupakan, maksimal satu varian pola lama sebelum dua charter pertama selesai. Kartu pola dibuka sesudah sapuan permukaan, bukan menentukan permukaan pertama.

## Code review fuzzing property test

Code review mulai entrypoint dan writer reader field sensitif, sibling handler, guard yang hanya ada satu jalur, parser lawan guard, callback tanpa verifikasi asal, cache key tanpa tenant. rg dan semgrep rule terarah, hasil ditriase manual, commit persis dicatat. Fuzzing hanya parser dan input milik sendiri atau instance lokal, corpus kecil dari format sah, batas waktu dan memori jelas, crash direproduksi dan diminimalkan sebelum disebut temuan. Property test buat invariant yang bisa ditulis, saldo tidak negatif, kuota tidak terlampaui, token sekali pakai, transisi state hanya yang sah, otorisasi konsisten antar sibling. Fuzzing produksi dan payload destruktif dilarang.

## Chaining novelty PoC bukti

Primitif lead dicatat memberi apa butuh apa, pasangan gadget dicari di inventaris dengan batas waktu chain jelas, tidak ketemu berarti parkir dengan pemicu kunjungan ulang. Novelty sidik jari root cause komponen guard perbaikan, instance trivial perbaikan sama jangan laporan terpisah. PoC kontrol baseline, kontrol batas ditolak, serangan, oracle, kontras, di latest stable resmi provenance jelas setup bisa diulang dampak utuh bukan synthetic. Bukti terminal asli, redaksi kredensial, path netral, sha256 artefak.

## CVSS laporan triager dispute

CVSS vektor per metrik ditulis, bukan angka saja, privilege dan attack complexity jujur dari posisi penyerang. Laporan paket triase 30 detik, aset persis, aktor endpoint dampak satu kalimat, reproduksi bernomor, diharapkan lawan aktual, kontrol pembanding, dampak bisnis. Komunikasi triager singkat faktual, jawab pertanyaan dengan bukti baru, jangan debat severity tanpa fakta baru, jangan submit ulang temuan sama. Dispute hanya bila root cause beda atau dampak baru terbukti, tulis bedanya di paragraf pertama, lampirkan kontrol yang membedakan, terima vonis bila bukti beda tidak ada. Duplikat internal tidak bisa dilawan tanpa bukti mekanisme beda.

## Waktu berhenti memori hunt

Alokasi inventaris 15 persen, sapuan prioritas 55 persen, pendalaman 20 persen, sibling verifikasi kunci 10 persen, geser hanya dengan alasan tercatat. Berhenti permukaan saat alokasi habis tanpa sink atau batas, berhenti program hanya ledger zonk lengkap atau blocker keras terbukti. Memori hunt per program satu file hidup berisi scope, snapshot, matriks, sel cakupan, lead primitif, jalan buntu, disclosed dibaca, delta terakhir, pemicu kunjungan ulang. Sesi baru mulai dari file itu, bukan dari ingatan chat.

## Urutan pakai besok di Hermes

1. Preflight folder skill terbaca, SKILL dimuat, satu referensi kelas dan file ini bisa dibuka path relatif, tools P0 dicek, scope dan fee 0 terbukti, akun tes siap, file catatan cakupan dibuat.
2. Pilih satu program utama skor peluang bayar lima faktor, satu cadangan. Tulis scope tertulis tahap 1.
3. Recon pasif tahap 2 sampai 8, snapshot pertama, jangan scanner agresif.
4. Jalan manual sebagai user akun tes, tahap 9 sampai 12, matriks aktor dan flow uang ditulis sebelum probe.
5. Delta dan disclosed tahap 13 dan 14, novelty jam pertama.
6. Skor prioritas tahap 15, kunci 5 sampai 10 permukaan, buat charter anti pola mengurung.
7. Sapuan permukaan prioritas, kartu pola sesudah sapuan, lead masuk hipotesis dampak rebuttal kalimat bayar.
8. Tutup sesi dengan catatan cakupan tahap 16, ledger waktu, jalan buntu, pemicu kunjungan ulang. Draf saja, submit go ahead terpisah.

## Celah terbuka berurutan prioritas

1. Fuzzing native dan property test baru aturan dasar, belum ada harness contoh per bahasa dan corpus. Dampaknya sedang, tunggu target parser jelas.
2. Mobile belum dalam, belum ada alur APK IPA, pinning, deep link, storage lokal. Dampaknya tinggi hanya bila program mobile dipilih.
3. Cloud dan infra belum dalam, bucket, metadata, IAM, Kubernetes hanya singgungan kartu SSRF dan RCE. Dampaknya tinggi bila scope infra dipilih.
4. Smart contract dan kripto protokol di luar cakupan skill ini, kartu crypto token hanya token aplikasi. Jangan paksa masuk.
5. LLM dan agent surface belum ada kartu, tool calling, prompt injection, data exfil lewat integrasi. Dampaknya naik, perlu fondasi report berbayar sendiri sebelum kartu dibuat.
6. Dispute dan komunikasi triager baru aturan ringkas, belum ada contoh surat dan batas waktu follow up per platform.
7. Otomasi snapshot delta belum ada script, masih manual subfinder httpx gau dan diff catatan. Script baru dibuat sesudah satu hunt nyata membuktikan format snapshot stabil.
8. Sebaran platform fondasi bias HackerOne, Intigriti dan YesWeHack hampir nol terhitung. Kartu pola jangan dibaca sebagai peluang bayar platform lain.

## Sumber

- OWASP Authorization Testing Automation Cheat Sheet https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Testing_Automation_Cheat_Sheet.html
- PortSwigger authentication other mechanisms https://portswigger.net/web-security/authentication/other-mechanisms
- PortSwigger logic flaws examples https://portswigger.net/web-security/logic-flaws/examples/
- PortSwigger race conditions https://portswigger.net/web-security/race-conditions
- Project Zero 0 day in the wild variant analysis https://projectzero.google/2022/06/2022-0-day-in-wild-exploitationso-far.html
- HackerOne detailed platform standards https://docs.hackerone.com/en/articles/8369826-detailed-platform-standards
- Satisfice charter thread https://www.satisfice.com/blog/archives/5214
- Recon bug bounty snapshot delta https://ofjaaah.com/en/blog/recon-bug-bounty
- Bug bounty recon methodology scope sampai attack surface https://www.gauravjha.in/blog/bug-bounty-recon-methodology-2026
- Recon workflow pasif aktif JS https://securitycipher.com/2026/07/06/bug-bounty-recon-workflow-2026/
- Writeup dibayar secret di JS publik, recon scope subdomain JS https://medium.com/@theankitsaini16/a-secret-key-in-plain-sight-how-i-earned-my-first-200-finding-a-hidden-api-leak-97bd6b40dbb0?source=topic_portal---popular_stories---api_key---4-85--------------------5efd19df_f104_4be9_af45_6be06ddc3cdc----------------
