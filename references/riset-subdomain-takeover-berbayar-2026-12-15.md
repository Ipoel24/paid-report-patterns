# Riset report subdomain takeover berbayar, 15 Des 2026

## Angka dulu

42 report inti terverifikasi berbayar dengan nominal jelas, dari 27 program bernama plus 1 program diredaksi pada writeup Cyrex. Semua report inti dari HackerOne atau writeup peneliti atas report HackerOne, karena pencarian Bugcrowd, Intigriti, dan YesWeHack hanya menghasilkan kebijakan program dan tabel reward, bukan report individual berbayar dengan nominal dan URL report yang terbaca. Rentang nominal 50 sampai 10.000 dolar AS, median daftar ini 500 dolar AS. Angka 10.000 dan 5.000 bukan harga takeover polos. Yang 10.000 adalah rantai email SendGrid Uber, yang 5.000 adalah gabungan takeover CloudFront dan cookie SSO Uber. Takeover polos tertinggi di daftar ini 3.000 dolar AS pada Snapchat Fastly dan writeup Cyrex yang dirantai session bersama. Nominal paling rapat di 500 dolar AS sebanyak 12 report, lalu 750, 1.000, 250, dan 100 dolar AS.

Catatan sumber apa adanya. Pintu masuk utama filter CyberSIXT teknik subdomain takeover dan bounty paid yang menampilkan 31 report HackerOne Valid dengan nominal, dicek silang ke bugbounty.wiki kelas subdomain takeover dan riset payoutnya, daftar top subdomain takeover HackerOne, report asli, dan writeup peneliti. bugbounty.wiki mencatat sampel platform 31 report berbayar dari 23 program dengan median 500 dolar AS dan tertinggi 3.100 dolar AS pada halaman riset payout, sedangkan halaman kelasnya menyebut top bounty 10.000 dolar AS. Sampelnya berbeda, jadi angka itu tidak digabung. Daftar ini lebih besar karena memasukkan report berbayar yang nominalnya terbaca dari timeline report, rekap HackerOne, atau writeup peneliti walau tabel CyberSIXT menampilkannya kosong, contohnya Uber SendGrid, Uber saostatic, HackerOne Unbounce, dan Snapchat email. Report yang nominalnya konflik, kosong, atau hanya potensi dimasukkan ke bagian tidak dihitung, bukan dikarang.

Batas kelas yang dipakai. Inti dihitung bila resource di provider benar benar berhasil diklaim penyerang, atau hostname korban berhasil diikat ke akun penyerang lewat celah verifikasi provider, lalu konten, email, atau session korban dummy terbukti berada di tangan penyerang. Dangling DNS saja tanpa klaim resource tidak masuk inti. Broken link dokumentasi tidak masuk inti. Domain utama yang diambil alih dicatat sebagai silang batas kelas. Cookie scope, OAuth redirect, dan email dibedakan tegas di bagian pola. Cookie yang hanya disebut sebagai kemungkinan tidak dihitung sebagai bukti cookie. OAuth redirect murni tidak punya cukup report berbayar ternominal di riset ini, jadi tidak dibuatkan kartu mandiri. Email hanya punya 2 report berbayar ternominal yang kuat, jadi email dibahas sebagai jalur rantai dan batas policy, bukan kartu mandiri.

## Daftar inti

### 1. Uber em.uber.com, Inbound Parse SendGrid belum diklaim lalu email subdomain dibaca

Platform HackerOne. Dilaporkan 4 Agu 2016 menurut rekap buku Web Hacking 101 dan writeup peneliti, diperbaiki 20 Jul 2016 menurut writeup. Payout 10.000 dolar AS.
URL asli https://hackerone.com/reports/156536

Posisi penyerang pemilik akun SendGrid biasa. Batas yang ditembus email masuk subdomain Uber. Mekanismenya MX em.uber.com menunjuk mx.sendgrid.net tetapi Inbound Parse belum diklaim Uber di SendGrid, peneliti mengklaim hostname itu dan memasang webhook penerima, lalu email yang masuk ke subdomain diteruskan ke servernya. Bukti dampaknya email sungguhan terbaca, dan beberapa subdomain lain disebut rentan dengan cara sama. Diterima karena ini bukan halaman phishing, melainkan isi email organisasi yang bocor. Silangnya email provider verification bypass, bukan dangling CNAME web biasa.

Pola hostname email belum diklaim di provider dan webhook menerima isi email.

### 2. Uber saostatic.uber.com, CloudFront yatim dirantai cookie SSO bersama

Platform HackerOne. Disclosed 13 Jul 2017. Payout 5.000 dolar AS untuk dua isu gabungan menurut writeup peneliti.
URL asli https://hackerone.com/reports/219205

Posisi penyerang pihak luar tanpa akun Uber. Batas yang ditembus SSO auth.uber.com dan session user di semua subdomain uber.com. Mekanismenya saostatic.uber.com menunjuk CloudFront tetapi hostname tidak lagi terdaftar di CloudFront, peneliti membuat distribution baru dengan hostname itu dan menyajikan konten sendiri, lalu cookie session sementara yang diterbitkan untuk semua subdomain uber.com bisa bocor ke subdomain hasil takeover. Bukti dampaknya authentication bypass dan impersonasi di layanan Uber lain. Diterima karena takeover polos berubah jadi pencurian session lintas layanan. Catatan jujur, nominal ini harga rantai gabungan, bukan harga takeover CloudFront saja.

Pola CDN hostname bisa diklaim ulang plus cookie parent domain.

### 3. Snapchat fastly.sc-cdn.net, layanan Fastly dibatalkan tetapi DNS tertinggal

Platform HackerOne. Disclosed 22 Agu 2016. Payout 3.000 dolar AS.
URL asli https://hackerone.com/reports/154425

Posisi penyerang pihak luar. Batas yang ditembus hostname CDN yang masih dipercaya client Snapchat lama. Mekanismenya DNS masih menunjuk layanan Fastly yang sudah tidak dikendalikan Snapchat, peneliti membuktikan kontrol dengan menyajikan halaman sendiri. Bukti dampaknya program menyatakan request tidak terautentikasi dan tidak mengekspos access token atau cookie, tetapi subset kecil client lama bisa menerima konten berbahaya. Diterima mahal walau cookie dan token tidak terbukti bocor, karena hostname masih menerima trafik client nyata.

Pola CDN hostname bisa diklaim ulang dengan trafik client nyata.

### 4. Program diredaksi lewat Cyrex, Azure Websites test dirantai session ASP bersama

Platform writeup peneliti, program diredaksi. Dilaporkan 30 Jan 2023, diperbaiki hari yang sama. Payout 3.000 dolar AS.
URL asli https://cyrex.tech/resources/insights/cyrex-engineers-at-work-bug-bounty-write-up

Posisi penyerang pihak luar. Batas yang ditembus session aplikasi utama dan akun user lain. Mekanismenya subdomain test menunjuk nama azurewebsites.net yang berhasil diklaim di Azure, lalu session ASP yang dipakai bersama di semua subdomain membuat takeover berujung account takeover user lain. Bukti dampaknya rantai sampai ambil alih akun, severity Critical 9.5 menurut writeup. Diterima karena harga takeover biasa yang diperkirakan peneliti 500 sampai 1.500 dolar AS naik oleh rantai session. Kelemahan sumbernya program diredaksi, jadi kuat untuk pola, lemah untuk hitungan program.

Pola PaaS app terhapus plus session bersama semua subdomain.

### 5. Cloudflare r2.dev, fitur R2 custom domains dipakai mengambil subdomain

Platform HackerOne. Disclosed 28 Sep 2022. Payout 1.125 dolar AS.
URL asli https://hackerone.com/reports/1700276

Posisi penyerang pengguna fitur R2. Batas yang ditembus namespace subdomain r2.dev milik platform. Mekanismenya fitur custom domains R2 dipakai untuk mengikat subdomain r2.dev ke akun penyerang. Bukti dampaknya subdomain platform bisa dikendalikan pihak yang bukan pemiliknya. Diterima karena celahnya ada pada verifikasi kepemilikan custom domain di platform sendiri, bukan sekadar DNS korban yang tertinggal.

Pola SaaS custom domain tanpa verifikasi kepemilikan cukup.

### 6. Lyst storybook.lystit.com, bucket S3 tidak diklaim dan static hosting menyajikan konten

Platform HackerOne. Disclosed 22 Jan 2020. Payout 1.000 dolar AS.
URL asli https://hackerone.com/reports/779442

Posisi penyerang pihak luar. Batas yang ditembus origin storybook.lystit.com. Mekanismenya CNAME menunjuk bucket S3 yang tidak diklaim, peneliti mendaftarkan bucket itu dan mengaktifkan static website hosting sehingga konten arbitrer tampil dari subdomain korban. Bukti dampaknya konten penyerang tersaji dari hostname tepercaya, report juga mengklaim stored XSS dan potensi bypass same origin policy ke domain lystit lain. Diterima karena klaim bucket terbukti dan hostname masih bernama resmi. Klaim same origin dicatat sebagai klaim report, bukan pencurian cookie terbukti.

Pola bucket storage tidak diklaim.

### 7. Grab cdn.grab.com, CloudFront distribution tidak aman

Platform HackerOne. Disclosed 24 Feb 2021. Payout 1.000 dolar AS.
URL asli https://hackerone.com/reports/352869

Posisi penyerang pihak luar. Batas yang ditembus hostname CDN Grab. Mekanismenya judul report menyebut insecure CloudFront distribution pada cdn.grab.com, detail langkah klaim tidak terbaca penuh di sumber yang dibuka, jadi mekanisme ditulis sejauh itu. Bukti dampaknya report Valid Medium dengan nominal tampil di tabel CyberSIXT. Diterima pada harga CDN hostname resmi, sejajar Lyst dan HackerOne Unbounce.

Pola CDN hostname bisa diklaim ulang.

### 8. HackerOne info.hacker.one, celah API Unbounce mengklaim domain pelanggan

Platform HackerOne. Disclosed 27 Mar 2017. Payout 1.000 dolar AS menurut rekap HackerOne.
URL asli https://hackerone.com/reports/202767

Posisi penyerang pengguna Unbounce. Batas yang ditembus hostname info.hacker.one dan ratusan domain pelanggan Unbounce lain. Mekanismenya CNAME menunjuk layanan halaman eksternal Unbounce, celah API Unbounce memungkinkan user mengklaim domain apa pun yang DNSnya menunjuk unbouncepages.com, peneliti mengklaim domain dan menaruh halaman PoC. Bukti dampaknya halaman penyerang tampil di hostname HackerOne dan jalur phishing login disebut. Diterima karena ini bukan resource yatim, melainkan verifikasi provider yang bisa dilewati untuk domain yang masih milik korban.

Pola SaaS custom domain tanpa verifikasi kepemilikan cukup.

### 9. HackerOne subdomain hacker.one, celah CNAME Instapage

Platform HackerOne. Disclosed 20 Sep 2016. Payout 1.000 dolar AS menurut rekap HackerOne.
URL asli https://hackerone.com/reports/159156

Posisi penyerang pengguna Instapage. Batas yang ditembus subdomain hacker.one. Mekanismenya celah CNAME Instapage dipakai mengambil subdomain korban ke akun penyerang. Bukti dampaknya takeover terbukti pada hostname program sendiri. Diterima karena provider landing page mempercayai CNAME tanpa memastikan pengklaim adalah pemilik domain.

Pola SaaS custom domain tanpa verifikasi kepemilikan cukup.

### 10. Shipt test.shipt.com, Heroku instance test ditinggalkan

Platform HackerOne. Disclosed 2 Agu 2018. Payout 750 dolar AS.
URL asli https://hackerone.com/reports/387760

Posisi penyerang pihak luar. Batas yang ditembus hostname test resmi Shipt. Mekanismenya DNS basi menunjuk Heroku instance test yang ditinggalkan dan bisa diklaim ulang. Bukti dampaknya program menyatakan subdomain tidak aktif dipakai dan tidak terhubung ke aplikasi produksi, tetapi tetap membayar dan segera menangani. Diterima karena klaim resource terbukti pada hostname resmi, walau trafik dan trust lanjutannya lemah. Ini pembanding penting melawan Shopify blog.exchangemarketplace.com yang klaimnya terbukti tetapi nol karena domain tidak pernah dipakai.

Pola PaaS app terhapus pada subdomain test.

### 11. Zenly brand.zen.ly, subdomain brand diambil alih

Platform HackerOne. Disclosed 17 Feb 2022. Payout 750 dolar AS.
URL asli https://hackerone.com/reports/1474784

Posisi penyerang pihak luar. Batas yang ditembus hostname brand resmi Zenly. Mekanismenya detail provider tidak terbaca penuh di sumber yang dibuka, judul dan status Valid Medium dengan nominal tampil yang menjadi dasar hitungan. Bukti dampaknya takeover pada nama brand yang mudah dipakai impersonasi. Diterima di atas median, menunjukkan nama hostname yang terlihat publik menaikkan harga dibanding hostname internal acak.

Pola klaim resource terbukti pada hostname brand.

### 12. GitLab, GitLab Pages dipakai memonitor dan membajak domain massal

Platform HackerOne. Disclosed 21 Feb 2018. Payout 750 dolar AS.
URL asli https://hackerone.com/reports/312118

Posisi penyerang pengguna GitLab. Batas yang ditembus custom domain banyak pemilik. Mekanismenya ringkasan sekunder menyebut GitLab Pages mengizinkan custom domain diklaim pada repo sebelum domain benar benar menunjuk GitLab, sehingga domain bisa diklaim lebih dulu secara massal. Mekanisme rinci ini ditandai sebagai ringkasan sekunder, bukan kutipan report asli. Bukti dampaknya judul report sendiri menyebut hijack domain dalam jumlah massal dan program membayar High 750 dolar AS. Diterima karena satu celah verifikasi membuka banyak hostname sekaligus.

Pola SaaS custom domain tanpa verifikasi kepemilikan cukup.

### 13. Enter romit.io, mapping WordPress.com belum diklaim

Platform HackerOne. Disclosed 3 Okt 2016. Payout 513 dolar AS.
URL asli https://hackerone.com/reports/173681

Posisi penyerang pihak luar yang membayar mapping. Batas yang ditembus seluruh subdomain romit.io menurut judul report. Mekanismenya subdomain CNAME ke wordpress.com tetapi belum dimapping atau diklaim di sana, halaman error mengundang siapa pun memappingnya, penyerang membayar mapping dan mengambil kontrol. Bukti dampaknya kontrol hostname berpindah ke akun penyerang. Diterima karena klaimnya nyata dan berbayar di provider, bukan sekadar fingerprint halaman error.

Pola site builder mapping belum diklaim.

### 14. HackerOne resources.hackerone.com, subdomain resources diambil alih

Platform HackerOne. Disclosed 15 Mei 2020. Payout 500 dolar AS.
URL asli https://hackerone.com/reports/863551

Posisi penyerang pihak luar. Batas yang ditembus hostname resources resmi. Mekanismenya detail provider tidak terbaca penuh, status Valid Low dengan nominal tampil. Bukti dampaknya takeover terbukti pada hostname yang namanya menyiratkan aset resmi. Diterima pada tarif dasar 500 dolar AS yang berulang di banyak program.

Pola klaim resource terbukti pada hostname resmi.

### 15. Mozilla subdomain firefox.com, hostname provider belum terdaftar lalu cookie besar mengganggu domain utama

Platform HackerOne. Disclosed 3 Jul 2025. Payout 500 dolar AS.
URL asli https://hackerone.com/reports/2899858

Posisi penyerang pihak luar. Batas yang ditembus subdomain firefox.com dan ketersediaan www.firefox.com. Mekanismenya subdomain adalah CNAME ke www.mozilla.org yang dihosting provider yang namanya diredaksi, tetapi nama itu belum terdaftar di provider, peneliti mengklaimnya dan membuktikan takeover. Bukti dampak tambahannya cookie sangat besar sekitar 100 KB bisa mengganggu akses ke www.firefox.com. CAA tidak mengizinkan provider menerbitkan sertifikat SSL untuk peneliti, jadi bukti HTTPS tidak lengkap, tetapi tetap dibayar. Ini cookie bloat dan gangguan ketersediaan, bukan pencurian session cookie.

Pola klaim resource terbukti plus cookie scope mengganggu domain utama.

### 16. Shopify tim-exclusive.shopify.com, Heroku instance tidak diklaim

Platform HackerOne. Disclosed 24 Feb 2021. Payout 500 dolar AS.
URL asli https://hackerone.com/reports/424669

Posisi penyerang pihak luar. Batas yang ditembus hostname kampanye Shopify. Mekanismenya DNS menunjuk Heroku instance yang tidak diklaim dan bisa dibuat ulang oleh penyerang. Bukti dampaknya konten penyerang bisa tampil dari subdomain Shopify. Diterima pada tarif dasar, berbeda dari kasus Shopify lain yang nol karena domain tidak pernah dipakai dan dampaknya minimal.

Pola PaaS app terhapus.

### 17. Mozilla addons-preview-cdn.mozilla.net, hostname Fastly belum terdaftar

Platform HackerOne. Disclosed 6 Des 2024. Payout 500 dolar AS.
URL asli https://hackerone.com/reports/2706358

Posisi penyerang pihak luar. Batas yang ditembus hostname CDN preview addons Mozilla. Mekanismenya subdomain CDN menunjuk Fastly tetapi hostname belum terdaftar di Fastly, peneliti mengklaim hostname di Fastly dan menyajikan konten sendiri. Bukti dampaknya konten penyerang tampil dari hostname CDN resmi. Diterima karena klaim di provider berhasil, bukan hanya pesan unknown domain.

Pola CDN hostname bisa diklaim ulang.

### 18. Affirm subdomain www, bucket S3 hilang lalu didaftarkan ulang

Platform HackerOne. Disclosed 18 Agu 2021. Payout 500 dolar AS.
URL asli https://hackerone.com/reports/1297689

Posisi penyerang pihak luar. Batas yang ditembus subdomain www Affirm yang sebagian diredaksi. Mekanismenya hostname menunjuk bucket S3 affirm-prod-www-cms dengan akhiran diredaksi dan bucket itu sudah tidak ada, peneliti mengambil bucket dan menaruh konten sendiri, ia juga menyebut bisa memperoleh sertifikat TLS. Bukti dampaknya konten penyerang tersaji lewat bucket hasil klaim, dengan quirk region S3 berupa PermanentRedirect yang membuat PoC terlihat lewat endpoint S3. OAuth whitelist dan cookie seluruh domain hanya disebut sebagai kemungkinan, jadi tidak dihitung sebagai dampak terbukti.

Pola bucket storage tidak diklaim.

### 19. MetaMask www.codefi.consensys.net, subdomain Codefi diambil alih

Platform HackerOne. Disclosed 16 Des 2022. Payout 500 dolar AS.
URL asli https://hackerone.com/reports/1717626

Posisi penyerang pihak luar. Batas yang ditembus hostname www Codefi di bawah consensys.net. Mekanismenya detail provider tidak terbaca penuh, status Valid Medium dengan nominal tampil. Bukti dampaknya takeover pada hostname yang membawa nama produk dan perusahaan induk. Diterima pada tarif dasar program kripto yang hostname resminya sensitif untuk phishing.

Pola klaim resource terbukti pada hostname resmi.

### 20. Uber empat subdomain dua domain, satu report satu nominal

Platform HackerOne. Disclosed 29 Apr 2021. Payout 500 dolar AS.
URL asli https://hackerone.com/reports/1116545

Posisi penyerang pihak luar. Batas yang ditembus empat hostname pada muberscolombia.com dan ubereats.pl. Mekanismenya beberapa subdomain pada dua domain bisa diambil alih dalam satu temuan. Bukti dampaknya empat hostname resmi berpindah kontrol, tetapi dibayar satu nominal 500 dolar AS. Diterima sebagai satu report, dan ini pelajaran harga bahwa banyak hostname dari akar masalah sama sering tidak dikali.

Pola klaim resource terbukti berkelompok satu akar masalah.

### 21. HackerOne vpn.inverselink.com, cloud instance yatim

Platform HackerOne. Disclosed 11 Mar 2021. Payout 500 dolar AS.
URL asli https://hackerone.com/reports/1112679

Posisi penyerang pihak luar. Batas yang ditembus hostname vpn pada domain inverselink.com. Mekanismenya dangling cloud instance yang bisa diklaim ulang. Bukti dampaknya hostname bernama vpn, yang menyiratkan akses internal, berada di tangan penyerang. Diterima Low 500 dolar AS, nama hostname sensitif tidak otomatis menaikkan severity tanpa bukti akses internal.

Pola cloud instance yatim bisa diklaim ulang.

### 22. Shopify s3.shopify.com, alias DNS ke bucket cloud storage tidak diklaim

Platform HackerOne. Disclosed 27 Feb 2017. Payout 500 dolar AS.
URL asli https://hackerone.com/reports/207576

Posisi penyerang pihak luar. Batas yang ditembus origin s3.shopify.com. Mekanismenya DNS alias menunjuk bucket cloud storage yang tidak diklaim, peneliti mengklaim bucket dan menunjukkan konten arbitrer bisa disajikan dari subdomain Shopify. Bukti dampaknya konten penyerang tampil dari hostname yang namanya menyiratkan penyimpanan resmi, risiko phishing dan script same origin disebut report. Diterima karena bucket benar benar berpindah tangan.

Pola bucket storage tidak diklaim.

### 23. Reddit reddit.ru, DNS hijacking domain negara

Platform HackerOne. Disclosed 21 Okt 2021. Payout 500 dolar AS.
URL asli https://hackerone.com/reports/1226891

Posisi penyerang pihak luar. Batas yang ditembus domain reddit.ru. Mekanismenya judul report menyebut DNS hijacking, detail delegasi tidak terbaca penuh di sumber yang dibuka. Bukti dampaknya kontrol nama domain negara bisa berpindah dari pemilik sah. Diterima Medium 500 dolar AS dan dicatat sebagai silang delegasi DNS, bukan CNAME web biasa.

Pola delegasi DNS dan zona yatim.

### 24. Mail.ru supportlocal.delivery-club.ru, subdomain terdelegasi ke cloud eksternal bisa diklaim

Platform HackerOne. Tanggal disclosed tidak terbaca persis di sumber yang dibuka. Payout 500 dolar AS.
URL asli https://hackerone.com/reports/1054765

Posisi penyerang pihak luar. Batas yang ditembus hostname supportlocal pada domain delivery-club.ru. Mekanismenya subdomain yang tidak dipakai didelegasikan ke layanan cloud eksternal dan bisa diklaim pihak lain. Bukti dampaknya hostname resmi layanan pengantaran bisa menyajikan konten penyerang. Diterima pada tarif dasar 500 dolar AS.

Pola delegasi DNS dan zona yatim.

### 25. HackerOne info.hacker.one takeover keempat, bypass perbaikan Unbounce

Platform HackerOne. Disclosed 21 Jun 2017. Payout 500 dolar AS.
URL asli https://hackerone.com/reports/220002

Posisi penyerang pengguna Unbounce. Batas yang ditembus info.hacker.one untuk keempat kalinya. Mekanismenya bypass perbaikan Unbounce sebelumnya memakai kombinasi endpoint dan parameter baru untuk mengklaim domain korban. Bukti dampaknya takeover terbukti lagi sesudah perbaikan pertama. Program menyatakan nominal diturunkan dibanding report sebelumnya dan 500 dolar AS adalah minimum mereka, dengan catatan report Unbounce berikutnya bisa lebih rendah atau nol. Diterima karena bypass perbaikan adalah temuan baru, tetapi harga turun karena kelasnya sudah dikenal program.

Pola SaaS custom domain tanpa verifikasi kepemilikan cukup.

### 26. X users.tweetdeck.com, bucket S3 users-tweetdeck-com didaftarkan ulang

Platform HackerOne. Disclosed 1 Jan 2015. Payout 420 dolar AS.
URL asli https://hackerone.com/reports/42236

Posisi penyerang pihak luar. Batas yang ditembus hostname users TweetDeck. Mekanismenya ringkasan sekunder menyebut CNAME ke bucket S3 users-tweetdeck-com yang tidak ada, bucket didaftarkan, lalu konten sendiri diunggah. Bukti dampaknya konten penyerang tampil dari subdomain TweetDeck. Diterima pada era awal program, nominalnya tidak bulat seperti tarif dasar sekarang.

Pola bucket storage tidak diklaim.

### 27. Eternal fr1.vpn.zomans.com, subdomain vpn diambil alih

Platform HackerOne. Disclosed 17 Sep 2021. Payout 350 dolar AS.
URL asli https://hackerone.com/reports/1182864

Posisi penyerang pihak luar. Batas yang ditembus hostname fr1.vpn.zomans.com. Mekanismenya detail provider belum terbaca, status Valid Medium dengan nominal tampil. Bukti dampaknya hostname bernama vpn berada di tangan penyerang. Diterima di bawah median, menunjukkan nama sensitif saja tidak cukup menaikkan harga tanpa rantai akses.

Pola klaim resource terbukti pada hostname resmi.

### 28. Shipt segway.shipt.com, DNS basi ke layanan pihak ketiga lama

Platform HackerOne. Tanggal disclosed tidak terbaca persis di sumber yang dibuka. Payout 300 dolar AS.
URL asli https://hackerone.com/reports/389783

Posisi penyerang pihak luar. Batas yang ditembus hostname segway.shipt.com. Mekanismenya DNS basi menunjuk layanan pihak ketiga lama, ringkasan menyebut PoC rinci dan tim keamanan memvalidasi lalu menghapus record. Bukti dampaknya takeover terverifikasi program. Diterima lebih rendah dari test.shipt.com, selisihnya menunjukkan penilaian program per hostname, bukan tarif tetap kelas.

Pola klaim resource terbukti pada hostname resmi.

### 29. Kubernetes api canary k8s.io, NS delegation yatim di Route 53

Platform HackerOne. Disclosed 29 Nov 2020. Payout 250 dolar AS.
URL asli https://hackerone.com/reports/746000

Posisi penyerang pihak luar. Batas yang ditembus zona DNS anak di bawah canary.k8s.io. Mekanismenya dangling NS records di Amazon Route 53 membuat delegasi zona anak bisa dikendalikan pihak lain. Bukti dampaknya penyerang berpotensi mengendalikan record di bawah delegasi itu, lebih luas dari satu halaman web. Diterima Medium 250 dolar AS, harga rendah karena hostname canary test dan tidak ada rantai session atau email yang dibuktikan.

Pola delegasi DNS dan zona yatim.

### 30. Snapchat UserVoice, domain feedback tidak diklaim

Platform HackerOne. Disclosed 4 Okt 2017. Payout 250 dolar AS.
URL asli https://hackerone.com/reports/269109

Posisi penyerang pihak luar. Batas yang ditembus hostname feedback Snapchat di UserVoice. Mekanismenya instance UserVoice tidak diklaim sehingga bisa didaftarkan ulang oleh penyerang. Bukti dampaknya halaman feedback resmi bisa menyajikan konten penyerang. Diterima High 250 dolar AS, severity tinggi tidak selalu berarti nominal tinggi di program ini.

Pola SaaS custom domain tanpa verifikasi kepemilikan cukup.

### 31. Razer helpdesk razerzone.com, Zendesk instance tidak diklaim

Platform HackerOne. Tanggal disclosed tidak terbaca persis di sumber yang dibuka. Payout 250 dolar AS.
URL asli https://hackerone.com/reports/810807

Posisi penyerang pihak luar. Batas yang ditembus hostname helpdesk Razer. Mekanismenya Zendesk instance tidak diklaim dan bisa didaftarkan ulang. Bukti dampaknya halaman bantuan resmi bisa dikendalikan penyerang, permukaan yang dipercaya user untuk dukungan dan reset akun. Diterima pada harga dasar SaaS helpdesk. Jalur email lewat helpdesk tidak dihitung terbukti di report ini.

Pola SaaS custom domain tanpa verifikasi kepemilikan cukup.

### 32. Augur slack.augur.net, record tertinggal sesudah migrasi ke Discord

Platform HackerOne. Tanggal disclosed tidak terbaca persis, CyberSIXT mencatat report tidak lagi tampil publik saat dicek 14 Nov 2026. Payout 250 dolar AS.
URL asli https://hackerone.com/reports/382995

Posisi penyerang pihak luar. Batas yang ditembus hostname slack.augur.net. Mekanismenya record tidak dihapus sesudah migrasi ke Discord invite.augur.net dan menunjuk halaman GitHub Pages yang tidak ada, PoC dilakukan untuk mengonfirmasi klaim. Bukti dampaknya hostname komunitas resmi bisa menyajikan konten penyerang. Diterima karena migrasi layanan meninggalkan DNS lama yang masih bisa diklaim.

Pola PaaS site terhapus sesudah migrasi layanan.

### 33. Snapchat sc-cdn.net, MX yatim lalu mailbox GoDaddy dibeli peneliti

Platform HackerOne. Disclosed 23 Sep 2016. Payout 250 dolar AS dari timeline report.
URL asli https://hackerone.com/reports/168476

Posisi penyerang pihak luar yang membeli akun email di provider. Batas yang ditembus email masuk dan keluar domain sc-cdn.net. Mekanismenya MX sc-cdn.net menunjuk smtp.secureserver.net dan mailstore1.secureserver.net, peneliti membeli akun email GoDaddy untuk domain itu dan bisa mengirim serta menerima email dari alamat domain tersebut. Bukti dampaknya mailbox domain korban benar benar berada di tangan peneliti dan program menutup akun itu lalu menghapus MX. Diterima karena bukti emailnya nyata, bukan sekadar record MX terlihat asing. Ini email takeover, bukan web takeover.

Pola MX yatim dan mailbox bisa didaftarkan.

### 34. TikTok Musical.ly, bucket Amazon S3 tidak diklaim

Platform HackerOne. Disclosed 7 Nov 2022. Payout 200 dolar AS.
URL asli https://hackerone.com/reports/1102537

Posisi penyerang pihak luar. Batas yang ditembus hostname Musical.ly yang menunjuk bucket S3. Mekanismenya bucket Amazon S3 tidak diklaim sehingga bisa didaftarkan ulang. Bukti dampaknya konten penyerang bisa tampil dari nama domain warisan Musical.ly. Diterima Low 200 dolar AS, domain warisan hasil akuisisi sering luput audit DNS.

Pola bucket storage tidak diklaim.

### 35. GitLab gl-canary.freetls.fastly.net, domain takeover terkait Fastly

Platform HackerOne. Disclosed 30 Mei 2023. Payout 200 dolar AS.
URL asli https://hackerone.com/reports/716677

Posisi penyerang pihak luar. Batas yang ditembus hostname canary Fastly GitLab. Mekanismenya domain takeover terkait Fastly pada gl-canary.freetls.fastly.net. Bukti dampaknya hostname canary bisa dikendalikan penyerang. Diterima Low 200 dolar AS, hostname canary dan namespace provider membuat harganya di bawah CDN hostname brand.

Pola CDN hostname bisa diklaim ulang.

### 36. Razer iosota.razersynapse.com, dangling DNS ke Amazon S3 dibuktikan

Platform HackerOne. Tanggal disclosed tidak terbaca persis di sumber yang dibuka. Payout 200 dolar AS.
URL asli https://hackerone.com/reports/813313

Posisi penyerang pihak luar. Batas yang ditembus hostname update iosota Razer Synapse. Mekanismenya dangling DNS dan takeover lewat Amazon S3 dibuktikan peneliti. Bukti dampaknya hostname yang namanya menyiratkan distribusi update bisa menyajikan konten penyerang. Ringkasan program menyebut subdomain takeover sendiri sebenarnya tidak masuk scope, tetapi Razer berterima kasih atas laporan yang jelas dan membayar. Catatan scope ini penting, report ini bukan bukti semua program menerima kelas ini.

Pola bucket storage tidak diklaim.

### 37. X mk.prd.vine.co, subdomain produksi Vine diambil alih

Platform HackerOne. Disclosed 13 Feb 2017. Payout 140 dolar AS.
URL asli https://hackerone.com/reports/191323

Posisi penyerang pihak luar. Batas yang ditembus hostname mk.prd.vine.co. Mekanismenya detail provider tidak terbaca penuh, nominal tampil di tabel CyberSIXT. Bukti dampaknya hostname produksi warisan Vine bisa dikendalikan penyerang. Diterima rendah, domain warisan layanan yang sudah ditutup dinilai kecil walau namanya resmi.

Pola klaim resource terbukti pada hostname warisan.

### 38. Acronis www.cyberlynx.lu, domain utama diambil alih

Platform HackerOne. Disclosed 12 Okt 2021. Payout 100 dolar AS.
URL asli https://hackerone.com/reports/1256389

Posisi penyerang pihak luar. Batas yang ditembus domain utama www.cyberlynx.lu. Mekanismenya judul report menyebut subdomain takeover of main domain, detail provider tidak terbaca penuh. Bukti dampaknya hostname utama bisa dikendalikan penyerang. Diterima Medium 100 dolar AS dan dicatat sebagai silang batas kelas karena ini domain utama, bukan subdomain sempit.

Pola delegasi DNS dan zona yatim.

### 39. Slack podcasts.slack-core.com, subdomain podcast diambil alih

Platform HackerOne. Disclosed 4 Jan 2017. Payout 100 dolar AS.
URL asli https://hackerone.com/reports/195350

Posisi penyerang pihak luar. Batas yang ditembus hostname podcasts pada slack-core.com. Mekanismenya detail provider tidak terbaca penuh, status Valid Low dengan nominal tampil. Bukti dampaknya hostname konten resmi bisa menyajikan konten penyerang. Diterima rendah karena permukaan podcast jauh dari session dan data user.

Pola klaim resource terbukti pada hostname konten.

### 40. WePay staging.wepay.com, hostname staging menunjuk Fastly

Platform HackerOne. Tanggal disclosed tidak terbaca persis, status No longer public di CyberSIXT. Payout 100 dolar AS.
URL asli https://hackerone.com/reports/93106

Posisi penyerang pihak luar. Batas yang ditembus hostname staging WePay. Mekanismenya staging.wepay.com menunjuk Fastly dan hostname bisa diklaim ulang. Bukti dampaknya subdomain staging perusahaan pembayaran bisa menyajikan konten penyerang. Diterima rendah, staging tanpa rantai ke produksi dihargai kecil.

Pola CDN hostname bisa diklaim ulang.

### 41. BTFS subdomain uptime, hostname status diambil alih

Platform HackerOne. Disclosed 5 Mei 2020. Payout 100 dolar AS.
URL asli https://hackerone.com/reports/824909

Posisi penyerang pihak luar. Batas yang ditembus subdomain uptime BTFS. Mekanismenya detail provider tidak terbaca penuh, status Valid High dengan nominal tampil. Bukti dampaknya halaman status resmi bisa dikendalikan penyerang. Diterima High tetapi hanya 100 dolar AS, contoh lagi severity dan nominal tidak selalu sejalan.

Pola klaim resource terbukti pada hostname status.

### 42. Omise accessday.opn.ooo, subdomain acara diambil alih

Platform HackerOne. Disclosed 11 Jun 2023. Payout 50 dolar AS.
URL asli https://hackerone.com/reports/1963213

Posisi penyerang pihak luar. Batas yang ditembus hostname accessday.opn.ooo. Mekanismenya detail provider tidak terbaca penuh, status Valid Medium dengan nominal tampil. Bukti dampaknya hostname acara resmi bisa menyajikan konten penyerang. Diterima paling rendah di daftar inti, hostname acara sekali pakai tanpa trust lanjutan memang dihargai kecil.

Pola klaim resource terbukti pada hostname acara.

## Pola kandidat kartu

### Kartu 1. CDN hostname bisa diklaim ulang

Dukungan 6 report dari 6 program, yaitu Snapchat Fastly 3.000, Grab CloudFront 1.000, Mozilla Fastly 500, GitLab Fastly 200, WePay Fastly 100, dan Uber CloudFront 5.000 sebagai rantai gabungan. Batas yang ditembus adalah kepercayaan client dan browser pada hostname CDN resmi. Bukti yang dibayar adalah hostname berhasil ditambahkan atau diklaim di akun provider penyerang dan konten sendiri tampil di subdomain korban, bukan fingerprint unknown domain saja. Harga naik bila hostname masih menerima trafik client seperti Snapchat, atau dirantai cookie SSO seperti Uber. Harga turun pada canary dan staging. Provider modern sering menandai klaim lintas akun sebagai tidak rentan atau edge case, jadi status provider harus dicek saat hunt, bukan mengandalkan fingerprint lama.

### Kartu 2. Bucket storage tidak diklaim

Dukungan 6 report dari 6 program, yaitu Lyst S3 1.000, Affirm S3 500, Shopify s3 500, X TweetDeck S3 420, TikTok Musical.ly S3 200, dan Razer iosota S3 200. Batas yang ditembus adalah origin subdomain korban. Mekanismenya nama bucket yang hilang didaftarkan ulang, lalu static hosting membuat subdomain korban menyajikan konten penyerang. Region dan endpoint penting, Affirm menunjukkan redirect region bisa membuat PoC terlihat setengah jalan bila hanya membuka subdomain. Dampak naik bila bucket menyajikan script, aset aplikasi, halaman login, atau konten yang dipercaya origin lain. Tanpa rantai itu harganya berkumpul di 200 sampai 500 dolar AS.

### Kartu 3. PaaS app atau site terhapus, DNS tertinggal

Dukungan 5 report dari 4 program bernama plus 1 program diredaksi, yaitu Shipt test Heroku 750, Shopify Heroku 500, Augur GitHub Pages 250, Enter WordPress.com mapping 513, dan Cyrex Azure Websites 3.000 sebagai rantai session. Batas yang ditembus adalah hostname resmi yang appnya sudah mati. Subdomain test, staging, docs, slack, storybook, dan microsite lama sering lolos audit, apalagi sesudah migrasi layanan seperti Augur. Bukti kuat adalah app atau site baru dengan nama yang sama berhasil dibuat dan custom domain korban terikat ke akun penyerang. Shipt membuktikan hostname test yang tidak terhubung produksi tetap bisa dibayar 750 dolar AS, tetapi Shopify negatif membuktikan hostname yang tidak pernah dipakai bisa nol, jadi riwayat pemakaian dan trafik harus dicek sebelum submit.

### Kartu 4. SaaS custom domain tanpa verifikasi kepemilikan cukup

Dukungan 7 report dari 5 program, yaitu HackerOne Unbounce 1.000, HackerOne Instapage 1.000, HackerOne Unbounce bypass 500, Cloudflare R2 1.125, GitLab Pages mass claim 750, Snapchat UserVoice 250, dan Razer Zendesk 250. Ini berbeda dari dangling resource. Resource korban bisa saja masih ada, tetapi provider hanya melihat CNAME ada atau bahkan tidak memverifikasi kepemilikan domain, lalu mengizinkan akun lain mengikat hostname korban. Helpdesk, landing page, feedback, status page, dan site builder adalah permukaan utama. Bukti yang dibayar adalah hostname korban terikat ke akun penyerang dan konten penyerang tampil, idealnya dengan file penanda nonmalicious di path yang tidak mengganggu. Harga turun tajam pada pengulangan kelas yang sudah dikenal program, seperti info.hacker.one keempat.

### Kartu 5. Delegasi DNS dan record yatim lintas jenis

Dukungan 5 report dari 5 program, yaitu Kubernetes NS Route 53 250, Reddit DNS hijacking 500, Mail.ru delegasi cloud 500, Acronis domain utama 100, dan Snapchat MX 250. Batas yang ditembus lebih luas dari satu halaman web karena NS delegation memberi kontrol zona anak, dan MX memberi kontrol email. Penyerang berpotensi membuat record web, mail, verifikasi, dan sertifikat untuk nama di bawah delegasi itu. Bukti harus menunjukkan zona atau mailbox benar benar bisa dibuat atau dikendalikan, bukan hanya SERVFAIL atau record NS terlihat asing. Harga di daftar ini rendah sampai menengah karena tidak ada rantai session atau isi email organisasi yang dibuktikan, kecuali Snapchat email yang mailboxnya nyata tetapi hanya 250 dolar AS.

### Kartu 6. Rantai trust lanjutan, cookie scope dan email, OAuth belum terbukti berbayar

Dukungan 5 report dari 4 program bernama plus 1 program diredaksi, yaitu Uber SendGrid email 10.000, Uber saostatic cookie SSO 5.000, Cyrex session bersama 3.000, Mozilla cookie bloat 500, dan Snapchat MX email 250. Kartu ini sengaja digabung karena cookie murni dan email murni masing masing belum mencapai 5 report ternominal, dan OAuth redirect murni tidak punya report berbayar ternominal yang ketemu di riset ini. Bedanya tegas. Cookie scope berarti session cookie parent domain bocor ke subdomain hasil takeover atau cookie dari subdomain mengganggu domain utama, buktinya cookie korban dummy terbaca, session fixation terbukti, atau aksi atas nama korban dummy berhasil, Mozilla hanya membuktikan gangguan ketersediaan bukan pencurian session. Email berarti mailbox atau webhook menerima email sungguhan, atau pesan terkirim dengan SPF dan DKIM alignment terbukti, mengklaim hostname web tidak otomatis membuktikan bisa mengirim email sah. OAuth redirect berarti hostname hasil takeover ada di whitelist redirect atau reply_to dan code atau token korban dummy benar benar mendarat di endpoint penyerang, contoh terkuatnya justru negatif Microsoft Azure DevOps yang nol karena policy, jadi OAuth adalah jalur eskalasi yang harus dibuktikan per program, bukan pola berbayar yang sudah mapan. Affirm yang hanya menyebut cookie dan OAuth sebagai kemungkinan tidak dihitung di kartu ini.

## Tidak dihitung dan tersaring

HackerOne coursework Hacker101 report 514451 nominal 500 dolar AS tidak dihitung karena judulnya menyebut repository coursework dan Heroku app rentan takeover, bukan jelas subdomain produksi yang diklaim. Dua broken link Kubernetes report 1466889 dan 1434179 masing masing 100 dolar AS tidak dihitung karena broken link dokumentasi, bukan subdomain takeover murni. Uber rider.uber.com CloudFront, signup.uber.com Netlify, dan translate de fr uber.com disebut daftar sekunder dengan nominal beragam tetapi tidak masuk inti karena nominal per report tidak terverifikasi cukup di sumber yang dibuka. Razer ftp.thx.com dan estore.razersynapse.com masing masing 250 dolar AS menurut daftar top report tidak dihitung karena ID report belum ketemu. Boozt SendGrid 120 dolar AS tidak dihitung karena judulnya memakai kata potential dan bukti klaim resource belum terbaca. Affirm TLD belum terdaftar report 1312365 tidak dihitung karena mekanismenya teoretis dan nominalnya konflik antar daftar. HackerOne hackerone.engineering report 2085260 tidak dihitung karena program menyatakan bonus tanpa bounty, konflik dengan daftar sekunder yang menyebut 1.000 dolar AS. Shopify competition.shopify.com report 365853 tidak dihitung karena nominal tidak tampil. Report info.hacker.one kedua dan ketiga tidak dihitung karena nominal konflik atau kosong. GitLab Mailgun email.mg.gitlab.com report 174983 dan WakaTime Mailgun report 244474 tidak dihitung sebagai berbayar karena nominal tidak tampil dan daftar sekunder menampilkannya nol, walau mekanismenya kuat untuk pola email. Klaim writeup anonim 4.500 dan 8.000 dolar AS tidak dipakai karena program diredaksi menjadi nama samaran dan tidak ada URL report.
