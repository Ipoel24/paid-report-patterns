# Riset business logic berbayar 15 Des 2026

Status: 19 report berbayar terverifikasi, 10 program bernama, 7 report di luar HackerOne dan bugbounty.wiki dari total 19 report. Semua report di bawah belum ada di business-logic.md dan cadangan-business-logic.md. Payout ditulis persis hanya bila nominal terbaca. Bila nominal hanya terbaca dari sumber sekunder, batas buktinya dicatat di report itu.

## 1. Coinbase, HackerOne, Double Payout via PayPal

URL: https://hackerone.com/reports/307239
Tanggal: dilaporkan 19 Jan 2018, disclosed 4 Apr 2018.
Payout: 10.000 dolar AS, terbaca di report asli.
Posisi penyerang: pengguna Coinbase dengan akun sendiri yang menarik dana ke PayPal.
Aturan yang dilanggar: penarikan eksternal wajib mengurangi saldo internal yang sama satu kali.
Bukti dampak: program merangkum uang bisa ditarik ke PayPal tanpa dana dikurangkan dari akun, jadi saldo yang sama bisa dipakai lagi.
Kenapa diterima: ringkasan program mengakui dampaknya, severity Critical, bounty terbaca di report.

## 2. Valve, HackerOne, Modify in-flight data to payment provider Smart2Pay

URL: https://hackerone.com/reports/1295844
Tanggal: disclosed 10 Aug 2021 menurut bugbounty.wiki dan indeks gist payment bypass.
Payout: 7.500 dolar AS menurut sumber sekunder, antara lain Notebookcheck dan GamesRadar. Nominal itu tidak tampil pada fetch report HackerOne yang dibaca, jadi jangan kutip sebagai terbaca dari report asli.
Posisi penyerang: pemilik akun Steam biasa.
Aturan yang dilanggar: nominal top up yang dikreditkan ke Steam wallet wajib sama dengan nominal yang benar benar dibayar ke provider.
Bukti dampak: email akun mengandung pola amount100, field Amount=2000 diubah menjadi Amount2=000, lalu email dipecah untuk menyisipkan amount=100 sementara gabungan teks untuk hash tetap sama. Peneliti menyatakan cukup membayar 1 dolar AS lalu dana masuk ke Steam wallet.
Kenapa diterima: mekanisme dan dampak terbaca di report asli, severity dinaikkan program, payout dilaporkan banyak sumber sekunder.

## 3. Uber, writeup peneliti, Here’s how I could’ve ridden for free with Uber

URL: https://www.freecodecamp.org/news/how-anyone-could-have-used-uber-to-ride-for-free-36cdee5ea854/
Tanggal: report 22 Aug 2016, fixed 27 Aug 2016, rewarded 10 Sep 2016, writeup 26 Jan 2018.
Payout: 5.000 dolar AS menurut timeline writeup peneliti.
Posisi penyerang: pengguna Uber login biasa.
Aturan yang dilanggar: ride hanya boleh dibuat dan diselesaikan bila payment method valid, milik pengguna, dan berhasil ditagih.
Bukti dampak: request pembuatan ride memakai payment_method_id acak, server menerimanya, ride nyata di India selesai sesudah izin Uber dan peneliti tidak ditagih.
Kenapa diterima: Uber meminta bukti ride, memperbaiki dalam hitungan hari, lalu membayar.

## 4. Dua perusahaan gambling Inggris tidak disebut namanya, writeup peneliti, What if you could deposit money into your Betting account for free?

URL: https://mikey96.medium.com/what-if-you-could-deposit-money-into-your-betting-account-for-free-24f6690aff46
Tanggal: writeup 6 Apr 2021, updated 13 Sep 2021.
Payout: total sekitar 10.000 dolar AS dari dua perusahaan, bukan payout per perusahaan.
Posisi penyerang: pemilik akun betting sendiri yang bisa memulai deposit Skrill.
Aturan yang dilanggar: saldo deposit hanya boleh dikreditkan dari notifikasi pembayaran asli provider dengan signature yang tidak bisa dipalsukan penyerang.
Bukti dampak: statusUrl diarahkan ke server peneliti, secret word Skrill maksimal 10 karakter berhasil dipecahkan untuk dua perusahaan, notifikasi deposit palsu 25.000 GBP dengan signature valid membuat saldo akun menjadi 25.000 GBP.
Kenapa diterima: kedua perusahaan memperbaiki hampir segera dan memberi reward. Catatan batas: ini campuran business logic pembayaran, pemalsuan callback, dan secret lemah, bukan manipulasi harga murni.

## 5. Perusahaan browser service tidak disebut namanya, writeup peneliti, invitation stacking melewati kuota member

URL: https://infosecwriteups.com/1-program-4-business-logic-bugs-and-cashing-in-2300-299b42236993
Tanggal: writeup 17 Jan 2024.
Payout: 500 dolar AS untuk temuan ini menurut writeup.
Posisi penyerang: pemilik team plan yang sudah memakai 3 member termasuk paket.
Aturan yang dilanggar: kuota member dan biaya per user wajib dihitung termasuk undangan pending dan divalidasi ulang saat undangan diterima.
Bukti dampak: member count hanya naik saat undangan diterima, peneliti mengirim banyak undangan sebelum ada yang menerima lalu menerima semuanya, lebih dari 6 user masuk tanpa biaya.
Kenapa diterima: perusahaan mengakui, memperbaiki, dan membayar dalam 4 sampai 5 hari menurut writeup.

## 6. Perusahaan browser service tidak disebut namanya, writeup peneliti, akun tanpa plan bisa mengundang member lewat API

URL: https://infosecwriteups.com/1-program-4-business-logic-bugs-and-cashing-in-2300-299b42236993
Tanggal: writeup 17 Jan 2024.
Payout: 500 dolar AS untuk temuan ini menurut writeup.
Posisi penyerang: pengguna login tanpa plan aktif.
Aturan yang dilanggar: hanya workspace dengan plan aktif yang boleh mengundang member.
Bukti dampak: UI menyembunyikan fitur invite untuk akun tanpa plan, tetapi API invite menerima token akun tanpa plan dan undangan berhasil terkirim.
Kenapa diterima: dibayar 500 dolar AS menurut writeup. Catatan batas: temuan ini dekat ke access control, nilai business logicnya ada pada state plan yang tidak divalidasi di server.

## 7. Perusahaan browser service tidak disebut namanya, writeup peneliti, race condition membuat browser profile melebihi kuota

URL: https://infosecwriteups.com/1-program-4-business-logic-bugs-and-cashing-in-2300-299b42236993
Tanggal: writeup 17 Jan 2024.
Payout: 500 dolar AS untuk temuan ini menurut writeup.
Posisi penyerang: pemilik solo plan dengan batas 300 browser profile.
Aturan yang dilanggar: jumlah profile aktif tidak boleh melewati kuota plan.
Bukti dampak: dari 298 profile, request create profile paralel menghasilkan state akhir 306 profile dari batas 300.
Kenapa diterima: race terbukti pada hitungan akhir, bukan hanya banyak respons sukses, dan dibayar.

## 8. Semrush, HackerOne, An attacker can buy marketplace articles for negative quantity values

URL: https://hackerone.com/reports/771694
Tanggal: dilaporkan 10 Jan 2020, disclosed 2 Apr 2020.
Payout: bounty dibayar dua kali menurut timeline report, nominal tidak tampil pada fetch yang dibaca. Program bahkan meminta maaf karena pembayaran pertama belum penuh menurut programnya.
Posisi penyerang: pengguna Semrush login yang membeli artikel marketplace.
Aturan yang dilanggar: quantity item wajib bilangan positif dan total wajib dihitung dari harga server.
Bukti dampak: pesanan dua artikel senilai 110 dolar AS diubah menjadi quantity 4 dan minus 2 sehingga total menjadi 20 dolar AS, percobaan pembayaran kartu virtual membuktikan nominal rendah itu yang ditagih.
Kenapa diterima: tim mengonfirmasi dan memperbaiki hari yang sama, severity akhir High, bounty dibayar lalu ditambah.

## 9. Eternal, HackerOne, Add upto 10K rupees to a wallet by paying an arbitrary amount

URL: https://hackerone.com/reports/1408782
Tanggal: dilaporkan 24 Nov 2021, disclosed 23 Feb 2022.
Payout: 2.000 dolar AS, terbaca di report asli.
Posisi penyerang: pengguna login dengan wallet sendiri.
Aturan yang dilanggar: kredit wallet wajib sama dengan nominal yang benar benar dibayar dan cocok dengan order recharge.
Bukti dampak: judul report menyatakan wallet bisa diisi sampai 10.000 rupee dengan membayar nominal sembarang. Isi report tidak tampil penuh pada fetch yang dibaca, jadi mekanisme rinci tidak dikutip dari ringkasan sekunder.
Kenapa diterima: severity High 7.5, weakness Business Logic Errors, bounty 2.000 dolar AS terbaca di report asli.

## 10. Reverb.com, HackerOne, Items bought for free due to lacks of quantity controls

URL: https://hackerone.com/reports/357929
Tanggal: dilaporkan 26 May 2018, disclosed 31 Aug 2018.
Payout: bounty dibayar, peneliti berterima kasih atas bounty di timeline, nominal tidak tampil pada fetch yang dibaca.
Posisi penyerang: pembeli login dengan cart sendiri.
Aturan yang dilanggar: quantity nol atau negatif tidak boleh diproses menjadi penjualan satu item tanpa pembayaran.
Bukti dampak: respons add to cart diubah quantity menjadi 0, checkout dan place order selesai dengan kartu tes, peneliti menyatakan item terjual gratis.
Kenapa diterima: report ditriaged, resolved, dan peneliti mengonfirmasi perbaikan sesudah menerima bounty.

## 11. Eternal, HackerOne, Able to manipulate order amount by removing cancellation amount

URL: https://hackerone.com/reports/614523
Tanggal: dilaporkan 14 Jun 2019, rewarded 27 Jun 2019, disclosed 16 Aug 2019.
Payout: rewarded tanpa nominal terbuka di report asli. Indeks sekunder awpx menyebut 750 dolar AS, catat sebagai sumber sekunder saja.
Posisi penyerang: pelanggan login dengan pesanan dan riwayat cancellation charge sendiri.
Aturan yang dilanggar: cancellation amount wajib diambil dari data order server, bukan dari parameter client.
Bukti dampak: ringkasan program menyatakan cancellation_amount diubah menjadi 0 sehingga nominal bayar turun dan cancellation charge sebelumnya terhapus.
Kenapa diterima: ringkasan ditulis program sendiri, severity akhir High 7.5, timeline menunjukkan rewarded.

## 12. Reddit, HackerOne, Race condition leads to Inflation of coins when bought via Google Play Store

URL: https://hackerone.com/reports/801743
Tanggal: dilaporkan 21 Feb 2020, rewarded 4 Mar 2020, disclosed 27 Oct 2021.
Payout: 500 dolar AS, terbaca dari komentar staff di report asli.
Posisi penyerang: pengguna Reddit yang membeli paket 50 coins lewat aplikasi Android.
Aturan yang dilanggar: satu transaksi pembelian hanya boleh dikreditkan satu kali.
Bukti dampak: request verify_purchase yang sama dikirim 10 kali paralel dan 9 lolos, saldo coins naik berkali lipat dari pembelian satu paket.
Kenapa diterima: staff mengakui lock memcache mengalami TOCTOU, memperbaiki, dan menjelaskan nominal 500 dolar AS karena logging memungkinkan penyesuaian saldo.

## 13. Shopify, HackerOne, ability to install paid themes for free

URL: https://hackerone.com/reports/273557
Tanggal: dilaporkan 1 Oct 2017, disclosed 16 May 2018.
Payout: 1.000 dolar AS, terbaca dari komentar program di report asli.
Posisi penyerang: pengguna biasa yang login ke subdomain staging themes.
Aturan yang dilanggar: theme berbayar hanya boleh terinstal sesudah charge valid, dan lingkungan staging internal tidak boleh terbuka untuk publik.
Bukti dampak: peneliti memilih theme berbayar, menekan approve charge, dan theme terinstal tanpa pembayaran. Program mengakui siapa pun bisa mengunduh semua theme dari staging server gratis.
Kenapa diterima: program memperbaiki pembayaran dan menambah autentikasi karyawan, lalu membayar 1.000 dolar AS. Catatan batas: konteksnya staging, jadi jangan digeneralisasi sebagai checkout produksi.

## 14. Coinbase, HackerOne, Ethereum account balance manipulation

URL: https://hackerone.com/reports/300748
Tanggal: dilaporkan 27 Dec 2017, rewarded 26 Jan 2018, disclosed 21 Mar 2018.
Payout: rewarded tanpa nominal terbuka pada fetch yang dibaca.
Posisi penyerang: pemilik akun Coinbase yang mengirim ETH dari smart contract buatannya.
Aturan yang dilanggar: saldo hanya boleh dikreditkan bila transfer onchain benar benar berhasil dan final.
Bukti dampak: smart contract mengirim ke beberapa wallet Coinbase lalu transaksi internal terakhir sengaja gagal sehingga seluruh transaksi revert, tetapi kredit di Coinbase tidak ikut revert dan saldo bisa ditambah berulang lalu dicairkan.
Kenapa diterima: ringkasan Coinbase mengakui kredit bisa terjadi walau eksekusi contract gagal, fix dipasang dalam hitungan jam, timeline menunjukkan rewarded.

## 15. Cosmos, HackerOne, Race condition in faucet when using starport

URL: https://hackerone.com/reports/1438052
Tanggal: dilaporkan 30 Dec 2021, rewarded dan disclosed 26 Jul 2022.
Payout: 2.500 dolar AS untuk tiap satu dari dua peneliti, total 5.000 dolar AS, terbaca di timeline report asli.
Posisi penyerang: pengguna faucet dengan alamat sendiri.
Aturan yang dilanggar: saldo faucet per alamat tidak boleh melewati coins_max yang dikonfigurasi.
Bukti dampak: batas 11 token, request paralel 50 kali menghasilkan saldo akhir 30 token.
Kenapa diterima: program memvalidasi dari PR perbaikan, membayar dua peneliti, dan membuka report hari yang sama.

## 16. Automattic, HackerOne, Gaining unlimited bonus points on websites with WooCommerce Points and Rewards

URL: https://hackerone.com/reports/592803
Tanggal: tidak terbaca pada fetch report yang dibaca.
Payout: indeks sekunder awpx menyebut 150 dolar AS. Nominal dan status rewarded tidak tampil pada fetch report asli yang dibaca, jadi batas buktinya lebih lemah dari report lain di file ini.
Posisi penyerang: pelanggan toko WooCommerce yang memakai plugin Points and Rewards dan gateway Cash On Delivery.
Aturan yang dilanggar: poin hanya boleh diberikan sesudah pembayaran benar benar diterima, bukan saat order masuk status processing.
Bukti dampak: order Cash On Delivery langsung masuk processing sebelum uang diterima, plugin langsung menambah poin yang bisa dibelanjakan di order berikutnya, dan prosesnya bisa diulang.
Kenapa diterima: mekanisme dan kode penyebab terbaca di report asli. Klaim berbayarnya bertumpu pada indeks sekunder, bukan timeline report yang terfetch.

## 17. Uber, HackerOne, Lack of proper paymentProfileUUID validation allows any number of free rides

URL: https://hackerone.com/reports/574638
Tanggal: indeks gist payment bypass mencatat 18 Jul 2019. Tanggal itu tidak tampil pada fetch ringkasan report yang dibaca.
Payout: 1.500 dolar AS, terbaca dari ringkasan program di report asli.
Posisi penyerang: rider login dengan request ride sendiri.
Aturan yang dilanggar: ride hanya boleh berjalan dengan payment profile valid yang bisa ditagih, dan riwayat ride tidak boleh hilang dari rider dan driver.
Bukti dampak: tiga karakter acak ditambahkan ke paymentProfileUuid, ride hilang dari riwayat rider dan driver, rider tidak ditagih, driver tidak dibayar.
Kenapa diterima: program menyebut bounty 1.500 dolar AS lebih tinggi dari biasanya karena skenario fraudnya novel dan dampaknya ke driver.

## 18. Ecommerce tidak disebut namanya, writeup peneliti, Business Logic Vulnerabilities == $$$

URL: https://sagarsajeev.medium.com/business-logic-vulnerabilities-b4db2af08aaf
Tanggal: submitted dan accepted 28 Jul 2022, resolved dan bounty awarded 29 Jul 2022, writeup 29 Jul 2022.
Payout: 400 dolar AS plus kupon 200 dolar AS menurut writeup peneliti.
Posisi penyerang: pembeli login biasa.
Aturan yang dilanggar: diskon 15 persen hanya berlaku untuk cart 400 dolar AS ke atas dan wajib divalidasi ulang saat isi cart berubah.
Bukti dampak: cart dinaikkan sampai ambang 400 dolar AS sampai kupon otomatis terpasang, item lalu dikurangi sampai cart sekitar 120 dolar AS, kupon tetap valid, pembelian selesai dan invoice menunjukkan diskon tetap diterapkan.
Kenapa diterima: tim keamanan menilai High, memperbaiki, dan membayar dalam 24 jam menurut writeup.

## 19. Program publik Intigriti tidak disebut namanya, writeup peneliti, Security in Order, Logic in Chaos

URL: https://kh3dr.medium.com/security-in-order-logic-in-chaos-49da807fc622
Tanggal: writeup 3 Mar 2026. Tanggal report dan payout tidak terbaca dalam teks writeup.
Payout: bounty pertama peneliti, nominal hanya ada di screenshot writeup dan tidak terbaca sebagai teks.
Posisi penyerang: admin team sendiri pada aplikasi SaaS dengan plan per seat.
Aturan yang dilanggar: batas seat plan wajib divalidasi ulang saat undangan pending diterima dan sesudah downgrade plan.
Bukti dampak: undangan dikirim saat trial atau plan lebih tinggi, trial dibatalkan sampai turun ke Free plan satu seat, undangan lama tetap bisa diterima banyak akun sehingga team melewati batas satu seat.
Kenapa diterima: program menerima report sebagai Low karena aturan programnya mengklasifikasikan business logic revenue loss sebagai Low, dan peneliti menyatakan itu bounty pertamanya.

## Kandidat gugur yang jangan dihitung

Starbucks HackerOne 316789, gift card 300 dolar AS dibeli 0,01 dolar AS, ditutup Resolved tetapi program menyatakan asset tidak eligible for bounty. Dampak uang besar tidak otomatis dibayar bila asset di luar scope reward.
1Password Bugcrowd price manipulation, disclosed 2 Nov 2021, status Informational dan diterima sebagai business risk, bukan report berbayar.
lemlist HackerOne 1420697, paid plan bisa dipakai sesudah payment gagal dan subscription dibatalkan, tetapi programnya tidak membayar cash reward menurut policy yang terbaca.
Intigriti October 2026 Challenge kupon bergantian adalah lingkungan latihan yang memang rentan, bukan program berbayar.
Aditya Bhatt coupon race 20 kali adalah lab PortSwigger, bukan report program nyata.
HackerOne 220445 duplicate payouts bounty berstatus Hidden pada fetch yang dibaca, jadi status berbayarnya tidak terbukti dari bukti yang ada.

## Pola yang paling sering dibayar dari daftar ini

Server percaya nilai client menang bila state akhir uang terbukti berubah, contohnya Semrush total 110 menjadi 20 dolar AS, Eternal cancellation amount menjadi 0, dan Uber payment profile tidak valid tetap menjalankan ride.
Batas yang tidak divalidasi ulang menang bila perubahan state sesudahnya tidak menghapus manfaat, contohnya kupon ambang 400 dolar AS tetap hidup di cart 120 dolar AS, undangan pending tetap hidup sesudah downgrade, dan poin COD langsung bisa dibelanjakan sebelum uang diterima.
Race menang bila hitungan akhir melewati batas, contohnya Reddit 9 dari 10 request lolos, Cosmos saldo 30 dari batas 11, dan browser profile 306 dari batas 300.
Saldo dan callback menang besar bila uang keluar atau kredit masuk tanpa pasangan debitnya, contohnya Coinbase PayPal 10.000 dolar AS dan deposit betting palsu 25.000 GBP.
Batas penolakan paling jelas ada di scope reward dan policy program, bukan di besar dampak. Starbucks dan 1Password membuktikan dampak uang saja tidak cukup.
