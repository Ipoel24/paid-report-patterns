# Riset pembanding negatif business logic, 15 Desember 2026

Hasil jujur: 5 kasus kuat penuh, 7 kasus status negatif terbaca tetapi alasan triager asli belum terbaca penuh, total 12 kasus terdokumentasi. Target 12 sampai 15 kasus kuat penuh tidak tercapai dengan standar alasan terbaca di report asli. Kasus bagian kedua tidak boleh dihitung kuat sebelum alasan aslinya terbaca.

Platform kasus kuat penuh: HackerOne 4 kasus, Bugcrowd 1 kasus. Intigriti, YesWeHack, dan advisory vendor belum menghasilkan kasus kuat, rinciannya ada di lampiran.

Kasus yang sudah dipakai di business-logic.md, cadangan-business-logic.md, dan peta-kegagalan.md tidak dipakai lagi di sini.

Kartu kuat yang dirujuk:

1. Kartu 1: server percaya nilai harga, jumlah, atau total dari client.
2. Kartu 2: kupon, diskon, gift card, atau kredit referral bisa dipakai melebihi batasnya.
3. Kartu 3: state dan batas tidak divalidasi ulang di titik pakai, misalnya entitlement, kuota, varian, dan trial.

## Bagian satu, kasus kuat penuh

Alasan triager atau vendor pada lima kasus ini terbaca dari report asli, halaman disclosure resmi, atau hasil pencarian report asli yang menampilkan komentar program.

### 1. Airbnb, undangan gift referral tanpa batas

Program: Airbnb. Platform: HackerOne.
Judul: Generating Unlimited Free Travel Gift Invites.
URL: https://hackerone.com/reports/49499
Tanggal: submit 27 Februari 2015, ditutup 27 Februari 2015, disclosed 4 April 2015.
Status akhir: Informative.
Alasan program diringkas: tautan referral memang boleh dipakai orang dalam jumlah tidak terbatas. Travel Credits adalah poin untuk booking berikutnya. Program menilai perilaku itu maksud desain referral, bukan bypass.
Kartu mirip: Kartu 2.
Pelajaran batas: jumlah pemakaian tanpa batas belum cukup bila model produk memang referral link publik tanpa batas. Versi berbayar butuh bukti kredit benar benar masuk ke akun penyerang melebihi hak referral normal, token tidak valid menghasilkan kredit yang bisa dipakai, atau batas per pengguna yang dijanjikan produk dilanggar.

### 2. Nextcloud, admin menghapus dirinya dari grup admin lewat spasi trailing

Program: Nextcloud. Platform: HackerOne.
Judul: Business/Functional logic bypass: Remove admins from admin group.
URL: https://hackerone.com/reports/145745
Tanggal: submit 18 Juni 2016, ditutup 18 Juni 2016, disclosed 19 Juni 2016.
Status akhir: Informative.
Alasan program diringkas: admin lain memang boleh menghapus admin dari grup admin. Yang diblokir UI adalah admin menghapus dirinya dari bagian admin. Dalam model ancaman Nextcloud, administrator adalah unit tepercaya tertinggi dan bisa melakukan hal jauh lebih besar, misalnya eksekusi kode lewat theming atau mounting local storage. Program menilai ini bug fungsional, bukan kerentanan keamanan.
Kartu mirip: Kartu 3.
Pelajaran batas: bypass aturan UI oleh pihak yang sudah memegang privilege tertinggi tidak otomatis menjadi eskalasi. Versi berbayar butuh posisi penyerang di bawah admin, bukti tindakan itu melanggar batas yang memang dijaga dari admin, atau dampak ke pihak lain yang tidak bisa dilakukan admin lewat jalur sah.

### 3. Shopify, toko buku acara karyawan dengan harga placeholder nol

Program: Shopify. Platform: HackerOne.
Judul: Exposure of shopify employee summit page allows anonymous user to place orders for free books.
URL: https://hackerone.com/reports/2552027
Tanggal: disclosed 29 Juli 2024 menurut indeks CyberSIXT yang dibaca 15 Desember 2026. Tanggal submit dan tanggal tutup belum terbaca dari report asli.
Status akhir: Informative.
Alasan Shopify diringkas dari report asli: pesanan buku gratis tidak berisiko diteruskan ke fulfillment. Toko memang dimaksudkan terbuka publik pada periode tertentu. Shopify memeriksa pesanan manual sebelum dikirim ke vendor buku, sehingga pesanan publik atau pesanan masa pengujian berharga 0 dolar AS dikenali dan dibatalkan sebelum fulfillment.
Kartu mirip: Kartu 1, dengan unsur Kartu 3 karena state toko pengujian terbuka ke publik.
Pelajaran batas: order confirmation dan harga nol belum cukup bila fulfillment masih melewati review manual yang membatalkan pesanan. Versi berbayar butuh bukti barang benar benar dikirim, pembayaran atau kredit benar benar berpindah, atau review manual bisa dilewati.

### 4. 1Password, price manipulation dan kartu kredit tidak sah

Program: 1Password. Platform: Bugcrowd.
Judul: Price Manipulation.
URL: https://bugcrowd.com/disclosures/8ac9c6cb-4fe0-4068-ba4d-e74fa5a62862/price-manipulation
Tanggal: disclosed 2 November 2021.
Status akhir: Informational. Priority Unassigned, points 5.
Alasan vendor diringkas dari halaman disclosure resmi: ada issue pada billing system saat memproses kartu kredit baru yang tidak sah, yang bisa dipakai menghindari pembayaran sementara pada akun aktif. Vendor sudah meneliti, tetapi menilai perbaikan akan berdampak terlalu besar ke pengguna sah. Halaman Bugcrowd menyebut status Informational sebagai accepted business risk.
Kartu mirip: Kartu 1 dan Kartu 3.
Pelajaran batas: bypass pembayaran sementara belum cukup bila vendor menilai risiko diterima dan perbaikan merusak pengguna sah. Versi berbayar butuh bukti entitlement bertahan melewati masa tenggang, tagihan benar benar hilang, atau akun tetap aktif tanpa pembayaran sah sesudah kontrol penagihan normal berjalan. Detail teknis report ini diredaksi customer, jadi langkah reproduksinya tidak boleh dikarang.

### 5. PortSwigger Web Security, currency arbitrage

Program: PortSwigger Web Security. Platform: HackerOne.
Judul: Business Logic, currency arbitrage - Possibility to pay less than the price in USD.
URL: https://hackerone.com/reports/1677155
Tanggal: submit 22 Agustus 2022 menurut hasil pencarian report asli, disclosed 26 Oktober 2022 menurut indeks CyberSIXT yang dibaca 15 Desember 2026.
Status akhir: Informative.
Alasan program diringkas dari hasil pencarian report asli: harga USD dan EUR yang tetap tidak mengikuti kurs adalah keputusan bisnis dan bukan sesuatu yang dianggap kerentanan. Perubahan harga kemudian terjadi karena harga dasar produk berubah, lalu harga semua mata uang ikut berubah dan tetap statis.
Kartu mirip: Kartu 1.
Pelajaran batas: selisih harga antar mata uang yang memang ditawarkan ke semua pembeli bukan tampering. Versi berbayar butuh bukti server menerima nominal di bawah harga mata uang yang dipilih, mata uang diganti tanpa konversi, atau checkout selesai di bawah harga katalog yang berlaku untuk mata uang itu.

## Bagian dua, status negatif terbaca, alasan asli belum terbaca penuh

Tujuh kasus ini berguna sebagai petunjuk batas dan antrean verifikasi. Statusnya terbaca dari report asli, halaman Hacktivity resmi, indeks CyberSIXT, atau policy resmi. Alasan triager aslinya belum terbaca, jadi tidak dihitung kuat.

### 6. X, badge Twitter Blue tanpa membeli

Program: X / xAI. Platform: HackerOne.
Judul: Ability to getting Twitter Blue verified badge without purchase it.
URL: https://hackerone.com/reports/1841064
Tanggal: reported 20 Januari 2023, disclosed 22 Februari 2024, terbaca dari report asli.
Status akhir: Duplicate, severity Medium, weakness Business Logic Errors, terbaca dari report asli.
Mekanisme menurut ringkasan sekunder: badge langganan bisa kembali sesudah subscription kedaluwarsa bila edit profil memicu review yang selesai sesudah kedaluwarsa. Review mengembalikan badge tanpa cek ulang subscription aktif.
Yang belum terbaca: nomor report original dan komentar alasan duplikat dari triager.
Kartu mirip: Kartu 3.
Pelajaran batas sementara: entitlement premium yang hidup lagi tetap kalah novelty bila mekanisme yang sama sudah dilaporkan. Jangan hitung kuat sebelum alasan duplikat asli terbaca.

### 7. WordPress, parameter tampering harga produk

Program: WordPress. Platform: HackerOne.
Judul: Parameter tampering: Price Manipulation of Products.
Nomor report: 682344. URL report asli belum muncul verbatim dari hasil pencarian, jadi tidak ditulis di sini.
URL policy resmi: https://hackerone.com/wordpress/policy_scopes
Tanggal: disclosed 29 Agustus 2019 menurut indeks CyberSIXT yang dibaca 15 Desember 2026.
Status akhir: Duplicate menurut indeks yang sama.
Bukti policy resmi: halaman scope WordPress menyebut mercantile.wordpress.org memakai WooCommerce, report WooCommerce tidak diterima di program WordPress, test order jangan dikirim, dan price manipulation adalah common invalid report dengan rujukan report 682344.
Mekanisme menurut ringkasan sekunder: nilai harga dan ongkir diubah pada request pembayaran ke PayPal, diklaim bisa membeli lebih murah atau gratis, tanpa konfirmasi independen dan tanpa detail validasi order server.
Kartu mirip: Kartu 1.
Pelajaran batas sementara: mengubah nominal di request PayPal belum cukup bila order server memvalidasi total dan menahan order tidak cocok, atau bila targetnya plugin pihak lain di luar scope program.

### 8. PortSwigger Web Security, lisensi Burp lama sesudah transfer

Program: PortSwigger Web Security. Platform: HackerOne.
Judul: Activat burp suite pro with the old license after transfared to anothe account.
URL: https://hackerone.com/reports/366129
Tanggal: disclosed 19 Juli 2018 menurut indeks CyberSIXT yang dibaca 15 Desember 2026.
Status akhir: Not Applicable menurut indeks yang sama, severity None.
Isi report asli yang terbaca: peneliti punya dua akun, meminta support memindahkan lisensi dan mengganti nama, lalu mengklaim lisensi lama masih bisa mengaktifkan Burp sehingga punya dua lisensi dengan satu harga.
Bukti policy dari hasil pencarian: issue lisensi dan free trial abuse di luar scope PortSwigger. Policy yang sama menyebut harga PayPal bisa ditamper tetapi underpayment membuat produk tidak dikirim sehingga bukan security issue.
Yang belum terbaca: timeline, tanggal submit, tanggal tutup, dan komentar program di report asli.
Kartu mirip: Kartu 3.
Pelajaran batas sementara: klaim lisensi lama masih aktif harus dibuktikan sebagai lisensi tambahan yang benar benar bisa dipakai pihak lain, bukan sekadar file lisensi lama milik sendiri. Baca policy lisensi sebelum menghabiskan waktu di lane ini.

### 9. WakaTime, race condition nama organisasi sama

Program: WakaTime. Platform: HackerOne.
Judul: Not a Vuln: Race Condition Allows Creation of Multiple Organizations with the Same Name.
Nomor report: 3248712. URL report asli belum terbaca verbatim.
URL Hacktivity resmi: https://hackerone.com/wakatime/hacktivity
Tanggal: disclosed 14 Juli 2025 menurut indeks CyberSIXT yang dibaca 15 Desember 2026.
Status akhir: Not Applicable pada halaman Hacktivity resmi WakaTime dan indeks yang sama. Weakness Business Logic Errors, severity None.
Mekanisme menurut ringkasan sekunder: request bersamaan melewati cek keunikan nama organisasi dan membuat beberapa organisasi bernama sama, tetapi dampak lanjutan ke authorization, billing, atau access tidak diverifikasi.
Kartu mirip: Kartu 3.
Pelajaran batas sementara: race yang hanya melanggar keunikan nama tanpa dampak billing, authorization, atau akses pihak lain mudah dinilai bukan vuln. Judul report sendiri sudah diawali Not a Vuln, sinyal kuat program menilai dampaknya kosong.

### 10. Eternal, mathematical error meals for one

Program: Eternal. Platform: HackerOne.
Judul: Mathematical error found in meals for one.
Nomor report: 819333. URL report asli belum terbaca verbatim.
URL indeks: https://cybersixt.com/bounty/reports/819333
Tanggal: disclosed 29 April 2020 menurut indeks CyberSIXT yang dibaca 15 Desember 2026.
Status akhir: Not Applicable menurut indeks yang sama, severity None.
Mekanisme menurut ringkasan sekunder: menaikkan quantity item makanan diduga menurunkan total tampil, tanpa bukti pendukung dan tanpa konfirmasi harga tampil benar benar ditagih.
Kartu mirip: Kartu 1.
Pelajaran batas sementara: total tampil yang aneh belum cukup tanpa bukti nominal ditagih, order selesai, atau gateway menerima total manipulasi.

### 11. Liberapay, subscribe komunitas berkali kali

Program: Liberapay. Platform: HackerOne.
Judul: A single user can subscribe a community multiple times.
Nomor report: 362601. URL report asli belum terbaca verbatim.
Tanggal: disclosed 7 Juni 2018 menurut indeks CyberSIXT yang dibaca 15 Desember 2026.
Status akhir: Informative menurut indeks yang sama, severity None.
Mekanisme menurut ringkasan sekunder: user bisa submit subscription komunitas berulang dan menaikkan subscriber count tampil, tanpa bukti efek lebih luas.
Kartu mirip: Kartu 2 dan Kartu 3.
Pelajaran batas sementara: inflasi counter tampil belum sama dengan kredit, donasi, atau entitlement bertambah.

### 12. GitLab, custom domain Pages tanpa validasi kepemilikan

Program: GitLab. Platform: HackerOne.
Judul: Lack of validation before assigning custom domain names leading to abuse of GitLab pages service.
Nomor report: 296907. URL report asli belum terbaca verbatim.
Tanggal: disclosed 1 Februari 2018 menurut indeks CyberSIXT yang dibaca 15 Desember 2026.
Status akhir: Informative menurut indeks yang sama.
Mekanisme dari cuplikan indeks Vulners: pemilik domain bisa menambahkan domain ke pengaturan Pages lewat record DNS yang menunjuk ke server GitLab Pages, lalu GitLab menetapkan domain itu tanpa validasi kepemilikan yang cukup menurut peneliti.
Yang belum terbaca: alasan program di report asli.
Kartu mirip: Kartu 3, state klaim domain tidak divalidasi ulang di titik pakai.
Pelajaran batas sementara: klaim resource tanpa verifikasi kepemilikan belum tentu dibayar bila program menilai prasyarat DNS milik korban membuat dampaknya terbatas. Kasus ini paling lemah kemiripannya ke tiga kartu uang, jadi prioritas verifikasinya paling rendah.

## Lampiran, tidak dihitung

### Platform yang dicari tetapi belum menghasilkan kasus kuat

Bugcrowd: satu kasus kuat ditemukan, yaitu 1Password di bagian satu. Pencarian disclosure Bugcrowd lain dengan kata Informational, Not applicable, Duplicate, dan mekanisme uang kebanyakan mengembalikan dokumen status, artikel triage, dan policy, bukan disclosure business logic negatif lain.

Intigriti: hanya ditemukan writeup peneliti di Medium, Security in Order, Logic in Chaos, tanggal 3 Maret 2026, URL https://kh3dr.medium.com/security-in-order-logic-in-chaos-49da807fc622 . Program disamarkan. Dua hasil negatif diceritakan, yaitu tautan undangan anggota tim yang diakui duplikat dan admin tunggal keluar tim lalu trial diulang yang ditutup Informative. Alasan triager hanya tampil sebagai gambar tangkapan layar dan tidak terbaca sebagai teks. Satu hasil lain di writeup yang sama diterima dan dibayar, jadi bukan kasus negatif. Lampiran lemah saja.

YesWeHack: pencarian mengembalikan policy program, bukan report negatif publik. Belum ada report business logic negatif dengan status dan alasan triager terbaca.

Advisory vendor: pencarian CVE rejected, GHSA withdrawn, Huntr rejected, dan GitHub issue not planned untuk kupon, harga, trial, kuota, dan seat belum menghasilkan advisory vendor dengan alasan penolakan terbaca. Kasus Solidus yang ditemukan bukan withdrawn dan mekanismenya sudah dipakai mendukung Kartu 3.

### Resolved tanpa bounty, berguna tetapi bukan status negatif

AWS VDP, HackerOne, Unlimited Reuse of Coupon Code Allows Free Shipping on All Orders, https://hackerone.com/reports/3426839 , submit 15 November 2025, status akhir Resolved. Triage menilai ini business logic flaw pada mekanisme harga promosi toko merchandise, bukan kerentanan keamanan, dan asetnya milik pihak ketiga pengelola toko. Pelajarannya: salah alamat program dan dampak uang saja belum cukup. Kasus ini sudah ada di cadangan sebagai pola lemah.

Starbucks, HackerOne, Able to purchase a gift card with any amount, https://hackerone.com/reports/316789 , submit 16 Februari 2018, disclosed 20 Juli 2018, status akhir Resolved dan tidak eligible bounty karena situs card.starbucks.com.sg tidak termasuk Targets Eligible for Reward. Pelajarannya: bukti gift card nominal bebas pun kalah scope reward.

Lovable VDP, HackerOne, Business Logic Bypass Allows Setting Read Access Role Without Pro Plan Subscription, https://hackerone.com/reports/3591764 , submit 8 Maret 2026, sempat ditutup Duplicate 11 Maret 2026 lalu dibuka lagi dan status akhir Resolved 12 Juni 2026. Pelajarannya: selalu cek status akhir, bukan status antara.

Shopify policy race condition: policy Shopify menyatakan race condition yang hanya memberi akses fitur berbayar individual pada plan tidak eligible, misalnya melewati batas staff member. URL policy: https://www.shopify.com/bugbounty/criteria . Report race location Shopify sendiri resolved dan dibayar, jadi ini pelajaran policy, bukan kasus negatif.

### Kandidat lain yang statusnya terbaca tetapi relevansinya lemah

Nextcloud, HackerOne, SignUp using Fake Email, nomor report 664200, Informative, disclosed 2 Agustus 2019 menurut indeks CyberSIXT. Mekanismenya signup trial dengan email palsu langsung diarahkan ke halaman set password tanpa verifikasi akun lebih dulu. Alasan asli belum terbaca dan kemiripannya ke Kartu 3 hanya di sisi trial.

Uber, HackerOne, Design Issue at riders.uber.com/profile, nomor report 298888, Informative, disclosed 28 Desember 2017 menurut indeks CyberSIXT. Isi dan alasan belum dicek, relevansi ke tiga kartu belum jelas.

## Ringkasan batas yang berulang

1. Harga nol, total aneh, dan order confirmation belum cukup. Triager menuntut fulfillment, tagihan, kredit, atau entitlement yang benar benar berpindah. Shopify buku acara dan Eternal meals for one menunjukkan dua sisi batas ini.
2. Pemakaian tanpa batas belum cukup bila produk memang merancangnya tanpa batas. Airbnb referral adalah contoh by design yang bersih.
3. Selisih harga yang ditawarkan ke semua pembeli bukan tampering. PortSwigger currency arbitrage menunjukkan keputusan bisnis harga statis antar mata uang ditutup Informative.
4. Bypass pembayaran sementara bisa dinilai accepted business risk bila perbaikan merusak pengguna sah. 1Password di Bugcrowd adalah contoh vendor mengakui issue tetapi memilih tidak memperbaikinya.
5. Privilege tertinggi yang melewati aturan UI bukan eskalasi. Nextcloud admin menghapus dirinya sendiri ditutup Informative karena admin memang unit tepercaya tertinggi.
6. Entitlement yang hidup lagi dan price tampering klasik sangat rawan duplikat. X Twitter Blue dan WordPress price manipulation sama sama Duplicate, dan policy WordPress bahkan menyebut price manipulation sebagai common invalid report.
7. Race dan duplikasi state tanpa dampak uang, billing, authorization, atau akses pihak lain mudah dinilai bukan vuln. WakaTime nama organisasi sama dan Liberapay subscribe berulang menunjukkan batas itu.
8. Policy bisa membunuh lane sebelum teknisnya dinilai. Lisensi dan free trial abuse di luar scope PortSwigger, race fitur plan tidak eligible di Shopify, dan situs gift card Starbucks di luar target reward.
9. Status antara menipu. Lovable sempat Duplicate lalu Resolved, AWS VDP dan Starbucks Resolved tanpa bounty. Hitungan negatif hanya boleh memakai status akhir.
10. Indeks sekunder berguna menemukan status dan tanggal disclosed, tetapi ringkasannya tidak menggantikan alasan triager. Tujuh kasus bagian dua berhenti di status terbaca karena alasan aslinya belum terbaca, dan itu sebabnya target 12 sampai 15 kuat penuh tidak tercapai di riset ini.

## Tambahan 15 Desember 2026, tujuh kasus kuat baru

Bagian ini menambah 7 kasus kuat baru dengan status akhir negatif dan alasan program terbaca di report asli HackerOne. Total kasus kuat penuh menjadi 12, dari 5 kasus awal ditambah 7 kasus di bagian ini. Empat kasus pertama langsung menyentuh uang, entitlement, atau peran berbayar. Tiga kasus terakhir adalah kasus batas gerbang state dan peran tepercaya, relevan ke Kartu 3 tetapi dampak uangnya tidak langsung, jadi bobotnya lebih rendah dari empat kasus pertama.

### 13. Automattic, plan dibeli lebih murah lewat parameter mata uang

Program: Automattic. Platform: HackerOne.
Judul: IDOR able to buy a plan with lesser fee.
URL: https://hackerone.com/reports/1679276
Tanggal: submit 24 Agustus 2022, ditutup Informative 30 Agustus 2022, disclosed 19 Oktober 2022.
Status akhir: Informative.
Mekanisme: peneliti memilih plan MailPoet berharga euro lalu menambahkan parameter mata uang dolar AS. Checkout menampilkan angka yang sama dalam dolar AS, dan peneliti mengklaim selisih kurs membuat pembayaran lebih murah.
Alasan program, diringkas kata sendiri: Automattic menyatakan ini bukan isu keamanan karena harga yang sama memang ditetapkan dalam dolar AS seperti dalam euro. Angka sama antar mata uang adalah kebijakan harga mereka, bukan bypass harga katalog.
Kartu mirip: Kartu 1.
Pelajaran batas: mengganti mata uang tanpa konversi belum cukup bila vendor memang menetapkan nominal sama untuk kedua mata uang. Versi berbayar butuh bukti harga katalog resmi berbeda antar mata uang, pembayaran selesai di bawah harga mata uang yang dipilih, dan entitlement aktif sesudahnya. Tampilan checkout saja lemah.

### 14. PortSwigger Web Security, link pembayaran order orang lain

Program: PortSwigger Web Security. Platform: HackerOne.
Judul: Order-phishing via Payment ID URL.
URL: https://hackerone.com/reports/186862
Tanggal: submit 30 November 2016, ditutup Informative 30 November 2016, disclosed 30 November 2016.
Status akhir: Informative.
Mekanisme: ID order yang normalnya dikirim lewat POST ke halaman pembayaran kartu bisa ditempel sebagai parameter GET. Hasilnya link pembayaran langsung untuk order milik penyerang, dan korban yang membuka link lalu membayar akan membayar order penyerang.
Alasan program, diringkas kata sendiri: staf PortSwigger menilai klik link saja tidak melakukan apa apa, jadi ini bukan CSRF biasa dan sangat bergantung social engineering. Sesudah diskusi internal report ditutup Informative sebagai isu social engineering, dan order hasil eksploitasi yang berhasil pun masih bisa mereka batalkan.
Kartu mirip: Kartu 3, dengan unsur Kartu 1 pada nominal order yang dibayar korban.
Pelajaran batas: link pembayaran order orang lain belum cukup bila korban masih harus sadar memasukkan kartu dan membayar, tanpa penipuan tampilan atau pengalihan diam diam. Kemampuan vendor membatalkan order manual menurunkan dampak. Versi berbayar butuh pembayaran korban selesai tanpa persetujuan yang jelas atau fulfillment yang tidak bisa dibatalkan.

### 15. XVIDEOS, metadata premium dikira bypass paywall

Program: XVIDEOS. Platform: HackerOne.
Judul: Unauthenticated API Access Exposing Premium Content and Financial Data.
URL: https://hackerone.com/reports/2979176
Tanggal: submit 6 Februari 2025, ditutup Not Applicable 6 Februari 2025, disclosed 9 Februari 2025.
Status akhir: Not Applicable.
Mekanisme: peneliti mengklaim API channel fan club tanpa login mengembalikan metadata video premium termasuk field harga contoh 24,99 dolar AS. Ia menafsirkan field itu sebagai pendapatan per video dan mengklaim URL dari API bisa dipakai mengakses video premium tanpa membership berbayar.
Alasan program, diringkas kata sendiri: staf XVIDEOS menjelaskan field yang dikira data pendapatan itu adalah harga video. Saat peneliti tetap mengklaim video bisa diakses, staf menjawab video tidak bisa diakses atau diputar, yang muncul hanya tombol Purchase.
Kartu mirip: Kartu 3.
Pelajaran batas: metadata katalog premium, harga, judul, dan URL halaman produk belum sama dengan bypass paywall. Bukti harus sampai konten premium benar benar diputar atau diunduh tanpa bayar. Field uang di API juga harus dibuktikan maknanya, karena harga publik bisa terlihat seperti data pendapatan internal.

### 16. Inflection, peran GoodHire dikira eskalasi privilege

Program: Inflection. Platform: HackerOne.
Judul: Business Logic Flaw allowing Privilege Escalation.
URL: https://hackerone.com/reports/280914
Tanggal: submit 20 Oktober 2017, ditutup Informative 26 Oktober 2017, disclosed 29 November 2017.
Status akhir: Informative, severity None, weakness Business Logic Errors.
Mekanisme: peneliti mengklaim business logic flaw memungkinkan eskalasi privilege di aplikasi GoodHire berdasarkan nama dan izin peran yang ia amati.
Alasan program, diringkas kata sendiri: ringkasan resmi Inflection di report asli menyatakan peneliti salah memahami nama dan izin berbagai peran di GoodHire, dan izin itu bekerja sesuai desain.
Kartu mirip: Kartu 3.
Pelajaran batas: nama peran yang terdengar lebih tinggi belum membuktikan eskalasi. Bukti harus menunjukkan aksi konkret di luar hak peran itu, misalnya membaca data tenant lain, mengubah billing, atau memberi entitlement berbayar, dan aksi itu harus dibandingkan dengan matriks izin resmi produk.

### 17. Slack, admin mengubah isi workspace lewat CSV import

Program: Slack. Platform: HackerOne.
Judul: CSV export/import functionality allows administrators to modify member and message content of a workspace.
URL: https://hackerone.com/reports/1661310
Tanggal: submit 6 Agustus 2022, disclosed 28 September 2022 menurut indeks CyberSIXT. Tanggal tutup tidak dicatat di sini karena tidak terbaca pasti.
Status akhir: Informative. Catatan jujur: indeks CyberSIXT menunjukkan bounty 250 dolar AS walau statusnya Informative, jadi kasus ini contoh batas peran tepercaya, bukan contoh penolakan tanpa bayaran yang bersih.
Mekanisme: fitur CSV export dan import dipakai admin untuk menggabungkan workspace. Admin bisa mengubah isi export sehingga konten user atau pesan berubah saat diimport kembali.
Alasan program, diringkas kata sendiri: ringkasan resmi Slack di report asli menyatakan admin adalah peran tepercaya, format CSV yang bisa diedit memberi fungsi yang dibutuhkan pelanggan, dan fitur bekerja sesuai desain.
Kartu mirip: Kartu 3 versi peran tepercaya, mirip kasus Nextcloud admin di bagian awal tetapi mekanismenya import data.
Pelajaran batas: kemampuan admin mengubah data lewat fitur import yang memang disediakan bukan eskalasi, selama hanya admin workspace itu yang bisa menjalankannya. Versi berbayar butuh pihak non admin yang bisa memicu import, atau admin satu workspace yang bisa mengubah workspace lain.

### 18. Starbucks, bypass field wajib sebelum chat

Program: Starbucks. Platform: HackerOne.
Judul: Able to bypass information requirements before launching a Chat.
URL: https://hackerone.com/reports/450882
Tanggal: submit 27 November 2018, ditutup Not Applicable 3 Desember 2018, disclosed 20 Desember 2018.
Status akhir: Not Applicable.
Mekanisme: URL langsung membuka sesi chat customer service tanpa mengisi field wajib seperti nama. Peneliti mengklaim ini bypass karena field bertanda wajib bisa dilewati dan banyak jendela chat bisa dibuka.
Alasan program, diringkas kata sendiri: Starbucks menutup karena tidak ada implikasi keamanan langsung. Peninjau kedua menegaskan field wajib itu hanya memberi konteks dan memperbaiki pengalaman customer service, bukan menjalankan fungsi keamanan.
Kartu mirip: Kartu 3 versi gerbang state, relevansi uang tidak langsung.
Pelajaran batas: melewati form wajib belum cukup bila form itu hanya gerbang pengalaman pengguna. Untuk kartu uang, gerbang yang dilewati harus benar benar menjaga entitlement, saldo, kuota, atau pembayaran, dan state sesudah bypass harus terbukti memberi hak yang seharusnya tidak didapat.

### 19. HackerOne, komentar lewat fitur disclosure melewati batas reputasi

Program: HackerOne. Platform: HackerOne.
Judul: Bypass comment restriction.
URL: https://hackerone.com/reports/2679108
Tanggal: submit 22 Agustus 2024, ditutup Informative 23 Agustus 2024, disclosed 19 September 2024.
Status akhir: Informative.
Mekanisme: user dengan reputasi dan signal di bawah ambang tidak bisa berkomentar di report yang ditutup Informative, Not Applicable, Duplicate, atau Spam. Peneliti menunjukkan komentar tetap bisa dikirim berulang lewat request disclosure lalu membatalkannya, dengan komentar terlampir di tiap request dan pembatalan.
Alasan program, diringkas kata sendiri: triager HackerOne menyatakan tidak ada risiko atau dampak keamanan berarti, report serupa sebelumnya juga ditutup Informative atau Not Applicable, dan mereka tidak keberatan peneliti berkomentar memakai fitur disclosure karena fitur itu bekerja sesuai desain.
Kartu mirip: Kartu 3 versi batas kuota dan state, relevansi uang tidak langsung.
Pelajaran batas: jalan alternatif yang memang disediakan produk dan diterima vendor bukan bypass yang dibayar, walau secara teknis melewati batas di jalur utama. Untuk kupon, seat, dan trial, cek dulu apakah jalur alternatif itu memang jalur sah yang diakui vendor sebelum mengklaim batas dilanggar.

## Catatan hitungan tambahan

Kasus yang tidak dihitung di bagian ini karena alasan program tidak terbaca di report asli antara lain Eternal 762883, Inflection 277377, Uber 144877, Uber 153175, Coinbase 94925, Shopify 56800, PortSwigger 2461737, Instacart 148417, Semrush 319480, dan GitLab 2668302. Status negatif beberapa kandidat itu terbaca di indeks, tetapi timeline atau komentar programnya tidak terekstrak dari report asli, jadi standar kuat tidak terpenuhi.
