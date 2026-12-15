# Riset report race condition berbayar, 15 Des 2026

## Angka dulu

32 report inti terverifikasi berbayar dengan nominal jelas, dari 20 program bernama plus 2 program yang namanya tidak disebut di writeup penelitinya. Sebaran platformnya HackerOne 21 report, Google VRP 6 report, direct program 2 report, Bugcrowd 1 report, YesWeHack 1 report, dan Microsoft MSRC 1 report. Intigriti 0 report terhitung.

Catatan sumber apa adanya. Pintu masuk utama bugbounty.wiki kelas race condition yang mencatat 1.856 report disclosed, tetapi subset yang membuka nominal hanya 16 report berbayar dari 9 program dengan median 2.000 dolar AS dan tertinggi 15.250 dolar AS. Karena itu daftar inti diperluas secara sah ke report yang label kelemahannya business logic, access control, atau memory corruption, asal mekanisme utamanya benar benar balapan, plus writeup direct dan platform lain yang nominalnya terbaca. HackerOne sumber terbanyak, tetapi banyak report race yang nominalnya disembunyikan sehingga tidak dihitung. Bugcrowd yang nominalnya terbaca hanya writeup gift card 650 dolar AS pada program e commerce Yunani yang namanya tidak disebut peneliti. YesWeHack yang terbaca hanya writeup payment gateway 200 euro yang nama programnya tidak disebut. Intigriti dicari lewat writeup, nominal euro, double spend, kupon, dan withdraw, yang terbaca challenge dan template, bukan report berbayar individual, jadi 0 di daftar inti. Google VRP masuk lewat Android, Cloud Build, dan Chrome. Microsoft masuk lewat satu writeup MSRC Windows Admin Center. Direct program masuk lewat Facebook dan Mega.

Batas kelas yang dipakai. Race condition dihitung bila inti tembusnya ketiadaan atomicity, locking, idempotency, atau cek lalu pakai yang balapan, misalnya double spend, kupon atau saldo dipakai berulang, limit dilewati request paralel, TOCTOU file atau izin, race registrasi atau klaim unik, dan race pembayaran capture void refund withdraw. Business logic murni tanpa balapan dan access control murni tidak dihitung. Report dua kelas dicatat di sini hanya bila mekanisme utamanya balapan, dan silangnya disebut satu kalimat.

## Daftar inti

### 1. Google Android Pixel, race layar keamanan membuka ponsel terkunci

Platform Google VRP. Writeup 10 Nov 2022, CVE-2022-20465. Payout 70.000 dolar AS.
URL asli https://slf.fish/mirror/23q2/pixelscreen.pdf

Posisi penyerang pihak dengan akses fisik ke ponsel terkunci dan SIM PIN sendiri yang PUKnya diketahui. Batas yang ditembus kunci layar dan akses penuh ke perangkat. Mekanismenya komponen pemantau SIM mengganti layar keamanan aktif sebelum komponen PUK memanggil dismiss, sehingga dismiss yang tidak menyebut target malah menutup layar fingerprint atau PIN. Bukti dampaknya ponsel Pixel 5 dan Pixel 6 terbuka sampai home screen tanpa passcode pemilik. Diterima sesudah demo langsung, walau awalnya ditutup duplikat, karena report peneliti yang memicu fix. Silangnya auth bypass, inti tembusnya race status kunci.

Pola verifikasi tidak terikat objek yang diverifikasi.

### 2. Google Cloud Build, persetujuan maintainer dirace commit baru

Platform Google VRP. Dilaporkan 13 Nov 2024, bounty 28 Jan 2025, writeup 21 Jul 2025. Payout 30.000 dolar AS.
URL asli https://adnanthekhan.com/posts/cloud-build-toctou/

Posisi penyerang kontributor pull request tanpa write access. Batas yang ditembus review maintainer dan privilegenya pipeline build. Mekanismenya komentar persetujuan tidak membawa SHA, lalu Cloud Build mengambil head terbaru sesudah komentar, sehingga commit yang didorong sesudah persetujuan ikut jalan. Bukti dampaknya build berjalan pada commit sesudah komentar dan konfigurasi build penyerang menghubungi server penanda. Diterima karena kode yang belum direview bisa memakai secret dan peran build. Silangnya access control pipeline, inti tembusnya TOCTOU persetujuan.

Pola persetujuan tidak terikat versi yang disetujui.

### 3. Shopify, race konfirmasi email partner mengambil toko

Platform HackerOne. Disclosed 7 Feb 2018. Payout 15.250 dolar AS.
URL asli https://hackerone.com/reports/300305

Posisi penyerang pemilik akun partner yang tahu email karyawan toko. Batas yang ditembus konfirmasi email dan akses collaborator toko. Mekanismenya perubahan email dan konfirmasi email balapan sehingga email karyawan bisa terkonfirmasi pada akun partner penyerang. Bukti dampaknya akses ke toko korban terbuka dari akun partner. Diterima critical karena verifikasi kepemilikan email runtuh oleh urutan operasi. Silangnya auth bypass dan access control, inti tembusnya balapan verifikasi.

Pola verifikasi email dirace perubahan nilai.

### 4. PlayStation, missing locks socket IPv6 menjadi use after free kernel

Platform HackerOne. Disclosed 6 Jul 2020. Payout 10.000 dolar AS.
URL asli https://hackerone.com/reports/826026

Posisi penyerang pengguna lokal yang bisa memanggil opsi socket. Batas yang ditembus isolasi kernel dan privilegenya pengguna. Mekanismenya opsi socket IPv6 diproses tanpa locking yang cukup sehingga struktur dibebaskan saat masih dipakai thread lain. Bukti dampaknya primitif baca tulis kernel. Diterima karena ketiadaan locking berubah menjadi korupsi memori kernel. Silangnya memory corruption dan privilege escalation, inti tembusnya ketiadaan locking.

Pola state bersama native tanpa locking.

### 5. PlayStation, race syscall membebaskan pointer stack kernel

Platform HackerOne. Disclosed 18 Apr 2025. Payout 10.000 dolar AS.
URL asli https://hackerone.com/reports/2900606

Posisi penyerang pengguna lokal yang bisa menjalankan operasi syscall terkait. Batas yang ditembus memori kernel dan privilegenya pengguna. Mekanismenya pointer buffer stack disimpan sebagai pointer path saat resolver tidur, lalu waiter lain bangun lebih dulu dan membebaskan pointer itu. Bukti dampaknya free tidak valid di kernel yang diarahkan ke privilege escalation. Diterima karena urutan wakeup antar thread tidak disinkronkan. Silangnya memory corruption, inti tembusnya race state bersama.

Pola state bersama native tanpa sinkronisasi.

### 6. Facebook, kupon iklan single use ditumpuk dengan redeem paralel

Platform direct program. Dilaporkan 20 Okt 2014, ditutup sekitar Sep 2015. Payout 7.500 dolar AS.
URL asli https://www.josipfranjkovic.com/blog/race-conditions-on-web

Posisi penyerang pemilik akun iklan biasa. Batas yang ditembus aturan satu kupon per akun iklan. Mekanismenya beberapa kupon single use diredeem paralel ke satu akun sebelum batas satu per akun tercatat. Bukti dampaknya beberapa kupon menempel pada akun yang seharusnya hanya boleh satu. Diterima karena nilai iklan gratis bisa ditumpuk melewati aturan program.

Pola limit satu per akun dilewati request paralel.

### 7. Stripe, fee discount diterima berulang dan tetap bisa dirace sesudah fix pertama

Platform HackerOne. Disclosed 25 Feb 2023. Payout 5.000 dolar AS.
URL asli https://hackerone.com/reports/1849626

Posisi penyerang pemilik akun Stripe yang menerima tawaran fee discount. Batas yang ditembus penandaan tawaran sudah diterima dan nilai fee free processing. Mekanismenya penerimaan tawaran dipanggil berulang, lalu sesudah cek ditambah pada fix pertama request paralel masih lolos 23 dari 30 percobaan. Bukti dampaknya nilai fee free menumpuk sampai 600.000 dolar AS pada akun uji. Diterima karena retest membuktikan race sesudah perbaikan awal, bukan hanya idempotency yang hilang.

Pola kredit sekali pakai tidak atomik.

### 8. Cosmos, faucet Starport melewati batas kredit per penerima

Platform HackerOne. Disclosed 26 Jul 2022. Payout 5.000 dolar AS.
URL asli https://hackerone.com/reports/1438052

Posisi penyerang peminta faucet tanpa privilegenya khusus. Batas yang ditembus batas kredit maksimum per penerima. Mekanismenya faucet membaca saldo lalu mengirim token sebagai langkah terpisah, sehingga request paralel membaca keadaan lama yang sama. Bukti dampaknya penerima mendapat kredit melewati batas maksimum. Diterima critical karena token bisa diminta berulang melewati kuota.

Pola cek saldo lalu kirim tidak atomik.

### 9. Google Chrome V8, race pemeriksaan signature function import

Platform Google VRP. Award 1 Agu 2024. Payout 5.000 dolar AS.
URL asli https://issues.chromium.org/issues/349529650

Posisi penyerang konten web yang menjalankan WebAssembly dan worker. Batas yang ditembus sandbox V8. Mekanismenya signature function import diperiksa lalu dimodifikasi bersamaan dari thread lain sebelum dipakai. Bukti dampaknya baca tulis arbitrer di dalam sandbox. Diterima sebagai bypass sandbox V8. Silangnya memory corruption dan sandbox escape, inti tembusnya concurrent modification tanpa hardening.

Pola cek lalu pakai pada memori bersama.

### 10. Microsoft Windows Admin Center, TOCTOU validasi DLL updater

Platform Microsoft MSRC. Dilaporkan 5 Agu 2025, bounty 3 Sep 2025, CVE-2025-64669. Payout 5.000 dolar AS.
URL asli https://cymulate.com/blog/cve-2025-64669-windows-admin-center/

Posisi penyerang pengguna lokal standar. Batas yang ditembus proses updater privilegenya SYSTEM. Mekanismenya validasi signature DLL selesai di proses utama, lalu updater dibuka sesudahnya, sehingga DLL penyerang disalin masuk di antara validasi dan load. Bukti dampaknya DLL penyerang jalan sebagai SYSTEM dan menulis file penanda. Diterima karena pengguna standar mencapai SYSTEM. Silangnya privilege escalation dan izin direktori lemah, inti tembus jalur updaternya TOCTOU validasi.

Pola TOCTOU file dan izin.

### 11. Internet Bug Bounty Rust, TOCTOU symlink pada remove_dir_all

Platform HackerOne. Disclosed 24 Mar 2022. Payout 4.000 dolar AS.
URL asli https://hackerone.com/reports/1520931

Posisi penyerang pihak yang bisa menukar subdirektori di pohon yang akan dihapus proses privilegenya. Batas yang ditembus batas pohon direktori yang dimaksud untuk dihapus. Mekanismenya fungsi memeriksa symlink lalu menghapus berdasarkan path, dan penyerang menukar subdirektori menjadi symlink di antara cek dan pakai. Bukti dampaknya penghapusan privileged keluar dari pohon yang dimaksud. Diterima high karena library standar membawa race file ke aplikasi pemakainya.

Pola TOCTOU symlink.

### 12. Tools for Humanity, race melewati batas verifikasi World ID

Platform HackerOne. Disclosed 4 Apr 2024. Payout 3.000 dolar AS.
URL asli https://hackerone.com/reports/2110030

Posisi penyerang pengguna yang bisa memanggil flow verifikasi cloud. Batas yang ditembus batas maksimum verifikasi per nullifier. Mekanismenya request paralel mencapai backend cloud sebelum penegakan batas tersinkronkan. Bukti dampaknya satu identitas bisa diverifikasi melewati batas yang ditetapkan. Diterima high dan fix memindahkan penegakan ke database sebagai sumber kebenaran.

Pola limit verifikasi tidak atomik.

### 13. Google Chrome, race organize tabs menjadi use after free

Platform Google VRP. Award 21 Jun 2024. Payout 3.000 dolar AS.
URL asli https://issues.chromium.org/issues/325293263

Posisi penyerang halaman web atau ekstensi yang memicu organize tabs dan menutup tab pada saat yang sama. Batas yang ditembus memori proses browser non sandbox. Mekanismenya permintaan organisasi tab berulang balapan dengan penutupan tab sehingga objek dipakai sesudah dibebaskan. Bukti dampaknya use after free dan heap buffer overflow pada ASan. Diterima sebagai korupsi memori yang bisa dipicu dari webpage dengan interaksi ringan. Silangnya memory corruption, inti tembusnya race lifecycle objek.

Pola lifecycle objek native balapan.

### 14. Internet Bug Bounty curl, fopen race condition

Platform HackerOne. Disclosed 27 Jul 2023, CVE-2023-32001. Payout 2.480 dolar AS.
URL asli https://hackerone.com/reports/2078571

Posisi penyerang pihak yang bisa memengaruhi path file yang dibuka aplikasi pemakai libcurl. Batas yang ditembus file yang seharusnya dibuka atau ditulis aplikasi. Mekanismenya pembukaan file balapan dengan perubahan path di antara pemeriksaan dan pemakaian. Bukti dampaknya program mengakui race fopen sebagai kerentanan curl. Diterima karena library jaringan membawa TOCTOU file ke aplikasi pemakainya.

Pola TOCTOU file pada library.

### 15. InnoGames, race aktivasi email memberi diamond tanpa batas

Platform HackerOne. Tahun report 2019, tanggal disclosed persis tidak terbaca dari sumber yang dibuka dan report disebut tidak lagi publik pada daftar disclosed. Payout 2.000 dolar AS.
URL asli https://hackerone.com/reports/509629

Posisi penyerang pemilik akun game yang memegang token aktivasi email. Batas yang ditembus bonus aktivasi sekali pakai dan saldo mata uang game. Mekanismenya endpoint aktivasi dirace dengan token yang sama sebelum penanda token terpakai tercatat. Bukti dampaknya diamond diterima berulang sampai tanpa batas menurut judul report. Diterima karena mata uang berbayar bisa dicetak dari bonus sekali pakai.

Pola token sekali pakai tidak atomik.

### 16. Shopify, tema berbayar dipublish pada jendela instalasi

Platform HackerOne. Disclosed 27 Agu 2020. Payout 2.000 dolar AS.
URL asli https://hackerone.com/reports/953083

Posisi penyerang pengguna toko biasa. Batas yang ditembus entitlement pembelian tema berbayar. Mekanismenya ID tema yang masih proses instalasi diambil dari respons GraphQL lalu mutation publish dikirim sebelum instalasi selesai dan sebelum hak beli ditegakkan. Bukti dampaknya tema berbayar terpublish, bisa diedit, dan file temanya bisa diunduh. Diterima karena jendela provisioning membuka akses berbayar. Silangnya access control, inti tembusnya balapan status instalasi.

Pola jendela provisioning.

### 17. Internet Bug Bounty Adobe Flash, race worker menjadi use after free

Platform HackerOne. Disclosed 12 Nov 2019, CVE-2015-3103. Payout 2.000 dolar AS.
URL asli https://hackerone.com/reports/119657

Posisi penyerang konten yang menjalankan Flash dan worker thread. Batas yang ditembus memori proses Flash. Mekanismenya objek COM diinisialisasi dua kali dan diuninisialisasi saat hitungan turun ke nol oleh main thread, sementara worker memaksa inisialisasi kedua. Bukti dampaknya use after free. Diterima karena urutan thread mengubah lifecycle objek. Silangnya memory corruption, inti tembusnya race lifecycle.

Pola lifecycle objek native balapan.

### 18. Google Chrome Dawn, error handling tanpa device lock

Platform Google VRP. Award 12 Sep 2024. Payout 2.000 dolar AS.
URL asli https://issues.chromium.org/issues/354748063

Posisi penyerang konten yang memicu jalur GPU Dawn. Batas yang ditembus memori proses GPU privilegenya tinggi. Mekanismenya error dihasilkan di dalam Device saat ProcessEvent berjalan tanpa mengambil device lock yang semestinya. Bukti dampaknya heap use after free pada penyelesaian event device lost. Diterima sebagai korupsi memori proses GPU walau PoC demonstratif tidak ada. Silangnya memory corruption, inti tembusnya ketiadaan locking.

Pola state bersama native tanpa locking.

### 19. Google Chrome, race overlay state observer menjadi use after free

Platform Google VRP. Award 15 Nov 2024. Payout 2.000 dolar AS.
URL asli https://issues.chromium.org/issues/354824998

Posisi penyerang konten media pada Windows yang memicu jalur overlay. Batas yang ditembus memori proses renderer dan GPU. Mekanismenya satu thread membebaskan provider overlay sementara thread lain masih memegang pointer dan memanggil callback. Bukti dampaknya heap use after free pada pembuatan observer. Diterima sebagai korupsi memori sandbox walau mitigasi membuatnya berat. Silangnya memory corruption, inti tembusnya race free dan use antar thread.

Pola free dan use antar thread.

### 20. Bugcrowd program e commerce Yunani tidak disebut namanya, gift card dipakai dua akun

Platform Bugcrowd. Writeup 2024. Payout 650 dolar AS.
URL asli https://kallenosf.com/blog/2024/bug-bounty/

Posisi penyerang pemilik beberapa akun sendiri dan satu gift card sah. Batas yang ditembus penandaan gift card sudah dipakai. Mekanismenya kode yang sama diterapkan paralel dari tiga akun, dan sekitar 90 persen percobaan berhasil menerapkan ke dua akun. Bukti dampaknya gift card maksimum 150 euro bisa menjadi nilai belanja 300 euro dan prosesnya bisa diulang. Diterima P3 sesudah video PoC diminta triager.

Pola gift card tidak atomik lintas akun.

### 21. Reddit, verifikasi pembelian Google Play dikreditkan berulang

Platform HackerOne. Disclosed 27 Okt 2021. Payout 500 dolar AS.
URL asli https://hackerone.com/reports/801743

Posisi penyerang pengguna aplikasi Android yang membeli koin sekali. Batas yang ditembus penandaan transaksi pembelian sudah dikreditkan. Mekanismenya endpoint verifikasi pembelian dirace dengan token transaksi yang sama, 9 dari 10 request paralel lolos pada PoC. Bukti dampaknya saldo koin naik berkali kali dari satu pembelian. Diterima medium karena log memungkinkan penyesuaian saldo, dan fix memakai memcache lock.

Pola verifikasi pembayaran tidak idempotent.

### 22. HackerOne, race bergabung grup CTF membuat anggota duplikat

Platform HackerOne. Disclosed 8 Jan 2023. Payout 500 dolar AS.
URL asli https://hackerone.com/reports/1540969

Posisi penyerang pengguna undangan grup CTF. Batas yang ditembus keanggotaan unik per pengguna per grup. Mekanismenya request join paralel lolos sebelum keanggotaan pertama tercatat. Bukti dampaknya pengguna tampil berkali kali di daftar anggota dan statistik grup berubah. Diterima low walau skor flag tidak ikut berlipat.

Pola klaim unik tidak atomik.

### 23. Shopify, race membuat lokasi melewati limit toko

Platform HackerOne. Disclosed 5 Okt 2018. Payout 500 dolar AS.
URL asli https://hackerone.com/reports/413759

Posisi penyerang pemilik toko biasa. Batas yang ditembus limit jumlah lokasi sesuai plan. Mekanismenya request pembuatan lokasi paralel membaca jumlah lama yang sama. Bukti dampaknya lokasi toko melewati limit. Diterima saat itu dan program menambah transactional locking, lalu menyatakan tidak lagi menerima race bypass plan limit.

Pola limit objek dilewati request paralel.

### 24. Internet Bug Bounty curl, siglongjmp race pada resolver sinkron

Platform HackerOne. Disclosed 26 Mei 2023, CVE-2023-28320. Payout 480 dolar AS.
URL asli https://hackerone.com/reports/1990421

Posisi penyerang aplikasi multithread pemakai libcurl yang memicu resolver sinkron. Batas yang ditembus integritas buffer global resolver. Mekanismenya buffer global tidak dilindungi mutex saat siglongjmp dipakai bersamaan. Bukti dampaknya aplikasi bisa crash atau berperilaku salah. Diterima low sebagai race library. Silangnya denial of service, inti tembusnya ketiadaan locking.

Pola state global native tanpa locking.

### 25. Keybase, satu undangan mendaftarkan banyak pengguna

Platform HackerOne. Tanggal disclosed persis tidak terbaca dari sumber yang dibuka, report sesudah redesign sistem undangan. Payout 350 dolar AS.
URL asli https://hackerone.com/reports/148609

Posisi penyerang pemegang satu undangan Keybase. Batas yang ditembus penandaan undangan sudah dipakai untuk registrasi. Mekanismenya registrasi paralel memakai undangan yang sama sebelum penanda terpakai tercatat. Bukti dampaknya banyak pengguna terdaftar dari satu undangan. Diterima karena gerbang registrasi undangan runtuh.

Pola klaim unik registrasi tidak atomik.

### 26. Keybase, race undangan melewati limit invite

Platform HackerOne. Dilaporkan 5 Feb 2015. Payout 350 dolar AS.
URL asli https://hackerone.com/reports/115007

Posisi penyerang pengguna Keybase dengan sisa undangan terbatas. Batas yang ditembus limit jumlah undangan per pengguna. Mekanismenya request kirim undangan paralel dengan email berbeda lolos sebelum sisa undangan berkurang. Bukti dampaknya undangan terkirim melewati limit, dan fix mengambil lock sebelum memproses undangan. Diterima karena limit registrasi yang dijaga program bisa dilewati.

Pola limit undangan dilewati request paralel.

### 27. Helium, transfer data credits menciptakan kredit ekstra

Platform HackerOne. Disclosed 27 Nov 2020. Payout 250 dolar AS.
URL asli https://hackerone.com/reports/974892

Posisi penyerang pemilik dua organisasi sendiri. Batas yang ditembus saldo data credits organisasi pengirim. Mekanismenya transfer antar organisasi dirace sehingga saldo pengirim tidak dicek dan dikurangi secara atomik. Bukti dampaknya organisasi penerima mendapat kredit ekstra tanpa pembelian. Diterima karena kredit berbayar bisa diciptakan dari transfer sendiri.

Pola transfer saldo tidak atomik.

### 28. Judge.me, race follow menaikkan follower palsu

Platform HackerOne. Disclosed 1 Agu 2022. Payout 250 dolar AS.
URL asli https://hackerone.com/reports/1566017

Posisi penyerang pengguna biasa pada halaman people. Batas yang ditembus integritas metrik follower. Mekanismenya aksi like atau follow dirace sehingga jumlah follower naik tidak sah. Bukti dampaknya follower palsu tampil sebagai metrik publik. Diterima low karena program ingin metrik follower akurat walau tidak ada kerugian langsung.

Pola counter duplikat.

### 29. Mega, reuse kupon dan race pembelian premium

Platform direct program. Tanggal writeup persis tidak terbaca dari ringkasan sumber yang dibuka. Payout 250 euro untuk satu rangkaian temuan.
URL asli https://www.josipfranjkovic.com/blog/race-conditions-on-web

Posisi penyerang pemilik akun Mega biasa. Batas yang ditembus penandaan kupon terpakai, saldo, dan masa premium. Mekanismenya kupon dipakai ulang dengan race dan request pembelian premium paralel menurunkan saldo sambil menambah waktu premium berkali kali sampai saldo negatif. Bukti dampaknya masa premium bertambah melewati pembayaran. Diterima sebagai satu rangkaian dan bounty diminta peneliti untuk didonasikan, jadi dihitung satu report.

Pola kupon dan pembelian tidak atomik.

### 30. YesWeHack program payment gateway tidak disebut namanya, capture dan void berlipat

Platform YesWeHack. Tanggal writeup persis tidak terbaca dari halaman peneliti yang dibuka. Payout 200 euro.
URL asli https://www.jojinjohn.me/writeups

Posisi penyerang pengguna API payment gateway enterprise. Batas yang ditembus authorized amount pesanan. Mekanismenya 10 request partial capture paralel untuk item yang sama menghasilkan 6 capture berhasil, lalu void paralel menghasilkan pembatalan duplikat. Bukti dampaknya item 30 euro tertangkap 180 euro dan jumlah capture plus cancellation melewati authorized amount. Diterima medium karena invarian transaksi pembayaran runtuh.

Pola capture dan void tidak idempotent.

### 31. Figma, race unlike menghapus love react orang lain

Platform HackerOne. Disclosed 10 Okt 2020. Payout 150 dolar AS.
URL asli https://hackerone.com/reports/996141

Posisi penyerang pengguna community files yang sudah memberi satu love react. Batas yang ditembus aturan satu pengguna hanya bisa menghapus likenya sendiri. Mekanismenya seratus request unlike bersamaan bisa menghapus seratus like. Bukti dampaknya hitungan react komunitas turun melewati hak pengguna. Diterima walau program sudah tahu dan fixnya sudah ada di repository, karena reportnya berkualitas.

Pola counter duplikat.

### 32. Chaturbate, race melewati limit subdomain whitelabel

Platform HackerOne. Disclosed 27 Sep 2018. Payout 100 dolar AS.
URL asli https://hackerone.com/reports/395351

Posisi penyerang pemilik akun whitelabel biasa. Batas yang ditembus limit 5 subdomain whitelabel. Mekanismenya pembuatan subdomain dirace sebelum jumlah tercatat. Bukti dampaknya subdomain melewati limit. Diterima resolved walau program menyebut limitnya soft limit.

Pola limit objek dilewati request paralel.

## Tidak dihitung dan tersaring

Reverb report 759247 gift card 25 dolar AS diredeem 7 kali menjadi 175 dolar AS di sandbox, tetapi nominal bounty tidak tampil di report asli dan sumber sekunder bertentangan, jadi tidak dihitung. Program juga menyebut logika belakang layar kemungkinan menangkap transaksi di situs asli dan membalikkannya.

Instacart report 157996 kupon yang sama diredeem berulang dan dua kupon pengguna baru ditumpuk asinkron, tetapi nominal bounty tidak tampil, jadi tidak dihitung.

FetLife report 1460373 invite tanpa batas dengan race dan cancel refund recycle, tetapi nominal tidak terbaca dan kebijakan sekarang mengecualikan race bypass numerical limits tanpa data sensitif atau eskalasi privilegenya, jadi tidak dihitung berbayar dan kebijakannya masuk file negatif.

Automattic report 2616045 satu domain gratis per akun dilewati request transaksi paralel dan program menyatakan eligible, tetapi nominal tidak terbaca, jadi tidak dihitung.

HackerOne report 429026 race confirm retest menghasilkan pembayaran duplikat, tetapi nominal tidak terbaca dari daftar yang dibuka, jadi tidak dihitung.

HackerOne report 220445 race duplicate payouts, tetapi nominal sumber sekunder bertentangan antara 750, 1.000, dan 2.500 dolar AS, jadi tidak dihitung.

VK.com report 729064 dan 1035320 masing masing 200 dolar AS, tetapi detail mekanisme dan dampaknya tidak terbaca dari sumber yang dibuka, jadi tidak dihitung.

PlayStation report 3320669 double fdrop socket 10.000 dolar AS tersaring karena mekanisme utamanya pemakaian ulang descriptor number untuk mengidentifikasi socket, bukan balapan request atau thread yang terbukti sebagai inti tembus.

GitLab report 822262 12.000 dolar AS tersaring karena mekanisme utamanya path traversal NuGet dan race hanya rantai tambahan.

Internet Bug Bounty Airflow report 1690093 2.400 dolar AS tersaring karena mekanisme utamanya umask nol dan file world writable, symlink race hanya langkah tambahan.

Coinbase report 307239 10.000 dolar AS tersaring karena sumber yang dibuka tidak membuktikan request paralel atau balapan sebagai mekanisme utama double payout.

Xen report 2921724 2.162 dolar AS tersaring karena deadlock lock yang tertahan bukan cek lalu pakai yang balapan.

Across Bridge double spend 90.000 dolar AS tersaring karena mekanisme utamanya inkonsistensi state speedup deposit, bukan timing race sebagai inti tembus, dan wilayahnya crypto.

Spark double spend dan leaf race tersaring dari daftar ini karena wilayahnya crypto yang dikerjakan peneliti lain sesi ini.

Stripe report 1717650 tidak dihitung berbayar dan masuk file negatif karena status awalnya Informative dan nominal sekunder bertentangan dengan daftar disclosed.

DigitalOcean promo race tidak dihitung karena peneliti tidak mendapat bounty terpisah. Starbucks gift card race 2015 tidak dihitung berbayar karena tidak ada bounty, dan masuk pembanding negatif direct.

Writeup anonim atau nama program disamarkan dengan klaim nominal besar tidak dihitung kecuali program, platform, dan kredibilitas sumbernya cukup terbaca.
