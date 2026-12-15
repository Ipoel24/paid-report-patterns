# Info disclosure

Sumber awal lesson https://bugbounty.wiki/lessons/information-disclosure dan halaman kelas https://bugbounty.wiki/class/information-disclosure. Kartu di file ini dibangun dari halaman report asli di bugbounty.wiki dan writeup aslinya yang tertaut di halaman itu. Ringkasan ditulis dengan kata sendiri.

Catatan seleksi yang wajib dibaca dulu. Kandidat diambil dari daftar report kelas ini yang diurutkan dari bayaran tertinggi, jadi rentang nominal di tiap kartu adalah rentang contoh teratas yang dibaca, bukan ekspektasi bayaran. Lesson mencatat 8906 report, hanya 459 yang menunjukkan nominal, median bayaran publik 560 dolar AS, seperempat terbawah sampai 300 dolar AS, tiga perempat sampai 2000 dolar AS. Kartu kuat berarti polanya terbukti pernah dibayar besar pada bentuk bukti tertentu. Kartu kuat bukan janji nominal.

Batas umum yang berlaku di semua kartu. Versi yang dibayar selalu menunjukkan data yang benar benar sensitif dan pihak penerima yang jelas tidak berhak, plus akibat konkret yang bisa ditunjuk, misalnya kredensial masih hidup, token bisa dipakai, email dan kode cadangan terbuka, atau dokumen internal bisa dibaca tanpa login. Versi informasional adalah versi header yang hanya menyebut nama dan versi produk, stack trace yang hanya menyebut jalur file tanpa data, metadata saja tanpa isi sensitif, daftar direktori yang isinya aset publik, dan field yang ada tetapi kosong atau tersamar. Lesson menyebut header versi lemah bila berdiri sendiri dan baru menguat bila dikaitkan ke kerentanan yang dikenal atau host yang sama membuka hal lain. Statistik lesson juga menunjukkan label Informational ada 165 report dan hanya 5 yang menunjukkan bayaran, median 500 dolar AS. Jadi jangan naikkan temuan metadata menjadi klaim dampak tanpa data sensitif yang terbukti.

## Kartu 1. Secret atau kredensial hidup bocor ke pihak tidak berhak

Bukti. 5 report asli, 5 program berbeda, semua berbayar nominal jelas. Rentang contoh yang dibaca 10000 sampai 39999 dolar AS.

* GitLab, 12000 dolar AS. Perintah cepat di komentar yang menyebut proyek lain membuat response JSON memuat model proyek itu secara utuh, termasuk token runner dalam bentuk terbaca. Posisi penyerang cukup satu akun yang bisa membuat proyek dan issue sendiri. https://bugbounty.wiki/r/gitlab-json-serialization-of-any-project-model-results-in-all-runner-tokens-b
* Snapchat, 15000 dolar AS. Kredensial JFrog yang masih valid ditemukan di repo GitHub publik milik karyawan. Akibat yang diakui program adalah akses ke pustaka dan artefak internal plus kemampuan mendorong pembaruan artefak. https://bugbounty.wiki/r/snapchat-leaked-jfrog-artifactory-username-and-password-exposed-on-github-https
* Uber, 39999 dolar AS. Nama pengguna dan sertifikat yang bocor di repo git memberi akses API ke instans Phabricator internal, dengan risiko membuka kode sumber dan instans privat itu. https://bugbounty.wiki/r/uber-pre-submission-h1-4420-2019-api-access-to-phabricator-on-code-uberinte
* Meta, total 38300 dolar AS termasuk bonus, bayaran pokok 30000 dolar AS. Token akses aplikasi Instagram tertanam dalam bundle Bloks yang dikirim ke klien dan bisa dibaca sesudah decode Base64. Pemeriksaan yang tidak merusak ke endpoint peran aplikasi mengembalikan daftar pengguna berperan admin atau developer. https://bugbounty.wiki/r/meta-facebook-instagram-app-access-token
* Tesla, 10000 dolar AS. Direktori dengan indeks terbuka memuat arsip berisi kata sandi RADIUS, kata sandi admin perangkat jaringan, kata sandi WiFi toko, kunci bersama VPN korporat, dan data keuangan. Report tidak menunjukkan kredensial itu dipakai. https://bugbounty.wiki/r/tesla-config-files-with-vpn-pre-shared-key-and-other-credentials-in-them

Root cause. Secret ditempatkan atau dikirim ke tempat yang bisa dibaca pihak yang tidak berhak. Bentuknya beda beda, yaitu serialisasi model utuh tanpa saringan field, kredensial tercommit ke repo publik, sertifikat bocor di repo, token aplikasi tertanam di bundle klien, dan arsip konfigurasi di direktori terbuka. Persamaannya satu, yaitu batas antara secret server dan data yang boleh keluar tidak dijaga.

Posisi pihak yang menyerang. Solo. Tanpa akun pada kasus repo publik dan direktori terbuka, satu akun biasa pada kasus GitLab dan bundle klien. Tidak perlu akun korban buatan sendiri.

Batas keamanan yang ditembus. Pihak luar atau pengguna biasa memperoleh bahan autentikasi yang seharusnya hanya dipegang sistem internal, pemilik proyek, atau admin aplikasi.

Bentuk bukti yang dibayar. Sebut jenis secretnya, tunjukkan ia terbaca utuh oleh pihak tidak berhak, dan buktikan status hidupnya dengan cara paling ringan yang aman, misalnya pemeriksaan peran atau akses baca terbatas yang diizinkan scope. Pada Tesla bukti berhenti di isi arsip dan tetap dibayar karena isinya kredensial jaringan dan VPN yang jelas. Pada Meta peneliti berhenti sesudah satu pemeriksaan dan disuruh tidak menyentuh token lagi, dan itu cukup.

Batas versi rendah atau informasional. String yang mirip kunci tetapi ternyata placeholder, token klien yang memang dirancang publik, kunci yang sudah mati, dan secret milik sendiri yang memang ditampilkan ke pemiliknya. Itu bukan kartu ini. Klaim juga runtuh bila tidak bisa ditunjukkan secret itu milik siapa dan membuka apa.

Checklist variant hunt.

* Response yang memuat model utuh, bukan ringkasan minimal, terutama sesudah perintah yang menyebut objek lain.
* Bundle JavaScript, bundle mobile, dan string Base64 di response klien yang memuat pola token.
* Repo publik dan riwayat commit milik program atau karyawan, khusus file konfigurasi dan sertifikat.
* Arsip, file konfigurasi, dan folder unggahan yang bisa diunduh tanpa login.
* Field token di objek bersarang yang ikut terkirim walau layar tidak menampilkannya.

## Kartu 2. File atau endpoint publik berisi data internal

Bukti. 5 report asli, minimal 3 program bernama jelas yaitu LY Corporation, Snapchat, dan Twitter, ditambah kasus ServiceNow di banyak perusahaan pelanggan dan satu writeup ASP yang programnya tidak disebut. Semua berbayar nominal jelas, dengan catatan nominal ServiceNow adalah total dari banyak perusahaan. Rentang contoh yang dibaca 10000 sampai sekitar 30000 dolar AS total agregat.

* LY Corporation, 12500 dolar AS. Endpoint Actuator Spring Boot untuk env dan heapdump bisa dijangkau publik di dua aplikasi sensitif karena kontrol akses kurang. Program menyebut data spesifik tidak berhasil diambil, jadi bayaran sedikit di bawah maksimum untuk jenis ini. https://bugbounty.wiki/r/line-spring-actuator-endpoints-publicly-available-and-broken-authentication
* ServiceNow di banyak perusahaan pelanggan, total sekitar 30000 dolar AS dari banyak laporan. Basis pengetahuan internal bisa dibuka tanpa login walau halaman utama instans mengalihkan ke penyedia identitas perusahaan. Nomor artikel bisa ditebak, dan sebagian artikel berisi kata sandi, token, prosedur internal, lampiran konfigurasi, dan data pribadi pelanggan. Sebagian perusahaan lain menilai paparannya risiko yang diterima karena tidak ada data sensitif. https://bugbounty.wiki/r/writeups-multiple-information-exposed-due-to-misconfigured-service-now-itsm-ins
* Writeup ASP, 17000 dolar AS, program tidak disebut di halaman yang dibaca. Endpoint unduhan dokumen bisa diarahkan keluar folder tujuannya sampai membaca file konfigurasi berisi kredensial Azure Key Vault, lalu secret di vault itu memberi akses baca tulis penuh. https://bugbounty.wiki/r/writeups-reading-asp-secrets-for-17-000
* Snapchat, 10000 dolar AS. Instans Grafana produksi bisa dimasuki sebagai tamu dan menampilkan ratusan dashboard metrik perusahaan yang rahasia. https://bugbounty.wiki/r/snapchat-access-to-multiple-production-grafana-dashboards
* Twitter, 10080 dolar AS. Registry Docker yang seharusnya privat menjawab publik, katalog imagenya bisa didaftar, dan satu image berisi kode sumber Vine utuh beserta kunci API dan secret pihak ketiga. https://bugbounty.wiki/r/twitter-s-vine-source-code-dump-10080

Root cause. Permukaan yang dirancang untuk operator, karyawan, atau sistem internal terpasang menghadap internet tanpa autentikasi atau otorisasi yang cukup. Bentuknya endpoint diagnostik, basis pengetahuan tanpa login, endpoint unduhan file yang tidak dikurung ke folder tujuan, dashboard tamu, dan registry privat yang publik.

Posisi pihak yang menyerang. Solo tanpa akun pada semua contoh kartu ini. Pekerjaan utamanya menemukan host atau jalur yang benar, bukan menembus login.

Batas keamanan yang ditembus. Orang luar membaca data internal produksi, konfigurasi, metrik rahasia, dokumen internal, atau kode sumber yang seharusnya hanya untuk pihak internal.

Bentuk bukti yang dibayar. Tunjukkan jalur publiknya, tunjukkan isi internal yang nyata, dan batasi pengambilan hanya secukupnya untuk membuktikan. Kasus LY menunjukkan batasnya dengan jelas, yaitu endpoint terbuka tetap dibayar besar walau data spesifik tidak diambil, tetapi nominal diturunkan. Kasus ServiceNow menunjukkan sisi sebaliknya, yaitu jalur terbuka yang isinya tidak sensitif dinilai risiko yang diterima oleh sebagian perusahaan.

Batas versi rendah atau informasional. Halaman login alat internal yang hanya menampilkan nama produk, dashboard contoh bawaan, daftar direktori berisi aset publik, endpoint health yang hanya menjawab status hidup, dan metadata tanpa isi. Itu belum kartu ini. Yang menaikkan nilai adalah isi internal yang konkret.

Checklist variant hunt.

* Host alat internal seperti grafana, monitoring, registry, docker, dan dashboard pada subdomain yang terlupakan.
* Endpoint diagnostik framework, misalnya env, heapdump, mappings, dan jalur sejenisnya, tanpa sesi.
* Produk SaaS perusahaan yang halaman utamanya terkunci SSO tetapi jalur artikel, lampiran, atau ekspornya menjawab tanpa login.
* Endpoint unduhan file yang menerima nama file, diuji apakah bisa keluar dari folder tujuan ke file konfigurasi.
* Katalog atau daftar isi yang bisa dienumerasi, misalnya daftar image, daftar artikel bernomor urut, dan daftar dashboard.

## Kartu 3. Data sensitif muncul di response yang seharusnya menyaringnya

Bukti. 5 report asli, 3 program berbeda yaitu HackerOne, Google, dan Meta, semua berbayar nominal jelas. Rentang contoh yang dibaca 10000 sampai 25000 dolar AS.

* HackerOne, 25000 dolar AS. Varian JSON dari report yang sudah dibuka publik mengembalikan atribut akun pelapor yang tidak ada di halaman HTML, termasuk email, nomor telepon, kode cadangan OTP, dan token internal. https://bugbounty.wiki/r/security-the-reports-id-json-endpoint-discloses-potentially-sensitive-user-attr
* HackerOne, 10000 dolar AS. Query fitur skill yang baru diluncurkan tidak dibatasi ke pemohon, sehingga response halaman pengaturan menampilkan judul report yang diajukan peneliti lain sebagai bukti skill. Program mengakui yang terbuka hanya judul report yang sudah diperbaiki, tetapi tetap membayar penuh karena isi judul tidak bisa dijamin aman. https://bugbounty.wiki/r/security-information-disclosure-in-skills-call
* Google, 20000 dolar AS. Flag tersembunyi di request API YouTube membuat response memuat ID pemilik konten channel lain, lalu ID itu bisa diselesaikan menjadi email kreator lewat API kedua yang seharusnya untuk akun pengelola konten. Akun penyerang cukup akun yang terikat channel termonetisasi. https://bugbounty.wiki/r/google-disclosing-youtube-creator-emails-for-a-20k-bounty
* HackerOne, 12500 dolar AS. Alur undangan kolaborator membocorkan email pengguna yang diundang sebelum undangan diterima. Peneliti cukup membuat report sendiri dan mengundang nama pengguna target. https://bugbounty.wiki/r/security-an-attacker-can-can-view-any-hacker-email-via-savecollaboratorsmutatio
* Meta, 13125 dolar AS menurut daftar report kelas ini. Tampilan pesan Business Suite menampilkan email pribadi pengguna Instagram, dan kemudian tanggal lahir, padahal produk sumbernya menyatakan data itu tidak pernah terlihat pengguna lain. Berlaku juga ke akun privat dan ke pesan yang tidak terkirim. https://bugbounty.wiki/r/meta-facebook-this-is-how-i-was-able-to-view-anyones-private-email-and-birthday-on-i

Root cause. Saringan field atau cakupan query tidak diterapkan merata. Varian format lain memuat model utuh, query daftar tidak dibatasi pemiliknya, flag di luar mask field membuka asosiasi tersembunyi, alur undangan menyelesaikan nama pengguna menjadi email terlalu dini, dan permukaan produk lain tidak menerapkan aturan visibilitas produk sumbernya.

Posisi pihak yang menyerang. Solo dengan satu akun biasa atau tanpa akun pada varian JSON publik. Kartu ini bukan pola mengganti ID objek milik akun lain. Bila pembuktian butuh dua akun buatan sendiri dan ganti ID, itu masuk cadangan IDOR dan BOLA, bukan kartu ini.

Batas keamanan yang ditembus. Data pribadi atau data internal yang dijanjikan privat muncul ke pengguna lain yang tidak punya hubungan sah dengan data itu, dalam response yang ia terima secara sah sebagai pengguna biasa.

Bentuk bukti yang dibayar. Bandingkan yang seharusnya terlihat dengan yang benar benar terkirim. Tunjukkan field sensitifnya, tunjukkan pemilik data bukan penyerang, dan tunjukkan janji atau aturan yang dilanggar, misalnya halaman publik tidak memuat field itu, undangan belum diterima, atau dokumentasi produk menyatakan data itu tidak pernah terlihat. Kasus skill menunjukkan judul saja bisa dibayar besar bila konteksnya report privat, tetapi itu pengecualian yang dijelaskan program, bukan patokan umum.

Batas versi rendah atau informasional. Field tambahan yang memang publik di profil, ID buram yang tidak membuka apa apa, field kosong atau tersamar, metadata jumlah dan waktu tanpa isi pribadi, dan email yang memang dipasang publik oleh pemiliknya. Itu versi informasional kartu ini.

Checklist variant hunt.

* Varian format dari sumber daya publik, misalnya akhiran json, xml, csv, feed, dan ekspor, dibandingkan kunci fieldnya dengan halaman HTML.
* Endpoint daftar milik sendiri yang diuji dengan akun baru kosong, apakah response tetap berisi data orang lain.
* Flag, parameter, dan field request tersembunyi di luar daftar field yang terlihat di UI, dicari dari pesan error dan skema yang bocor.
* Alur undangan, berbagi, dan kolaborasi sebelum pihak lain menerima, periksa apakah email atau data pribadi sudah muncul di traffic.
* Permukaan produk pendamping yang menampilkan data produk utama, misalnya alat bisnis, ekspor analitik, dan panel moderasi, dibandingkan aturan visibilitasnya.

## Perdalamatan 15 Des 2026

Riset tambahan ada di references/riset-info-disclosure-berbayar-2026-12-15.md dan references/riset-info-disclosure-negatif-2026-12-15.md. Tambahan berbayar 18 report dari 11 program bernama, 6 dari 18 berasal dari luar HackerOne dan bugbounty.wiki lewat Google VRP, Bugcrowd, Microsoft Bug Bounty, dan YesWeHack. Intigriti dicari, kandidatnya tidak menyatakan pembayaran, jadi tidak dihitung. Pembanding negatif 13 kasus kuat, Bugcrowd 1, HackerOne 5, advisory vendor dan Bugzilla 7.

Hitungan kelas sesudah perdalaman masuk rentang 30 sampai 50 report berbayar dengan 13 pembanding negatif. Pola tambahan menguatkan tiga kartu awal, secret hidup bocor 5 report, file dan endpoint publik data internal 5 report, response tidak menyaring dan beda kontrol antar jalur 7 report, oracle pemulihan akun 1 report belum cukup jadi kartu sendiri.

Batas negatifnya kunci publik dan kunci SDK yang memang dirancang terbuka tidak dibayar, data yang sudah publik atau identifier publik bukan bocoran, duplikat tetap bisa ditutup walau mekanismenya benar, dan status resolved tanpa bounty membedakan perbaikan dari pembayaran. Bukti berbayar menuntut secret hidup yang bisa dipakai, data internal yang belum publik, atau response yang membuka data sensitif pihak lain.
