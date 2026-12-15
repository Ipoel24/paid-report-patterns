# Riset pembanding negatif info disclosure

Tanggal riset 15 Desember 2026. File ini pembanding negatif untuk kartu kuat di info-disclosure.md, dengan cadangan-info-disclosure.md dan peta-kegagalan.md sebagai batas tambahan. Kasus yang sudah dipakai di riset access control tidak dipakai lagi.

Hasil utama 13 kasus kuat dengan status negatif atau tanpa bounty dan alasan triager atau vendor yang terbaca dari report asli, halaman disclosed resmi, Bugzilla vendor, atau disposition vendor. Rinciannya Bugcrowd 1 kasus, HackerOne 5 kasus, advisory vendor dan Bugzilla vendor 7 kasus. Intigriti dan YesWeHack dicari juga, tetapi tidak ditemukan report negatif publik dengan status dan alasan triager yang terbaca sebagai teks resmi. Kebijakan program dan sinyal lemah dari dua platform itu dicatat di lampiran dan tidak dihitung sebagai kasus kuat.

Dua kasus perlu dibaca apa adanya. Mozilla Flickr status akhirnya Resolved tanpa bounty, bukan Informative, dan ringkasan resmi Mozilla menyatakan report sejenis akan ditutup informative. HackerOne audit log statusnya Duplicate tetapi tetap diberi bonus total 1000 dolar AS karena kesalahan komunikasi retest dan nilai cleanup tambahan. Dua kasus itu tetap berguna sebagai batas, tetapi tidak boleh diceritakan sebagai penolakan nol bayaran biasa.

Kartu kuat yang dirujuk:

Kartu 1 secret atau kredensial hidup bocor ke pihak tidak berhak.
Kartu 2 file atau endpoint publik berisi data internal.
Kartu 3 data sensitif muncul di response yang seharusnya menyaringnya.

## Kartu 1. Secret terlihat, tetapi publik, mati, tidak terjangkau, atau hanya membuka data publik

### 1. ClickUp, SDK key feature flag di bundle JavaScript

Program ClickUp. Platform Bugcrowd, alasan terbaca dari postmortem resmi vendor. Judul singkat laporan Split.io SDK key disclosure. URL https://clickup.com/blog/april-27th-update/ Tanggal report awal 17 Januari 2025. Status informational di Bugcrowd.

Alasan vendor diringkas: client side SDK key memang sengaja tertanam di bundle JavaScript agar SDK bisa mengevaluasi feature flag di browser. Kunci itu sendiri bukan kerentanan. Report awal tidak memuat email pelanggan dan token API pelanggan yang belakangan ditemukan di konfigurasi flag.

Konteks batasnya penting. Pada 8 April 2026 report baru di HackerOne memuat 893 email pelanggan dan satu token API pelanggan hidup di konfigurasi flag. Report baru itu sempat ditutup duplicate pada 10 April 2026, tetapi ClickUp mengakui penutupan duplicate itu keliru karena dampaknya jauh lebih luas. Peneliti akhirnya diberi bounty.

Mirip kartu kuat: Kartu 1, dengan unsur Kartu 3 karena data sensitif sebenarnya ada di konfigurasi yang bisa diquery publik, bukan di SDK keynya.

Pelajaran batas: jangan berhenti di kunci publik. Nilai report ada pada isi konfigurasi yang bisa diambil memakai kunci itu, misalnya email, token hidup, atau data internal lain. Saat mengajukan dampak lanjutan sesudah report kunci saja, bedakan secara eksplisit dari report lama agar tidak dibaca duplicate.

### 2. Mozilla, Flickr API key di repo publik

Program Mozilla. Platform HackerOne. Judul Flickr API key leaked in GitHub commit. URL https://hackerone.com/reports/1992261 Tanggal submit 18 Mei 2023, resolved 26 Mei 2023, keputusan tidak eligible bounty 15 Juni 2023, disclosed 26 September 2023. Status akhir Resolved tanpa bounty, di luar scope, dan ringkasan resmi menyatakan report sejenis akan ditutup informative.

Alasan program diringkas: kunci dipakai mengambil data publik Flickr dan tidak menimbulkan risiko keamanan. Endpoint yang dipakai peneliti mengembalikan foto publik terbaru, bukan foto privat pengguna. Kunci tetap dicabut, tetapi paparannya di luar scope program.

Mirip kartu kuat: Kartu 1.

Pelajaran batas: API key yang bocor belum cukup. Harus dibuktikan kunci membuka data privat, aksi tulis, kuota berbayar yang bisa disalahgunakan secara konkret, atau sumber daya lain di luar data publik. Pencabutan kunci oleh vendor juga tidak otomatis berarti reportnya dibayar.

### 3. Open WebUI, hardcoded secret yang ternyata dead code

Program atau produk Open WebUI. Platform advisory vendor dan CVE, report asal huntr menurut halaman vendor. Judul singkat CVE-2025-15603, dugaan default WEBUI_SECRET_KEY hardcoded. URL https://docs.openwebui.com/security/vendor-dispositions/cve-2025-15603.txt Tanggal CVE diterbitkan 9 Maret 2026, disposition vendor 5 Mei 2026, CVE resmi rejected 18 Juni 2026. Status akhir Rejected, practically unexploitable menurut vendor, lalu record CVE ditarik CNA.

Alasan vendor diringkas: nilai default yang dilaporkan adalah dead code pada jalur startup yang didukung. start.sh, start_windows.bat, dan open-webui serve mengatur atau membuat WEBUI_SECRET_KEY sebelum backend mengimpor konfigurasi. Nilai default hanya bisa tercapai bila operator menjalankan uvicorn langsung, jalur yang tidak didukung dan tidak aman.

Mirip kartu kuat: Kartu 1.

Pelajaran batas: string secret di kode belum membuktikan secret hidup di deployment yang didukung. Harus dibuktikan jalur startup resmi benar benar memakai nilai itu dan token atau cookie yang ditandatangani dengannya diterima instance nyata.

### 4. Open WebUI, kredensial login lewat HTTP polos

Program atau produk Open WebUI. Platform advisory vendor dan CVE, report asal Zero Day Initiative menurut halaman vendor. Judul singkat CVE-2026-0767, kredensial terkirim cleartext bila deployment memakai HTTP polos. URL https://docs.openwebui.com/security/vendor-dispositions/cve-2026-0767.txt Tanggal CVE diterbitkan 23 Januari 2026, CVE resmi rejected 2 September 2026. Status akhir Rejected, not a vulnerability.

Alasan vendor diringkas: HTTP polos memang tidak terenkripsi untuk aplikasi apa pun. Open WebUI adalah backend HTTP, sedangkan terminasi TLS di reverse proxy, load balancer, atau platform adalah keputusan deployment operator. Skenario itu menuntut operator menjalankan layanan tanpa HTTPS dan penyerang berada di jaringan berdekatan.

Mirip kartu kuat: Kartu 1, karena yang diklaim terbuka adalah kredensial login, tetapi paparannya lahir dari pilihan transport operator, bukan secret yang dikirim produk ke pihak tidak berhak.

Pelajaran batas: kredensial yang terlihat di traffic belum cukup bila produk berjalan di balik TLS sesuai deployment yang didukung. Versi kuat butuh bukti produk memaksa transport tidak aman, menurunkan HTTPS ke HTTP, mengirim kredensial ke pihak ketiga, atau membuka kredensial di luar sesi pemiliknya.

## Kartu 2. Endpoint atau file publik, tetapi isinya metadata, data publik, atau label sensitif saja

### 5. Yelp, versi nginx di halaman 404

Program Yelp. Platform HackerOne. Judul Nginx server version disclosure on engineeringblog. URL https://hackerone.com/reports/180346 Tanggal submit 5 November 2016, ditutup 8 November 2016, disclosed 9 November 2017. Status akhir Informative.

Alasan triager diringkas: informasi versi saja bukan kerentanan keamanan. Menghilangkan nomor versi juga tidak mencegah fingerprinting server karena ada banyak cara lain mengenalinya.

Mirip kartu kuat: Kartu 2, versi metadata dan endpoint publik tanpa isi internal.

Pelajaran batas: versi produk baru berarti bila dikaitkan ke kerentanan dikenal yang benar benar bisa dieksploitasi di host itu, atau host yang sama membuka data dan fungsi lain. Klaim bisa mencari exploit untuk versi itu masih teoretis.

### 6. Mozilla, versi Apache di header HTTP

Program Mozilla. Platform Bugzilla vendor. Judul Bug Bounty Report: Apache Server Version Disclosure. URL https://bugzilla.mozilla.org/show_bug.cgi?id=1936806 Tanggal persis tidak terbaca di halaman yang dibuka, halaman menunjukkan dibuka dan ditutup sekitar 2 tahun sebelum akses riset ini. Status akhir RESOLVED, INVALID.

Alasan vendor diringkas: pengungkapan versi Apache saja tidak dianggap kerentanan tanpa proof of concept exploit, dan temuan itu juga di luar scope program Mozilla.

Mirip kartu kuat: Kartu 2.

Pelajaran batas: menyebut CVE untuk versi yang terlihat tidak sama dengan membuktikan host itu rentan. Backport, konfigurasi modul, dan patch level bisa memutus klaim. Bukti kuat harus menunjukkan exploit atau dampak nyata pada host yang sama, bukan daftar CVE dari banner.

### 7. Uber, stack trace dan path file di response error

Program Uber. Platform HackerOne. Judul Information Disclosure on lite.uber.com. URL https://hackerone.com/reports/133375 Tanggal submit dan ditutup 21 April 2016, disclosed 7 Juli 2016. Status akhir Informative.

Alasan triager diringkas: temuan dinilai best practice. Stack trace yang tidak membuka informasi sensitif berada di luar scope program, dan triager tidak melihat local file disclosure pada bukti itu. Isi yang dilaporkan adalah stack trace Node.js, path file, dan nama modul internal.

Mirip kartu kuat: Kartu 2 dan Kartu 3, karena response error memuat metadata internal tetapi tidak memuat data sensitif.

Pelajaran batas: path, nama modul, dan struktur stack belum menjadi data internal yang dibayar. Versi kuat butuh isi file, secret, data pengguna, konfigurasi sensitif, atau rantai terbukti dari metadata itu ke akses terlarang.

### 8. curl, file .git/config dari repo yang sudah publik

Program curl. Platform HackerOne. Judul Exposed .git/config File Leading to Potential Sensitive Information Disclosure. URL https://hackerone.com/reports/3612891 Tanggal submit 18 Maret 2026, ditutup 18 Maret 2026, disclosed 20 Maret 2026. Status akhir Not Applicable.

Alasan vendor diringkas: tidak dianggap isu keamanan karena repo gitnya memang sudah publik.

Mirip kartu kuat: Kartu 2.

Pelajaran batas: file .git atau konfigurasi repo hanya bernilai bila isinya belum publik, misalnya remote privat, kredensial, token, email internal yang tidak publik, atau riwayat commit yang membuka secret. Nama file sensitif tidak menggantikan pembacaan isi.

### 9. Mozilla, directory listing hg.m.o/users

Program Mozilla Developer Services. Platform Bugzilla vendor. Judul Directory Listing of hg.m.o/users. URL https://bugzilla.mozilla.org/show_bug.cgi?id=1340905 Tanggal persis tidak terbaca di halaman yang dibuka, halaman menunjukkan dibuka dan ditutup sekitar 9 tahun sebelum akses riset ini, dengan build ID report bertanggal 25 Januari 2017. Status akhir RESOLVED, INVALID.

Alasan vendor diringkas: directory listing itu by design dan selalu begitu. Pengungkapan email di layanan itu disetujui karena pengguna tahu sejak awal dan memilih memakai layanan tersebut. File konfigurasi yang terlihat di listing juga tersedia di repo version control tools.

Mirip kartu kuat: Kartu 2, dengan unsur Kartu 3 karena email pengguna ikut terlihat.

Pelajaran batas: directory listing dan email tidak otomatis privat. Harus dibantah model opt in dan status publik isinya. Versi kuat butuh file yang tidak dimaksudkan publik, data pengguna yang tidak menyetujui publikasi, atau isi listing yang membuka kredensial dan dokumen internal.

### 10. Thunderbird, email di file public suffix dalam APK

Program Thunderbird. Platform Bugzilla vendor. Judul Information Disclosure in Decompiled thunderbird APK version 11.1 Leads to Exposure of Emails. URL https://bugzilla.mozilla.org/show_bug.cgi?id=1988919 Tanggal persis tidak terbaca di halaman yang dibuka, halaman menunjukkan dibuka dan ditutup sekitar 1 tahun sebelum akses riset ini, lampiran screenshot bernama tanggal 17 September 2025. Status akhir RESOLVED, INVALID.

Alasan vendor diringkas: file effective_tld_names.dat di dalam APK berisi informasi yang memang tersedia publik. Alamat email di dalamnya adalah kontak publik dari data public suffix, bukan data pengguna Thunderbird yang bocor dari aplikasi.

Mirip kartu kuat: Kartu 2 dan Kartu 3, karena file dalam paket aplikasi memuat banyak alamat email, tetapi sumber datanya publik.

Pelajaran batas: jumlah email yang besar tidak menaikkan nilai bila sumbernya dataset publik. Harus dibuktikan email itu privat, berasal dari akun pengguna, atau tidak tersedia di sumber publik yang sama. Nama file dan lokasi di APK tidak menggantikan asal usul data.

## Kartu 3. Field terlihat, tetapi opt in, posisi pemanggil sudah setara pemilik, atau fixnya sama dengan report lama

### 11. Open WebUI, error oracle enumerasi file oleh admin

Program atau produk Open WebUI. Platform advisory vendor dan CVE, report asal huntr atau Protect AI menurut halaman vendor. Judul singkat CVE-2024-7038, File Name enumeration leads to information disclosure. URL https://docs.openwebui.com/security/vendor-dispositions/cve-2024-7038/ Tanggal CVE diterbitkan 9 Oktober 2024, disposition vendor 8 Juli 2026, CVE resmi rejected 16 Juli 2026. Status akhir Rejected, out of scope.

Alasan vendor diringkas: endpoint update embedding model hanya bisa dipanggil administrator. Administrator sudah punya akses langsung dan lengkap ke filesystem server yang ia operasikan, jadi perbedaan pesan error untuk path yang ada dan tidak ada tidak menembus batas keamanan.

Mirip kartu kuat: Kartu 2 dan Kartu 3, bentuknya oracle keberadaan file lewat beda response.

Pelajaran batas: oracle informasi hanya bernilai bila pemanggil berada di bawah batas yang dilindungi. Bila posisi penyerang sudah setara pemilik data atau admin filesystem, tidak ada kerahasiaan yang ditembus.

### 12. Open WebUI, nama dan email owner instance

Program atau produk Open WebUI. Platform advisory vendor dan CVE, report asal huntr atau Protect AI menurut halaman vendor. Judul singkat CVE-2024-7046, endpoint admin details tanpa cek admin. URL https://docs.openwebui.com/security/vendor-dispositions/cve-2024-7046.txt Tanggal CVE diterbitkan 20 Maret 2025, disposition vendor 22 Juli 2026, CVE resmi rejected 13 Agustus 2026. Status akhir Rejected, not a vulnerability.

Alasan vendor diringkas: endpoint itu memang dibuat untuk memberi tahu pengguna yang menunggu approval siapa yang harus dihubungi. Endpoint hanya mengembalikan display name dan contact email owner, dan hanya saat administrator menyalakan SHOW_ADMIN_DETAILS. Saat setting mati, endpoint mengembalikan HTTP 400 dan tidak membuka apa pun.

Mirip kartu kuat: Kartu 3.

Pelajaran batas: email yang terlihat belum tentu bocor bila pemilik atau admin instance memilih mempublikasikannya untuk fungsi kontak. Versi kuat butuh bukti setting privasi dilanggar, field lain ikut terbuka, atau email tampil ke audiens yang tidak dimaksudkan produk.

### 13. HackerOne, email pengguna terlihat lewat audit log tim

Program HackerOne. Platform HackerOne. Judul View any user email using the Team's audit log section. URL https://hackerone.com/reports/2404415 Tanggal report kedua diajukan 6 Maret 2024, penjelasan resmi CISO 22 Maret 2024. Status akhir Duplicate dari report https://hackerone.com/reports/2382120

Alasan program diringkas: report audit log dan report sebelumnya berasal dari perubahan kode yang sama. Satu perubahan satu baris pada lapisan generik yang sama memperbaiki kedua manifestasi, termasuk email yang dipakai audit log dan undangan claim bounty. Karena itu report kedua dinilai duplicate, bukan temuan terpisah. HackerOne memberi bonus total 1000 dolar AS karena komunikasi retest report pertama keliru dan report duplicate memberi nilai tambahan untuk cleanup audit log.

Mirip kartu kuat: Kartu 3.

Pelajaran batas: permukaan sibling yang membuka field sensitif yang sama bisa tetap duplicate bila root cause dan fixnya satu baris yang sama. Untuk mengklaim temuan baru, buktikan fix terpisah, data berbeda, batas berbeda, atau bypass sesudah fix benar benar live.

## Lampiran yang tidak dihitung kuat

### Intigriti

Pencarian report negatif publik Intigriti tidak menemukan halaman disclosed resmi dengan status dan alasan triager yang terbaca sebagai teks. Yang ditemukan adalah kebijakan program. Contohnya HERE Technologies di https://app.intigriti.com/programs/heretechnologies/heretechnologies/detail dan Tomorrowland di https://app.intigriti.com/programs/tomorrowland/tomorrowland/detail

Kebijakan yang berulang mengecualikan API key disclosure tanpa dampak bisnis terbukti, verbose message atau directory listing tanpa informasi sensitif, Google Maps API key, username disclosure, stack trace tanpa data sensitif, dan versi software. Itu kebijakan, bukan kasus report, jadi tidak dihitung sebagai pembanding kuat.

Pelajaran yang masih bisa dicatat: di Intigriti, gerbang dampak terbukti harus dibaca sebelum report kunci, versi, listing, dan stack trace diajukan. Tanpa report asli, batas persis triager tidak boleh dikarang.

### YesWeHack

Pencarian report negatif publik YesWeHack tidak menemukan halaman disclosed resmi dengan status dan alasan triager yang terbaca. Program YesWeHack umumnya melarang disclosure penuh maupun parsial. Contoh kebijakan yang terbaca adalah Kiteworks di https://yeswehack.com/programs/kiteworks-public-bug-bounty-program-1 dan Moneybox di https://yeswehack.com/programs/moneybox-bug-bounty

Kebijakan yang berulang mengecualikan disclosure tanpa proof of concept yang bisa dieksploitasi, stack trace, path disclosure, directory listing, versi software, IP disclosure, secret pihak ketiga, EXIF metadata, public API key seperti Google Maps dan Firebase, serta secret curian atau tidak berlaku di scope. Itu kebijakan, bukan kasus report, jadi tidak dihitung sebagai pembanding kuat.

### Bugcrowd writeup peneliti dengan program disamarkan

URL https://cyberroute.github.io/post/2026-12-02-bugcrowd-writeup/ Peneliti menyebut report pertama submit 24 Juni 2026, ditriase P2, lalu duplicate dan belakangan turun P3. Report kedua submit 25 Juni 2026 dan akhirnya Not Reproducible. Polanya relevan dengan cadangan placeholder lawan plaintext karena endpoint utama menampilkan placeholder kredensial admin, sedangkan endpoint samping dan job record mengembalikan password plaintext.

Alasan triager hanya tampil sebagai gambar status dan tidak ada penjelasan teks. Nama program juga disamarkan. Karena itu kasus ini tidak dihitung kuat. Nilai pakainya hanya sinyal lemah untuk pola beda redaksi antar jalur.

### Notion email editor halaman publik

Sumber yang ditemukan adalah berita dan tulisan pihak ketiga, bukan report asli. URL https://cyberinsider.com/notion-pages-have-leaked-user-data-via-an-unauthenticated-api-since-2022/ Berita menyebut report HackerOne Juli 2022 ditriase informative, report berikutnya duplicate, dan vendor menyatakan perilaku terdokumentasi serta pengguna diperingatkan saat publish. Peneliti membantah kecukupan peringatan itu.

Karena alasan triager tidak terbaca dari report asli, kasus ini tidak dihitung kuat. Sinyal lemahnya adalah janji peringatan publish dan dokumentasi by design harus dibaca sebelum mengklaim email editor sebagai bocor.

### Report HackerOne dengan alasan atau status tidak terbaca

Nextcloud username enumeration di https://hackerone.com/reports/667613 submit dan ditutup Informative pada 5 Agustus 2019, disclosed 11 November 2019. Alasan triager tidak terbaca di halaman report. Komentar penutup hanya ajakan melanjutkan hacking dan keputusan tidak eligible bounty. Tidak dihitung kuat.

On GraphQL introspection di https://hackerone.com/reports/1132803 halaman yang dibuka hanya memuat isi report. Status akhir, tanggal tutup, dan alasan triager tidak terbaca. Tidak dihitung kuat.

GitLab keberadaan private project di https://hackerone.com/reports/605608 isi report menunjukkan beda response untuk project yang ada dan tidak ada. Status akhir, tanggal tutup, dan alasan triager tidak terbaca di halaman yang dibuka. Tidak dihitung kuat.

AWS VDP S3 bucket konfigurasi Twitch IVS di https://hackerone.com/reports/3382796 halaman yang dibuka hanya menampilkan fragmen komentar peneliti tertanggal 14 November 2025. Status akhir dan alasan triager tidak terbaca. Tidak dihitung kuat.

Shopify GraphQL introspection di https://hackerone.com/reports/2886723 ringkasan report menyatakan introspection sengaja diaktifkan by design dan bukan kerentanan. Status akhir dan tanggal tidak terbaca. Tidak dihitung kuat.

### Kasus yang akhirnya dibayar, jadi bukan pembanding negatif final

Legal Robot S3 bucket publik di https://hackerone.com/reports/163476 submit dan resolved 26 Agustus 2016. Vendor menyatakan bucket berisi aset statis publik seperti logo dan video landing page, tetapi tetap memberi bounty. Bukan pembanding negatif karena dibayar.

HackerOne total paid bounty disclosure di https://hackerone.com/reports/674757 sempat ditutup Duplicate pada 16 Agustus 2019, lalu Informative pada 2 Desember 2019 dengan alasan functionality working as intended. Kemudian dibuka lagi, diberi bounty 500 dolar AS, dan ditutup Resolved pada 24 Februari 2020 karena program mengakui kesalahan triase. Bukan pembanding negatif final.

## Ringkasan batas yang berulang

1. Secret harus hidup, milik pihak lain, terjangkau di deployment yang didukung, dan membuka sesuatu di luar fungsi publiknya. Kunci klien, kunci data publik, dead code, dan transport pilihan operator berhenti di batas itu.
2. Isi endpoint harus dibaca, bukan disimpulkan dari nama file, label internal, directory listing, atau jumlah email. Repo publik, dataset publik, dan listing opt in tidak menembus batas.
3. Versi, banner, stack trace, path, dan nama modul adalah metadata. Nilai naik hanya bila ada isi sensitif atau rantai dampak konkret pada host yang sama.
4. Field response harus benar benar privat menurut model produk. Email kontak opt in, identifier publik, dan data yang memang dipasang untuk audiens itu bukan bocor.
5. Posisi penyerang tidak boleh sudah setara pemilik data. Oracle file oleh admin filesystem tidak membuka kerahasiaan baru.
6. Sibling path bisa duplicate bila satu fix yang sama menutup semuanya. Temuan baru butuh fix terpisah, data berbeda, batas berbeda, atau bypass sesudah fix live.
7. Dampak lanjutan harus ditulis eksplisit agar tidak dibaca sebagai report kunci publik atau metadata saja. Kasus ClickUp menunjukkan isi konfigurasi adalah dampaknya, sedangkan SDK keynya bukan.
