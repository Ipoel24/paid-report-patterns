# Riset report SSRF berbayar, 15 Des 2026

## Angka dulu

36 report inti terverifikasi berbayar dengan nominal jelas, dari 17 program berbeda. Sebaran platformnya HackerOne 22 report, Google VRP dan Google Cloud VRP 7 report, Meta direct 2 report, writeup program lain yang payoutnya terbaca di bugbounty.wiki 5 report. Programnya Google, HackerOne, GitLab, Meta, Dropbox, Yahoo, GitHub, Reddit, Cloudflare, Lark Technologies, Kubernetes, Vimeo, Internet Bug Bounty, LY Corporation, Vercel, Slack, dan Snapchat.

Catatan sumber apa adanya. Pintu masuk utama bugbounty.wiki kelas SSRF yang mencatat 2.029 report disclosed dan daftar payout tertinggi, lalu dicek silang ke HackerOne disclosed dan writeup peneliti lewat hasil pencarian yang menampilkan payoutnya. Bugcrowd dicari, yang ketemu terutama halaman program, taksonomi VRT, dan panduan, bukan disclosure SSRF individual dengan nominal yang bisa dibuka, jadi Bugcrowd 0 di daftar inti. Intigriti dicari dan ketemu ringkasan Bug Bytes September 2026 tentang blind SSRF yang dieskalasi ke metadata cloud dengan bounty 4.200 dolar AS, tetapi nama programnya tidak terbaca dari sumber yang dibuka, jadi tidak dihitung di daftar inti dan dicatat di bagian tidak dihitung. YesWeHack dicari, yang terbaca halaman program dan aturan non qualifying untuk blind SSRF tanpa dampak langsung, bukan report berbayar individual, jadi 0 di daftar inti. Microsoft MSRC dicari, report Kubernetes di wiki menyebut bounty dari MSRC, Google VRP, dan Kubernetes sekaligus dengan angka daftar 40.000 dolar AS, karena pembagian nominalnya tidak jelas report itu tidak dihitung. Google VRP dan Meta direct masuk lewat writeup yang menyebut nominalnya secara eksplisit.

Batas kelas yang dipakai. SSRF dihitung bila server dipaksa request ke tujuan pilihan penyerang dan menembus metadata cloud, layanan internal, localhost, atau jaringan privat, termasuk blind SSRF dengan dampak terbukti, fetch URL, webhook, import, PDF generator, image proxy, dan redirect chain yang berujung internal. Report yang intinya RCE murni tidak dihitung. Report yang berujung RCE atau auth bypass hanya masuk bila inti tembusnya request servernya, dan silangnya disebut satu kalimat.

## Daftar inti

### 1. Google Apigee, validator DNS menyetujui seluruh jawaban karena satu alamat loopback

Platform Google VRP. Disclosed 15 Okt 2026. Payout 42.000 dolar AS.
URL asli https://bugbounty.wiki/r/google-the-loopback-shortcut

Posisi penyerang pengguna yang bisa mengatur target proxy Apigee dan hostname DNS miliknya sendiri. Batas yang ditembus validasi alamat tujuan outbound gateway, yang seharusnya menolak alamat metadata cloud. Mekanismenya hostname mengembalikan dua record sekaligus, satu loopback dan satu metadata, validator berhenti di pemeriksaan loopback lalu menyetujui seluruh daftar, kemudian klien memilih alamat metadata dari cache tanpa validasi ulang. Bukti dampaknya token service account metadata benar benar kembali dalam respons, lengkap dengan masa berlakunya, sedangkan target langsung ke metadata ditolak. Diterima karena kontras kontrolnya bersih dan kredensial cloud terbaca, bukan cuma callback.

Pola validator DNS menyetujui daftar, bukan tiap alamat.

### 2. Google Cloud Monitoring, uptime check membaca metadata lewat oracle isi respons

Platform Google VRP. Disclosed 12 Nov 2020. Payout 31.337 dolar AS.
URL asli https://bugbounty.wiki/r/google-31k-ssrf-in-google-cloud-monitoring-led-to-metadata-exposure

Posisi penyerang pengguna Cloud Monitoring yang bisa membuat uptime check dengan header khusus. Batas yang ditembus metadata server yang hanya boleh dijangkau dari dalam VM. Mekanismenya uptime check diarahkan ke alamat metadata dengan header Metadata Flavor Google, body tidak ditampilkan, lalu fitur validasi respons dipakai sebagai oracle ya atau tidak untuk merekonstruksi isi metadata karakter demi karakter. Bukti dampaknya project id, nama proyek, dan kunci SSH publik terbaca, dan insinyur Google sendiri membuktikan token akses bisa diekstrak dengan pencarian biner. Diterima karena blind SSRF diubah jadi pembacaan data internal yang nyata.

Pola blind SSRF plus oracle validasi respons.

### 3. HackerOne Analytics Reports, iframe di pesan error PDF mencapai kredensial AWS

Platform HackerOne. Disclosed 8 Des 2023. Payout 25.000 dolar AS.
URL asli https://hackerone.com/reports/2262382

Posisi penyerang pengguna yang bisa mengendalikan nilai template elemen analytics report. Batas yang ditembus jaringan internal AWS HackerOne. Mekanismenya nilai template yang gagal ditemukan dimasukkan mentah ke pesan error, pesan itu masuk HTML yang dirender PDF generator, lalu iframe di dalamnya membuat renderer request ke layanan internal AWS. Bukti dampaknya kredensial sementara AWS diperoleh dan program menilai CVSS 10. Diterima karena rantai error path, renderer, dan metadata menghasilkan kredensial, bukan sekadar request keluar. Silangnya info disclosure kredensial, inti tembusnya request renderer.

Pola PDF generator dan subresource dari input yang tidak disanitasi.

### 4. GitLab BulkImports, skema file pada import repo membaca repo privat lokal

Platform HackerOne. Disclosed 4 Nov 2022. Payout 22.300 dolar AS.
URL asli https://hackerone.com/reports/1685822

Posisi penyerang pengguna GitLab biasa yang bisa memulai bulk import dari server sumber miliknya. Batas yang ditembus filesystem server GitLab dan repo privat pengguna lain. Mekanismenya field httpUrlToRepo dari klien divalidasi tanpa daftar skema, sehingga URL file diterima lalu git fetch membaca path repo lokal yang bisa dihitung dari project id. Bukti dampaknya repo privat korban terkloning ke proyek penyerang dan flag CTF GitLab terbaca. Diterima karena import yang seharusnya mengambil repo eksternal berubah jadi pembacaan repo lokal mana pun yang idnya diketahui.

Pola import URL tanpa allowlist skema.

### 5. Meta, proxy salah konfigurasi mencapai Redis internal

Platform Meta direct. Tanggal disclosed tidak terbaca di sumber yang dibuka. Payout 20.000 dolar AS.
URL asli https://bugbounty.wiki/r/meta-facebook-trying-to-hack-redis-via-http-requests

Posisi penyerang pihak luar yang bisa mengirim request HTTP lewat proxy Squid yang salah konfigurasi. Batas yang ditembus layanan Redis internal tanpa autentikasi di jaringan privat. Mekanismenya request HTTP yang dikendalikan penyerang diteruskan proxy ke Redis, dan baris request dibaca Redis sebagai perintah teks. Bukti dampaknya perintah Redis benar benar jalan, konfigurasi terbaca, enumerasi filesystem lewat Lua terbukti, dan data key value bisa dibaca. Diterima karena proxy publik menjadi jembatan ke database internal, walau jalur webshell gagal karena izin file dump.

Pola proxy terbuka ke layanan internal non HTTP.

### 6. Dropbox HelloSign, integrasi Google Drive full read SSRF

Platform HackerOne. Disclosed 31 Jan 2022 menurut writeup peneliti. Payout 17.576 dolar AS.
URL asli https://hackerone.com/reports/1406938

Posisi penyerang pengguna integrasi Google Drive dengan file Drive miliknya sendiri. Batas yang ditembus fetch server Dropbox yang seharusnya hanya mengambil file Drive yang sah. Mekanismenya file id yang dikendalikan penyerang ditambah parameter alt media, sehingga API Drive mengembalikan isi file penyerang sebagai JSON, lalu field downloadUrl dari JSON itu dipercaya dan di-fetch server. Bukti dampaknya SSRF full response, isi URL pilihan penyerang kembali lewat aplikasi. Diterima karena respons penuh terbaca, bukan blind callback.

Pola respons integrasi yang dikendalikan penyerang menentukan fetch berikutnya.

### 7. Yahoo Mail, blind SSRF dieskalasi lewat gopher ke Redis

Platform writeup program Yahoo, payout terbaca di daftar bugbounty.wiki. Tanggal disclosed tidak terbaca di sumber yang dibuka. Payout 15.000 dolar AS.
URL asli https://bugbounty.wiki/reports?class=ssrf&sort=bounty

Posisi penyerang pengguna fitur mail yang bisa memicu request server. Batas yang ditembus layanan Redis internal. Mekanismenya blind SSRF diarahkan memakai skema gopher sehingga payload protokol Redis bisa dikirim ke layanan internal. Bukti dampaknya eskalasi sampai eksekusi di Redis menurut judul dan ringkasan writeup yang terdaftar. Diterima karena blind SSRF tidak berhenti di callback, melainkan mencapai layanan internal yang bisa diperintah. Silangnya RCE, inti tembusnya request server ke Redis.

Pola skema alternatif ke layanan internal non HTTP.

### 8. Google Caja, fetch internal mencapai Borglet

Platform Google VRP. Dilaporkan 12 Mei 2018 menurut writeup peneliti. Payout 13.337 dolar AS.
URL asli https://opnsec.com/tag/ssrf/feed/

Posisi penyerang pengguna Google Sites dan Caja dari internet. Batas yang ditembus jaringan produksi internal Google. Mekanismenya fitur fetch Caja ternyata berjalan dari jaringan internal dan hanya bisa mengambil resource milik Google, lalu diarahkan ke alamat privat internal. Bukti dampaknya halaman status Borglet internal terbaca, yang membuktikan posisi di dalam jaringan Borg. Diterima karena Google menilai potensi handler debug internal lain cukup serius walau data yang terbaca saat itu info infrastruktur.

Pola fetch yang berjalan dari jaringan internal.

### 9. GitHub Enterprise, rantai SSRF ke internal

Platform writeup program GitHub, payout terbaca di daftar bugbounty.wiki. Tanggal disclosed tidak terbaca di sumber yang dibuka. Payout 12.500 dolar AS.
URL asli https://bugbounty.wiki/reports?class=ssrf&sort=bounty

Posisi penyerang pengguna GitHub Enterprise. Batas yang ditembus layanan internal instance. Mekanismenya empat celah dirantai dengan SSRF sebagai pintu masuk ke permukaan internal yang tidak terjangkau langsung. Bukti dampaknya rantai berujung eksekusi menurut judul writeup yang terdaftar. Diterima karena SSRF membuka akses internal yang menjadi fondasi rantai. Silangnya RCE, inti tembusnya request server.

Pola SSRF sebagai pintu rantai ke internal.

### 10. Google cxl services, bypass whitelist URL

Platform Google VRP. Tanggal disclosed tidak terbaca di sumber yang dibuka. Payout 10.401 dolar AS.
URL asli https://bugbounty.wiki/reports?class=ssrf&sort=bounty

Posisi penyerang pengguna layanan cxl yang menerima URL. Batas yang ditembus whitelist tujuan fetch. Mekanismenya whitelist URL di appspot dilewati sehingga server mengambil tujuan di luar daftar yang diizinkan. Bukti dampaknya fetch server ke tujuan pilihan penyerang terbukti di writeup yang terdaftar dengan payout lima digit. Diterima karena kontrol whitelist yang menjadi batasnya terbukti bisa dilewati.

Pola bypass whitelist fetch URL.

### 11. GitLab project import, remote attachment URL mencapai layanan localhost

Platform HackerOne. Disclosed 7 Jun 2020. Payout 10.000 dolar AS.
URL asli https://hackerone.com/reports/826361

Posisi penyerang pengguna GitLab yang mengimpor proyek. Batas yang ditembus layanan internal localhost seperti exporter, Prometheus, dan Alertmanager pada instalasi Omnibus. Mekanismenya URL lampiran remote pada Note saat import diambil server tanpa pembatasan tujuan yang cukup. Bukti dampaknya host internal lain terpetakan dari respons dan layanan localhost disebut bisa diakses untuk membocorkan data privat. Diterima karena import attachment menjadi SSRF ke permukaan monitoring internal.

Pola import attachment URL.

### 12. Meta Facebook, SSRF berbayar 10.000 dolar

Platform Meta direct. Tanggal disclosed tidak terbaca di sumber yang dibuka. Payout 10.000 dolar AS.
URL asli https://bugbounty.wiki/reports?class=ssrf&sort=bounty

Posisi penyerang pihak luar ke permukaan Facebook. Batas yang ditembus jaringan internal Meta. Mekanismenya server Facebook dipaksa request ke tujuan pilihan penyerang menurut writeup yang terdaftar di kelas SSRF. Bukti dampaknya payout lima digit menunjukkan request internal dinilai berdampak oleh program. Diterima sebagai SSRF produksi, bukan fetch publik biasa.

Pola SSRF produksi Meta.

### 13. Google MCP Toolbox, fetch page membocorkan token OAuth

Platform Google Cloud VRP. Reward diputuskan ulang 25 Sep 2026 menurut writeup peneliti. Payout 9.760,44 dolar AS.
URL asli https://gikaku.net/2026/10/28/cve-2026-16481/

Posisi penyerang pihak yang bisa mengendalikan URL halaman pada tool fetch FHIR di MCP Toolbox. Batas yang ditembus token OAuth yang melekat pada request server. Mekanismenya parameter pageURL diarahkan ke server penyerang dan request keluar membawa token yang seharusnya hanya untuk layanan tepercaya, sedangkan metadata tidak terjangkau karena header khusus tidak dikirim. Bukti dampaknya token OAuth tertangkap di server peneliti dan Google memberi bonus novelty sesudah banding. Diterima karena request server membocorkan kredensial ke tujuan pilihan penyerang. Silangnya info disclosure token, inti tembusnya request server.

Pola fetch membawa kredensial ke host pilihan penyerang.

### 14. GitHub Dependabot, SSRF lewat ekosistem npm

Platform writeup program GitHub, payout terbaca di daftar bugbounty.wiki. Tanggal disclosed tidak terbaca di sumber yang dibuka. Payout 8.117 dolar AS.
URL asli https://bugbounty.wiki/reports?class=ssrf&sort=bounty

Posisi penyerang pengguna yang bisa memicu Dependabot dan paket npm. Batas yang ditembus jaringan tempat Dependabot mengambil dependensi. Mekanismenya perilaku fetch dependensi diarahkan ke tujuan yang dikendalikan penyerang lewat paket. Bukti dampaknya request server dari infrastruktur Dependabot terbukti di writeup yang terdaftar. Diterima karena pipeline dependensi yang tepercaya bisa dipaksa request keluar dari posisi internalnya.

Pola fetch pipeline dependensi.

### 15. Reddit, proxy terekspos membuka domain internal

Platform HackerOne. Disclosed 24 Feb 2025. Payout 7.500 dolar AS.
URL asli https://bugbounty.wiki/r/reddit-exposed-proxy-allows-to-access-internal-reddit-domains

Posisi penyerang anonim dari internet. Batas yang ditembus domain internal karyawan Reddit. Mekanismenya proxy di port tinggi meneruskan request berdasarkan header Host yang diisi nama internal, tanpa allowlist upstream. Bukti dampaknya domain internal bisa diakses lewat proxy, walau report tidak memamerkan isi respons internalnya. Diterima high karena proxy publik menjadi relay ke nama internal yang tidak boleh terjangkau publik.

Pola proxy dan header Host sebagai penunjuk internal.

### 16. Cloudflare, IPv6 mapped melewati larangan IP lokal

Platform HackerOne. Disclosed 24 Jan 2023. Payout 7.500 dolar AS.
URL asli https://bugbounty.wiki/r/cloudflare-using-special-ipv4-mapped-ipv6-addresses-to-bypass-local-ip-ban

Posisi penyerang pengguna yang bisa membuat record AAAA terproxy. Batas yang ditembus larangan koneksi ke loopback dan IP internal edge server. Mekanismenya alamat IPv4 yang dibungkus dalam bentuk IPv6 mapped tidak dikenali pemeriksa IP terlarang oleh library Go, lalu koneksi benar benar dibuka ke alamat lokal itu. Bukti dampaknya layanan HTTP di loopback edge dan host internal jaringan lokal bisa dijangkau. Diterima critical karena representasi alamat alternatif menembus kontrol jaringan edge.

Pola representasi alamat alternatif melewati blocklist.

### 17. Google AppSheet, SSRF di produk Google

Platform Google VRP. Disclosed 5 Des 2021. Payout 6.267 dolar AS.
URL asli https://bugbounty.wiki/reports?class=ssrf&sort=bounty

Posisi penyerang pengguna AppSheet. Batas yang ditembus jaringan internal tempat AppSheet mengambil resource. Mekanismenya fitur AppSheet dipaksa request ke tujuan pilihan penyerang menurut writeup yang terdaftar. Bukti dampaknya payout di atas enam ribu dolar menunjukkan dampak internal dinilai nyata oleh Google VRP. Diterima sebagai SSRF produk, bukan fetch publik yang memang fitur.

Pola fetch produk SaaS ke internal.

### 18. Reddit Matrix, preview link blind SSRF ke layanan internal

Platform HackerOne. Disclosed 26 Apr 2023. Payout 6.000 dolar AS.
URL asli https://hackerone.com/reports/1960765

Posisi penyerang pengguna Matrix yang bisa memanggil preview link API. Batas yang ditembus layanan internal di rentang privat. Mekanismenya endpoint preview_url mengambil URL tanpa menolak rentang privat dan link local, lalu perbedaan respons dipakai memetakan IP dan port internal. Bukti dampaknya nama layanan dan IP internal bocor lewat oracle preview. Diterima high karena blind SSRF menghasilkan peta layanan internal, bukan cuma callback ke host penyerang.

Pola link preview plus oracle pemetaan internal.

### 19. Lark Docs, import as docs full read SSRF

Platform HackerOne. Disclosed 28 Jan 2022. Payout 5.000 dolar AS.
URL asli https://hackerone.com/reports/1409727

Posisi penyerang pengguna Lark Docs. Batas yang ditembus fetch server fitur import dokumen. Mekanismenya import as docs mengambil URL pilihan penyerang dan mengembalikan isi responsnya. Bukti dampaknya full read SSRF dengan severity critical menurut ringkasan report. Diterima karena isi tujuan internal bisa dibaca kembali lewat fitur import.

Pola import dokumen full read.

### 20. Kubernetes cloud controller manager, half blind SSRF jadi full SSRF

Platform HackerOne. Disclosed 30 Okt 2020. Payout 5.000 dolar AS.
URL asli https://bugbounty.wiki/reports?class=ssrf&sort=bounty

Posisi penyerang pengguna cluster terkelola vendor. Batas yang ditembus jaringan control plane provider. Mekanismenya URL provisioner yang dikendalikan pelanggan dipakai controller manager untuk request dari jaringan provider, lalu redirect dan fragment dipakai mengendalikan request berikutnya. Bukti dampaknya respons internal bisa dibaca tidak langsung dan request HTTP yang dibentuk penuh terbukti pada layanan terkelola. Diterima high karena posisi request berada di perimeter provider, bukan perimeter pelanggan.

Pola controller cloud request dari perimeter provider.

### 21. Vimeo, SSRF dengan potensi eksekusi kode

Platform writeup program Vimeo, payout terbaca di daftar bugbounty.wiki. Tanggal disclosed tidak terbaca di sumber yang dibuka. Payout 5.000 dolar AS.
URL asli https://bugbounty.wiki/reports?class=ssrf&sort=bounty

Posisi penyerang pengguna fitur upload dan fetch Vimeo. Batas yang ditembus layanan internal pemrosesan media. Mekanismenya request server dari pipeline media diarahkan ke tujuan internal. Bukti dampaknya potensi eksekusi kode dari posisi internal menurut judul writeup yang terdaftar. Diterima karena SSRF pipeline media mencapai permukaan yang tidak publik. Silangnya RCE, inti tembusnya request server.

Pola pipeline media fetch internal.

### 22. Google, bypass perlindungan metadata v1

Platform Google VRP. Tanggal disclosed tidak terbaca di sumber yang dibuka. Payout 5.000 dolar AS.
URL asli https://bugbounty.wiki/reports?class=ssrf&sort=bounty

Posisi penyerang pengguna layanan Google yang bisa memicu fetch. Batas yang ditembus perlindungan instance metadata service v1. Mekanismenya perlindungan metadata dilewati sehingga request server mencapai endpoint metadata. Bukti dampaknya akses metadata terbukti di writeup yang terdaftar. Diterima karena metadata adalah batas kredensial cloud yang eksplisit.

Pola bypass perlindungan metadata.

### 23. Vimeo upload, SSRF fungsi upload

Platform writeup program Vimeo, payout terbaca di daftar bugbounty.wiki. Tanggal disclosed tidak terbaca di sumber yang dibuka. Payout 5.000 dolar AS.
URL asli https://bugbounty.wiki/reports?class=ssrf&sort=bounty

Posisi penyerang pengguna fungsi upload Vimeo. Batas yang ditembus fetch server saat upload dari URL. Mekanismenya URL sumber upload diarahkan ke tujuan pilihan penyerang dan diambil server. Bukti dampaknya request server terbukti mencapai tujuan yang tidak seharusnya. Diterima sebagai SSRF upload, terpisah dari report Vimeo lain di daftar yang sama.

Pola upload dari URL.

### 24. Internet Bug Bounty Apache HTTP Server, UNC SSRF di Windows

Platform HackerOne. Disclosed 13 Jul 2024. Payout 4.920 dolar AS.
URL asli https://hackerone.com/reports/2585385

Posisi penyerang pihak yang bisa mengirim request atau konten jahat ke Apache di Windows. Batas yang ditembus kredensial NTLM server Windows. Mekanismenya path UNC membuat server Windows membuka koneksi SMB ke server penyerang. Bukti dampaknya hash NTLM berpotensi bocor ke server jahat menurut advisory. Diterima karena request keluar server membawa material autentikasi Windows. Silangnya info disclosure hash, inti tembusnya koneksi keluar server.

Pola skema UNC memaksa koneksi keluar berkredensial.

### 25. Dropbox HelloSign, SSRF membocorkan kunci privat AWS

Platform HackerOne. Tanggal disclosed tidak terbaca, report tidak lagi publik menurut indeks yang dibuka. Payout 4.913 dolar AS.
URL asli https://hackerone.com/reports/923132

Posisi penyerang pengguna app.hellosign.com. Batas yang ditembus metadata AWS. Mekanismenya SSRF di aplikasi HelloSign diarahkan ke metadata dan responsnya terbaca. Bukti dampaknya kunci privat AWS bocor menurut judul report. Diterima karena kredensial cloud benar benar keluar, bukan sekadar jangkauan metadata.

Pola SSRF full read ke metadata AWS.

### 26. LY Corporation, SSRF music line lewat getXML

Platform HackerOne. Disclosed 25 Mar 2020. Payout 4.500 dolar AS.
URL asli https://hackerone.com/reports/746024

Posisi penyerang pengguna music.line.me. Batas yang ditembus fetch server endpoint getXML.php. Mekanismenya parameter XML diarahkan server untuk mengambil URL pilihan penyerang. Bukti dampaknya SSRF terverifikasi program dengan payout empat ribu lima ratus dolar. Diterima karena endpoint publik menjadi fetcher server ke tujuan yang tidak dimaksudkan.

Pola endpoint XML fetcher.

### 27. Vercel v0, webhook DNS rebinding mencapai IMDS

Platform HackerOne. Disclosed 6 Des 2026. Payout 4.100 dolar AS.
URL asli https://hackerone.com/reports/3757841

Posisi penyerang pengguna terautentikasi yang mendaftarkan webhook. Batas yang ditembus metadata cloud GCP dan AWS. Mekanismenya validasi webhook hanya memeriksa bentuk literal IP dan tidak me-resolve hostname, sehingga hostname rebinding dan nama metadata internal lolos, lalu event chat memicu request keluar ke IMDS. Bukti dampaknya hook ke alamat internal diterima dan koneksi TCP keluar ke endpoint internal terbukti dari timing yang konsisten. Diterima critical karena validasi nama tanpa resolusi membuka jalan ke metadata.

Pola webhook validasi literal tanpa resolusi DNS.

### 28. GitLab OAuth Jira, blind SSRF tanpa autentikasi

Platform HackerOne. Disclosed 14 Mar 2019. Payout 4.000 dolar AS.
URL asli https://hackerone.com/reports/398799

Posisi penyerang anonim. Batas yang ditembus jaringan internal GitLab lewat controller otorisasi Jira. Mekanismenya endpoint OAuth mengambil URL yang dikendalikan penyerang sebelum autentikasi. Bukti dampaknya blind SSRF tanpa login terverifikasi program. Diterima high karena posisi anonim dan request berasal dari server GitLab.

Pola fetch pra autentikasi di alur OAuth.

### 29. Slack Office thumbnail, file jahat membuka kredensial AWS internal

Platform HackerOne. Disclosed 5 Jul 2022. Payout 4.000 dolar AS total untuk empat peneliti.
URL asli https://hackerone.com/reports/671935

Posisi penyerang pengguna Slack yang mengunggah file Office. Batas yang ditembus container pemrosesan file dan kredensial AWS internalnya. Mekanismenya file Office yang dibuat khusus dieksploitasi lewat LibreOffice saat thumbnail dibuat, sehingga proses server mengakses file lokal dan kredensial container. Bukti dampaknya kredensial AWS internal container pemrosesan terekspos menurut ringkasan Slack. Diterima critical karena pipeline preview membuka kredensial infrastruktur. Silangnya akses file lokal, inti tembusnya pemrosesan server atas referensi file.

Pola thumbnail dokumen membuka kredensial container.

### 30. Snapchat media import, DNS rebinding mengambil token service account GCP

Platform HackerOne. Tanggal disclosed tidak terbaca di sumber yang dibuka. Payout 4.000 dolar AS.
URL asli https://HackerNoon.com/spotlight-on-the-server-side-a-guide-to-ssrf-vulnerabilities-7o3d3466

Posisi penyerang pengguna platform iklan Snapchat. Batas yang ditembus metadata service Google. Mekanismenya fungsi import media memakai headless Chrome dan DNS rebinding untuk melewati pembatasan IP sensitif. Bukti dampaknya token service account dan data metadata Google tereksfiltrasi. Diterima karena token cloud benar benar keluar dari instance Chrome internal.

Pola headless browser import plus DNS rebinding.

### 31. HackerOne Sentry, blind SSRF errors hackerone

Platform HackerOne. Disclosed 4 Jul 2018. Payout 3.500 dolar AS.
URL asli https://hackerone.com/reports/374737

Posisi penyerang pihak luar yang mengirim event Sentry palsu. Batas yang ditembus jaringan tempat instance Sentry berjalan. Mekanismenya konfigurasi Sentry yang salah membuat server mengambil URL dari request error yang diganti penyerang. Bukti dampaknya blind SSRF dari infrastruktur HackerOne terverifikasi. Diterima walau blind karena request berasal dari posisi internal layanan error.

Pola integrasi error tracking fetcher.

### 32. Slack TURN, proxy TCP ke metadata dan jaringan privat

Platform HackerOne. Tanggal disclosed tidak terbaca di sumber yang dibuka. Payout 3.500 dolar AS.
URL asli https://hackerone.com/reports/333419

Posisi penyerang pengguna Slack. Batas yang ditembus metadata service dan rentang 10.0.0.0/8. Mekanismenya server TURN dipakai memproxy koneksi TCP ke tujuan internal pilihan penyerang. Bukti dampaknya jangkauan ke metadata dan jaringan privat terbukti. Diterima karena proxy media berubah jadi relay TCP internal.

Pola proxy media relay ke internal.

### 33. GitLab git config, injeksi http url menjadi SSRF

Platform HackerOne. Disclosed 8 Sep 2020. Payout 3.000 dolar AS.
URL asli https://hackerone.com/reports/855276

Posisi penyerang pengguna GitLab. Batas yang ditembus fetch git server. Mekanismenya pengaturan konfigurasi git http untuk URL tertentu disuntikkan sehingga operasi git berikutnya request ke tujuan penyerang. Bukti dampaknya SSRF high terverifikasi program. Diterima karena konfigurasi yang seharusnya lokal mengendalikan request server berikutnya.

Pola konfigurasi klien mengendalikan fetch server.

### 34. Lark Docs, stored XSS dan SSRF

Platform HackerOne. Disclosed 5 Feb 2021. Payout 3.000 dolar AS.
URL asli https://hackerone.com/reports/892049

Posisi penyerang pengguna Lark Docs. Batas yang ditembus renderer dokumen server. Mekanismenya konten tersimpan yang dirender server memicu request ke tujuan penyerang saat dokumen dibuka atau diproses. Bukti dampaknya SSRF critical terverifikasi bersama stored XSS. Diterima karena rendering server mengubah konten pengguna jadi request internal. Silangnya XSS, inti tembusnya request renderer.

Pola konten tersimpan dirender server.

### 35. HackerOne webhook, IPv6 mapped melewati filter SSRF

Platform HackerOne. Disclosed 30 Jan 2024. Payout 2.500 dolar AS.
URL asli https://hackerone.com/reports/2301565

Posisi penyerang pemilik organisasi HackerOne yang membuat webhook. Batas yang ditembus metadata EC2. Mekanismenya filter webhook tidak menangani alamat IPv6 yang memetakan IPv4, redirect dari server publik penyerang mengantar request test ke metadata. Bukti dampaknya header server EC2ws dari metadata instance terlihat di log webhook. Diterima karena respons metadata benar benar kembali ke log.

Pola webhook redirect plus representasi alamat alternatif.

### 36. GitLab integrasi GitHub, SSRF

Platform HackerOne. Disclosed 30 Agu 2019. Payout 2.000 dolar AS.
URL asli https://hackerone.com/reports/446593

Posisi penyerang pengguna integrasi GitHub GitLab. Batas yang ditembus fetch server integrasi. Mekanismenya URL integrasi yang dikendalikan pengguna diambil server GitLab. Bukti dampaknya SSRF medium terverifikasi dan diberi CVE. Diterima karena integrasi eksternal menjadi fetcher internal.

Pola integrasi eksternal fetcher.

## Tidak dihitung dan tersaring

Microsoft Kubernetes CVE-2020-8555 di daftar wiki bernilai 40.000 dolar AS, tetapi isi writeupnya menyebut bounty dari MSRC, Google VRP, dan Kubernetes sekaligus, jadi nominal per platformnya tidak jelas dan tidak dihitung. Meta MicroStrategy 31.500 dolar AS adalah total beberapa temuan SSRF dan blind SSRF lanjutan, jadi tidak dihitung sebagai satu report. Google Deployment Manager 31.337 dolar AS judulnya RCE, inti RCE murni tidak dihitung di kelas ini. Intigriti blind SSRF ke metadata 4.200 dolar AS tidak dihitung karena nama programnya tidak terbaca dari ringkasan Bug Bytes yang dibuka. Evernote full read SSRF di daftar wiki 5.000 dolar AS, tetapi indeks HackerOne lain mencatat bounty tidak ditampilkan, jadi tidak dihitung karena nominalnya bertentangan antar sumber. HackerOne private address check 200 dolar AS tidak dihitung sebagai pola kuat karena program sendiri menyatakan tidak ada dampak eksploitable langsung di aset HackerOne dan bounty itu diskresioner. Shopify Exchange SSRF ke root tidak dihitung karena nominalnya tidak terbaca dari sumber yang dibuka, walau dampaknya besar. Bugcrowd, YesWeHack, dan Intigriti untuk report individual lain tidak menghasilkan nominal yang bisa diverifikasi dari halaman yang dibuka.
