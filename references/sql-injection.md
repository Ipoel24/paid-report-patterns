# SQL injection

Kartu di file ini lolos syarat kuat. Tiap kartu dicek ke minimal 5 report asli dari minimal 3 program berbeda, minimal 1 berbayar dengan nominal jelas, dan minimal 3 report independen, sesuai aturan kartu di SKILL.md. Fondasi kelas ini 36 report berbayar nominal jelas dari 15 program bernama plus 1 program Bugcrowd yang namanya disamarkan, dengan 12 pembanding negatif. Rincian lengkapnya ada di references/riset-sql-injection-berbayar-2026-12-15.md dan references/riset-sql-injection-negatif-2026-12-15.md.

Sumber kelas: https://bugbounty.wiki/class/sqli dan daftar teknik blindnya https://bugbounty.wiki/technique/blind-sqli

Syarat kuat pembuka. SQL injection yang dibayar hampir selalu menunjukkan query benar benar dikendalikan penyerang, yaitu oracle boolean atau time yang kontras dan bisa diulang, hasil union atau output langsung yang terbaca, nama database dan user database yang terambil, sesi atau data pihak lain yang terinferensi, atau rantai lanjutannya yang terbukti. Error database, keluaran scanner, payload yang melewati WAF, dan sintaks query publik adalah sinyal awal, bukan dampak. Bila hasil akhirnya auth bypass atau RCE tetapi mekanisme utamanya injeksi SQL, reportnya tetap di file ini dan silangnya disebut.

## Kartu 1. Blind boolean dan time oracle menginferensi data tanpa output langsung

Bukti: 7 report, 7 program. Mail.ru, Eternal, inDrive, InnoGames, Razer, PayPal, dan program Bugcrowd yang disamarkan. Nominal jelas yang terbaca 1.000 dolar AS sampai 15.000 dolar AS.

Report yang dibaca:

1. Mail.ru city-mobil, 15.000 dolar AS. Time based SQL injection terverifikasi program. https://hackerone.com/reports/868436
2. Eternal Zomato item_id, 4.500 dolar AS. Delay bersyarat mengikuti versi database. https://hackerone.com/reports/403616
3. inDrive id.indrive.com, 4.134 dolar AS. Kondisi benar mengembalikan entri, kondisi salah kosong, versi database terbaca. https://hackerone.com/reports/2051931
4. Bugcrowd program privat disamarkan, 3.500 dolar AS. GraphQL blind time based dibuktikan manual sesudah alat otomatis gagal. https://bugbounty.wiki/r/writeups-i-earned-3500-and-40-points-for-a-graphql-blind-sql-injection-vulnerab
5. PayPal Notifications, 3.000 dolar AS. Blind injection mencapai database notifikasi. https://www.cysecurity.news/2013/02/blind-sql-injection-in-paypal.html
6. InnoGames, 2.000 dolar AS. Blind SQL injection terverifikasi. https://hackerone.com/reports/758654
7. Razer easytopup serial_no, 1.000 dolar AS. Blind injection parameter nomor seri. https://hackerone.com/reports/790914

Root cause: input request digabung ke query tanpa parameterisasi, dan respons aplikasi tidak menampilkan hasil query, sehingga penyerang memakai perbedaan respons atau waktu sebagai oracle.

Posisi penyerang: anonim pada endpoint publik dan promosi, pengguna biasa pada fitur game dan top up, peserta undangan pada program privat.

Batas keamanan yang ditembus: dari input yang seharusnya nilai data menjadi logika query yang membaca database di balik aplikasi.

Bentuk bukti yang dibayar: pasangan kondisi benar dan salah yang kontras, delay yang mengikuti nilai yang ditebak seperti digit versi database, dan penanda yang terambil seperti nama database. Peneliti Eternal berhenti sesudah konfirmasi versi dan tetap dibayar critical.

Batas versi yang cuma dihargai rendah atau informasional: klaim blind yang tidak ditemukan jejaknya seperti CS Money, klaim scanner tanpa query pendukung seperti kebijakan Netflix, dan false positive tanpa ekstraksi nama database seperti kebijakan KuCoin, OKG, dan Anker.

Daftar cek varian:

1. Uji identifier numerik dengan kondisi benar dan salah yang hanya beda satu nilai.
2. Uji delay bersyarat dengan nilai penanda yang diketahui, misalnya digit versi database.
3. Ulangi oracle beberapa kali dan catat baseline tanpa payload.
4. Uji parameter path, GET, POST, dan variabel GraphQL dengan oracle yang sama.
5. Ambil nama database dan user database sebagai penanda minimum, berhenti sebelum data pengguna asli.
6. Bila alat otomatis gagal, buktikan manual dan tulis kenapa alatnya gagal.

## Kartu 2. Filter, order, array, dan nama kolom tidak bisa diikat sebagai parameter lalu dikonkatenasi

Bukti: 6 report, 6 program. Valve, Intel, Grab, GitLab, Mail.ru, dan Eternal. Nominal jelas yang terbaca 1.000 dolar AS sampai 25.000 dolar AS.

Report yang dibaca:

1. Valve report_xml.php, 25.000 dolar AS. Parameter countryFilter array membaca database partner. https://hackerone.com/reports/383127
2. Intel DCM, 10.000 dolar AS. Field dataName digabung ke daftar IN pada prepared statement. https://www.rcesecurity.com/2022/12/from-zero-to-hero-part-2-intel-dcm-sql-injection-to-rce-cve-2022-21225/
3. Grab Formidable Pro, 4.500 dolar AS. Atribut order shortcode masuk ORDER BY tanpa sanitasi. https://hackerone.com/reports/273946
4. Mail.ru id_locality, 3.500 dolar AS. Parameter filter lokasi blind SQL. https://hackerone.com/reports/1134687
5. GitLab MilestoneFinder, 2.000 dolar AS. Parameter order reorder ORM menginferensi karakter data lewat urutan hasil. https://hackerone.com/reports/298176
6. Eternal Zomato order_id, 1.000 dolar AS. Identifier pesanan masuk query. https://hackerone.com/reports/358669

Root cause: nilai yang menentukan struktur query, seperti nama kolom, arah order, daftar IN, dan kunci array, tidak bisa diikat sebagai parameter sebagai parameter nilai biasa, lalu developer mengonkatenasinya tanpa allowlist.

Posisi penyerang: pengguna report dan milestone, guest konsol, anonim ke plugin publik, dan pengguna fitur filter.

Batas keamanan yang ditembus: dari pilihan tampilan dan filter yang sah menjadi ekspresi SQL yang dievaluasi database.

Bentuk bukti yang dibayar: urutan hasil berubah mengikuti kondisi, hasil filter berubah mengikuti ekspresi, atau data database terbaca lewat parameter struktur. GitLab membuktikan inferensi karakter demi karakter hanya dari urutan milestone.

Batas versi yang cuma dihargai rendah atau informasional: sort dan filter yang hanya mengurutkan data publik yang memang boleh dilihat, dan bahasa query publik seperti SoQL Socrata tanpa data privat, tenant lain, atau aksi tulis.

Daftar cek varian:

1. Petakan parameter sort, order, group, filter, dan nama field pada list dan report.
2. Uji parameter array dan kunci array, bukan cuma nilainya.
3. Uji field nama properti yang masuk daftar IN atau daftar kolom.
4. Bandingkan urutan hasil untuk kondisi benar dan salah.
5. Periksa ORM reorder dan raw order yang menerima string dari pengguna.
6. Catat allowlist yang ada dan nilai di luar allowlist yang tetap diterima.

## Kartu 3. Header, cookie, login, dan field email masuk query pra autentikasi

Bukti: 6 report, 6 program. Meta, Mail.ru, Pornhub, LocalTapiola, Eternal, dan Uber. Nominal jelas yang terbaca 1.000 dolar AS sampai 15.000 dolar AS.

Report yang dibaca:

1. Meta Oculus, 15.000 dolar AS untuk temuan pertama. Header X-Forwarded-For blind SQL mengambil sesi admin. https://bugbounty.wiki/r/meta-facebook-popping-a-shell-on-the-oculus-developer-portal
2. Mail.ru LIKE wildcard, 8.000 dolar AS. Wildcard pencarian tanpa escaping memperluas pola query. https://hackerone.com/reports/852306
3. Pornhub YouPorn login, 2.500 dolar AS. Parameter login username time based. https://hackerone.com/reports/203935
4. Uber desafio5estrelas, 2.500 dolar AS. SQL injection microsite vendor. https://hackerone.com/reports/476150
5. LocalTapiola email, 1.350 dolar AS. Parameter email masuk query. https://hackerone.com/reports/191601
6. Eternal Zomato reviews cookie, 1.000 dolar AS. Cookie login time based mengikuti versi database. https://hackerone.com/reports/300176

Root cause: nilai yang dianggap metadata atau identitas, seperti header proxy, cookie, username, dan email, disimpan atau dicocokkan lewat query tanpa parameterisasi, dan validasi format dianggap cukup.

Posisi penyerang: anonim yang mengatur header dan cookie sendiri, anonim ke form login, dan pihak luar ke microsite vendor.

Batas keamanan yang ditembus: dari request pra autentikasi ke database, sesi admin, dan query yang menentukan identitas. Silangnya auth bypass pada login dan sesi, inti tembusnya injeksi SQL.

Bentuk bukti yang dibayar: token sesi admin terambil, delay login mengikuti kondisi, dan oracle cookie mengikuti versi database. Hasilnya konkret, bukan sekadar error di form login.

Batas versi yang cuma dihargai rendah atau informasional: error login tanpa oracle, wildcard pencarian yang hanya memperluas data publik, dan header yang hanya tercermin di log tanpa masuk query.

Daftar cek varian:

1. Uji header X-Forwarded-For, X-Real-IP, Client-IP, Forwarded, Referer, dan User-Agent.
2. Uji cookie bernama tidak biasa di halaman login dan tracking.
3. Uji username dan email dengan oracle time, bukan cuma tanda kutip.
4. Uji wildcard persen dan garis bawah pada pencarian LIKE.
5. Cari tabel sesi sesudah injeksi terbukti, sebelum menyerang hash password.
6. Periksa microsite vendor dan halaman kampanye yang terhubung ke data program.

## Kartu 4. Plugin, perangkat lunak pihak ketiga, dan microsite vendor membawa sink ke aset program

Bukti: 6 report, 4 program. Grab, Uber, Razer, dan Vanilla. Nominal jelas yang terbaca 600 dolar AS sampai 4.500 dolar AS.

Report yang dibaca:

1. Grab Formidable Pro, 4.500 dolar AS. Plugin WordPress membaca dataset mitra pengemudi. https://hackerone.com/reports/273946
2. Razer fortumo, 4.000 dolar AS. API mitra pembayaran diinjeksi melewati validasi tanda tangan. https://hackerone.com/reports/894325
3. Uber Huge IT Video Gallery, 3.000 dolar AS. Plugin WordPress di marketplace Uber. https://hackerone.com/reports/125932
4. Uber Anomali Threatstream, 2.500 dolar AS. Perangkat lunak pihak ketiga mengekspos data karyawan secara terbatas. https://hackerone.com/reports/206872
5. Uber desafio5estrelas, 2.500 dolar AS. Microsite vendor SQL injection. https://hackerone.com/reports/476150
6. Vanilla forum, 600 dolar AS. SQL injection aplikasi forum. https://hackerone.com/reports/358570

Root cause: komponen pihak ketiga membangun query dengan konkatenasi, dan program memasangnya di aset yang terhubung ke dataset program.

Posisi penyerang: anonim ke situs publik, pihak luar ke API mitra, dan pengguna forum.

Batas keamanan yang ditembus: dari komponen yang dianggap bukan kode program menjadi database dan dataset program di baliknya.

Bentuk bukti yang dibayar: dataset program yang jelas di balik komponen, seperti PII mitra Grab dan data karyawan Uber, dengan batas dataset yang disebut program untuk menentukan nominal.

Batas versi yang cuma dihargai rendah atau informasional: library atau plugin rentan sendirian tanpa aset program dan dataset program, seperti kebijakan Omise soal perangkat lunak di luar kendali, dan report saudara pada komponen yang sama yang dianggap duplikat satu fix seperti Grab.

Daftar cek varian:

1. Inventaris plugin, tema, dan perangkat lunak pihak ketiga di aset program.
2. Periksa atribut shortcode dan parameter plugin yang masuk ORDER BY dan filter.
3. Petakan dataset program di balik komponen sebelum mengklaim dampak.
4. Kelompokkan sink berdasarkan root cause dan fix yang sama.
5. Uji API mitra dan microsite vendor yang masih memakai merek program.
6. Jangan mengklaim RCE dari plugin bila hash atau prasyaratnya tidak terkonfirmasi.

## Kartu 5. Output langsung dan union membuktikan data terbaca, WAF bukan batasnya

Bukti: 6 report, 5 program. Mail.ru, Valve, Grab, Uber, dan Eternal. Nominal jelas yang terbaca 1.000 dolar AS sampai 25.000 dolar AS.

Report yang dibaca:

1. Valve report_xml.php, 25.000 dolar AS. Filter report membaca database partner. https://hackerone.com/reports/383127
2. Mail.ru news output langsung, 7.500 dolar AS. SQL injection anonim dengan output langsung. https://hackerone.com/reports/818972
3. Grab Formidable Pro, 4.500 dolar AS. Dataset mitra terjangkau lewat plugin. https://hackerone.com/reports/273946
4. Uber sctrack, 4.000 dolar AS. SQL injection host tracking email. https://hackerone.com/reports/150156
5. Uber partner, 1.500 dolar AS. Data sensitif partner terekspos. https://hackerone.com/reports/361623
6. Eternal Zomato union WAF, 1.000 dolar AS. Union injection melewati WAF sampai hasil terbaca. https://hackerone.com/reports/258582

Root cause: hasil query ditampilkan ke respons dan input dikonkatenasi, sehingga union atau kondisi yang dibentuk penyerang mengembalikan baris di luar maksud fitur.

Posisi penyerang: anonim dan pengguna biasa pada report, berita, tracking, dan situs partner.

Batas keamanan yang ditembus: dari hasil fitur yang sah menjadi baris database pihak lain yang terbaca langsung.

Bentuk bukti yang dibayar: baris atau penanda database yang kembali di respons, dataset pihak lain yang disebut program, dan bypass WAF yang berujung hasil terbaca.

Batas versi yang cuma dihargai rendah atau informasional: payload yang melewati WAF tanpa sink nyata seperti AWS VDP Informative, dan error database yang hanya membocorkan versi tanpa query terkontrol.

Daftar cek varian:

1. Cari fitur report, ekspor, dan XML yang menampilkan hasil query.
2. Uji union dengan jumlah kolom yang bertahap dan penanda buatan sendiri.
3. Bentuk ulang payload untuk WAF hanya sesudah sinknya terbukti.
4. Catat dataset pihak lain yang terjangkau tanpa mengambil data pengguna asli.
5. Bandingkan hasil fitur sah dan hasil injeksi dalam format yang sama.
6. Periksa host tracking dan partner yang menampilkan data agregat.

## Kartu 6. Pengguna privilegenya rendah atau undangan mencapai database lalu rantai dampak

Bukti: 6 report, 6 program. Intel, Meta, Bugcrowd yang disamarkan, GitLab, Razer, dan LocalTapiola. Nominal jelas yang terbaca 1.350 dolar AS sampai 15.000 dolar AS.

Report yang dibaca:

1. Meta Oculus, 15.000 dolar AS untuk temuan pertama. Sesi admin terambil lalu panel admin mencapai eksekusi. https://bugbounty.wiki/r/meta-facebook-popping-a-shell-on-the-oculus-developer-portal
2. Intel DCM guest, 10.000 dolar AS. Guest SQL injection berujung RCE di host. https://www.rcesecurity.com/2022/12/from-zero-to-hero-part-2-intel-dcm-sql-injection-to-rce-cve-2022-21225/
3. Bugcrowd program privat disamarkan, 3.500 dolar AS. Peserta undangan membuktikan GraphQL blind SQL manual. https://bugbounty.wiki/r/writeups-i-earned-3500-and-40-points-for-a-graphql-blind-sql-injection-vulnerab
4. GitLab anggota grup, 2.000 dolar AS. Order milestone menginferensi data database. https://hackerone.com/reports/298176
5. Razer Pay riwayat undangan, 2.000 dolar AS. Endpoint riwayat API pembayaran diinjeksi. https://hackerone.com/reports/811111
6. LocalTapiola ctx, 1.350 dolar AS. Parameter konteks aplikasi lama masuk query. https://hackerone.com/reports/181803

Root cause: akun privilegenya rendah tetap bisa mencapai sink query yang berjalan dengan hak database aplikasi, dan database itu menyimpan sesi, token, atau jalan ke host.

Posisi penyerang: guest konsol, anggota grup biasa, peserta undangan, dan pengguna API pembayaran.

Batas keamanan yang ditembus: dari hak pengguna rendah menjadi pembacaan database aplikasi dan, pada dua report, sesi admin atau eksekusi host. Silangnya auth bypass dan RCE, inti tembusnya injeksi SQL.

Bentuk bukti yang dibayar: privilegenya disebut eksplisit dan paling rendah, prasyaratnya ditulis, dan rantai lanjutannya ditunjukkan sampai sesi atau host, bukan diasumsikan.

Batas versi yang cuma dihargai rendah atau informasional: injeksi yang butuh admin penuh yang sudah bisa menjalankan kode, dan klaim rantai RCE yang prasyaratnya tidak terkonfirmasi seperti klaim RCE Grab yang ditolak program buat menaikkan bounty.

Daftar cek varian:

1. Uji sink yang sama dari role terendah yang bisa dibuat sendiri.
2. Tulis prasyarat konfigurasi dan data yang harus sudah ada.
3. Cari tabel sesi dan token sebelum hash password.
4. Periksa hak user database dan jalan file atau perintah yang benar benar ada.
5. Buktikan satu langkah rantai pada satu waktu dengan kontrolnya.
6. Pisahkan bounty injeksinya dari bounty rantai lanjutannya bila program memisahkannya.

## Pola cadangan

Pola query analitik ClickHouse dan bahasa query khusus, lemah sebagai kartu sendiri. Bukti Mail.ru delivery-club ClickHouse 5.000 dolar AS dan batas negatif Socrata SoQL. Butuh report analitik tambahan dari program lain sebelum jadi kartu kuat, tetapi ekspresi filter analitik wajib dicek.

Pola second order SQL injection, lemah. Bukti di daftar inti tidak cukup terpisah dari kartu header, cookie, dan login, jadi belum kartu kuat. Nilai yang disimpan lalu dipakai query lain tetap wajib dicek pada profil, nama tampilan, dan log.

Pola SQL injection admin konfigurasi, lemah dan sering negatif. Tidak ada report inti yang butuh admin penuh, dan batas Varonis serta Omise menunjukkan jalur praktis dan kendali aset menentukan. Hanya hidup bila admin tenant terbukti bukan admin host dan database aplikasi bisa dibaca.

Pola error based sendirian, lemah. Error membantu menemukan sink, tetapi report berbayar di file ini selalu naik ke oracle, output, atau ekstraksi penanda. Error tanpa query terkontrol berhenti di informasional.

## Batas negatif yang mengikat semua kartu

Dua belas pembanding negatif diringkas di file riset negatif. Batas berulangnya klaim scanner bukan bukti, false positive tanpa ekstraksi nama database ditolak tiga program, oracle blind harus bisa diulang, bypass WAF tanpa sink nyata berakhir informative, bahasa query publik butuh data privat atau tenant lain atau tulis, report saudara satu fix dianggap duplikat, plugin pihak ketiga butuh aset dan dataset program, dan klaim rantai yang tidak terkonfirmasi tidak menaikkan bounty. Kartu kuat di file ini semuanya melewati batas itu dengan oracle terkontrol, output terbaca, penanda database, atau rantai yang ditunjukkan.

## Ringkasan hitungan kelas

36 report berbayar nominal jelas, 15 program bernama plus 1 program Bugcrowd yang disamarkan, HackerOne 32, Intigriti 1, Bugcrowd 1, Meta direct 1, PayPal direct 1. Pembanding negatif 12 kasus, 3 kasus report atau keputusan report dan 9 kasus kebijakan program. Kartu kuat 6, tiap kartu minimal 5 report, minimal 3 program, minimal 3 report independen, dan minimal 1 berbayar nominal jelas. Pola cadangan 4, semuanya ditandai lemah.
