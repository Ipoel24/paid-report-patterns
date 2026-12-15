# Riset report file upload dan path traversal berbayar, 15 Des 2026

## Angka dulu

Total yang dihitung 35 report berbayar nominal jelas. Program bernama 18, yaitu Meta, GitLab, npm, Google, Atlassian, Microsoft, Asana, Mozilla, PortSwigger, Internet Bug Bounty, Valve, Starbucks, Aiven, Slack, Synology, Linktree, Reddit, dan Nextcloud. Tujuh report lain programnya tidak diungkap atau diredaksi pada sumber yang dibaca, jadi tidak ditambah ke hitungan program bernama.

Sebaran platformnya HackerOne 18, Google VRP 4, Meta direct 2, Bugcrowd 2, Microsoft 1, program privat GitHub untuk npm 1, Synack 1, Synology direct 1, dan platform tidak terbaca pada writeup 5. Intigriti dan YesWeHack dicari khusus karena sesi sebelumnya bias HackerOne, tetapi tidak ditemukan report individual kelas ini yang program dan nominalnya terbaca dari sumber yang dibuka. Keduanya tetap muncul kuat di file negatif lewat kebijakan dan vonis informative serta duplikat. Bugcrowd menghasilkan Atlassian dan Asana. Direct maintainer atau direct program menghasilkan Meta, Synology, dan npm lewat program privat GitHub.

Pintu masuknya bugbounty.wiki. Halaman kelas file upload mencatat 866 report disclosed dan halaman kelas path traversal mencatat 3.828 report disclosed saat dibuka 15 Des 2026. Daftar payout dipakai hanya untuk memilih kandidat. Report hanya dihitung sesudah halaman individunya dibuka dan nominal serta mekanismenya terbaca.

Batas kelas yang dipakai sederhana. Upload yang berujung RCE tetap di sini bila mekanisme utamanya bypass upload, dan silang RCE disebut. Traversal yang membaca file sensitif tetap di sini, dan silang info disclosure disebut bila perlu. Report yang kelas utamanya RCE murni tanpa bypass upload atau traversal tidak dimasukkan. Writeup yang berisi beberapa temuan dihitung satu entri bila sumbernya satu writeup, supaya angka tidak digembungkan.

## Daftar inti

### 1. Meta Messenger Windows, nama attachment menulis DLL keluar folder

Platform Meta direct. Payout 111.750 dolar AS.
URL asli https://bugbounty.wiki/r/meta-remote-code-execution-in-facebook-messenger

Penyerang mengirim attachment chat terenkripsi dengan nama berisi urutan traversal terenkode persen. Klien menulis file keluar folder attachment ke folder aplikasi lain sebagai DLL, lalu DLL itu dieksekusi saat aplikasi tersebut jalan. Batas yang ditembus adalah folder unduhan attachment ke lokasi kode aplikasi korban. Prasyaratnya bisa mengirim pesan ke korban dan korban memakai aplikasi tujuan. Silang RCE.
Pola nama file dari pihak lain menentukan lokasi tulis.

### 2. GitLab bulk imports, symlink arsip diikuti importer

Platform HackerOne. Disclosed 21 Mar 2022. Payout 29.000 dolar AS.
URL asli https://bugbounty.wiki/r/gitlab-arbitrary-file-read-via-the-bulk-imports-uploadspipeline-1439593

Arsip tar pada bulk import tidak membuang symlink. Symlink ke file sistem dan file secrets diikuti importer, lalu isinya terupload ke grup penyerang. Penyerang cukup punya kemampuan import. Batasnya dari arsip buatan pengguna ke file server dan kredensial instance. Silang info disclosure kredensial.
Pola arsip dan import mengikuti symlink.

### 3. GitLab UploadsRewriter, traversal pada nama file markdown

Platform HackerOne. Disclosed 27 Apr 2020. Payout 20.000 dolar AS.
URL asli https://bugbounty.wiki/r/gitlab-arbitrary-file-read-via-the-uploadsrewriter-when-moving-and-issue

Saat issue dipindah, regex markdown mengunci secret tetapi membiarkan bagian nama file bebas. Traversal pada nama file membuat file server disalin ke proyek tujuan yang bisa dibaca penyerang. Batasnya dari referensi upload proyek asal ke file di luar folder upload.
Pola traversal membaca file server.

### 4. GitLab project import, arsip import membaca file server

Platform HackerOne. Disclosed 24 May 2021. Payout 16.000 dolar AS.
URL asli https://bugbounty.wiki/r/gitlab-arbitrary-file-read-during-project-import

Validator skema JSON dan jalur buka URI disalahgunakan lewat arsip import untuk membaca sebagian file server, termasuk info koneksi database produksi. Penyerang memakai fitur import proyek biasa. Silang SSRF dan info disclosure, mekanisme yang dihitung di sini adalah pembacaan file lewat import.
Pola import membaca file di luar arsip.

### 5. npm dan node tar, ekstraksi tarball menulis keluar folder

Platform program privat GitHub untuk npm CLI. Payout total judul 15.000 dolar AS, dihitung satu entri writeup.
URL asli https://bugbounty.wiki/r/writeups-5-rces-in-npm-for-15-000

Satu writeup memuat beberapa CVE dan payout terpisah. Mekanismenya ekstraksi tarball menulis keluar folder lewat pembuangan path absolut yang cacat, desinkronisasi cache direktori yang melewatkan cek symlink, dan normalisasi Unicode. Serangan tetap jalan walau script install dimatikan. Batasnya dari paket yang diinstall ke file di luar folder proyek. Silang RCE.
Pola ekstraksi arsip dan symlink.

### 6. Google Springboard, panel debug membaca file produksi

Platform Google VRP. Payout 13.337 dolar AS.
URL asli https://bugbounty.wiki/r/google-write-up-google-bug-bounty-lfi-on-production-servers-in-springboard-go

Panel debug terekspos tanpa autentikasi dan parameter file membaca file environ proses serta versi kernel di server produksi. Bypass otorisasi saja awalnya dinilai tidak layak reward. Nilai naik sesudah pembacaan file lokal terbukti. Silang info disclosure.
Pola traversal membaca file sensitif.

### 7. GitLab Maven package registry, nama paket dan file menulis authorized keys

Platform HackerOne. Disclosed 7 Jun 2022. Payout 12.000 dolar AS.
URL asli https://bugbounty.wiki/r/gitlab-path-traversal-to-rce-733072

Pengguna login dengan token API dan proyek sendiri mengirim upload Maven dengan slash dan titik terenkode pada nama paket serta nama file. Path hasil gabungan keluar folder package dan menulis kunci publik penyerang ke file authorized keys pengguna git, lalu login SSH terbukti. Silang RCE.
Pola metadata menentukan lokasi tulis.

### 8. GitLab NuGet package registry, field version menentukan lokasi file

Platform HackerOne. Disclosed 7 Jun 2022. Payout 12.000 dolar AS.
URL asli https://bugbounty.wiki/r/gitlab-path-traversal-in-nuget-package-registry-822262

Field version pada nuspec berisi traversal dan digabung menjadi nama file paket di lokasi arbitrer. Rantai race pada Gitaly dipakai membaca secret shell GitLab. Penyerang memakai akses package registry proyek. Silang info disclosure kredensial.
Pola metadata menentukan lokasi tulis.

### 9. Atlassian Jira Service Desk, traversal URL portal customer ke portal admin

Platform Bugcrowd. Payout 11.000 dolar AS, terdiri bounty 10.000 dan bonus 1.000 untuk berhenti menguji.
URL asli https://bugbounty.wiki/r/atlassian-analysis-of-cve-2019-14994-jira-service-desk-path-traversal-leads-to-m

Sesi customer portal memakai traversal pada path URL untuk mencapai portal admin dan endpoint export issue. Batasnya dari peran customer ke fungsi dan data admin. Silang access control dan info disclosure, mekanisme utamanya perbedaan tafsir path.
Pola parser path berbeda antar lapisan.

### 10. Program tidak diungkap, traversal membaca environ dan kredensial cloud

Platform tidak terbaca pada writeup. Payout 10.000 dolar AS menurut isi writeup, daftar wiki menulis 10.500.
URL asli https://bugbounty.wiki/r/writeups-10-000-for-a-vulnerability-that-doesnt-exist

Subdomain lewat HTTP menerima traversal klasik sampai file passwd, lalu file environ proses membuka kunci cloud, database, dan push notification. Bug berhenti reproduksi saat triage karena backend yang rentan keluar dari rotasi, tetapi bukti kredensial yang masih hidup membuat program menerima dan membayar. Silang info disclosure kredensial.
Pola traversal membaca file sensitif.

### 11. GitLab workhorse, nama field multipart membuat server membaca file pilihan penyerang

Platform HackerOne. Disclosed 8 Jun 2020. Payout 10.000 dolar AS.
URL asli https://bugbounty.wiki/r/gitlab-workhorse-bypass-in-gitlab-middleware-multipart-allowing-files-850447

Nama field multipart berbentuk kurung lolos validasi field hasil rewrite workhorse, nilainya kosong, lalu handler memakai parameter query path yang dikendalikan penyerang. Wiki attachment membaca file pada path itu dan menyimpannya sebagai attachment yang bisa diunduh. Jalur proc dan file descriptor dipakai menangkap upload pengguna lain yang sedang berjalan. Silang info disclosure lintas pengguna.
Pola parser field upload dan symlink proc.

### 12. Meta Facebook Android, nama file download menimpa library aplikasi

Platform Meta direct. Payout 10.000 dolar AS.
URL asli https://bugbounty.wiki/r/meta-facebook-arbitrary-code-execution-on-facebook-for-android-through-download-feat

Upload lewat mobile menyimpan nama file traversal yang dibuang endpoint web. Saat korban mengunduh lewat Files Tab, file ditulis keluar folder Download dan menimpa native library aplikasi. Batasnya dari nama file unggahan ke kode aplikasi korban. Silang RCE.
Pola nama file dari pihak lain menentukan lokasi tulis.

### 13. Perusahaan crypto tidak diungkap, segmen titik koma menembus reverse proxy

Platform tidak terbaca pada writeup. Payout 9.000 dolar AS.
URL asli https://bugbounty.wiki/r/writeups-how-i-hacked-a-crypto-company-and-could-steal-1-million-dollars-worth

Path publik ditambah segmen traversal dengan titik koma. Reverse proxy membacanya sebagai path publik, backend menyelesaikannya ke API internal, sampai API admin saldo yang memuat fungsi withdrawal dan riwayat token. Tidak ada file lokal yang dibaca. Silang access control.
Pola parser path berbeda antar lapisan.

### 14. Google Web Designer, fragment URL menentukan nama dan folder file unduhan

Platform Google VRP. Payout 8.500 dolar AS.
URL asli https://bugbounty.wiki/r/google-client-side-rce-via-improper-url-parsing-in-google-web-designer-for-wi

Template jahat berisi daftar remoteAssets dari host penyerang. Aplikasi mengambil nama file dari teks sesudah slash terakhir termasuk fragment, sehingga nama bisa berisi traversal Windows dan file batch mendarat di folder Startup korban. Prasyaratnya korban mengunduh template, mengekstraknya ke folder template, dan membukanya. Silang RCE di mesin korban.
Pola metadata menentukan lokasi tulis.

### 15. Microsoft VSCode Webview, slash terenkode lolos cek prefix

Platform Microsoft. Payout 7.500 dolar AS.
URL asli https://bugbounty.wiki/r/microsoft-escaping-well-configured-vscode-extensions-for-profit

Slash terenkode lolos normalisasi browser, VSCode mendekodenya, lalu cek prefix string tanpa normalisasi membiarkan Webview membaca file di luar localResourceRoots seperti file passwd. Prasyaratnya bisa menjalankan JavaScript di Webview. Silang info disclosure.
Pola parser path berbeda antar lapisan.

### 16. Asana Desktop Electron, handler URI diarahkan ke file lokal

Platform Bugcrowd. Disclosed 17 Aug 2022. Payout 6.200 dolar AS.
URL asli https://bugbounty.wiki/r/asana-critical-local-file-read-in-electron-desktop-app

Handler URI kustom membangun URL tanpa allowlist skema dan host. Webview bisa diarahkan ke skema file dan file HTML dari share jaringan membaca file lokal lain. Batasnya dari tautan eksternal ke file di mesin korban. Silang open redirect dan info disclosure.
Pola traversal membaca file lokal.

### 17. Mozilla VPN, nama file remote menulis DLL keluar folder temp

Platform HackerOne. Disclosed 29 Jul 2025. Payout 6.000 dolar AS.
URL asli https://bugbounty.wiki/r/mozilla-vpn-clients-rce-via-file-write-and-path-traversal

Nama file dari server digabung sebagai string ke folder temp tanpa sanitasi. Traversal Windows menulis DLL keluar folder. Prasyaratnya sempit, developer mode dan server staging aktif, lalu korban membuka halaman penyerang. Silang RCE.
Pola nama file dari pihak lain menentukan lokasi tulis.

### 18. GitLab Kroki AsciiDoc, include PlantUML membaca dan menulis file

Platform HackerOne. Disclosed 21 May 2021. Payout 5.600 dolar AS.
URL asli https://bugbounty.wiki/r/gitlab-kroki-arbitrary-file-read-write-1098793

Atribut Kroki yang terkunci dihidupkan lagi lewat counter Asciidoctor. Include PlantUML membaca file lokal dan fetch diagram menulis file arbitrer dengan traversal pada format. Prasyaratnya instance Kroki aktif dan penyerang bisa membuat wiki AsciiDoc. Silang RCE.
Pola fitur render membaca dan menulis file.

### 19. PortSwigger Burp Suite, atribut accept menulis file ke folder Startup

Platform HackerOne. Disclosed 14 Jun 2026. Payout 5.000 dolar AS.
URL asli https://bugbounty.wiki/r/portswigger-burp-suite-professional-browser-powered-crawl-can-write-attacker-contr

Crawler browser membuat file upload lokal dari atribut accept halaman. Token yang diawali titik diterima sebagai ekstensi padahal isinya traversal ke folder Startup Windows. Korban adalah pengguna Burp yang menjalankan crawl pada situs penyerang. Silang RCE tertunda.
Pola metadata halaman menentukan lokasi tulis.

### 20. Apache HTTP Server lewat Internet Bug Bounty, tanda tanya terenkode pada mod rewrite

Platform HackerOne, program Internet Bug Bounty. Disclosed 13 Jul 2024. Payout 4.920 dolar AS.
URL asli https://bugbounty.wiki/r/ibb-important-apache-http-server-weakness-with-encoded-question-marks-in-b

Kelemahan encoding substitusi mod rewrite membuat penyerang menjalankan script di direktori yang diizinkan konfigurasi tetapi tidak terjangkau URL langsung, atau membaca source script CGI. Prasyaratnya mod rewrite aktif dengan rule yang terdampak. Silang info disclosure source.
Pola parser path berbeda antar lapisan.

### 21. Valve Steam Client Service, symlink pada path log service SYSTEM

Platform HackerOne. Payout 1.250 dolar AS.
URL asli https://bugbounty.wiki/r/valve-arbitrary-file-write-as-system-from-unprivileged-user

Report ini masuk daftar file upload wiki, tetapi mekanismenya symlink pada path log yang ditulis service SYSTEM di folder yang bisa ditulis pengguna biasa. Pengguna tanpa hak istimewa membuat service menulis file SYSTEM arbitrer. Dicatat apa adanya sebagai traversal symlink, bukan bukti upload murni. Silang privilege escalation.
Pola symlink menentukan tujuan tulis proses berhak tinggi.

### 22. Program tidak diungkap, field destination menimpa aset S3

Platform tidak terbaca pada writeup. Payout total 23.000 dolar AS, bagian upload dan overwrite 20.000, akses panel admin 3.000.
URL asli https://bugbounty.wiki/r/writeups-23000-for-authentication-bypass-file-upload-arbitrary-file-overwrite

Field destination dipakai langsung sebagai object key S3 di belakang CloudFront. File yang sudah ada bisa ditimpa, termasuk aset JavaScript, HTML, installer, dan PDF situs utama. Silang auth bypass dan stored XSS, mekanisme yang dihitung di sini adalah destination menentukan lokasi tulis dan overwrite.
Pola metadata menentukan lokasi tulis.

### 23. Starbucks Singapore, handler gambar menerima file aspx yang dieksekusi

Platform HackerOne. Payout 5.600 dolar AS.
URL asli https://bugbounty.wiki/r/starbucks-rce-on-starbucks-singapore-and-more-for-5600

Endpoint image upload handler tersembunyi menerima file aspx, menyimpannya dengan nama UUID plus ekstensi penyerang di folder yang bisa diakses, lalu script dieksekusi dan whoami terbukti sesudah izin triager. Silang RCE.
Pola upload tersimpan di lokasi yang dieksekusi.

### 24. Aiven Kafka Connect, upload database dirantai ke layanan internal

Platform HackerOne. Disclosed 8 Nov 2022. Payout 5.000 dolar AS.
URL asli https://bugbounty.wiki/r/aiven-ltd-kafka-connect-jdbcsinkconnector-httpsinkconnector-rce-by-leveraging-fi

Driver SQLite JDBC dipakai mengupload file database ke server. HTTP sink mencapai Jolokia localhost tanpa proteksi dan database dimuat sebagai JVM agent. Upload file adalah separuh rantai yang menentukan file yang dimuat proses server. Silang SSRF dan RCE.
Pola upload dirantai ke pemuat kode internal.

### 25. Program e commerce diredaksi, magic bytes dan null byte melewati cek lampiran

Platform HackerOne. Payout 4.800 dolar AS, terdiri 800 untuk fix sementara dan 4.000 untuk fix final.
URL asli https://bugbounty.wiki/r/writeups-the-accidental-rce

Lampiran tiket hanya menerima jpg, png, dan pdf. Magic bytes GIF dan null byte pada nama file membuat cek melihat jpg, tetapi file tersimpan sebagai php lalu dieksekusi. Silang RCE.
Pola validator dan server tidak sepakat soal ekstensi.

### 26. Program tidak diungkap, arsip tgz berisi ekstensi ganda yang dieksekusi

Platform tidak terbaca pada writeup. Payout 3.100 dolar AS.
URL asli https://bugbounty.wiki/r/writeups-remote-code-execution-in-tgz-file-upload

Server membuka arsip tgz dan memfilter isi berdasarkan nama serta ekstensi pertama. File berekstensi ganda pdf lalu php lolos, diposting ke job folder, dan dieksekusi sebagai PHP. Silang RCE.
Pola arsip dan validator ekstensi.

### 27. Program fast food diredaksi, form upload menyimpan shell PHP di path terprediksi

Platform Synack Red Team. Payout 3.000 dolar AS.
URL asli https://bugbounty.wiki/r/writeups-achieving-remote-code-execution-via-unrestricted-file-upload

Form upload menerima ekstensi dan isi apa pun. Shell PHP tersimpan di path upload yang terprediksi dan menjalankan perintah server. Silang RCE.
Pola upload tersimpan di lokasi yang dieksekusi.

### 28. Synology, folder upload tanpa login menerima shell PHP

Platform direct ke tim keamanan Synology. Payout 2.000 dolar AS.
URL asli https://bugbounty.wiki/r/synology-unauthenticated-file-upload-vulnerability-on-synology-sub-domain

Folder upload bisa diakses tanpa login pada host yang rootnya menolak akses. Folder itu menerima PHP shell tanpa restriksi, shell menjalankan perintah dan melihat file backup serta koneksi internal. Silang RCE.
Pola upload tersimpan di lokasi yang dieksekusi.

### 29. Slack Create snippet, tipe file tampilan salah membuat executable tampak jinak

Platform HackerOne. Disclosed 30 Jun 2020. Payout 1.500 dolar AS.
URL asli https://bugbounty.wiki/r/slack-tricking-the-create-snippet-feature-into-displaying-the-wrong-filetype

Fitur snippet menampilkan tipe file yang salah, sehingga executable bisa tampak seperti CSV jinak dan korban mengunduh lalu menjalankannya. Prasyaratnya interaksi korban. Silang RCE di mesin korban.
Pola validator dan tampilan tidak sepakat soal tipe file.

### 30. Portal partner tidak diungkap, SVG dan PHP pada endpoint logo yang sama

Platform tidak terbaca pada writeup. Payout yang dihitung 1.200 dolar AS, terdiri SVG XSS 200 dan PHP RCE 1.000. Temuan HTML oleh peneliti lain sebesar 400 tidak digabung ke nominal entri ini.
URL asli https://bugbounty.wiki/r/writeups-xss-rce-html-file-upload-in-same-endpoint

Akun partner mengupload logo. SVG berisi script berjalan untuk pengguna lain, file tanpa ekstensi disajikan sebagai HTML, dan gambar berisi kode PHP yang diganti namanya menjadi php dieksekusi server. Silang XSS dan RCE.
Pola validator dan server tidak sepakat soal tipe file.

### 31. Google AIHub, upload bebas disajikan dari origin aplikasi sebagai SWF aktif

Platform Google VRP. Payout 1.337 dolar AS.
URL asli https://bugbounty.wiki/r/google-writeup-for-the-2019-google-cloud-platform-vrp-prize

Fitur upload menerima tipe file apa pun dan menyajikannya dari origin aplikasi dengan tipe gambar tanpa disposition attachment yang aman. File SWF bisa berjalan pada origin itu, membocorkan data halaman dan melakukan CSRF. Silang XSS dan CSRF.
Pola file aktif disajikan dari origin tepercaya.

### 32. Linktree, upload gambar menerima php, APK, dan zip

Platform HackerOne. Disclosed 15 Sep 2022. Payout 750 dolar AS.
URL asli https://bugbounty.wiki/r/linktree-no-validation-to-image-upload-user-can-upload-php-apk-zip-files-and-ca

Upload gambar pada aset odesli tidak memvalidasi tipe file, sehingga php, APK, dan zip diterima dan bisa dipakai sebagai penyimpanan. Halaman yang dibaca tipis soal eksekusi, jadi report ini bukti nominal rendah untuk penerimaan tipe berbahaya, bukan bukti RCE.
Pola validator tipe file absen.

### 33. Reddit ad help, cek tipe hanya di browser dan dokumen berbahaya diteruskan ke staf

Platform HackerOne. Payout 100 dolar AS.
URL asli https://bugbounty.wiki/r/reddit-unrestricted-file-upload-on-reddit-secure-force-com

Form bantuan iklan menyatakan hanya jpg, jpeg, gif, png, dan pdf. Cek JavaScript hanya menjaga satu jalur pilih file dan server menerima docx. Dokumen uji berbasis Follina diteruskan ke tim yang menangani permintaan bantuan. Batasnya dari pengunjung publik ke antrean staf.
Pola validator hanya di klien.

### 34. Nextcloud, gambar kontak menerima executable

Platform HackerOne. Disclosed 8 Jul 2020. Payout 100 dolar AS.
URL asli https://bugbounty.wiki/r/nextcloud-unrestricted-file-upload-on-the-image-of-contacts

Upload gambar kontak menerima file tipe apa pun, termasuk executable contoh. Report tidak menunjukkan file dieksekusi atau disajikan ke pengguna lain. Nominal rendah ini penting sebagai batas bawah, penerimaan dan penyimpanan saja kadang dibayar kecil pada program tertentu.
Pola validator tipe file absen.

### 35. Google Waze, blocklist MIME melewatkan SWF

Platform Google VRP. Payout 100 dolar AS.
URL asli https://bugbounty.wiki/r/google-waze-waze-arbitrary-file-upload

Wiki Waze memblokir MIME PHP tetapi tidak memblokir SWF. File SWF diterima dan dihosting untuk XSS pada origin wiki. Silang XSS. Nominal kecil menunjukkan file aktif tanpa bukti eksekusi server dihargai jauh di bawah upload yang dieksekusi.
Pola blocklist tipe file tidak lengkap.

## Tidak dihitung dan tersaring

1. Uber SSL VPN arbitrary file reading, 6.500 dolar AS di daftar wiki. Halaman individu dibuka tetapi mekanisme traversal tidak dirinci sumber itu, hanya rangkaian 0day Pulse Secure dan CVE terkait. Tidak dihitung supaya kartu tidak berdiri di atas judul saja. https://bugbounty.wiki/r/uber-arbitrary-file-reading-on-uber-ssl-vpn
2. Exploiting File Uploads Pt. 2, 3.000 dolar AS di daftar wiki. Halaman individu tipis, program, platform, dan mekanisme tidak terbaca. Tidak dihitung. https://bugbounty.wiki/r/writeups-exploiting-file-uploads-pt-2-a-tale-of-a-3k-worth-rce
3. JFrog Artifactory Zip Slip, 5.000 dolar AS menurut hasil pencarian writeup peneliti. Halaman individu wiki gagal dibuka karena rate limit dan request yang sama tidak diulang. Tidak dihitung dari hasil pencarian saja.
4. Bugcrowd private program backslash path traversal, dua report masing masing 2.100 dolar AS menurut hasil pencarian writeup. Program diredaksi dan halaman individu gagal dibuka karena rate limit. Tidak dihitung.
5. Apache HTTP Server 2.4.49, Starbucks traversal 4.000 dolar AS, dan Slack Android directory traversal 3.500 dolar AS muncul di daftar wiki, tetapi halaman individunya gagal dibuka karena rate limit pada percobaan sesi ini. Tidak dihitung dari daftar saja.
6. Intigriti dan YesWeHack dicari dengan query platform khusus. Yang terbaca adalah kebijakan program dan vonis negatif, bukan report individual berbayar dengan nominal dan program yang jelas. Keduanya dicatat di file negatif, bukan digembungkan di daftar inti.
7. Kandidat Chrome advisory dan beberapa writeup lain di daftar wiki tidak dimasukkan karena payout atau mekanisme traversal dan uploadnya belum terbaca dari halaman individu yang dibuka pada sesi ini.
