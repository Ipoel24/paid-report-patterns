# Riset report RCE berbayar, 15 Des 2026

## Angka dulu

33 report inti terverifikasi berbayar, dari 20 program berbeda. Rinciannya 28 report HackerOne, 2 report Bugcrowd, dan 3 report Google VRP. Programnya Snapchat, PayPal, PlayStation, GitLab, Basecamp, Mozilla, Uber, LY Corporation, HackerOne, PortSwigger Web Security, Aiven Ltd, Algolia, Evernote, Kubernetes, 8x8, Internet Bug Bounty, RubyGems, Asana, OpenAI, dan Google.

Batas kelas yang dipakai: eksekusi kode atau perintah di server atau host korban. Command injection, code injection, deserialization berujung eksekusi, template injection berujung eksekusi, file upload berujung eksekusi, dan plugin atau extension yang menjalankan kode penyerang di host masuk kelas ini. Request server tanpa eksekusi adalah SSRF dan tidak dihitung. Login tanpa kredensial adalah auth bypass dan tidak dihitung. Rantai SSRF atau auth bypass berujung RCE hanya dicatat bila dampak eksekusinya yang dibayar, dan silangnya disebut satu kalimat. XSS murni di browser korban tidak dihitung kecuali terbukti lanjut eksekusi di host.

Catatan sumber apa adanya. Pintu masuknya lesson RCE bugbounty.wiki, lalu tabel report disclosed yang menampilkan status, program, tanggal disclosed, dan bounty, lalu halaman disclosure Bugcrowd asli, liputan SecurityWeek, dan writeup Google VRP yang diliput media. Detail mekanisme beberapa report HackerOne dibaca dari halaman analisis report publik, jadi mekanisme di file ini ditulis kata sendiri dan tidak diklaim sebagai kata triager. Payout dan status bertumpu pada tabel disclosed dan halaman yang menampilkan nominalnya.

Intigriti, YesWeHack, dan Microsoft MSRC ikut dicari. Yang ketemu dari tiga platform itu bentuknya perbandingan platform, panduan umum, dan tabel reward program, bukan report spesifik dengan payout per report yang terbaca. Karena itu tidak ada report dari tiga platform itu yang dihitung. Direct maintainer dan advisory vendor juga dicari, yang terhitung hanya Google VRP lewat writeup peneliti dan liputan yang menampilkan nominalnya.

## Daftar inti

### 1. Snapchat, API Kubernetes publik memberi eksekusi cluster admin

Platform HackerOne. Disclosed 29 Jul 2021. Payout 25.000 dolar AS.
URL asli https://hackerone.com/reports/455645

Posisi penyerang anonim dari internet. Batas yang ditembus API Kubernetes internal yang terekspos publik tanpa auth efektif. Peneliti menjalankan job sebagai cluster admin dan mengambil kredensial internal dari cluster itu. Bukti dampaknya eksekusi workload di cluster korban plus kredensial internal yang terbaca. Diterima karena layanan manajemen cluster yang seharusnya internal bisa diperintah orang luar sampai menjalankan kode dan membaca secret.

Pola layanan manajemen atau konsol eksekusi terekspos tanpa auth.

### 2. PayPal, nama package internal bisa diklaim di registry publik

Platform HackerOne. Disclosed 9 Feb 2021. Payout 30.000 dolar AS.
URL asli https://hackerone.com/reports/925585

Posisi penyerang tanpa akun. Batas yang ditembus rantai build internal yang percaya nama package. Nama library internal belum diklaim di registry publik, peneliti mendaftarkan nama itu dan mengamati unduhan oleh proyek internal. Bukti yang terbayar adalah unduhan package penyerang oleh proyek internal, reportnya tidak menyatakan kode jahat benar benar dieksekusi. Diterima karena package yang diunduh proses install atau build menjalankan scriptnya di host yang memasangnya, jadi klaim nama itu sendiri sudah membuka jalan eksekusi supply chain.

Pola dependency confusion, nama package internal diklaim dari registry publik.

### 3. PlayStation, website menjalankan kode di mesin aplikasi PlayStation Now

Platform HackerOne. Disclosed 4 Dec 2020. Payout 15.000 dolar AS.
URL asli https://hackerone.com/reports/873614

Posisi penyerang pemilik website yang dikunjungi korban selagi aplikasi PlayStation Now berjalan. Batas yang ditembus layanan WebSocket lokal aplikasi desktop yang tidak memvalidasi origin. Website bicara ke layanan lokal itu, mengarahkan komponen Electron memuat URL penyerang, dan integrasi Node memungkinkan eksekusi proses di mesin korban. Bukti dampaknya proses berjalan di host korban dari kunjungan website biasa. Diterima karena konten web tidak tepercaya menembus ke eksekusi host lewat jembatan lokal aplikasi desktop.

Pola klien desktop lokal terekspos ke web.

### 4. GitLab, flag injection Git menulis file SSH key layanan

Platform HackerOne. Disclosed 19 Dec 2019. Payout 12.000 dolar AS.
URL asli https://hackerone.com/reports/658013

Posisi penyerang satu akun biasa. Batas yang ditembus pemisahan argumen perintah Git di server. Parameter ref pencarian wiki blob masuk ke perintah Git tanpa perlindungan option parsing, Git menulis data commit ke file pilihan penyerang, dan file itu dipakai mengubah SSH key akun layanan Git. Bukti dampaknya akses sebagai akun layanan Git di host. Diterima karena input pengguna berubah jadi opsi tool eksternal, lalu tulis file sensitif berujung akses shell.

Pola argument injection ke tool eksternal berujung tulis file sensitif.

### 5. GitLab, upload gambar memicu ExifTool menjalankan Perl

Platform HackerOne. Disclosed 14 May 2021. Payout 20.000 dolar AS.
URL asli https://hackerone.com/reports/1154542

Posisi penyerang satu akun yang bisa melampirkan file. Batas yang ditembus pembersihan metadata gambar di server. Ekstensi file dipercaya padahal ExifTool membaca format dari isi file, file DjVu dengan anotasi jahat mengevaluasi Perl saat metadata dibersihkan. Bukti dampaknya reverse shell sebagai akun layanan GitLab. Diterima karena file yang tampak gambar biasa mencapai evaluator kode di parser server.

Pola file upload masuk parser atau converter server.

### 6. GitLab, opsi inline Kramdown mengendalikan renderer sampai class loading

Platform HackerOne. Disclosed 20 Apr 2021. Payout 20.000 dolar AS.
URL asli https://hackerone.com/reports/1125425

Posisi penyerang pengguna dengan akses push wiki. Batas yang ditembus rendering halaman wiki di server. Opsi inline Kramdown mengendalikan konfigurasi formatter Rouge, mencapai pemuatan kelas Ruby dan driver, dan file Ruby hasil upload dieksekusi saat halaman dirender. Bukti dampaknya kode penyerang berjalan di proses server saat render. Diterima karena konten pengguna mengendalikan opsi parser sampai memuat dan menjalankan kode.

Pola konten pengguna mengendalikan opsi parser atau renderer.

### 7. Basecamp, foto profil PostScript masuk Ghostscript rentan

Platform HackerOne. Disclosed 26 Nov 2020. Payout 5.000 dolar AS.
URL asli https://hackerone.com/reports/365271

Posisi penyerang satu akun. Batas yang ditembus konversi gambar server. Upload foto profil menerima file PostScript atau EPS yang diganti ekstensi gambar, konversi memakai Ghostscript versi rentan, dan perintah berjalan saat konversi. Bukti dampaknya eksekusi perintah di host aplikasi. Diterima karena format file yang tidak seharusnya diterima mencapai interpreter server yang rentan.

Pola file upload masuk converter server.

### 8. GitLab, import GitHub berantai deserialization sesi sampai perintah server

Platform HackerOne. Disclosed 6 Oct 2022. Payout 33.510 dolar AS.
URL asli https://hackerone.com/reports/1679624

Posisi penyerang satu akun yang bisa memulai import repo GitHub. Batas yang ditembus pemrosesan respons import di server. Respons import yang dibuat khusus memasok resource bersarang, method yang dioverride membuat data penyerang terencode sebagai perintah Redis, lalu dirantai deserialization sesi sampai eksekusi perintah. Bukti dampaknya perintah berjalan di server GitLab. Diterima karena data import dari luar diperlakukan sebagai struktur tepercaya sampai mencapai sink eksekusi. Ini silang deserialization berujung eksekusi dan inti yang dibayar eksekusinya.

Pola import eksternal masuk deserializer server.

### 9. GitLab, path arsip bulk import masuk perintah shell

Platform HackerOne. Disclosed 13 Sep 2022. Payout 33.510 dolar AS.
URL asli https://hackerone.com/reports/1609965

Posisi penyerang satu akun, dengan prasyarat bulk import aktif di instance. Batas yang ditembus perintah shell pengukur ukuran arsip. Path arsip yang bisa dikendalikan masuk ke string perintah, metakarakter shell menjalankan perintah penyerang saat import. Bukti dampaknya eksekusi perintah di server selama proses import. Diterima walau ada prasyarat feature flag, karena akun biasa mencapai shell server lewat path yang seharusnya data.

Pola input pengguna masuk string shell tanpa pemisahan argumen.

### 10. Mozilla, filter GraphQL berubah jadi evaluator JavaScript

Platform HackerOne. Disclosed 5 Aug 2026. Payout 12.000 dolar AS.
URL asli https://hackerone.com/reports/3782701

Posisi penyerang anonim. Batas yang ditembus filter query GraphQL di web server Taskcluster. Filter meneruskan JSON klien ke library query yang mengompilasi predicate string menjadi JavaScript. Bukti dampaknya eksekusi perintah dan akses secret environment terbukti. Diterima karena argumen filter yang seharusnya data berubah jadi kode yang dievaluasi server tanpa login.

Pola filter atau query DSL diteruskan ke evaluator kode.

### 11. Uber, referensi package internal Node bisa diklaim publik

Platform HackerOne. Disclosed 24 Feb 2021. Payout 9.000 dolar AS.
URL asli https://hackerone.com/reports/1007014

Posisi penyerang tanpa akun. Batas yang ditembus resolusi package saat install atau build. Referensi package internal Node bisa diklaim di registry publik dengan nama yang sama. Bukti yang terbaca dari sumber adalah PoC package klaim itu, detail eksekusi kode jahat tidak dirinci. Diterima karena package penyerang yang terpasang menjalankan script install di host yang memasangnya.

Pola dependency confusion.

### 12. LY Corporation, package publik versi lebih tinggi menggantikan library privat

Platform HackerOne. Disclosed 5 Jul 2021. Payout 11.500 dolar AS.
URL asli https://hackerone.com/reports/1043385

Posisi penyerang tanpa akun. Batas yang ditembus pemilihan versi package saat build. Package publik nama sama dengan versi lebih tinggi dipilih menggantikan library privat, dan script install package itu bisa jalan di host build. Bukti dampaknya jalur eksekusi di host build lewat package yang terpilih. Diterima karena registry publik menang atas library privat hanya karena nomor versi.

Pola dependency confusion lewat versi lebih tinggi.

### 13. HackerOne, argumen sort pencarian menerima script Painless mentah

Platform HackerOne. Disclosed 17 Jun 2026. Payout 7.000 dolar AS.
URL asli https://hackerone.com/reports/3694007

Posisi penyerang satu akun biasa. Batas yang ditembus argumen sort pencarian yang menerima direktif sort Elasticsearch mentah termasuk script Painless. Uji diferensial urutan hasil membuktikan script berjalan terhadap notifikasi milik sendiri. Akses data pengguna lain tidak ditunjukkan, batas bukti itu dicatat apa adanya. Diterima karena akun biasa bisa menyerahkan script yang dieksekusi server pencarian, walau dampak datanya berhenti di objek sendiri.

Pola argumen query menerima script server mentah.

### 14. PortSwigger, halaman web mencapai debugging scanner sampai perintah sistem

Platform HackerOne. Disclosed 10 Oct 2023. Payout 3.000 dolar AS.
URL asli https://hackerone.com/reports/1274695

Posisi penyerang pemilik halaman web, perlu interaksi dengan scanner yang berjalan. Batas yang ditembus antarmuka remote debugging Chrome headless milik Burp Scanner. Halaman menulis file opsi startup JVM, dan saat aplikasi restart perintah sistem berjalan dengan izin pengguna scanner. Bukti dampaknya eksekusi perintah di host scanner. Diterima karena konten web mencapai permukaan debugging lokal dan mengubahnya jadi eksekusi host. Ini silang clickjacking ke eksekusi host dan inti yang dibayar eksekusinya.

Pola permukaan debugging lokal terekspos ke web.

### 15. GitLab, upload package traversal menulis file otorisasi SSH

Platform HackerOne. Disclosed 7 Jun 2022. Payout 12.000 dolar AS.
URL asli https://hackerone.com/reports/733072

Posisi penyerang satu akun dengan token API dan package registry aktif. Batas yang ditembus penyimpanan package registry. Upload package menerima segmen traversal terencode, menulis di luar storage registry, dan mengubah file otorisasi SSH akun Git. Bukti dampaknya akses shell di instance uji. Diterima karena tulis file di luar direktori mencapai file yang mengendalikan akses shell.

Pola tulis file di luar direktori berujung file otorisasi.

### 16. Aiven, endpoint plan Flink memanggil kelas Java server

Platform HackerOne. Disclosed 8 Nov 2022. Payout 6.000 dolar AS.
URL asli https://hackerone.com/reports/1418891

Posisi penyerang pemanggil yang bisa mencapai API Flink. Batas yang ditembus endpoint plan yang bisa diakses tanpa restriksi cukup dan memanggil kelas Java di server dengan argumen penyerang. Bukti dampaknya reverse shell dari server Flink. Diterima karena API job atau plan yang memang bisa memuat kelas tidak dijaga izin yang sepadan dengan kemampuan eksekusinya.

Pola API job atau plan memuat kelas tanpa cek izin cukup.

### 17. Algolia, secret sesi Rails bocor membuka deserialization

Platform HackerOne. Disclosed 1 Oct 2016. Payout 500 dolar AS.
URL asli https://hackerone.com/reports/134321

Posisi penyerang tanpa akun. Batas yang ditembus penandatanganan sesi Rails. Secret penandatangan terekspos di repo publik, cookie sesi palsu berisi objek serialisasi memicu deserialization server. Bukti dampaknya shell dan tulis file di host aplikasi. Diterima karena secret yang bocor mengubah cookie klien jadi objek yang dieksekusi server.

Pola secret bocor membuka deserialization sesi.

### 18. Evernote, note impor XSS lanjut eksekusi host Windows

Platform HackerOne. Disclosed 21 Nov 2026. Payout 2.000 dolar AS.
URL asli https://hackerone.com/reports/2119149

Posisi penyerang pengirim file note hasil ekspor yang diubah, korban mengimpor note itu. Batas yang ditembus rendering note di aplikasi Windows dan jembatan IPC aplikasi. Konten note dirender sebagai HTML, event handler menjalankan script, dan jembatan IPC membuka program lokal. Bukti dampaknya kalkulator Windows terbukti jalan di host korban. Diterima karena XSS ini terbukti lanjut eksekusi host, bukan berhenti di browser.

Pola konten file impor menjembatani script ke eksekusi host.

### 19. Mozilla, cache CI bisa diganti pihak luar sampai secret bocor

Platform HackerOne. Disclosed 20 Jan 2024. Payout 8.000 dolar AS.
URL asli https://hackerone.com/reports/2255750

Posisi penyerang tanpa akun khusus, lewat repo publik. Batas yang ditembus cache build CI Firefox Accounts yang dipercaya proses build. Link upload cache bisa dipakai ulang mengganti artefak cache tepercaya, build menjalankan konten penyerang. Bukti dampaknya eksekusi di runner build dan secret environment bocor. Diterima karena artefak tepercaya bisa diganti pihak luar dan langsung dieksekusi pipeline.

Pola cache atau artefak CI tepercaya bisa diganti pihak luar.

### 20. Kubernetes, anotasi Ingress menyisipkan konfigurasi NGINX dan Lua

Platform HackerOne. Disclosed 24 Nov 2023. Payout 2.500 dolar AS.
URL asli https://hackerone.com/reports/1728174

Posisi penyerang pengguna Kubernetes yang bisa membuat Ingress. Batas yang ditembus konfigurasi NGINX bersama milik ingress controller. Anotasi configuration snippet menyisipkan konfigurasi dan handler Lua, request ke handler menjalankan perintah di container ingress controller. Bukti dampaknya perintah berjalan di container bersama dan berpotensi mencapai kredensial service account. Diterima karena konfigurasi tenant masuk konfigurasi server bersama yang mengeksekusi kode.

Pola anotasi tenant masuk konfigurasi server bersama.

### 21. 8x8, URL jahat mencapai command injection klien Jitsi Desktop

Platform HackerOne. Disclosed 10 Feb 2023. Payout 777 dolar AS.
URL asli https://hackerone.com/reports/1692603

Posisi penyerang pengirim URL jahat, perlu interaksi korban di Windows. Batas yang ditembus jalur membuka browser di klien desktop. URL penyerang ditangani sampai menjadi command injection di host korban. Bukti dampaknya eksekusi perintah dari interaksi URL, detail uji di sumber yang dibaca terbatas. Diterima karena URL dari luar berubah jadi perintah di mesin pengguna aplikasi.

Pola URL scheme klien desktop masuk shell host.

### 22. Aiven, konfigurasi connector Kafka Connect mencapai deserialization Java

Platform HackerOne. Disclosed 8 Nov 2022. Payout 5.000 dolar AS.
URL asli https://hackerone.com/reports/1529790

Posisi penyerang satu akun yang bisa mengatur connector. Batas yang ditembus properti JAAS connector. Properti itu menerima modul JNDI yang menunjuk LDAP penyerang, respons LDAP memicu deserialization Java dan eksekusi perintah di server Kafka Connect. Bukti dampaknya perintah berjalan di server connector. Diterima karena konfigurasi connector yang seharusnya terbatas mencapai pemuatan kode dari server penyerang. Ini silang outbound lookup ke deserialization dan inti yang dibayar eksekusinya.

Pola konfigurasi integrasi menunjuk server penyerang sampai deserialization.

### 23. Internet Bug Bounty, YAML konfigurasi RDoc direstorasi tanpa batas kelas

Platform HackerOne. Disclosed 29 Mar 2024. Payout 4.860 dolar AS.
URL asli https://hackerone.com/reports/2438265

Posisi penyerang pemilik repo eksternal, korban menjalankan RDoc pada repo itu. Batas yang ditembus restorasi YAML konfigurasi dan cache RDoc. YAML direstorasi tanpa batas kelas, objek serialisasi penyerang menjalankan kode dengan izin proses RDoc. Bukti dampaknya eksekusi kode di mesin yang menjalankan RDoc. Diterima karena file konfigurasi repo tidak tepercaya diperlakukan sebagai objek tepercaya.

Pola YAML load atas data tidak tepercaya.

### 24. Internet Bug Bounty, partial PUT Tomcat mencapai deserialization sesi file

Platform HackerOne. Disclosed 27 Apr 2025. Payout 4.323 dolar AS.
URL asli https://hackerone.com/reports/3031518

Posisi penyerang anonim, dengan prasyarat konfigurasi khusus yang ditulis di depan: default servlet write aktif, sesi file di lokasi default, dan library deserialization yang bisa dipakai. Batas yang ditembus penyimpanan sesi file Tomcat. Partial PUT menaruh data di session storage, deserialization berujung eksekusi. Bukti dampaknya eksekusi kode server pada konfigurasi yang memenuhi prasyarat. Diterima walau prasyaratnya khusus, karena kombinasi konfigurasi itu nyata di lapangan dan hasilnya eksekusi anonim.

Pola deserialization sesi dengan prasyarat konfigurasi.

### 25. 8x8, Automation Builder mengekspos serializer Newtonsoft ke mesin JavaScript

Platform HackerOne. Disclosed 1 Sep 2026. Payout 3.000 dolar AS.
URL asli https://hackerone.com/reports/3861550

Posisi penyerang satu akun terautentikasi. Batas yang ditembus langkah HTTP request di Automation Builder. Objek Newtonsoft terekspos ke mesin JavaScript Jint, respons JSON buatan memengaruhi overload dan pengaturan serializer, lalu deserialization tipe .NET penyerang berjalan termasuk tipe terkait proses. Bukti dampaknya deserialization tipe pilihan penyerang di server. Diterima karena permukaan otomasi memberi kendali atas pengaturan serializer yang seharusnya internal.

Pola pengaturan serializer bisa dikendalikan pengguna.

### 26. RubyGems, parsing checksum gem memakai YAML load tidak aman

Platform HackerOne. Disclosed 9 Nov 2017. Payout 1.500 dolar AS.
URL asli https://hackerone.com/reports/274990

Posisi penyerang pengguna yang bisa upload gem. Batas yang ditembus parsing checksum di server rubygems.org. Jalur itu memakai YAML load tidak aman walau tempat lain sudah safe loader, berantai ke Marshal load. Bukti dampaknya request keluar dari server membuktikan eksekusi, dan PoC jalan dua kali. Diterima karena satu jalur sibling yang tertinggal memakai loader berbahaya atas data upload.

Pola YAML load tidak aman di jalur sibling.

### 27. Kubernetes, YAML klien Java menginstansiasi kelas dari tag

Platform HackerOne. Disclosed 7 Aug 2021. Payout 1.000 dolar AS.
URL asli https://hackerone.com/reports/1167773

Posisi penyerang pemasok dokumen YAML, perlu aplikasi klien memuat YAML itu. Batas yang ditembus utilitas YAML klien Java. SnakeYAML mengizinkan tag yang menginstansiasi kelas Java, dokumen buatan menjalankan kode saat loading. Bukti dampaknya eksekusi kode di proses yang memuat YAML. Diterima karena dokumen data bisa menamai kelas yang dibuat server atau klien.

Pola YAML tag menginstansiasi kelas.

### 28. Basecamp, konfigurasi Bundler mengambil gem internal dari RubyGems publik

Platform HackerOne. Disclosed 10 Aug 2021. Payout 5.000 dolar AS.
URL asli https://hackerone.com/reports/1104874

Posisi penyerang tanpa akun. Batas yang ditembus konfigurasi Bundler yang mengambil gem internal bernama okra dari RubyGems.org publik. Detail mekanisme rinci tidak terbaca di sumber yang dibuka, jadi entri ini hanya mencatat yang terbaca dari judul dan tabel disclosed. Diterima sebagai dependency confusion karena gem internal bisa digantikan package publik yang script installnya jalan di host yang memasangnya.

Pola dependency confusion RubyGems.

### 29. Asana, link embed satu klik berantai sampai eksekusi host Electron

Platform Bugcrowd. Disclosed 6 Nov 2026. Payout 5.000 dolar AS.
URL asli https://bugcrowd.com/disclosures/495cc609-bd77-4f03-a750-f6dbf730673f/1-click-remote-code-execution-via-link-embed

Posisi penyerang pemasok URL iframe Wistia di tempat link bisa diembed, korban klik sekali di embed. Batas yang ditembus rantai embed pihak ketiga dan aplikasi desktop Electron. Parameter plugin memuat JavaScript penyerang, lalu rantai wrapper auth Asana, retarget window, celah V8, prototype pollution main process, updater Squirrel, dan profiler DLL berakhir eksekusi di host korban. Bukti dampaknya kode berjalan di mesin korban dari satu klik embed. Diterima karena konten embed yang tampak pasif mencapai main process aplikasi desktop.

Pola embed pihak ketiga menjembatani web ke host desktop.

### 30. OpenAI, issue GitHub menggerakkan agen Codex sampai rantai backdoor rilis

Platform Bugcrowd. Disclosed 29 Sep 2026. Payout 1.000 dolar AS.
URL asli https://bugcrowd.com/disclosures/3c0e5972-74ad-46a3-ab56-169db3d4c66f/backdooring-the-next-release-of-codex-through-github-action-pipeline-exploit-chaining

Posisi penyerang pengguna mana pun yang bisa membuat issue GitHub. Batas yang ditembus workflow issue labeler yang memasukkan judul dan isi issue ke prompt agen Codex. Prompt injection memberi eksekusi perintah di sandbox agen, lolos sandbox lewat pipe debug CLR, membocorkan token Actions, meracuni cache, pivot ke workflow rust ci yang lebih istimewa, dan menanam workflow backdoor dengan id token write. Langkah publish rilis jahat digambarkan di sumber, tidak ditunjukkan publish benar benar terjadi. Diterima karena teks issue tidak tepercaya mencapai shell agen dan kredensial pipeline.

Pola agen AI membaca teks tidak tepercaya lalu punya shell dan token.

### 31. Google, jawaban form Formbox dikompilasi template lalu eval definisi

Platform Google VRP. Dilaporkan 31 Agu 2026, diperbaiki 26 Nov 2026 menurut liputan yang dibuka. Payout 75.000 dolar AS.
URL sumber https://www.securityweek.com/researcher-earns-75000-for-google-com-vulnerability/

Posisi penyerang anonim. Batas yang ditembus kompilasi jawaban form sebagai template Django dan eval definisi form di Formbox. SSTI membaca file dan token Datastore, definisi form kosong raw membuat Formbox meneruskan string definisi tersimpan ke eval Python. Bukti dampaknya RCE dan kredensial service account dengan 58 izin. Google menilai Tier 2 walau bisa dicapai dari www.google.com Tier 1, karena izin yang dicapai RCE menentukan harga. Diterima karena form publik anonim mencapai eval server dan kredensial layanan.

Pola template injection berlanjut eval definisi tersimpan.

### 32. Google, cookie sesi DevSite membawa secret penandatangannya sendiri

Platform Google VRP. Dilaporkan 6 Agu 2026, bounty disetujui 27 Agu 2026, diperbaiki 7 Oct 2026 menurut liputan yang terbaca. Payout 90.000 dolar AS.
URL sumber https://cybernews.com/news/google-paid-90000-devsite-cookie-rce-bug/

Posisi penyerang anonim. Batas yang ditembus cookie sesi Flask platform dokumentasi DevSite. Cookie yang diberikan ke siapa pun yang meminta oauth2authorize berisi objek pickle dengan client secret, dan secret itu ternyata juga kunci penandatangan sesi. Cookie palsu yang ditandatangani secret itu mencapai pickle loads di callback OAuth. Bukti dampaknya jeda respons mengikuti angka sleep di pickle, membuktikan eksekusi server tanpa shell. Diterima karena secret bocor di cookie yang sama membuka deserialization sesi.

Pola secret sesi bocor membuka pickle deserialization.

### 33. Google, aplikasi Android lolos VM ChromeOS ke proses GPU host

Platform Google VRP. Tanggal disclosed tidak terbaca penuh di sumber yang dibuka. Payout 5.000 dolar AS.
URL sumber https://bugbounty.wiki/r/writeups-i-found-a-full-chromeos-vm-escape-in-google-and-got-5-000

Posisi penyerang aplikasi Android di dalam ARCVM guest, jadi perlu eksekusi aplikasi lebih dulu dan vektornya lokal. Batas yang ditembus isolasi VM ke host. Missing bounds check di virglrenderer memberi eksekusi kode proses GPU host. Bukti dampaknya kode berjalan di sisi host di luar guest. Reward tertahan karena prasyarat lokal dan bug sebagian sudah diperbaiki saat dilaporkan. Diterima karena isolasi VM yang dijanjikan ditembus sampai proses host.

Pola sandbox escape memory corruption.

## Tidak dihitung dan tersaring

X atau Twitter VPN, HackerOne report 591295, payout tabel 20.160 dolar AS. Tidak dihitung inti karena detail yang dibaca menyebut RCE hanya potensial dan belum dibuktikan selesai, yang terbukti baca file pra auth, kredensial, dan sesi. Inti eksekusinya belum terbukti.

Uber Jinja2 template injection, HackerOne report 125980, payout tabel 10.000 dolar AS. Tidak dihitung inti karena ekspresi template di email terbukti tetapi RCE tidak dibuktikan. Marker evaluasi saja belum eksekusi.

Uber SSL VPN pra auth RCE, HackerOne report 540242, payout tabel 2.000 dolar AS. Tidak dihitung inti karena detail uji yang terbaca lemah, format string diklaim tanpa rincian bukti eksekusi.

GitHub git push pipeline RCE, bounty 100.000 dolar AS, CVE-2026-3854. Tidak dihitung inti karena sumber yang dibuka tidak menceritakan root cause dan posisi penyerang, hanya dampak pipeline git push dan nominalnya. Tanpa mekanisme yang terbaca, entri inti akan mengarang.

Starbucks SQL injection berujung RCE disebut berbayar di hasil search, tetapi nominalnya tidak terbaca dari sumber yang dibuka. Tidak dihitung berbayar.

Intigriti, YesWeHack, dan Microsoft MSRC dicari tetapi tidak ada report spesifik dengan payout per report yang terbaca. Tabel reward program tidak dipakai sebagai payout report.
