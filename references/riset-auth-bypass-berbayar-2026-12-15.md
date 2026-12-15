# Riset report auth bypass berbayar, 15 Des 2026

## Angka dulu

Daftar inti berisi 35 report berbayar dari 21 program. Sebaran platformnya HackerOne 31 report, Microsoft MSRC 2 report, Meta Bug Bounty 1 report, dan Google VRP 1 report. Semua entri terhitung punya nominal payout yang terbaca dari report asli, indeks disclosed, writeup peneliti, atau ringkasan yang menyebut nominalnya secara eksplisit.

Bugcrowd, Intigriti, dan YesWeHack ikut dicari. Yang terbaca dari sumber yang dibuka terutama halaman program dan daftar temuan yang tidak memenuhi syarat, bukan disclosure per kasus dengan payout terbaca, jadi ketiganya tidak dihitung. bugbounty.wiki dipakai sebagai pintu masuk tema, bukan bukti payout tunggal. Report valid tanpa nominal terbaca masuk bagian tidak dihitung di akhir file ini.

Batas kelasnya ketat. Yang dihitung hanya tembus autentikasi itu sendiri, misalnya login tanpa kredensial valid, faktor kedua dilewati, token atau assertion palsu diterima, reset atau recovery berujung takeover, dan identitas email yang belum terbukti dipercaya sebagai pemilik akun. User yang sudah login sah lalu mengakses objek di luar haknya tidak dihitung karena itu access control sesi 1.

## Daftar inti

### 1. PayPal, token tantangan login bocor dan request login bisa diputar ulang
Platform HackerOne. Disclosed 8 Jan 2020. Payout 15.300 dolar AS.
URL asli https://hackerone.com/reports/739737
Penyerang berada di situs jahat yang membuat korban membuka link login PayPal. Token tantangan keamanan bocor lewat JavaScript dan celah lintas situs, lalu request login bisa diputar ulang sampai email dan password plaintext korban terekspos. Batas yang ditembus adalah kerahasiaan kredensial dan tantangan login itu sendiri, dan dampaknya dibayar karena berujung penguasaan kredensial korban.
Pola bukti kepemilikan dan tantangan login tidak terikat kuat pada sesi serta origin yang sah.

### 2. Superhuman atau Grammarly, entityId SAML berspasi menukar organisasi tujuan
Platform HackerOne. Disclosed 15 Apr 2021. Payout 10.500 dolar AS.
URL asli https://hackerone.com/reports/976603
Penyerang mengendalikan organisasi dan identity provider sendiri. EntityId miliknya sama persis dengan entityId korban kecuali spasi di akhir, validasi issuer menormalkan spasi itu, tetapi penempatan organisasi memprioritaskan entitas penyerang. User korban terprovisioning ke organisasi penyerang dan akunnya bisa diambil alih, jadi assertion yang tampak sah diterima untuk tenant yang salah.
Pola assertion diterima tanpa binding issuer dan tenant yang konsisten.

### 3. GitLab, cek email terverifikasi OAuth dilewati lewat POST langsung
Platform HackerOne. Disclosed 1 Oct 2020. Payout 3.000 dolar AS.
URL asli https://hackerone.com/reports/922456
Penyerang memakai akun dengan email korban yang belum terverifikasi. Alur authorize normal menahan grant sampai email terverifikasi, tetapi POST langsung ke endpoint authorize melewati cek itu. Pihak ketiga lalu menganggap email tersebut tervalidasi dan memberi login sebagai korban.
Pola email belum terverifikasi dipercaya sebagai bukti kepemilikan akun.

### 4. Snapchat, rantai SSO dan token login yang bisa dipakai ulang
Platform HackerOne. Disclosed 29 Jul 2021. Payout 7.500 dolar AS.
URL asli https://hackerone.com/reports/265943
Penyerang merangkai kelemahan SSO, login CSRF, referrer yang longgar, dan SVG sampai memperoleh token login SSO. Token itu tidak kedaluwarsa sebagaimana mestinya dan bisa dipakai ulang untuk akses akun serta API SnapPublisher. Yang dibayar adalah rantai lengkap sampai sesi korban bisa dipakai, bukan satu kelemahan kecil yang berdiri sendiri.
Pola token sesi diterima tanpa masa berlaku dan binding yang cukup.

### 5. TikTok, recovery Android cukup bermodal username
Platform HackerOne. Disclosed 13 Jul 2024. Payout 12.000 dolar AS.
URL asli https://hackerone.com/reports/2443228
Penyerang tidak login dan hanya tahu username korban. Penanganan parameter pada account recovery Android memungkinkan perubahan akun yang berujung takeover. Batas recovery runtuh karena bukti kepemilikan yang diminta tidak sebanding dengan hak mengubah akun.
Pola recovery memberi hak ubah akun tanpa bukti kepemilikan yang kuat.

### 6. GitHub, sertifikat SSH bisa dibuat untuk username mana pun
Platform HackerOne. Disclosed 20 Apr 2023. Payout 10.000 dolar AS.
URL asli https://hackerone.com/reports/1901040
Penyerang memakai flow gist yang berhubungan dengan certificate authority SSH. Extension login username pada sertifikat tidak dicek otorisasinya, sehingga penyerang bisa membuat sertifikat untuk push sebagai username mana pun. Kredensial kriptografis yang diterbitkan sistem diterima sebagai identitas orang lain.
Pola sertifikat diterima tanpa cek hak atas identitas yang diklaim.

### 7. Uber, verifikasi SAML uchat tidak cukup dan OneLogin dilewati
Platform HackerOne. Disclosed 5 Sep 2017. Payout 8.500 dolar AS.
URL asli https://hackerone.com/reports/223014
Penyerang berada di luar jaringan internal dan menyerang aplikasi chat internal. Verifikasi SAML yang tidak benar membuat gerbang OneLogin bisa dilewati dan akses chat internal terbuka. Dampaknya langsung pada aplikasi internal yang seharusnya hanya untuk karyawan terautentikasi.
Pola assertion SAML diterima tanpa validasi yang cukup.

### 8. Uber, SSO WordPress dikunci di wp-login tetapi XMLRPC tetap menerima password native
Platform HackerOne. Disclosed 6 Jun 2016. Payout 10.000 dolar AS.
URL asli https://hackerone.com/reports/136169
Penyerang tidak punya akun karyawan. Situs WordPress mengandalkan OneLogin untuk login web, tetapi jalur XMLRPC masih menerima autentikasi native yang seharusnya sudah digantikan SSO. Jalur sibling itu membuka autentikasi di luar gerbang utama.
Pola jalur login alternatif melewati gerbang autentikasi utama.

### 9. GitLab, email reset berbentuk array mengirim link ke penyerang
Platform HackerOne. Disclosed 26 Feb 2025. Payout 35.000 dolar AS.
URL asli https://hackerone.com/reports/2293343
Penyerang tidak login dan tahu email korban. Password reset menerima email sebagai array, akun dicari dari alamat korban, tetapi link reset dikirim ke semua alamat termasuk alamat penyerang. Takeover terjadi tanpa interaksi korban, dengan catatan faktor kedua yang aktif masih bisa menahan login sesudah reset.
Pola parameter ambigu membuat bukti reset terkirim ke pihak yang salah.

### 10. Shopify, konfirmasi email partner dilewati dan store bisa diambil alih
Platform HackerOne. Disclosed 7 Feb 2018. Payout 15.250 dolar AS.
URL asli https://hackerone.com/reports/300305
Penyerang tahu email karyawan dan memanfaatkan race pada konfirmasi email partner. Konfirmasi yang seharusnya membuktikan kepemilikan email bisa dilewati sampai store mana pun bisa diambil alih. Nilai payoutnya tinggi karena identitas email langsung berubah menjadi hak atas store.
Pola email belum terbukti dipercaya sebagai pemilik akun dan store.

### 11. Reddit, field email ekstra melewati verifikasi dan invite diterima atas nama orang lain
Platform HackerOne. Disclosed 6 May 2022. Payout 5.000 dolar AS.
URL asli https://hackerone.com/reports/1551176
Penyerang login dengan akun sendiri lalu menambahkan field email ekstra pada request. Verifikasi email terlewati, email diganti ke alamat korban, dan invite tim ads diterima atas nama orang lain. Batasnya adalah pembuktian kepemilikan email sebelum identitas itu dipakai menerima hak.
Pola email belum terverifikasi dipercaya sebagai bukti kepemilikan akun.

### 12. Shopify, Collabs tanpa verifikasi email mengambil akun kreator
Platform HackerOne. Disclosed 11 Mar 2025. Payout 800 dolar AS.
URL asli https://hackerone.com/reports/1679734
Penyerang membuat Shopify ID memakai email kreator korban. Collabs tidak mewajibkan verifikasi email, sehingga akun Collabs milik kreator itu bisa diambil. Payoutnya kecil dibanding kasus store, tetapi batas yang ditembus sama persis, yaitu kepemilikan email dianggap terbukti padahal belum.
Pola email belum terverifikasi dipercaya sebagai bukti kepemilikan akun.

### 13. HackerOne, form embed melewati syarat setup 2FA program
Platform HackerOne. Disclosed 31 Oct 2018. Payout total 10.000 dolar AS, terdiri 2.500 dolar AS untuk bypass syarat 2FA dan 7.500 dolar AS tambahan untuk bug lampiran yang ditemukan program sesudahnya.
URL asli https://hackerone.com/reports/418767
Penyerang adalah reporter yang belum memenuhi syarat setup faktor kedua program dan juga masuk blacklist. Form submission embed melewati kedua cek itu. Ini bukan login MFA korban, melainkan syarat autentikasi program yang dilewati lewat jalur sibling, dan split payoutnya dicatat apa adanya supaya tidak menyesatkan.
Pola jalur sibling melewati cek faktor yang ada di jalur utama.

### 14. TikTok, redirect balik lewat Seller UK melewati 2FA
Platform HackerOne. Disclosed 3 Feb 2023. Payout 1.564 dolar AS.
URL asli https://hackerone.com/reports/1247108
Penyerang sudah punya password korban tetapi tertahan faktor kedua. Login lalu redirect balik lewat URL TikTok Seller UK membuat sesi diterima tanpa menyelesaikan faktor kedua. Jalur regional sibling tidak menegakkan cek yang sama dengan jalur utama.
Pola jalur login alternatif melewati faktor kedua.

### 15. Nextcloud, token sesi passphrase ditukar antar sesi dan enforcement 2FA runtuh
Platform HackerOne. Disclosed 31 Jul 2021. Payout 750 dolar AS.
URL asli https://hackerone.com/reports/1050244
Penyerang punya kredensial dan sesi login yang belum lolos enforcement faktor kedua grup. Menukar token sesi passphrase antar sesi membuat dashboard terbuka walau faktor kedua diwajibkan. Token sesi tidak terikat cukup kuat pada status autentikasi sesi asalnya.
Pola token sesi tidak terikat status faktor sesi asalnya.

### 16. Cloudflare, Sign in with Apple melewati 2FA akun existing
Platform HackerOne. Disclosed 27 Jun 2022. Payout 1.000 dolar AS.
URL asli https://hackerone.com/reports/1593404
Penyerang membuat Apple ID dengan email yang sama seperti target. Sign in with Apple bekerja pada akun existing dan melewati faktor kedua akun itu. Identitas dari provider eksternal diterima tanpa membuktikan penyerang adalah pemilik akun lama dan tanpa menagih faktor kedua.
Pola identitas email eksternal dipercaya dan jalur sibling melewati faktor kedua.

### 17. Superhuman atau Grammarly, mode MFA email dan device trust yang belum kedaluwarsa
Platform HackerOne. Disclosed 12 Aug 2019. Payout 2.500 dolar AS.
URL asli https://hackerone.com/reports/665722
Penyerang berada pada device korban saat masa device trust belum kedaluwarsa. Mode MFA email memungkinkan faktor kedua dilewati dari device itu. Prasyarat device korban menurunkan posisi penyerang, tetapi program tetap membayar karena jaminan MFA yang dijanjikan tidak berlaku.
Pola kepercayaan device lama menggantikan faktor kedua.

### 18. inDrive, ganti nomor menerima OTP 0000 untuk nomor mana pun
Platform HackerOne. Disclosed 9 Oct 2024. Payout total 2.000 dolar AS, terdiri bounty 1.000 dolar AS dan bonus 1.000 dolar AS.
URL asli https://hackerone.com/reports/2588329
Penyerang login dengan akun sendiri dan mengganti nomor telepon. Flow menerima kode 0000 untuk nomor mana pun, sehingga nomor korban bisa ditempel ke akun penyerang dan berujung takeover. Kode yang seharusnya membuktikan kepemilikan nomor ternyata tidak membuktikan apa apa.
Pola kode pendek diterima salah dan bukti kepemilikan runtuh.

### 19. Eternal atau Zomato, endpoint auth cukup bermodal email untuk memberi token valid
Platform HackerOne. Disclosed 17 Aug 2017. Payout 1.000 dolar AS.
URL asli https://hackerone.com/reports/245408
Penyerang hanya tahu email korban. Endpoint auth memberi access token valid hanya dari email itu, sehingga login sebagai user mana pun terbuka. Tidak ada kredensial, kode, atau bukti kepemilikan yang ditagih.
Pola identitas yang diklaim langsung ditukar token sesi.

### 20. Nextcloud, ID4me di user_oidc tidak memverifikasi signature JWT
Platform HackerOne. Disclosed 7 Jun 2026. Payout 2.500 dolar AS.
URL asli https://hackerone.com/reports/3489490
Penyerang mengendalikan authority ID4me jahat. Integrasi user_oidc tidak memverifikasi signature JWT, sehingga authority itu bisa mengaku sebagai user mana pun. Token palsu diterima sebagai bukti login.
Pola JWT diterima tanpa verifikasi signature dan issuer.

### 21. Nextcloud, ID4ME tidak memvalidasi signature atau expiration
Platform HackerOne. Disclosed 14 Jul 2024. Payout 750 dolar AS.
URL asli https://hackerone.com/reports/1878391
Penyerang menyodorkan token ID4ME yang signature dan masa berlakunya tidak divalidasi. Sistem menerima klaim identitas dari token itu. Kasus ini lebih tua dari kasus ID4me berikutnya dan menunjukkan varian yang sama pada integrasi yang sama.
Pola JWT diterima tanpa verifikasi signature dan expiration.

### 22. Internet Bug Bounty, ticket TLS antar virtual host melewati client authentication
Platform HackerOne. Disclosed 27 May 2025. Payout terbaca 432 dolar AS per peneliti dengan split.
URL asli https://hackerone.com/reports/2978267
Penyerang menghubungkan ke virtual host lain pada server yang sama. Ticket resumption TLS antar virtual host pada NGINX dan OpenSSL membuat client authentication bisa dilewati. Nominal per peneliti dicatat apa adanya dan total split tidak diklaim tanpa verifikasi.
Pola bukti autentikasi transport dipakai ulang lintas konteks yang salah.

### 23. Shopify, external login service terhubung ke email belum terverifikasi
Platform HackerOne. Disclosed 13 Apr 2022. Payout 1.600 dolar AS.
URL asli https://hackerone.com/reports/1018489
Penyerang membuat akun dengan email yang bukan miliknya lalu menghubungkan external login service walau email belum terverifikasi. Awalnya program menganggap perilaku itu intentional untuk akun berumur di bawah 24 jam dan menutupnya Informative, lalu membuka lagi, mengubah perilaku, dan membayar. Riwayat itu penting sebagai batas antara fitur signup dan backdoor login.
Pola email belum terverifikasi dipercaya sebagai bukti kepemilikan akun.

### 24. Discourse, invite token tidak terikat email dan redeem login sebagai korban
Platform HackerOne. Disclosed 6 Nov 2017. Payout 1.024 dolar AS.
URL asli https://hackerone.com/reports/242765
Penyerang punya akun trust level cukup untuk membuat invite. Endpoint redeem memakai invite key tanpa memverifikasi email yang terikat, lalu parameter email korban membuat sesi login sebagai korban termasuk admin. Token yang diterbitkan untuk satu tujuan dipakai menukar identitas orang lain.
Pola token invite tidak terikat subjek yang dituju.

### 25. Shopify, spasi di akhir email meruntuhkan throttle login Storefront API
Platform HackerOne. Disclosed 7 Dec 2021. Payout 3.500 dolar AS.
URL asli https://hackerone.com/reports/1363672
Penyerang tidak login dan memegang Storefront API token. Throttle login mutation memakai representasi email yang berubah bila ditambah spasi di akhir, sedangkan autentikasi tetap menganggapnya akun yang sama. Percobaan login berulang terhadap akun valid bisa dilanjutkan melewati batas yang seharusnya menghentikannya.
Pola batas percobaan runtuh karena kunci throttle dan kunci autentikasi tidak sama.

### 26. Coinbase, transfer internal sibling melewati konfirmasi 2FA transfer keluar
Platform HackerOne. Disclosed 25 Sep 2014. Payout 1.000 dolar AS.
URL asli https://hackerone.com/reports/10554
Penyerang sudah masuk akun dan korban mengaktifkan konfirmasi faktor kedua untuk setiap pengiriman bitcoin. Flow transfer internal antar wallet diganti tujuan walletnya ke wallet luar akun, dan transfer berhasil tanpa kode faktor kedua. Ini step up transaksi, bukan login, tetapi faktor yang dijanjikan dilewati lewat jalur sibling.
Pola jalur sibling melewati cek faktor di jalur utama.

### 27. GitLab, JWT Workhorse valid bocor dan bisa dipakai autentikasi sebagai SSH key mana pun
Platform HackerOne. Disclosed 5 Jul 2022. Payout 10.000 dolar AS.
URL asli https://hackerone.com/reports/1040786
Penyerang login dengan akun sendiri dan memakai API upload state untuk mengekspos JWT Workhorse yang valid. Token internal itu lalu membuka jalan autentikasi sebagai SSH key mana pun hanya dengan menyebut ID key pada header. Inti yang dihitung adalah token internal diterima sebagai bukti identitas, silang path traversal disebut satu kalimat ini saja.
Pola token internal bocor lalu diterima sebagai bukti identitas.

### 28. Microsoft, kode reset 7 digit ditebak lewat request bersamaan
Platform Microsoft MSRC. Publikasi Mar 2021. Payout 50.000 dolar AS.
URL asli https://www.cysecurity.news/2021/03/researcher-laxman-muthiyah-awarded-with.html
Penyerang tidak login dan tahu email atau nomor korban. Kode reset 7 digit memang punya rate limit untuk request berurutan, tetapi request bersamaan dalam jumlah besar melewati pemblokiran itu. Reset password akun mana pun terbuka, termasuk akun dengan faktor kedua menurut peneliti, dan bounty dibayar lewat jalur distribusi HackerOne pada 9 Feb 2021.
Pola batas percobaan kode pendek runtuh oleh konkurensi.

### 29. Microsoft, aplikasi Azure AD multi tenant menerima tenant asing ke CMS Bing
Platform Microsoft MSRC. Disclosed 29 Mar 2023. Payout 40.000 dolar AS.
URL asli https://www.cve-db.com/article/bingbang-aad-misconfiguration-led-to-bing-com-results-manipulation-and-account-takeover-cc7264cc
Penyerang membuat user di tenant Azure AD miliknya sendiri. Aplikasi internal Microsoft termasuk CMS Bing terdaftar multi tenant tanpa cek tenant atau otorisasi user yang benar, sehingga user tenant asing bisa login. Silang dampaknya sampai manipulasi hasil Bing dan XSS, tetapi inti masuknya adalah autentikasi tenant asing diterima.
Pola token tenant asing diterima tanpa cek keanggotaan tenant tujuan.

### 30. Nextcloud, faktor kedua bisa dilewati sesudah kredensial benar
Platform HackerOne. Disclosed 14 Jul 2024. Payout 1.000 dolar AS.
URL asli https://hackerone.com/reports/2419776
Penyerang sudah punya kredensial korban. Dalam keadaan tertentu faktor kedua sesudah login bisa dilewati menurut advisory vendor. Mekanisme rinci tidak dibuka penuh pada sumber yang dibaca, jadi entri ini dicatat sebatas batas yang terbukti, yaitu kredensial saja cukup padahal faktor kedua aktif.
Pola jalur sesudah password tidak menegakkan faktor kedua.

### 31. Nextcloud, TOTP tanpa perlindungan bruteforce yang cukup
Platform HackerOne. Disclosed 26 Mar 2023. Payout 750 dolar AS.
URL asli https://hackerone.com/reports/1265709
Penyerang berada pada konteks autentikasi yang menagih TOTP. Percobaan kode TOTP tidak dibatasi cukup kuat sehingga tebakan berulang bisa mengalahkan faktor kedua. Program membayar walau bukti yang terbaca lebih berupa advisory throttling daripada demonstrasi takeover penuh.
Pola batas percobaan kode pendek tidak cukup.

### 32. HackerOne, scanner email membuka link verifikasi dan identitas perusahaan diklaim
Platform HackerOne. Disclosed 19 Nov 2024. Payout 2.500 dolar AS.
URL asli https://hackerone.com/reports/2798380
Penyerang login dengan akun sendiri lalu mengganti email ke alamat perusahaan target. Scanner email perusahaan membuka link verifikasi secara otomatis dan email dianggap terverifikasi tanpa tindakan pemiliknya. Identitas perusahaan itu lalu bisa dipakai masuk layanan terkait melewati harapan SAML.
Pola verifikasi email selesai oleh kunjungan otomatis, bukan bukti kepemilikan.

### 33. Meta, kode 6 digit Accounts Center ditebak tanpa rate limit dan 2FA SMS dimatikan
Platform Meta Bug Bounty. Publikasi 31 Jan 2023. Payout 27.200 dolar AS.
URL asli https://technewsday.com/meta-fixes-bug-that-can-bypass-facebook-2fa/
Penyerang tahu nomor telepon korban. Accounts Center meminta kode 6 digit untuk mengonfirmasi nomor, tetapi endpoint Instagram tidak membatasi percobaan, sehingga kode bisa ditebak sampai nomor dianggap terkonfirmasi oleh penyerang. Akibatnya faktor kedua SMS Facebook korban bisa dimatikan.
Pola batas percobaan kode pendek tidak ada dan berujung pelemahan faktor kedua.

### 34. Google, domain kedaluwarsa dibeli dan Sign in with Google membuka akun ex staff
Platform Google VRP. Disclosed 13 Jan 2025. Payout 1.337 dolar AS.
URL asli https://trufflesecurity.com/blog/millions-at-risk-due-to-google-s-oauth-flaw?ref=arabroot.io
Penyerang membeli domain startup yang sudah mati lalu membuat ulang alamat email staff lama di Google Workspace baru. Layanan pihak ketiga yang percaya klaim email dan domain dari Sign in with Google memberi login ke akun ex staff di Slack, Notion, Zoom, dan sistem HR. Google awalnya menutupnya wont fix, lalu membuka lagi dan membayar.
Pola klaim email dan domain dipercaya tanpa identitas immutable pemilik lama.

### 35. Chaturbate, parameter billing menempel email penyerang lalu reset mengambil akun
Platform HackerOne. Disclosed 19 Sep 2018. Payout 8.000 dolar AS.
URL asli https://hackerone.com/reports/394329
Penyerang login dan membeli langganan fanclub. Parameter pembelian bisa dimanipulasi untuk membeli atas nama user lain, dan bila akun target belum punya email, email penyerang terpasang pada akun itu. Password reset sesudahnya mengambil akun target, dengan prasyarat pembelian dan akun tanpa email.
Pola bukti reset diarahkan ke email yang ditempel penyerang.

## Tidak dihitung dan tersaring

Automattic Jetpack SSO report 2037902 valid dan mekanismenya kuat, yaitu invite memverifikasi email lalu SSO membuka akun WordPress yang cocok, tetapi payout terbaca 0 dolar AS, jadi tidak dihitung berbayar. URL https://hackerone.com/reports/2037902

Report VK 2FA, Slack authentication bypass, Eternal partners login, Mapbox OAuth, dan GitLab mint OAuth token punya nominal atau judul yang menjanjikan, tetapi mekanisme inti autentikasinya tidak terbaca cukup dari sumber yang dibuka, jadi tidak diisi ke daftar inti. Google springboard tersaring karena access control internal dan sudah masuk sesi 1. Mattermost reset link lewat http dan Mozilla hapus akun tanpa faktor kedua tersaring karena batas autentikasinya lemah atau hanya step up. Basecamp deeplink token dan GitLab Workhorse versi token theft murni hanya dihitung bila tokennya terbukti diterima sebagai identitas, dan yang lolos saringan itu adalah kasus Workhorse di daftar inti.
