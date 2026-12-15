# SSRF

Kartu di file ini lolos syarat kuat. Tiap kartu dicek ke minimal 5 report asli dari minimal 3 program berbeda, minimal 1 berbayar dengan nominal jelas, dan minimal 3 report independen, sesuai aturan kartu di SKILL.md. Fondasi kelas ini 36 report berbayar nominal jelas dari 17 program, dengan 13 pembanding negatif. Rincian lengkapnya ada di references/riset-ssrf-berbayar-2026-12-15.md dan references/riset-ssrf-negatif-2026-12-15.md.

Sumber kelas: https://bugbounty.wiki/class/ssrf dan daftar payoutnya https://bugbounty.wiki/reports?class=ssrf&sort=bounty

Syarat kuat pembuka. SSRF yang dibayar hampir selalu menunjukkan apa yang benar benar tercapai dari posisi server, yaitu kredensial metadata terbaca, isi layanan internal kembali, token service account keluar, repo privat terkloning, atau peta layanan internal yang terkunci kontrolnya. Callback ke host penyerang, pingback DNS, dan fetch URL publik adalah sinyal awal, bukan dampak. Bila server hanya mengembalikan data tanpa request keluar yang dikendalikan penyerang, itu kelas info disclosure, bukan kartu di file ini.

## Kartu 1. Fetch server mencapai metadata cloud dan kredensialnya terbaca

Bukti: 7 report, 5 program. Google, HackerOne, Dropbox, Vercel, Snapchat. Nominal jelas yang terbaca 2.500 dolar AS sampai 42.000 dolar AS.

Report yang dibaca:

1. Google Apigee, 42.000 dolar AS. Validator DNS menyetujui seluruh jawaban karena satu alamat loopback, lalu token service account metadata kembali. https://bugbounty.wiki/r/google-the-loopback-shortcut
2. Google Cloud Monitoring, 31.337 dolar AS. Uptime check ke metadata diubah jadi oracle isi respons sampai metadata terbaca. https://bugbounty.wiki/r/google-31k-ssrf-in-google-cloud-monitoring-led-to-metadata-exposure
3. HackerOne Analytics Reports, 25.000 dolar AS. Iframe di pesan error PDF mencapai kredensial sementara AWS. https://hackerone.com/reports/2262382
4. Dropbox HelloSign, 4.913 dolar AS. SSRF membocorkan kunci privat AWS. https://hackerone.com/reports/923132
5. Vercel v0 webhook, 4.100 dolar AS. Validasi literal tanpa resolusi membuka jalan hostname rebinding ke IMDS. https://hackerone.com/reports/3757841
6. Snapchat media import, 4.000 dolar AS. DNS rebinding di headless Chrome mengambil token service account GCP. https://HackerNoon.com/spotlight-on-the-server-side-a-guide-to-ssrf-vulnerabilities-7o3d3466
7. HackerOne webhook, 2.500 dolar AS. IPv6 mapped dan redirect mengantar request test ke metadata EC2, header servernya terlihat di log. https://hackerone.com/reports/2301565

Root cause: fitur fetch, webhook, renderer, atau gateway mengambil tujuan dari pengguna tanpa memastikan alamat akhir yang benar benar dihubungi bukan alamat metadata. Pemeriksaan berhenti di string URL, nama host, atau satu alamat dari jawaban DNS, sedangkan koneksi memakai alamat lain.

Posisi penyerang: pengguna biasa yang bisa mengatur webhook, import, template, atau target proxy, kadang anonim pada permukaan tertentu. Prasyarat tambahannya hostname atau server redirect milik penyerang.

Batas keamanan yang ditembus: dari pengguna aplikasi ke kredensial instance cloud yang hanya boleh dijangkau proses di dalam instance.

Bentuk bukti yang dibayar: kontrol langsung ditolak lalu jalur bypass diterima, isi metadata atau token benar benar kembali, atau oracle yang merekonstruksi isi metadata. Header khas metadata, masa berlaku token, dan nama role adalah bukti yang mengunci. Berhenti sebelum memakai kredensialnya untuk masuk ke cloud.

Batas versi yang cuma dihargai rendah atau informasional: pingback DNS, callback ke host sendiri, dan klaim metadata tanpa respons metadata. Kebijakan Shopify, Netflix, YesWeHack, dan DigitalOcean semuanya menolak blind tanpa dampak, dan Braze menganggap localhost saja known issue.

Daftar cek varian:

1. Uji hostname yang me-resolve ke metadata, bukan cuma IP literal metadata.
2. Uji jawaban DNS campuran dan rebinding antara validasi dan koneksi.
3. Uji redirect dari host publik yang lolos validasi ke metadata.
4. Uji header khusus metadata yang bisa disuntikkan lewat fitur header webhook atau uptime check.
5. Uji renderer PDF, screenshot, dan thumbnail yang mengambil subresource dari konten pengguna.
6. Catat kontrol penolakannya. Penolakan target langsung adalah bukti batas yang dilewati bypass.

## Kartu 2. Import dan fetch URL full read mengembalikan isi tujuan internal

Bukti: 6 report, 5 program. GitLab, Lark Technologies, Dropbox, LY Corporation, Vimeo. Nominal jelas yang terbaca 2.000 dolar AS sampai 17.576 dolar AS.

Report yang dibaca:

1. Dropbox Google Drive integration, 17.576 dolar AS. JSON file penyerang menentukan downloadUrl berikutnya dan responsnya kembali penuh. https://hackerone.com/reports/1406938
2. GitLab project import, 10.000 dolar AS. Remote attachment URL mencapai layanan localhost seperti Prometheus dan Alertmanager. https://hackerone.com/reports/826361
3. Lark Docs import as docs, 5.000 dolar AS. Import dokumen full read SSRF. https://hackerone.com/reports/1409727
4. Vimeo upload, 5.000 dolar AS. SSRF fungsi upload dari URL. https://bugbounty.wiki/reports?class=ssrf&sort=bounty
5. LY Corporation music line, 4.500 dolar AS. Endpoint getXML menjadi fetcher server. https://hackerone.com/reports/746024
6. GitLab integrasi GitHub, 2.000 dolar AS. URL integrasi diambil server GitLab. https://hackerone.com/reports/446593

Root cause: fitur import, attachment, upload dari URL, dan integrasi eksternal mempercaya URL atau field respons dari pihak yang dikendalikan pengguna, lalu mengambilnya dari posisi server dan mengembalikan isinya.

Posisi penyerang: satu akun biasa yang bisa import, upload, atau menghubungkan integrasi. Sering cukup file atau server sumber milik penyerang sendiri.

Batas keamanan yang ditembus: dari URL eksternal yang sah ke layanan internal, file lokal, dan respons yang seharusnya tidak keluar dari jaringan privat.

Bentuk bukti yang dibayar: isi tujuan internal benar benar kembali lewat aplikasi, nama layanan internal terbaca, atau file dan repo yang tidak publik terambil. Full read selalu lebih kuat dari blind pada fitur yang sama.

Batas versi yang cuma dihargai rendah atau informasional: fetch URL publik yang memang fitur import, seperti vonis awal Shopify add image from URL dan Mozilla Pocket save URL. Tanpa tujuan internal atau isi sensitif, itu perilaku yang dimaksudkan.

Daftar cek varian:

1. Petakan semua field URL pada import, attachment, avatar, upload, dan integrasi.
2. Uji field respons integrasi yang menentukan fetch berikutnya, seperti downloadUrl.
3. Uji parameter yang mengubah mode respons API pihak ketiga, seperti alt media pada Drive.
4. Uji tujuan localhost dengan port layanan monitoring yang umum pada instalasi yang sama.
5. Bandingkan respons tujuan internal dan tujuan publik yang sah dalam format yang sama.
6. Periksa apakah hasil fetch disimpan ke CDN atau arsip yang bisa diunduh penyerang.

## Kartu 3. Validator tujuan kalah oleh representasi alamat dan resolusi DNS

Bukti: 6 report, 5 program. Google, Cloudflare, Vercel, Snapchat, HackerOne. Nominal jelas yang terbaca 2.500 dolar AS sampai 42.000 dolar AS.

Report yang dibaca:

1. Google Apigee, 42.000 dolar AS. Satu alamat loopback menyetujui seluruh jawaban DNS campuran. https://bugbounty.wiki/r/google-the-loopback-shortcut
2. Google cxl services, 10.401 dolar AS. Whitelist URL dilewati. https://bugbounty.wiki/reports?class=ssrf&sort=bounty
3. Cloudflare, 7.500 dolar AS. IPv4 yang dibungkus IPv6 mapped melewati larangan IP lokal. https://bugbounty.wiki/r/cloudflare-using-special-ipv4-mapped-ipv6-addresses-to-bypass-local-ip-ban
4. Vercel v0 webhook, 4.100 dolar AS. Validasi hanya memeriksa literal IP, hostname tidak di-resolve. https://hackerone.com/reports/3757841
5. Snapchat media import, 4.000 dolar AS. DNS rebinding melewati pembatasan IP sensitif di Chrome internal. https://HackerNoon.com/spotlight-on-the-server-side-a-guide-to-ssrf-vulnerabilities-7o3d3466
6. HackerOne webhook, 2.500 dolar AS. Filter tidak menangani IPv6 mapped. https://hackerone.com/reports/2301565

Root cause: pemeriksa dan klien HTTP tidak sepakat soal alamat akhir. Pemeriksa membaca string, satu record, atau keluarga alamat yang sempit, klien me-resolve ulang, memilih record lain, mengikuti redirect, atau menafsirkan bentuk alamat alternatif sebagai alamat lokal.

Posisi penyerang: pengguna fitur webhook, proxy, import, atau DNS terproxy, dengan hostname dan server redirect miliknya.

Batas keamanan yang ditembus: blocklist IP privat, loopback, dan metadata yang secara eksplisit dipasang program.

Bentuk bukti yang dibayar: pasangan kontrol dan bypass ke tujuan terlarang yang sama, lalu respons internal atau metadata yang kembali. Bypass filter sendirian tanpa tujuan internal yang tercapai jauh lebih lemah, contohnya report private address check yang hanya diberi bounty diskresioner karena dampak eksploitable tidak terbukti.

Batas versi yang cuma dihargai rendah atau informasional: bentuk alamat alternatif yang hanya mencapai host penyerang sendiri, DNS yang hanya pingback, dan bypass yang berhenti di localhost pada program yang menganggapnya known issue seperti Braze.

Daftar cek varian:

1. Uji IPv6 mapped, IPv6 loopback, dan bentuk numerik alamat lokal.
2. Uji hostname publik yang me-resolve ke rentang privat dan link local.
3. Uji rebinding TTL pendek antara validasi, penyimpanan, dan pengiriman webhook.
4. Uji jawaban DNS banyak record dengan campuran alamat sah dan terlarang.
5. Uji redirect berantai dan perubahan skema sesudah validasi awal.
6. Uji perbedaan parser URL antara validator dan klien fetch, termasuk fragment dan kredensial di URL.

## Kartu 4. Webhook, callback, dan fetch pra autentikasi dari posisi server

Bukti: 5 report, 3 program. Vercel, HackerOne, GitLab. Nominal jelas yang terbaca 2.500 dolar AS sampai 10.000 dolar AS.

Report yang dibaca:

1. GitLab project import attachment, 10.000 dolar AS, sebagai pembanding fetch import yang mencapai localhost. https://hackerone.com/reports/826361
2. Vercel v0 webhook, 4.100 dolar AS. Webhook hostname rebinding mencapai IMDS. https://hackerone.com/reports/3757841
3. GitLab OAuth Jira, 4.000 dolar AS. Blind SSRF tanpa autentikasi di controller otorisasi. https://hackerone.com/reports/398799
4. HackerOne Sentry, 3.500 dolar AS. Blind SSRF dari konfigurasi Sentry yang salah. https://hackerone.com/reports/374737
5. HackerOne webhook, 2.500 dolar AS. Test request webhook mencapai metadata EC2. https://hackerone.com/reports/2301565

Root cause: permukaan yang memang harus request keluar, seperti webhook, callback OAuth, dan pelaporan error, diberi validator seadanya atau mengambil URL sebelum kepercayaan terbentuk. Tombol test dan event pemicu membuat pengiriman bisa diulang penyerang.

Posisi penyerang: pemilik organisasi atau akun biasa untuk webhook, anonim untuk fetch pra autentikasi di alur OAuth dan error tracking.

Batas keamanan yang ditembus: dari callback eksternal yang sah ke metadata, localhost, dan jaringan internal tempat layanan callback berjalan.

Bentuk bukti yang dibayar: log pengiriman yang memuat respons metadata, timing koneksi internal yang konsisten dengan kontrol, atau request dari IP internal layanan ke listener penyerang yang dilanjutkan ke tujuan internal. Blind yang dibayar selalu punya konteks posisi internal yang jelas.

Batas versi yang cuma dihargai rendah atau informasional: webhook yang hanya mengirim ke server penyerang sendiri adalah fitur yang bekerja, sesuai taksonomi Bugcrowd yang menurunkan SSRF eksternal ke P5 dan kebijakan program yang menolak pingback. Webhook admin penuh yang memang dipercaya juga lemah, sejalan kasus Nextcloud SMTP.

Daftar cek varian:

1. Uji validasi saat pendaftaran melawan validasi saat pengiriman, keduanya sering berbeda.
2. Uji tombol test, retry, dan event pemicu yang bisa diulang.
3. Uji URL keyId, issuer, dan metadata OAuth yang di-fetch sebelum verifikasi tanda tangan.
4. Uji DSN dan URL proyek pada error tracking yang diganti penyerang.
5. Uji redirect pada pengiriman webhook, termasuk status redirect yang mengubah metode.
6. Catat header dan body yang bisa dikendalikan, itu menaikkan dampak blind.

## Kartu 5. Renderer dokumen, PDF, thumbnail, dan headless browser mengambil subresource internal

Bukti: 5 report, 4 program. HackerOne, Slack, Snapchat, Lark Technologies. Nominal jelas yang terbaca 3.000 dolar AS sampai 25.000 dolar AS.

Report yang dibaca:

1. HackerOne Analytics Reports, 25.000 dolar AS. Iframe di pesan error masuk PDF generator dan mencapai kredensial AWS. https://hackerone.com/reports/2262382
2. Slack Office thumbnail, 4.000 dolar AS total. File Office jahat membuka kredensial AWS container pemrosesan. https://hackerone.com/reports/671935
3. Snapchat media import, 4.000 dolar AS. Headless Chrome import mengambil token metadata GCP. https://HackerNoon.com/spotlight-on-the-server-side-a-guide-to-ssrf-vulnerabilities-7o3d3466
4. Lark Docs stored XSS dan SSRF, 3.000 dolar AS. Konten tersimpan dirender server dan memicu request. https://hackerone.com/reports/892049
5. Lark Docs import as docs, 5.000 dolar AS. Import dokumen full read dari posisi server. https://hackerone.com/reports/1409727

Root cause: pipeline rendering memperlakukan konten pengguna sebagai dokumen aktif. Subresource, iframe, referensi file, dan script di dalamnya diambil atau dijalankan dari posisi jaringan dan kredensial container pemrosesan.

Posisi penyerang: pengguna yang bisa mengunggah file, menulis dokumen, atau mengendalikan template laporan.

Batas keamanan yang ditembus: dari konten pengguna ke metadata cloud, file lokal container, dan layanan internal yang bisa dijangkau renderer.

Bentuk bukti yang dibayar: kredensial container atau metadata benar benar keluar, isi internal ter-render ke dokumen hasil, atau token tereksfiltrasi ke server penyerang dari instance renderer. Screenshot dan PDF hasil adalah artefak buktinya.

Batas versi yang cuma dihargai rendah atau informasional: renderer yang hanya mengambil gambar publik yang memang dirujuk dokumen, tanpa tujuan internal dan tanpa kredensial container. Itu fungsi preview yang bekerja.

Daftar cek varian:

1. Uji iframe, img, link, dan referensi eksternal di HTML yang masuk PDF generator.
2. Uji pesan error dan template yang memantulkan input mentah ke renderer.
3. Uji file Office, SVG, dan dokumen dengan referensi eksternal saat thumbnail dibuat.
4. Uji screenshot service dan link preview headless dengan redirect ke internal.
5. Periksa kredensial dan jaringan container pemrosesan, bukan cuma aplikasi utama.
6. Simpan dokumen hasil render sebagai bukti isi internal yang kembali.

## Kartu 6. Proxy, controller, dan layanan perimeter request dari jaringan provider

Bukti: 5 report, 5 program. Reddit, Meta, Slack, Kubernetes, Google. Nominal jelas yang terbaca 3.500 dolar AS sampai 20.000 dolar AS.

Report yang dibaca:

1. Meta Redis lewat proxy, 20.000 dolar AS. Proxy salah konfigurasi meneruskan request ke Redis internal. https://bugbounty.wiki/r/meta-facebook-trying-to-hack-redis-via-http-requests
2. Google Caja, 13.337 dolar AS. Fetch berjalan dari jaringan internal dan mencapai Borglet. https://opnsec.com/tag/ssrf/feed/
3. Reddit proxy terekspos, 7.500 dolar AS. Header Host membuka domain internal karyawan. https://bugbounty.wiki/r/reddit-exposed-proxy-allows-to-access-internal-reddit-domains
4. Kubernetes controller manager, 5.000 dolar AS. URL provisioner pelanggan dipakai controller provider untuk request internal. https://bugbounty.wiki/reports?class=ssrf&sort=bounty
5. Slack TURN, 3.500 dolar AS. Server TURN memproxy TCP ke metadata dan jaringan privat. https://hackerone.com/reports/333419

Root cause: komponen yang duduk di perimeter tepercaya menerima penunjuk tujuan dari pihak yang kurang tepercaya, berupa header Host, URL backend, alamat TURN, atau URL provisioner, tanpa allowlist upstream yang ketat.

Posisi penyerang: anonim ke proxy terekspos, pengguna media, atau pelanggan cluster terkelola yang memang boleh membuat resource tetapi tidak boleh menunjuk jaringan provider.

Batas keamanan yang ditembus: dari internet atau tenant pelanggan ke domain internal, database internal, metadata, dan control plane provider.

Bentuk bukti yang dibayar: respons layanan internal, perintah database yang jalan, halaman status internal, atau jangkauan TCP ke rentang privat yang terkunci kontrol. Nama internal yang hanya bisa di-resolve belum cukup.

Batas versi yang cuma dihargai rendah atau informasional: proxy yang hanya meneruskan ke upstream publik yang memang dimaksudkan, dan callback dari IP egress publik seperti kasus Mozilla Hubs yang ternyata bukan IP internal.

Daftar cek varian:

1. Cari proxy di port tinggi dengan sertifikat atau respons yang tidak cocok dengan hostnya.
2. Uji header Host bernilai nama internal yang ditemukan dari certificate transparency.
3. Uji URL backend, resturl, dan alamat provisioner pada layanan terkelola.
4. Uji relay media dan TURN ke rentang privat dan metadata.
5. Uji layanan scanner dan fetch yang ternyata berjalan di jaringan internal.
6. Buktikan sifat internal alamat tujuan, jangan mengandalkan klaim IP bocor.

## Pola cadangan

Pola skema alternatif ke layanan non HTTP, lemah. Bukti 3 report, GitLab import skema file 22.300 dolar AS, Yahoo gopher ke Redis 15.000 dolar AS, Apache UNC Windows 4.920 dolar AS. Belum mencapai 5 report, jadi belum kartu kuat, tetapi variannya wajib dicek pada import dan fetch yang menerima skema bebas.

Pola blind SSRF oracle pemetaan internal, lemah sebagai kartu sendiri. Bukti Reddit Matrix preview 6.000 dolar AS dan Google Cloud Monitoring oracle 31.337 dolar AS, ditambah blind berbayar lain yang konteks internalnya jelas. Oracle yang dibayar selalu mengunci layanan atau isi internal, oracle timing tanpa kontrol gugur seperti kasus Mozilla Pocket yang ternyata caching.

Pola fetch membawa kredensial ke host penyerang, lemah. Bukti Google MCP Toolbox token OAuth 9.760,44 dolar AS dan Apache UNC hash NTLM 4.920 dolar AS. Butuh report tambahan sebelum jadi kartu kuat.

Pola SSRF admin konfigurasi, lemah dan sering negatif. Nextcloud SMTP berakhir Informative karena admin tepercaya bisa eksekusi kode, dan kebijakan Mattermost yang dicari searah. Hanya hidup bila admin tenant terbukti bukan admin host.

## Batas negatif yang mengikat semua kartu

Tiga belas pembanding negatif diringkas di file riset negatif. Batas berulangnya fetch publik memang fitur, callback dan pingback DNS bukan dampak, blind harus naik jadi isi atau aksi internal, localhost saja bisa known issue, admin penuh yang bisa eksekusi kode memutus klaim, konfigurasi nondefault yang membuka lokal membunuh klaim, perbedaan timing bisa berasal dari cache, dan IP egress publik bukan IP internal. Kartu kuat di file ini semuanya melewati batas itu dengan isi internal, kredensial, atau jangkauan perimeter yang terbukti.

## Ringkasan hitungan kelas

36 report berbayar nominal jelas, 17 program, HackerOne 22, Google VRP dan Google Cloud VRP 7, Meta direct 2, writeup program lain di bugbounty.wiki 5. Pembanding negatif 13 kasus, 7 report individual dan 6 kasus kebijakan program. Kartu kuat 6, tiap kartu minimal 5 report, minimal 3 program, minimal 3 report independen, dan minimal 1 berbayar nominal jelas. Pola cadangan 4, semuanya ditandai lemah.
