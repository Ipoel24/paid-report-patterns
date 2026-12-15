# Riset report SQL injection berbayar, 15 Des 2026

## Angka dulu

36 report inti terverifikasi berbayar dengan nominal jelas, dari 15 program bernama plus 1 program Bugcrowd yang namanya disamarkan di writeupnya. Sebaran platformnya HackerOne 32 report, Intigriti 1 report, Bugcrowd 1 report, Meta direct 1 report, dan PayPal direct 1 report. Program bernamanya Valve, Mail.ru, Eternal, Grab, inDrive, Razer, Uber, Pornhub, InnoGames, GitLab, LocalTapiola, Vanilla, Intel, Meta, dan PayPal.

Catatan sumber apa adanya. Pintu masuk utama bugbounty.wiki kelas SQL injection yang mencatat 2.650 report disclosed dan teknik blind yang mencatat 596 report dengan 29 bounty publik, lalu dicek silang ke daftar disclosed HackerOne yang memuat nominal dan id reportnya. Bugcrowd dicari lebih keras lewat writeup peneliti, halaman disclosed, dan taksonomi VRT. Yang nominalnya terbaca jelas hanya writeup GraphQL blind SQL injection 3.500 dolar AS pada program privat yang namanya disamarkan, jadi dihitung dengan tanda itu dan tidak dipakai buat mengklaim nama program. Intigriti ketemu lewat program Intel, writeupnya menyebut submit lewat portal Intigriti dan bounty 10.000 dolar AS. YesWeHack dicari, yang terbaca halaman program, dojo, dan aturan qualifying, bukan report berbayar individual dengan nominal, jadi 0 di daftar inti. Google VRP dicari, yang terbaca tabel reward umum dan berita lama soal kategori SQL injection, bukan report individual dengan nominal, jadi 0 di daftar inti. Microsoft MSRC dicari, yang terbaca pedoman bounty umum, bukan report SQL injection individual dengan nominal, jadi 0 di daftar inti. Direct maintainer dan direct program masuk lewat Meta dan PayPal.

Batas kelas yang dipakai. SQL injection dihitung bila input penyerang masuk ke query SQL tanpa pemisahan parameter yang aman dan mengubah logika query, termasuk blind boolean, blind time, union, error based, order dan filter, header, cookie, login, dan query analitik. Report yang hasil akhirnya auth bypass atau RCE tetap di sini bila mekanisme utamanya injeksi SQL, dan silangnya disebut satu kalimat. Report RCE murni, auth bypass murni, NoSQL injection, dan Solr injection tidak dihitung di kelas ini.

## Daftar inti

### 1. Valve, filter negara pada report XML membaca database partner

Platform HackerOne. Disclosed 27 Jul 2018. Payout 25.000 dolar AS.
URL asli https://hackerone.com/reports/383127

Posisi penyerang pihak yang bisa mencapai halaman report partner dan parameter filternya. Batas yang ditembus query database di balik report_xml.php. Mekanismenya parameter countryFilter berbentuk array dipakai tanpa validasi dan konstruksi query yang aman. Bukti dampaknya pembacaan data dari database pendukung dinilai critical oleh program. Diterima karena parameter filter yang kelihatan sepele ternyata mengendalikan query.

Pola filter array dan report.

### 2. Meta Oculus, header X-Forwarded-For blind SQL injection mengambil sesi admin

Platform Meta direct. Writeup 31 Agu 2014. Payout 15.000 dolar AS untuk temuan pertama dan eskalasi privilegenya, total rangkaian 30.000 dolar AS.
URL asli https://bugbounty.wiki/r/meta-facebook-popping-a-shell-on-the-oculus-developer-portal

Posisi penyerang anonim yang bisa mengatur header request ke portal developer. Batas yang ditembus database portal dan sesi admin di dalamnya. Mekanismenya nilai header X-Forwarded-For dimasukkan ke SQL tanpa escaping, lalu blind extraction mengambil token sesi admin yang tersimpan plaintext. Bukti dampaknya sesi admin dipakai masuk panel admin dan rangkaian lanjutannya mencapai eksekusi perintah. Diterima karena header yang jarang diuji ternyata sink SQL dan hasil ekstraksinya konkret. Silangnya auth bypass dan RCE, inti tembusnya injeksi SQL di header.

Pola header logging masuk query.

### 3. Mail.ru city-mobil, time based SQL injection

Platform HackerOne. Disclosed 17 Jun 2020. Payout 15.000 dolar AS.
URL asli https://hackerone.com/reports/868436

Posisi penyerang pihak luar ke layanan city-mobil.ru. Batas yang ditembus database layanan taksi itu. Mekanismenya parameter request mengubah query dan delay bersyarat membuktikan inferensi data. Bukti dampaknya blind time based yang konsisten dinilai sangat tinggi oleh program. Diterima karena oracle waktunya mengunci ekstraksi, bukan sekadar error.

Pola blind time based.

### 4. Intel Data Center Manager, guest SQL injection berujung RCE

Platform Intigriti. Writeup Des 2022, CVE-2022-21225. Payout 10.000 dolar AS.
URL asli https://www.rcesecurity.com/2022/12/from-zero-to-hero-part-2-intel-dcm-sql-injection-to-rce-cve-2022-21225/

Posisi penyerang pengguna guest terendah di konsol DCM, dengan prasyarat room dan snapshot yang sudah ada. Batas yang ditembus database konsol lalu host di bawahnya. Mekanismenya field dataName dari JSON digabung ke daftar IN pada prepared statement tanpa sanitasi, jadi prepared statementnya tetap bisa diinjeksi lewat bagian yang dikonkatenasi. Bukti dampaknya jalur dari guest sampai eksekusi di host ditunjukkan peneliti dan Intel menerbitkan advisory. Diterima karena privilegenya paling rendah dan dampak akhirnya penuh. Silangnya RCE, inti tembusnya injeksi SQL.

Pola prepared statement setengah dan field nama properti.

### 5. Mail.ru fleet city-mobil, SQL injection

Platform HackerOne. Disclosed 3 Sep 2020. Payout 10.000 dolar AS.
URL asli https://hackerone.com/reports/881901

Posisi penyerang pihak luar ke fleet.city-mobil.ru. Batas yang ditembus database layanan fleet. Mekanismenya input request masuk query tanpa parameterisasi. Bukti dampaknya injeksi terverifikasi program dengan payout lima digit. Diterima sebagai SQL injection produksi pada permukaan yang sama keluarga layanannya dengan report city-mobil lain, tetapi report dan permukaannya terpisah.

Pola permukaan saudara pada layanan yang sama.

### 6. Mail.ru, wildcard injection pada klausa LIKE

Platform HackerOne. Disclosed 31 Okt 2020. Payout 8.000 dolar AS.
URL asli https://hackerone.com/reports/852306

Posisi penyerang pengguna fitur pencarian atau filter yang memakai LIKE. Batas yang ditembus logika pencocokan pola di query. Mekanismenya wildcard dari pengguna tidak diescape sehingga pola pencarian bisa diperluas melewati maksud fitur. Bukti dampaknya program membayar 8.000 dolar AS, menunjukkan wildcard yang mengubah hasil query dinilai berdampak, bukan sekadar pencarian longgar. Diterima karena batas polanya ditembus dari input.

Pola wildcard LIKE tanpa escaping.

### 7. Mail.ru news, SQL injection tanpa autentikasi dengan output langsung

Platform HackerOne. Disclosed 30 Okt 2020. Payout 7.500 dolar AS.
URL asli https://hackerone.com/reports/818972

Posisi penyerang anonim. Batas yang ditembus database news.mail.ru. Mekanismenya injeksi mengembalikan output langsung ke respons. Bukti dampaknya data query terlihat tanpa oracle blind. Diterima karena posisi anonim dan output langsung membuat ekstraksi tidak perlu ditebak.

Pola output langsung tanpa autentikasi.

### 8. Mail.ru windows10 hi-tech, blind SQL injection

Platform HackerOne. Disclosed 10 Mar 2020. Payout 5.000 dolar AS.
URL asli https://hackerone.com/reports/786044

Posisi penyerang pihak luar ke subdomain hi-tech. Batas yang ditembus database subdomain itu. Mekanismenya blind injection mengubah kondisi query dan responsnya jadi oracle. Bukti dampaknya ekstraksi blind terverifikasi program. Diterima karena subdomain yang kelihatan pinggiran tetap terhubung ke data.

Pola blind di subdomain pinggiran.

### 9. Mail.ru delivery-club, SQL injection ClickHouse

Platform HackerOne. Disclosed 18 Mar 2021. Payout 5.000 dolar AS.
URL asli https://hackerone.com/reports/1024773

Posisi penyerang pengguna layanan delivery-club.ru. Batas yang ditembus query analitik ClickHouse. Mekanismenya input masuk ekspresi query analitik tanpa pemisahan yang aman. Bukti dampaknya injeksi pada mesin analitik terverifikasi dan dibayar setara SQL injection klasik. Diterima karena query analitik tetap query, walau mesinnya bukan database transaksional biasa.

Pola query analitik dan ekspresi filter.

### 10. Eternal Zomato, item_id blind time based

Platform HackerOne. Disclosed 11 Sep 2018. Payout 4.500 dolar AS.
URL asli https://hackerone.com/reports/403616

Posisi penyerang pihak yang bisa mengirim request fitur penandaan menu. Batas yang ditembus database Zomato. Mekanismenya item_id mengubah query, delay bersyarat berdasarkan versi database membuktikan inferensi. Bukti dampaknya peneliti berhenti sesudah konfirmasi versi dan program tetap membayar critical. Diterima karena oracle waktunya bersih dan terkontrol.

Pola identifier numerik blind time.

### 11. Grab drivegrab, SQL injection plugin Formidable Pro

Platform HackerOne. Disclosed 17 Nov 2017. Payout 4.500 dolar AS.
URL asli https://hackerone.com/reports/273946

Posisi penyerang anonim ke situs WordPress Grab. Batas yang ditembus database situs dan dataset mitra pengemudi di dalamnya. Mekanismenya atribut order pada shortcode plugin Formidable Pro masuk klausa ORDER BY tanpa sanitasi. Bukti dampaknya dataset PII mitra sekitar 0,6 persen dari total yang disebut program bisa terjangkau, dan klaim RCE yang tidak terkonfirmasi tidak menaikkan bounty. Diterima high karena data nyata di balik plugin pihak ketiga.

Pola plugin pihak ketiga dan ORDER BY.

### 12. inDrive, blind SQL injection di id.indrive.com

Platform HackerOne. Disclosed 24 Nov 2023. Payout 4.134 dolar AS.
URL asli https://hackerone.com/reports/2051931

Posisi penyerang anonim ke endpoint promosi. Batas yang ditembus database layanan identitas. Mekanismenya parameter path numerik menerima kondisi SQL, kondisi benar mengembalikan entri dan kondisi salah mengembalikan respons kosong, lalu versi database terungkap. Bukti dampaknya oracle boolean yang kontras dan metadata database terbaca. Diterima critical karena permukaannya layanan identitas dan posisinya anonim.

Pola path numerik boolean oracle.

### 13. Razer fortumo easy2pay, SQL injection melewati validasi tanda tangan

Platform HackerOne. Tanggal disclosed tidak terbaca di daftar yang dibuka. Payout 4.000 dolar AS.
URL asli https://hackerone.com/reports/894325

Posisi penyerang pihak luar ke API pembayaran mitra. Batas yang ditembus query transaksi dan validasi tanda tangan di depannya. Mekanismenya parameter TransID diinjeksi dengan cara yang melewati pemeriksaan tanda tangan. Bukti dampaknya injeksi pada jalur pembayaran terverifikasi program. Diterima karena bypass validasinya adalah bagian dari tembusnya, bukan tambahan cerita. Silangnya bypass validasi, inti tembusnya injeksi SQL.

Pola parameter transaksi mitra.

### 14. Uber sctrack, SQL injection

Platform HackerOne. Disclosed 25 Jul 2016. Payout 4.000 dolar AS.
URL asli https://hackerone.com/reports/150156

Posisi penyerang pihak luar ke host tracking email Uber. Batas yang ditembus database host itu. Mekanismenya input request masuk query tanpa parameterisasi. Bukti dampaknya injeksi terverifikasi dengan payout empat ribu dolar. Diterima karena host pendukung tetap membawa data program.

Pola host pendukung dan tracking.

### 15. Bugcrowd program privat disamarkan, GraphQL blind SQL injection

Platform Bugcrowd. Tanggal writeup tidak terbaca persis di sumber yang dibuka. Payout 3.500 dolar AS dan 40 poin.
URL asli https://bugbounty.wiki/r/writeups-i-earned-3500-and-40-points-for-a-graphql-blind-sql-injection-vulnerab

Posisi penyerang peserta undangan program privat yang sudah sangat ramai diuji. Batas yang ditembus database di balik resolver GraphQL. Mekanismenya variabel keyword pada query GraphQL masuk SQL, tanda kutip memicu error 500, alat otomatis gagal mengonfirmasi, lalu pengujian manual time based membuktikan injeksi. Bukti dampaknya delay terkontrol dari payload manual. Diterima karena programnya ramai dan buktinya manual, bukan keluaran scanner. Nama program disamarkan di writeupnya, jadi report ini tidak dipakai buat mengklaim nama program tertentu.

Pola GraphQL variabel masuk SQL.

### 16. Mail.ru city-mobil taxiserv, blind SQL di id_locality

Platform HackerOne. Disclosed 25 Mei 2021. Payout 3.500 dolar AS.
URL asli https://hackerone.com/reports/1134687

Posisi penyerang pihak luar ke endpoint taxiserv. Batas yang ditembus database layanan taksi. Mekanismenya parameter GET id_locality diinjeksi secara blind. Bukti dampaknya oracle blind terverifikasi program. Diterima karena parameter lokasi yang kelihatan enumerasi ternyata sink query.

Pola parameter lokasi GET.

### 17. Mail.ru news, blind SQL injection

Platform HackerOne. Disclosed 10 Mar 2020. Payout 3.000 dolar AS.
URL asli https://hackerone.com/reports/732430

Posisi penyerang pihak luar ke news.mail.ru. Batas yang ditembus database berita. Mekanismenya blind injection pada permukaan yang sama keluarga hostnya dengan report output langsung, tetapi teknik dan reportnya terpisah. Bukti dampaknya ekstraksi blind terverifikasi. Diterima karena blind yang terkontrol tetap dibayar walau output tidak langsung.

Pola blind pada host berita.

### 18. Uber drive marketplace, SQL injection plugin WordPress Huge IT Video Gallery

Platform HackerOne. Disclosed 14 Jun 2016. Payout 3.000 dolar AS.
URL asli https://hackerone.com/reports/125932

Posisi penyerang anonim ke situs marketplace Uber. Batas yang ditembus database WordPress situs itu. Mekanismenya plugin galeri video membawa sink SQL injection. Bukti dampaknya injeksi plugin terverifikasi program. Diterima karena plugin pihak ketiga di aset program tetap tanggung jawab program.

Pola plugin galeri pihak ketiga.

### 19. PayPal Notifications, blind SQL injection

Platform PayPal direct. Dilaporkan Jan 2013 menurut sumber yang dibuka. Payout 3.000 dolar AS.
URL asli https://www.cysecurity.news/2013/02/blind-sql-injection-in-paypal.html

Posisi penyerang pihak luar ke situs notifikasi PayPal. Batas yang ditembus database sistem notifikasi. Mekanismenya blind injection dan nama database ditampilkan alat pengujian di blog peneliti. Bukti dampaknya akses database notifikasi dan patch keesokan harinya karena severitynya tinggi. Diterima karena dampaknya ke sistem notifikasi pembayaran, bukan halaman statis.

Pola blind di sistem notifikasi.

### 20. Uber Anomali Threatstream, SQL injection perangkat lunak pihak ketiga

Platform HackerOne. Disclosed 21 Mar 2017. Payout 2.500 dolar AS.
URL asli https://hackerone.com/reports/206872

Posisi penyerang pihak yang bisa mencapai host internal yang dihosting di luar infrastruktur Uber. Batas yang ditembus database Anomali dan data karyawan di dalamnya. Mekanismenya SQL injection pada perangkat lunak pihak ketiga Threatstream. Bukti dampaknya paparan terbatas ke karyawan, bukan pengguna Uber, dan itu yang menahan nominalnya. Diterima high dengan batas dampak yang disebut program secara eksplisit.

Pola perangkat lunak pihak ketiga dan batas dataset.

### 21. Pornhub YouPorn, time based SQL injection di login username

Platform HackerOne. Tanggal disclosed tidak terbaca di daftar yang dibuka. Payout 2.500 dolar AS.
URL asli https://hackerone.com/reports/203935

Posisi penyerang anonim ke form login. Batas yang ditembus query autentikasi. Mekanismenya parameter POST login username menerima injeksi time based. Bukti dampaknya delay bersyarat pada query login. Diterima karena sinknya tepat di query yang menentukan identitas. Silangnya auth bypass potensial, inti tembusnya injeksi SQL di login.

Pola login username time based.

### 22. Uber desafio5estrelas, SQL injection situs vendor

Platform HackerOne. Disclosed 29 Mar 2021. Payout 2.500 dolar AS.
URL asli https://hackerone.com/reports/476150

Posisi penyerang anonim ke microsite vendor Uber. Batas yang ditembus database microsite yang dibuat dan dikelola vendor. Mekanismenya SQL injection dasar pada situs vendor. Bukti dampaknya data sensitif berpotensi terekspos menurut ringkasan program. Diterima medium karena aset vendor tetap di dalam scope.

Pola microsite vendor.

### 23. Razer Gold, SQL injection parameter txid

Platform HackerOne. Tanggal disclosed tidak terbaca di daftar yang dibuka. Payout 2.000 dolar AS.
URL asli https://hackerone.com/reports/819738

Posisi penyerang pengguna layanan Razer Gold. Batas yang ditembus database transaksi. Mekanismenya parameter txid pada ajax-get-status.php masuk query. Bukti dampaknya injeksi parameter transaksi terverifikasi. Diterima karena identifier transaksi adalah sink klasik yang sering lolos.

Pola identifier transaksi.

### 24. Razer Pay, SQL injection riwayat log undangan

Platform HackerOne. Tanggal disclosed tidak terbaca di daftar yang dibuka. Payout 2.000 dolar AS.
URL asli https://hackerone.com/reports/811111

Posisi penyerang pengguna API pembayaran Razer. Batas yang ditembus database log undangan. Mekanismenya endpoint getInviteHistoryLog menerima input yang masuk query. Bukti dampaknya injeksi pada API pembayaran terverifikasi. Diterima karena endpoint riwayat yang kelihatan baca saja ternyata query dinamis.

Pola endpoint riwayat API.

### 25. InnoGames, blind SQL injection

Platform HackerOne. Tanggal disclosed tidak terbaca di daftar yang dibuka. Payout 2.000 dolar AS.
URL asli https://hackerone.com/reports/758654

Posisi penyerang pengguna game. Batas yang ditembus database game. Mekanismenya blind injection dengan oracle respons. Bukti dampaknya ekstraksi blind terverifikasi program. Diterima karena blind yang terkontrol cukup, tanpa output langsung.

Pola blind di permukaan game.

### 26. Eternal Zomato, blind SQL injection geto2banner

Platform HackerOne. Disclosed 10 Agu 2020. Payout 2.000 dolar AS.
URL asli https://hackerone.com/reports/838855

Posisi penyerang pihak luar ke endpoint banner Zomato. Batas yang ditembus database Zomato. Mekanismenya endpoint geto2banner menerima injeksi blind. Bukti dampaknya oracle blind critical menurut program. Diterima karena endpoint banner yang kelihatan statis ternyata query dinamis.

Pola endpoint banner blind.

### 27. GitLab, SQL injection method order MilestoneFinder

Platform HackerOne. Disclosed 27 Apr 2018. Payout 2.000 dolar AS.
URL asli https://hackerone.com/reports/298176

Posisi penyerang anggota grup yang bisa melihat milestone. Batas yang ditembus database GitLab dan data di luar milestone grupnya. Mekanismenya parameter order diteruskan ke operasi reorder ORM tanpa pemetaan kolom yang aman, urutan milestone berubah mengikuti kondisi SQL dan dipakai menginferensi karakter data. Bukti dampaknya inferensi karakter demi karakter lewat urutan hasil. Diterima critical karena order adalah sink yang tidak bisa diikat sebagai parameter sebagai nilai biasa.

Pola order dan reorder ORM.

### 28. Mail.ru 3igames, SQL injection

Platform HackerOne. Disclosed 6 Apr 2020. Payout 1.500 dolar AS.
URL asli https://hackerone.com/reports/790005

Posisi penyerang pihak luar ke subdomain game Mail.ru. Batas yang ditembus database subdomain itu. Mekanismenya input masuk query tanpa parameterisasi. Bukti dampaknya injeksi terverifikasi program. Diterima karena subdomain game tetap membawa database.

Pola subdomain game.

### 29. Uber partner, SQL injection mengekspos data partner

Platform HackerOne. Disclosed 15 Mar 2021. Payout 1.500 dolar AS.
URL asli https://hackerone.com/reports/361623

Posisi penyerang pihak luar ke uberpartner.eu. Batas yang ditembus data sensitif partner Uber. Mekanismenya SQL injection pada situs partner. Bukti dampaknya paparan data partner disebut di judul dan dinilai high. Diterima karena datasetnya jelas milik pihak lain.

Pola situs partner dan data pihak lain.

### 30. LocalTapiola, SQL injection parameter ctx

Platform HackerOne. Disclosed 8 Des 2016. Payout 1.350 dolar AS.
URL asli https://hackerone.com/reports/181803

Posisi penyerang pihak luar ke aplikasi komunikasi LocalTapiola. Batas yang ditembus database aplikasi itu. Mekanismenya parameter ctx pada path oma masuk query. Bukti dampaknya injeksi terverifikasi program. Diterima karena parameter konteks yang tidak jelas fungsinya ternyata sink.

Pola parameter konteks aplikasi lama.

### 31. LocalTapiola, SQL injection parameter email

Platform HackerOne. Disclosed 28 Jan 2017. Payout 1.350 dolar AS.
URL asli https://hackerone.com/reports/191601

Posisi penyerang pihak luar ke aplikasi investasi LocalTapiola. Batas yang ditembus database aplikasi dan alamat email di dalamnya. Mekanismenya parameter email masuk query, dengan catatan potensi CSRF token yang hilang di judulnya. Bukti dampaknya injeksi parameter email terverifikasi. Diterima karena field email adalah sink yang sering dianggap aman oleh validasi format.

Pola parameter email.

### 32. Eternal Zomato reviews, time based SQL injection di cookie

Platform HackerOne. Disclosed 2 Feb 2018. Payout 1.000 dolar AS.
URL asli https://hackerone.com/reports/300176

Posisi penyerang anonim yang mengatur cookie request ke halaman login reviews. Batas yang ditembus database Zomato. Mekanismenya dua cookie bernama tidak biasa ternyata rentan, payload sleep dan kondisi versi database membuktikan injeksi. Bukti dampaknya delay bersyarat mengikuti digit versi database. Diterima karena cookie adalah input yang jarang diuji dan oraclenya bersih.

Pola cookie time based.

### 33. Eternal Zomato, union SQL injection melewati WAF

Platform HackerOne. Disclosed 19 Sep 2017. Payout 1.000 dolar AS.
URL asli https://hackerone.com/reports/258582

Posisi penyerang pihak luar ke Zomato. Batas yang ditembus database dan WAF di depannya. Mekanismenya union injection dibentuk ulang sampai melewati filter WAF. Bukti dampaknya hasil union terbaca. Diterima karena bypass WAFnya terbukti sampai data, bukan sekadar payload lolos.

Pola union dan bypass WAF.

### 34. Razer easytopup, blind SQL injection parameter serial_no

Platform HackerOne. Tanggal disclosed tidak terbaca di daftar yang dibuka. Payout 1.000 dolar AS.
URL asli https://hackerone.com/reports/790914

Posisi penyerang pengguna layanan top up. Batas yang ditembus database transaksi top up. Mekanismenya parameter serial_no diinjeksi secara blind. Bukti dampaknya oracle blind terverifikasi. Diterima karena nomor seri adalah identifier yang masuk query.

Pola nomor seri blind.

### 35. Eternal Zomato, SQL injection parameter order_id

Platform HackerOne. Disclosed 30 Mei 2018. Payout 1.000 dolar AS.
URL asli https://hackerone.com/reports/358669

Posisi penyerang pengguna Zomato. Batas yang ditembus database pesanan. Mekanismenya parameter order_id masuk query. Bukti dampaknya injeksi identifier pesanan dinilai critical. Diterima karena order_id adalah sink identifier klasik.

Pola order_id.

### 36. Vanilla, SQL injection

Platform HackerOne. Disclosed 25 Okt 2018. Payout 600 dolar AS.
URL asli https://hackerone.com/reports/358570

Posisi penyerang pengguna forum Vanilla. Batas yang ditembus database forum. Mekanismenya input aplikasi forum masuk query tanpa parameterisasi. Bukti dampaknya injeksi terverifikasi program dengan nominal kecil. Diterima karena buktinya nyata walau dataset dan dampaknya terbatas, dan nominal kecil ini menandai batas bawah kelas.

Pola aplikasi forum dan nominal batas bawah.

## Tidak dihitung dan tersaring

Super Blind SQL Injection 20.000 dolar AS di daftar teknik wiki tidak dihitung karena nama programnya tidak terbaca dari sumber yang dibuka. Writeup YouTube video 4.324 dolar AS tidak dihitung karena programnya privat dan namanya disamarkan tanpa platform yang cukup jelas buat kartu program. Analisis MOVEit Transfer CVE-2021-38159 bernilai 5.000 dolar AS di daftar wiki tidak dihitung karena halaman yang dibuka adalah analisis patch dan payout ke penulis analisisnya tidak terbaca. Report Eternal Solr injection 2.000 dolar AS tidak dihitung karena mekanismenya Solr, bukan SQL. Report Starbucks, GSA, dan QIWI yang payoutnya 0 atau tidak terbaca tidak dihitung. Bugcrowd blind SQL injection program privat 1.800 dolar AS yang terbaca dari postingan sekunder tidak dihitung karena nama program dan writeup aslinya tidak terbaca. YesWeHack, Google VRP, dan Microsoft MSRC tidak menghasilkan report individual nominal jelas dari sumber yang dibuka, yang terbaca hanya kebijakan, dojo, dan tabel reward umum. Intigriti challenge SQL injection tidak dihitung karena itu challenge tanpa bounty program. Automattic WooCommerce dan IntenseDebate SQL injection tidak dihitung karena nominalnya tidak terbaca dari halaman yang dibuka, walau statusnya resolved dan ada bounty yang disebut tanpa angka.
