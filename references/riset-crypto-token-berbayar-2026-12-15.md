# Riset report crypto dan token berbayar, 15 Des 2026

## Angka dulu

36 report inti terverifikasi berbayar dengan nominal jelas, dari 21 program bernama plus 1 program YesWeHack yang namanya tidak disebut di writeupnya, jadi 22 entri program. Sebaran platformnya HackerOne 30 report, Microsoft MSRC 2 report, Google VRP 1 report, YesWeHack 1 report, Bugcrowd 1 report, Swisscom direct 1 report, dan Intigriti 0 report terhitung. Program bernamanya Google, Microsoft, Internet Bug Bounty, Swisscom, Nextcloud, Slack, Urban Company, 8x8, RubyGems, Atlassian-Built Apps, Phabricator, Uber, Flickr, ownCloud, Sorare, Kubernetes, Cloudflare, X, Eternal, Ian Dunn, dan Whisper.

Catatan sumber apa adanya. Pintu masuk utama bugbounty.wiki kelas crypto yang mencatat 2.131 report disclosed, lalu dicek silang ke daftar disclosed HackerOne yang memuat nominal dan id reportnya. HackerOne paling banyak terbaca karena nominalnya tampil di daftar disclosed. Bugcrowd dicari lewat halaman disclosed dan writeup, yang nominalnya terbaca jelas hanya Atlassian-Built Apps 900 dolar AS, jadi Bugcrowd 1 report terhitung. YesWeHack ketemu writeup peneliti dengan nominal 1.500 dolar AS tetapi nama programnya disamarkan, jadi dihitung dengan tanda itu dan tidak dipakai buat mengklaim nama program. Google VRP masuk lewat writeup DevSite 90.000 dolar AS. Microsoft MSRC masuk lewat Titan dan Office 365 Message Encryption, masing masing 5.000 dolar AS. Direct maintainer dan direct program masuk lewat Swisscom. Intigriti dicari lewat halaman program, daftar known issue, challenge, dan panduan JWT, yang terbaca bukan report berbayar individual dengan nominal jelas, jadi Intigriti 0 di daftar inti. Itu kekurangan sebaran yang dicatat apa adanya, bukan ditutup dengan report yang nominalnya tidak terbaca.

Batas kelas yang dipakai. Crypto dan token dihitung bila mekanisme utamanya JWT dan verifikasi tanda tangan, token acak lemah atau bisa ditebak, enkripsi dan mode yang salah, padding oracle, kunci lemah atau bocor yang dipakai, tanda tangan tidak diverifikasi atau bindingnya salah, sesi kripto yang jelas, atau hash dan perbandingan rahasia yang bocor lewat timing. Bukan sekadar auth bypass biasa tanpa inti kripto atau token. Report dua kelas dicatat di sini hanya bila mekanisme utamanya kripto atau token, dan silangnya disebut satu kalimat.

## Daftar inti

### 1. Google DevSite, secret OAuth dipakai juga sebagai kunci tanda tangan sesi Flask

Platform Google VRP. Writeup 12 Okt 2026, dilaporkan 6 Agu 2026. Payout 90.000 dolar AS.
URL asli https://news.1881.is/article/102722

Posisi penyerang anonim yang meminta cookie sesi ke endpoint OAuth. Batas yang ditembus integritas sesi Flask di platform DevSite bersama. Mekanismenya cookie sesi hanya ditandatangani dan tidak dienkripsi, isinya memuat secret OAuth, dan secret yang sama dipakai sebagai SECRET_KEY Flask. Bukti dampaknya peneliti menghitung ulang tanda tangan, memalsukan sesi, lalu membuktikan eksekusi lewat jeda waktu yang mengikuti angka payload. Diterima karena kunci penanda tangan bocor dari cookie yang dibagikan ke siapa saja dan sesi palsu diterima server. Silangnya RCE dan info disclosure, inti tembusnya kunci tanda tangan bocor dan dipakai ulang.

Pola kunci bocor yang dipakai buat menandatangani sesi.

### 2. Microsoft Titan, JWT diperiksa isinya tetapi tanda tangannya tidak diverifikasi

Platform Microsoft MSRC. Dilaporkan 5 Sep 2026, bounty 17 Sep 2026. Payout 5.000 dolar AS.
URL asli https://securityboulevard.com/2026/10/teen-scores-5k-bounty-for-jwt-flaw-in-microsoft-titan-analytics-service/

Posisi penyerang pihak luar yang bisa mengirim token ke layanan Titan. Batas yang ditembus identitas admin pada akses SQL analitik. Mekanismenya tenant, audience, aplikasi, dan user di dalam JWT divalidasi, tetapi tanda tangan token tidak pernah diverifikasi. Bukti dampaknya token tanpa tanda tangan sah dengan identitas admin memberi akses admin. Diterima karena isi token dipercaya tanpa bukti kriptografi bahwa token diterbitkan pihak yang berhak.

Pola JWT tanpa verifikasi tanda tangan.

### 3. Microsoft Office 365 Message Encryption, mode ECB membocorkan pola plaintext

Platform Microsoft MSRC. Dilaporkan Jan 2022, dibayar 19 Jan 2022. Payout 5.000 dolar AS.
URL asli https://malware.news/t/microsoft-disputes-report-on-office-365-message-encryption-issue-after-awarding-bug-bounty/64191

Posisi penyerang pihak yang memperoleh email terenkripsi. Batas yang ditembus kerahasiaan isi email terenkripsi. Mekanismenya mode ECB mengenkripsi blok plaintext yang sama menjadi blok ciphertext yang sama, sehingga pola gambar dan isi berulang bisa disimpulkan. Bukti dampaknya struktur isi terlihat dari ciphertext tanpa kunci. Diterima dan dibayar pada awalnya, lalu Microsoft menyatakan isu ini tidak melewati bar keamanan mereka dan tidak menerbitkan patch, jadi report ini dicatat sebagai berbayar dengan sengketa vendor, bukan dobel sebagai negatif.

Pola mode enkripsi salah yang membocorkan pola.

### 4. Internet Bug Bounty WebCrypto, generator acak lemah melemahkan kunci

Platform HackerOne. Disclosed 9 Apr 2023. Payout 4.000 dolar AS.
URL asli https://hackerone.com/reports/1888803

Posisi penyerang pihak yang bisa memanfaatkan kunci hasil generate yang entropinya lemah. Batas yang ditembus kekuatan kunci WebCrypto di Node.js 18. Mekanismenya hasil sumber entropi tidak diperiksa saat keygen, sehingga kunci bisa terbentuk lebih lemah dari yang dijanjikan. Bukti dampaknya advisory CVE-2022-35255 dan perbaikan di hulu. Diterima karena kegagalan entropi langsung mengenai kunci yang dihasilkan, bukan sekadar nama algoritma.

Pola randomness lemah pada pembuatan kunci.

### 5. Swisscom MyCloud Safe, reset passphrase dan kode recovery tidak mengikat kunci dengan benar

Platform Swisscom direct. Tes undangan Okt 2022. Payout CHF 750 plus CHF 3.000, total CHF 3.750 dalam satu writeup dua temuan.
URL asli https://bugbounty.wiki/r/swisscom-hacking-swisscoms-end-to-end-encrypted-cloud-storage-for-4-000

Posisi penyerang pihak yang menguasai jalur reset atau kode recovery akun tes. Batas yang ditembus enkripsi ujung ke ujung penyimpanan cloud. Mekanismenya reset passphrase tidak merotasi private key, dan kode recovery tidak dikonsumsi sampai langkah terakhir sehingga passphrase recovery yang terbungkus bisa dibuka tanpa menghabiskan kode. Bukti dampaknya dua temuan dibayar terpisah dalam satu writeup. Diterima karena siklus hidup kunci dan kode recovery tidak mengikat akses baru ke kunci baru.

Pola rotasi kunci dan konsumsi token recovery yang lemah.

### 6. Internet Bug Bounty OpenSSL Marvin Attack, timing RSA membocorkan plaintext

Platform HackerOne. Disclosed 21 Des 2023. Payout 2.540 dolar AS.
URL asli https://hackerone.com/reports/2270225

Posisi penyerang pihak yang bisa mengukur waktu dekripsi RSA berulang kali. Batas yang ditembus kerahasiaan plaintext RSA. Mekanismenya perbedaan timing pada dekripsi memberi oracle gaya Bleichenbacher. Bukti dampaknya advisory CVE-2022-4304 dan jalur pemulihan plaintext yang dijelaskan peneliti. Diterima karena timingnya terikat ke rahasia dekripsi, bukan nilai publik.

Pola timing oracle pada dekripsi.

### 7. Internet Bug Bounty OpenSSL DH, subgroup kecil dan eksponen dipakai ulang

Platform HackerOne. Disclosed 28 Mar 2016. Payout 2.500 dolar AS.
URL asli https://hackerone.com/reports/113288

Posisi penyerang pihak yang bisa memberi parameter DH ke korban. Batas yang ditembus kunci privat DH. Mekanismenya parameter bukan safe prime dan eksponen privat dipakai ulang membuka jalan pemulihan kunci lewat subgroup kecil. Bukti dampaknya advisory CVE-2016-0701. Diterima karena binding parameter dan pemakaian ulang eksponen mengubah pertukaran kunci menjadi pemulihan kunci.

Pola parameter pertukaran kunci tidak divalidasi.

### 8. Internet Bug Bounty padding oracle AES CBC dengan AES NI

Platform HackerOne. Disclosed 19 Mei 2016. Payout 2.500 dolar AS.
URL asli https://hackerone.com/reports/136986

Posisi penyerang man in the middle pada trafik AES CBC. Batas yang ditembus kerahasiaan trafik terenkripsi. Mekanismenya pemeriksaan MAC pada jalur AES NI memberi padding oracle. Bukti dampaknya advisory CVE-2016-2107 dan dekripsi trafik oleh pihak tengah. Diterima karena oracle paddingnya nyata pada implementasi yang dipakai.

Pola padding oracle implementasi.

### 9. Nextcloud ID4me, tanda tangan JWT tidak diverifikasi

Platform HackerOne. Disclosed 7 Jun 2026. Payout 2.500 dolar AS.
URL asli https://hackerone.com/reports/3489490

Posisi penyerang pihak yang mengendalikan otoritas ID4me jahat atau token identitas palsu. Batas yang ditembus login pengguna Nextcloud lewat User OIDC. Mekanismenya tanda tangan JWT pada penanganan ID4me tidak diverifikasi sebelum identitas dipercaya. Bukti dampaknya advisory menyebut penyerang bisa mengaku sebagai pengguna mana pun dan mengakses filenya. Diterima karena token identitas diterima tanpa bukti tanda tangan.

Pola JWT tanpa verifikasi tanda tangan.

### 10. Slack DTLS, private key berada di domain publik

Platform HackerOne. Disclosed 12 Mar 2020. Payout 2.000 dolar AS.
URL asli https://hackerone.com/reports/531032

Posisi penyerang pihak yang mengetahui private key DTLS yang tersebar publik. Batas yang ditembus sesi media SRTP. Mekanismenya private key yang seharusnya rahasia diketahui publik sehingga pihak lain bisa menyamar atau membajak aliran. Bukti dampaknya program membayar 2.000 dolar AS untuk kunci yang benar benar dipakai. Diterima karena kuncinya bukan contoh, melainkan kunci sesi nyata.

Pola private key bocor yang dipakai.

### 11. Internet Bug Bounty DiffieHellman, kunci tidak dibuat ulang sesudah kunci diset

Platform HackerOne. Disclosed 30 Jun 2023. Payout 1.800 dolar AS.
URL asli https://hackerone.com/reports/2038484

Posisi penyerang pihak yang bisa memanfaatkan kunci DH lama yang tetap dipakai. Batas yang ditembus kesegaran kunci pertukaran. Mekanismenya objek DiffieHellman tidak membuat kunci baru sesudah kunci diset, sehingga materi kunci lama bertahan melewati maksud pemanggil. Bukti dampaknya program Internet Bug Bounty membayar 1.800 dolar AS. Diterima karena siklus hidup kunci di library menyimpang dari janji API.

Pola kunci lama bertahan karena siklus hidup salah.

### 12. Urban Company, kunci sesi Flask lemah memalsukan token reset admin

Platform HackerOne. Disclosed 30 Jan 2022. Payout 1.500 dolar AS.
URL asli https://bugbounty.wiki/r/urbancompany-critical-full-compromise-of-jarvis-new-urbanclap-com-via-weak-session

Posisi penyerang pihak luar yang menebak atau memperoleh kunci sesi lemah. Batas yang ditembus akun admin Redash. Mekanismenya kunci penanda tangan sesi Flask lemah sehingga token reset password buat user id 1 bisa dipalsukan. Bukti dampaknya kompromi admin ditunjukkan peneliti. Diterima karena kunci lemah langsung menjadi token reset yang sah.

Pola kunci sesi lemah menjadi token palsu.

### 13. Nextcloud enkripsi ujung ke ujung, public key tidak diverifikasi dengan benar

Platform HackerOne. Disclosed 23 Sep 2021. Payout 1.500 dolar AS.
URL asli https://hackerone.com/reports/1189162

Posisi penyerang pihak yang bisa mengganti public key penerima. Batas yang ditembus kerahasiaan file terenkripsi ujung ke ujung di Desktop dan Android. Mekanismenya public key penerima tidak diverifikasi dengan benar sebelum dipakai mengenkripsi. Bukti dampaknya program membayar 1.500 dolar AS. Diterima karena enkripsi diarahkan ke kunci yang tidak terikat ke pemilik sah.

Pola binding public key tidak diverifikasi.

### 14. Program YesWeHack tanpa nama, secret JWT adalah kata default

Platform YesWeHack. Writeup 19 Sep 2026. Payout 1.500 dolar AS.
URL asli https://medium.com/@yOnly_/my-first-bug-bounty-finding-was-critical-exploiting-a-weak-jwt-secret-for-account-takeover-dd56a07b5c92

Posisi penyerang pengguna biasa dengan akun sendiri. Batas yang ditembus akun pengguna lain. Mekanismenya secret HS256 adalah kata default sehingga token bisa ditandatangani ulang dengan UserId akun tes kedua milik peneliti. Bukti dampaknya pengambilalihan akun tes kedua ditunjukkan dan dinilai critical. Diterima karena secret lemah terbukti dipakai menandatangani token produksi, nama programnya tidak disebut di writeup.

Pola secret JWT lemah dan bisa ditebak.

### 15. 8x8, algorithm confusion JWT dari RS256 ke HS256

Platform HackerOne. Disclosed 22 Jul 2026. Payout 1.337 dolar AS.
URL asli https://hackerone.com/reports/3800870

Posisi penyerang pihak yang mengetahui public key RSA dan identifier target serta sesi aktif yang disyaratkan. Batas yang ditembus akses baca API v1. Mekanismenya verifier tidak mengunci algoritma, sehingga token HS256 yang ditandatangani memakai public key RSA sebagai secret HMAC diterima. Bukti dampaknya endpoint baca menerima token palsu, endpoint yang mengubah state menolak, dan fix mengunci RS256. Diterima karena binding algoritma dan jenis kunci salah, walau dampaknya terbatas baca.

Pola algorithm confusion JWT.

### 16. RubyGems, tanda tangan gem dipalsukan lewat entri arsip ganda

Platform HackerOne. Disclosed 3 Agu 2018. Payout 1.000 dolar AS.
URL asli https://hackerone.com/reports/275269

Posisi penyerang pembuat gem jahat. Batas yang ditembus verifikasi tanda tangan gem pada mode keamanan tinggi. Mekanismenya entri arsip dengan nama sama diproses berbeda, verifikasi memakai entri terakhir sedangkan instalasi mengekstrak entri pertama. Bukti dampaknya isi yang tidak terverifikasi terpasang melewati pemeriksaan tanda tangan. Diterima karena yang diverifikasi bukan yang dipasang.

Pola binding tanda tangan ke isi yang dipasang salah.

### 17. Internet Bug Bounty JWE, serangan invalid curve

Platform HackerOne. Disclosed 12 Nov 2019. Payout 1.000 dolar AS.
URL asli https://hackerone.com/reports/213437

Posisi penyerang pihak yang mengirim titik kurva tidak valid ke penerima JWE. Batas yang ditembus kunci privat penerima. Mekanismenya titik invalid curve tidak ditolak sehingga operasi kunci membocorkan informasi kunci. Bukti dampaknya program membayar 1.000 dolar AS. Diterima karena validasi titik kurva adalah bagian dari keamanan pertukaran kunci.

Pola validasi kurva dan kunci publik lemah.

### 18. Nextcloud desktop, sertifikat bertanda tangan tidak diverifikasi

Platform HackerOne. Disclosed 27 Apr 2023. Payout 1.000 dolar AS.
URL asli https://hackerone.com/reports/1679267

Posisi penyerang pihak yang menyisipkan sertifikat palsu pada enkripsi ujung ke ujung. Batas yang ditembus kepercayaan kunci penerima di desktop client. Mekanismenya sertifikat bertanda tangan yang diterima tidak diverifikasi. Bukti dampaknya program membayar 1.000 dolar AS. Diterima karena rantai kepercayaan kunci putus di client.

Pola sertifikat kunci tidak diverifikasi.

### 19. Internet Bug Bounty BN_mod_exp, hasil hitung kripto salah di x86 64

Platform HackerOne. Disclosed 12 Apr 2016. Payout 1.000 dolar AS.
URL asli https://hackerone.com/reports/128169

Posisi penyerang pihak yang memanfaatkan operasi eksponensiasi modular yang salah. Batas yang ditembus kebenaran operasi kripto OpenSSL. Mekanismenya BN_mod_exp memberi hasil salah pada jalur x86 64 tertentu. Bukti dampaknya program membayar 1.000 dolar AS. Diterima karena kesalahan hitung pada primitif kripto merusak jaminan operasi di atasnya.

Pola implementasi primitif kripto salah.

### 20. Atlassian-Built Apps, bypass verifikasi tanda tangan dari Slack

Platform Bugcrowd. Disclosed 6 Mar 2024. Payout 900 dolar AS.
URL asli https://bugbounty.wiki/r/atlassianapps-signature-verification-bypass-from-slack-allows-unlimited-operations

Posisi penyerang pihak yang mengirim request seolah dari Slack. Batas yang ditembus operasi integrasi Jira Server for Slack. Mekanismenya verifikasi tanda tangan request Slack bisa dilewati. Bukti dampaknya ringkasan disclosed menyebut operasi tanpa batas dan severity tinggi. Diterima karena tanda tangan webhook adalah gerbang kepercayaan integrasi.

Pola tanda tangan webhook tidak mengikat request.

### 21. Nextcloud ID4ME, tanda tangan dan expiration tidak divalidasi

Platform HackerOne. Disclosed 14 Jul 2024. Payout 750 dolar AS.
URL asli https://hackerone.com/reports/1878391

Posisi penyerang pihak yang mengirim token ID4ME palsu atau kedaluwarsa. Batas yang ditembus login identitas Nextcloud. Mekanismenya tanda tangan dan masa berlaku token tidak divalidasi. Bukti dampaknya program membayar 750 dolar AS, terpisah dari report ID4me tahun 2026. Diterima karena token diterima tanpa bukti penerbit dan tanpa batas waktu.

Pola JWT tanpa verifikasi tanda tangan dan expiration.

### 22. Phabricator, padding oracle dan chosen ciphertext pada penyimpanan file

Platform HackerOne. Disclosed 5 Apr 2017. Payout 750 dolar AS.
URL asli https://hackerone.com/reports/216746

Posisi penyerang pihak yang bisa memberi ciphertext pilihan ke format penyimpanan file. Batas yang ditembus kerahasiaan dan integritas file terenkripsi. Mekanismenya AES CBC tanpa integritas memberi padding oracle dan chosen ciphertext. Bukti dampaknya program membayar 750 dolar AS. Diterima karena mode tanpa autentikasi memberi oracle dekripsi.

Pola enkripsi tanpa autentikasi memberi oracle.

### 23. Uber, CBC cut and paste mengubah tujuan redirect terenkripsi

Platform HackerOne. Disclosed 12 Agu 2016. Payout 500 dolar AS.
URL asli https://hackerone.com/reports/126203

Posisi penyerang pengguna yang memegang ciphertext tujuan redirect. Batas yang ditembus integritas tujuan redirect. Mekanismenya CBC yang malleable memungkinkan blok ciphertext dipotong dan ditempel untuk mengubah plaintext tujuan. Bukti dampaknya redirect eksternal terbukti, klaim XSS tidak ditunjukkan. Diterima pada dampak redirect yang terbukti, bukan klaim lanjutannya.

Pola ciphertext malleable tanpa integritas.

### 24. Flickr, cookie signing rusak di dagobah.flickr.com

Platform HackerOne. Disclosed 24 Mei 2022. Payout 479 dolar AS.
URL asli https://hackerone.com/reports/1440290

Posisi penyerang pihak luar yang memalsukan cookie bertanda tangan. Batas yang ditembus integritas cookie sesi atau identitas. Mekanismenya penanda tanganan cookie rusak sehingga nilai cookie bisa diubah dan tetap dipercaya. Bukti dampaknya program membayar 479 dolar AS dan menandai critical pada judul report. Diterima karena cookie bertanda tangan adalah batas kepercayaan sesi.

Pola cookie signing rusak.

### 25. ownCloud, mode enkripsi tanpa autentikasi bisa diubah admin storage

Platform HackerOne. Disclosed 4 Apr 2016. Payout 350 dolar AS.
URL asli https://hackerone.com/reports/108082

Posisi penyerang admin storage yang tidak seharusnya bisa mengubah isi terenkripsi. Batas yang ditembus integritas file terenkripsi pengguna. Mekanismenya AES CFB tanpa integritas memungkinkan ciphertext diubah menjadi plaintext pilihan pada executable terenkripsi. Bukti dampaknya perubahan isi ditunjukkan peneliti. Diterima karena enkripsi tanpa autentikasi tidak melindungi integritas dari pihak penyimpan.

Pola enkripsi tanpa autentikasi bisa diubah.

### 26. Sorare, token konfirmasi email bisa diubah digitnya

Platform HackerOne. Disclosed 3 Feb 2023. Payout 300 dolar AS.
URL asli https://hackerone.com/reports/1817214

Posisi penyerang pihak yang memegang atau menebak token konfirmasi. Batas yang ditembus aktivasi dan autentikasi akun tes. Mekanismenya mengubah digit token konfirmasi tetap mengautentikasi akun tes, menunjukkan token bisa ditebak atau validasinya kurang. Bukti dampaknya tautan konfirmasi bisa dipakai ulang dan akun tes terambil. Diterima karena token konfirmasi adalah bukti kepemilikan email.

Pola token konfirmasi lemah dan bisa dipakai ulang.

### 27. Phabricator, kunci TOTP lebih pendek dari rekomendasi RFC 4226

Platform HackerOne. Disclosed 7 Des 2018. Payout 300 dolar AS.
URL asli https://hackerone.com/reports/435648

Posisi penyerang pihak yang menyerang secret TOTP pengguna. Batas yang ditembus faktor kedua. Mekanismenya kunci TOTP yang dibuat lebih pendek dari minimum rekomendasi RFC 4226 sehingga ruang secret menyempit. Bukti dampaknya program membayar 300 dolar AS. Diterima sebagai pelemahan secret token, dengan catatan versi yang hanya menyebut panjang tanpa jalur serangan biasanya dihargai rendah.

Pola secret token terlalu pendek.

### 28. Nextcloud client, public key server tidak diverifikasi

Platform HackerOne. Disclosed 23 Sep 2021. Payout 250 dolar AS.
URL asli https://hackerone.com/reports/1192470

Posisi penyerang pihak tengah yang mengganti public key server. Batas yang ditembus kepercayaan client ke server. Mekanismenya client tidak memverifikasi public key server yang diterima. Bukti dampaknya program membayar 250 dolar AS. Diterima karena kunci server tanpa verifikasi membuka penyamaran.

Pola binding public key server tidak diverifikasi.

### 29. Kubernetes elections, secret sesi Flask lemah

Platform HackerOne. Disclosed 19 Sep 2025. Payout 250 dolar AS.
URL asli https://hackerone.com/reports/1387366

Posisi penyerang pihak luar yang mengetahui secret sesi lemah. Batas yang ditembus integritas sesi elections.k8s.io. Mekanismenya SECRET_KEY Flask bernilai lemah yang mudah ditebak sehingga sesi bisa dimanipulasi. Bukti dampaknya program membayar 250 dolar AS. Diterima karena secret sesi produksi bisa ditebak.

Pola secret sesi lemah.

### 30. Cloudflare Sign in with Apple, JWT berumur panjang dan tidak bisa dicabut

Platform HackerOne. Disclosed 27 Jun 2022. Payout 250 dolar AS.
URL asli https://hackerone.com/reports/1593413

Posisi penyerang pihak yang memperoleh token JWT pengguna. Batas yang ditembus durasi dan pencabutan sesi. Mekanismenya JWT berumur panjang dan tidak bisa dicabut sehingga token yang bocor memberi impersonasi tahan lama. Bukti dampaknya program membayar 250 dolar AS. Diterima karena siklus hidup token memperpanjang dampak kebocoran.

Pola token berumur panjang tanpa pencabutan.

### 31. X, POODLE pada host Twitter

Platform HackerOne. Disclosed 20 Sep 2015. Payout 140 dolar AS.
URL asli https://hackerone.com/reports/41240

Posisi penyerang pihak tengah pada koneksi SSLv3. Batas yang ditembus kerahasiaan cookie dan trafik. Mekanismenya padding oracle SSLv3 pada host Twitter. Bukti dampaknya program membayar 140 dolar AS, nominal kecil yang menunjukkan batas harga serangan protokol lama. Diterima pada masanya karena oracle paddingnya nyata.

Pola padding oracle protokol lama.

### 32. Nextcloud, token peserta proposal bisa ditebak

Platform HackerOne. Disclosed 4 Jan 2026. Payout 100 dolar AS.
URL asli https://hackerone.com/reports/3385434

Posisi penyerang pihak luar yang menebak token peserta proposal. Batas yang ditembus akses dan pengiriman suara proposal. Mekanismenya nilai token tidak cukup acak. Bukti dampaknya advisory CVE-2025-66511 menyebut akses tidak sah dan pengiriman suara. Diterima karena token peserta adalah bukti hak ikut serta.

Pola token acak lemah.

### 33. Eternal, length extension MD5 menjadi injeksi HTML

Platform HackerOne. Disclosed 1 Sep 2017. Payout 100 dolar AS.
URL asli https://hackerone.com/reports/251572

Posisi penyerang pihak yang memegang URL redirect bertanda tangan hash secret prefix. Batas yang ditembus integritas parameter redirect. Mekanismenya konstruksi MD5 secret prefix bisa diperpanjang sehingga parameter tambahan diterima sebagai bertanda tangan sah. Bukti dampaknya injeksi HTML terbukti, eksekusi script tidak ditunjukkan. Diterima pada dampak yang terbukti, nominalnya kecil.

Pola konstruksi hash tanda tangan salah.

### 34. Ian Dunn, cache_page_secret konstan di regolith

Platform HackerOne. Disclosed 30 Des 2016. Payout 25 dolar AS.
URL asli https://hackerone.com/reports/185914

Posisi penyerang pihak yang membaca kode dan mengetahui secret konstan. Batas yang ditembus kepercayaan cache halaman yang ditandatangani secret itu. Mekanismenya secret yang seharusnya unik bernilai konstan untuk semua instalasi. Bukti dampaknya program membayar 25 dolar AS, nominal sangat kecil. Diterima sebagai secret konstan yang dipakai, bukan sekadar string mirip kunci.

Pola secret konstan yang dipakai.

### 35. Whisper, OpenSSL CCS CVE-2014-0224

Platform HackerOne. Disclosed 10 Apr 2015. Payout 10 dolar AS.
URL asli https://hackerone.com/reports/50885

Posisi penyerang pihak tengah pada handshake TLS. Batas yang ditembus kerahasiaan dan integritas sesi TLS. Mekanismenya ChangeCipherSpec yang dipaksakan lebih awal melemahkan kunci sesi. Bukti dampaknya program membayar 10 dolar AS. Diterima pada masanya, nominalnya menunjukkan CVE library lama pada aset program dihargai sangat rendah.

Pola cacat protokol kripto library.

### 36. Internet Bug Bounty Node.js, pemeriksaan integritas bisa dilewati lewat digest internal

Platform HackerOne. Disclosed 30 Nov 2023. Payout 1.270 dolar AS.
URL asli https://hackerone.com/reports/2208860

Posisi penyerang pihak yang bisa mengubah binding crypto internal. Batas yang ditembus pemeriksaan integritas policy Node.js. Mekanismenya verifikasi integritas mempercaya digest dari binding crypto internal yang bisa diubah, sehingga kode yang dimodifikasi dimuat dengan izin terpercaya. Bukti dampaknya program membayar 1.270 dolar AS. Diterima karena digest yang menjadi akar kepercayaan bisa diganti penyerang. Silangnya eksekusi kode, inti tembusnya binding digest integritas.

Pola akar kepercayaan digest bisa diganti.

## Tidak dihitung dan tersaring

Apache Airflow default signing key tidak dihitung sebagai satu report karena writeupnya menyebut total lebih dari 13.000 dolar AS lintas HackerOne dan Bugcrowd serta satu perusahaan transportasi 4.500 dolar AS tanpa nama program dan platform tunggal yang terbaca jelas. Writeup JWT secret fintech di bugbounty.wiki tidak dihitung karena rentang 3.000 sampai 5.000 dolar AS tanpa nominal awarded dan tanpa nama program. Writeup Bugcrowd JWT manipulation tidak dihitung karena bounty ditulis empat digit tersamar dan programnya tidak bernama. Linktree JWT expiration report 1760403, Argo CD JWT audience report 1889161, GitHub SAML signature report 2579939, GitHub invite token report 2197801, CoinMate HMAC report 3670955, dan Automattic DKIM report 550937 tidak dihitung karena nominalnya tidak tampil atau bertentangan antar sumber. Challenge Intigriti soal JWT secret lemah tidak dihitung karena challenge bukan report program bounty. Klaim YesWeHack HealthTrack alg none dari blog sekunder tidak dihitung karena nominalnya tidak terbaca. Report validasi sertifikat TLS murni disaring keluar kecuali binding kuncinya menjadi mekanisme utama, supaya kelas ini tidak dobel dengan kelas lain dan tidak melebar menjadi daftar scanner TLS.
