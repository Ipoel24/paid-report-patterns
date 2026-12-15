# XSS dan client side

Kartu di file ini lolos syarat kuat. Tiap kartu dicek ke minimal 5 report asli dari minimal 3 program berbeda, minimal 1 berbayar dengan nominal jelas, dan minimal 3 report independen, sesuai aturan kartu di SKILL.md. Fondasi kelas ini 39 report berbayar nominal jelas dari 15 program, dengan 12 pembanding negatif. Rincian lengkapnya ada di references/riset-xss-client-side-berbayar-2026-12-15.md dan references/riset-xss-client-side-negatif-2026-12-15.md.

Sumber kelas: https://bugbounty.wiki/class/xss dan daftar payoutnya https://bugbounty.wiki/reports?class=xss&sort=bounty

Syarat kuat pembuka. XSS yang dibayar hampir selalu menunjukkan script jalan di browser user lain atau permukaan yang lebih berkuasa, di origin yang membawa sesi, token, data, atau aksi korban. Alert di akun sendiri, script di storefront toko sendiri, HTML injection yang tertahan CSP, dan payload yang korban tempel sendiri ke console adalah versi lemahnya. Konteks eksekusi menentukan harga lebih dari panjang payload. Admin, staff, internal tool, halaman login, IDE, mailbox, dan origin utama platform adalah konteks mahal. Landing page, preview, sandbox domain, dan halaman yang memang boleh HTML adalah konteks murah atau nol.

## Kartu 1. Field nama, profil, kontak, dan metadata tersimpan dirender mentah ke user lain

Bukti: 8 report, 5 program. GitLab, Shopify, Microsoft, SpaceXSI, 8x8. Nominal jelas yang terbaca 700 dolar AS sampai 13.950 dolar AS.

Report yang dibaca:

1. GitLab Customer Relations, 13.950 dolar AS. First name dan last name kontak dirender tanpa escape di popup quick commands. https://bugbounty.wiki/r/gitlab-new-add-contacts-remove-contacts-quick-commands-susseptible-to-xss-fro-1578400
2. Shopify staff name, 3.000 dolar AS. Nama staff blind jalan di internal tool Shopify. https://hackerone.com/reports/948929
3. Microsoft Bing, 3.000 dolar AS. Metadata video hasil crawl Bingbot jadi persistent XSS di bing.com. https://infosecwriteups.com/persistent-xss-vulnerability-on-microsoft-bings-video-indexing-system-a46db992ac7b
4. Microsoft Outlook iOS, 3.000 dolar AS. Body email HTML mentah jadi stored XSS mailbox penerima. https://medium.com/kminthein/ios-outlook-stored-xss-write-up-ce34d7da192b
5. Microsoft Teams, 6.000 dolar AS. Alt sticker diinterpretasikan HTML lalu bypass CSP Angular lama. https://medium.com/@numanturle/microsoft-teams-stored-xss-bypass-csp-8b4a7f5fccbf
6. 8x8 payment info, 1.337 dolar AS. Field ipAddress diganti payload lalu disajikan text/html. https://hackerone.com/reports/2078490
7. Shopify Discounts, 1.000 dolar AS. Nama produk tanpa escape di komentar discount code admin. https://hackerone.com/reports/618031
8. SpaceXSI reports, 700 dolar AS. Stored XSS High di permukaan reports. https://hackerone.com/reports/485748

Root cause: field yang dianggap teks biasa, seperti nama orang, nama produk, alt gambar, judul video, dan field teknis seperti ipAddress, disimpan lalu dirender sebagai HTML di permukaan lain yang tidak ikut divalidasi. Permukaan kedua sering popup, internal tool, admin, index hasil crawl, atau client email.

Posisi penyerang: satu akun biasa yang bisa membuat kontak, staff, produk, sticker, video publik, atau email. Pola ini tidak butuh dua akun penyerang, korban adalah user atau admin yang membuka data tersimpan. Untuk bukti lintas user pakai akun dummy sendiri sebagai korban bila program menuntutnya.

Batas keamanan yang ditembus: dari data buatan penyerang ke sesi user lain, staff, admin toko, internal tool platform, dan mailbox penerima.

Bentuk bukti yang dibayar: callback blind dari internal tool, script jalan saat popup atau admin dibuka user lain, cookie atau data dummy korban terbaca, dan kontras konteksnya bukan preview atau storefront sendiri. Shopify staff name naik harga karena internal tool memberi akses baca subset data merchant.

Batas versi yang cuma dihargai rendah atau informasional: nama payload hanya jalan di profil sendiri, file SVG mentah dibuka sendiri seperti kasus Swisscom, storefront dan preview Shopify known issue, dan field yang hanya tampil ke pembuatnya. Tanpa korban lain, triager menyebutnya self XSS.

Daftar cek varian:

1. Petakan semua field nama, judul, alt, label, dan deskripsi pendek, lalu cari permukaan kedua yang menampilkannya.
2. Uji popup, tooltip, preview, export, notifikasi, email, dan internal tool sebagai renderer kedua.
3. Uji metadata yang diindeks crawler, aggregator, dan search internal.
4. Uji field teknis yang disajikan ulang dengan content type text/html.
5. Catat siapa yang membuka permukaan kedua dan kuasa sesi mereka.
6. Simpan callback blind dengan origin dan waktu eksekusinya, jangan berhenti di alert akun sendiri.

## Kartu 2. Renderer markdown, rich text, email, dan dokumen kalah sanitizer atau parser differential

Bukti: 7 report, 4 program. GitLab, Shopify, Google, Microsoft. Nominal jelas yang terbaca 1.000 dolar AS sampai 16.000 dolar AS.

Report yang dibaca:

1. GitLab DesignReferenceFilter, 16.000 dolar AS. Nama file design jadi attribute injection href markdown plus CSP bypass. https://bugbounty.wiki/r/gitlab-stored-xss-in-markdown-via-the-designreferencefilter-1212067
2. GitLab Kroki diagram, 13.950 dolar AS. Validator dan ekstraksi membaca field lang berbeda, img tag tanpa escape. https://bugbounty.wiki/r/gitlab-stored-xss-via-kroki-diagram
3. Microsoft Teams, 6.000 dolar AS. Alt sticker HTML plus gadget Angular yang diizinkan CSP. https://medium.com/@numanturle/microsoft-teams-stored-xss-bypass-csp-8b4a7f5fccbf
4. Google Gmail AMP, 6.000 dolar AS. Parser CSS AMP beda membaca penutup style dari browser. https://asdqw3.medium.com/xss-in-gmail-dynamic-email-amp-for-email-3872d6052a0d
5. Shopify rich text editor collections, 5.300 dolar AS. Payload editor tersimpan jalan di admin collections. https://hackerone.com/reports/1147433
6. Google Docs script gadgets, 4.133,7 dolar AS. Gadget first party melewati sanitizer dokumen. https://github.com/rhackrexplorer/awesome-google-vrp-writeups/blob/HEAD/README.md
7. Shopify sanitizer bypass, 1.000 dolar AS. Bypass editor jalan di admin products, harga turun karena skenario staff lemah. https://hackerone.com/reports/978125

Root cause: sanitizer, validator, dan renderer tidak sepakat soal konteks akhir. Quote keluar dari atribut, field yang divalidasi bukan field yang dirender, parser email menutup style dengan cara lain, dan script gadget yang diizinkan CSP dipakai ulang sebagai kendaraan payload.

Posisi penyerang: pengguna yang bisa menulis markdown, dokumen, email kaya, sticker, atau deskripsi produk. Sering cukup satu akun pembuat konten.

Batas keamanan yang ditembus: dari konten yang boleh sebagian HTML ke sesi pembaca, admin, dan mailbox penerima yang tidak boleh menjalankan script penyerang.

Bentuk bukti yang dibayar: payload tersimpan jalan pada page load pembaca lain, bypass CSP didokumentasikan, dan konteks eksekusi admin atau origin utama terbukti. HTML injection yang tertahan CSP belum selesai, Teams dibayar sesudah bypassnya bekerja.

Batas versi yang cuma dihargai rendah atau informasional: HTML di storefront, preview, theme editor, dan builder yang memang boleh HTML. Shopify membayar jauh lebih rendah saat eksploitasi ke staff lain sulit dan mendekati self XSS.

Daftar cek varian:

1. Uji quote, backtick, dan karakter penutup konteks di nama file, alt, title, dan href renderer.
2. Bandingkan field yang divalidasi dengan field yang benar benar dirender.
3. Cari script gadget first party yang diizinkan CSP, seperti Angular lama, JSONP, dan template engine client.
4. Uji parser differential format kaya, email AMP, markdown, diagram, dan dokumen kolaborasi.
5. Peta konteks boleh HTML melawan konteks admin sebelum menulis payload.
6. Bila CSP menahan payload standar, cari gadget, bukan mengklaim HTML injection sebagai XSS.

## Kartu 3. postMessage dan iframe origin dipercaya, pengirim bisa diatur penyerang

Bukti: 6 report, 4 program. Meta, Google, Shopify, Trello. Nominal jelas yang terbaca 500 dolar AS sampai 62.500 dolar AS.

Report yang dibaca:

1. Meta Facebook Payments, 62.500 dolar AS. Iframe provider pembayaran dipercaya, payload masuk DOM facebook.com sampai account takeover. https://bugbounty.wiki/r/meta-selfxss-in-facebook-payments-flow-leading-to-account-takeover
2. Google IDX Workstation, 22.500 dolar AS. parentOrigin query tanpa validasi mencapai extension host worker. https://bugbounty.wiki/r/google-xss-in-google-idx-workstation
3. Google Cloud Shell, 5.000 dolar AS. Opener postMessage mencapai webview Theia tanpa isolasi origin. https://ndevtk.github.io/writeups/2021/12/30/cloud-shell-xss/
4. Trello Teams integration, 3.600 dolar AS. contentUrl javascript masuk iframe trello.com dan cookie dicuri. https://bugcrowd.com/disclosures/81d71c8d-952e-450c-82d9-f7ef8cfd7fe5/account-takeover-at-https-trello-com
5. Google Cloud Theia notebooks, 3.133,7 dolar AS. XSS memakai postMessage ke notebook. https://github.com/rhackrexplorer/awesome-google-vrp-writeups/blob/HEAD/README.md
6. Shopify remoteRedirect, 500 dolar AS. API postMessage menerima location javascript yang dieval. https://hackerone.com/reports/646505

Root cause: penerima pesan mempercaya origin, parentOrigin, config provider, atau skema URL dari pengirim tanpa allowlist yang ketat. Iframe dan webview yang seharusnya sandbox ternyata berbagi kuasa dengan origin induk, terminal, token, atau API admin.

Posisi penyerang: situs luar, provider pihak ketiga yang bisa diinjeksi, halaman theme, atau pembuat link integrasi. Korban cukup membuka halaman atau link yang memuat iframe korban.

Batas keamanan yang ditembus: same origin policy antara situs penyerang dan origin pembayaran, IDE, admin, atau akun korban.

Bentuk bukti yang dibayar: script jalan di origin induk, token atau cookie dummy terbaca, aksi admin atau terminal terbukti, dan rantai sampai account takeover pada kasus Meta. Bukti origin penerima wajib ditunjukkan, bukan alert di iframe penyerang sendiri.

Batas versi yang cuma dihargai rendah atau informasional: postMessage yang hanya mengubah teks iframe sandbox, redirect javascript di domain preview, dan pesan yang butuh korban memasang ekstensi atau menempel kode. Tanpa kuasa origin induk, itu bukan kartu ini.

Daftar cek varian:

1. Cari listener message yang tidak cek event.origin atau ceknya memakai substring dan regex longgar.
2. Uji parentOrigin, origin, returnUrl, contentUrl, dan config provider yang bisa diatur dari query.
3. Uji skema javascript, data, dan blob pada API redirect dan iframe src.
4. Periksa sandbox iframe, allow-same-origin, dan apakah webview berbagi origin dengan IDE induk.
5. Petakan kuasa penerima pesan, token, terminal, API admin, dan pembayaran.
6. Buktikan eksekusi di origin induk dengan penanda yang hanya bisa dibaca dari sana.

## Kartu 4. Reflected dan DOM parameter jalan di origin sensitif

Bukti: 9 report, 8 program. TikTok, Shopify, Microsoft, Slack, Nextcloud, Clario, Uber, Trello. Nominal jelas yang terbaca 50 dolar AS sampai 5.000 dolar AS.

Report yang dibaca:

1. TikTok Pangle redirect, 5.000 dolar AS. Parameter redirect dipantulkan tanpa encoding. https://hackerone.com/reports/2352968
2. Uber Formidable Forms, 4.000 dolar AS. Plugin microsite reflected XSS plus data form terbuka. https://hackerone.com/reports/340431
3. Trello contentUrl, 3.600 dolar AS. javascript URL iframe jalan di trello.com. https://bugcrowd.com/disclosures/81d71c8d-952e-450c-82d9-f7ef8cfd7fe5/account-takeover-at-https-trello-com
4. Microsoft Forms id, 3.000 dolar AS. Parameter id menutup script di forms.office.com. https://infosecwriteups.com/reflected-xss-leads-to-3-000-bug-bounty-rewards-from-microsoft-forms-efe34fc6b261
5. TikTok Ads settings, 2.500 dolar AS. Parameter settings DOM XSS di ads. https://hackerone.com/reports/1549451
6. Shopify registration, 1.500 dolar AS. Nama HTML dipantulkan form error, POST tanpa CSRF protection. https://hackerone.com/reports/470206
7. Slack auth u, 500 dolar AS. Parameter langkah auth dipantulkan mentah. https://hackerone.com/reports/2777
8. Nextcloud error pages, 450 dolar AS. Pesan error tanpa escape, CSP menurunkan harga. https://hackerone.com/reports/216812
9. Clario landing tracking, 50 dolar AS. Parameter tracking landing dipantulkan mentah. https://hackerone.com/reports/790115

Root cause: parameter yang terlihat jinak, seperti redirect, id, settings, nama form, parameter tracking, dan pesan error, dimasukkan ke HTML atau DOM sink tanpa encoding konteks. Form error dan langkah auth sering luput dari sanitasi halaman utama.

Posisi penyerang: pembuat link atau form lintas situs. Korban membuka link atau browser korban mengirim POST yang dipaksakan.

Batas keamanan yang ditembus: sesi korban di origin ads, Office, auth, admin toko, dan akun Trello.

Bentuk bukti yang dibayar: satu klik link menjalankan script di origin sensitif, cookie atau aksi dummy terbukti pada kasus Trello, dan POST reflected tanpa CSRF token pada kasus Shopify. Harga naik mengikuti kuasa origin, landing page hanya 50 dolar AS, ads dan Office ribuan.

Batas versi yang cuma dihargai rendah atau informasional: reflected alert di landing tanpa sesi, program Ripio yang menuntut account takeover atau aksi sensitif, payload yang harus diketik korban, dan HTML injection tertahan CSP tanpa bypass. Baca kebijakan program sebelum submit reflected.

Daftar cek varian:

1. Uji parameter redirect, return, id, settings, lang, dan tracking sebagai sink HTML, bukan cuma open redirect.
2. Uji form error, langkah auth, dan halaman error sebagai permukaan pantulan kedua.
3. Uji POST reflected tanpa CSRF token yang bisa dipaksakan lintas situs.
4. Cari DOM sink dari location, hash, dan query ke innerHTML, document.write, dan eval.
5. Catat kuasa sesi origin tujuan sebelum menilai severity.
6. Siapkan bukti aksi atau data dummy bila kebijakan program menolak alert saja.

## Kartu 5. Nama objek keluar konteks file, metadata, dan ekspor dokumen

Bukti: 6 report, 3 program. Google, GitLab, Meta. Nominal jelas yang terbaca 5.000 dolar AS sampai 25.000 dolar AS.

Report yang dibaca:

1. Meta Instagram Spark AR, 25.000 dolar AS. Nama filter keluar atribut meta tag menuju stored XSS. https://bugbounty.wiki/r/meta-facebook-25k-instagram-almost-xss-filter-link-facebook-bug-bounty
2. GitLab DesignReferenceFilter, 16.000 dolar AS. Nama file design keluar konteks href markdown. https://bugbounty.wiki/r/gitlab-stored-xss-in-markdown-via-the-designreferencefilter-1212067
3. Google Dataset Publishing, 5.000 dolar AS. Nama dataset CDATA dirender di google.com. https://bugbounty.wiki/r/google-stored-xss-and-ssrf-in-google-using-the-dataset-publishing-language
4. Google Maps KML, 5.000 dolar AS. Nama peta keluar CDATA jadi SVG payload. https://bugbounty.wiki/r/google-xss-fix-bypass-10000-bounty-in-google-maps
5. Google Maps KML bypass fix, 5.000 dolar AS. Dua penutup CDATA melewati fix lapisan tambahan. https://bugbounty.wiki/r/google-xss-fix-bypass-10000-bounty-in-google-maps
6. Google Gmail AMP, 6.000 dolar AS. Parser email beda membaca batas style dari browser. https://asdqw3.medium.com/xss-in-gmail-dynamic-email-amp-for-email-3872d6052a0d

Root cause: nama dan metadata yang dibuat user dimasukkan ke format lain, XML CDATA, KML, meta tag, href markdown, dan CSS email, tanpa encoding untuk konteks format tujuan. Penutup konteks dari penyerang mengubah data jadi markup aktif.

Posisi penyerang: pembuat filter, design, dataset, peta, atau email. Korban membuka link, membaca halaman, atau membuka file ekspor.

Batas keamanan yang ditembus: dari metadata pembuat ke origin platform dan file ekspor yang dipercaya penerima.

Bentuk bukti yang dibayar: payload keluar konteks dan jalan di origin platform atau file hasil ekspor resmi, incomplete fix terbukti dengan payout kedua pada Google Maps. Nama yang hanya tampil sebagai teks di halaman sendiri tidak cukup.

Batas versi yang cuma dihargai rendah atau informasional: file aktif yang hanya jalan saat dibuka mentah oleh pembuatnya, metadata yang diescape di semua renderer, dan ekspor yang disajikan sebagai attachment inert dengan content type aman.

Daftar cek varian:

1. Uji penutup CDATA, quote atribut, dan penutup style pada nama objek.
2. Petakan ekspor KML, XML, SVG, HTML, email, dan dokumen dari data user.
3. Periksa content type dan disposition file ekspor saat dibuka browser.
4. Sesudah fix, uji penutup konteks berlapis dan encoding ganda.
5. Cari renderer kedua yang membaca metadata tanpa encoding format tujuan.
6. Simpan file ekspor hasil fitur resmi sebagai artefak bukti.

## Pola cadangan

Pola konten penyerang tampil di origin korban lewat cache, desync, dan header, lemah sebagai kartu sendiri. Bukti 3 report kuat, PayPal signin 20.000 dolar AS, GitHub Private Pages 35.000 dolar AS, Azure Front Door 10.000 dolar AS. Nominalnya besar tetapi jumlahnya belum 5, jadi belum kartu kuat. Pelajarannya tetap penting, Host reflection dan cache poisoning hanya dibayar bila user lain menerima payload tanpa membuka link payload.

Pola blind XSS ke admin dan internal tool, lemah sebagai kartu sendiri. Bukti Google Analytics blind 3.133,7 dolar AS, Google blind dork 3.133,7 dolar AS, Shopify staff name 3.000 dolar AS. Mekanisme blind dork tipis dari entri daftar, jadi pola ini tinggal cadangan walau arah huntnya bagus. Callback dari internal adalah bukti yang menaikkan harga field nama pada Kartu 1.

Pola universal XSS fitur browser dan client, lemah. Bukti Microsoft Edge Translator 20.000 dolar AS satu report. Fitur terjemahan, reader mode, preview, dan ekstensi bawaan yang memproses ulang DOM wajib dicek, tetapi belum cukup report buat kartu kuat.

Pola prototype pollution berujung XSS dan DOM clobbering, lemah dan belum terbukti di fondasi ini. Tidak ada report yang lolos verifikasi nominal plus eksekusi di sesi ini. Keduanya hanya hidup bila gadget penutupnya benar benar menjalankan script di origin korban, sesuai batas kebijakan Netflix dan Intigriti.

Pola HTML injection tanpa script, lemah dan sering negatif. Teams dan Trello menunjukkan HTML injection baru dibayar sesudah bypass CSP atau pencurian token. Tanpa penutup itu, program menutupnya informative atau Not Applicable.

## Batas negatif yang mengikat semua kartu

Dua belas pembanding negatif diringkas di file riset negatif. Batas berulangnya script di akun sendiri bukan dampak, javascript URL dan paste console adalah perilaku browser, storefront preview dan builder boleh HTML adalah known issue, alert dan document.domain saja bisa informative, reflected bisa ditolak program yang menuntut account takeover atau aksi sensitif, Host header reflection sendirian non qualifying, HTML injection tertahan CSP belum XSS, dan content injection tanpa mengubah HTML di luar scope. Kartu kuat di file ini semuanya melewati batas itu dengan korban lain, konteks admin atau internal, bypass CSP, token, atau aksi yang terbukti.

## Ringkasan hitungan kelas

39 report berbayar nominal jelas, 15 program, HackerOne 19, Google VRP 11, Microsoft MSRC 6, Meta direct 2, Bugcrowd 1, Intigriti 0, YesWeHack 0. Pembanding negatif 12 kasus, 3 kasus individual atau konteks report dan 9 kasus kebijakan program. Kartu kuat 5, tiap kartu minimal 5 report, minimal 3 program, minimal 3 report independen, dan minimal 1 berbayar nominal jelas. Pola cadangan 5, semuanya ditandai lemah.
