# HTTP smuggling dan desync

Kartu di file ini lolos syarat kuat. Tiap kartu dicek ke minimal 5 report asli dari minimal 3 program atau etalase berbeda, minimal 1 berbayar dengan nominal jelas, dan minimal 3 report independen, sesuai aturan kartu di SKILL.md. Fondasi kelas ini 49 report berbayar nominal jelas dengan rentang 250 sampai 20.000 dolar AS dan 13 pembanding negatif. Rincian lengkapnya ada di references/riset-http-smuggling-berbayar-2026-12-15.md dan references/riset-http-smuggling-negatif-2026-12-15.md.

Syarat kuat pembuka. Desync yang dibayar hampir selalu punya penutup bukti yang konkret. Konten penyerang diterima user bersih berikutnya, data atau sesi user lain sampai ke penyerang, atau parser inti terbukti memecah satu request menjadi dua di stack yang realistis. Timing yang beda, status code yang beda, dan oracle desync sendirian adalah versi lemahnya. Beberapa program bahkan menulis smuggling tanpa proven impact sebagai no bounty sejak awal. Permukaan juga menentukan harga. Domain auth, halaman login, CDN bersama, dan infrastruktur internal adalah konteks mahal. Host noninti, staging tanpa data, dan parser bug tanpa deployment konkret adalah konteks murah.

Silang cache poisoning disebut di sini tetapi tidak dobel. Kartu 1 memang berujung cache poisoning, tetapi reportnya dihitung di fondasi smuggling karena pemicu tembusnya adalah desync batas pesan. Report yang sama jangan dijumlah lagi sebagai fondasi baru saat kelas cache poisoning ditulis. Contoh batasnya PayPal report 622122 sebesar 9.700 dolar AS tidak dihitung di file ini karena weakness resminya uncontrolled resource consumption dan kelas utamanya cache poisoning dan DoS.

## Kartu 1. Desync jadi cache poisoning konten penyerang ke user lain

Bukti: 8 report, 4 program. PayPal, Apple, Microsoft Azure, Basecamp. Nominal jelas yang terbaca 1.700 sampai 20.000 dolar AS.

Report yang dibaca:

1. PayPal signin bypass fix, 20.000 dolar AS. Smuggling mengulang stored XSS lewat cached redirect sesudah fix pertama. https://hackerone.com/reports/510152
2. PayPal signin, 18.900 dolar AS. Request smuggling mengubah page request jadi cached redirect di halaman signin. https://hackerone.com/reports/488147
3. Apple business.apple.com, 12.000 dolar AS. CL.TE dengan Transfer-Encoding terobfuscasi jadi queue poisoning. https://medium.com/@StealthyBugs/http-request-smuggling-on-business-apple-com-and-others-2c43e81bcc52
4. Apple school.apple.com, 12.000 dolar AS. Teknik yang sama dibayar terpisah per domain. https://medium.com/@StealthyBugs/http-request-smuggling-on-business-apple-com-and-others-2c43e81bcc52
5. Apple mapsconnect.apple.com, 12.000 dolar AS. Domain ketiga dengan queue poisoning yang sama. https://medium.com/@StealthyBugs/http-request-smuggling-on-business-apple-com-and-others-2c43e81bcc52
6. Azure Front Door, 10.000 dolar AS. Content-Length ambigu jadi redirect poisoning global ke user bersih berikutnya. https://malicious.group/smuggling-through-the-front-door-achieving-global-redirect-poisoning-at-the-edge/
7. Azure Front Door bypass fix, 10.000 dolar AS. Host hasil smuggling masuk template error dan respons beracun terkirim ke user lain. https://malicious.group/smuggling-through-the-front-door-achieving-0-click-xss-with-cache-poisoning/
8. Basecamp 2, 1.700 dolar AS. Redirect X-Forwarded-Host hasil smuggling tersimpan di cache frontend. https://hackerone.com/reports/919175

Root cause: frontend, cache, dan backend tidak sepakat soal batas request. Sisa request penyerang terbaca sebagai awal request berikutnya, lalu respons redirect atau error berisi konten penyerang tersimpan dengan kunci cache milik URL bersih. Desync yang biasanya sesaat berubah jadi persisten.

Posisi penyerang: pihak luar yang bisa mengirim request malformed ke hostname di belakang cache atau CDN. Basecamp butuh user terautentikasi, sisanya cukup pihak luar.

Batas keamanan yang ditembus: dari request penyerang ke browser user bersih berikutnya di origin tepercaya, termasuk halaman signin dan hostname pelanggan CDN lain.

Bentuk bukti yang dibayar: request bersih kedua dari koneksi atau jaringan lain menerima redirect atau konten penyerang tanpa membuka link payload. PayPal dan Azure naik harga karena bypass fix dan permukaan login atau platform. Apple menunjukkan teknik yang sama di sibling domain aplikasi inti masih dibayar penuh per domain.

Batas versi yang cuma dihargai rendah atau informasional: konten hanya tampil ke koneksi penyerang sendiri, cache tidak pernah menyajikan respons beracun ke request bersih, dan Host reflection sendirian tanpa desync. Tanpa user bersih yang menerima konten, ini belum kartu ini dan silangnya ke cache poisoning tidak boleh diklaim dobel.

Daftar cek varian:

1. Buktikan request bersih kedua menerima konten penyerang, idealnya dari jaringan atau akun dummy yang berbeda.
2. Uji redirect yang dicache, error page platform, dan template yang memakai Host tanpa escape.
3. Uji header X-Forwarded-Host dan header host lain yang dibawa request sisipan ke respons redirect.
4. Sesudah fix, uji bypass dengan varian framing lain sebelum menganggap akar desync mati.
5. Petakan sibling domain aplikasi inti yang memakai stack proxy dan cache yang sama.
6. Catat kunci cache dan umur respons beracun, lalu berhenti sesudah bukti minimal terkumpul.

## Kartu 2. Response queue poisoning dan panen sesi lintas user

Bukti: 6 report, 6 target. Telecom diredaksi, situs besar diredaksi, GitLab, Slack, Zomato, New Relic. Nominal jelas yang terbaca 3.000 sampai 20.000 dolar AS.

Report yang dibaca:

1. Telecom besar diredaksi, 20.000 dolar AS. Header injection di header upstream jadi response queue poisoning dan token infrastruktur internal tercuri. https://portswigger.net/research/crlf-powered-desync-attacks
2. Situs besar diredaksi, 12.500 dolar AS. CRLF terenkode di path membuat peneliti menerima respons user terautentikasi lain. https://portswigger.net/research/making-http-header-injection-critical-via-response-queue-poisoning
3. GitLab, 7.000 dolar AS. Expect terobfuscasi membuat antrean respons kacau sampai video report kerentanan orang lain terbaca. https://portswigger.net/research/http1-must-die
4. Slack slackb.com, 6.500 dolar AS. CL.TE membuat cookie sesi request korban berikutnya bisa dipanen otomatis. https://hackerone.com/reports/737140
5. Zomato api.zomato.com, 5.000 dolar AS. CL.TE verb DELETE mengarahkan request korban ke collaborator lengkap dengan token akses. https://hackerone.com/reports/771666
6. New Relic login.newrelic.com, 3.000 dolar AS. Smuggling di permukaan login berujung pencurian password. https://hackerone.com/reports/498052

Root cause: batas request bergeser di koneksi backend bersama sehingga request korban menempel ke prefix smuggling penyerang, atau respons korban bergeser satu antrean dan terkirim ke penyerang. Koneksi bersama dan keep alive adalah bahan bakarnya.

Posisi penyerang: pihak luar yang berbagi pool koneksi backend dengan user sah. Korban cukup memakai layanan seperti biasa.

Batas keamanan yang ditembus: sesi, cookie, token, password, dan data privat user lain, sampai token infrastruktur internal pada kasus telecom.

Bentuk bukti yang dibayar: data atau sesi user lain benar benar sampai ke penyerang. GitLab dibayar sesudah report privat orang lain terbaca, Slack dan Zomato sesudah cookie dan token terbukti bisa dipanen, telecom sesudah token internal tercuri. Untuk hunt sendiri, bukti minimal dengan akun dummy sendiri sudah cukup dan panen massal tidak perlu diulang.

Batas versi yang cuma dihargai rendah atau informasional: klaim CL.TE dengan daftar dampak generik tanpa token korban, cache beracun, atau respons user lain, seperti Brave publishers yang berhenti informative. Timing dan status code yang beda saja belum masuk kartu ini.

Daftar cek varian:

1. Uji prefix smuggling yang membuat request berikutnya menempel dan membawa cookie atau token dummy.
2. Uji verb langka seperti DELETE dan tab prefix Transfer-Encoding, verb umum yang bersih belum menutup kartu ini.
3. Cari permukaan login dan auth, desync di sana dibaca triager sebagai pencurian kredensial.
4. Buktikan satu respons atau data dummy lintas akun, lalu berhenti dan laporkan.
5. Catat apakah pool koneksi backend dipakai bersama antar user atau terkunci per koneksi.
6. Bila terkunci koneksi atau IP, lihat pola cadangan client side desync lewat browser korban.

## Kartu 3. Parser server inti dan library HTTP

Bukti: 15 report, 3 etalase. Internet Bug Bounty 11 report, Node.js 3 report, Microsoft Kestrel 1 report. Nominal jelas yang terbaca 250 sampai 10.000 dolar AS.

Report yang dibaca:

1. ASP.NET Core Kestrel, 10.000 dolar AS. Newline tunggal di chunk extension salah dibaca parser, CVSS 9.9. https://www.praetorian.com/blog/how-i-found-the-worst-asp-net-vulnerability-a-10k-bug-cve-2025-55315/
2. Tomcat trailer oversized, 4.660 dolar AS. Trailer melebihi batas memicu error dan sisa byte jadi request kedua. https://hackerone.com/reports/2280391
3. Tomcat client side desync, 4.660 dolar AS. POST tidak lengkap memicu respons error berisi data request user sebelumnya. https://hackerone.com/reports/2327341
4. Tomcat trailer header, 4.660 dolar AS. Trailer tidak diparsir benar sehingga satu request diperlakukan sebagai banyak request. https://hackerone.com/reports/2299692
5. Apache HTTPD, 4.000 dolar AS. Koneksi tidak ditutup sesudah error membuang body, sisa byte jadi smuggling. https://hackerone.com/reports/1667974
6. Apache mod_proxy_ajp, 2.400 dolar AS. Batas request ditafsirkan beda antara HTTP dan AJP. https://hackerone.com/reports/1594627
7. Node llhttp header kosong CR saja, 1.800 dolar AS. Carriage return tanpa line feed memisahkan field header dan menyembunyikan Transfer-Encoding. https://hackerone.com/reports/2032842
8. Node llhttp parsing header fields, 1.800 dolar AS. Header tanpa terminator yang benar membuat Transfer-Encoding terobfuscasi. https://hackerone.com/reports/1888760
9. Node Transfer-Encoding parsing, 1.800 dolar AS. Parsing Transfer-Encoding cacat membuka smuggling, CVE resmi. https://hackerone.com/reports/1630668
10. Node delimiting header fields, 1.800 dolar AS. Pembatasan field header yang longgar menggeser batas pesan. https://hackerone.com/reports/1630669
11. Node multi line Transfer-Encoding, 1.800 dolar AS. Transfer-Encoding multi line ditangani salah oleh parser. https://hackerone.com/reports/1630667
12. Apache mod_proxy request line, 1.200 dolar AS. Karakter kontrol pseudo header HTTP/2 jadi request line baru di HTTP/1.1. https://hackerone.com/reports/1391549
13. Node.js potential smuggling, 250 dolar AS. Potensi smuggling severity Low di parser Node. https://hackerone.com/reports/1002188
14. Node.js spasi sebelum colon, 250 dolar AS. Spasi sebelum colon diterima parser dan menyembunyikan Transfer-Encoding. https://hackerone.com/reports/1238709
15. Node.js chunk extension, 250 dolar AS. Line feed di chunk extension membelah request sampai route admin yang diblokir proxy tercapai. https://hackerone.com/reports/1238099

Root cause: parser inti longgar membaca terminator baris, trailer, chunk extension, dan Transfer-Encoding. CR tunggal, LF tunggal, spasi sebelum colon, header multi line, dan error handling yang meninggalkan sisa byte semuanya menggeser batas pesan dibanding proxy di depannya.

Posisi penyerang: pihak luar yang bisa mengirim request malformed ke aplikasi di belakang proxy, atau peneliti yang menguji parser langsung dengan stack proxy yang realistis.

Batas keamanan yang ditembus: kesepakatan batas pesan antara proxy frontend dan backend, termasuk route admin yang diblokir proxy pada kasus chunk extension Node.

Bentuk bukti yang dibayar: satu request terbukti jadi dua di backend, dua respons dan dua entri access log, route terlarang tercapai, atau CVE dan CVSS tinggi dari vendor. Harga ditentukan etalase dan deployment yang ditunjukkan. Kelas yang sama dibayar 250 dolar AS di vendor Node, 1.800 dolar AS lewat Internet Bug Bounty, dan 10.000 dolar AS di Kestrel.

Batas versi yang cuma dihargai rendah atau informasional: parser bug tanpa deployment konkret berhenti di minimum vendor. Di sisi client, curl adalah etalase paling keras, analisis TE plus CL tanpa pasangan parser konkret dan konfigurasi nondefault berhenti informative atau not applicable walau severity klaimnya tinggi.

Daftar cek varian:

1. Uji CR tunggal dan LF tunggal sebagai terminator di header dan chunk extension.
2. Uji trailer header oversized dan jalur error yang meninggalkan sisa byte sebagai request baru.
3. Uji obfuscation Transfer-Encoding, spasi sebelum colon, multi line, dan header cacat sebelum framing header.
4. Uji koneksi yang tidak ditutup sesudah error membuang body request.
5. Selalu tunjukkan pasangan proxy konkret dan route atau data yang tercapai, bukan skenario intermediary hipotetis.
6. Bandingkan etalase sebelum submit, vendor langsung dan Internet Bug Bounty bisa beda harga berkali lipat untuk kelas yang sama.

## Kartu 4. Header injection CRLF naik jadi desync

Bukti: 8 report, 7 target. Telecom diredaksi, situs besar diredaksi, Cloudflare dua report, layanan streaming diredaksi, target IP locked diredaksi, toko pakaian diredaksi, produsen ponsel diredaksi. Nominal jelas yang terbaca 500 sampai 20.000 dolar AS.

Report yang dibaca:

1. Telecom besar diredaksi, 20.000 dolar AS. CRLF masuk custom header upstream lalu request kedua utuh disuntikkan. https://portswigger.net/research/crlf-powered-desync-attacks
2. Situs besar diredaksi, 12.500 dolar AS. CRLF terenkode di path masuk request upstream dan antrean respons kacau. https://portswigger.net/research/making-http-header-injection-critical-via-response-queue-poisoning
3. Cloudflare Transform Rules, 6.000 dolar AS. Hex escape concat jadi CRLF dan Transfer-Encoding disuntikkan lewat rules engine. https://hackerone.com/reports/1478633
4. Layanan streaming diredaksi, 5.000 dolar AS. CRLF di path plus 0.CL terkunci koneksi dipindah ke browser korban sampai PII tercuri. https://portswigger.net/research/crlf-powered-desync-attacks
5. Target IP locked diredaksi, 3.255 dolar AS. HTTP/2 plus Expect injeksi membuat desync terkunci IP hidup dari browser korban. https://portswigger.net/research/crlf-powered-desync-attacks
6. Cloudflare Origin Rules, 3.100 dolar AS. Parameter host_header menerima CRLF dan request dismuggle melewati Cloudflare Access. https://hackerone.com/reports/1575912
7. Toko pakaian diredaksi, 2.200 dolar AS. Satu Transfer-Encoding hasil injeksi melahirkan CL.TE dan email user berikutnya diganti. https://portswigger.net/research/crlf-powered-desync-attacks
8. Produsen ponsel diredaksi, 500 dolar AS. Injeksi Transfer-Encoding membuat CL.TE, blind XSS pingback global, lalu account takeover. https://portswigger.net/research/crlf-powered-desync-attacks

Root cause: nilai yang dikontrol penyerang, path, custom header upstream, parameter konfigurasi, dan fungsi rules engine, diteruskan ke request upstream tanpa membuang CRLF. Penyerang keluar dari request pertama, menyuntikkan Transfer-Encoding atau request kedua utuh, dan framing pesan berubah total.

Posisi penyerang: pihak luar, atau pengguna sah fitur konfigurasi seperti Transform Rules dan Origin Rules yang parameternya tidak divalidasi.

Batas keamanan yang ditembus: framing request upstream, kontrol akses edge seperti Cloudflare Access, akun user hidup, dan data PII domain inti.

Bentuk bukti yang dibayar: header injection terbukti jadi desync lintas user. Token internal tercuri, respons user lain diterima, email user diganti, atau blind XSS pingback dari user hidup. Satu header injeksi cukup, yang dinilai triager adalah request kedua yang lahir, bukan refleksi CRLFnya.

Batas versi yang cuma dihargai rendah atau informasional: Host header berubah dan jawaban 421 bukan desync, seperti JamieWeb yang berhenti informative. Header injection yang berhenti di cookie tossing, redirect, atau refleksi tidak dihitung di kelas ini. Injeksi yang butuh mengontrol opsi client sendiri juga lemah, seperti kasus curl yang ditutup not applicable.

Daftar cek varian:

1. Uji CRLF terenkode di path yang diteruskan ke request upstream.
2. Petakan custom header upstream yang nilainya berasal dari input user.
3. Uji escape sequence di rules engine dan parameter host di API konfigurasi.
4. Suntikkan satu Transfer-Encoding saja dan buktikan CL.TE lahir, jangan berhenti di header tambahan yang tampil.
5. Susun request kedua utuh dengan keep alive dan buktikan responsnya bergeser ke user dummy lain.
6. Bila desync terkunci koneksi atau IP, uji eksekusi dari browser korban dengan gadget yang tersedia.

## Kartu 5. Expect dan zero length desync

Bukti: 7 report, 7 program. T-Mobile, Akamai, Google Cloud, EXNESS, GitLab, LastPass, layanan streaming diredaksi. Nominal jelas yang terbaca 5.000 sampai 12.000 dolar AS.

Report yang dibaca:

1. T-Mobile, 12.000 dolar AS. Expect polos membuat frontend mengabaikan Content-Length sementara backend membacanya. https://portswigger.net/research/http1-must-die
2. Akamai CDN, 9.000 dolar AS. Expect terobfuscasi membuat backend berhenti membaca body dan sisa body jadi request berikutnya. https://portswigger.net/research/http1-must-die
3. Google Cloud Load Balancer, 8.500 dolar AS. TE.0, backend mengabaikan Transfer-Encoding dan isi chunk jadi request sisipan melewati IAP. https://www.bugcrowd.com/blog/unveiling-te-0-http-request-smuggling-discovering-a-critical-vulnerability-in-thousands-of-google-cloud-websites/
4. EXNESS, 7.500 dolar AS. 0.CL sederhana di belakang WAF cloud dibayar maksimum program. https://portswigger.net/research/http1-must-die
5. GitLab, 7.000 dolar AS. Expect terobfuscasi 0.CL membocorkan report kerentanan orang lain. https://portswigger.net/research/http1-must-die
6. LastPass auth.lastpass.com, 5.000 dolar AS. CL.0 lewat Expect terobfuscasi memberi kontrol konten domain autentikasi. https://portswigger.net/research/http1-must-die
7. Layanan streaming diredaksi, 5.000 dolar AS. 0.CL terkunci koneksi dieksekusi dari browser korban sampai PII tercuri. https://portswigger.net/research/crlf-powered-desync-attacks

Root cause: satu sisi menganggap body panjang nol sementara sisi lain membacanya. Expect polos, Expect terobfuscasi, dan Transfer-Encoding yang diabaikan backend semuanya membuat sisa body terbaca sebagai awal request berikutnya.

Posisi penyerang: pihak luar ke situs di belakang CDN atau load balancer. Kasus streaming memakai halaman yang dikunjungi korban sebagai kendaraan.

Batas keamanan yang ditembus: CDN dan origin pelanggan termasuk domain auth, Identity-Aware Proxy, dan kerahasiaan report peneliti lain.

Bentuk bukti yang dibayar: konten domain auth dikontrol penyerang, data privat orang lain terbaca, token sesi ikut terkirim ke collaborator, atau akar masalah terbukti di CDN bersama. Akamai membayar laporan akarnya 9.000 dolar AS dan teknik yang sama menghasilkan 74 bounty terpisah di pelanggannya, angka total itu tidak dihitung sebagai satu report di fondasi ini. Ini keluarga termahal dan termuda di daftar, semua dari 2024 ke atas, dan EXNESS bahkan dibayar maksimum walau weaponization awalnya hanya sampai DoS.

Batas versi yang cuma dihargai rendah atau informasional: Expect yang hanya membocorkan banner dan header respons internal bisa dinilai by design, seperti kasus Netlify. Desync response di jalur proxy CONNECT yang sempit juga berhenti informative di curl. Oracle timing tanpa konten, data, atau sesi yang berpindah belum cukup di program yang menuntut proven impact.

Daftar cek varian:

1. Uji Expect polos dan Expect terobfuscasi pada stack CDN dan load balancer yang sama.
2. Uji backend yang mengabaikan Transfer-Encoding sepenuhnya, keluarga TE.0.
3. Prioritaskan domain auth, login, dan permukaan di belakang lapisan auth seperti IAP.
4. Buktikan sisa body jadi request berikutnya dengan penanda yang hanya bisa muncul dari request sisipan.
5. Kejar penutup bukti konten user bersih, data privat dummy, atau token dummy, jangan berhenti di timing.
6. Periksa staging dan nonproduksi juga, T-Mobile membayar 12.000 dolar AS di domain nonproduksi.

## Kartu 6. Downgrade dan terjemahan protokol

Bukti: 5 report, 5 program. Basecamp, Cloudflare, target IP locked diredaksi, Apache mod_proxy_ajp, Apache mod_proxy. Nominal jelas yang terbaca 1.200 sampai 7.500 dolar AS.

Report yang dibaca:

1. Basecamp, 7.500 dolar AS. Downgrade HTTP/2 ke HTTP/1.1 menghidupkan lagi ambiguitas panjang pesan, severity Critical. https://hackerone.com/reports/1211724
2. Cloudflare internal, 7.000 dolar AS. H2.0 desync di infrastruktur internal dan redirect beracun tersimpan di cache file JavaScript. https://portswigger.net/research/http1-must-die
3. Target IP locked diredaksi, 3.255 dolar AS. HTTP/2 plus Expect injeksi menghasilkan desync yang dieksekusi dari browser korban. https://portswigger.net/research/crlf-powered-desync-attacks
4. Apache mod_proxy_ajp, 2.400 dolar AS. Batas request ditafsirkan beda antara HTTP dan AJP. https://hackerone.com/reports/1594627
5. Apache mod_proxy, 1.200 dolar AS. Karakter kontrol pseudo header HTTP/2 diterjemahkan jadi request line baru. https://hackerone.com/reports/1391549

Root cause: batas pesan lahir ulang saat protokol diterjemahkan. Pseudo header HTTP/2 yang membawa spasi atau CRLF menjadi request line atau header framing baru di HTTP/1.1, dan terjemahan HTTP ke AJP menggeser tafsir batas request. Permukaan depannya terlihat modern, upstreamnya yang rapuh.

Posisi penyerang: pengirim HTTP/2 dari luar, atau pemilik halaman yang membuat browser korban mengirim request pemicu pada kasus IP locked.

Batas keamanan yang ditembus: frontend modern dan backend HTTP/1.1 atau AJP, infrastruktur internal CDN, dan sesi korban di iframe target.

Bentuk bukti yang dibayar: desync terbukti sesudah terjemahan, bukan sekadar header aneh yang diteruskan. Cloudflare membayar walau nominalnya jauh di bawah dampaknya, lebih dari 24.000.000 situs terekspos menurut paper dan patch keluar dalam hitungan jam. Cache frontend pada kasus itu justru pemicu serangan, bukan penghalangnya.

Batas versi yang cuma dihargai rendah atau informasional: header framing yang tersisa sesudah redirect tanpa batas pesan yang bergeser ditutup not applicable di curl. Tunneling h2c yang melewati inspeksi juga bukan desync, Cloudflare membayar 1.500 dolar AS untuk itu tetapi tegas mereklasifikasinya bukan smuggling. Known issue kompatibilitas seperti AWS ALB dan IIS bisa membunuh bounty di vendor platform.

Daftar cek varian:

1. Uji spasi dan CRLF di pseudo header HTTP/2 yang diterjemahkan ke HTTP/1.1.
2. Periksa framing hasil terjemahan, Content-Length dan Transfer-Encoding yang lahir atau hilang di upstream.
3. Uji jalur terjemahan lain seperti AJP dan h2c, lalu bedakan tunneling dari desync yang sebenarnya.
4. Periksa peran cache frontend, kadang menghalangi desync dan kadang justru menyimpannya.
5. Uji Expect injeksi di HTTP/2 untuk desync yang terkunci IP.
6. Buktikan batas pesan benar benar bergeser di backend, bukan hanya header sisa yang terlihat.

## Pola cadangan

Pola client side desync lewat browser korban, lemah sebagai kartu sendiri. Bukti 4 report, Azure Front Door CDN 7.500 dolar AS, layanan streaming 5.000 dolar AS, Tomcat 4.660 dolar AS, dan target IP locked 3.255 dolar AS. Jumlahnya belum 5 dan mekanismenya tumpang tindih kartu lain, tetapi pelajarannya besar. Desync yang terkunci koneksi atau IP dan biasanya mati di triage hidup lagi bila dieksekusi dari browser korban sendiri.

Pola bypass fix desync, lemah sebagai kartu sendiri. Bukti 3 report, PayPal 20.000 dolar AS, Azure Front Door 10.000 dolar AS, dan produsen ponsel 500 dolar AS. Nominalnya besar tetapi jumlahnya belum cukup. Sesudah fix pertama, akar framing wajib diuji ulang dengan varian lain, dan duplicate yang fixnya tidak tuntas masih bisa dibayar kecil sesudah alur rekreasi dibuktikan lagi.

Pola desync terbukti di host noninti tanpa rantai dampak, lemah. Bukti GSA labs.data.gov 750 dolar AS, X pscp.tv 560 dolar AS, Visma 500 dolar AS, dan Lob vpn.lob.com 500 dolar AS. Desyncnya nyata dan dibayar, tetapi tanpa cache beracun, sesi tercuri, atau permukaan sensitif harganya berhenti di ratusan.

Pola eskalasi perintah internal dari universal redirect, lemah. Bukti satu report MDM privat 17.050 dolar AS, awalnya universal redirect senilai 2.000 dolar AS lalu dieskalasi sampai perintah MDM apa pun ke device terdaftar. Redirect hasil desync adalah pintu, perintah internal adalah harga, tetapi satu report belum jadi kartu.

Pola sibling domain dan host anak perusahaan, lemah sebagai kartu sendiri. Apple membayar teknik yang sama per domain aplikasi inti dan pola itu sudah masuk Kartu 1. Mail.ru canpol.deti.mail.ru dibayar 5.000 dolar AS dan host video lama X dibayar 560 dolar AS menunjukkan host anak dan host lama sering luput dari hardening induk, tetapi nilai pengulangannya tergantung program dan permukaan.

## Batas negatif yang mengikat semua kartu

Tiga belas pembanding negatif diringkas di file riset negatif. Batas berulangnya klaim desync dengan daftar dampak generik tanpa bukti lintas user berhenti informative seperti Brave publishers, Host header berubah dan jawaban 421 bukan desync seperti JamieWeb, parser client tanpa pasangan parser konkret dan konfigurasi nondefault berhenti di curl yang menyumbang 6 dari 13 kasus negatif, dampak platform besar tetap nol bila permukaannya di luar scope seperti Netlify, banner dan header internal bisa dinilai by design, known issue kompatibilitas seperti AWS ALB dan IIS tidak dipatch demi client lama, label smuggling di judul tidak menentukan kelas seperti reklasifikasi Cloudflare, dan template kebijakan Monzo serta Intigriti menolak smuggling tanpa proven impact sejak awal. Kartu kuat di file ini semuanya melewati batas itu dengan konten ke user bersih, data atau sesi user lain, atau parser yang terbukti memecah request di stack realistis.

## Ringkasan hitungan kelas

49 report berbayar nominal jelas, rentang 250 sampai 20.000 dolar AS, median sampel 5.000 dolar AS. Median sampel tinggi karena writeup dan paper riset cenderung mempublikasikan kasus besar, pembanding pasar bugbounty.wiki mencatat median 655 dolar AS untuk kelas Smuggling dan CRLF. HackerOne 29 report, sisanya 20 report dari paper PortSwigger, writeup peneliti, MSRC, Apple direct, Google, Akamai, dan Bugcrowd. Targetnya sekitar 28 nama berbeda dan 7 kasus programnya diredaksi atau privat di sumber. Intigriti dan YesWeHack 0 report inti karena yang terbaca hanya kebijakan. Pembanding negatif 13 kasus, 8 report individual informative atau not applicable, 3 kasus scope dan known issue, dan 2 kasus kebijakan dan reklasifikasi. Kartu kuat 6, tiap kartu minimal 5 report, minimal 3 program atau etalase, minimal 3 report independen, dan minimal 1 berbayar nominal jelas. Pola cadangan 5, semuanya ditandai lemah. Silang cache poisoning pada Kartu 1 disebut tetapi tidak dobel dihitung antar kelas.
