# Riset report HTTP request smuggling dan desync berbayar, 15 Des 2026

## Angka dulu

49 report inti terverifikasi berbayar dengan nominal jelas. Rentangnya 250 sampai 20.000 dolar AS, median sampel ini 5.000 dolar AS. Median sampel tinggi karena writeup dan paper riset cenderung mempublikasikan kasus besar. Sebagai pembanding pasar, bugbounty.wiki mencatat kelas Smuggling dan CRLF punya 42 report berbayar publik dengan median 655 dolar AS, kuartil bawah 200 dolar AS, kuartil atas 2.475 dolar AS, dan tertinggi 18.900 dolar AS pada potongan dataset itu. Total Apple 36.000 dolar AS di file ini dipecah jadi tiga report 12.000 dolar AS per domain sesuai writeup peneliti.

Sebaran sumbernya HackerOne 29 report, sisanya 20 report dari paper PortSwigger, writeup peneliti, MSRC, Apple direct, Google, Akamai, dan Bugcrowd. Target dan programnya sekitar 28 nama berbeda bila target redaksi dihitung terpisah, di antaranya PayPal, Apple, Microsoft Azure, Cloudflare, Basecamp, Slack, GitLab, T-Mobile, Akamai, LastPass, Google Cloud, EXNESS, Mail.ru, Zomato, New Relic, Internet Bug Bounty, Node.js, GSA, X, Visma, dan Lob. Tujuh kasus programnya diredaksi atau privat di sumber, yaitu MDM privat, redacted.net, telecom, toko pakaian, produsen ponsel, layanan streaming, dan target IP locked. Kasus redaksi tetap dihitung karena nominal dan mekanismenya terbaca persis dari paper peneliti, tetapi tidak dipakai untuk mengklaim nama program.

Catatan sumber apa adanya. Pintu masuknya daftar CyberSIXT teknik request smuggling yang mencatat 90 report dan 24 bounty tampil, daftar top request smuggling HackerOne, kelas request smuggling bugbounty.wiki, paper PortSwigger HTTP/1.1 Must Die dan CRLF Powered Desync, writeup Azure Front Door, writeup Apple, blog Bugcrowd TE.0, dan writeup Praetorian Kestrel. Intigriti dan YesWeHack tidak menghasilkan report individual berbayar dengan nominal terbaca di sesi ini, yang terbaca kebijakan programnya dan masuk file negatif. Bugcrowd masuk lewat T-Mobile di paper PortSwigger dan disclosure FoxyCart yang nominalnya tidak terbaca sehingga tidak dihitung.

Batas kelas yang dipakai. Dihitung bila ada desync batas request atau respons, request splitting, response queue poisoning, client side desync, HTTP/2 downgrade desync, Expect dan zero length desync, atau header injection yang terbukti naik jadi desync. Header injection yang berhenti di cookie tossing, host header, atau redirect tidak dihitung. Cache poisoning dihitung hanya bila pemicunya desync atau header framing invalid yang mengacaukan batas pesan. Report parser library dihitung karena batas yang ditembus adalah proxy dan backend yang memakai parser itu, walau dampaknya bergantung deployment.

## Daftar inti

### 1. Telecom besar, header injection di header upstream jadi response queue poisoning

Platform program diredaksi, paper PortSwigger 5 Agu 2026. Payout 20.000 dolar AS.
URL asli https://portswigger.net/research/crlf-powered-desync-attacks

Posisi penyerang pihak luar. Batas yang ditembus infrastruktur internal telecom dan sesi user lain. Mekanismenya injeksi CRLF masuk ke custom header upstream, penyerang keluar dari request pertama lalu menyuntikkan request kedua utuh sehingga antrean respons kacau. Bukti dampaknya eksploitasi 500 koneksi selama lebih dari 20 menit sampai token akses infrastruktur internal tercuri. Diterima karena header injection tidak berhenti sebagai refleksi, melainkan jadi pencurian token lintas user.

Pola CRLF di header upstream naik jadi response queue poisoning.

### 2. PayPal signin, bypass fix pertama mengulang stored XSS lewat cache

Platform HackerOne, report 510152. Disclosed 7 Agu 2019. Payout total 20.000 dolar AS, bounty 18.900 plus bonus 1.100.
URL asli https://hackerone.com/reports/510152

Posisi penyerang pihak luar. Batas yang ditembus halaman signin paypal.com dan user sah berikutnya. Mekanismenya request smuggling mengubah page request jadi cached redirect berisi konten penyerang sesudah fix pertama. Bukti dampaknya stored XSS di halaman login utama menurut ringkasan PayPal. Diterima karena bypass fix membuktikan akar desync belum mati dan konten penyerang tampil di origin paling sensitif. Silangnya cache poisoning dan XSS, inti tembusnya desync.

Pola bypass fix desync di permukaan login.

### 3. PayPal signin, request smuggling jadi cached redirect

Platform HackerOne, report 488147. Disclosed 7 Agu 2019. Payout 18.900 dolar AS.
URL asli https://hackerone.com/reports/488147

Posisi penyerang pihak luar. Batas yang ditembus frontend caching PayPal dan halaman signin. Mekanismenya konfigurasi frontend dan caching membuat request smuggling mengubah page request jadi cached redirect. Bukti dampaknya user sah menerima konten penyerang di signin. Diterima karena desync berubah jadi konten persisten di origin korban tanpa korban membuka link payload.

Pola desync plus cache mengubah reflected jadi stored.

### 4. MDM privat, universal redirect dieskalasi jadi perintah MDM apa pun

Platform program privat, writeup 2020. Payout 17.050 dolar AS.
URL asli https://medium.com/@ricardoiramar/the-powerful-http-request-smuggling-af208fafa142

Posisi penyerang pihak luar ke server Mobile Device Management. Batas yang ditembus server MDM dan semua device yang terdaftar. Mekanismenya HTTP request smuggling awalnya hanya universal redirect senilai 2.000 dolar AS, lalu dieskalasi sampai penyerang bisa mengirim perintah MDM apa pun ke device terdaftar. Bukti dampaknya kompromi penuh MDM menurut ringkasan Intigriti Bug Bytes. Diterima karena eskalasi dampaknya konkret ke kontrol device, bukan berhenti di redirect. Catatan apa adanya, nominal dan eskalasi terbaca dari ringkasan Intigriti, programnya privat.

Pola redirect hasil desync adalah pintu, perintah internal adalah harga.

### 5. Situs besar diredaksi, header injection path jadi response queue poisoning

Platform program diredaksi, paper PortSwigger 22 Sep 2022. Payout 12.500 dolar AS.
URL asli https://portswigger.net/research/making-http-header-injection-critical-via-response-queue-poisoning

Posisi penyerang pihak luar. Batas yang ditembus backend situs trafik tinggi dan respons user terautentikasi lain. Mekanismenya CRLF terenkode di path masuk request upstream, penyerang menutup request pertama dengan keep alive lalu menyusun request kedua utuh. Bukti dampaknya peneliti sesekali menerima respons yang ditujukan ke user terautentikasi lain. Diterima karena header injection terbukti jadi desync lintas user, target dipatch kurang dari 24 jam.

Pola CRLF di path plus keep alive sama dengan request kedua.

### 6. T-Mobile, 0.CL lewat Expect polos di domain nonproduksi

Platform Bugcrowd menurut paper PortSwigger 6 Agu 2025. Payout 12.000 dolar AS.
URL asli https://portswigger.net/research/http1-must-die

Posisi penyerang pihak luar. Batas yang ditembus server preproduction T-Mobile. Mekanismenya header Expect membuat frontend mengabaikan Content-Length sementara backend membacanya, body penyerang jadi awal request berikutnya. Bukti dampaknya desync 0.CL terbukti di domain nonproduksi dan dibayar kompetitif untuk kelas domain itu. Diterima karena permukaan staging tetap membawa batas kepercayaan yang sama.

Pola Expect polos memisahkan tafsir panjang body.

### 7. Apple business.apple.com, CL.TE queue poisoning

Platform Apple direct, writeup 5 Apr 2022. Payout 12.000 dolar AS untuk domain ini.
URL asli https://medium.com/@StealthyBugs/http-request-smuggling-on-business-apple-com-and-others-2c43e81bcc52

Posisi penyerang pihak luar. Batas yang ditembus aplikasi bisnis Apple dan user berikutnya. Mekanismenya CL.TE dengan transformasi Transfer-Encoding memakai newline lalu spasi di nama header, path smuggling memakai redirect yang mencerminkan Host. Bukti dampaknya queue poisoning yang mengacaukan antrean respons. Diterima karena teknik yang sama bekerja di aplikasi inti Apple. Total tiga domain 36.000 dolar AS dipecah per domain sesuai writeup peneliti.

Pola obfuscation Transfer-Encoding yang lolos frontend.

### 8. Apple school.apple.com, CL.TE queue poisoning

Platform Apple direct, writeup 5 Apr 2022. Payout 12.000 dolar AS untuk domain ini.
URL asli https://medium.com/@StealthyBugs/http-request-smuggling-on-business-apple-com-and-others-2c43e81bcc52

Posisi, batas, dan mekanisme sama dengan business.apple.com, targetnya aplikasi sekolah Apple. Bukti dampaknya queue poisoning di domain kedua. Diterima sebagai report terpisah per domain menurut writeup peneliti.

Pola satu teknik, banyak aplikasi inti, dibayar per domain.

### 9. Apple mapsconnect.apple.com, CL.TE queue poisoning

Platform Apple direct, writeup 5 Apr 2022. Payout 12.000 dolar AS untuk domain ini.
URL asli https://medium.com/@StealthyBugs/http-request-smuggling-on-business-apple-com-and-others-2c43e81bcc52

Posisi, batas, dan mekanisme sama dengan dua domain Apple sebelumnya, targetnya Maps Connect. Bukti dampaknya queue poisoning di domain ketiga. Diterima sebagai report terpisah per domain menurut writeup peneliti.

Pola varian yang sama di sibling domain masih bernilai penuh.

### 10. Azure Front Door, Content-Length ambigu jadi redirect poisoning global

Platform Microsoft MSRC, VULN-152925. Dilaporkan 27 Apr 2025. Payout 10.000 dolar AS.
URL asli https://malicious.group/smuggling-through-the-front-door-achieving-global-redirect-poisoning-at-the-edge/

Posisi penyerang pihak luar yang mengirim request malformed ke hostname di belakang Azure Front Door. Batas yang ditembus user bersih berikutnya di hostname tepercaya. Mekanismenya Content-Length ambigu dan body berisi request kedua membuat URL absolut request sisipan memengaruhi redirect untuk request bersih lain. Bukti dampaknya user lain diarahkan ke infrastruktur penyerang tanpa membuka link payload. Diterima karena bugnya kelas platform CDN, bukan satu situs pelanggan.

Pola desync di edge CDN meracuni redirect lintas user.

### 11. Azure Front Door, bypass fix jadi error page XSS lintas user

Platform Microsoft MSRC, VULN-157984. Bounty 28 Agu 2025 menurut writeup. Payout 10.000 dolar AS.
URL asli https://malicious.group/smuggling-through-the-front-door-achieving-0-click-xss-with-cache-poisoning/

Posisi penyerang pihak luar. Batas yang ditembus origin situs pelanggan dan browser user berikutnya. Mekanismenya edge dan downstream beda membaca batas request, Host hasil smuggling dipakai template error Azure tanpa escape, respons 400 beracun terkirim ke request bersih user lain. Bukti dampaknya klien bersih menerima payload dan script jalan di origin korban. Diterima karena bypass fix pertama dan dampaknya lintas user tanpa klik. Silangnya XSS, inti tembusnya desync.

Pola error page platform plus desync sama dengan stored XSS tanpa database.

### 12. ASP.NET Core Kestrel, newline tunggal di chunk extension

Platform Microsoft .NET bounty, CVE-2025-55315. Bounty 21 Jul 2025. Payout 10.000 dolar AS.
URL asli https://www.praetorian.com/blog/how-i-found-the-worst-asp-net-vulnerability-a-10k-bug-cve-2025-55315/

Posisi penyerang yang bisa mengirim request chunked malformed ke aplikasi Kestrel di belakang proxy. Batas yang ditembus proxy frontend dan backend Kestrel. Mekanismenya parser chunk extension hanya mencari carriage return, newline tunggal di dalam extension diperlakukan Kestrel sebagai bagian extension sementara proxy lain menganggapnya akhir baris. Bukti dampaknya CVSS 9.9 dan desync TERM.EXT di deployment berproxy. Diterima karena parser server inti salah membaca terminator baris.

Pola terminator baris tunggal di chunk extension.

### 13. Akamai CDN, CL.0 lewat Expect terobfuscasi

Platform Akamai direct, CVE-2025-32094, paper PortSwigger 2025. Payout 9.000 dolar AS untuk laporan ke Akamai.
URL asli https://portswigger.net/research/http1-must-die

Posisi penyerang pihak luar ke situs pelanggan Akamai. Batas yang ditembus CDN Akamai dan origin pelanggan termasuk domain auth. Mekanismenya Expect terobfuscasi membuat backend berhenti membaca body sehingga sisa body jadi request berikutnya. Bukti dampaknya teknik yang sama menghasilkan 74 bounty terpisah total 221.000 dolar AS di pelanggan Akamai, angka total itu tidak dihitung sebagai satu report di file ini. Diterima karena akar masalahnya di CDN dan perbaikannya butuh hotfix.

Pola Expect terobfuscasi di CDN berdampak massal.

### 14. Google Cloud Load Balancer, TE.0 menembus IAP

Platform Google, writeup Bugcrowd 2024. Payout 8.500 dolar AS.
URL asli https://www.bugcrowd.com/blog/unveiling-te-0-http-request-smuggling-discovering-a-critical-vulnerability-in-thousands-of-google-cloud-websites/

Posisi penyerang pihak luar. Batas yang ditembus ribuan situs di Google Cloud Load Balancer termasuk Identity-Aware Proxy. Mekanismenya frontend menghormati Transfer-Encoding chunked sementara backend memperlakukannya sebagai panjang nol, isi chunk jadi request sisipan. Bukti dampaknya redirect user hidup ke collaborator dan token sesi ikut terkirim pada target yang diuji. Diterima karena varian TE.0 baru dan dampaknya melewati lapisan auth IAP.

Pola backend mengabaikan Transfer-Encoding sepenuhnya.

### 15. EXNESS, 0.CL sederhana dibayar maksimum program

Platform HackerOne menurut paper PortSwigger 2025. Payout 7.500 dolar AS.
URL asli https://portswigger.net/research/http1-must-die

Posisi penyerang pihak luar. Batas yang ditembus situs EXNESS di belakang cloud WAF. Mekanismenya 0.CL sederhana, frontend dan backend beda tafsir soal body. Bukti dampaknya paper menyebut ini pengalaman bounty terbaik dari sekitar sepuluh temuan 0.CL awal yang totalnya 21.645 dolar AS, total itu tidak dihitung. Diterima walau weaponization awalnya hanya sampai DoS menurut paper, karena desyncnya terbukti di target finansial.

Pola 0.CL di belakang WAF cloud.

### 16. Basecamp, request smuggling lewat HTTP/2

Platform HackerOne, report 1211724. Disclosed 27 Agu 2021. Payout 7.500 dolar AS.
URL asli https://hackerone.com/reports/1211724

Posisi penyerang pihak luar yang mengirim HTTP/2. Batas yang ditembus frontend Basecamp dan backend HTTP/1.1. Mekanismenya downgrade HTTP/2 ke HTTP/1.1 menghidupkan lagi ambiguitas panjang pesan. Bukti dampaknya severity Critical menurut dataset disclosed. Diterima karena HTTP/2 di depan tidak menjamin aman bila upstreamnya HTTP/1.1. Detail payload tidak dikarang karena halaman disclosed yang terbaca hanya metadata dan ringkasan dataset.

Pola downgrade HTTP/2 ke HTTP/1.1 menghidupkan desync.

### 17. Azure Front Door CDN, client side desync di redirect HTTP ke HTTPS

Platform Microsoft MSRC, writeup Jeti. Dilaporkan 8 Mei 2023, bounty 5 Jul 2023. Payout 7.500 dolar AS.
URL asli https://blog.jeti.pw/posts/knocking-on-the-front-door/

Posisi penyerang pembuat link atau halaman yang membuat browser korban mengirim request pemicu. Batas yang ditembus koneksi browser korban ke situs pelanggan Azure Front Door lain. Mekanismenya anomali redirect HTTP ke HTTPS membuat koneksi korban desync, respons berikutnya bisa dikendalikan penyerang. Bukti dampaknya dua server pelanggan berbeda dipakai membuktikan lintas tenant. Diterima karena client side desync bekerja dari browser biasa dan bugnya di layanan CDN bersama.

Pola client side desync lewat redirect edge.

### 18. Cloudflare internal, H2.0 desync mengekspos 24 juta situs

Platform Cloudflare direct, paper PortSwigger 2025. Payout 7.000 dolar AS.
URL asli https://portswigger.net/research/http1-must-die

Posisi penyerang pihak luar. Batas yang ditembus infrastruktur internal Cloudflare dan situs pelanggan acak termasuk bank. Mekanismenya H2.0 desync yang justru terhalang cache frontend, tanpa cache buster serangan bekerja di dalam infrastruktur Cloudflare dan redirect beracun tersimpan di cache file JavaScript. Bukti dampaknya lebih dari 24.000.000 situs terekspos takeover menurut paper. Diterima dan dipatch dalam hitungan jam walau nominalnya jauh di bawah dampaknya.

Pola desync internal CDN, cache adalah pemicunya bukan penghalangnya.

### 19. GitLab, 0.CL Expect terobfuscasi membocorkan report orang lain

Platform GitLab, paper PortSwigger 2025. Payout 7.000 dolar AS.
URL asli https://portswigger.net/research/http1-must-die

Posisi penyerang pihak luar ke h1.sec.gitlab.net yang menyimpan lampiran report bug bounty. Batas yang ditembus kerahasiaan report peneliti lain. Mekanismenya Expect terobfuscasi membuat 0.CL, dua request utuh dismuggle sampai antrean respons kacau. Bukti dampaknya sesudah sekitar 27.000 request peneliti mendapat video report kerentanan orang lain. Diterima karena response queue poisoning terbukti membaca data privat pihak lain, bukan sekadar timing.

Pola response queue poisoning dibuktikan dengan data privat nyata.

### 20. Slack slackb.com, CL.TE mencuri cookie sesi massal

Platform HackerOne, report 737140. Disclosed 12 Mar 2020. Payout 6.500 dolar AS menurut liputan dan ringkasan report.
URL asli https://hackerone.com/reports/737140

Posisi penyerang pihak luar. Batas yang ditembus sesi user Slack di slackb.com. Mekanismenya CL.TE membuat request korban berikutnya menempel ke prefix smuggling dan cookie sesinya bisa dipanen otomatis. Bukti dampaknya mass account takeover menurut judul report, Slack memfix dalam 24 jam. Diterima karena pencurian sesi lintas user terbukti dan bisa diotomasi. Catatan apa adanya, nominal tidak tampil di dataset HackerOne yang dibuka, terbaca dari liputan BleepingComputer dan daftar report.

Pola prefix smuggling memanen cookie request berikutnya.

### 21. Cloudflare Transform Rules, hex escape concat jadi header injection

Platform HackerOne, report 1478633. Disclosed 16 Mei 2022. Payout 6.000 dolar AS.
URL asli https://hackerone.com/reports/1478633

Posisi penyerang pengguna Cloudflare yang bisa membuat Transform Rule. Batas yang ditembus edge Cloudflare dan origin internal. Mekanismenya fungsi concat di ruleset engine menafsirkan hex escape jadi CRLF di nilai header, penyerang menyuntikkan Transfer-Encoding dan mengubah framing request. Bukti dampaknya TE.CL smuggling yang melewati kontrol edge dan membuka konten origin internal menurut ringkasan dataset. Diterima Critical karena fitur konfigurasi resmi jadi alat injeksi framing.

Pola escape sequence di rules engine tidak disaring dari CRLF.

### 22. Mail.ru canpol.deti.mail.ru, request smuggling

Platform HackerOne, report 957881. Disclosed 5 Okt 2020. Payout 5.000 dolar AS.
URL asli https://hackerone.com/reports/957881

Posisi penyerang pihak luar. Batas yang ditembus host canpol.deti.mail.ru. Mekanismenya request smuggling menurut judul report, detail payload tidak lagi publik. Bukti dampaknya nominal dan 241 upvote terbaca dari dataset disclosed. Diterima sebagai smuggling berbayar, mekanisme rinci tidak dikarang karena reportnya sudah tidak publik.

Pola host anak perusahaan yang luput dari hardening induk.

### 23. LastPass auth.lastpass.com, CL.0 Expect terobfuscasi

Platform LastPass, paper PortSwigger 2025. Payout 5.000 dolar AS, maksimum program.
URL asli https://portswigger.net/research/http1-must-die

Posisi penyerang pihak luar. Batas yang ditembus domain auth LastPass dan user yang login. Mekanismenya CL.0 lewat Expect terobfuscasi di belakang Akamai membuat penyerang menyajikan konten apa pun ke user auth.lastpass.com. Bukti dampaknya kontrol penuh konten domain autentikasi menurut paper. Diterima maksimum karena domain auth adalah batas paling sensitif.

Pola desync di domain auth sama dengan kontrol konten login.

### 24. Layanan streaming diredaksi, connection locked 0.CL dari browser

Platform program diredaksi, paper PortSwigger 2026. Payout 5.000 dolar AS.
URL asli https://portswigger.net/research/crlf-powered-desync-attacks

Posisi penyerang pemilik halaman yang dikunjungi korban. Batas yang ditembus koneksi browser korban dan data PII domain inti streaming. Mekanismenya CRLF di path plus 0.CL yang terkunci koneksi, dua request di koneksi keep alive yang sama memicu HEAD technique sampai XSS. Bukti dampaknya PII dicuri dari domain inti lewat browser korban. Diterima karena desync yang biasanya terkunci koneksi sendiri berhasil dipindah ke browser korban.

Pola connection locked desync dipindah ke browser korban.

### 25. Zomato api.zomato.com, CL.TE verb DELETE mencuri token massal

Platform HackerOne program Eternal, report 771666. Disclosed 9 Jul 2020. Payout 5.000 dolar AS menurut daftar report sekunder.
URL asli https://hackerone.com/reports/771666

Posisi penyerang pihak luar. Batas yang ditembus API Zomato dan token akses customer. Mekanismenya CL.TE dengan tab prefix Transfer-Encoding, hanya reproducible memakai verb DELETE, prefix smuggling mengarahkan request korban ke collaborator lengkap dengan X-Access-Token. Bukti dampaknya pencurian token bulk menurut report. Diterima Critical. Catatan apa adanya, nominal tidak tampil di dataset HackerOne yang dibuka, terbaca dari dua daftar report sekunder yang sama sama menyebut 5.000 dolar AS.

Pola verb langka membuka desync yang verb umum tidak.

### 26. Internet Bug Bounty Tomcat, trailer header oversized memecah request

Platform HackerOne, report 2280391. Disclosed 22 Des 2023. Payout 4.660 dolar AS.
URL asli https://hackerone.com/reports/2280391

Posisi penyerang pihak luar ke Tomcat di belakang reverse proxy. Batas yang ditembus parser Tomcat dan proxy di depannya. Mekanismenya trailer header melebihi batas memicu IOException, sisa byte diparsing sebagai request kedua. Bukti dampaknya dua respons dan dua entri access log dari satu request di Tomcat 9.0.82. Diterima High karena satu request terbukti jadi dua di backend.

Pola error handling trailer meninggalkan sisa byte sebagai request baru.

### 27. Internet Bug Bounty Tomcat, client side desync membocorkan request sebelumnya

Platform HackerOne, report 2327341, CVE-2024-21733. Disclosed 29 Jan 2024. Payout 4.660 dolar AS.
URL asli https://hackerone.com/reports/2327341

Posisi penyerang yang membuat browser korban mengirim POST tidak lengkap. Batas yang ditembus sesi dan data user Tomcat lain. Mekanismenya POST tidak lengkap memicu respons error yang bisa berisi data request sebelumnya dari user lain. Bukti dampaknya screenshot kebocoran kredensial teks jelas disebut di report. Diterima High dengan split 80 banding 20, tambahan 1.165 dolar AS untuk proyek tidak dihitung di nominal peneliti.

Pola respons error client side desync membawa data user sebelumnya.

### 28. Internet Bug Bounty Tomcat, trailer header CVE-2023-45648

Platform HackerOne, report 2299692. Disclosed 7 Feb 2024. Payout 4.660 dolar AS.
URL asli https://hackerone.com/reports/2299692

Posisi penyerang pihak luar ke Tomcat di belakang reverse proxy. Batas yang ditembus parser trailer Tomcat. Mekanismenya Tomcat tidak memparsir trailer header dengan benar sehingga satu request bisa diperlakukan sebagai banyak request. Bukti dampaknya advisory Important Apache. Diterima High, nominal sama dengan dua report Tomcat lain di program yang sama.

Pola trailer header adalah permukaan framing yang sering luput.

### 29. Internet Bug Bounty Apache HTTPD, pause based desync

Platform HackerOne, report 1667974, CVE-2022-22720. Disclosed 25 Agu 2022. Payout 4.000 dolar AS.
URL asli https://hackerone.com/reports/1667974

Posisi penyerang pihak luar atau MITM. Batas yang ditembus Apache sebagai backend dan integritas TLS korban. Mekanismenya Apache gagal menutup koneksi masuk saat error membuang body request, sisa byte jadi request smuggling server side dan injeksi JavaScript walau ada TLS. Bukti dampaknya advisory important Apache. Diterima dengan split 80 banding 20, tambahan 1.000 dolar AS untuk proyek tidak dihitung.

Pola koneksi tidak ditutup sesudah error membuang body.

### 30. Target IP locked diredaksi, CRLF desync dari browser korban

Platform program diredaksi, paper PortSwigger 2026. Payout 3.255 dolar AS.
URL asli https://portswigger.net/research/crlf-powered-desync-attacks

Posisi penyerang pemilik halaman yang dikunjungi korban sekitar 10 detik. Batas yang ditembus IP bersama dan iframe korban. Mekanismenya HTTP/2 plus Expect injeksi membuat IP locked desync, HEAD dan Range gadget menghasilkan XSS, lalu CORS misconfiguration dipakai mengekstrak token dan PII. Bukti dampaknya token autentikasi dan PII terekstrak. Diterima karena desync terkunci IP yang biasanya mati di triage berhasil dieksekusi dari browser korban sendiri.

Pola IP locked desync hidup lagi lewat browser korban.

### 31. Cloudflare Origin Rules, newline host_header jadi smuggling

Platform HackerOne, report 1575912. Disclosed 27 Jun 2022. Payout total 3.100 dolar AS, bounty 3.000 plus bonus 100.
URL asli https://hackerone.com/reports/1575912

Posisi penyerang pengguna Cloudflare yang bisa mengatur Origin Rules. Batas yang ditembus Cloudflare Access dan origin internal. Mekanismenya parameter host_header menerima CRLF, penyerang menyuntikkan header apa pun lalu menymuggle request. Bukti dampaknya bypass produk keamanan seperti Cloudflare Access dan melihat konten origin internal menurut ringkasan Cloudflare. Diterima Critical karena parameter konfigurasi resmi tidak memvalidasi CRLF.

Pola parameter host di rules API tanpa validasi CRLF.

### 32. New Relic login.newrelic.com, password theft lewat smuggling

Platform HackerOne, report 498052. Tanggal disclosed tidak terbaca di dataset yang dibuka. Payout 3.000 dolar AS.
URL asli https://hackerone.com/reports/498052

Posisi penyerang pihak luar. Batas yang ditembus halaman login New Relic dan password korban. Mekanismenya request smuggling di permukaan login berujung pencurian password menurut judul report. Bukti dampaknya 490 upvote dan nominal terbaca dari dataset disclosed. Diterima karena permukaan login mengubah desync jadi pencurian kredensial. Detail payload tidak dikarang karena reportnya sudah tidak publik.

Pola desync di login dibayar sebagai pencurian password.

### 33. Internet Bug Bounty Apache mod_proxy_ajp, possible request smuggling

Platform HackerOne, report 1594627. Disclosed 9 Jul 2022. Payout 2.400 dolar AS.
URL asli https://hackerone.com/reports/1594627

Posisi penyerang pihak luar ke Apache dengan mod_proxy_ajp. Batas yang ditembus frontend Apache dan backend AJP. Mekanismenya batas request ditafsirkan beda antara HTTP dan AJP. Bukti dampaknya severity Medium dan nominal terbaca dari dataset. Diterima walau judulnya possible, karena maintainer mengakui kelas masalahnya di jalur proxy AJP.

Pola terjemahan protokol HTTP ke AJP menggeser batas pesan.

### 34. Toko pakaian diredaksi, CRLF CL.TE mengganti email user

Platform program diredaksi, paper PortSwigger 2026. Payout 2.200 dolar AS.
URL asli https://portswigger.net/research/crlf-powered-desync-attacks

Posisi penyerang pihak luar. Batas yang ditembus akun semua user hidup di semua subdomain toko. Mekanismenya header injection menyuntikkan satu Transfer-Encoding sehingga lahir CL.TE desync, prefix smuggling mengganti email user berikutnya dengan email penyerang. Bukti dampaknya account takeover user hidup, insiden keranjang bersama ribuan user sempat terjadi saat pengujian. Diterima walau ada insiden pengujian, karena dampak takeovernya terbukti penuh.

Pola satu header injeksi cukup melahirkan CL.TE.

### 35. Internet Bug Bounty Node llhttp, header kosong dipisah CR saja

Platform HackerOne, report 2032842. Disclosed 28 Agu 2023. Payout 1.800 dolar AS.
URL asli https://hackerone.com/reports/2032842

Posisi penyerang pihak luar ke Node di belakang proxy. Batas yang ditembus parser llhttp dan proxy frontend. Mekanismenya carriage return tanpa line feed cukup memisahkan field header di llhttp, Transfer-Encoding tersembunyi terbaca backend tapi tidak terbaca proxy. Bukti dampaknya obfuscation Transfer-Encoding terbukti di parser. Diterima Medium lewat Internet Bug Bounty, jauh di atas nominal program Node sendiri untuk kelas yang sama.

Pola CR tunggal sebagai pemisah header.

### 36. Internet Bug Bounty Node llhttp, parsing header fields salah

Platform HackerOne, report 1888760. Disclosed 9 Apr 2023. Payout 1.800 dolar AS.
URL asli https://hackerone.com/reports/1888760

Posisi penyerang pihak luar ke Node di belakang proxy. Batas yang ditembus parser llhttp. Mekanismenya header tanpa terminator CRLF yang benar membuat Transfer-Encoding terobfuscasi. Bukti dampaknya request chunked yang seharusnya ditolak malah diproses. Diterima Medium lewat Internet Bug Bounty.

Pola header sebelum Transfer-Encoding yang cacat menyembunyikan framing.

### 37. Internet Bug Bounty Node, Transfer-Encoding parsing CVE-2022-32213

Platform HackerOne, report 1630668. Disclosed 22 Jul 2022. Payout 1.800 dolar AS.
URL asli https://hackerone.com/reports/1630668

Posisi penyerang pihak luar ke Node di belakang proxy. Batas yang ditembus parser llhttp. Mekanismenya parsing Transfer-Encoding cacat membuka smuggling. Bukti dampaknya CVE resmi. Diterima Medium lewat Internet Bug Bounty.

Pola varian Transfer-Encoding yang diterima parser longgar.

### 38. Internet Bug Bounty Node, delimiting header fields CVE-2022-32214

Platform HackerOne, report 1630669. Disclosed 22 Jul 2022. Payout 1.800 dolar AS.
URL asli https://hackerone.com/reports/1630669

Posisi penyerang pihak luar ke Node di belakang proxy. Batas yang ditembus parser llhttp. Mekanismenya pembatasan field header yang tidak benar menggeser batas pesan. Bukti dampaknya CVE resmi. Diterima Medium lewat Internet Bug Bounty.

Pola delimiting header yang longgar.

### 39. Internet Bug Bounty Node, multi line Transfer-Encoding CVE-2022-32215

Platform HackerOne, report 1630667. Disclosed 22 Jul 2022. Payout 1.800 dolar AS.
URL asli https://hackerone.com/reports/1630667

Posisi penyerang pihak luar ke Node di belakang proxy. Batas yang ditembus parser llhttp. Mekanismenya Transfer-Encoding multi line ditangani salah sehingga proxy dan backend beda tafsir. Bukti dampaknya CVE resmi. Diterima Medium lewat Internet Bug Bounty.

Pola Transfer-Encoding multi line.

### 40. Basecamp 2, TE.TE cache poisoning redirect X-Forwarded-Host

Platform HackerOne, report 919175. Disclosed 28 Okt 2020. Payout 1.700 dolar AS.
URL asli https://hackerone.com/reports/919175

Posisi penyerang user Basecamp 2 terautentikasi. Batas yang ditembus socket backend dan cache frontend. Mekanismenya desync front dan backend, request smuggling membawa X-Forwarded-Host penyerang, respons redirect ke luar situs tersimpan di cache untuk URL target. Bukti dampaknya redirect beracun persisten untuk pengunjung berikutnya, bisa diarahkan ke import JavaScript palsu. Diterima Critical, fixnya load balancer menolak request dengan Content-Length dan Transfer-Encoding sekaligus. Nominal terbaca dari komentar program di report, bukan kolom bounty dataset.

Pola redirect smuggling yang dicache jadi persisten.

### 41. Internet Bug Bounty Apache mod_proxy, request line injection lewat HTTP/2

Platform HackerOne, report 1391549. Disclosed 4 Nov 2021. Payout 1.200 dolar AS.
URL asli https://hackerone.com/reports/1391549

Posisi penyerang pengirim HTTP/2. Batas yang ditembus mod_proxy dan backend HTTP/1.1. Mekanismenya karakter kontrol di pseudo header HTTP/2 diterjemahkan jadi request line baru di HTTP/1.1. Bukti dampaknya severity Medium menurut dataset. Diterima karena terjemahan protokol menyuntikkan batas request baru.

Pola spasi dan CRLF di pseudo header jadi request line.

### 42. GSA labs.data.gov, request smuggling host pemerintah

Platform HackerOne, report 726773. Disclosed 13 Mei 2020. Payout 750 dolar AS.
URL asli https://hackerone.com/reports/726773

Posisi penyerang pihak luar. Batas yang ditembus host labs.data.gov. Mekanismenya request smuggling menurut judul report, ringkasan dataset menyebut poisoning user memakai Host header injection. Bukti dampaknya severity High dan nominal terbaca. Diterima walau nominal kecil, ini contoh desync terbukti tanpa rantai pencurian sesi yang harganya berhenti di ratusan.

Pola desync terbukti tanpa rantai dampak berhenti di ratusan.

### 43. X pscp.tv dan periscope.tv, request smuggling

Platform HackerOne, report 713285. Disclosed 10 Sep 2020. Payout 560 dolar AS.
URL asli https://hackerone.com/reports/713285

Posisi penyerang pihak luar. Batas yang ditembus host video pscp.tv dan periscope.tv. Mekanismenya request smuggling menurut judul report. Bukti dampaknya severity High dan nominal terbaca dari dataset. Diterima dengan nominal kecil khas permukaan noninti. Detail payload tidak dikarang karena yang terbaca metadata disclosed.

Pola host video lama yang masih HTTP/1.1 berproxy.

### 44. Produsen ponsel diredaksi, CRLF CL.TE blind XSS dan takeover

Platform program diredaksi, paper PortSwigger 2026. Payout 500 dolar AS sesudah report dibuka lagi.
URL asli https://portswigger.net/research/crlf-powered-desync-attacks

Posisi penyerang pihak luar ke subdomain akun produsen ponsel besar. Batas yang ditembus respons user hidup dan akun mereka. Mekanismenya injeksi Transfer-Encoding membuat CL.TE, respons bertumpuk menyisipkan payload blind XSS yang pingback dari ponsel di seluruh dunia, lalu gadget QR code dipakai account takeover. Bukti dampaknya pingback global dan jalur takeover. Diterima hanya 500 dolar AS karena awalnya ditutup duplicate dan baru dibuka lagi sesudah peneliti membuktikan alur rekreasi masih bekerja berbulan bulan kemudian.

Pola duplicate yang fixnya tidak tuntas masih bisa dibayar kecil.

### 45. Visma app.workbox.dk, request smuggling

Platform HackerOne, report 919988. Tanggal disclosed tidak terbaca di sumber yang dibuka. Payout 500 dolar AS.
URL asli https://hackerone.com/reports/919988

Posisi penyerang pihak luar. Batas yang ditembus aplikasi Workbox Visma. Mekanismenya request smuggling menurut judul report. Bukti dampaknya nominal terbaca dari daftar top report. Diterima dengan nominal kecil, detail payload tidak dikarang.

Pola aplikasi SaaS kecil di belakang proxy bersama.

### 46. Lob vpn.lob.com, request smuggling di host VPN

Platform HackerOne, report 694604. Tanggal disclosed tidak terbaca di sumber yang dibuka. Payout 500 dolar AS.
URL asli https://hackerone.com/reports/694604

Posisi penyerang pihak luar. Batas yang ditembus host VPN Lob. Mekanismenya request smuggling menurut judul report. Bukti dampaknya nominal terbaca dari daftar top report. Diterima walau host VPN, nominalnya tetap kecil tanpa rantai ke jaringan internal yang terbukti.

Pola host VPN dan remote access adalah permukaan desync klasik.

### 47. Node.js, potential request smuggling

Platform HackerOne, report 1002188. Disclosed 7 Jan 2021. Payout 250 dolar AS.
URL asli https://hackerone.com/reports/1002188

Posisi penyerang pihak luar ke server Node di belakang proxy. Batas yang ditembus parser Node. Mekanismenya potensi smuggling menurut judul report, severity Low. Bukti dampaknya nominal terbaca dari dataset. Diterima kecil karena dampaknya bergantung deployment proxy yang tidak ditunjukkan.

Pola parser bug tanpa deployment konkret dibayar minimum.

### 48. Node.js, spasi sebelum colon diterima parser

Platform HackerOne, report 1238709. Disclosed 20 Okt 2021. Payout 250 dolar AS.
URL asli https://hackerone.com/reports/1238709

Posisi penyerang pihak luar ke Node di belakang proxy. Batas yang ditembus parser llhttp. Mekanismenya spasi sebelum colon di nama header diterima Node sementara proxy lain bisa menolak atau mengabaikannya, Transfer-Encoding tersembunyi lahir. Bukti dampaknya severity Medium. Diterima 250 dolar AS di program vendor, bandingkan 1.800 dolar AS untuk kelas parser yang sama lewat Internet Bug Bounty.

Pola spasi sebelum colon menyembunyikan Transfer-Encoding.

### 49. Node.js, chunk extension diabaikan parser

Platform HackerOne, report 1238099. Disclosed 2 Nov 2021. Payout 250 dolar AS.
URL asli https://hackerone.com/reports/1238099

Posisi penyerang pihak luar ke Node di belakang Apache Traffic Server. Batas yang ditembus llhttp dan ATS. Mekanismenya llhttp mengabaikan semua byte chunk extension sampai carriage return termasuk line feed, ATS menganggap line feed sebagai akhir baris, satu request terbaca dua dan request smuggling mencapai route admin yang diblokir proxy. Bukti dampaknya PoC docker membuktikan admin reached walau respons smuggling tidak bisa dilihat. Diterima 250 dolar AS, harga vendor untuk parser bug yang sama kelasnya dengan Kestrel 10.000 dolar AS.

Pola line feed di chunk extension, sama seperti Kestrel beda etalase.

## Pola kandidat kartu

Syarat kartu minimal 5 report dari 3 program. Enam pola lolos syarat itu dari daftar inti.

### Kartu 1. Desync jadi cache poisoning konten penyerang ke user lain

Bukti 8 report dari 4 program, PayPal dua report, Apple tiga domain, Azure Front Door dua report, Basecamp satu report. Rentang 1.700 sampai 20.000 dolar AS. Inti yang dibayar bukan desyncnya, melainkan konten atau redirect penyerang yang tersimpan dan disajikan ke user bersih berikutnya di origin tepercaya. Bukti penutup yang dicari triager adalah request bersih kedua dari koneksi atau jaringan lain menerima konten penyerang.

### Kartu 2. Response queue poisoning dan panen sesi lintas user

Bukti 6 report dari 6 program, telecom diredaksi, GitLab, Slack, Zomato, New Relic, dan situs diredaksi 12.500 dolar AS. Rentang 3.000 sampai 20.000 dolar AS. Inti yang dibayar adalah respons atau request user lain benar benar sampai ke penyerang, berupa token, cookie, password, atau report privat. Timing dan status code beda saja tidak masuk kartu ini.

### Kartu 3. Parser server inti dan library HTTP

Bukti 15 report dari 3 etalase, Internet Bug Bounty 11 report, Node.js 3 report, Microsoft Kestrel 1 report. Rentang 250 sampai 10.000 dolar AS. Inti yang dibayar adalah terminator baris, trailer, chunk extension, dan Transfer-Encoding yang ditafsirkan longgar. Harga ditentukan etalase dan deployment yang ditunjukkan, kelas yang sama dibayar 250 dolar AS di vendor Node, 1.800 dolar AS lewat Internet Bug Bounty, dan 10.000 dolar AS di Kestrel dengan CVSS 9.9.

### Kartu 4. Header injection CRLF naik jadi desync

Bukti 8 report dari 7 target, telecom, situs diredaksi, toko pakaian, produsen ponsel, layanan streaming, target IP locked, dan Cloudflare dua report konfigurasi. Rentang 500 sampai 20.000 dolar AS. Inti yang dibayar adalah CRLF di path, custom header, cookie, atau parameter konfigurasi yang menyuntikkan Transfer-Encoding atau request kedua utuh. Header injection yang berhenti di refleksi tidak masuk kartu ini.

### Kartu 5. Expect dan zero length desync

Bukti 7 report dari 7 program, T-Mobile, GitLab, LastPass, Akamai, EXNESS, Google TE.0, dan layanan streaming 0.CL. Rentang 5.000 sampai 12.000 dolar AS. Inti yang dibayar adalah satu sisi menganggap body panjang nol sementara sisi lain membacanya, lewat Expect polos, Expect terobfuscasi, atau Transfer-Encoding yang diabaikan. Ini keluarga termahal dan termuda di daftar, semua dari 2024 ke atas.

### Kartu 6. Downgrade dan terjemahan protokol

Bukti 5 report dari 5 program, Basecamp HTTP/2, Cloudflare internal H2.0, Apache mod_proxy request line, mod_proxy_ajp, dan target IP locked HTTP/2 Expect. Rentang 1.200 sampai 7.500 dolar AS. Inti yang dibayar adalah batas pesan yang lahir ulang saat HTTP/2 diterjemahkan ke HTTP/1.1 atau HTTP diterjemahkan ke AJP. Permukaan depannya terlihat modern, upstreamnya yang rapuh.

## Tidak dihitung dan tersaring

Apple 36.000 dolar AS adalah total tiga domain, di file ini dipecah tiga report 12.000 dolar AS sesuai writeup, bukan dihitung satu report 36.000. Akamai 74 bounty total 221.000 dolar AS dan total riset PortSwigger di atas 350.000 dolar AS tidak dihitung sebagai report, yang dihitung hanya laporan Akamai 9.000 dolar AS dan kasus bernama lain. PayPal report 622122 sebesar 9.700 dolar AS tidak dihitung karena weakness resminya uncontrolled resource consumption dan mekanismenya invalid Transfer-Encoding yang meracuni cache JavaScript, kelas utamanya cache poisoning dan DoS, silangnya dicatat di sini saja. Cloudflare report 3622877 sebesar 1.500 dolar AS tidak dihitung karena program sendiri menyatakan tidak ada desync, yang terjadi h2c upgrade tunneling bypass inspeksi, masuk file negatif sebagai reklasifikasi. FoxyCart Bugcrowd P1 mass session hijacking tidak dihitung karena nominal tidak terbaca di disclosure, klaim 500 dolar AS hanya dari ringkasan skill pihak ketiga. Helium report 867952 tidak dihitung karena nominal konflik, satu daftar menyebut 500 dolar AS dan daftar lain 1.500 dolar AS, dataset HackerOne tidak menampilkan bounty. LINE report 740037, Slack versi dataset tanpa nominal, Basecamp launchpad 867577, dan report valid lain tanpa nominal jelas tidak dihitung walau dampaknya besar. Netflix 5.500 dolar AS adalah contoh di kebijakan program, bukan report individual dengan URL report, jadi tidak dihitung. TikTok cookie tossing 4.500 dolar AS dari paper CRLF tidak dihitung karena response header injection tanpa desync. Medium writeup redaksi 11.000 dan 8.000 dolar AS dari penulis yang sama tidak dihitung karena target, program, dan bukti bayarnya tidak bisa diverifikasi dari sumber lain. Intigriti dan YesWeHack 0 report inti karena yang terbaca hanya kebijakan.
