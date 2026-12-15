# Riset CSRF Clickjacking Open Redirect Berbayar 15 Des 2026

## Angka dulu

42 report unik terbukti berbayar. CSRF 19 report, clickjacking 8 report, open redirect 15 report. Total 24 program. Platform HackerOne mendominasi, sisanya program langsung Meta, Microsoft, PayPal, dan Google VRP.

Subpola di dalam angka itu: CSRF aksi sensitif 12 report, login CSRF dan account linking 5 report, CSRF aksi ringan lewat deeplink 2 report, clickjacking aksi bernilai 5 report, clickjacking varian baca data 1 report, clickjacking lain 2 report, open redirect berantai token 9 report, open redirect trust origin polos 6 report.

Rentang nominal inti 50 sampai 44.250 dolar AS. Nominal tertinggi bukan redirect polos dan bukan clickjacking frameable, melainkan redirect yang membawa access token keluar. Nominal CSRF tertinggi 25.000 dolar AS. Nominal clickjacking tertinggi 7.500 dolar AS.

Konteks agregat dari bugbounty.wiki, sampelnya beda beda dan tidak dicampur ke hitungan inti. Tabel platform HackerOne dan Bugcrowd mencatat CSRF 87 report berbayar median 500 dolar AS tertinggi 10.000 dolar AS, open redirect 78 report berbayar median 300 dolar AS tertinggi 3.000 dolar AS, UI spoofing 12 report berbayar median 240 dolar AS tertinggi 3.000 dolar AS. Halaman lesson CSRF yang ikut memasukkan writeup mencatat 151 berbayar median 500 dolar AS tertinggi 30.000 dolar AS. Angka inti di file ini sengaja condong ke report kuat yang mekanismenya terbaca, jadi bukan sampel acak.

Batas kelas. Report dihitung satu kali walau menyentuh dua subkelas. GitLab RelayState weakness resminya CSRF tetapi mekanisme utamanya redirect yang membocorkan token, jadi dihitung open redirect berantai token. Snapchat dihitung login CSRF karena langkah pembukanya login CSRF, walau harga akhirnya datang dari rantai token. Meta Facebook Payments login CSRF plus self XSS 62.500 dolar AS sudah dihitung di file XSS, tidak dihitung ulang di sini.

## Daftar inti CSRF

### 1. Meta Facebook CSRF dialog endpoint pilihan penyerang, 25.000 dolar AS

Subkelas CSRF aksi sensitif. Program langsung Meta. Dilaporkan 26 Jan 2019, diperbaiki 31 Jan 2019, bounty 12 Feb 2019. Status dibayar dan diperbaiki.
URL asli https://securityaffairs.com/81219/hacking/facebook-csrf-flaw.html

Endpoint dialog Facebook menerima endpoint pilihan penyerang, membuat POST, dan menambahkan token `fb_dtsg` sendiri. Penyerang tidak perlu mencuri token karena Facebook yang menempelkannya. Dampak yang dilaporkan meliputi post ke timeline, hapus foto profil, tambah email atau nomor, authorize aplikasi jahat, ambil access token, sampai account takeover satu klik. Korban cukup login dan membuka halaman penyerang.

Pola: CSRF yang tokennya ditempel server sendiri setara tidak ada token, dan harga naik karena aksi akhirnya account takeover.

### 2. Microsoft Live OAuth CSRF melewati persetujuan, 24.000 dolar AS

Subkelas CSRF aksi sensitif. Program langsung Microsoft. Dilaporkan 25 Agu 2015, ditambal sekitar 15 Sep 2015. Status dibayar dan diperbaiki. SecurityWeek menyebut 24.000 dolar AS, The Register menyebut 25.000 dolar AS, file ini memakai 24.000 dolar AS dari SecurityWeek.
URL asli https://www.securityweek.com/microsoft-pays-24000-authentication-flaw-livecom/

CSRF pada API login melewati langkah persetujuan OAuth. Aplikasi penyerang mendapat akses ke akun korban tanpa korban mengklik tombol persetujuan. Batas yang ditembus bukan sekadar perubahan profil, melainkan consent yang menjadi gerbang pemberian akses aplikasi.

Pola: CSRF pada consent OAuth dibayar seperti pemberian akses paksa, bukan seperti CSRF form biasa.

### 3. Microsoft authentication CSRF membocorkan login token, 13.000 dolar AS

Subkelas CSRF aksi sensitif. Program langsung Microsoft. Dilaporkan 24 Jan 2016, ditambal dua hari kemudian menurut liputan. Status dibayar dan diperbaiki.
URL asli https://www.securityweek.com/researcher-gets-13000-microsoft-authentication-flaw/?noamp=mobile

URL autentikasi rentan CSRF. Korban yang sedang login dan membuka URL khusus mengirim login token ke server penyerang. Silang open redirect dan kebocoran token, tetapi langkah pemicunya request autentikasi yang tidak diniatkan korban.

Pola: CSRF yang hasil akhirnya token keluar dibayar jauh di atas CSRF yang hanya mengubah state ringan.

### 4. PayPal token CSRF dapat dipakai ulang, 10.000 dolar AS

Subkelas CSRF aksi sensitif. Program langsung PayPal. Liputan 4 Des 2014. Status dibayar.
URL asli https://www.securityweek.com/researcher-earns-10000-reporting-paypal-account-hijacking-bug/

Token autentikasi CSRF dapat dipakai ulang untuk email atau username tertentu. Dengan token itu penyerang bisa mendorong aksi sensitif atas nama korban, termasuk tambah email, tambah privileged user bisnis, ubah security question, ubah metode pembayaran, dan reset password yang berujung account takeover.

Pola: token yang tidak terikat kuat ke session dan aksi membuat satu kebocoran kecil membuka banyak aksi sensitif.

### 5. GitHub Enterprise management console CSRF bypass, 10.000 dolar AS

Subkelas CSRF aksi sensitif. HackerOne report 1497169. Status Resolved, High, disclosed 13 Apr 2022, CVE-2022-23732.
URL asli https://hackerone.com/reports/1497169

Path traversal membuat request melewati perlindungan CSRF management console GitHub Enterprise. Korban harus sedang login sebagai admin console. Potensi dampaknya privilege escalation di instance perusahaan. Posisi korban admin dan permukaan management console membuat harga tinggi walau butuh interaksi korban.

Pola: bypass perlindungan CSRF pada console admin dibayar seperti akses admin paksa.

### 6. Snapchat login CSRF berantai pencurian token SSO, 7.500 dolar AS

Subkelas login CSRF berantai. HackerOne report 265943. Status dibayar menurut report disclosed.
URL asli https://hackerone.com/reports/265943

Rantai memakai login CSRF untuk membuat korban masuk sebagai penyerang, lalu flaw SSO lain untuk mencuri token. Snapchat menyebut sebagian bug adalah duplikat, tetapi panel memberi 7.500 dolar AS karena kreativitas rantai dan kejelasan report. Ini bukan bukti login CSRF murni bernilai 7.500 dolar AS. Nilai datang dari token yang akhirnya bisa dicuri.

Pola: login CSRF adalah pengubah session, harganya melonjak hanya bila session baru itu membuka pencurian token atau data.

### 7. Argo CD CSRF dari parent domain yang sama, 4.660 dolar AS

Subkelas CSRF aksi sensitif. Internet Bug Bounty di HackerOne report 2326194. Status Valid, High, disclosed 29 Jan 2024, CVE-2024-22424.
URL asli https://hackerone.com/reports/2326194

Penyerang yang bisa menulis HTML pada parent domain yang sama dapat memanggil API Argo CD sebagai admin yang sedang login, walau cookie memakai SameSite Lax. SameSite Lax tidak menolong karena request masih same site. Dampak lanjutannya kompromi cluster Kubernetes yang dikelola Argo CD.

Pola: sibling subdomain dan parent domain adalah jalur bypass SameSite yang nyata, dan dampak cluster membuat CSRF naik kelas.

### 8. PayPal Xoom XSSI dan CSRF, 3.500 dolar AS

Subkelas CSRF aksi sensitif. HackerOne report 450796. Status Valid, Medium, disclosed 7 Feb 2019.
URL asli https://hackerone.com/reports/450796

Judul report menyebut pencurian alamat email dan posting ke Twitter atas nama korban lewat refer.xoom.com. Mekanisme rinci tidak dibuka ulang di riset ini, jadi klaim dibatasi pada judul dan status report. Tetap masuk inti karena ada dua dampak konkret, baca data email dan aksi posting atas nama korban.

Pola: CSRF yang digabung kebocoran data identitas dibayar lebih tinggi daripada CSRF aksi sosial saja.

### 9. GitLab GraphQL mutation lewat GET, 3.370 dolar AS

Subkelas CSRF aksi sensitif. HackerOne report 1122408. Status Resolved, High, disclosed 2 Agu 2021. Timeline yang terbaca menunjukkan pembayaran awal 500 dolar AS, daftar disclosed menunjukkan total 3.370 dolar AS.
URL asli https://hackerone.com/reports/1122408

POST GraphQL mewajibkan header `X-CSRF-Token`, GET tidak. Mutation yang mengubah state tetap jalan lewat GET, sehingga request cross site sederhana bisa menjalankannya dengan session korban. Bukti dampak membuat public snippet di akun korban.

Pola: perbedaan perlindungan antar method adalah bypass CSRF klasik yang masih dibayar bila mutation sensitif ikut terbuka.

### 10. Periscope iOS deeplink CSRF follow, 2.940 dolar AS

Subkelas CSRF aksi ringan. Program X di HackerOne report 805073. Status Resolved, disclosed 31 Mar 2020.
URL asli https://hackerone.com/reports/805073

Deeplink iOS memaksa aksi follow tanpa niat korban. Aksinya ringan, tetapi delivery lewat deeplink mobile membuat korban tidak melihat konteks aksi. Program besar membayar mahal untuk aksi sosial ringan bila pemicunya senyap.

Pola: harga CSRF aksi ringan ditentukan senyapnya pemicu dan besarnya program, bukan hanya berat aksinya.

### 11. HackerOne Slack integration setup tanpa CSRF, 2.500 dolar AS

Subkelas CSRF aksi sensitif. HackerOne report 170552. Status Valid, High, disclosed 7 Jul 2021.
URL asli https://hackerone.com/reports/170552

Setup integrasi Slack tidak punya perlindungan CSRF. Korban yang sedang login bisa dipaksa menyelesaikan setup integrasi pilihan penyerang. Integrasi adalah jalur kepercayaan baru ke workspace, jadi dampaknya lebih berat daripada perubahan profil.

Pola: CSRF pada setup integrasi dibayar karena penyerang menanam jalur akses, bukan sekadar mengubah tampilan.

### 12. Stripe Dashboard validasi token CSRF mati, 2.500 dolar AS

Subkelas CSRF aksi sensitif. HackerOne report 1493437. Status Valid, Medium, disclosed 31 May 2022.
URL asli https://hackerone.com/reports/1493437

Perubahan kode yang terdeploy mematikan validasi token CSRF di Stripe Dashboard. Situs jahat bisa mengirim perubahan dashboard memakai browser korban yang sedang login. Aksi paling sensitif masih meminta verifikasi tambahan dan Stripe menyatakan tidak ada bukti dampak ke user, tetapi report tetap dibayar 2.500 dolar AS. Ada report kembar 1483327 untuk akar yang sama tanpa nominal tampil, tidak dihitung terpisah.

Pola: middleware CSRF yang mati total di dashboard keuangan dibayar walau aksi terberat masih berlapis verifikasi.

### 13. TikTok Webcast bypass CSRF Origin kosong, 2.500 dolar AS

Subkelas CSRF aksi sensitif. HackerOne report 1543234. Status Valid, Medium, disclosed 12 Jul 2023.
URL asli https://hackerone.com/reports/1543234

API webcast mengandalkan header Origin untuk perlindungan CSRF, tetapi menerima request saat header itu tidak ada. Request cross site yang menghilangkan Origin lolos pemeriksaan. Ringkasan publik tidak merinci aksi korban yang didemonstrasikan, jadi kekuatan report ini ada pada bypass perlindungannya, bukan pada dampak akhir yang terbaca.

Pola: pemeriksaan Origin yang lolos saat header kosong adalah bypass yang dibayar, tetapi report berikutnya sebaiknya tetap menunjukkan aksi sensitif konkret.

### 14. Shopify authenticity token tidak diverifikasi ubah nama bisnis, 1.900 dolar AS

Subkelas CSRF aksi sensitif. HackerOne report 994504. Status Valid, Medium, disclosed 23 Oct 2020.
URL asli https://hackerone.com/reports/994504

Authenticity token tidak diverifikasi pada aksi ubah nama bisnis. Request cross site bisa mengubah nama bisnis korban. Dampaknya reputasi dan kepercayaan toko, cukup konkret untuk dibayar di atas CSRF profil biasa.

Pola: token yang ada tetapi tidak diverifikasi sama nilainya dengan token yang tidak ada.

### 15. Periscope Android deeplink CSRF follow, 1.540 dolar AS

Subkelas CSRF aksi ringan. Program X di HackerOne report 583987. Status Valid, Low, disclosed 21 Feb 2020.
URL asli https://hackerone.com/reports/583987

Pasangan Android dari report iOS nomor 10. Deeplink memaksa follow tanpa niat korban. Nominal lebih kecil dari versi iOS, menunjukkan platform dan jangkauan pemicu ikut menentukan harga aksi yang sama.

Pola: aksi ringan yang sama bisa beda harga antar platform, jadi bukti delivery wajib spesifik.

### 16. Discourse menghubungkan akun Yahoo tanpa CSRF, 512 dolar AS

Subkelas login CSRF dan account linking. HackerOne report 423022. Status Resolved, High, disclosed 6 Dec 2018.
URL asli https://hackerone.com/reports/423022

Tidak ada perlindungan CSRF saat menghubungkan akun Yahoo ke Discourse. Penyerang bisa menghubungkan akun eksternal pilihannya ke akun korban, membuka jalan account takeover lewat login eksternal itu. Severity High tetapi nominal 512 dolar AS, jauh di bawah CSRF consent Microsoft dan Facebook.

Pola: account linking tanpa CSRF adalah login CSRF yang berdampak, tetapi harga tetap tergantung program dan bukti takeover penuh.

### 17. HackerOne login CSRF, 500 dolar AS

Subkelas login CSRF. HackerOne report 834366. Status Valid, Low, disclosed 12 Jun 2020.
URL asli https://hackerone.com/reports/834366

Korban bisa dibuat login ke akun penyerang tanpa niat. Tanpa rantai lanjutan, dampak berhenti pada kebingungan session dan data yang korban masukkan ke akun yang salah. Dibayar 500 dolar AS sebagai Low.

Pola: login CSRF murni adalah temuan Low berbayar kecil.

### 18. Nextcloud OIDC login CSRF protection rusak, 500 dolar AS

Subkelas login CSRF. HackerOne report 1878381. Status Valid, Medium, disclosed 4 Apr 2023.
URL asli https://hackerone.com/reports/1878381

Perlindungan login CSRF pada alur OIDC Nextcloud rusak. Korban bisa dipaksa menyelesaikan login yang tidak diniatkan. Medium tetapi nominal tetap 500 dolar AS, sejajar login CSRF murni lain.

Pola: label Medium tidak mengangkat harga login CSRF tanpa rantai dampak.

### 19. Phabricator login user ke akun lain, 300 dolar AS

Subkelas login CSRF. HackerOne report 774. Status Valid, disclosed 22 Feb 2014.
URL asli https://hackerone.com/reports/774

User bisa dibuat login ke akun lain tanpa niat. Report lama dengan nominal 300 dolar AS. Bersama nomor 17 dan 18, rentang login CSRF murni yang terbukti di inti ini 300 sampai 500 dolar AS.

Pola: login CSRF murni konsisten kecil lintas tahun dan program.

## Daftar inti clickjacking

### 20. Google MyAccount clickjacking angkat manager jadi owner, 7.500 dolar AS

Subkelas clickjacking aksi bernilai. Google VRP. Dilaporkan Agu 2018, bounty Sep 2018, writeup 11 Nov 2018. Status dibayar.
URL asli https://apapedulimu.click/clickjacking-on-google-my

Parameter origin direfleksikan ke CSP. Karakter ilegal membuat CSP hilang dan tidak ada fallback `X-Frame-Options`, sehingga halaman bisa diframe. Korban owner brand account dapat ditipu mengklik aksi yang mengangkat manager penyerang menjadi owner. Satu klik, aksi kepemilikan, korban berprivilege.

Pola: clickjacking termahal di inti ini adalah bypass frame protection plus aksi kepemilikan satu klik.

### 21. Google Docs SVG clickjacking baca teks dokumen, 3.133,70 dolar AS

Subkelas clickjacking varian baca data. Google VRP. Liputan 5 Dec 2025. Status dibayar.
URL asli https://www.theregister.com/2025/12/05/css_svg_clickjacking/

Filter SVG dan CSS dipakai membaca atau mengekstrak teks Google Docs dari iframe cross origin. Ini UI redress yang membaca data, bukan menipu klik aksi bernilai klasik. Masuk inti sebagai varian, tidak dicampur ke pola aksi bernilai.

Pola: frame yang bisa membaca isi dokumen dibayar seperti kebocoran data, bukan seperti clickjacking biasa.

### 22. Google API Explorer clickjacking execute, 1.337 dolar AS

Subkelas clickjacking aksi bernilai. Google VRP. Dibayar 21 Apr 2014, liputan 15 May 2014. Status dibayar.
URL asli http://threatpost.com/google-patches-clickjacking-bug/112568

Frame transparan membuat korban mengklik execute pada API Explorer dengan session Google korban. Dampak yang diklaim mengambil atau menghapus email dan memanipulasi layanan Google lain. Google menyebut cakupannya sempit, tetapi tetap membayar.

Pola: tombol execute API adalah aksi bernilai karena satu klik menjalankan request berprivilege korban.

### 23. X Periscope clickjacking deactivate account, 1.120 dolar AS

Subkelas clickjacking aksi bernilai. Program X di HackerOne report 591432. Status Resolved, Medium, disclosed 10 Jul 2019.
URL asli https://hackerone.com/reports/591432

Halaman settings Periscope bisa diframe karena `X-Frame-Options` memakai ALLOW-FROM yang tidak didukung browser modern dan tidak ada CSP frame ancestors. Video PoC menunjukkan korban ditipu sampai akunnya terdeactivate tanpa sadar. Triager mengonfirmasi perilaku clickjacking valid di settings page.

Pola: header frame yang usang dan tidak ditegakkan browser modern sama dengan tidak ada perlindungan.

### 24. X Periscope.tv clickjacking Chrome, 560 dolar AS

Subkelas clickjacking lain. Program X di HackerOne report 198622. Status Valid, disclosed 6 Feb 2017.
URL asli https://hackerone.com/reports/198622

Clickjacking pada Periscope.tv di Chrome. Mekanisme aksi bernilai tidak dirinci ulang di riset ini. Masuk inti sebagai bukti program yang sama membayar clickjacking berulang, bukan sebagai contoh aksi terkuat.

Pola: program besar pernah membayar clickjacking generik, tetapi pola itu melemah di kebijakan modern.

### 25. TikTok clickjacking hapus developer app, 500 dolar AS

Subkelas clickjacking aksi bernilai. HackerOne report 1416612. Status Valid, Low, disclosed 4 May 2022.
URL asli https://hackerone.com/reports/1416612

Aksi hapus developer app bisa ditipu lewat frame. Aksi destruktif satu klik yang jelas membuat report lolos walau severity Low dan nominal 500 dolar AS.

Pola: aksi hapus yang konkret menyelamatkan clickjacking dari penolakan frameable saja.

### 26. HackerOne Integrations design clickjacking, 500 dolar AS

Subkelas clickjacking lain. HackerOne report 172289. Status Valid, Medium, disclosed 11 Apr 2019.
URL asli https://hackerone.com/reports/172289

Clickjacking pada halaman design integrasi HackerOne. Aksi bernilai spesifik tidak dirinci ulang di riset ini. Nominal 500 dolar AS sejajar clickjacking TikTok.

Pola: halaman integrasi dianggap permukaan sensitif karena menyentuh jalur kepercayaan pihak ketiga.

### 27. pixiv sketch clickjacking, 200 dolar AS

Subkelas clickjacking aksi bernilai. HackerOne report 2119892. Status dibayar, Low, bounty 12 Sep 2023, diperbaiki 10 Oct 2023.
URL asli https://hackerone.com/reports/2119892

Endpoint sketch.pixiv.net/draw dapat diframe. Report mengklaim fake login, delete account, like, delete post, dan comment bisa ditipu lewat frame. Ada undangan retest 50 dolar AS yang tidak ditambahkan ke nominal inti karena tidak terbukti dibayar.

Pola: daftar aksi yang bisa ditipu harus dibuktikan satu per satu, klaim delete account adalah yang mengangkat nilai.

## Daftar inti open redirect

### 28. Meta Quest OAuth redirect membocorkan access token, 44.250 dolar AS

Subkelas open redirect berantai token. Program langsung Meta. Dilaporkan 27 Agu 2022, dibayar 25 Sep 2022 termasuk bonus, artikel peneliti 29 Jan 2023. Status dibayar dan diperbaiki, Meta mengonfirmasi possible account takeover dengan interaksi user.
URL asli https://vulns.co/research/reports/meta-quest-oauth-redirect-confidentiality-2022/
URL konfirmasi Meta https://about.fb.com/news/2022/12/metas-bug-bounty-program-2022/

Migrasi login Meta Quest mengubah endpoint redirect OAuth yang sebelumnya menahan token. Access token first party ikut terbawa melewati rantai redirect sampai ke tujuan yang dikendalikan penyerang. Korban yang login ke Facebook cukup masuk alur penyerang, dua klik menurut Meta. Nominal termasuk bonus program, bukan harga murni redirect.

Pola: redirect yang membawa access token first party keluar adalah account takeover, dan dibayar di kelas account takeover.

### 29. Google Cloud Workstations redirect membocorkan JWT, 3.133,70 dolar AS

Subkelas open redirect berantai token. Google VRP. Dilaporkan Nov 2022, dibayar 29 Nov 2022. Status dibayar.
URL asli https://stazot.com/auth-bypass-in-google-cloud-workstations/

State yang dimanipulasi membuat server redirect ke domain penyerang sambil membocorkan `workstation_jwt`. Token itu dipakai masuk workstation korban dan berpotensi mengambil token gcloud di dalamnya.

Pola: JWT di URL redirect adalah kredensial yang berpindah tangan, bukan sekadar phishing.

### 30. GitLab RelayState redirect membocorkan token pihak ketiga, 2.450 dolar AS

Subkelas open redirect berantai token, weakness resmi CSRF. HackerOne report 1923672. Status Valid, Medium, disclosed 30 May 2023.
URL asli https://hackerone.com/reports/1923672

Validasi URL RelayState pada login SAML GitLab tidak cukup. Redirect eksternal tersimpan di cookie GitLab dan dipakai lagi saat korban sign in. Dirantai logout CSRF dan OAuth implicit flow pihak ketiga, access token Bitbucket korban terkirim ke domain penyerang. Token itu memberi akses baca luas dan sebagian tulis ke API Bitbucket.

Pola: redirect yang tersimpan dan dipakai ulang pada sign in berikutnya adalah rantai token yang kuat.

### 31. pixiv OAuth authorization code lewat redirect_uri, 2.000 dolar AS

Subkelas open redirect berantai token. HackerOne report 1861974. Status Valid, High, disclosed 22 Mar 2023.
URL asli https://hackerone.com/reports/1861974

Validasi `redirect_uri` hanya memeriksa prefix path callback yang diizinkan. Segmen traversal membawa korban ke halaman produk penyerang di host tepercaya yang sama, dengan authorization code di query string. Google Analytics di halaman produk penyerang membaca code itu dari data referrer dan query, lalu code ditukar menjadi akses akun korban.

Pola: code yang mendarat di halaman penyerang di host tepercaya tetap code yang bocor, walau tidak pernah keluar domain.

### 32. X open redirect membocorkan authenticity_token, 1.400 dolar AS

Subkelas open redirect berantai token. HackerOne report 49759. Status Valid, disclosed 3 Apr 2015.
URL asli https://hackerone.com/reports/49759

Judul report menyebut open redirect membocorkan `authenticity_token` dan berujung full account takeover. Token CSRF yang bocor membatalkan perlindungan aksi sensitif korban.

Pola: redirect yang membocorkan token CSRF mengubah temuan phishing menjadi penguasaan aksi akun.

### 33. LY Corporation page.line.me OAuth code terekspos, 1.000 dolar AS

Subkelas open redirect berantai token. HackerOne report 3423013. Status Valid, High, disclosed 2 Jun 2026.
URL asli https://hackerone.com/reports/3423013

Open redirect di dalam alur OAuth mengirim authorization response ke endpoint penyerang. Code yang diterima penyerang dapat ditukar menjadi access token atas nama korban.

Pola: authorization response yang sampai ke endpoint penyerang adalah bukti yang membedakan redirect berbayar besar dari redirect polos.

### 34. PlayStation access token diselundupkan lewat Referer, 1.000 dolar AS

Subkelas open redirect berantai token. HackerOne report 835437. Status Valid, High, disclosed 12 Jan 2021.
URL asli https://hackerone.com/reports/835437

Redirect di my.playstation.com dirantai ke open redirect di docs.playstation.com lalu ke situs penyerang. Manipulasi parameter membuat access token berpindah dari fragment ke posisi yang terbawa header Referer, sehingga token sampai ke penyerang. Dua redirect yang masing masing terlihat terbatas menjadi kebocoran token saat dirantai.

Pola: rantai redirect antar subdomain tepercaya adalah jalur token keluar yang sering lolos review per endpoint.

### 35. GSA mencuri OAuth token lewat redirect_uri, 750 dolar AS

Subkelas open redirect berantai token. HackerOne report 665651. Status Valid, High, disclosed 1 Oct 2019.
URL asli https://hackerone.com/reports/665651

Parameter `redirect_uri` dipakai mencuri OAuth token user. Severity High, nominal 750 dolar AS, lebih kecil dari pixiv dan LY walau kelas dampaknya sama. Harga token redirect tetap tergantung program.

Pola: kelas dampak sama tidak menjamin nominal sama, program pemerintah membayar lebih kecil dari program produk.

### 36. Phabricator OAuth access_token dicuri lewat redirect, 450 dolar AS

Subkelas open redirect berantai token. HackerOne report 3596. Status Valid, disclosed 11 Apr 2014, weakness Open Redirect.
URL asli https://hackerone.com/reports/3596

Alur OAuth Phabricator memungkinkan access_token korban dicuri lewat redirect. Report lama, nominal 450 dolar AS, batas bawah pola token di inti ini.

Pola: pola token sudah dibayar sejak 2014, yang berubah hanya nominal dan ketatnya validasi.

### 37. Upserve inventory open redirect, 1.200 dolar AS

Subkelas open redirect trust origin polos. HackerOne report 469803. Status Resolved, Medium, disclosed 7 Jun 2019.
URL asli https://hackerone.com/reports/469803

URL inventory menerima URL eksternal pada path dan redirect ke sana. Tidak ada token yang terbaca bocor di riset ini. Nominal 1.200 dolar AS adalah yang tertinggi di kelompok polos inti ini, menunjukkan sebagian program masih membayar trust phishing cukup mahal.

Pola: redirect polos bisa dibayar empat digit, tetapi itu pengecualian program, bukan standar modern.

### 38. GitLab Web IDE live preview instant open redirect, 1.000 dolar AS

Subkelas open redirect trust origin polos. HackerOne report 437142. Status Valid, Low, disclosed 4 Nov 2020.
URL asli https://hackerone.com/reports/437142

Live preview Web IDE memberi instant open redirect dari origin GitLab. Low tetapi dibayar 1.000 dolar AS. Konteks developer dan origin yang sangat dipercaya mengangkat nilai phishing.

Pola: origin developer yang dipercaya untuk kode dan kredensial membuat redirect polos lebih bernilai.

### 39. Slack fixed open redirect links rentan lagi, 1.000 dolar AS

Subkelas open redirect trust origin polos. HackerOne report 104087. Status Valid, disclosed 22 May 2016.
URL asli https://hackerone.com/reports/104087

Mekanisme link redirect Slack yang sebelumnya diperbaiki ternyata rentan lagi. Report bypass perbaikan dibayar 1.000 dolar AS. Nilai datang dari regresi pada kontrol yang sudah pernah ditambal.

Pola: bypass perbaikan redirect dibayar lebih tinggi daripada redirect polos pertama.

### 40. Shopify OAuth open redirection, 500 dolar AS

Subkelas open redirect trust origin polos. HackerOne report 55525. Status Valid, disclosed 3 Jul 2015.
URL asli https://hackerone.com/reports/55525

Judul menyentuh OAuth, tetapi kebocoran token tidak terbaca di riset ini, jadi tidak dimasukkan pola token. Dibayar 500 dolar AS sebagai redirect pada konteks OAuth.

Pola: konteks OAuth tanpa bukti code atau token bocor tetap dihargai sebagai redirect polos.

### 41. Rockstar Games open redirect, 250 dolar AS

Subkelas open redirect trust origin polos. HackerOne report 380760. Status Valid, Low, disclosed 3 Apr 2019.
URL asli https://hackerone.com/reports/380760

Open redirect klasik dari origin Rockstar Games. Dibayar 250 dolar AS sebagai Low. Contoh harga standar redirect polos era program masih menerima phishing trust.

Pola: 250 dolar AS adalah harga tengah redirect polos yang diterima.

### 42. Clario store cookie redirectto open redirect, 50 dolar AS

Subkelas open redirect trust origin polos. HackerOne report 734418. Status disclosed 14 Jun 2020, bounty terbukti 50 dolar AS.
URL asli https://hackerone.com/reports/734418

Parameter `redirectto` pada cookie script store mengarah ke situs eksternal. Nominal 50 dolar AS adalah batas bawah inti ini dan menunjukkan redirect polos nyaris tidak bernilai tanpa konteks tambahan.

Pola: redirect polos tanpa token, tanpa aksi, dan tanpa konteks sensitif berharga token kecil.

## Penilaian menyatu atau pisah

Menyatu di akar, pisah di bukti yang dibayar.

Akarnya satu. Browser membawa session, origin tepercaya, atau token ke konteks yang dikendalikan penyerang. Pada CSRF korban melakukan aksi tanpa niat karena request membawa cookie korban. Pada clickjacking korban mengklik tanpa niat karena frame menyembunyikan aksi sebenarnya. Pada open redirect korban memercayai origin awal lalu mendarat di origin penyerang, dan token ikut berpindah bila ada di URL.

Harganya pisah mengikuti bukti dampak akhir. CSRF aksi sensitif di inti ini 1.900 sampai 25.000 dolar AS. Open redirect berantai token 450 sampai 44.250 dolar AS. Clickjacking aksi bernilai 200 sampai 7.500 dolar AS. Login CSRF murni 300 sampai 500 dolar AS. Open redirect polos 50 sampai 1.200 dolar AS. Urutan itu menunjukkan triager tidak membayar nama kelas, melainkan membayar state change sensitif, token yang benar benar sampai ke penyerang, dan aksi satu klik bernilai.

Kesimpulan buat kartu pola: satu kartu induk client trust masuk akal untuk akar masalah, tetapi subkartu wajib pisah per bukti dampak. Menggabungkan harga login CSRF murni dengan CSRF consent OAuth, atau redirect polos dengan redirect token, akan menggelembungkan ekspektasi dan melemahkan gerbang submit.

## Pola kandidat kartu

### Pola 1 CSRF aksi sensitif dan account linking berprivilege

12 report inti nomor 1, 2, 3, 4, 5, 7, 8, 9, 11, 12, 13, 14. Program Meta, Microsoft, PayPal, GitHub, Argo CD, GitLab, HackerOne, Stripe, TikTok, Shopify, total 10 program. Rentang 1.900 sampai 25.000 dolar AS. Bukti terkuat Facebook 25.000 dolar AS dan Microsoft Live 24.000 dolar AS. Syarat kartu: aksi akhir harus consent, email, token, integrasi, console admin, cluster, atau pengaturan pembayaran. CSRF profil dan follow tidak masuk pola ini.

### Pola 2 login CSRF murni dan berantai

5 report inti nomor 6, 16, 17, 18, 19. Program Snapchat, Discourse, HackerOne, Nextcloud, Phabricator, total 5 program. Rentang 300 sampai 7.500 dolar AS. Login CSRF murni nomor 17, 18, 19 hanya 300 sampai 500 dolar AS. Account linking Discourse 512 dolar AS. Snapchat 7.500 dolar AS adalah rantai token, bukan harga murni. Syarat kartu: tanpa rantai ke token, data, atau linking yang bisa dipakai login, ekspektasi harus Low kecil dan banyak program menolaknya.

### Pola 3 clickjacking aksi bernilai dan bypass frame protection

5 report inti nomor 20, 22, 23, 25, 27. Program Google, X, TikTok, pixiv, total 4 program. Rentang 200 sampai 7.500 dolar AS. Bukti terkuat Google MyAccount 7.500 dolar AS, angkat manager menjadi owner. Varian baca data Google Docs 3.133,70 dolar AS dicatat terpisah karena dampaknya kebocoran isi dokumen. Syarat kartu: satu klik harus menjalankan aksi kepemilikan, execute API, deactivate, hapus, atau aksi destruktif lain yang dibuktikan di browser login. Frameable saja tidak cukup.

### Pola 4 open redirect berantai OAuth dan token

9 report inti nomor 28, 29, 30, 31, 32, 33, 34, 35, 36. Program Meta, Google, GitLab, pixiv, X, LY Corporation, PlayStation, GSA, Phabricator, total 9 program. Rentang 450 sampai 44.250 dolar AS. Bukti terkuat Meta Quest 44.250 dolar AS termasuk bonus. Syarat kartu: authorization code, access token, JWT, authenticity token, atau token pihak ketiga harus terbukti sampai ke tujuan penyerang dan bisa dipakai. Redirect ke situs jahat saja tidak masuk pola ini.

### Pola 5 open redirect trust origin polos

6 report inti nomor 37, 38, 39, 40, 41, 42. Program Upserve, GitLab, Slack, Shopify, Rockstar Games, Clario, total 6 program. Rentang 50 sampai 1.200 dolar AS. Bukti terkuat Upserve 1.200 dolar AS dan GitLab Web IDE 1.000 dolar AS. Syarat kartu: hanya layak dikejar bila kebijakan program masih menerima redirect polos atau origin sangat dipercaya. Di program modern pola ini sering out of scope, lihat file negatif.

Pola root cause tambahan yang belum jadi kartu sendiri: bypass lewat method GET, path traversal ke console, token tidak terikat session, Origin kosong diterima, sibling domain menembus SameSite Lax, dan header frame usang. Root cause itu memperkuat pola 1 dan 3, tetapi harga tetap ditentukan aksi akhir.

## Tidak dihitung dan tersaring

Meta Facebook Payments login CSRF plus self XSS 62.500 dolar AS sudah dihitung di file XSS client side, tidak dihitung ulang agar tidak dobel lintas kelas.

Samsung tiga CSRF total 13.300 dolar AS tidak masuk karena nominal gabungan beberapa bug. Bumble CSRF bounty awal 426 dolar AS lalu extra bounty tidak masuk karena total persis tidak terbaca. Google Cloud client side SSRF 5.000 dolar AS tidak masuk karena inti SSRF. PortSwigger Burp Scanner RCE via clickjacking 3.000 dolar AS tidak masuk karena inti RCE. Reddit redirect parameter XSS 5.000 dolar AS dan Uber reflected XSS via open redirect 3.000 dolar AS tidak masuk karena inti XSS.

Uber open redirect berantai OAuth tidak masuk karena nominal konflik antar daftar, terbaca 7.500, 8.000, dan kosong. Google Play clickjacking 5.000 dolar AS dan Google Payment clickjacking 3.133,70 dolar AS tidak masuk karena baru terbaca dari slide peneliti, belum ada writeup primer yang terverifikasi di riset ini. WakaTime double clickjacking OAuth, Yelp clickjacking fungsi penting, dan Semrush clickjacking tidak masuk karena nominal tidak tampil. Udemy passwordless open redirect 2.000 dolar AS tidak masuk karena belum ada URL report primer.
