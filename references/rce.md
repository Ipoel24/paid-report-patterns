# RCE

Kartu di file ini lolos syarat kuat. Tiap kartu dicek ke minimal 5 report asli dari minimal 3 program berbeda, minimal 1 berbayar dengan nominal jelas, rentang nominal dicatat, dan URL report dicantumkan. Kelas ini eksekusi kode atau perintah di server atau host korban. SSRF tanpa eksekusi dan auth bypass tanpa eksekusi tidak masuk file ini. XSS hanya masuk bila terbukti lanjut eksekusi di host.

Sumber kelas: https://bugbounty.wiki/lessons/rce dan riset sesi ini di riset-rce-berbayar-2026-12-15.md serta riset-rce-negatif-2026-12-15.md

## Kartu 1. Input pengguna masuk shell, argumen tool eksternal, atau konfigurasi server bersama tanpa pemisahan

Bukti: 6 report, 4 program. GitLab, Kubernetes, Aiven Ltd, 8x8. Nominal jelas yang terbaca 777 dolar AS sampai 33.510 dolar AS.

Report yang dibaca:

1. GitLab git flag injection, 12.000 dolar AS. Parameter ref masuk perintah Git tanpa perlindungan option parsing, tulis file SSH key layanan. https://hackerone.com/reports/658013
2. GitLab bulk import archive path, 33.510 dolar AS. Path arsip masuk string shell pengukur ukuran, metakarakter menjalankan perintah. https://hackerone.com/reports/1609965
3. GitLab package registry traversal, 12.000 dolar AS. Segmen traversal terencode menulis file otorisasi SSH di luar storage. https://hackerone.com/reports/733072
4. Kubernetes Ingress annotation injection, 2.500 dolar AS. Anotasi tenant menyisipkan konfigurasi NGINX dan handler Lua di controller bersama. https://hackerone.com/reports/1728174
5. Aiven Flink plan API, 6.000 dolar AS. Endpoint plan memanggil kelas Java server dengan argumen penyerang. https://hackerone.com/reports/1418891
6. 8x8 Jitsi Desktop URL scheme, 777 dolar AS. URL jahat ditangani klien Windows sampai command injection. https://hackerone.com/reports/1692603

Root cause: data pengguna digabung ke string perintah, diteruskan sebagai opsi tool eksternal, atau ditulis ke konfigurasi yang dievaluasi server bersama, tanpa pemisahan argumen dan tanpa allowlist nilai. Tool di belakangnya percaya input itu sudah aman.

Posisi penyerang: satu akun biasa yang bisa memicu operasi server, pengguna tenant yang bisa membuat resource, pemanggil API job, atau pengirim URL ke korban. Admin tidak diperlukan di bukti kartu ini.

Batas keamanan yang ditembus: dari data akun biasa ke shell akun layanan, container controller bersama, atau host korban.

Bentuk bukti yang dibayar: perintah penanda berjalan dan hasilnya teramati, file sensitif benar benar berubah, atau akses shell akun layanan terbukti. Kontrolnya nilai normal diterima sebagai data dan nilai bermetakarakter atau berawalan opsi berubah jadi perintah.

Batas versi yang cuma dihargai rendah atau informasional: opsi lokal yang memang diperintah pengguna sendiri seperti curl engine dan wcurl pass through, sink exec yang hanya dipanggil nilai hard coded seperti Nextcloud, dan klaim opsi yang tidak ada di versi yang didukung seperti curl SSTI. Tanpa jalur input penyerang yang nyata, kartu ini gugur.

Daftar cek varian:

1. Petakan semua pemanggilan tool eksternal dari fitur upload, import, pencarian, dan render. Catat argumen mana yang berasal dari pengguna.
2. Uji nilai berawalan tanda hubung pada ref, branch, filename, dan path. Option parsing sering lupa dilindungi.
3. Uji metakarakter shell pada path arsip, nama file, dan identifier yang masuk perintah pengukur atau pengekstrak.
4. Uji anotasi, label, dan snippet konfigurasi tenant yang digabung ke konfigurasi server bersama.
5. Uji endpoint plan, preview, dan dry run yang memanggil kelas atau job sebelum eksekusi resmi.
6. Uji URL scheme dan handler buka browser di klien desktop dengan URL berisi metakarakter.

## Kartu 2. File, arsip, import, atau konten upload masuk parser, converter, renderer, atau deserializer server

Bukti: 6 report, 4 program. GitLab, Basecamp, RubyGems, Internet Bug Bounty. Nominal jelas yang terbaca 1.500 dolar AS sampai 33.510 dolar AS.

Report yang dibaca:

1. GitLab ExifTool metadata, 20.000 dolar AS. File DjVu berkedok gambar mengevaluasi Perl saat metadata dibersihkan. https://hackerone.com/reports/1154542
2. Basecamp Ghostscript foto profil, 5.000 dolar AS. File PostScript berekstensi gambar masuk konversi server rentan. https://hackerone.com/reports/365271
3. GitLab GitHub import, 33.510 dolar AS. Respons import bersarang berantai deserialization sesi sampai perintah server. https://hackerone.com/reports/1679624
4. RubyGems checksum YAML, 1.500 dolar AS. Parsing checksum gem memakai YAML load tidak aman berantai Marshal load. https://hackerone.com/reports/274990
5. GitLab Kramdown wiki, 20.000 dolar AS. Opsi inline renderer mencapai class loading dan file Ruby upload dieksekusi. https://hackerone.com/reports/1125425
6. Internet Bug Bounty RDoc YAML, 4.860 dolar AS. YAML konfigurasi repo direstorasi tanpa batas kelas di proses RDoc. https://hackerone.com/reports/2438265

Root cause: server menentukan format dari ekstensi atau kepercayaan sumber, lalu menyerahkan isi file ke parser, converter, renderer, atau deserializer yang bisa mengevaluasi kode. Satu jalur sibling yang tertinggal memakai loader berbahaya cukup untuk membuka kartu ini.

Posisi penyerang: satu akun yang bisa upload atau import, pemilik repo eksternal, atau pengguna yang bisa push konten wiki. Korban kadang harus menjalankan tool pada repo penyerang, prasyarat itu ditulis apa adanya.

Batas keamanan yang ditembus: dari file atau konten tidak tepercaya ke proses server atau proses tool korban dengan izin akun layanan.

Bentuk bukti yang dibayar: request keluar dari server, reverse shell akun layanan, atau perintah penanda yang berjalan saat file diproses. Bukti berhenti di penanda aman, bukan data pengguna asli.

Batas versi yang cuma dihargai rendah atau informasional: file yang memang kode tepercaya yang sengaja dimuat korban, parser lokal di mesin sendiri tanpa korban lain, dan rantai yang perlu secret aplikasi yang belum bocor seperti traversal Active Storage. Format yang ditolak sebelum parser juga memutus kartu ini.

Daftar cek varian:

1. Uji isi file format lain dengan ekstensi gambar, dokumen, dan arsip. Parser sering membaca format dari isi.
2. Petakan converter gambar, metadata cleaner, thumbnailer, dan preview generator. Itu sink parser paling ramai.
3. Uji import dari layanan eksternal dengan respons bersarang dan tipe yang tidak terduga.
4. Cari loader YAML dan Marshal di jalur checksum, cache, dan konfigurasi, bukan hanya jalur utama.
5. Uji opsi inline markdown dan renderer yang mengendalikan formatter, tema, atau driver.
6. Uji file konfigurasi repo yang dibaca tool dokumentasi, build, dan lint saat repo dibuka.

## Kartu 3. Deserialization atau YAML load atas data tidak tepercaya, termasuk secret bocor yang membuka sesi serialisasi

Bukti: 7 report, 7 program. Aiven Ltd, RubyGems, Algolia, 8x8, Kubernetes, Internet Bug Bounty, Google. Nominal jelas yang terbaca 500 dolar AS sampai 90.000 dolar AS.

Report yang dibaca:

1. Aiven Kafka Connect JAAS JNDI, 5.000 dolar AS. Modul JNDI menunjuk LDAP penyerang, responsnya memicu deserialization Java. https://hackerone.com/reports/1529790
2. RubyGems YAML Marshal, 1.500 dolar AS. YAML load tidak aman di parsing checksum berantai Marshal load. https://hackerone.com/reports/274990
3. Algolia secret Rails, 500 dolar AS. Secret sesi bocor di repo publik, cookie palsu berisi objek serialisasi. https://hackerone.com/reports/134321
4. 8x8 Automation Builder Newtonsoft, 3.000 dolar AS. Pengaturan serializer terekspos ke mesin JavaScript, tipe .NET penyerang dideserialisasi. https://hackerone.com/reports/3861550
5. Kubernetes SnakeYAML klien Java, 1.000 dolar AS. Tag YAML menginstansiasi kelas Java saat loading. https://hackerone.com/reports/1167773
6. Internet Bug Bounty Tomcat session, 4.323 dolar AS. Partial PUT menaruh data di sesi file, deserialization berujung eksekusi dengan prasyarat konfigurasi. https://hackerone.com/reports/3031518
7. Google DevSite pickle cookie, 90.000 dolar AS. Cookie sesi membawa secret penandatangannya, cookie palsu mencapai pickle loads. https://cybernews.com/news/google-paid-90000-devsite-cookie-rce-bug/

Root cause: format serialisasi yang bisa menamai tipe atau callable diterima dari pihak tidak tepercaya, atau secret penandatangan yang seharusnya menjaga format itu bocor. Deserializer lalu membuat objek pilihan penyerang di proses server.

Posisi penyerang: anonim bila secret bocor atau prasyarat konfigurasi terpenuhi, satu akun yang bisa mengatur integrasi atau otomasi, atau pemasok dokumen YAML ke aplikasi klien.

Batas keamanan yang ditembus: dari cookie, konfigurasi, atau dokumen klien ke eksekusi di proses server atau klien korban.

Bentuk bukti yang dibayar: jeda respons mengikuti payload sleep, request keluar dari server, shell akun layanan, atau tipe proses yang terbukti dibuat. Bukti sleep dengan kontrol negatif diterima Google sebagai eksekusi tanpa shell.

Batas versi yang cuma dihargai rendah atau informasional: deserialization yang perlu secret yang belum bocor, YAML lokal yang memang dimuat operator sendiri, dan konfigurasi langka tanpa bukti konfigurasi itu nyata di lapangan. Tomcat dibayar karena prasyaratnya ditulis dan kombinasinya nyata, bukan karena klaim umum.

Daftar cek varian:

1. Dekode cookie sesi besar. Cari objek serialisasi dan secret di dalam cookie yang sama.
2. Cari secret penandatangan di repo publik, bundle klien, dan file konfigurasi contoh.
3. Uji tag YAML yang menamai kelas pada semua loader konfigurasi dan import.
4. Uji properti integrasi yang menerima modul login, factory, atau URL direktori dari pengguna.
5. Uji permukaan otomasi yang mengekspos objek serializer atau pengaturan tipe ke script pengguna.
6. Petakan penyimpanan sesi file dan jalur tulis yang bisa menaruh data di sana.

## Kartu 4. Template, expression, filter, atau query DSL diteruskan ke evaluator kode

Bukti: 5 report, 5 program. Mozilla, HackerOne, Google, GitLab, Kubernetes. Nominal jelas yang terbaca 2.500 dolar AS sampai 75.000 dolar AS.

Report yang dibaca:

1. Mozilla Taskcluster GraphQL filter, 12.000 dolar AS. Predicate filter dikompilasi menjadi JavaScript, perintah dan secret environment terbukti. https://hackerone.com/reports/3782701
2. HackerOne Painless sort, 7.000 dolar AS. Argumen sort menerima script Elasticsearch mentah, uji diferensial membuktikan script berjalan. https://hackerone.com/reports/3694007
3. Google Formbox template dan eval, 75.000 dolar AS. Jawaban form dikompilasi template Django, definisi tersimpan masuk eval Python. https://www.securityweek.com/researcher-earns-75000-for-google-com-vulnerability/
4. GitLab Kramdown opsi renderer, 20.000 dolar AS. Opsi inline konten mengendalikan formatter sampai class loading. https://hackerone.com/reports/1125425
5. Kubernetes Ingress Lua snippet, 2.500 dolar AS. Anotasi tenant menyisipkan handler Lua di controller bersama. https://hackerone.com/reports/1728174

Root cause: bahasa kecil yang seharusnya data, seperti filter, sort, template, dan snippet konfigurasi, diteruskan ke evaluator bahasa penuh tanpa sandbox yang memadai. Batas antara data dan kode hilang di lapisan library.

Posisi penyerang: anonim pada filter publik dan form publik, satu akun biasa pada sort pencarian, pengguna tenant pada anotasi, dan pengguna push wiki pada renderer.

Batas keamanan yang ditembus: dari argumen query atau konten ke eksekusi script di server bersama dan secret environmentnya.

Bentuk bukti yang dibayar: perintah berjalan, secret terbaca, file terbaca lewat template, atau hasil pencarian berubah terukur karena script. Marker evaluasi saja tidak cukup, report Jinja Uber tidak dihitung karena RCE tidak dibuktikan.

Batas versi yang cuma dihargai rendah atau informasional: script yang hanya menyentuh data sendiri tanpa jalan ke data atau host lain dinilai lebih rendah, walau Painless tetap dibayar. Template di lingkungan workflow tempat pengguna memang mengunggah kode, seperti DAG Airflow lama di MWAA, ditutup Informative. Klaim template dengan sink yang tidak ada juga gugur.

Daftar cek varian:

1. Uji argumen filter, sort, dan aggregation yang menerima struktur mentah dari klien.
2. Cari operator query yang mengompilasi string menjadi predicate atau script.
3. Uji jawaban form dan definisi form yang dikompilasi ulang sebagai template atau definisi.
4. Uji opsi inline markdown, tema, dan formatter yang bisa menamai kelas atau driver.
5. Uji snippet konfigurasi tenant yang digabung ke konfigurasi proxy bersama.
6. Buktikan lanjut dari marker evaluasi ke perintah, file, atau secret. Berhenti di marker melemahkan report.

## Kartu 5. Dependency confusion dan artefak tepercaya yang bisa diklaim atau diganti pihak luar

Bukti: 6 report, 6 program. PayPal, Uber, LY Corporation, Basecamp, Mozilla, OpenAI. Nominal jelas yang terbaca 1.000 dolar AS sampai 30.000 dolar AS.

Report yang dibaca:

1. PayPal npm internal, 30.000 dolar AS. Nama package internal diklaim publik, unduhan proyek internal teramati. https://hackerone.com/reports/925585
2. Uber npm internal, 9.000 dolar AS. Referensi package internal Node bisa diklaim di registry publik. https://hackerone.com/reports/1007014
3. LY Corporation npm versi tinggi, 11.500 dolar AS. Package publik versi lebih tinggi menggantikan library privat saat build. https://hackerone.com/reports/1043385
4. Basecamp Bundler gem internal, 5.000 dolar AS. Gem internal diambil dari RubyGems publik menurut judul dan tabel disclosed. https://hackerone.com/reports/1104874
5. Mozilla cache CI, 8.000 dolar AS. Link upload cache dipakai ulang mengganti artefak tepercaya, secret build bocor. https://hackerone.com/reports/2255750
6. OpenAI rantai CI Codex, 1.000 dolar AS. Issue menggerakkan agen, token Actions bocor, cache diracuni, workflow backdoor ditanam. https://bugcrowd.com/disclosures/3c0e5972-74ad-46a3-ab56-169db3d4c66f/backdooring-the-next-release-of-codex-through-github-action-pipeline-exploit-chaining

Root cause: proses install dan build percaya nama, versi, cache, atau workflow tanpa mengikatnya ke sumber internal yang berwenang. Pihak luar yang mengklaim nama atau mengganti artefak mewarisi kepercayaan pipeline.

Posisi penyerang: tanpa akun untuk klaim nama package dan penggantian cache, pengguna issue publik untuk rantai agen CI. Tidak perlu akses internal lebih dulu.

Batas keamanan yang ditembus: dari registry publik atau repo publik ke host build, runner CI, dan secret pipeline.

Bentuk bukti yang dibayar: unduhan package penyerang oleh proyek internal, package publik terpilih menggantikan library privat, artefak cache terganti dan dijalankan build, atau token pipeline bocor. Beberapa report dibayar atas klaim nama dan unduhan, bukan eksekusi kode jahat yang ditunjukkan, batas bukti itu wajib ditulis.

Batas versi yang cuma dihargai rendah atau informasional: package yang memang publik, nama yang tidak dipakai build internal, dan klaim nama tanpa unduhan internal yang teramati. Tanpa bukti pipeline benar benar mengambil artefak penyerang, kartu ini lemah.

Daftar cek varian:

1. Kumpulkan nama package internal dari bundle, lockfile publik, dan pesan error. Cek klaimnya di registry publik.
2. Bandingkan versi library privat dengan versi publik nama sama. Versi publik lebih tinggi bisa menang.
3. Cek konfigurasi package manager yang mencampur registry internal dan publik tanpa scope.
4. Uji link upload cache dan artefak yang bisa dipakai ulang pihak luar.
5. Petakan workflow yang membaca issue, komentar, dan pull request lalu punya shell dan token tulis.
6. Buktikan unduhan atau pemakaian artefak oleh pipeline, bukan hanya nama berhasil diklaim.

## Kartu 6. Klien desktop, Electron, dan embed pihak ketiga menjembatani konten web atau file ke eksekusi host

Bukti: 5 report, 5 program. PlayStation, Asana, Evernote, PortSwigger Web Security, 8x8. Nominal jelas yang terbaca 777 dolar AS sampai 15.000 dolar AS.

Report yang dibaca:

1. PlayStation Now WebSocket lokal, 15.000 dolar AS. Website bicara ke layanan lokal tanpa validasi origin, Electron memuat URL penyerang. https://hackerone.com/reports/873614
2. Asana link embed Electron, 5.000 dolar AS. Embed satu klik berantai prototype pollution main process sampai eksekusi host. https://bugcrowd.com/disclosures/495cc609-bd77-4f03-a750-f6dbf730673f/1-click-remote-code-execution-via-link-embed
3. Evernote note impor, 2.000 dolar AS. Note HTML menjalankan script, jembatan IPC membuka program lokal. https://hackerone.com/reports/2119149
4. PortSwigger Burp Scanner debugging, 3.000 dolar AS. Halaman web mencapai debugging Chrome scanner, file opsi JVM berujung perintah sistem. https://hackerone.com/reports/1274695
5. 8x8 Jitsi Desktop URL, 777 dolar AS. URL jahat ditangani klien Windows sampai command injection. https://hackerone.com/reports/1692603

Root cause: aplikasi desktop membuka permukaan lokal, jembatan IPC, embed pihak ketiga, atau handler URL yang percaya konten web dan file. Konten tidak tepercaya mencapai main process atau shell host.

Posisi penyerang: pemilik website, pengirim file note, pemasok link embed, atau pengirim URL. Interaksi korban biasanya membuka website, mengklik embed, mengimpor file, atau membuka URL, prasyarat itu ditulis di depan.

Batas keamanan yang ditembus: dari konten web atau file ke proses host korban dengan izin pengguna aplikasi.

Bentuk bukti yang dibayar: program lokal terbukti jalan, perintah sistem berjalan sesudah restart, atau eksekusi main process terbukti. XSS yang berhenti di renderer tidak cukup.

Batas versi yang cuma dihargai rendah atau informasional: extension yang sengaja dipasang korban seperti Burp extension Informative, workspace dan file konfigurasi yang memang dipercaya, dan script renderer tanpa jembatan ke host. Korban memasang kode tepercaya bukan penembusan.

Daftar cek varian:

1. Petakan layanan WebSocket dan HTTP lokal aplikasi desktop. Uji origin dari website asing.
2. Uji embed link dan iframe pihak ketiga yang memuat script dengan parameter plugin.
3. Uji impor file note, proyek, dan workspace yang dirender sebagai HTML di aplikasi.
4. Cari jembatan IPC yang membuka program, file, atau URL dari renderer.
5. Uji permukaan debugging dan remote control yang bisa dicapai halaman web.
6. Uji URL scheme handler dengan metakarakter dan path program.

## Pola cadangan

Pola berikut belum lolos syarat kartu kuat. Tandai lemah dan jangan jadikan dasar keputusan hunt atau argumen rebuttal.

Layanan manajemen dan API job terekspos tanpa auth. Lemah sebagai kartu terpisah karena pendukung inti yang bersih baru Snapchat API Kubernetes 25.000 dolar AS dan Aiven Flink 6.000 dolar AS, sisanya tumpang tindih kartu evaluator dan argument injection. https://hackerone.com/reports/455645 dan https://hackerone.com/reports/1418891

Memory corruption parser dan VM escape. Lemah karena pendukung berbayar nominal jelas yang dibaca baru Google ChromeOS VM escape 5.000 dolar AS dengan prasyarat aplikasi lokal. https://bugbounty.wiki/r/writeups-i-found-a-full-chromeos-vm-escape-in-google-and-got-5-000

Pipeline git push server. Lemah karena GitHub bounty 100.000 dolar AS terbaca nominalnya, tetapi root cause dan posisi penyerang tidak terbaca dari sumber yang dibuka. Tidak dihitung inti.

## Batas negatif yang mengikat semua kartu

Admin, extension tepercaya, dan fitur yang memang menjalankan kode pengguna sendiri bukan penembusan batas. Bukti harus menunjukkan pihak yang tidak berwenang mencapai eksekusi.

Sink tanpa jalur input penyerang bukan temuan. Keberadaan exec, eval, atau deserializer di kode harus disambungkan ke request, file, atau konfigurasi yang dikendalikan penyerang di versi yang didukung.

Marker evaluasi, klaim potensial, dan RCE hipotetis tidak dibayar sebagai RCE. Lanjutkan ke perintah, file, secret, program lokal, atau perubahan hasil yang terukur, atau turunkan klaimnya.

Prasyarat secret yang belum bocor, konfigurasi langka, feature flag, izin upload kode workflow, dan interaksi korban wajib ditulis di depan. Prasyarat yang disembunyikan membuat triager membaca report sebagai bersyarat.

Versi lama, CVE publik, dan komponen yang sudah diperbaiki menurunkan nilai tajam. Buktikan versi yang didukung atau konfigurasi produksi yang nyata.

Duplikat tetap nol walau shell berhasil. Di kelas ramai, mekanisme dan permukaan baru yang menentukan novelty.

## Ringkasan hitungan kelas

33 report berbayar terhitung dari 20 program. HackerOne 28 report, Bugcrowd 2 report, Google VRP 3 report. Nominal jelas terbaca 500 dolar AS sampai 90.000 dolar AS. Pembanding negatif 12 kasus, semuanya HackerOne, Informative 7, Not Applicable 4, Duplicate 1. Kartu kuat yang naik 6 kartu. Pola cadangan 3 pola lemah.
