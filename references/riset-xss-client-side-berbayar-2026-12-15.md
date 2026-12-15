# Riset report XSS dan client side berbayar, 15 Des 2026

## Angka dulu

39 report inti terverifikasi berbayar dengan nominal jelas, dari 15 program berbeda. Sebaran platformnya HackerOne 19 report, Google VRP 11 report, Microsoft MSRC 6 report, Meta direct 2 report, Bugcrowd 1 report. Programnya Meta, GitHub, Google, PayPal, Microsoft, GitLab, Shopify, TikTok, Uber, Trello, 8x8, SpaceXSI, Slack, Nextcloud, dan Clario.

Catatan sumber apa adanya. Pintu masuk utama bugbounty.wiki kelas XSS yang mencatat 9.064 report disclosed dan daftar payout tertinggi, lalu dicek ke report HackerOne, disclosure Bugcrowd, writeup peneliti, daftar writeup Google VRP, dan daftar writeup MSRC. Intigriti dicari berkali kali dengan query program dan payout, yang ketemu halaman program, challenge, dan kebijakan, bukan report individual berbayar dengan nominal dan program yang terbaca, jadi Intigriti 0 di daftar inti. YesWeHack sama, yang terbaca halaman program dan aturan qualifying, bukan report individual berbayar, jadi 0 di daftar inti. Bugcrowd dicari lebih keras, yang lolos verifikasi nominal plus mekanisme hanya Trello. Kandidat Bugcrowd lain programnya diredaksi, nominalnya tidak terbaca, atau hanya Hall of Fame, semuanya dicatat di bagian tidak dihitung. Direct maintainer masuk lewat Nextcloud di HackerOne dan writeup Google Microsoft Meta direct.

Batas kelas yang dipakai. XSS dan client side dihitung bila script atau HTML penyerang benar benar jalan di origin korban, termasuk DOM, stored, reflected, postMessage, iframe javascript URL, parser dokumen dan email, metadata yang dirender, dan konten penyerang yang tampil di origin korban lewat cache atau desync. HTML injection hanya masuk bila berujung eksekusi script atau dinilai program bisa dieskalasi ke stored XSS. Prototype pollution dan DOM clobbering tidak ada yang lolos verifikasi nominal plus dampak di sesi ini, jadi tidak dikarang masuk. Report yang menyentuh dua kelas dicatat di kelas utamanya saja dan silangnya disebut.

## Daftar inti

### 1. Meta Facebook Payments, postMessage provider pembayaran berujung account takeover

Platform Meta direct. Writeup disclosed 15 Jan 2025. Payout 62.500 dolar AS.
URL asli https://bugbounty.wiki/r/meta-selfxss-in-facebook-payments-flow-leading-to-account-takeover

Posisi penyerang pihak luar yang mengendalikan iframe provider pembayaran pihak ketiga yang originnya dipercaya, provider itu bisa diinjeksi lewat config URL. Batas yang ditembus origin facebook.com dan sesi pembayaran korban. Mekanismenya pesan dari iframe dipercaya lalu payload HTML masuk DOM facebook.com, dirantai login CSRF karena nonce terikat user, lanjut ke Instagram dan account takeover. Bukti dampaknya rantai penuh sampai ambil alih akun, bukan alert di domain sendiri. Diterima karena kepercayaan postMessage ke pihak ketiga berubah jadi eksekusi di origin utama. Silangnya login CSRF dan account takeover, inti tembusnya client side injection.

Pola postMessage origin dipercaya plus config yang bisa diatur penyerang.

### 2. GitHub Private Pages, page_id masuk header Set-Cookie lalu script jalan

Platform HackerOne. Writeup 3 Apr 2021. Payout total 35.000 dolar AS, base 20.000 plus bonus CTF 15.000.
URL asli https://bugbounty.wiki/r/github-breaking-github-private-pages-for-35k

Posisi penyerang pengguna yang bisa mengatur parameter page_id pada private pages. Batas yang ditembus domain private pages dan nonce sesi korban. Mekanismenya page_id dirender ke header Set-Cookie, CRLF dan null byte membuat body script jalan di domain private pages, lalu dirantai nonce fixation dan cache poisoning. Bukti dampaknya script jalan di origin private pages korban dengan rantai lanjutan. Diterima karena header injection berubah jadi eksekusi client side di origin tepercaya. Silangnya header injection dan cache poisoning, inti tembusnya XSS.

Pola parameter dirender ke header tanpa encoding konteks.

### 3. Meta Instagram Spark AR, nama filter keluar dari atribut meta tag

Platform Meta direct. Tanggal disclosed tidak terbaca persis di sumber yang dibuka. Payout 25.000 dolar AS.
URL asli https://bugbounty.wiki/r/meta-facebook-25k-instagram-almost-xss-filter-link-facebook-bug-bounty

Posisi penyerang pembuat filter Spark AR. Batas yang ditembus halaman link filter Instagram dan Facebook. Mekanismenya nama filter masuk atribut content meta tag tanpa escape, quote menutup atribut, meta refresh mengarahkan korban, javascript URL dan charset switching dinilai Facebook bisa dieskalasi ke stored XSS. Bukti dampaknya injeksi atribut terbukti dan jalur eskalasi dinilai program. Diterima karena nama yang dibuat penyerang tampil ke user lain di origin tepercaya.

Pola nama objek masuk atribut HTML tanpa escape.

### 4. Google IDX Workstation, parentOrigin query tanpa validasi mencapai extension host

Platform Google VRP. Writeup 2 Jul 2025. Payout 22.500 dolar AS.
URL asli https://bugbounty.wiki/r/google-xss-in-google-idx-workstation

Posisi penyerang situs luar yang mengirim postMessage ke iframe extension host. Batas yang ditembus workstation korban dan token di dalamnya. Mekanismenya endpoint webWorkerExtensionHostIframe.html Code OSS menerima parentOrigin dari query tanpa validasi, postMessage penyerang mencapai extension host worker, worker memuat JavaScript penyerang. Bukti dampaknya potensi curi CSRF token dan buat personal access token ditunjukkan dari posisi worker. Diterima karena origin induk yang seharusnya jadi pagar justru bisa diatur penyerang.

Pola parentOrigin dari query dipercaya sebagai identitas pengirim.

### 5. PayPal signin, konten penyerang tampil di origin PayPal lewat cache

Platform HackerOne. Disclosed 7 Agu 2019. Payout 20.000 dolar AS.
URL asli https://bugbounty.wiki/r/paypal-bypass-for-488147-enables-stored-xss-on-https-paypal-com-signin-again

Posisi penyerang pihak luar ke permukaan PayPal. Batas yang ditembus halaman signin paypal.com dan sesi user sah. Mekanismenya bypass report sebelumnya memakai request smuggling yang mengubah page request jadi cached redirect, sehingga user sah menerima konten penyerang termasuk di signin. Bukti dampaknya stored XSS di halaman login utama menurut ringkasan program. Diterima karena konten penyerang tampil di origin paling sensitif tanpa korban membuka link payload. Silangnya request smuggling dan cache poisoning, inti tembusnya konten client side di origin korban.

Pola cache poisoning mengubah reflected jadi stored di origin korban.

### 6. Microsoft Edge Translator, teks halaman diterjemahkan jadi script di origin mana pun

Platform Microsoft MSRC. Dilaporkan 3 Jun 2021, bounty 17 Jun 2021. Payout 20.000 dolar AS.
URL asli https://blog.cyberxplore.com/how-we-are-able-to-hack-any-company-by-sending-message-20000-bounty-cve-2021-34506/

Posisi penyerang pembuat halaman, profil, review, email, atau pesan berisi payload dalam teks bahasa lain. Batas yang ditembus same origin policy browser korban di situs mana pun yang diterjemahkan Edge. Mekanismenya translator bawaan Edge mengambil tag HTML dari teks tanpa sanitasi lalu menjalankannya saat halaman diterjemahkan. Bukti dampaknya payload jalan di konteks Facebook, Google, dan YouTube pada PoC peneliti, CVE-2021-34506. Diterima karena fitur browser mengubah teks aman di situs asal jadi script di origin korban.

Pola universal XSS dari fitur client yang memproses ulang DOM.

### 7. GitLab DesignReferenceFilter, nama file design jadi attribute injection di markdown

Platform HackerOne. Disclosed 18 Okt 2021. Payout 16.000 dolar AS.
URL asli https://bugbounty.wiki/r/gitlab-stored-xss-in-markdown-via-the-designreferencefilter-1212067

Posisi penyerang pengguna GitLab yang mengunggah design dengan nama file berisi quote. Batas yang ditembus sesi user yang membaca markdown proyek. Mekanismenya quote lolos lewat filename encoded, URL design diinterpolasi mentah ke href markdown, attribute injection dirantai ReferenceRedactor dan JSONP CSP bypass. Bukti dampaknya stored XSS critical CVSS 9.6 menurut report. Diterima karena renderer markdown dan CSP sama sama dilewati, payload tersimpan dan jalan ke pembaca lain.

Pola nama file masuk href renderer tanpa encoding atribut.

### 8. GitLab Kroki diagram, lang parent pre masuk img tag tanpa escape

Platform HackerOne. Disclosed 2 Jun 2023. Payout 13.950 dolar AS.
URL asli https://bugbounty.wiki/r/gitlab-stored-xss-via-kroki-diagram

Posisi penyerang pengguna GitLab pada instance dengan Kroki aktif. Batas yang ditembus sesi pembaca markdown. Mekanismenya selector menerima lang valid di code, ekstraksi mengambil lang parent pre yang bebas, nilai itu masuk string img tag tanpa escape, attribute injection onerror, CSP bypass lewat data-diff-for-path dan jQuery. Bukti dampaknya stored XSS jalan ke user lain walau prasyarat Kroki aktif di self hosted. Diterima karena validasi dan ekstraksi membaca field berbeda.

Pola validator dan renderer membaca field yang berbeda.

### 9. GitLab Customer Relations, nama kontak dirender mentah di popup quick commands

Platform HackerOne. Disclosed 16 Nov 2022. Payout 13.950 dolar AS.
URL asli https://bugbounty.wiki/r/gitlab-new-add-contacts-remove-contacts-quick-commands-susseptible-to-xss-fro-1578400

Posisi penyerang pengguna yang bisa membuat kontak dengan first name dan last name berisi payload. Batas yang ditembus sesi user yang membuka popup add_contacts dan remove_contacts. Mekanismenya nama kontak dirender tanpa escape di popup quick commands. Bukti dampaknya stored XSS jalan saat user lain membuka popup. Diterima karena field nama yang terlihat sepele dirender sebagai HTML ke user lain.

Pola nama kontak dan profil dirender mentah ke user lain.

### 10. Microsoft Azure Front Door, desync membuat error page platform jadi XSS lintas user

Platform Microsoft MSRC. Dilaporkan 4 Jul 2025, bounty 28 Agu 2025. Payout 10.000 dolar AS.
URL asli https://malicious.group/smuggling-through-the-front-door-achieving-0-click-xss-with-cache-poisoning/

Posisi penyerang pihak luar yang mengirim request malformed ke hostname di belakang Azure Front Door. Batas yang ditembus origin situs pelanggan dan browser user berikutnya. Mekanismenya edge dan komponen downstream beda membaca batas request, Host hasil smuggling dipakai template error Azure tanpa escape, respons 400 beracun terkirim ke request bersih user lain. Bukti dampaknya klien bersih dari jaringan lain menerima halaman berisi payload dan script jalan di origin korban, MSRC case 99278 VULN-157984. Diterima karena bukan self reflection, melainkan poisoned response lintas user tanpa klik link payload. Silangnya request smuggling dan cache poisoning, inti tembusnya XSS di origin korban.

Pola error page platform plus desync sama dengan stored XSS tanpa database.

### 11. Google Gmail AMP for Email, parser CSS membuka style lalu meta refresh

Platform Google VRP. Dilaporkan Jan 2023, writeup 9 Jun 2023. Payout 6.000 dolar AS.
URL asli https://asdqw3.medium.com/xss-in-gmail-dynamic-email-amp-for-email-3872d6052a0d

Posisi penyerang pengirim email AMP. Batas yang ditembus konteks Gmail penerima. Mekanismenya parser AMP Gmail menafsirkan penutup style tanpa bracket penutup, parser membuatkan closing tag, lalu meta refresh data URL berisi script bisa disuntikkan. Bukti dampaknya injeksi meta terbukti di Gmail, script akhir tertahan CSP ketat menurut peneliti, tetapi Google tetap membayar 5.000 plus bonus 1.000. Diterima karena parser email dan parser browser beda membaca batas style.

Pola parser differential di format email kaya.

### 12. Microsoft Teams, alt sticker jadi HTML lalu Angular lama melewati CSP

Platform Microsoft MSRC. Dilaporkan ulang 25 Feb 2022, bounty 8 Mar 2022. Payout 6.000 dolar AS.
URL asli https://medium.com/@numanturle/microsoft-teams-stored-xss-bypass-csp-8b4a7f5fccbf

Posisi penyerang pengguna Teams yang mengirim sticker ke user atau channel lain. Batas yang ditembus sesi Teams penerima dan CSP Teams. Mekanismenya nilai alt sticker diinterpretasikan sebagai HTML di popup, payload standar tertahan CSP, lalu script Angular lama yang diizinkan CSP dimuat lewat iframe srcdoc dan template injection menjalankannya. Bukti dampaknya alert jalan di Teams penerima sesudah interaksi klik sticker. Diterima karena HTML injection saja tidak berhenti, ada bypass CSP yang bekerja.

Pola HTML injection plus gadget script yang diizinkan CSP.

### 13. Shopify rich text editor, payload tersimpan jalan di admin collections

Platform HackerOne. Disclosed 1 Des 2022. Payout 5.300 dolar AS.
URL asli https://hackerone.com/reports/1147433

Posisi penyerang merchant atau pihak yang bisa menempel deskripsi produk jahat. Batas yang ditembus admin Shopify user lain. Mekanismenya payload langsung di HTML editor tersimpan dan jalan pada page load berikutnya di admin product collections. Bukti dampaknya eksekusi di admin, bukan storefront atau preview. Diterima karena editor yang boleh HTML di satu konteks bocor ke konteks admin yang tidak boleh.

Pola rich text editor bocor dari konteks boleh HTML ke admin.

### 14. Google Public Data Explorer, nama dataset CDATA dirender di google.com

Platform Google VRP. Dilaporkan Jan 2018. Payout bagian XSS 5.000 dolar AS.
URL asli https://bugbounty.wiki/r/google-stored-xss-and-ssrf-in-google-using-the-dataset-publishing-language

Posisi penyerang penerbit dataset publik. Batas yang ditembus origin www.google.com pembaca dataset. Mekanismenya metadata nama dataset dalam CDATA dirender tanpa encoding kontekstual saat dataset dibagikan publik. Bukti dampaknya stored XSS di domain Google utama. Diterima karena metadata penerbit tampil sebagai HTML ke pembaca lain. Report sama juga punya bagian SSRF 13.337 dolar AS, bagian itu tidak dihitung di kelas ini.

Pola metadata publik dirender tanpa encoding konteks.

### 15. Google Maps My Maps, nama peta keluar CDATA KML jadi SVG payload

Platform Google VRP. Dilaporkan 23 Apr 2019, reward 7 Mei 2019. Payout 5.000 dolar AS.
URL asli https://bugbounty.wiki/r/google-xss-fix-bypass-10000-bounty-in-google-maps

Posisi penyerang pembuat peta My Maps. Batas yang ditembus file ekspor KML yang dibuka korban. Mekanismenya nama peta masuk CDATA XML KML, urutan penutup CDATA dari penyerang keluar konteks, SVG payload jalan. Bukti dampaknya script jalan dari file ekspor hasil fitur resmi. Diterima karena ekspor dokumen membawa payload keluar dari aplikasi asal.

Pola nama objek keluar konteks CDATA di file ekspor.

### 16. Google Maps My Maps, bypass fix CDATA dengan dua penutup

Platform Google VRP. Dilaporkan 7 Jun 2019, reward kedua 18 Jun 2019. Payout 5.000 dolar AS.
URL asli https://bugbounty.wiki/r/google-xss-fix-bypass-10000-bounty-in-google-maps

Posisi penyerang pembuat peta yang sama seperti report sebelumnya. Batas yang ditembus file ekspor KML sesudah fix pertama. Mekanismenya fix hanya menambah lapisan CDATA, dua urutan penutup CDATA melewatinya. Bukti dampaknya payload yang sama jalan lagi sesudah patch, payout terpisah terbaca. Diterima karena incomplete fix terbukti dengan report dan reward kedua.

Pola fix menambah lapisan encoding, bukan menutup konteksnya.

### 17. TikTok Pangle, parameter redirect dipantulkan tanpa encoding

Platform HackerOne. Disclosed 5 Apr 2024. Payout 5.000 dolar AS.
URL asli https://hackerone.com/reports/2352968

Posisi penyerang pembuat link Pangle. Batas yang ditembus browser user yang membuka link di origin TikTok. Mekanismenya parameter redirect dipantulkan tanpa HTML escaping atau output encoding, payload JavaScript kembali dan jalan. Bukti dampaknya reflected XSS di permukaan iklan TikTok menurut ringkasan program. Diterima karena parameter redirect yang terlihat jinak ternyata sink HTML.

Pola parameter redirect adalah sink reflected.

### 18. Google Cloud Shell, postMessage opener mencapai webview Theia

Platform Google VRP. Writeup 30 Des 2021. Payout 5.000 dolar AS.
URL asli https://ndevtk.github.io/writeups/2021/12/30/cloud-shell-xss/

Posisi penyerang situs luar yang membuka Cloud Shell korban sebagai opener. Batas yang ditembus IDE Cloud Shell dan akses terminal korban. Mekanismenya parameter opencloudcodewelcome membuka webview otomatis, opener mengirim postMessage berisi HTML dengan allowScripts, webview tidak terisolasi origin unik dan bisa request akses GCP API serta jalan di terminal lewat pesan. Bukti dampaknya script jalan di webview IDE korban. Diterima karena webview yang seharusnya sandbox menerima pesan dari opener mana pun.

Pola webview IDE menerima postMessage tanpa cek pengirim.

### 19. Google Docs, script gadgets melewati sanitizer dokumen

Platform Google VRP. Entri daftar writeup 31 Jul 2020. Payout 4.133,7 dolar AS.
URL asli https://github.com/rhackrexplorer/awesome-google-vrp-writeups/blob/HEAD/README.md

Posisi penyerang pembuat dokumen Google Docs. Batas yang ditembus sesi pembaca dokumen. Mekanismenya gadget script yang sudah ada di halaman Docs dipakai ulang untuk menjalankan payload yang lolos sanitizer dokumen, menurut judul dan entri daftar writeup yang dibuka. Bukti dampaknya XSS di Google Docs dengan payout jelas di daftar. Diterima karena sanitizer kalah oleh gadget first party, bukan payload mentah. Catatan apa adanya, sumber yang dibuka adalah entri daftar writeup resmi komunitas Google VRP, videonya tidak ditranskrip di sesi ini.

Pola sanitizer kalah oleh script gadget first party.

### 20. Uber lioncityrentals, plugin Formidable Forms reflected XSS dan data form terbuka

Platform HackerOne. Disclosed 30 Apr 2020. Payout total 4.000 dolar AS, 500 plus 3.500.
URL asli https://hackerone.com/reports/340431

Posisi penyerang pihak luar ke microsite WordPress Uber Singapore. Batas yang ditembus pengunjung microsite dan data form ribuan user. Mekanismenya plugin Formidable Forms versi rentan punya reflected XSS dan mengekspos data form sensitif termasuk pembayaran. Bukti dampaknya XSS plus paparan PII besar menurut ringkasan program dan peneliti. Diterima karena microsite lupa dirawat membawa data produksi. Silangnya info disclosure data pembayaran, inti client side plugin rentan.

Pola microsite dan plugin lama di scope program besar.

### 21. Trello Teams integration, contentUrl javascript masuk iframe trello.com

Platform Bugcrowd. Disclosed 26 Jul 2023 di halaman program bugbounty.wiki. Payout 3.600 dolar AS.
URL asli https://bugcrowd.com/disclosures/81d71c8d-952e-450c-82d9-f7ef8cfd7fe5/account-takeover-at-https-trello-com

Posisi penyerang pembuat link integrasi Teams Trello. Batas yang ditembus akun Trello korban dan workspace tempat korban admin. Mekanismenya parameter contentUrl dimasukkan ke src iframe tanpa validasi skema, javascript URL berisi script jalan di konteks trello.com dan mencuri cookie. Bukti dampaknya cookie korban terkirim ke server penyerang lalu dipakai membaca detail akun dan token. Diterima karena satu klik link cukup untuk session hijacking. Halaman program juga mendaftar writeup Butler cross iframe XSS 3.600 dolar AS, itu tidak dihitung terpisah karena bisa report yang sama atau daftar ganda, yang dihitung disclosure Bugcrowd ini.

Pola contentUrl iframe tanpa allowlist skema.

### 22. Google idx.google.com, debugger proxy dan service worker mencuri token workstation

Platform Google VRP. Writeup 1 Agu 2024. Payout 3.133,7 dolar AS.
URL asli https://ndevtk.github.io/writeups/2024/08/01/projectidx/

Posisi penyerang situs luar yang tahu ID workstation korban. Batas yang ditembus IDE dan sesi workstation korban. Mekanismenya debugger proxy menerima URL pilihan penyerang, service worker dipasang di origin workstation, redirect login berikutnya bocor lewat fetch event, token dipakai masuk IDE. Bukti dampaknya WorkstationJwt bocor dan peneliti masuk IDE korban. Diterima karena proxy debugger mengubah link luar jadi penguasaan workstation. Silangnya token theft, inti client side injection dan service worker.

Pola proxy debugger plus service worker di origin tepercaya.

### 23. Google Analytics, blind XSS jalan di admin panel

Platform Google VRP. Writeup 8 Jan 2021. Payout 3.133,7 dolar AS.
URL asli https://ashketchum.medium.com/blind-xss-in-google-analytics-admin-panel-3133-70-2185d1cce82a

Posisi penyerang pengguna Google Analytics yang menanam payload stored. Batas yang ditembus admin panel internal Google. Mekanismenya input tersimpan dieksekusi di aplikasi lain tempat admin meninjau data, callback blind membuktikan eksekusi. Bukti dampaknya payload jalan di admin panel, bukan di akun penyerang sendiri. Diterima karena blind callback berasal dari permukaan internal yang lebih berkuasa.

Pola blind stored XSS ke panel admin.

### 24. Google blind XSS lewat dork, payload tersimpan jalan ke peninjau

Platform Google VRP. Entri daftar writeup 11 Mar 2021. Payout 3.133,7 dolar AS.
URL asli https://github.com/rhackrexplorer/awesome-google-vrp-writeups/blob/HEAD/README.md

Posisi penyerang pihak luar yang menemukan permukaan Google lewat dork lalu menanam payload. Batas yang ditembus peninjau atau admin yang membuka data tersimpan. Mekanismenya blind XSS menurut judul entri daftar, callback membuktikan eksekusi di sisi peninjau. Bukti dampaknya payout Google VRP jelas di daftar yang dibuka. Diterima sebagai blind XSS berdampak, bukan alert sendiri. Catatan apa adanya, halaman writeup aslinya rusak saat dibuka, jadi mekanisme rinci tidak dikarang dan sumber hitungnya entri daftar.

Pola blind XSS permukaan publik ke peninjau internal.

### 25. Google Cloud Theia notebooks, XSS memakai postMessage

Platform Google VRP. Entri daftar writeup 15 Jan 2023. Payout 3.133,7 dolar AS.
URL asli https://github.com/rhackrexplorer/awesome-google-vrp-writeups/blob/HEAD/README.md

Posisi penyerang pengirim postMessage ke notebook Theia korban. Batas yang ditembus sesi notebook Google Cloud korban. Mekanismenya postMessage dipakai mencapai sink XSS di Theia notebooks menurut judul entri daftar. Bukti dampaknya payout jelas dan kelasnya dinyatakan Google VRP di judul entri. Diterima karena pesan antar origin mencapai eksekusi di IDE korban. Catatan apa adanya, writeup aslinya 404 saat dibuka, jadi detail sink tidak dikarang dan sumber hitungnya entri daftar.

Pola postMessage ke IDE notebook.

### 26. Shopify staff name, blind stored XSS jalan di internal tool

Platform HackerOne. Disclosed 18 Agu 2020. Payout 3.000 dolar AS.
URL asli https://hackerone.com/reports/948929

Posisi penyerang pemilik toko yang menambah staff account dengan first name dan last name berisi script eksternal. Batas yang ditembus internal tool Shopify dan data merchant. Mekanismenya nama staff tersimpan lalu dirender mentah saat data toko ditinjau internal, XSS Hunter callback membuktikan eksekusi, sempat jalan juga di origin localhost internal. Bukti dampaknya program menyebut akses baca subset data merchant lewat internal tool, payout di atas rata rata kategori stored XSS. Diterima karena nama staff toko kecil mencapai permukaan internal platform. Program juga mengingatkan kontak support soal bounty dilarang, jadi jalur blind ke support bukan jalan pintas yang aman.

Pola nama staff blind ke internal tool platform.

### 27. Microsoft Bing, metadata video hasil crawl jadi persistent XSS

Platform Microsoft MSRC. Dilaporkan 8 Jul 2024, bounty 6 Agu 2024. Payout 3.000 dolar AS.
URL asli https://infosecwriteups.com/persistent-xss-vulnerability-on-microsoft-bings-video-indexing-system-a46db992ac7b

Posisi penyerang pemilik video di situs luar yang diindeks Bingbot. Batas yang ditembus origin bing.com pengunjung hasil video. Mekanismenya judul, deskripsi, dan nama pemilik video diambil Bingbot tanpa sanitasi, disimpan di index, endpoint vdasync mengembalikan JSON dengan content type text/html sehingga script di metadata jalan. Bukti dampaknya payload di nama pemilik video VK jalan saat detail video dibuka dari Bing. Diterima karena konten pihak ketiga yang diindeks berubah jadi script di origin mesin pencari.

Pola metadata hasil crawl plus content type salah.

### 28. Microsoft Forms, parameter id reflected XSS di forms.office.com

Platform Microsoft MSRC. Writeup 22 Jan 2023. Payout 3.000 dolar AS menurut judul dan daftar MSRC.
URL asli https://infosecwriteups.com/reflected-xss-leads-to-3-000-bug-bounty-rewards-from-microsoft-forms-efe34fc6b261

Posisi penyerang pembuat link form. Batas yang ditembus sesi Microsoft korban yang membuka link. Mekanismenya parameter id di ResponsePage.aspx dipantulkan tanpa validasi, payload menutup script lalu membuka script baru. Bukti dampaknya alert jalan di forms.office.com dari link pilihan penyerang. Diterima karena reflected di domain Office tepercaya dengan sesi login korban.

Pola parameter id form adalah sink reflected.

### 29. Microsoft Outlook iOS, body email HTML jadi stored XSS

Platform Microsoft MSRC. Writeup 28 Mei 2020. Payout 3.000 dolar AS.
URL asli https://medium.com/kminthein/ios-outlook-stored-xss-write-up-ce34d7da192b

Posisi penyerang pengirim email HTML mentah lewat script SMTP sendiri. Batas yang ditembus mailbox Outlook dan Office365 penerima. Mekanismenya body email berisi img onerror tidak disanitasi cukup di client Outlook iOS, payload jalan saat email dibuka. Bukti dampaknya stored XSS di mailbox penerima dan Office365 disebut ikut terdampak. Diterima karena pengirim luar mencapai script di client email korban tanpa korban memasang apa pun.

Pola body email mentah dirender client tanpa sanitasi cukup.

### 30. TikTok Ads, parameter settings DOM XSS

Platform HackerOne. Disclosed 20 Jul 2022. Payout 2.500 dolar AS.
URL asli https://hackerone.com/reports/1549451

Posisi penyerang pembuat link ads.tiktok.com. Batas yang ditembus sesi pengiklan korban. Mekanismenya parameter settings dipantulkan tanpa HTML escaping atau output encoding di endpoint ads. Bukti dampaknya DOM XSS jalan di origin ads TikTok menurut ringkasan program. Diterima karena permukaan ads membawa sesi dan data kampanye korban.

Pola parameter settings DOM sink di permukaan ads.

### 31. Shopify customer registration, nama HTML dipantulkan di form error

Platform HackerOne. Disclosed 12 Mar 2019. Payout 1.500 dolar AS.
URL asli https://hackerone.com/reports/470206

Posisi penyerang pihak luar yang memaksa POST registrasi ke browser korban. Batas yang ditembus sesi staff Shopify bila staff yang membuka. Mekanismenya first name dan last name berisi HTML dipantulkan tanpa escape pada form error registrasi, tanpa CSRF protection jadi POST reflected XSS bisa dipaksakan, captcha hanya mitigasi parsial. Bukti dampaknya payload jalan di origin toko dengan skenario staff. Diterima karena reflected POST tanpa CSRF token bisa dikirim lintas situs.

Pola reflected POST form error tanpa CSRF protection.

### 32. 8x8 payment info, field ipAddress diubah jadi stored XSS text/html

Platform HackerOne. Disclosed 30 Okt 2023. Payout 1.337 dolar AS.
URL asli https://hackerone.com/reports/2078490

Posisi penyerang pengguna yang bisa memodifikasi data pembayaran tersimpan. Batas yang ditembus user yang membuka receipt pembayaran. Mekanismenya field ipAddress diganti payload svg lewat endpoint patch, endpoint paymentInfoById mengembalikan data dengan content type text/html sehingga payload jalan. Bukti dampaknya script jalan saat URL receipt dibuka, program menambah access control dan sanitasi. Diterima walau receipt diidentifikasi hash acak 32 karakter, karena field yang seharusnya IP bisa jadi HTML aktif. Silangnya access control field, inti stored XSS.

Pola field non HTML disimpan lalu disajikan text/html.

### 33. Shopify rich text editor, bypass sanitizer jalan di admin products

Platform HackerOne. Disclosed 15 Sep 2020. Payout 1.000 dolar AS.
URL asli https://hackerone.com/reports/978125

Posisi penyerang merchant yang mengedit produk dan koleksi. Batas yang ditembus admin products Shopify. Mekanismenya bypass sanitizer HTML editor produk dan koleksi, payload jalan di admin products bukan shopifypreview.com. Bukti dampaknya eksekusi di admin terbukti, program menyebut eksploitasi ke staff lain sulit dan mendekati self XSS sehingga nominal rendah. Diterima karena konteks eksekusinya admin, bukan storefront yang memang boleh HTML.

Pola bypass sanitizer editor, harga turun bila skenario staff lemah.

### 34. Shopify Discounts, nama produk tanpa escape di komentar discount code

Platform HackerOne. Disclosed 27 Jun 2019. Payout total 1.000 dolar AS.
URL asli https://hackerone.com/reports/618031

Posisi penyerang staff toko dengan izin discounts yang membuat produk bernama payload. Batas yang ditembus admin toko di luar rich text dan theme editor. Mekanismenya perubahan discount timelines membuat nama produk tidak lagi diescape, produk payload dirujuk di komentar discount code lalu script jalan. Bukti dampaknya stored XSS di admin toko, program membayar 500 awal plus 500 akhir. Diterima karena eksekusi di luar editor yang memang boleh HTML, nominal dibatasi prasyarat izin discounts.

Pola nama produk dirender mentah di fitur admin baru.

### 35. SpaceXSI reports, stored XSS high di permukaan reports

Platform HackerOne. Disclosed 1 Apr 2019. Payout 700 dolar AS.
URL asli https://hackerone.com/reports/485748

Posisi penyerang pengguna yang bisa menyimpan konten di reports. Batas yang ditembus user lain yang membuka reports. Mekanismenya stored XSS menurut weakness report, detail payload tidak tampil di halaman disclosed yang dibuka. Bukti dampaknya severity High dan bounty jelas, ada duplikat report lain yang menandakan permukaan yang sama diburu. Diterima sebagai stored XSS berbayar, mekanisme rinci tidak dikarang karena halaman disclosed hanya metadata.

Pola stored XSS permukaan reports.

### 36. Shopify postMessage remoteRedirect, location javascript dieval

Platform HackerOne. Disclosed 15 Sep 2019. Payout 500 dolar AS.
URL asli https://hackerone.com/reports/646505

Posisi penyerang halaman theme atau aplikasi yang membuka window Shopify. Batas yang ditembus sesi admin Shopify korban. Mekanismenya aplikasi apple business chat dan theme code membuka window lalu postMessage Shopify.API.remoteRedirect dengan location javascript yang dieval, href javascript pada Bar initialize juga tidak cek protokol. Bukti dampaknya klaim curi session dan tambah admin dari konteks Shopify. Diterima karena API postMessage resmi menerima skema javascript.

Pola API redirect postMessage tanpa allowlist skema.

### 37. Slack auth generate, parameter u reflected XSS

Platform HackerOne. Disclosed 19 Mei 2014. Payout 500 dolar AS.
URL asli https://hackerone.com/reports/2777

Posisi penyerang pihak yang memodifikasi request langkah password auth.slack.com. Batas yang ditembus browser korban di origin auth Slack. Mekanismenya parameter u diganti payload img onerror, respons tidak meng-escape karakter khusus, script jalan. Bukti dampaknya reflected XSS di permukaan auth. Diterima walau report lama dan langkahnya butuh intercept request, karena origin auth adalah batas sensitif.

Pola parameter langkah auth dipantulkan mentah.

### 38. Nextcloud error pages, pesan error tanpa escape, CSP menahan modern browser

Platform HackerOne. Disclosed 15 Mei 2017. Payout 450 dolar AS.
URL asli https://hackerone.com/reports/216812

Posisi penyerang pembuat link error Nextcloud. Batas yang ditembus user login yang membuka link. Mekanismenya escaping pesan error tidak cukup di beberapa komponen, HTML injection bisa meniru login screen atau jadi XSS, CSP ketat mencegah eksploitasi di browser modern. Bukti dampaknya advisory NC-SA-2017-008 dan CVE-2017-0891, program membayar lebih rendah karena CSP membatasi eksploitasi. Diterima karena root cause escaping error nyata, harga mencerminkan mitigasi CSP.

Pola error message sink, CSP menurunkan harga bukan menghapus bug.

### 39. Clario MacKeeper landing, parameter tracking reflected XSS

Platform HackerOne. Disclosed 17 Mei 2020. Payout 50 dolar AS.
URL asli https://hackerone.com/reports/790115

Posisi penyerang pembuat link landing mackeeperapp. Batas yang ditembus browser pengunjung landing. Mekanismenya banyak parameter tracking seperti affid dan utm dipantulkan, payload menutup script lalu membuka script alert. Bukti dampaknya reflected XSS jalan di subdomain aplikasi. Diterima dengan nominal kecil karena permukaan landing dampaknya rendah.

Pola parameter tracking landing page dipantulkan mentah.

## Tidak dihitung dan tersaring

Apple webcam UXSS 100.500 dolar AS adalah total empat bug, bukan satu report XSS, jadi tidak dihitung. WordPress plugin 30.000 dolar AS total 8 CVE, tidak dihitung sebagai satu report. Meta Facebook DOM XSS 20.000 dolar AS halaman wikinya hanya metadata payout dan link original, mekanisme tidak terbaca, jadi tidak dihitung dan tidak jadi bukti kartu. Trello writeup Butler cross iframe XSS 3.600 dolar AS tidak dihitung terpisah dari disclosure Trello Bugcrowd karena risiko daftar ganda. Google CCAI XSS 1.837 dolar AS ternyata VRP grant 500 ditambah 1.337 dan program menyatakan tidak bisa memberi kompensasi moneter untuk error CCAI di bawah grant, jadi bukan bounty report. Google Theia dan blind dork dihitung dari entri daftar karena payout dan kelasnya terbaca, writeup aslinya 404 dan rusak, detailnya tidak dikarang. Google Hunting postMessage 6.267,4 dolar AS tidak dihitung karena terlihat riset beberapa temuan, bukan satu report yang jelas. Google Cloud Shell few bugs 20.000 dan Hacking Gemini 20.000 tidak dihitung karena judulnya total beberapa bug atau rantai multi layer. Intigriti challenge XSS bukan report program berbayar. Report individual berbayar Intigriti dan YesWeHack tidak ketemu nominal plus program yang terbaca sesudah pencarian berulang, jadi keduanya 0 di daftar inti dan hanya masuk lewat kebijakan di file negatif. Bugcrowd workforce management dua stored XSS P2 programnya diredaksi dan nominal tidak terbaca. USGS reflected XSS Bugcrowd hanya Hall of Fame tanpa nominal. Reflected XSS target.com 250 euro program dan platformnya tidak jelas dari snippet. Azure Storage Explorer stored XSS bounty ada tetapi nominal tidak terbaca. Google Books stored XSS, ApatchMe Airflow stored XSS, Gmail DOM XSS nominalnya tanda tanya di daftar. Microsoft FabriXss, DOM postMessage Bing, Azure postMessage nominalnya tanda tanya di daftar MSRC. Rockstar DOM dan template injection bounty ada nominal tidak terbaca, reflected double encoding halamannya kena rate limit. Waze file upload 100 dolar AS kelas utamanya file upload dan payload XSS tidak dideskripsikan, jadi tidak dihitung di kelas ini. Tesla windshield XSS, PayPal and credit card, Ethereum, dan bank XSS dari daftar payout tertinggi tidak dihitung karena mekanisme atau programnya belum terverifikasi individual di sesi ini.
