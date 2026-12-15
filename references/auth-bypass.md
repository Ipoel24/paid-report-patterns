# Kartu pola auth bypass

Kartu kuat di file ini hanya naik bila polanya muncul di minimal 5 report asli dari minimal 3 program berbeda, minimal 1 berbayar nominal jelas, dan minimal 3 report independen. Sumber kelasnya riset-auth-bypass-berbayar-2026-12-15.md berisi 35 report berbayar dari 21 program, dan riset-auth-bypass-negatif-2026-12-15.md berisi 12 pembanding negatif. Pola yang belum lolos syarat masuk bagian Pola cadangan dan ditandai lemah.

## Kartu 1. Email belum terverifikasi dipercaya sebagai bukti kepemilikan akun

Bukti: 8 report, 6 program, nominal jelas 800 sampai 15.250 dolar AS.
Report yang dibaca:
1. GitLab OAuth grant tanpa email terverifikasi, 3.000 dolar AS. https://hackerone.com/reports/922456
2. Shopify konfirmasi email partner dilewati, 15.250 dolar AS. https://hackerone.com/reports/300305
3. Reddit field email ekstra melewati verifikasi, 5.000 dolar AS. https://hackerone.com/reports/1551176
4. Shopify Collabs tanpa verifikasi email, 800 dolar AS. https://hackerone.com/reports/1679734
5. Shopify external login untuk email belum terverifikasi, 1.600 dolar AS. https://hackerone.com/reports/1018489
6. Cloudflare Sign in with Apple pada akun existing, 1.000 dolar AS. https://hackerone.com/reports/1593404
7. HackerOne scanner email menyelesaikan verifikasi, 2.500 dolar AS. https://hackerone.com/reports/2798380
8. Google domain kedaluwarsa dan klaim email Sign in with Google, 1.337 dolar AS. https://trufflesecurity.com/blog/millions-at-risk-due-to-google-s-oauth-flaw?ref=arabroot.io

Root cause: sistem menyamakan alamat email yang diklaim dengan kepemilikan akun lama, padahal verifikasi inbox, identitas immutable provider, atau persetujuan pemilik lama tidak pernah dibuktikan.
Posisi penyerang: cukup tahu email korban, lalu membuat akun, menghubungkan provider eksternal, mengganti email, atau membeli domain lama.
Batas keamanan yang ditembus: pembuktian kepemilikan identitas sebelum hak akun, store, invite, atau sesi diberikan.
Bentuk bukti yang dibayar: login atau hak nyata pada akun existing milik pihak lain, bukan sekadar akun baru dengan email sama.
Batas versi yang cuma dihargai rendah atau informasional: Reddit 1815463 informasional karena hanya akun terpisah dan korban harus signup belakangan. Shopify 1018489 awalnya informasional karena linking akun muda dianggap intentional, baru dibayar sesudah perilaku diubah. Pre account takeover yang spekulatif dan bergantung korban mendaftar kemudian adalah versi lemahnya.
Daftar cek varian:
1. Buat akun dengan email korban tanpa verifikasi, lalu hubungkan Google, Apple, atau provider lain dan coba login ke akun existing.
2. Ganti email akun sendiri ke email korban lewat field ekstra, parameter array, atau request langsung yang melewati UI.
3. Terima invite, claim store, atau claim workspace memakai email yang belum terverifikasi.
4. Uji link verifikasi yang selesai hanya dengan dibuka, termasuk oleh scanner email, tanpa login pemilik inbox.
5. Uji domain perusahaan lama, email staff yang dibuat ulang, dan klaim email serta domain tanpa identitas immutable.
6. Buktikan hasil akhirnya sesi atau hak pada akun existing, bukan akun baru yang mirip.

## Kartu 2. Jalur sibling melewati faktor atau cek di jalur utama

Bukti: 8 report, 7 program, nominal jelas 750 sampai 10.000 dolar AS.
Report yang dibaca:
1. Uber WordPress XMLRPC di luar SSO, 10.000 dolar AS. https://hackerone.com/reports/136169
2. TikTok redirect Seller UK melewati 2FA, 1.564 dolar AS. https://hackerone.com/reports/1247108
3. Cloudflare Sign in with Apple melewati 2FA, 1.000 dolar AS. https://hackerone.com/reports/1593404
4. Nextcloud token sesi passphrase ditukar antar sesi, 750 dolar AS. https://hackerone.com/reports/1050244
5. HackerOne form embed melewati syarat 2FA program, total 10.000 dolar AS dengan split. https://hackerone.com/reports/418767
6. Superhuman atau Grammarly mode MFA email dan device trust, 2.500 dolar AS. https://hackerone.com/reports/665722
7. Coinbase transfer internal melewati konfirmasi 2FA, 1.000 dolar AS. https://hackerone.com/reports/10554
8. Nextcloud faktor kedua dilewati sesudah kredensial benar, 1.000 dolar AS. https://hackerone.com/reports/2419776

Root cause: cek faktor hanya dipasang di satu flow, sedangkan flow regional, API lama, form embed, provider eksternal, device trust, atau endpoint sibling menerbitkan sesi atau menyelesaikan aksi sensitif tanpa cek yang sama.
Posisi penyerang: sering sudah punya password, sesi setengah login, atau akun sendiri, lalu berpindah jalur sebelum faktor ditagih.
Batas keamanan yang ditembus: jaminan faktor kedua dan syarat autentikasi program atau transaksi.
Bentuk bukti yang dibayar: sesi penuh atau aksi sensitif selesai tanpa kode faktor yang sah, dengan perbandingan jalur utama yang tertahan.
Batas versi yang cuma dihargai rendah atau informasional: varian syarat 2FA HackerOne sesudah kasus embed form menjadi duplikat atau informasional, termasuk collaborator undangan dan claim bounty. Cookie bocor hasil login penuh juga informasional karena prasyaratnya menghabiskan dampak. Syarat administratif program dihargai di bawah MFA login korban.
Daftar cek varian:
1. Petakan semua jalur login, termasuk regional, mobile, API lama, XMLRPC, form embed, dan provider eksternal.
2. Selesaikan password di jalur utama, berhenti sebelum faktor, lalu lanjutkan sesi yang sama di jalur sibling.
3. Tukar token sesi setengah login antar akun, antar device, dan antar status enforcement.
4. Uji device trust, mode MFA email, dan sesi lama sesudah password atau faktor diganti.
5. Uji aksi sensitif sibling seperti transfer internal, ganti email, dan claim, bukan hanya login.
6. Tunjukkan jalur utama tertahan dan jalur sibling lolos pada akun tes yang sama.

## Kartu 3. Token, assertion, atau sertifikat diterima tanpa validasi issuer dan binding yang cukup

Bukti: 9 report, 8 program, nominal jelas 432 sampai 40.000 dolar AS.
Report yang dibaca:
1. Superhuman atau Grammarly entityId SAML berspasi, 10.500 dolar AS. https://hackerone.com/reports/976603
2. Snapchat token login SSO bisa dipakai ulang, 7.500 dolar AS. https://hackerone.com/reports/265943
3. GitHub sertifikat SSH untuk username mana pun, 10.000 dolar AS. https://hackerone.com/reports/1901040
4. Uber verifikasi SAML uchat, 8.500 dolar AS. https://hackerone.com/reports/223014
5. Nextcloud ID4me tanpa verifikasi signature JWT, 2.500 dolar AS. https://hackerone.com/reports/3489490
6. Nextcloud ID4ME tanpa validasi signature dan expiration, 750 dolar AS. https://hackerone.com/reports/1878391
7. Internet Bug Bounty ticket TLS antar virtual host, 432 dolar AS per peneliti. https://hackerone.com/reports/2978267
8. GitLab JWT Workhorse bocor dan dipakai sebagai identitas SSH key, 10.000 dolar AS. https://hackerone.com/reports/1040786
9. Microsoft aplikasi multi tenant menerima tenant asing, 40.000 dolar AS. https://www.cve-db.com/article/bingbang-aad-misconfiguration-led-to-bing-com-results-manipulation-and-account-takeover-cc7264cc

Root cause: penerima token memeriksa bentuk atau keberadaan token, tetapi tidak mengikat signature, issuer, audience, tenant, expiration, dan subjek ke konteks tujuan secara konsisten.
Posisi penyerang: mengendalikan identity provider, tenant, authority, atau akun sendiri, lalu menyodorkan token yang klaimnya menunjuk korban atau tenant tujuan.
Batas keamanan yang ditembus: kepercayaan federasi dan kredensial mesin yang seharusnya hanya diterbitkan untuk subjek dan tenant yang benar.
Bentuk bukti yang dibayar: login, push, atau akses aplikasi internal sebagai identitas lain memakai token hasil rekayasa atau token internal yang bocor.
Batas versi yang cuma dihargai rendah atau informasional: curl 3636244 informasional karena vendor menilai pemakaian ulang koneksi TLS sebagai urusan dokumentasi dan aplikasi pemakai. Token yang hanya bocor tanpa bisa dipakai, atau authority jahat yang butuh konfigurasi sangat khusus, adalah versi lemahnya.
Daftar cek varian:
1. Uji signature kosong, signature salah, expiration lewat, audience salah, dan issuer mirip.
2. Uji normalisasi entityId, spasi, huruf besar kecil, dan trailing slash yang berbeda antara validasi dan penempatan tenant.
3. Buat tenant atau organisasi sendiri lalu login ke aplikasi multi tenant tanpa assignment.
4. Minta sertifikat atau token dengan subjek korban dari flow yang hanya berhak atas subjek sendiri.
5. Pakai ulang token sesi, ticket TLS, dan token internal lintas virtual host, tenant, dan aplikasi.
6. Buktikan token diterima sebagai identitas lain, bukan hanya token terlihat di response.

## Kartu 4. Bukti kepemilikan tidak terikat subjek dan diarahkan ke pihak yang salah

Bukti: 6 report, 6 program, nominal jelas 1.000 sampai 35.000 dolar AS.
Report yang dibaca:
1. PayPal token tantangan login bocor dan request diputar ulang, 15.300 dolar AS. https://hackerone.com/reports/739737
2. TikTok recovery Android cukup bermodal username, 12.000 dolar AS. https://hackerone.com/reports/2443228
3. GitLab email reset berbentuk array, 35.000 dolar AS. https://hackerone.com/reports/2293343
4. Discourse invite token tidak terikat email, 1.024 dolar AS. https://hackerone.com/reports/242765
5. Eternal atau Zomato endpoint auth cukup bermodal email, 1.000 dolar AS. https://hackerone.com/reports/245408
6. Chaturbate parameter billing menempel email lalu reset, 8.000 dolar AS. https://hackerone.com/reports/394329

Root cause: token reset, invite, recovery, atau tantangan login tidak menyelesaikan subjeknya dari token itu sendiri, melainkan percaya parameter email, username, atau tujuan kirim yang bisa diganti penyerang.
Posisi penyerang: tidak login atau login akun sendiri, tahu identifier korban, lalu mengarahkan bukti kepemilikan ke dirinya atau menukar subjek saat redeem.
Batas keamanan yang ditembus: recovery dan invite yang seharusnya hanya bisa diselesaikan pemilik akun tujuan.
Bentuk bukti yang dibayar: link, token, atau sesi korban benar benar sampai ke penyerang dan password atau sesi bisa diganti.
Batas versi yang cuma dihargai rendah atau informasional: host header reset Concrete CMS dan Enjin gugur duplikat, dan reset UPchieve juga duplikat. Reset yang masih tertahan faktor kedua, korban harus klik link racun, atau akun target harus tanpa email adalah prasyarat yang menurunkan nilai.
Daftar cek varian:
1. Kirim email reset sebagai array, field ganda, atau parameter tujuan tambahan.
2. Redeem invite, magic link, dan token verifikasi dengan email atau username korban yang berbeda dari tujuan token.
3. Tempel email sendiri ke akun target lewat billing, invite, atau flow sibling yang belum punya email.
4. Uji recovery yang hanya menagih username, email, atau nomor tanpa kode yang sampai ke pemilik.
5. Putar ulang request tantangan login dan token sekali pakai lintas sesi serta origin.
6. Buktikan password berubah atau sesi korban terbuka, dan catat apakah faktor kedua masih menahan.

## Kartu 5. Kode pendek bisa ditebak, diterima salah, atau batas percobaannya runtuh

Bukti: 5 report, 5 program, nominal jelas 750 sampai 50.000 dolar AS.
Report yang dibaca:
1. Microsoft kode reset 7 digit dan request bersamaan, 50.000 dolar AS. https://www.cysecurity.news/2021/03/researcher-laxman-muthiyah-awarded-with.html
2. Meta kode 6 digit Accounts Center tanpa rate limit, 27.200 dolar AS. https://technewsday.com/meta-fixes-bug-that-can-bypass-facebook-2fa/
3. inDrive OTP 0000 diterima untuk nomor mana pun, total 2.000 dolar AS. https://hackerone.com/reports/2588329
4. Nextcloud TOTP tanpa perlindungan bruteforce cukup, 750 dolar AS. https://hackerone.com/reports/1265709
5. Shopify spasi email meruntuhkan throttle login, 3.500 dolar AS. https://hackerone.com/reports/1363672

Root cause: ruang kode kecil tidak diimbangi batas percobaan per akun dan per tantangan yang atomik, atau server menerima kode salah dan kunci throttle yang tidak sama dengan kunci autentikasi.
Posisi penyerang: tahu identifier korban dan bisa mengirim banyak percobaan, request bersamaan, atau variasi identifier yang dianggap akun sama oleh autentikasi tetapi berbeda oleh throttle.
Batas keamanan yang ditembus: faktor kedua, konfirmasi nomor, dan batas percobaan login atau reset.
Bentuk bukti yang dibayar: kode benar ditemukan dalam masa berlaku, kode salah diterima, atau throttle terbukti tidak menghentikan percobaan terhadap akun yang sama.
Batas versi yang cuma dihargai rendah atau informasional: OTP reusable HackerOne gugur duplikat. Klaim rate limit lemah tanpa hitungan ruang kode, masa berlaku, dan jumlah percobaan nyata adalah versi lemahnya, apalagi bila password korban masih harus diketahui dulu.
Daftar cek varian:
1. Hitung ruang kode, masa berlaku, dan percobaan yang benar benar diterima server.
2. Kirim request bersamaan untuk menguji batas yang tidak atomik.
3. Variasikan email dengan spasi, huruf besar kecil, plus addressing, dan bentuk identifier lain antara throttle dan autentikasi.
4. Uji kode 0000, kode lama, kode akun lain, dan kode yang sudah dipakai.
5. Uji batas per IP saja melawan batas per akun, per nomor, dan per tantangan.
6. Buktikan faktor dimatikan, nomor terkonfirmasi, reset lanjut, atau sesi terbuka.

## Pola cadangan

Pola berikut lemah dan belum lolos syarat kartu kuat, jadi tidak boleh jadi dasar keputusan hunt atau argumen rebuttal sendiri.
1. Magic link dan invite token murni, lemah karena bukti final yang bersih terutama Discourse dan sebagian kasus lain masuk kartu bukti kepemilikan.
2. Deeplink token theft dan session tidak invalid sesudah ganti password, lemah karena banyak kasusnya token theft murni dan pembanding cookie bocor informasional.
3. Host header password reset poisoning, lemah karena pembandingnya duplikat dan sering dinilai konfigurasi.
4. JWT alg confusion murni, lemah karena kasus final lebih kuat di signature tidak diverifikasi daripada alg confusion klasik.
5. OAuth redirect URI dan authorization code theft, lemah karena bukti final terhitung belum mencapai 5 report bersih.
6. Pre account takeover spekulatif, lemah karena Reddit informasional dan policy banyak program mencantumkannya tidak memenuhi syarat.

## Batas negatif yang mengikat semua kartu

Takeover harus terbukti pada akun existing, bukan akun baru dengan email sama. Halaman terbuka tanpa data sensitif dan tanpa manipulasi akun lain informasional. Bypass prompt lokal milik sendiri bukan batas lintas pihak. Syarat 2FA program dan step up transaksi dihargai di bawah MFA login korban. Cookie atau sesi yang sudah bocor menghabiskan dampak. Host header reset dan varian MFA yang sudah dilacak cepat duplikat. Token yang hanya terlihat belum cukup, token itu harus diterima sebagai identitas lain. Klaim rate limit harus disertai hitungan ruang kode, masa berlaku, dan percobaan nyata.

## Ringkasan hitungan kelas

Report berbayar terhitung 35 dari 21 program, sebarannya HackerOne 31, Microsoft MSRC 2, Meta Bug Bounty 1, dan Google VRP 1. Pembanding negatif terhitung 12 kasus HackerOne, Informative 6 dan Duplicate 6. Kartu kuat yang naik 5, yaitu email belum terverifikasi, jalur sibling melewati faktor, token dan assertion tanpa validasi cukup, bukti kepemilikan tidak terikat subjek, dan kode pendek dengan batas percobaan runtuh. Bugcrowd, Intigriti, dan YesWeHack dicari tetapi tidak terhitung karena disclosure per kasus dengan payout atau alasan triager tidak terbaca dari sumber yang dibuka.
