# Subdomain takeover

Kartu di file ini lolos syarat kuat. Tiap kartu dicek ke minimal 5 report asli, minimal 3 program berbeda, minimal 1 berbayar dengan nominal jelas, dan minimal 3 report independen, sesuai aturan kartu di SKILL.md. Fondasi kelas ini 42 report berbayar nominal jelas dari 27 program bernama plus 1 program diredaksi pada writeup Cyrex, dengan 14 pembanding negatif. Rentang nominalnya 50 sampai 10.000 dolar AS dan mediannya 500 dolar AS. Rincian lengkapnya ada di references/riset-subdomain-takeover-berbayar-2026-12-15.md dan references/riset-subdomain-takeover-negatif-2026-12-15.md.

Syarat kuat pembuka. Yang dibayar adalah klaim resource yang terbukti, bukan dangling DNS yang terlihat bisa diklaim. Hostname korban harus benar benar terikat ke akun penyerang di provider, lalu konten penanda tampil dari hostname itu, atau email dan session akun dummy terbukti berada di tangan penyerang. Dangling tanpa klaim kalah berulang kali di pembanding negatif. Klaim yang terbukti pun bisa nol bila hostname tidak pernah dipakai, tidak ada trafik, tidak ada trust lanjutan, atau policy program mengecualikan primitive takeovernya. Nominal 10.000 dan 5.000 dolar AS di fondasi ini bukan harga takeover polos. Yang 10.000 adalah rantai email SendGrid Uber, yang 5.000 adalah gabungan takeover CloudFront dan cookie SSO Uber.

## Kartu 1. CDN hostname bisa diklaim ulang

Bukti: 6 report, 6 program. Snapchat, Grab, Mozilla, GitLab, WePay, Uber. Nominal jelas yang terbaca 100 sampai 5.000 dolar AS, dengan 5.000 sebagai harga rantai gabungan.

Report yang dibaca:

1. Snapchat Fastly, 3.000 dolar AS. Layanan Fastly dibatalkan tetapi DNS tertinggal dan client lama masih menerima konten dari hostname itu. https://hackerone.com/reports/154425
2. Uber saostatic, 5.000 dolar AS. CloudFront yatim diklaim ulang lalu dirantai cookie SSO bersama, nominal ini harga dua isu gabungan. https://hackerone.com/reports/219205
3. Grab cdn, 1.000 dolar AS. Distribution CloudFront pada hostname CDN resmi dinilai tidak aman. https://hackerone.com/reports/352869
4. Mozilla addons preview CDN, 500 dolar AS. Hostname Fastly belum terdaftar lalu diklaim dan menyajikan konten sendiri. https://hackerone.com/reports/2706358
5. GitLab canary Fastly, 200 dolar AS. Hostname canary pada namespace provider bisa dikendalikan penyerang. https://hackerone.com/reports/716677
6. WePay staging Fastly, 100 dolar AS. Hostname staging perusahaan pembayaran menunjuk Fastly dan bisa diklaim ulang. https://hackerone.com/reports/93106

Root cause: DNS korban masih menunjuk CDN, tetapi hostname atau distribution di provider sudah terhapus atau belum pernah terdaftar. Provider lalu mengizinkan akun lain menambahkan hostname yang sama ke distribution miliknya.

Posisi penyerang: pihak luar dengan akun provider biasa, tanpa akun korban. Snapchat dan Mozilla menunjukkan klaim di provider adalah langkah penentunya.

Batas keamanan yang ditembus: kepercayaan browser dan client pada hostname CDN resmi, termasuk client lama yang masih meminta konten ke hostname itu.

Bentuk bukti yang dibayar: hostname berhasil diklaim di akun provider penyerang dan konten penanda tampil dari subdomain korban. Harga naik bila hostname masih menerima trafik client nyata seperti Snapchat, atau dirantai cookie SSO seperti Uber. Pisahkan harga rantai gabungan dari harga takeover polos saat menilai temuan.

Batas versi yang cuma dihargai rendah atau informasional: fingerprint unknown domain tanpa klaim, hostname canary dan staging tanpa trafik yang dihargai 100 sampai 200 dolar AS, dan klaim lintas akun yang provider modern tandai tidak rentan. Status provider harus dicek saat hunt, bukan mengandalkan fingerprint lama.

Daftar cek varian:

1. Inventaris CNAME dan alias yang menunjuk CDN, lalu cek apakah hostname korban masih terdaftar di provider itu.
2. Klaim hostname di akun provider sendiri dan sajikan file penanda dari subdomain korban.
3. Cari bukti trafik, tautan resmi, dan client lama yang masih memakai hostname itu.
4. Cek cookie parent domain dengan akun dummy sendiri bila hostname berada di bawah domain utama yang punya session.
5. Cek apakah sertifikat TLS bisa terbit untuk hostname hasil klaim dan apakah CAA menghalanginya.
6. Catat nama hostname apa adanya, karena CDN brand dan hostname canary dihargai sangat berbeda.

## Kartu 2. Bucket storage tidak diklaim

Bukti: 6 report, 6 program. Lyst, Affirm, Shopify, X, TikTok, Razer. Nominal jelas yang terbaca 200 sampai 1.000 dolar AS.

Report yang dibaca:

1. Lyst storybook, 1.000 dolar AS. Bucket S3 tidak diklaim lalu static hosting menyajikan konten dari subdomain korban. https://hackerone.com/reports/779442
2. Affirm subdomain www, 500 dolar AS. Bucket S3 hilang lalu didaftarkan ulang dan konten penyerang tersaji. https://hackerone.com/reports/1297689
3. Shopify s3, 500 dolar AS. Alias DNS menunjuk bucket cloud storage tidak diklaim lalu bucket berpindah tangan. https://hackerone.com/reports/207576
4. X TweetDeck users, 420 dolar AS. Bucket S3 users-tweetdeck-com didaftarkan ulang dan konten sendiri diunggah. https://hackerone.com/reports/42236
5. TikTok Musical.ly, 200 dolar AS. Bucket Amazon S3 pada domain warisan tidak diklaim. https://hackerone.com/reports/1102537
6. Razer iosota, 200 dolar AS. Dangling DNS ke Amazon S3 dibuktikan pada hostname update. https://hackerone.com/reports/813313

Root cause: nama bucket yang ditunjuk DNS sudah hilang atau belum pernah dibuat. Nama bucket bersifat global di provider, jadi pihak luar bisa mendaftarkan nama yang sama lalu mengaktifkan static hosting.

Posisi penyerang: pihak luar dengan akun cloud biasa. Tidak perlu akun korban dan tidak perlu akses ke aplikasi korban.

Batas keamanan yang ditembus: origin subdomain korban. Konten penyerang tampil dari hostname tepercaya yang namanya menyiratkan aset resmi, penyimpanan resmi, atau distribusi update.

Bentuk bukti yang dibayar: bucket berhasil didaftarkan ulang dan konten penanda tampil dari subdomain korban. Region dan endpoint penting, kasus Affirm menunjukkan redirect region bisa membuat PoC terlihat setengah jalan bila hanya membuka subdomain. Dampak naik bila bucket menyajikan script, aset aplikasi, atau halaman yang dipercaya origin lain.

Batas versi yang cuma dihargai rendah atau informasional: bucket yang hanya menyajikan halaman statis tanpa script dan tanpa trust lanjutan berkumpul di 200 sampai 500 dolar AS. Razer membayar walau ringkasan program menyebut subdomain takeover sendiri sebenarnya tidak masuk scope, jadi report itu bukan bukti semua program menerima kelas ini. Klaim cookie dan OAuth yang hanya disebut sebagai kemungkinan, seperti pada Affirm, tidak menaikkan harga.

Daftar cek varian:

1. Baca nama bucket persis dari rantai CNAME, termasuk akhiran yang diredaksi di report publik.
2. Cek region bucket dan endpoint static hostingnya sebelum menyimpulkan klaim gagal.
3. Daftarkan bucket dengan nama yang sama dan sajikan file penanda yang tidak berbahaya.
4. Cari aplikasi, script, dan halaman resmi yang masih memuat aset dari hostname itu.
5. Cek domain warisan hasil akuisisi dan layanan yang sudah ditutup, karena audit DNSnya sering luput.
6. Cek cookie scope dan whitelist redirect hanya dengan akun dummy, jangan mengklaimnya dari kemungkinan.

## Kartu 3. PaaS app atau site terhapus, DNS tertinggal

Bukti: 5 report, 4 program bernama plus 1 program diredaksi. Shipt, Shopify, Augur, Enter, dan program diredaksi lewat Cyrex. Nominal jelas yang terbaca 250 sampai 3.000 dolar AS, dengan 3.000 sebagai harga rantai session.

Report yang dibaca:

1. Program diredaksi lewat Cyrex, 3.000 dolar AS. Subdomain test menunjuk nama azurewebsites.net yang diklaim lalu dirantai session ASP bersama. https://cyrex.tech/resources/insights/cyrex-engineers-at-work-bug-bounty-write-up
2. Shipt test, 750 dolar AS. Heroku instance test ditinggalkan dan bisa diklaim ulang walau tidak terhubung produksi. https://hackerone.com/reports/387760
3. Enter romit.io, 513 dolar AS. Mapping WordPress.com belum diklaim lalu penyerang membayar mapping dan mengambil kontrol. https://hackerone.com/reports/173681
4. Shopify tim-exclusive, 500 dolar AS. DNS menunjuk Heroku instance tidak diklaim yang bisa dibuat ulang penyerang. https://hackerone.com/reports/424669
5. Augur slack, 250 dolar AS. Record tertinggal sesudah migrasi ke Discord dan menunjuk halaman GitHub Pages yang tidak ada. https://hackerone.com/reports/382995

Root cause: app, site, atau mapping di provider sudah dihapus atau tidak pernah diklaim, tetapi DNS korban masih menunjuk nama resource itu. Nama app yang bebas bisa dibuat ulang oleh akun lain, lalu custom domain korban terikat ke akun penyerang.

Posisi penyerang: pihak luar dengan akun provider biasa. Pada Enter penyerang bahkan membayar mapping di provider, dan pembayaran itu yang membuat klaimnya nyata.

Batas keamanan yang ditembus: hostname resmi yang appnya sudah mati, termasuk subdomain test, kampanye, komunitas, dan brand.

Bentuk bukti yang dibayar: app atau site baru dengan nama yang sama berhasil dibuat dan konten penanda tampil dari hostname korban. Shipt membuktikan hostname test yang tidak terhubung produksi tetap bisa dibayar 750 dolar AS. Cyrex membuktikan harga naik tajam bila session dipakai bersama di semua subdomain.

Batas versi yang cuma dihargai rendah atau informasional: hostname yang tidak pernah dipakai bisa nol walau klaim terbukti, seperti Shopify blog.exchangemarketplace.com di pembanding negatif. Nama provider yang mirip juga bisa false positive, kasus Codementor gugur karena DNS menunjuk herokussl.com sedangkan yang didaftarkan herokuapp.com. Baca rantai CNAME persis huruf demi huruf.

Daftar cek varian:

1. Petakan subdomain test, staging, docs, slack, storybook, dan microsite lama.
2. Cari riwayat migrasi layanan, karena DNS lama sesudah migrasi sering masih bisa diklaim.
3. Cocokkan nama app atau site dengan target CNAME persis, jangan mengandalkan kemiripan nama provider.
4. Buat app atau site dengan nama yang sama dan buktikan hostname korban menyajikan konten penanda.
5. Kumpulkan bukti riwayat pemakaian, tautan resmi, dan trafik hostname sebelum submit.
6. Cek session bersama semua subdomain hanya dengan akun dummy sendiri.

## Kartu 4. SaaS custom domain tanpa verifikasi kepemilikan cukup

Bukti: 7 report, 5 program. HackerOne, Cloudflare, GitLab, Snapchat, Razer. Nominal jelas yang terbaca 250 sampai 1.125 dolar AS.

Report yang dibaca:

1. Cloudflare r2.dev, 1.125 dolar AS. Fitur R2 custom domains dipakai mengikat subdomain platform ke akun penyerang. https://hackerone.com/reports/1700276
2. HackerOne info.hacker.one lewat Unbounce, 1.000 dolar AS. Celah API Unbounce mengklaim domain pelanggan yang DNSnya menunjuk unbouncepages.com. https://hackerone.com/reports/202767
3. HackerOne subdomain hacker.one lewat Instapage, 1.000 dolar AS. Celah CNAME Instapage mengambil subdomain korban ke akun penyerang. https://hackerone.com/reports/159156
4. GitLab Pages, 750 dolar AS. Custom domain bisa diklaim pada repo sebelum domain benar benar menunjuk GitLab, membuka hijack massal. https://hackerone.com/reports/312118
5. HackerOne info.hacker.one takeover keempat, 500 dolar AS. Bypass perbaikan Unbounce memakai kombinasi endpoint dan parameter baru. https://hackerone.com/reports/220002
6. Snapchat UserVoice, 250 dolar AS. Instance feedback tidak diklaim sehingga bisa didaftarkan ulang. https://hackerone.com/reports/269109
7. Razer helpdesk Zendesk, 250 dolar AS. Zendesk instance tidak diklaim dan bisa didaftarkan ulang. https://hackerone.com/reports/810807

Root cause: provider hanya melihat CNAME ada, atau bahkan tidak memverifikasi kepemilikan domain, lalu mengizinkan akun lain mengikat hostname korban. Ini berbeda dari resource yatim karena resource korban bisa saja masih ada, celahnya ada pada verifikasi provider.

Posisi penyerang: pengguna SaaS biasa dengan akun sendiri di provider yang sama. Celah API dan alur klaim custom domain adalah permukaan utamanya.

Batas keamanan yang ditembus: hostname pelanggan lain di provider yang sama, terutama helpdesk, landing page, feedback, status page, dan site builder yang dipercaya user.

Bentuk bukti yang dibayar: hostname korban terikat ke akun penyerang dan konten penanda tampil dari hostname itu. Bypass perbaikan sesudah fix pertama tetap dibayar pada info.hacker.one keempat, tetapi nominalnya turun karena kelasnya sudah dikenal program.

Batas versi yang cuma dihargai rendah atau informasional: provider yang menuntut verifikasi kepemilikan mematahkan takeover walau CNAME terlihat dangling, seperti 8x8 docs.jitsi.net yang verifikasi domainnya gagal. Pengulangan kelas yang sudah dikenal program dihargai lebih rendah atau nol. Klaim terbukti pada hostname yang tidak pernah dipakai juga bisa nol.

Daftar cek varian:

1. Petakan helpdesk, landing page, feedback, status page, dan site builder yang memakai custom domain.
2. Uji alur klaim custom domain sampai selesai, termasuk verifikasi TXT, pada domain dummy sendiri dulu.
3. Cari endpoint API klaim yang menerima domain tanpa membuktikan kepemilikan.
4. Uji klaim domain sebelum DNS menunjuk provider, karena urutan itu membuka klaim massal seperti GitLab Pages.
5. Sesudah fix provider, uji kombinasi endpoint dan parameter baru sebagai bypass perbaikan.
6. Sajikan file penanda di path yang tidak mengganggu dan catat hostname masih dalam penguasaan saat triage.

## Kartu 5. Delegasi DNS dan record yatim lintas jenis

Bukti: 5 report, 5 program. Kubernetes, Reddit, Mail.ru, Acronis, Snapchat. Nominal jelas yang terbaca 100 sampai 500 dolar AS.

Report yang dibaca:

1. Reddit reddit.ru, 500 dolar AS. DNS hijacking pada domain negara membuat kontrol nama bisa berpindah. https://hackerone.com/reports/1226891
2. Mail.ru supportlocal, 500 dolar AS. Subdomain terdelegasi ke cloud eksternal dan bisa diklaim pihak lain. https://hackerone.com/reports/1054765
3. Kubernetes api canary k8s.io, 250 dolar AS. NS delegation yatim di Route 53 membuat zona anak bisa dikendalikan pihak lain. https://hackerone.com/reports/746000
4. Snapchat sc-cdn.net, 250 dolar AS. MX yatim lalu mailbox GoDaddy dibeli peneliti dan bisa kirim terima email domain itu. https://hackerone.com/reports/168476
5. Acronis www.cyberlynx.lu, 100 dolar AS. Domain utama diambil alih, dicatat sebagai silang batas kelas. https://hackerone.com/reports/1256389

Root cause: delegasi NS, record MX, atau delegasi ke cloud eksternal tertinggal sesudah zona, mailbox, atau layanan aslinya dihapus. Pihak lain lalu membuat zona atau mailbox yang sama dan mengendalikan nama di bawah delegasi itu.

Posisi penyerang: pihak luar yang bisa membuat hosted zone, akun cloud, atau mailbox di provider tujuan delegasi.

Batas keamanan yang ditembus: zona anak di bawah delegasi, bukan cuma satu halaman web. Kontrol zona membuka record web, mail, dan verifikasi untuk nama di bawahnya, sedangkan MX yatim membuka email masuk dan keluar.

Bentuk bukti yang dibayar: zona atau mailbox benar benar bisa dibuat dan dikendalikan, dibuktikan record penanda atau mailbox yang bisa kirim dan terima. Snapchat dibayar karena mailboxnya nyata, bukan karena record MX terlihat asing.

Batas versi yang cuma dihargai rendah atau informasional: SERVFAIL dan record NS yang terlihat asing tanpa kontrol zona belum cukup. CNAME ke TLD yang belum terdaftar hanya teoretis dan dinilai berat serta mahal pada Affirm. Hosted zone di luar domain inti program ditolak policy Agoda. Harga kartu ini rendah sampai menengah karena tidak ada rantai session atau isi email organisasi yang dibuktikan.

Daftar cek varian:

1. Inventaris record NS, MX, dan delegasi ke cloud eksternal, bukan cuma CNAME web.
2. Cek apakah hosted zone anak bisa dibuat di akun provider sendiri.
3. Buat record penanda di bawah delegasi dan buktikan resolusinya dari luar.
4. Untuk MX yatim, buktikan mailbox bisa menerima email uji dan mengirim dengan header lengkap.
5. Cek zona itu berada di domain inti program, karena policy bisa menolak zona di luar domain inti.
6. Pisahkan domain utama dari subdomain sempit saat menilai severity dan scope.

## Kartu 6. Rantai trust lanjutan, cookie scope dan email

Bukti: 5 report, 4 program bernama plus 1 program diredaksi. Uber, Cyrex, Mozilla, Snapchat. Nominal jelas yang terbaca 250 sampai 10.000 dolar AS.

Report yang dibaca:

1. Uber em.uber.com lewat SendGrid, 10.000 dolar AS. Inbound Parse belum diklaim lalu webhook penyerang menerima isi email subdomain. https://hackerone.com/reports/156536
2. Uber saostatic, 5.000 dolar AS. CloudFront yatim dirantai cookie session sementara untuk semua subdomain uber.com. https://hackerone.com/reports/219205
3. Program diredaksi lewat Cyrex, 3.000 dolar AS. Azure Websites test diklaim lalu session ASP bersama berujung account takeover. https://cyrex.tech/resources/insights/cyrex-engineers-at-work-bug-bounty-write-up
4. Mozilla subdomain firefox.com, 500 dolar AS. Hostname provider belum terdaftar diklaim, lalu cookie sangat besar mengganggu www.firefox.com. https://hackerone.com/reports/2899858
5. Snapchat sc-cdn.net, 250 dolar AS. MX yatim dan mailbox nyata bisa mengirim serta menerima email domain itu. https://hackerone.com/reports/168476

Root cause: subdomain hasil takeover masih berada di dalam trust domain utama. Session cookie diterbitkan untuk parent domain atau dipakai bersama semua subdomain, atau hostname email belum diklaim di provider sehingga webhook dan mailbox penyerang menerima email organisasi.

Posisi penyerang: pemilik subdomain hasil takeover, atau pemilik akun provider email biasa seperti SendGrid dan GoDaddy pada kasus Uber dan Snapchat.

Batas keamanan yang ditembus: session SSO dan akun user di layanan lain, isi email masuk subdomain, dan ketersediaan domain utama pada kasus cookie bloat Mozilla.

Bentuk bukti yang dibayar: cookie akun dummy terbaca atau aksi atas nama akun dummy berhasil, email uji benar benar diteruskan ke webhook penyerang, atau mailbox terbukti bisa kirim dan terima. Mozilla hanya membuktikan gangguan ketersediaan dari cookie bloat, bukan pencurian session cookie, dan beda itu harus ditulis apa adanya. Buktikan email dengan alamat uji dan email uji, jangan membuka isi email organisasi.

Batas versi yang cuma dihargai rendah atau informasional: cookie dan OAuth yang hanya disebut sebagai kemungkinan tidak dihitung, seperti pada Affirm. Hostname yang masuk akun provider email tanpa intersepsi atau pengiriman terbukti juga belum cukup, seperti Bitwarden email.bitwarden.com. SPF yang longgar sendirian ditolak policy Agoda dan Intigriti. Mengklaim hostname web tidak otomatis membuktikan bisa mengirim email sah.

Daftar cek varian:

1. Baca atribut Domain pada session cookie dan cek apakah cookie parent domain sampai ke subdomain hasil takeover.
2. Buktikan dampak cookie hanya dengan akun dummy sendiri, termasuk session fixation bila memang terbukti.
3. Cek cookie bloat dari subdomain sebagai gangguan ketersediaan, pisahkan dari pencurian session.
4. Untuk email, klaim hostname di provider lalu buktikan webhook menerima email uji atau mailbox bisa kirim terima.
5. Sertakan header lengkap dan status verifikasi domain di provider untuk bukti pengiriman email.
6. Cek SPF, DKIM, dan alignment pada pesan uji, jangan berhenti di record yang terlihat longgar.

## Pola cadangan

Pola OAuth redirect murni, lemah sebagai kartu sendiri. Di riset ini tidak ada report berbayar ternominal yang ketemu untuk OAuth redirect murni, jadi fondasinya tipis dan pola ini tinggal cadangan. Contoh terkuatnya justru negatif, Microsoft Azure DevOps dengan hostname cloudapp yang bisa diklaim dan wildcard reply_to yang membuat token bisa mendarat di endpoint penyerang, hasilnya nol karena MSRC menyatakan temuan di luar scope sebab bergantung pada subdomain takeover. https://www.binarysecurity.no/posts/2022/11/azure-devops-takeover OAuth hanya hidup sebagai jalur eskalasi yang dibuktikan per program, hostname hasil takeover ada di whitelist redirect dan code atau token akun dummy benar benar mendarat di endpoint penyerang, sesudah policy program soal primitive takeover dibaca.

Pola email murni, lemah sebagai kartu sendiri. Email hanya punya 2 report berbayar ternominal yang kuat, Uber SendGrid 10.000 dolar AS dan Snapchat MX 250 dolar AS, jadi fondasinya tipis untuk kartu mandiri dan email dibahas sebagai jalur rantai pada Kartu 6. Standar buktinya jelas dari policy Square lewat Bugcrowd, MX takeover Mailgun Not Applicable kecuali domain terverifikasi dan penyerang bisa mengirim pesan sungguhan dengan header lengkap. Masuk akun provider saja belum sama dengan membaca email organisasi, seperti Bitwarden yang subdomainnya tidak dipakai dan intersepsinya tidak ditunjukkan.

## Batas negatif yang mengikat semua kartu

Empat belas pembanding negatif diringkas di file riset negatif, 9 kasus individual dan 5 kasus kebijakan program. Batas berulangnya satu, dangling DNS tanpa klaim kalah. Sifchain hanya menunjukkan CNAME ke Vercel tanpa klaim, Acronis mengandalkan keterangan support Marketo tanpa takeover aktual, Gratipay dinilai bukan isu, Affirm hanya teoretis lewat TLD belum terdaftar, dan 8x8 gagal di verifikasi domain provider. Klaim terbukti pun bisa nol bila hostname tidak pernah dipakai seperti Shopify blog.exchangemarketplace.com, salah target CNAME seperti Codementor, atau subdomain email tidak dipakai dan intersepsi tidak ditunjukkan seperti Bitwarden. Rantai teknis yang sempurna tetap kalah oleh policy yang mengecualikan primitive takeover, seperti Microsoft Azure DevOps. Policy Intigriti lewat Aikido menyatakan takeover tanpa mengambil alih subdomain di luar scope, policy Shopify menilai dangling dari kemungkinan record benar benar diambil, trafik ke hostname, dan tujuan domain, policy Agoda menolak SPF dan hosted zone di luar domain inti, policy Square menuntut pesan sungguhan untuk MX Mailgun, dan policy Goldman Sachs menuntut PoC HTML berisi username yang masih dalam penguasaan. Kartu kuat di file ini semuanya melewati batas itu dengan klaim resource terbukti, konten penanda, trafik atau trust lanjutan, dan policy yang dibaca sebelum submit.

## Ringkasan hitungan kelas

42 report berbayar nominal jelas, 27 program bernama plus 1 program diredaksi, rentang 50 sampai 10.000 dolar AS, median 500 dolar AS. Pembanding negatif 14 kasus, 9 kasus individual dan 5 kasus kebijakan program. Kartu kuat 6, CDN hostname klaim ulang 6 report, bucket storage 6 report, PaaS app atau site terhapus 5 report, SaaS custom domain 7 report, delegasi DNS dan record yatim 5 report, rantai trust cookie dan email 5 report. Pola cadangan 2, OAuth redirect murni dan email murni, keduanya ditandai lemah karena fondasinya tipis.
