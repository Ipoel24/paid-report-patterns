# CSRF, clickjacking, dan open redirect

Kartu di file ini lolos syarat kuat. Tiap kartu dicek ke minimal 5 report asli dari minimal 3 program berbeda, minimal 1 berbayar dengan nominal jelas, dan minimal 3 report independen, sesuai aturan kartu di SKILL.md. Fondasi kelas ini 42 report berbayar unik dari 24 program, terdiri CSRF 19 report, clickjacking 8 report, dan open redirect 15 report, dengan 13 pembanding negatif. Rentang nominal inti 50 sampai 44.250 dolar AS. Rincian lengkapnya ada di references/riset-csrf-clickjacking-redirect-berbayar-2026-12-15.md dan references/riset-csrf-clickjacking-redirect-negatif-2026-12-15.md.

Nilai kelas ini menyatu di akar client trust, tetapi pisah di bukti yang dibayar. Akarnya satu, browser membawa sesi, origin tepercaya, atau token ke konteks yang dikendalikan penyerang. Pada CSRF korban melakukan aksi tanpa niat karena request membawa cookie korban. Pada clickjacking korban mengklik tanpa niat karena frame menyembunyikan aksi sebenarnya. Pada open redirect korban memercayai origin awal lalu mendarat di origin penyerang, dan token ikut berpindah bila ada di URL. Harganya pisah mengikuti bukti dampak akhir. Triager tidak membayar nama kelas, melainkan membayar perubahan state sensitif, token yang benar benar sampai ke penyerang, dan aksi satu klik bernilai. Menggabungkan harga login CSRF murni dengan CSRF consent OAuth, atau redirect polos dengan redirect token, akan menggelembungkan ekspektasi dan melemahkan gerbang submit.

Syarat kuat pembuka. Temuan yang dibayar menunjukkan aksi sensitif benar benar jalan atas nama korban, token benar benar sampai ke tujuan penyerang, atau satu klik menjalankan aksi bernilai. Halaman yang bisa diframe saja, redirect ke situs jahat saja, login CSRF tanpa rantai, dan token yang ada di form tetapi tidak pernah diuji verifikasinya adalah versi lemahnya.

## Kartu 1. CSRF aksi sensitif, consent, token, integrasi, dan console admin

Bukti: 12 report, 10 program. Meta, Microsoft, PayPal, GitHub, Argo CD, GitLab, HackerOne, Stripe, TikTok, Shopify. Nominal jelas yang terbaca 1.900 sampai 25.000 dolar AS.

Report yang dibaca:

1. Meta Facebook dialog endpoint, 25.000 dolar AS. Endpoint dialog menerima endpoint pilihan penyerang, membuat POST, dan menempelkan token fb_dtsg sendiri sampai account takeover satu klik. https://securityaffairs.com/81219/hacking/facebook-csrf-flaw.html
2. Microsoft Live OAuth, 24.000 dolar AS. CSRF pada API login melewati persetujuan OAuth sehingga aplikasi penyerang mendapat akses akun korban. https://www.securityweek.com/microsoft-pays-24000-authentication-flaw-livecom/
3. Microsoft authentication, 13.000 dolar AS. URL autentikasi rentan CSRF mengirim login token korban ke server penyerang. https://www.securityweek.com/researcher-gets-13000-microsoft-authentication-flaw/?noamp=mobile
4. PayPal token dapat dipakai ulang, 10.000 dolar AS. Token autentikasi CSRF dipakai ulang untuk tambah email, tambah privileged user bisnis, ubah metode pembayaran, dan reset password. https://www.securityweek.com/researcher-earns-10000-reporting-paypal-account-hijacking-bug/
5. GitHub Enterprise management console, 10.000 dolar AS. Path traversal melewati perlindungan CSRF management console admin. https://hackerone.com/reports/1497169
6. Argo CD parent domain yang sama, 4.660 dolar AS. HTML pada parent domain yang sama memanggil API Argo CD sebagai admin walau cookie SameSite Lax. https://hackerone.com/reports/2326194
7. PayPal Xoom, 3.500 dolar AS. Pencurian alamat email dan posting ke Twitter atas nama korban. https://hackerone.com/reports/450796
8. GitLab GraphQL mutation lewat GET, 3.370 dolar AS. POST mewajibkan header X-CSRF-Token, GET tidak, tetapi mutation tetap jalan lewat GET. https://hackerone.com/reports/1122408
9. HackerOne Slack integration setup, 2.500 dolar AS. Setup integrasi Slack tanpa perlindungan CSRF menanam jalur kepercayaan pilihan penyerang. https://hackerone.com/reports/170552
10. Stripe Dashboard, 2.500 dolar AS. Validasi token CSRF mati total di dashboard keuangan. https://hackerone.com/reports/1493437
11. TikTok Webcast Origin kosong, 2.500 dolar AS. API mengandalkan header Origin tetapi menerima request saat header itu tidak ada. https://hackerone.com/reports/1543234
12. Shopify authenticity token, 1.900 dolar AS. Token tidak diverifikasi pada aksi ubah nama bisnis. https://hackerone.com/reports/994504

Root cause: perlindungan CSRF hilang, mati, tidak diverifikasi, atau bisa dilewati lewat perbedaan method, path traversal ke console, header Origin kosong yang diterima, token yang ditempel server sendiri, token yang tidak terikat kuat ke sesi dan aksi, dan request same site dari sibling subdomain atau parent domain yang menembus SameSite Lax. Aksi akhirnya yang menentukan harga adalah consent OAuth, tambah email, token keluar, setup integrasi, console admin, cluster Kubernetes, dan pengaturan pembayaran.

Posisi penyerang: pemilik situs luar, halaman pada parent domain yang sama, atau pembuat link dan form lintas situs. Korban sedang login, pada kasus console dan cluster korban berprivilege admin. Penyerang tidak perlu mencuri cookie karena browser korban yang mengirim request.

Batas keamanan yang ditembus: dari situs atau konteks penyerang ke sesi korban, consent pemberian akses aplikasi, integrasi workspace, console admin perusahaan, dan cluster yang dikelola korban.

Bentuk bukti yang dibayar: state sensitif benar benar berubah di akun dummy korban, consent terlewati dan aplikasi penyerang mendapat akses, token sampai ke server penyerang, integrasi pilihan penyerang terpasang, atau API admin cluster terpanggil sebagai korban. Kontras dengan request tanpa sesi dan dengan token salah wajib ditunjukkan supaya jelas perlindungan yang gagal.

Batas versi yang cuma dihargai rendah atau informasional: CSRF profil, follow, dan aksi sosial ringan tidak masuk kartu ini. Bypass perlindungan tanpa aksi sensitif konkret lebih lemah, seperti catatan TikTok Webcast yang ringkasan publiknya tidak merinci aksi korban. Aksi terberat yang masih meminta verifikasi tambahan menurunkan harga, seperti Stripe Dashboard, walau middleware yang mati total tetap dibayar.

Daftar cek varian:

1. Petakan aksi sensitif dulu, consent, email, nomor, metode pembayaran, integrasi, API key, console admin, dan pengaturan keamanan, baru uji tokennya.
2. Bandingkan perlindungan antar method, terutama POST yang mewajibkan token melawan GET yang menjalankan mutation.
3. Uji token kosong, token akun lain, token lama yang dipakai ulang, dan token yang ditempel endpoint perantara.
4. Uji header Origin dan Referer yang kosong, bukan hanya yang salah.
5. Uji sibling subdomain dan parent domain yang bisa menulis HTML melawan cookie SameSite Lax.
6. Uji path traversal dan varian path yang melewati middleware CSRF menuju console admin.
7. Buktikan perubahan state di akun dummy korban dan simpan kontras sebelum dan sesudahnya.

## Kartu 2. Login CSRF dan account linking, murni kecil dan berantai naik

Bukti: 5 report, 5 program. Snapchat, Discourse, HackerOne, Nextcloud, Phabricator. Nominal jelas yang terbaca 300 sampai 7.500 dolar AS. Login CSRF murni hanya 300 sampai 500 dolar AS, account linking 512 dolar AS, dan 7.500 dolar AS adalah rantai token, bukan harga murni.

Report yang dibaca:

1. Snapchat login CSRF berantai token SSO, 7.500 dolar AS. Login CSRF membuat korban masuk sebagai penyerang, lalu flaw SSO lain mencuri token. https://hackerone.com/reports/265943
2. Discourse account linking Yahoo, 512 dolar AS. Menghubungkan akun Yahoo tanpa perlindungan CSRF membuka jalan account takeover lewat login eksternal. https://hackerone.com/reports/423022
3. HackerOne login CSRF, 500 dolar AS. Korban dibuat login ke akun penyerang tanpa niat, tanpa rantai lanjutan. https://hackerone.com/reports/834366
4. Nextcloud OIDC login CSRF, 500 dolar AS. Perlindungan login CSRF pada alur OIDC rusak. https://hackerone.com/reports/1878381
5. Phabricator login ke akun lain, 300 dolar AS. User dibuat login ke akun lain tanpa niat. https://hackerone.com/reports/774

Root cause: alur login, OIDC, dan account linking tidak punya token CSRF atau perlindungannya rusak, sehingga sesi korban berubah menjadi sesi pilihan penyerang atau akun eksternal penyerang terhubung ke akun korban.

Posisi penyerang: pembuat link atau form yang memaksa korban menyelesaikan login yang tidak diniatkan. Korban tidak perlu sedang login sebagai dirinya pada login CSRF murni, tetapi account linking menyerang korban yang sedang login.

Batas keamanan yang ditembus: dari sesi pilihan penyerang ke data yang korban masukkan ke akun yang salah, dan pada account linking dari akun eksternal penyerang ke login penuh akun korban.

Bentuk bukti yang dibayar: sesi korban terbukti berganti, akun eksternal penyerang terbukti terhubung dan bisa dipakai login, atau rantai lanjutannya mencuri token seperti Snapchat. Tanpa rantai ke token, data, atau linking yang bisa dipakai login, ekspektasi harus Low kecil.

Batas versi yang cuma dihargai rendah atau informasional: login CSRF murni konsisten 300 sampai 500 dolar AS lintas tahun dan program, label Medium pada Nextcloud tidak mengangkat harganya. Logout CSRF hampir tidak pernah bernilai sendiri. Kebijakan Bumble mengecualikan login CSRF lewat link email, dan Acronis menyatakan login dan logout CSRF tanpa autentikasi out of scope.

Daftar cek varian:

1. Uji login, OIDC callback, SAML, dan account linking sebagai permukaan CSRF tersendiri, bukan hanya form profil.
2. Buktikan sesi sesudah serangan adalah sesi penyerang, lalu cari data yang korban masukkan sesudahnya.
3. Uji linking akun eksternal penyerang ke akun dummy korban sampai login eksternal itu benar benar masuk.
4. Cari rantai token SSO, riwayat, atau pengaturan yang terbuka dari sesi baru.
5. Baca pengecualian kebijakan soal login CSRF dan link email sebelum menghabiskan waktu di rantai sesi.
6. Pisahkan klaim harga murni dari harga rantai dalam penilaian internal.

## Kartu 3. Clickjacking aksi bernilai dan bypass frame protection

Bukti: 5 report, 4 program. Google, X, TikTok, pixiv. Nominal jelas yang terbaca 200 sampai 7.500 dolar AS.

Report yang dibaca:

1. Google MyAccount, 7.500 dolar AS. Parameter origin direfleksikan ke CSP, karakter ilegal membuat CSP hilang tanpa fallback X-Frame-Options, lalu manager penyerang diangkat menjadi owner. https://apapedulimu.click/clickjacking-on-google-my
2. Google API Explorer, 1.337 dolar AS. Frame transparan membuat korban mengklik execute dengan sesi Google korban. http://threatpost.com/google-patches-clickjacking-bug/112568
3. X Periscope deactivate account, 1.120 dolar AS. X-Frame-Options ALLOW-FROM tidak didukung browser modern dan tidak ada CSP frame ancestors, korban ditipu sampai akun terdeactivate. https://hackerone.com/reports/591432
4. TikTok hapus developer app, 500 dolar AS. Aksi hapus developer app bisa ditipu lewat frame. https://hackerone.com/reports/1416612
5. pixiv sketch, 200 dolar AS. Endpoint sketch dapat diframe dan report mengklaim delete account serta aksi lain bisa ditipu lewat frame. https://hackerone.com/reports/2119892

Root cause: frame protection hilang, rusak oleh refleksi parameter ke CSP, memakai header usang yang tidak ditegakkan browser modern, atau tidak ada CSP frame ancestors pada halaman aksi sensitif. Satu klik korban menjalankan aksi kepemilikan, execute API, deactivate, atau hapus.

Posisi penyerang: pemilik halaman umpan yang memframe halaman korban secara transparan atau tersamar. Korban sedang login dan berprivilege cukup untuk aksi itu, pada kasus Google korban adalah owner brand account.

Batas keamanan yang ditembus: dari klik korban di halaman penyerang ke aksi berprivilege di origin korban yang tidak pernah diniatkan korban.

Bentuk bukti yang dibayar: video atau rekaman browser login menunjukkan satu klik umpan mengubah state akun dummy, manager menjadi owner, execute berjalan, akun terdeactivate, atau developer app terhapus. Daftar aksi yang bisa ditipu wajib dibuktikan satu per satu, klaim delete account adalah yang mengangkat nilai pixiv.

Batas versi yang cuma dihargai rendah atau informasional: frameable saja tidak cukup. Google Cloud Print ditolak karena butuh dua klik, Yelp informative karena aksinya bookmark dan edit ringan, Kubernetes informative severity None karena aksi admin tidak terbukti, dan Microsoft admin clickjacking diperbaiki tanpa bounty karena bar servicing program. Intigriti menolak clickjacking without proven impact, Anthropic menyatakan clickjacking tanpa sensitive action out of scope, dan Bumble mengecualikan halaman statis tanpa meaningful interaction.

Daftar cek varian:

1. Petakan aksi satu klik bernilai dulu, kepemilikan, execute, deactivate, hapus, transfer, dan persetujuan, baru uji framenya.
2. Uji CSP frame ancestors dan X-Frame-Options di browser modern, termasuk nilai usang ALLOW-FROM.
3. Uji parameter origin dan refleksi header yang bisa merusak CSP sampai hilang.
4. Hitung jumlah klik secara jujur, klik konfirmasi kedua sering membunuh nilai report.
5. Buktikan perubahan state akun dummy dari satu klik umpan, bukan hanya halaman terframe.
6. Cek disclosed program yang sama, kelas ini padat duplikat karena permukaan frame mudah ditemukan scanner.

## Kartu 4. Open redirect berantai OAuth dan token

Bukti: 9 report, 9 program. Meta, Google, GitLab, pixiv, X, LY Corporation, PlayStation, GSA, Phabricator. Nominal jelas yang terbaca 450 sampai 44.250 dolar AS.

Report yang dibaca:

1. Meta Quest OAuth, 44.250 dolar AS termasuk bonus. Migrasi login membuat access token first party terbawa melewati rantai redirect sampai tujuan penyerang. https://vulns.co/research/reports/meta-quest-oauth-redirect-confidentiality-2022/
2. Google Cloud Workstations, 3.133,70 dolar AS. State yang dimanipulasi redirect ke domain penyerang sambil membocorkan workstation_jwt. https://stazot.com/auth-bypass-in-google-cloud-workstations/
3. GitLab RelayState SAML, 2.450 dolar AS. Redirect eksternal tersimpan di cookie dan dipakai lagi saat sign in, lalu access token Bitbucket korban terkirim ke domain penyerang. https://hackerone.com/reports/1923672
4. pixiv OAuth redirect_uri, 2.000 dolar AS. Validasi hanya memeriksa prefix path, traversal membawa authorization code ke halaman produk penyerang di host tepercaya yang sama. https://hackerone.com/reports/1861974
5. X authenticity_token, 1.400 dolar AS. Open redirect membocorkan authenticity_token dan berujung full account takeover. https://hackerone.com/reports/49759
6. LY Corporation page.line.me OAuth, 1.000 dolar AS. Authorization response terkirim ke endpoint penyerang dan code ditukar menjadi access token. https://hackerone.com/reports/3423013
7. PlayStation Referer, 1.000 dolar AS. Rantai redirect antar subdomain memindahkan access token dari fragment ke posisi yang terbawa header Referer. https://hackerone.com/reports/835437
8. GSA redirect_uri, 750 dolar AS. Parameter redirect_uri dipakai mencuri OAuth token user. https://hackerone.com/reports/665651
9. Phabricator OAuth, 450 dolar AS. Access token korban dicuri lewat redirect. https://hackerone.com/reports/3596

Root cause: validasi redirect_uri, RelayState, dan state tidak cukup ketat, hanya memeriksa prefix, menerima traversal, menyimpan redirect eksternal untuk sign in berikutnya, atau membiarkan token berpindah dari fragment ke query dan Referer. Authorization code, access token, JWT, authenticity token, atau token pihak ketiga sampai ke tujuan penyerang dan bisa dipakai.

Posisi penyerang: pembuat link alur login atau OAuth, kadang pemilik halaman produk di host tepercaya yang sama. Korban login dan masuk alur penyerang, pada Meta Quest dua klik menurut Meta.

Batas keamanan yang ditembus: dari origin tepercaya dan alur OAuth ke kredensial korban di tangan penyerang, setara account takeover bila token first party yang bocor.

Bentuk bukti yang dibayar: code atau token dummy korban terbukti diterima endpoint penyerang dan ditukar atau dipakai masuk akun dummy. Code yang mendarat di halaman penyerang di host tepercaya tetap code yang bocor walau tidak pernah keluar domain, seperti pixiv. Redirect ke situs jahat saja tidak masuk kartu ini.

Batas versi yang cuma dihargai rendah atau informasional: konteks OAuth tanpa bukti code atau token bocor tetap dihargai sebagai redirect polos, seperti Shopify OAuth 500 dolar AS di Kartu 5. Lichess OAuth open redirect berakhir duplicate dengan judul phishing, jadi novelty dan bukti token sama pentingnya. Harga kelas dampak yang sama tetap tergantung program, GSA membayar 750 dolar AS untuk pencurian token yang di program produk bisa ribuan.

Daftar cek varian:

1. Uji redirect_uri dengan traversal, prefix yang mirip, subdomain, dan halaman penyerang di host tepercaya yang sama.
2. Lacak posisi token di fragment, query, cookie, dan header Referer sepanjang rantai redirect.
3. Uji RelayState dan state yang tersimpan lalu dipakai ulang pada sign in berikutnya.
4. Rantai redirect antar subdomain tepercaya, dua redirect terbatas bisa menjadi kebocoran token.
5. Periksa analytics dan referrer pada halaman tujuan yang bisa membaca code dari query.
6. Tukarkan code dummy menjadi akses dan simpan bukti token diterima endpoint penyerang.

## Kartu 5. Open redirect trust origin polos

Bukti: 6 report, 6 program. Upserve, GitLab, Slack, Shopify, Rockstar Games, Clario. Nominal jelas yang terbaca 50 sampai 1.200 dolar AS. Catatan modern, pola ini sering out of scope di program sekarang, jadi hanya layak dikejar bila kebijakan program masih menerima redirect polos atau origin sangat dipercaya.

Report yang dibaca:

1. Upserve inventory, 1.200 dolar AS. URL inventory menerima URL eksternal pada path dan redirect ke sana, tanpa token yang terbaca bocor. https://hackerone.com/reports/469803
2. GitLab Web IDE live preview, 1.000 dolar AS. Instant open redirect dari origin GitLab yang sangat dipercaya developer. https://hackerone.com/reports/437142
3. Slack links, 1.000 dolar AS. Mekanisme link redirect yang sebelumnya diperbaiki ternyata rentan lagi. https://hackerone.com/reports/104087
4. Shopify OAuth open redirection, 500 dolar AS. Konteks OAuth tetapi kebocoran token tidak terbaca. https://hackerone.com/reports/55525
5. Rockstar Games, 250 dolar AS. Open redirect klasik dari origin Rockstar Games. https://hackerone.com/reports/380760
6. Clario store redirectto, 50 dolar AS. Parameter redirectto pada cookie script store mengarah ke situs eksternal. https://hackerone.com/reports/734418

Root cause: parameter redirect, return, atau redirectto menerima URL eksternal tanpa allowlist, sehingga link dari origin tepercaya mendarat di situs penyerang. Nilai datang dari kepercayaan phishing, konteks developer, atau regresi perbaikan, bukan dari token.

Posisi penyerang: pembuat link dari origin korban. Korban cukup mengklik link yang terlihat berasal dari origin tepercaya.

Batas keamanan yang ditembus: kepercayaan origin awal, tanpa sesi, token, atau aksi yang berpindah pada versi polosnya.

Bentuk bukti yang dibayar: redirect dari origin tepercaya ke tujuan penyerang terbukti, dengan konteks yang mengangkat nilai seperti origin developer GitLab atau bypass perbaikan Slack. Redirect polos bisa dibayar empat digit, tetapi itu pengecualian program, bukan standar modern.

Batas versi yang cuma dihargai rendah atau informasional: Snapchat menyatakan open redirect berdampak rendah non qualifying kecuali dirantai mencuri OAuth token, SSRF, atau dampak lain. Grab menyatakan open redirect out of scope kecuali mencuri sensitive information, memicu unauthorized action, atau dirantai membypass restriction. Tanpa token, aksi, dan konteks sensitif, harga jatuh ke 50 dolar AS seperti Clario.

Daftar cek varian:

1. Baca kebijakan redirect program sebelum menghabiskan waktu, pola polos sering ditutup di muka.
2. Uji parameter redirect, return, next, dan redirectto pada login, inventory, preview, dan link wrapper.
3. Nilai kepercayaan origin, origin developer dan kredensial lebih bernilai daripada store biasa.
4. Sesudah perbaikan redirect, uji regresi dan bypass allowlistnya.
5. Cari rantai naik kelas ke token, sensitive information, atau unauthorized action sebelum submit.
6. Bila hanya phishing trust yang terbukti, ekspektasi harus kecil dan siap ditolak program modern.

## Pola cadangan

Pola CSRF aksi ringan lewat deeplink mobile, lemah sebagai kartu sendiri. Bukti 2 report program X, Periscope iOS deeplink follow 2.940 dolar AS https://hackerone.com/reports/805073 dan Periscope Android deeplink follow 1.540 dolar AS https://hackerone.com/reports/583987. Aksinya ringan, harga datang dari pemicu senyap dan besarnya program, dan aksi yang sama beda harga antar platform. Bukti delivery wajib spesifik, tetapi jumlah report belum cukup buat kartu kuat.

Pola clickjacking varian baca data, lemah sebagai kartu sendiri. Bukti 1 report Google Docs SVG clickjacking 3.133,70 dolar AS https://www.theregister.com/2025/12/05/css_svg_clickjacking/ Filter SVG dan CSS membaca teks dokumen dari iframe cross origin. Ini kebocoran isi dokumen, bukan menipu klik aksi bernilai klasik, jadi tidak dicampur ke Kartu 3.

Pola clickjacking generik halaman integrasi dan settings, lemah. Bukti X Periscope.tv clickjacking Chrome 560 dolar AS https://hackerone.com/reports/198622 dan HackerOne Integrations design clickjacking 500 dolar AS https://hackerone.com/reports/172289. Aksi bernilai spesifik tidak dirinci ulang di riset ini. Program besar pernah membayar clickjacking generik, tetapi pola itu melemah di kebijakan modern yang mensyaratkan proven impact dan sensitive action.

Pola root cause bypass, bukan kartu sendiri. Bypass lewat method GET, path traversal ke console, token tidak terikat sesi, Origin kosong diterima, sibling domain menembus SameSite Lax, dan header frame usang memperkuat Kartu 1 dan Kartu 3, tetapi harga tetap ditentukan aksi akhir.

## Batas negatif yang mengikat semua kartu

Tiga belas pembanding negatif diringkas di file riset negatif, terdiri 7 kasus individual dan 6 kebijakan program. Batas berulangnya frameable tanpa aksi bernilai atau interaksi tidak realistis ditolak, dua klik membunuh clickjacking, aksi admin saja tidak menjamin bayar bila bar servicing program tidak terpenuhi, judul besar tidak menyelamatkan duplicate dan informative, login dan logout CSRF tanpa rantai ditolak atau dihargai kecil, dan open redirect polos tanpa token dan tanpa aksi lanjutan ditolak di program modern. Kartu kuat di file ini semuanya melewati batas itu dengan aksi sensitif terbukti, token sampai ke penyerang, satu klik bernilai, atau konteks origin yang masih diterima programnya.

## Ringkasan hitungan kelas

42 report berbayar unik, 24 program, CSRF 19, clickjacking 8, open redirect 15. Rentang nominal inti 50 sampai 44.250 dolar AS. CSRF tertinggi 25.000 dolar AS, clickjacking tertinggi 7.500 dolar AS, dan nominal tertinggi kelas ini adalah redirect yang membawa access token keluar. Pembanding negatif 13 kasus, 7 kasus individual dan 6 kebijakan program. Kartu kuat 5, tiap kartu minimal 5 report, minimal 3 program, minimal 3 report independen, dan minimal 1 berbayar nominal jelas. Pola cadangan 4, semuanya ditandai lemah atau bukan kartu sendiri.
