# File upload dan path traversal

Kartu di file ini lolos syarat kuat. Tiap kartu dicek ke minimal 5 report asli, minimal 3 program, minimal 3 report independen, dan minimal 1 berbayar nominal jelas. Fondasi kelas ini 35 report berbayar nominal jelas dari 18 program bernama plus 7 report program tidak diungkap, dengan 11 pembanding negatif. Rincian lengkapnya ada di references/riset-file-upload-path-traversal-berbayar-2026-12-15.md dan references/riset-file-upload-path-traversal-negatif-2026-12-15.md.

Sumber kelas https://bugbounty.wiki/class/file-upload dan https://bugbounty.wiki/class/path-traversal beserta daftar payoutnya https://bugbounty.wiki/reports?class=file-upload&sort=bounty dan https://bugbounty.wiki/reports?class=path-traversal&sort=bounty

Syarat kuat pembuka. Yang dibayar mahal hampir selalu menunjukkan file benar benar mendarat di tempat yang dipercaya, file sensitif benar benar terbaca, atau file terupload benar benar dieksekusi dan disajikan aktif ke pihak lain. File berbahaya yang hanya diterima server adalah sinyal awal. Nominalnya runtuh ke kisaran 100 dolar AS pada Linktree, Reddit, Nextcloud, dan Waze, dan banyak kebijakan program menolaknya mentah mentah tanpa bukti keberadaan file dan dampak. Upload berujung RCE tetap dicatat di kelas ini bila mekanisme utamanya bypass upload, dengan silang RCE disebut. Traversal yang membaca file sensitif tetap di sini, dengan silang info disclosure disebut.

## Kartu 1. Nama dan metadata dari pihak lain menentukan lokasi tulis file

Bukti: 8 report, 5 program bernama plus 1 program tidak diungkap. Meta, GitLab, Google, Mozilla, PortSwigger. Nominal jelas yang terbaca 5.000 dolar AS sampai 111.750 dolar AS.

Report yang dibaca:

1. Meta Messenger Windows, 111.750 dolar AS. Nama attachment traversal menulis DLL ke folder aplikasi lain lalu dieksekusi. https://bugbounty.wiki/r/meta-remote-code-execution-in-facebook-messenger
2. Program tidak diungkap, 23.000 dolar AS total. Field destination menjadi object key S3 dan menimpa aset situs utama. https://bugbounty.wiki/r/writeups-23000-for-authentication-bypass-file-upload-arbitrary-file-overwrite
3. GitLab Maven package registry, 12.000 dolar AS. Nama paket dan nama file terenkode menulis authorized keys pengguna git. https://bugbounty.wiki/r/gitlab-path-traversal-to-rce-733072
4. GitLab NuGet package registry, 12.000 dolar AS. Field version traversal menentukan lokasi file paket. https://bugbounty.wiki/r/gitlab-path-traversal-in-nuget-package-registry-822262
5. Meta Facebook Android, 10.000 dolar AS. Nama file unduhan traversal menimpa native library aplikasi. https://bugbounty.wiki/r/meta-facebook-arbitrary-code-execution-on-facebook-for-android-through-download-feat
6. Google Web Designer, 8.500 dolar AS. Fragment URL remote asset menentukan nama file dan traversal ke folder Startup. https://bugbounty.wiki/r/google-client-side-rce-via-improper-url-parsing-in-google-web-designer-for-wi
7. Mozilla VPN, 6.000 dolar AS. Nama file remote digabung ke folder temp tanpa sanitasi dan menulis DLL keluar folder. https://bugbounty.wiki/r/mozilla-vpn-clients-rce-via-file-write-and-path-traversal
8. PortSwigger Burp Suite, 5.000 dolar AS. Atribut accept halaman diterima sebagai ekstensi padahal berisi traversal ke folder Startup. https://bugbounty.wiki/r/portswigger-burp-suite-professional-browser-powered-crawl-can-write-attacker-contr

Root cause: nama file, field destination, field version, fragment URL, atau atribut halaman dipakai sebagai komponen path atau object key tanpa direduksi jadi nama dasar dan tanpa cek path akhir masih di dalam folder tujuan.

Posisi penyerang: pengirim pesan, pengguna package registry, pengupload file, pembuat template, atau pemilik situs yang di crawl korban. Sering tidak perlu hak admin, yang perlu adalah korban atau server memproses nama itu.

Batas keamanan yang ditembus: dari folder attachment, package, temp, atau bucket upload ke folder kode, konfigurasi login, aset situs, dan folder Startup.

Bentuk bukti yang dibayar: file penanda benar benar mendarat di lokasi tujuan yang dipilih, overwrite aset terbukti, login SSH dengan kunci yang ditulis terbukti, atau file Startup dan DLL benar benar terbentuk. Sebut prasyarat korban apa adanya, misalnya aplikasi tujuan terpasang atau mode staging aktif.

Batas versi yang cuma dihargai rendah atau informasional: traversal yang hanya menulis ke folder milik penyerang sendiri, nama file aneh yang tetap di dalam folder tujuan, dan prasyarat aplikasi jahat terpasang yang dikecualikan aturan program seperti vonis informative YesWeHack.

Daftar cek varian:

1. Uji nama file attachment, unduhan, dan file remote dengan traversal terenkode persen dan backslash Windows.
2. Uji field destination, version, package name, dan object key sebagai komponen path, bukan cuma nama file multipart.
3. Uji fragment dan query URL yang ikut terbawa jadi nama file lokal.
4. Uji atribut accept dan metadata halaman yang dipakai crawler atau importer untuk membuat file lokal.
5. Bandingkan jalur mobile, web, dan API. Nama yang dibuang satu jalur sering disimpan jalur lain.
6. Buktikan lokasi akhir dengan file penanda jinak di folder tujuan yang dipercaya, jangan berhenti di respons upload.

## Kartu 2. Traversal dan import membaca file sensitif server atau mesin korban

Bukti: 9 report, 4 program bernama plus 1 program tidak diungkap. GitLab, Google, Microsoft, Asana. Nominal jelas yang terbaca 5.600 dolar AS sampai 29.000 dolar AS.

Report yang dibaca:

1. GitLab bulk imports, 29.000 dolar AS. Symlink arsip diikuti importer dan isi secrets terupload ke grup penyerang. https://bugbounty.wiki/r/gitlab-arbitrary-file-read-via-the-bulk-imports-uploadspipeline-1439593
2. GitLab UploadsRewriter, 20.000 dolar AS. Traversal nama file markdown menyalin file server ke proyek tujuan. https://bugbounty.wiki/r/gitlab-arbitrary-file-read-via-the-uploadsrewriter-when-moving-and-issue
3. GitLab project import, 16.000 dolar AS. Arsip import membaca file server termasuk info koneksi database. https://bugbounty.wiki/r/gitlab-arbitrary-file-read-during-project-import
4. Google Springboard, 13.337 dolar AS. Panel debug tanpa autentikasi membaca environ proses produksi. https://bugbounty.wiki/r/google-write-up-google-bug-bounty-lfi-on-production-servers-in-springboard-go
5. Program tidak diungkap, 10.000 dolar AS. Traversal membaca environ berisi kredensial cloud dan database. https://bugbounty.wiki/r/writeups-10-000-for-a-vulnerability-that-doesnt-exist
6. GitLab workhorse, 10.000 dolar AS. Parameter path pilihan penyerang dibaca wiki attachment, termasuk upload pengguna lain lewat proc. https://bugbounty.wiki/r/gitlab-workhorse-bypass-in-gitlab-middleware-multipart-allowing-files-850447
7. Microsoft VSCode Webview, 7.500 dolar AS. Slash terenkode membaca file di luar localResourceRoots. https://bugbounty.wiki/r/microsoft-escaping-well-configured-vscode-extensions-for-profit
8. Asana Desktop Electron, 6.200 dolar AS. Handler URI diarahkan ke file lokal dan share jaringan. https://bugbounty.wiki/r/asana-critical-local-file-read-in-electron-desktop-app
9. GitLab Kroki, 5.600 dolar AS. Include PlantUML membaca file lokal lewat wiki AsciiDoc. https://bugbounty.wiki/r/gitlab-kroki-arbitrary-file-read-write-1098793

Root cause: fitur import, render, debug, Webview, dan handler URI menyelesaikan path dari masukan pengguna tanpa memastikan hasil akhir tetap di dalam folder yang diizinkan, atau mengikuti symlink dan include tanpa batas.

Posisi penyerang: pengguna biasa yang bisa import, membuat wiki, membuka Webview, atau anonim pada panel debug yang terekspos.

Batas keamanan yang ditembus: dari proyek dan folder upload penyerang ke secrets instance, environ proses, file pengguna lain, dan file lokal korban. Silang info disclosure.

Bentuk bukti yang dibayar: isi file sensitif benar benar kembali atau tersalin ke tempat yang bisa dibaca penyerang, nama variabel kredensial terbaca, dan kontrol path normal tetap tertahan. Berhenti di bukti baca, jangan memakai kredensial yang bocor untuk masuk lebih jauh.

Batas versi yang cuma dihargai rendah atau informasional: membaca file publik, file contoh, dan listing direktori tanpa data sensitif. Beberapa program menaruh file inclusion file sistem sebagai prioritas hanya bila file itu spesifik sistem atau berisi kredensial.

Daftar cek varian:

1. Petakan import arsip, import proyek, render diagram, dan include template sebagai pembaca file, bukan cuma fitur konten.
2. Uji symlink di dalam arsip yang menunjuk file secrets dan file konfigurasi.
3. Uji parameter path pada multipart dan parameter query yang mengalahkan field hasil rewrite proxy.
4. Uji slash terenkode, backslash, dan segmen titik pada Webview dan handler URI desktop.
5. Uji jalur proc dan file descriptor bila aplikasi berjalan di Linux dan membaca file pilihan pengguna.
6. Catat file persis yang terbaca dan kenapa file itu sensitif, jangan mengandalkan passwd saja bila ada environ atau secrets.

## Kartu 3. Upload bypass tersimpan di lokasi yang dieksekusi server

Bukti: 7 report, 3 program bernama plus 4 program diredaksi atau tidak diungkap. Starbucks, Aiven, Synology. Nominal jelas yang terbaca 1.200 dolar AS sampai 5.600 dolar AS.

Report yang dibaca:

1. Starbucks Singapore, 5.600 dolar AS. Handler gambar menerima aspx dan script dieksekusi. https://bugbounty.wiki/r/starbucks-rce-on-starbucks-singapore-and-more-for-5600
2. Aiven Kafka Connect, 5.000 dolar AS. File database terupload dimuat sebagai JVM agent lewat layanan internal. https://bugbounty.wiki/r/aiven-ltd-kafka-connect-jdbcsinkconnector-httpsinkconnector-rce-by-leveraging-fi
3. Program e commerce diredaksi, 4.800 dolar AS. Magic bytes dan null byte membuat lampiran tersimpan sebagai php dan dieksekusi. https://bugbounty.wiki/r/writeups-the-accidental-rce
4. Program tidak diungkap, 3.100 dolar AS. Isi arsip tgz berekstensi ganda lolos filter dan dieksekusi sebagai PHP. https://bugbounty.wiki/r/writeups-remote-code-execution-in-tgz-file-upload
5. Program fast food diredaksi, 3.000 dolar AS. Shell PHP tersimpan di path upload terprediksi dan menjalankan perintah. https://bugbounty.wiki/r/writeups-achieving-remote-code-execution-via-unrestricted-file-upload
6. Synology, 2.000 dolar AS. Folder upload tanpa login menerima shell PHP yang menjalankan perintah. https://bugbounty.wiki/r/synology-unauthenticated-file-upload-vulnerability-on-synology-sub-domain
7. Portal partner tidak diungkap, 1.200 dolar AS. Gambar berisi kode PHP diganti namanya saat upload logo lalu dieksekusi. https://bugbounty.wiki/r/writeups-xss-rce-html-file-upload-in-same-endpoint

Root cause: validator ekstensi, magic bytes, atau isi arsip tidak sepakat dengan cara server menyimpan dan menjalankan file, dan folder upload berada di web root atau dimuat proses server.

Posisi penyerang: pengguna form upload, akun partner, pemilik konektor, atau anonim pada folder upload terekspos.

Batas keamanan yang ditembus: dari file unggahan ke eksekusi kode sebagai pengguna server. Silang RCE, mekanisme utamanya bypass upload.

Bentuk bukti yang dibayar: file tersimpan bisa dijangkau, ekstensi akhir yang dieksekusi terbaca, dan perintah jinak seperti whoami atau penanda unik benar benar jalan sesudah izin triager bila program memintanya.

Batas versi yang cuma dihargai rendah atau informasional: file script diterima tetapi disajikan sebagai download, disimpan di luar web root, diganti namanya oleh server, atau tidak bisa dijangkau lagi. Itu wilayah kebijakan penolakan Intigriti, Bugcrowd, dan HackerOne pada file negatif.

Daftar cek varian:

1. Uji ekstensi server yang sesuai stack, aspx pada IIS dan php pada PHP, bukan daftar generik saja.
2. Uji magic bytes gambar, null byte, ekstensi ganda, dan ganti nama file di request multipart.
3. Uji isi arsip, filter sering hanya melihat nama arsip atau ekstensi pertama isinya.
4. Cari handler upload tersembunyi dan folder upload yang bisa diakses tanpa login.
5. Periksa apakah file terupload dimuat parser, konektor, atau layanan internal sebagai kode dan konfigurasi.
6. Buktikan jangkauan file dan eksekusi penanda, lalu berhenti.

## Kartu 4. Validator tipe file kalah dan file aktif disajikan ke pihak lain

Bukti: 7 report, 5 program bernama plus 1 program tidak diungkap. Google, Slack, Linktree, Reddit, Nextcloud. Nominal jelas yang terbaca 100 dolar AS sampai 1.500 dolar AS.

Report yang dibaca:

1. Slack Create snippet, 1.500 dolar AS. Tipe tampilan salah membuat executable tampak seperti CSV jinak. https://bugbounty.wiki/r/slack-tricking-the-create-snippet-feature-into-displaying-the-wrong-filetype
2. Google AIHub, 1.337 dolar AS. Upload bebas disajikan dari origin aplikasi dan SWF berjalan di origin itu. https://bugbounty.wiki/r/google-writeup-for-the-2019-google-cloud-platform-vrp-prize
3. Portal partner tidak diungkap, 1.200 dolar AS. SVG script dan file tanpa ekstensi disajikan aktif dari endpoint logo. https://bugbounty.wiki/r/writeups-xss-rce-html-file-upload-in-same-endpoint
4. Linktree, 750 dolar AS. Upload gambar menerima php, APK, dan zip sebagai penyimpanan. https://bugbounty.wiki/r/linktree-no-validation-to-image-upload-user-can-upload-php-apk-zip-files-and-ca
5. Reddit ad help, 100 dolar AS. Cek tipe hanya di browser, docx berbahaya diteruskan ke staf. https://bugbounty.wiki/r/reddit-unrestricted-file-upload-on-reddit-secure-force-com
6. Nextcloud, 100 dolar AS. Gambar kontak menerima executable tanpa bukti eksekusi. https://bugbounty.wiki/r/nextcloud-unrestricted-file-upload-on-the-image-of-contacts
7. Google Waze, 100 dolar AS. Blocklist MIME melewatkan SWF untuk XSS wiki. https://bugbounty.wiki/r/google-waze-waze-arbitrary-file-upload

Root cause: allowlist hanya ditulis di antarmuka, blocklist MIME tidak lengkap, tipe tampilan tidak sama dengan tipe sebenarnya, dan file disimpan lalu disajikan dari origin yang dipercaya atau diteruskan ke antrean staf.

Posisi penyerang: pengguna upload gambar, logo, snippet, wiki, atau pengunjung form bantuan publik.

Batas keamanan yang ditembus: dari file unggahan ke script di origin aplikasi, dokumen berbahaya di antrean staf, atau executable yang tampak jinak bagi korban. Silang XSS.

Bentuk bukti yang dibayar: file aktif benar benar disajikan inline dari origin aplikasi, mencapai akun kedua atau staf, atau tipe tampilannya menipu korban. Nominal kartu ini kecil, jadi bukti dampak ke pihak lain adalah penentu naik kelas.

Batas versi yang cuma dihargai rendah atau informasional: SVG yang hanya berjalan di akun penyerang sendiri seperti vonis Not Applicable Swisscom, upload ke CDN terpisah seperti kebijakan Shopify, dan executable yang hanya tersimpan seperti Nextcloud 100 dolar AS.

Daftar cek varian:

1. Uji SVG, HTML, SWF lama, dan file tanpa ekstensi pada upload gambar dan logo.
2. Periksa header penyajian file, terutama content type, disposition, dan domain penyajian.
3. Uji jalur pilih file kedua dan request langsung, cek browser sering hanya menjaga satu jalur.
4. Buktikan file mencapai akun kedua, halaman publik, atau antrean staf.
5. Uji tipe tampilan snippet dan lampiran melawan ekstensi serta isi sebenarnya.
6. Jangan berhenti di alert akun sendiri, tunjukkan korban dan data atau aksi yang tercapai.

## Kartu 5. Lapisan parser tidak sepakat soal path dan batas folder

Bukti: 6 report, 4 program bernama plus 1 program tidak diungkap. GitLab, Atlassian, Microsoft, Internet Bug Bounty. Nominal jelas yang terbaca 4.920 dolar AS sampai 12.000 dolar AS.

Report yang dibaca:

1. GitLab Maven package registry, 12.000 dolar AS. Slash dan titik terenkode pada nama paket serta file keluar folder package. https://bugbounty.wiki/r/gitlab-path-traversal-to-rce-733072
2. Atlassian Jira Service Desk, 11.000 dolar AS. Traversal path URL customer mencapai portal admin. https://bugbounty.wiki/r/atlassian-analysis-of-cve-2019-14994-jira-service-desk-path-traversal-leads-to-m
3. GitLab workhorse, 10.000 dolar AS. Nama field multipart diparse beda oleh proxy dan Rails. https://bugbounty.wiki/r/gitlab-workhorse-bypass-in-gitlab-middleware-multipart-allowing-files-850447
4. Perusahaan crypto tidak diungkap, 9.000 dolar AS. Segmen traversal titik koma dibaca beda oleh reverse proxy dan backend. https://bugbounty.wiki/r/writeups-how-i-hacked-a-crypto-company-and-could-steal-1-million-dollars-worth
5. Microsoft VSCode Webview, 7.500 dolar AS. Slash terenkode lolos normalisasi lalu cek prefix tanpa normalisasi. https://bugbounty.wiki/r/microsoft-escaping-well-configured-vscode-extensions-for-profit
6. Apache HTTP Server lewat Internet Bug Bounty, 4.920 dolar AS. Tanda tanya terenkode pada substitusi mod rewrite mencapai script tak terjangkau URL. https://bugbounty.wiki/r/ibb-important-apache-http-server-weakness-with-encoded-question-marks-in-b

Root cause: proxy, framework, browser, dan filesystem menormalisasi path pada urutan berbeda. Cek dilakukan pada representasi sebelum decode, trim, atau resolusi segmen, sedangkan sink memakai representasi sesudahnya.

Posisi penyerang: pengguna portal, pengguna API package, pengunjung path publik, atau konten yang menjalankan JavaScript di Webview.

Batas keamanan yang ditembus: dari path publik atau folder yang diizinkan ke portal admin, API internal, file lokal, dan script yang tidak terjangkau URL langsung. Silang access control dan info disclosure.

Bentuk bukti yang dibayar: kontrol path langsung ditolak, varian terenkode diterima, dan tujuan internal atau file benar benar tercapai. Perbedaan respons antar lapisan dicatat apa adanya.

Batas versi yang cuma dihargai rendah atau informasional: varian encoding yang hanya mengubah respons error, mencapai halaman publik yang sama, atau butuh konfigurasi rewrite langka tanpa rule terdampak yang umum.

Daftar cek varian:

1. Uji slash terenkode, titik terenkode, backslash, dan segmen titik koma pada batas proxy dan backend.
2. Uji nama field multipart berbentuk kurung dan parameter path pendampingnya.
3. Uji cek prefix string melawan path hasil decode dan normalisasi filesystem.
4. Uji tanda tanya terenkode dan backreference pada rule rewrite yang menangkap path pengguna.
5. Bandingkan respons path admin langsung, path publik normal, dan varian traversal dalam satu tabel bukti.
6. Cek transformasi sesudah validasi, terutama trim, decode Unicode, dan ganti separator.

## Pola cadangan

1. Lemah, arsip import dan ekstraksi mengikuti symlink atau entri traversal. Buktinya GitLab bulk import 29.000 dolar AS, npm 15.000 dolar AS, GitLab project import 16.000 dolar AS, dan tgz 3.100 dolar AS. Belum naik kartu kuat karena program bernama terkonsentrasi di GitLab dan npm, sisanya program tidak diungkap. Tetap lane hunt yang bagus, tetapi jangan dipakai sebagai dasar rebuttal sendirian.
2. Lemah, symlink menentukan tujuan tulis proses berhak tinggi. Buktinya Valve 1.250 dolar AS, GitLab workhorse lewat proc, dan symlink bulk import. Jumlah report independen yang bersih belum cukup untuk kartu sendiri.
3. Lemah, upload dirantai ke layanan internal yang memuat file sebagai kode. Buktinya Aiven 5.000 dolar AS sendirian sebagai rantai upload database dan Jolokia. Butuh contoh program lain sebelum naik.
4. Lemah, tipe file tampilan menipu korban mengunduh executable. Buktinya Slack snippet 1.500 dolar AS sendirian dan butuh interaksi korban.
5. Lemah, penerimaan tipe berbahaya tanpa eksekusi atau penyajian aktif. Buktinya Linktree 750 dolar AS dan Nextcloud 100 dolar AS. Kebijakan banyak program menolak versi ini tanpa bukti keberadaan file dan dampak.

## Batas negatif yang mengikat semua kartu

1. File diterima saja tidak cukup. Canada Post di Intigriti, Entain di Bugcrowd, dan kebijakan standar sejenis menolak upload tanpa bukti keberadaan file. Simpan URL file, header penyajian, dan siapa yang bisa mengaksesnya.
2. Dampak harus terbukti. EPAM dan Unico IDtech menolak upload tanpa dampak atau eksekusi. Ivanti menolak upload yang hanya mengonsumsi resource.
3. Domain penyajian menentukan nilai file aktif. Shopify menutup upload dan stored XSS di domain CDN sebagai Not Applicable karena konteksnya terpisah dari platform.
4. Dampak ke pengguna lain wajib ditunjukkan untuk SVG dan HTML. Swisscom menutup SVG yang hanya terbukti berjalan di akun peneliti sendiri.
5. Prasyarat bisa membunuh traversal yang nyata. YesWeHack menutup traversal Android sebagai informative karena butuh aplikasi jahat terpasang yang dikecualikan aturan mobile.
6. Duplikat dan eligibility tetap menentukan bayaran. Path sanitizer dan PowerShell CAB ditutup duplikat, Visual Studio Copilot dipatch dan diberi CVE tetapi bounty nol karena di luar scope.

## Ringkasan hitungan kelas

Total berbayar yang dihitung 35 report. Program bernama 18 plus 7 report program tidak diungkap atau diredaksi. Sebaran platform HackerOne 18, Google VRP 4, Meta direct 2, Bugcrowd 2, Microsoft 1, program privat GitHub untuk npm 1, Synack 1, Synology direct 1, platform tidak terbaca 5. Pembanding negatif 11 kasus, terdiri 5 report individual dan 6 kasus kebijakan program. Kartu kuat naik 5. Pola cadangan lemah 5.
