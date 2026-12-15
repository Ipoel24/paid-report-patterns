# Riset info disclosure berbayar, 15 Desember 2026

Hasil riset tambahan untuk skill Paid Report Patterns. Semua report di bagian utama belum ada di `info-disclosure.md` dan `cadangan-info-disclosure.md` pada folder yang sama.

## Ringkasan hitungan

- Report utama: 18 report berbayar terverifikasi.
- Program bernama: 11 program, yaitu Google, Bugcrowd, Elements Spreadsheet for Confluence Cloud, Microsoft, ZTE, HackerOne, Shopify, Uber, GitLab, 8x8, dan Grab. Satu report lagi programnya dirahasiakan peneliti.
- Sumber di luar HackerOne dan bugbounty.wiki: 7 dari 18 report. Enam platform atau vendornya jelas, yaitu Google VRP dua report, Bugcrowd dua report, Microsoft Bug Bounty satu report, dan YesWeHack satu report. Satu report lagi berasal dari writeup peneliti dengan platform yang dirahasiakan, jadi tidak diklaim sebagai platform tertentu.
- Intigriti sudah dicari, tetapi kandidat yang ditemukan tidak menyatakan pembayaran, jadi tidak dihitung. Rinciannya ada di bagian kandidat yang tidak dihitung.
- Nominal ditulis persis bila terbaca di sumber. Bila sumber hanya menyebut bonus, retest, tambahan koreksi, atau reward tanpa angka, kartu report menyatakannya apa adanya dan tidak mengarang total.
- Beberapa kasus bukan info disclosure murni. Ada secret exposure yang berujung account takeover dan auth bypass yang membuka data internal. Batas kelasnya dicatat di tiap kartu supaya pola bayarnya tidak dibaca terlalu longgar.

## Pola A, secret hidup bocor

### 1. Shopify, token GitHub di aplikasi desktop publik

- Program: Shopify. Platform: HackerOne.
- Judul: Github access token exposure.
- URL: https://hackerone.com/reports/1087489
- Tanggal: dilaporkan 26 Januari 2021, didisclose 26 Juli 2021.
- Payout: 50.000 dolar AS, severity Critical 10,0.
- Posisi penyerang: solo tanpa akun, cukup mengunduh aplikasi desktop publik dan memeriksa isi paketnya.
- Data yang bocor: token akses GitHub pengembang yang tertinggal di file environment dalam aplikasi Electron.
- Bukti dampak: menurut artikel The Register yang meliput kasus ini, tokennya memberi akses baca tulis ke repositori Shopify, bukan hanya repositori aplikasi. Shopify mencabut token dalam 24 jam dan memeriksa log akses. Halaman HackerOne yang terbaca hanya menampilkan metadata report, jadi detail cakupan token berasal dari sumber sekunder tersebut.
- Kenapa diterima: secret hidup berprivilege tinggi terdistribusi ke publik lewat artefak klien. Nilai bayarnya datang dari cakupan akses token, bukan dari sekadar adanya string mirip token.

### 2. Uber, token reset password muncul di response

- Program: Uber. Platform: HackerOne.
- Judul: password reset token leaking allowed for ATO of an Uber account.
- URL: https://hackerone.com/reports/173551
- Tanggal: submit 2 Oktober 2016, bounty diberikan 17 Oktober 2016.
- Payout: 10.000 dolar AS.
- Posisi penyerang: solo, cukup mengetahui email akun Uber yang valid.
- Data yang bocor: token reset password akun korban, dikembalikan langsung dalam response HTTP permintaan reset.
- Bukti dampak: penyerang memulai reset untuk akun korban dan segera menerima tokennya sendiri, sehingga bisa mengambil alih akun tanpa akses ke email korban.
- Kenapa diterima: secret pemulihan akun yang seharusnya hanya sampai ke pemilik akun justru dikembalikan ke pemohon. Ini info disclosure secret hidup yang berujung account takeover, bukan kebocoran data pasif.

### 3. 8x8, Google Maps API key klien tanpa pembatasan

- Program: 8x8. Platform: HackerOne.
- Judul: █.8x8.vc/index.js: Exposed Google Maps API Key Allowing Potential Abuse of Paid Services.
- URL: https://hackerone.com/reports/3250315
- Tanggal: submit 13 Juli 2025, bounty diberikan 15 Juli 2025.
- Payout: 500 dolar AS.
- Posisi penyerang: solo tanpa akun, membaca JavaScript yang dikirim ke klien.
- Data yang bocor: Google Maps API key yang memang disertakan di sisi klien tetapi tidak dibatasi dengan benar.
- Bukti dampak: program mengakui key berpotensi dipakai tanpa otorisasi untuk sebagian layanan Google Maps sehingga menghabiskan kuota atau menimbulkan biaya. Tidak ada bukti eksploitasi nyata yang ditemukan.
- Kenapa diterima: 8x8 memvalidasi, membayar, lalu menerapkan pembatasan API key. Batas polanya penting, API key klien yang memang publik tidak otomatis jadi temuan. Yang dibayar adalah pembatasan yang kurang sehingga layanan berbayar bisa disalahgunakan.

### 4. ZTE ZXHN H168N, passphrase WiFi plaintext tanpa login

- Program: ZTE. Platform: YesWeHack.
- Judul: Unauthenticated Information Leak to Full Admin Compromise on ZTE ZXHN H168N (CVE-2021-21735).
- URL: https://minanagehsalalma.github.io/cve-2021-21735-zte-zxhn-h168n-admin-compromise/
- Tanggal: disclosure awal ke ZTE PSIRT 12 Februari 2021, diajukan ulang lewat YesWeHack 28 September 2021, sesudah itu ZTE mengonfirmasi payout selesai.
- Payout: terbukti dibayar, nominal tidak terbaca karena writeup menulisnya sebagai XX bounty.
- Posisi penyerang: tanpa autentikasi pada handler wizard router, dalam konteks jaringan yang bisa menjangkau perangkat.
- Data yang bocor: informasi PPPoE, SSID, dan passphrase WiFi dalam bentuk plaintext.
- Bukti dampak: handler setup yang masuk whitelist mengembalikan data konfigurasi sensitif. Pada sebagian deployment ISP, identifier PPPoE juga berfungsi sebagai password admin tersembunyi, jadi kebocorannya bisa naik menjadi pengambilalihan admin perangkat.
- Kenapa diterima: ZTE mengonfirmasi kerentanan, menerbitkan bulletin dan versi perbaikan, memberi CVE, dan menyelesaikan pembayaran lewat YesWeHack. ZTE menilai severity 3,5 Low dengan vektor adjacent, sedangkan NVD memberi 6,5 Medium. Perbedaan itu menunjukkan posisi penyerang di jaringan ikut menentukan nilai.

### 5. Grab, pesan privat dan auth token terindeks mesin pencari

- Program: Grab. Platform: HackerOne.
- Judul: Private Grab Messages on Android App can be accessed and cached by Search Engines.
- URL: https://hackerone.com/reports/221558
- Tanggal: submit 17 April 2017, bounty diberikan 24 April 2017, ditutup resolved 25 Mei 2017.
- Payout: bounty terbukti diberikan, nominal tidak terbaca di halaman report.
- Posisi penyerang: solo tanpa akun korban, cukup memakai mesin pencari.
- Data yang bocor: pesan privat pengguna termasuk PIN OTP dan informasi undangan grup, plus auth token yang ikut terbawa di URL halaman notifikasi.
- Bukti dampak: host halaman notifikasi membiarkan dirinya diindeks, dan token autentikasi dikirim sebagai parameter GET, sehingga URL berisi token bisa masuk cache mesin pencari. Grab sendiri mencatat hasil dork yang ditemukan hanya satu akun peneliti lain dan eksploitasi ke pengguna lain sangat tidak mungkin, jadi dampak nyatanya terbatas.
- Kenapa diterima: peneliti sendiri menyebutnya kelas best practice, tetapi Grab tetap membayar, mematikan pengindeksan, dan mengubah cara token dikirim. Kasus ini bukti batas bawah, token hidup di URL yang bisa terindeks tetap dibayar walau bukti eksploitasi ke korban lain lemah.

## Pola B, file dan endpoint publik berisi data internal

### 6. Program dirahasiakan, file log produksi berisi sesi staf dan data pribadi

- Program: dirahasiakan peneliti. Platform: dirahasiakan peneliti, tidak diklaim sebagai platform tertentu.
- Judul: An Exposed Log File, Live Admin Sessions and 50,000 Records.
- URL: https://cryptocat.me/blog/bug_bounty/2026/log_exposure_session_replay/
- Tanggal: ditemukan dan dilaporkan 26 Mei 2026, bounty diberikan dan report ditutup 28 Agustus 2026.
- Payout: 400 dolar AS.
- Posisi penyerang: solo tanpa login, mengunduh file log produksi yang terbuka publik.
- Data yang bocor: 149 token sesi staf, lebih dari 3.500 record ID, dan komentar reviewer di dalam log. Satu record yang diambil secara terbatas berisi nama lengkap, tanggal lahir, nomor paspor, nomor referensi pemerintah lain, email, nomor telepon, IP pengirim, dan metadata dokumen. Endpoint pencarian melaporkan lebih dari 50.000 record.
- Bukti dampak: token staf dari log masih diterima API data walaupun endpoint validasi sesi menolaknya, jadi sesi bocor itu benar benar hidup dan bisa dipakai membaca record.
- Kenapa diterima: report diterima, perbaikan dikonfirmasi saat retest, dan bounty dibayar. Nominalnya jauh di bawah tarif paparan data pribadi 1.500 dolar AS yang diiklankan program menurut peneliti, jadi kasus ini juga pengingat bahwa tarif iklan tidak menjamin nominal akhir.

### 7. Bugcrowd, dokumen report privat pelanggan terindeks publik

- Program: Bugcrowd, program Bugcrowd sendiri. Platform: Bugcrowd.
- Judul: How a Simple Google Dork Earned Me My First Bounty from Bugcrowd's Own Bug Bounty Program.
- URL: https://artanvir76.medium.com/how-a-simple-google-dork-earned-me-my-first-bounty-from-bugcrowds-own-bug-bounty-program-685c088495a6
- Tanggal: writeup diterbitkan 14 Juni 2026, tanggal submit persis tidak terbaca.
- Payout: 500 dolar AS.
- Posisi penyerang: solo tanpa akun, menemukan dokumen publik lewat pencarian web.
- Data yang bocor: report bug bounty privat pelanggan enterprise tanpa redaksi, langkah reproduksi, pesan internal triager, komunikasi tim keamanan pelanggan, dan penyebutan 8 submission lain yang terkait secret yang sama.
- Bukti dampak: peneliti menyatakan bisa mereproduksi kerentanan hanya dari dokumen tersebut dan secretnya masih hidup.
- Kenapa diterima: Bugcrowd menyatakan paparan disebabkan pelanggan, bukan Bugcrowd, tetapi menerima dan membayar sebagai apresiasi karena pemberitahuan itu memungkinkan takedown dan pengamanan data. Batas polanya jelas, ini dokumen privat yang terindeks publik, bukan endpoint aplikasi yang bocor, dan penerimaannya bersifat apresiasi.

### 8. Shopify, tiket Zendesk terbaca tanpa login lewat aplikasi internal

- Program: Shopify. Platform: HackerOne.
- Judul: Unauthenticated access to Zendesk tickets through athena-flex-production.shopifycloud.com Okta bypass.
- URL: https://hackerone.com/reports/397130
- Tanggal: submit 20 Agustus 2018.
- Payout: total 5.000 dolar AS.
- Posisi penyerang: solo tanpa akun.
- Data yang bocor: metadata dan isi tiket Zendesk, termasuk subjek, deskripsi, dan nama requester. Query lanjutan berpotensi membuka informasi toko dan pengguna, tetapi bagian itu belum sempat dibuktikan peneliti sebelum situs dimatikan.
- Bukti dampak: aplikasi internal mengembalikan JavaScript sebelum redirect Okta. Dari JavaScript itu peneliti menemukan endpoint GraphQL yang menjawab tanpa autentikasi dan mengembalikan data tiket.
- Kenapa diterima: Shopify memberi bounty tertinggi kategori non core authentication bypass walaupun aplikasi disebut di luar scope, karena severity info disclosurenya dianggap cukup besar. Kelasnya campuran auth bypass dan info disclosure.

### 9. Shopify, GraphQL internal membocorkan data operasional kantor

- Program: Shopify. Platform: HackerOne.
- Judul: H1514 [beerify.shopifycloud.com] GraphQL discloses internal beer consumption.
- URL: https://hackerone.com/reports/419883
- Tanggal: submit 5 Oktober 2018.
- Payout: total 802,20 dolar AS untuk dua peneliti, yaitu 401,10 dolar AS per orang sesudah bonus GraphQL tiga kali.
- Posisi penyerang: solo tanpa akun yang menemukan endpoint GraphQL pada subdomain Shopifycloud.
- Data yang bocor: alamat lokasi kantor, kode lantai, nama kontak, jenis bir, dan persentase sisa pada tap.
- Bukti dampak: introspection dan query GraphQL tanpa autentikasi mengembalikan data aplikasi internal yang nyata.
- Kenapa diterima: Shopify menriage, memberi bonus GraphQL, dan menambal endpoint. Sensitivitas datanya rendah, jadi kasus ini hanya menunjukkan endpoint internal tanpa autentikasi bisa dibayar kecil bila datanya nyata, bukan patokan bahwa data internal sepele selalu layak dibayar besar.

### 10. Microsoft Titan, API internal menerima token tanpa tanda tangan

- Program: Microsoft. Platform: Microsoft Bug Bounty lewat MSRC.
- Judul: How I Could've Accessed 17 Trillion Microsoft Records.
- URL: https://blog.faav.net/how-i-couldve-accessed-17-trillion-microsoft-records
- Tanggal: dilaporkan ke MSRC 5 September 2026, endpoint dikunci 9 September 2026, bounty diberikan 17 September 2026, writeup terbit 25 September 2026.
- Payout: 5.000 dolar AS.
- Posisi penyerang: solo tanpa kredensial sah, menjangkau API internal Titan yang terekspos internet padahal antarmuka webnya menuntut VPN karyawan.
- Data yang bocor: akses query SQL sebagai admin lokal Titan. Metadata menunjukkan sekitar 25.000 record akun dan email, 17.990 record email karyawan, 15.001 record organisasi karyawan, serta estimasi 17,3 triliun baris tersimpan yang secara teknis bisa dijangkau.
- Bukti dampak: token JWT tanpa tanda tangan dengan klaim pengguna admin diterima sebagai admin lokal, lalu query SQL benar benar berjalan. Peneliti membatasi pengujian pada deskripsi tabel, metadata, dan sampel terbatas, dan menyatakan tidak mengambil data pelanggan atau PII. Angka 17,3 triliun adalah estimasi baris yang bisa dijangkau dari metadata, bukan data yang diambil.
- Kenapa diterima: Microsoft mengunci endpoint, memberi bounty, dan menyatakan laporan membantu pengerasan layanan. Kelasnya auth bypass menuju info disclosure internal, bukan info disclosure murni, dan nominalnya menunjukkan dampak hipotetis sebesar itu pun tidak otomatis dibayar besar.

## Pola C, response tidak menyaring dan beda kontrol antar jalur

### 11. Google Support, snapshot global kasus dukungan pelanggan

- Program: Google. Platform: Google VRP.
- Judul: Hacking Google Support: Leaking millions of customer records ($14k bounty).
- URL: https://michaeldalton.au/posts/hacking-google-support
- Tanggal: dilaporkan 1 Juni 2025, panel Google VRP memberi reward 10 Juni 2025.
- Payout: 14.337 dolar AS, termasuk bonus 1.000 dolar AS menurut timeline writeup.
- Posisi penyerang: satu akun Google biasa.
- Data yang bocor: nama dan email agen, status aktivitas agen, nama pelanggan chat, nomor telepon pelanggan tanpa samaran, case ID, dan pool dukungan.
- Bukti dampak: metode changes:list pada Real-time Support API mengembalikan snapshot global menurut rentang waktu, bukan hanya kasus milik pemanggil. Peneliti memperkirakan minimal 30 juta kasus bisa dijangkau, tetapi angka itu perkiraan peneliti dan Google tidak mengonfirmasi jumlah persisnya.
- Kenapa diterima: Google menilainya sebagai bypass kontrol keamanan signifikan yang berdampak pada PII atau informasi rahasia pengguna. Satu akun biasa yang bisa membaca snapshot global adalah inti polanya.

### 12. HackerOne, query GraphQL nodes melewati penyaringan atribut

- Program: HackerOne. Platform: HackerOne.
- Judul: Confidential data of users and limited metadata of programs and reports accessible via GraphQL.
- URL: https://hackerone.com/reports/489146
- Tanggal: submit 31 Januari 2019.
- Payout: 20.000 dolar AS untuk para pelapor.
- Posisi penyerang: pengguna yang bisa mengquery GraphQL. Jalur nodes melewati penyaringan atribut yang diterapkan jalur edges.
- Data yang bocor: email, email belum terkonfirmasi, nomor telepon recovery yang belum terverifikasi secara lengkap, dua digit terakhir nomor recovery terverifikasi, alamat pada kondisi tertentu, token kalender rahasia, hash kode cadangan OTP, metadata program privat, catatan triage internal, dan metadata report terbatas.
- Bukti dampak: HackerOne mereproduksi, merilis mitigasi dalam sekitar dua jam, memberi tahu pengguna terdampak, dan menyatakan tidak ada eksploitasi jahat yang ditemukan.
- Kenapa diterima: query GraphQL alternatif tidak melewati otorisasi level atribut sehingga data rahasia banyak objek bisa diminta. Ini contoh terkuat beda redaksi antar jalur untuk data yang sama.

### 13. HackerOne, email pengguna terbaca lewat objek undangan GraphQL

- Program: HackerOne. Platform: HackerOne.
- Judul: Email address of any user can be queried on Report Invitation GraphQL type when username is known.
- URL: https://hackerone.com/reports/792927
- Tanggal: submit 11 Februari 2020.
- Payout: total tidak terbaca di halaman yang dibuka. HackerOne menyatakan memberi bonus 1.000 dolar AS karena bug ditemukan sekitar 16 jam sesudah kode dirilis, dan angka itu bonus, bukan total.
- Posisi penyerang: satu anggota demo program yang bisa mengundang peserta eksternal ke report.
- Data yang bocor: email pengguna yang diundang, cukup dengan mengetahui username.
- Bukti dampak: peneliti mengakses email dua pengguna untuk verifikasi. HackerOne mereproduksi dan menambal pada hari yang sama.
- Kenapa diterima: aturan privasi pada REST tidak diterapkan dengan benar saat objek undangan dipindah ke GraphQL. Migrasi jalur baru yang kehilangan kontrol lama adalah pola yang berulang.

### 14. GitLab, system note privat terbaca lewat GraphQL tanpa login

- Program: GitLab. Platform: HackerOne.
- Judul: Private System Note Disclosure using GraphQL.
- URL: https://hackerone.com/reports/633001
- Tanggal: submit 30 Juni 2019, bounty diberikan 2 Oktober 2019.
- Payout: bounty terbukti diberikan, nominal tidak terbaca.
- Posisi penyerang: tanpa sesi login, memakai GraphQL explorer pada proyek dan issue publik.
- Data yang bocor: system note privat, termasuk perpindahan issue ke proyek privat, penandaan duplikat dari issue confidential, mention dari issue confidential, serta nama dan full path grup privat.
- Bukti dampak: UI dan REST menyembunyikan note tersebut dari nonmember, tetapi GraphQL mengembalikannya.
- Kenapa diterima: GitLab memverifikasi, memberi label Information Disclosure, menambal di versi 12.3.2, dan membayar bounty. Objek yang sama, dua jalur, dua hasil redaksi.

### 15. GitLab, indeks pencarian membocorkan objek privat grup lain

- Program: GitLab. Platform: HackerOne.
- Judul: Group search with Elastic search enable leaks unrelated data.
- URL: https://hackerone.com/reports/708820
- Tanggal: submit 7 Oktober 2019, GitLab menyatakan memberi bounty 8 Oktober 2019.
- Payout: bounty terbukti diberikan, nominal tidak terbaca.
- Posisi penyerang: satu akun GitLab biasa yang melakukan pencarian grup.
- Data yang bocor: keberadaan grup dan proyek privat, aktivitas issue privat, merge request dari grup lain, metadata, dan isi system note tertentu lewat API pencarian.
- Bukti dampak: hasil pencarian menampilkan objek yang tidak berhubungan dengan penyerang dan tidak bisa ia akses secara normal. Membuka issue hasil pencarian tetap menyembunyikan datanya, tetapi indeks pencarian sudah membocorkan keberadaan dan sebagian isinya.
- Kenapa diterima: GitLab memverifikasi pada hari yang sama, merilis perbaikan keamanan kritis 12.3.5, dan membayar bounty. Indeks pencarian yang tidak menerapkan batas visibilitas halaman objek adalah pola tersendiri.

### 16. HackerOne, email privat terbaca lewat riwayat bounty Customer API

- Program: HackerOne. Platform: HackerOne.
- Judul: Creation of bounties through Customer API leads to private email disclosure.
- URL: https://hackerone.com/reports/2382120
- Tanggal: submit 20 Februari 2024.
- Payout: total utama tidak terbaca. Peneliti menerima 500 dolar AS untuk retest dan kemudian tambahan 10.000 dolar AS karena koreksi tabel bounty. Dua angka itu tidak dijumlahkan sebagai total akhir karena sumbernya tidak menyatakan total.
- Posisi penyerang: satu akun yang membuat demo atau sandbox program dan token API dengan peran report manager.
- Data yang bocor: email privat pengguna HackerOne mana pun yang ID penggunanya diketahui.
- Bukti dampak: penyerang membuat bounty sandbox untuk pengguna target lewat Customer API, lalu query GraphQL riwayat bounty mengembalikan email penerima atau reporter.
- Kenapa diterima: HackerOne mereproduksi, menyebutnya masalah privasi penting, menambal, membayar retest, dan kemudian memberi tambahan koreksi bounty. Alur bisnis yang sah menciptakan relasi objek, lalu response riwayat tidak menyaring field email yang seharusnya privat.

### 17. Elements Spreadsheet, metadata izin template terbaca pengguna tanpa akses UI

- Program: Elements Spreadsheet for Confluence Cloud. Platform: Bugcrowd, dibuktikan lewat advisory vendor.
- Judul: 2026-03-09 - Information disclosure in custom template permissions.
- URL: https://doc.elements-apps.com/spreadsheet/2026-03-09-information-disclosure-in-custom-templa
- Tanggal: diremediasi 9 Maret 2026 menurut advisory vendor.
- Payout: vendor menyatakan peneliti diberi reward lewat program Bugcrowd, nominal tidak terbaca.
- Posisi penyerang: satu pengguna Confluence yang sudah login dan punya akses ke site, tetapi tidak punya akses ke UI custom templates pada space tersebut.
- Data yang bocor: daftar pengguna dan grup yang dikonfigurasi dalam Custom Template Permissions.
- Bukti dampak: mengganti functionKey pada request resolver Forge dari fungsi normal menjadi getCustomTemplatePermissions mengembalikan konfigurasi izin.
- Kenapa diterima: vendor mengakui info disclosure metadata izin, memberi reward, lalu memperketat otorisasi server side dan ikatan antara modul frontend dan resolver. Batasnya jelas, tidak ada isi template, isi spreadsheet, isi halaman Confluence, atau kredensial yang bocor. Ini contoh metadata izin yang tetap dibayar, bukan bukti metadata umum selalu dibayar.

## Pola D, oracle pemulihan akun

### 18. Google, nomor telepon recovery bisa ditebak lewat form lama

- Program: Google. Platform: Google VRP.
- Judul: Google patched bug leaking phone numbers tied to accounts.
- URL: https://www.bleepingcomputer.com/news/security/google-patched-bug-leaking-phone-numbers-tied-to-accounts/
- Tanggal: dilaporkan 14 April 2025, Google menaikkan severity menjadi Medium dan membayar 22 Mei 2025, endpoint lama dinonaktifkan 6 Juni 2025.
- Payout: 5.000 dolar AS.
- Posisi penyerang: solo tanpa akun korban. Penyerang perlu nama profil, email target yang bisa diperoleh lewat transfer kepemilikan dokumen Looker Studio, dan potongan nomor telepon dari alur recovery.
- Data yang bocor: nomor telepon recovery lengkap, yang menurut peneliti biasanya sama dengan nomor utama.
- Bukti dampak: form username recovery versi lama tanpa JavaScript bisa dipakai sebagai oracle untuk menguji nomor dan, dengan rotasi IPv6 serta token BotGuard dari form normal, menebak nomor dalam waktu yang diklaim sekitar 20 menit untuk nomor AS.
- Kenapa diterima: Google membayar sesudah menaikkan penilaian risiko dan menerapkan mitigasi sementara, lalu menonaktifkan endpoint lama. Sumbernya artikel berita berdasarkan keterangan peneliti, bukan halaman report Google asli, jadi keterbatasan sumbernya dicatat apa adanya. Polanya tetap berguna, jalur lama yang tertinggal sering kehilangan perlindungan jalur baru.

## Tersaring terpisah, IDOR dua akun

Report berikut berbayar dan terverifikasi, tetapi pembuktiannya memakai dua akun dan penggantian ID objek, jadi tidak dihitung ke 18 report utama.

### Shopify Digital Downloads, judul produk toko lain terbaca staf tanpa izin

- Program: Shopify. Platform: HackerOne.
- Judul: None permission staff member can identify installed application and products attached to it.
- URL: https://hackerone.com/reports/848625
- Tanggal: submit 13 April 2020.
- Payout: 500 dolar AS.
- Posisi penyerang: dua akun buatan peneliti dan dua toko. Akun staf tanpa izin memakai ID produk dari toko lain pada endpoint delivery.
- Data yang bocor: judul produk yang terhubung ke aplikasi Digital Downloads, sehingga terlihat aplikasi terpasang dan produk mana yang dikonfigurasi.
- Bukti dampak: judul halaman berbeda antara produk valid yang terhubung aplikasi dan produk tidak valid atau tidak terhubung.
- Kenapa diterima: Shopify awalnya menutup sebagai Not Applicable, lalu membuka lagi sesudah peneliti menunjukkan perbedaan judul, menriage sebagai IDOR atau Information Disclosure non core, dan membayar minimum kategori tersebut. Pelajarannya, oracle perbedaan judul bisa mengubah vonis, tetapi lane ini tetap IDOR dua akun.

## Kandidat yang tidak dihitung

Bagian ini mencatat pencarian sumber luar yang buktinya belum cukup, supaya tidak ada klaim bayar yang dipaksakan.

- Intigriti, writeup CubitBlog di https://www.cubit.blog/articles/intigriti-vs-hackerone-vs-bugcrowd/ . Report info disclosure lewat metode request tidak biasa terhadap API gateway diterima sebagai Medium dan membocorkan identifier infrastruktur internal, tetapi pembayaran tidak dinyatakan, program dan tanggal persis dirahasiakan. Diterima sebagai Medium tidak sama dengan terbukti dibayar, jadi tidak dihitung.
- YesWeHack, profil peneliti di https://www.mizazhaider-ceh.dev/ menyebut bounty 500 euro dan 80 dolar AS untuk info disclosure pada Maret 2026, tetapi program, judul, data bocor, posisi penyerang, dan bukti dampak tidak cukup rinci.
- YesWeHack, writeup API key anonim di https://medium.com/@salahezzat120/how-an-exposed-api-key-led-me-to-a-critical-webservice-finding-0820a0dfc329 . Report disebut resolved dengan CVSS 9,8, tetapi nominal bounty tidak terbaca dan program dirahasiakan.
- YesWeHack, cerita MongoDB terbuka dan 10 kerentanan. Sumber yang tertangkap berupa ringkasan sekunder, program dirahasiakan, dan payout per report tidak jelas.
- Patchstack, advisory sensitive data exposure dan CVE tersedia, tetapi payout per report tidak terbaca dan data sensitif yang bocor sering tidak dirinci. Nominal tidak dikarang dari skema pool XP.
- Weblate, report IP address disclosure disebut low dan bounty tidak didisclose, jadi tidak memenuhi syarat berbayar terverifikasi.
- Starbucks, API key JumpCloud di repositori GitHub publik, dibayar 4.000 dolar AS menurut artikel BleepingComputer di https://www.bleepingcomputer.com/news/security/starbucks-devs-leave-api-key-in-github-public-repo/ . Detailnya berasal dari artikel berita, bukan halaman report asli yang dibuka, jadi disimpan sebagai cadangan sumber sekunder dan tidak dihitung ke total utama.
- AT&T, halaman statistik HAProxy terekspos, bounty 400 dolar AS lewat HackerOne menurut situs peneliti di https://hxlxmj.com/ . Tanggal dan detail dampaknya tipis, jadi tidak dihitung.

## Pola bayar yang menguat dari batch ini

- Secret hidup adalah penentu nilai terbesar. Token GitHub berprivilege luas dibayar 50.000 dolar AS, token reset yang dikembalikan ke pemohon dibayar 10.000 dolar AS, sedangkan API key klien tanpa pembatasan dibayar 500 dolar AS dan passphrase WiFi perangkat dibayar tanpa nominal terbaca. Yang dinilai triager adalah apa yang bisa dilakukan secret itu, bukan keberadaan stringnya.
- Jalur alternatif yang kehilangan kontrol jalur utama berulang kali dibayar. GraphQL nodes melawan edges, objek undangan hasil migrasi dari REST, system note di GraphQL melawan UI dan REST, indeks pencarian melawan halaman objek, dan form recovery lama melawan form baru. Membandingkan redaksi antar jalur untuk objek yang sama adalah lane yang terbukti menghasilkan bayaran.
- Snapshot dan daftar global dari satu akun biasa dibayar besar bila isinya PII nyata. Google Support dibayar 14.337 dolar AS karena satu akun bisa membaca kasus pelanggan lain lengkap dengan nomor telepon tanpa samaran.
- File dan dokumen publik berisi data internal tetap dibayar walau penyebabnya bukan kode aplikasi. Log produksi berisi sesi staf hidup dibayar 400 dolar AS dan dokumen report privat terindeks dibayar 500 dolar AS sebagai apresiasi. Nominalnya kecil, jadi lane ini layak dikejar hanya bila secret atau data pribadinya benar benar hidup.
- Metadata izin bisa dibayar, tetapi kecil dan sempit. Advisory Elements membuktikan daftar pengguna dan grup pada konfigurasi izin yang bocor ke pengguna tanpa akses UI tetap diberi reward, tanpa isi data apa pun ikut bocor.
- Dampak hipotetis raksasa tidak menjamin nominal raksasa. Microsoft Titan dengan estimasi 17,3 triliun baris yang bisa dijangkau dibayar 5.000 dolar AS, dan log berisi data paspor dibayar 400 dolar AS. Bukti yang dibatasi secara bertanggung jawab tetap diterima, tetapi skala klaim tidak mengangkat nominal secara otomatis.
- Oracle perbedaan response bisa membalik vonis. Kasus Shopify Digital Downloads awalnya Not Applicable, lalu dibayar sesudah perbedaan judul halaman ditunjukkan. Karena lane itu IDOR dua akun, polanya dicatat terpisah dan tidak dicampur ke hitungan utama.
