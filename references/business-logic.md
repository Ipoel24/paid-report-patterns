# Business logic

Sumber awal kelas ini adalah halaman kelas dan lesson business logic di bugbounty.wiki. Kartu di bawah dibangun dari report asli dan writeup aslinya, bukan dari ringkasan lesson saja. Semua pola di file ini bisa diuji solo dengan satu akun sendiri atau sebagai tamu. Pola dua akun dan pola IDOR atau BOLA ada di file cadangan.

Hitungan unik terbukti berbayar kelas ini sesudah audit status bayar adalah 25 report persis, dengan 18 nominal jelas dan 7 nominal tersembunyi. Rinciannya 14 report unik terbukti berbayar yang sekarang ada di tiga kartu dan 11 report riset tambahan yang belum masuk kartu. Report WooCommerce muncul di kartu 2 dan kartu 3 tetapi dihitung satu kali. Delapan report kartu lain berstatus tidak terbukti bayar dari sumber yang dibaca, tetap dicantumkan sebagai bukti mekanisme saja, dan tidak ikut hitungan.

## Kartu 1. Server percaya nilai harga, jumlah, atau total dari client

Root cause: server memakai angka yang dikirim browser sebagai harga satuan, jumlah, poin, atau total, lalu tidak menghitung ulang dari katalognya sendiri. Varian tajamnya adalah nilai negatif, nol, pecahan, atau jumlah kursi pecahan yang dibulatkan ke atas untuk haknya tetapi dibulatkan ke bawah untuk harganya.

Posisi pihak yang menyerang: pembeli biasa, tamu checkout, atau pengguna login biasa dengan keranjang dan pesanan miliknya sendiri. Tidak perlu akun orang lain.

Batas keamanan yang ditembus: batas harga katalog dan batas saldo. Pesanan selesai dengan harga di bawah katalog, total berkurang karena item berjumlah negatif, atau saldo poin bertambah karena biaya negatif diperlakukan sebagai kredit.

Bentuk bukti yang dibayar: buktikan angka hasil manipulasi sampai ke titik yang wajib dihormati program. Bentuk kuatnya adalah pesanan selesai dan tertagih lebih murah, gateway pembayaran menerima nominal hasil manipulasi, saldo poin benar benar bertambah dan bisa ditukar, atau kursi bertambah dengan tagihan yang lebih kecil. Tangkapan layar harga berubah di tampilan saja lemah, karena triager akan menanyakan apakah penagihan aslinya ikut berubah.

Batas versi yang cuma dihargai rendah atau informasional: perubahan yang hanya terlihat di tampilan dan tidak sampai ke gateway, pesanan, atau saldo biasanya ditolak atau diminta bukti tambahan. Di report Acronis dan Krisp, keraguan pertama triager persis di titik itu. Report Adobe selesai dan severitynya High, tetapi program menyatakan tidak layak bounty, jadi pola ini tidak otomatis berbayar di semua program.

Nominal: 5 report terbukti berbayar dari 8 report kartu ini. Nominal jelas terbaca 2.000 dolar AS sampai 5.000 dolar AS. Tiga report terbukti dibayar dengan nominal tersembunyi. Tiga report lain tidak terbukti bayar dan hanya menjadi bukti mekanisme.

Report pendukung:

1. Program privat platform taruhan, status bayar nominal jelas 5.000 dolar AS. Writeup poin loyalitas negatif menjadi kredit. https://bugbounty.wiki/r/writeups-how-i-made-5-000-overnight-using-cybersecurity-skills-by-dreadpacket
2. Acronis, status bayar dibayar nominal tersembunyi. Harga produk diubah di request dan nominal di gateway ikut berubah, bounty ditransfer tanpa nominal terbuka. https://hackerone.com/reports/1403176
3. Semrush, status bayar dibayar nominal tersembunyi. Quantity artikel marketplace dibuat negatif sehingga pesanan 110 dolar AS menjadi total 20 dolar AS dan nominal rendah itu yang ditagih, bounty dibayar dua kali. https://hackerone.com/reports/771694
4. Eternal, status bayar nominal jelas 2.000 dolar AS. Wallet bisa diisi sampai 10.000 rupee dengan membayar nominal sembarang. https://hackerone.com/reports/1408782
5. Reverb, status bayar dibayar nominal tersembunyi. Quantity diubah menjadi 0 lalu checkout dan pesanan selesai sehingga item terjual gratis, peneliti berterima kasih atas bounty di timeline report. https://hackerone.com/reports/357929
6. Adobe, status bayar tidak terbukti, bukti mekanisme saja dan tidak ikut hitungan. Parameter checkout bisa diubah sehingga harga produk menjadi nilai sembarang, selesai tanpa bounty. https://hackerone.com/reports/218748
7. Upserve, status bayar tidak terbukti, bukti mekanisme saja dan tidak ikut hitungan. Item berjumlah negatif mengurangi total pesanan dan transaksi tertagih lebih murah. https://hackerone.com/reports/364843
8. Krisp, status bayar tidak terbukti, bukti mekanisme saja dan tidak ikut hitungan. Jumlah kursi pecahan menambah kursi lebih banyak daripada yang dibayar, terverifikasi sampai checkout oleh tim program. https://hackerone.com/reports/1446090

Checklist variant hunt:

- Cari field harga, amount, total, poin, diskon, ongkir, pajak, mata uang, dan jumlah di request keranjang, checkout, pembayaran, top up, refund, dan tambah kursi.
- Uji nilai lebih kecil, nol, negatif, pecahan, sangat besar, dan string angka yang tetap diterima server.
- Uji jumlah negatif, jumlah pecahan, dan pasangan item positif dengan item negatif dalam satu pesanan.
- Cocokkan identitas barang dengan harga barang lain, lalu lihat apakah server mengambil harga dari katalog atau dari body request.
- Selesaikan alur sampai pesanan, tagihan, saldo, atau hak akses berubah. Berhenti di respons sukses saja belum cukup.
- Buat kontrol normal dengan nilai sah, lalu bandingkan total, saldo, dan status pesanan.

## Kartu 2. Kupon, diskon, dan gift card bisa dipakai melebihi batasnya

Root cause: aturan sekali pakai atau batas penukaran tidak ditegakkan secara atomik di server. Pemeriksaan status dan pencatatan pemakaian berjalan terpisah, batas global tidak dicek di jalur pembayaran tertentu, kupon ambang belanja tidak divalidasi ulang saat isi cart turun, atau penukaran yang sama bisa diulang berurutan maupun bersamaan sampai diskon menumpuk.

Posisi pihak yang menyerang: pengguna login biasa dengan kupon, tawaran diskon, atau gift card miliknya sendiri, atau tamu checkout dengan kupon yang sah ia pegang. Tidak perlu akun kedua.

Batas keamanan yang ditembus: batas nilai promosi. Satu kupon menjadi banyak kupon, satu gift card menjadi kredit berkali lipat, atau tawaran diskon sekali pakai menjadi kapasitas bebas biaya yang jauh lebih besar.

Bentuk bukti yang dibayar: tunjukkan saldo, kredit, atau diskon akhir yang benar benar bertambah melebihi hak awal, dengan angka sebelum dan sesudah. Bentuk kuatnya adalah hitungan penukaran yang berhasil, total diskon yang menumpuk di pesanan, kredit akun yang naik berkali lipat, atau daftar diskon yang terpasang di akun. Klaim bisa diulang tanpa angka akhir lebih lemah.

Batas versi yang cuma dihargai rendah atau informasional: race yang hanya menambah sedikit penukaran dan hanya bisa dipicu sekali untuk kode yang sama pernah ditutup informasional oleh Stripe pada report kode promosi, walaupun pembuktian 25 penukaran membuat program meninjau ulang. Dampak kecil, sekali picu, dan mudah dibalikkan oleh logika antifraud menurunkan nilai. Di Reverb, program menyebut logika belakang layar kemungkinan menangkap transaksi di situs asli, tetapi report tetap dibayar.

Nominal: 5 report terbukti berbayar dari 6 report kartu ini. Nominal jelas terbaca dari 100 dolar AS sampai 5.000 dolar AS, ditambah satu kupon 200 dolar AS pada writeup ecommerce. Report Instacart dan Reverb dibayar dengan nominal tersembunyi. Satu report lain tidak terbukti bayar dan hanya menjadi bukti mekanisme.

Report pendukung:

1. Instacart, status bayar dibayar nominal tersembunyi. Kupon yang sama ditebus berkali kali dan diskonnya menumpuk, lalu bypass sesudah perbaikan pertama juga dilaporkan dan dibayar lagi. https://hackerone.com/reports/157996
2. Stripe, status bayar nominal jelas 5.000 dolar AS. Tawaran diskon biaya sekali pakai diterima 30 kali menjadi kapasitas bebas biaya 600.000 dolar AS. https://hackerone.com/reports/1849626
3. Reverb, status bayar dibayar nominal tersembunyi. Satu gift card 25 dolar AS ditebus 7 kali menjadi kredit 175 dolar AS. https://hackerone.com/reports/759247
4. Automattic untuk WooCommerce, status bayar nominal jelas 100 dolar AS. Kupon berbatas global 1 dipakai 4 kali lewat pesanan draft. https://www.baradika.web.id/blog/woocommerce-coupon-bypass-bounty
5. Ecommerce yang namanya tidak disebut, status bayar nominal jelas 400 dolar AS plus kupon 200 dolar AS. Cart dinaikkan sampai ambang 400 dolar AS sampai kupon diskon terpasang, item lalu dikurangi sampai cart sekitar 120 dolar AS, kupon tetap valid dan invoice menunjukkan diskon tetap diterapkan. https://sagarsajeev.medium.com/business-logic-vulnerabilities-b4db2af08aaf
6. Stripe, status bayar tidak terbukti, bukti mekanisme saja dan tidak ikut hitungan. Kode promosi bisa dipakai melebihi batas penukaran lewat permintaan bersamaan, awalnya informasional dan menjadi contoh batas rendah pola ini. https://hackerone.com/reports/1717650

Checklist variant hunt:

- Terapkan kupon yang sama dua kali berurutan, lalu dua kupon sah bergantian, lalu kupon yang sama di beberapa tab sebelum checkout.
- Kirim permintaan penukaran yang sama secara bersamaan dan hitung berapa yang berhasil, bukan hanya berapa yang terkirim.
- Buat pesanan draft atau keranjang tersimpan dengan kupon terpasang, habiskan batasnya lewat jalur normal, lalu bayar draft lama.
- Uji gift card, kredit toko, poin, referral, dan tawaran diskon dengan cara yang sama seperti kupon.
- Periksa apakah total diskon bisa melewati subtotal atau membuat total negatif.
- Sesudah perbaikan atau penolakan pertama, uji varian dua kode berbeda dan jalur pembayaran lain, karena perbaikan sering hanya menutup satu jalur.

## Kartu 3. State dan batas tidak divalidasi ulang di titik pakai

Root cause: pemeriksaan dilakukan di awal alur, lalu state berubah, tetapi server tidak memeriksa ulang saat hak dipakai. Bentuknya adalah varian barang diganti tanpa harga dihitung ulang, kupon di draft lama dibayar sesudah batas global habis, undangan pending diterima sesudah kuota member penuh atau plan turun ke batas seat yang lebih kecil, payment profile tidak valid tetap menjalankan ride, entitlement theme berbayar tidak ditegakkan saat instalasi, kuota workspace dicek sebelum hitungan diperbarui, biaya query negatif mengisi ulang ember rate limit, dan status trial hidup lagi sesudah pindah mode.

Posisi pihak yang menyerang: tamu dengan keranjang sendiri atau pengguna login biasa dengan akun, workspace, trial, dan pesanan miliknya sendiri. Tidak perlu akun kedua.

Batas keamanan yang ditembus: batas katalog, kuota paket, batas rate, dan batas trial. Barang mahal terkirim dengan harga barang murah, workspace melewati kuota paket gratis, query bisa jalan terus sesudah ember habis, atau fitur premium kembali tanpa pembayaran.

Bentuk bukti yang dibayar: tunjukkan state akhir yang melanggar aturan, bukan hanya request yang diterima. Bentuk kuatnya adalah pesanan selesai berisi barang mahal dengan total murah dan unit pengiriman barang mahal, hitungan workspace akhir melewati kuota, ember rate yang terisi ulang lalu query normal jalan lagi, atau fitur premium yang aktif lagi sesudah trial dibatalkan. Kontrol normal tanpa manipulasi membuat bukti jauh lebih bersih.

Batas versi yang cuma dihargai rendah atau informasional: melewati rate limit yang dampaknya dinilai denial of service pernah dinyatakan tidak layak bounty oleh Shopify walaupun bugnya diakui dan diperbaiki. Kuota yang hanya menambah sumber daya murah tanpa kerugian uang langsung juga cenderung rendah. Pola ini naik nilainya bila state akhir menyentuh uang, barang terkirim, atau akses premium yang seharusnya berbayar.

Nominal: 5 report terbukti berbayar dari 9 report kartu ini, dengan report WooCommerce yang sama juga ada di kartu 2 dan hanya dihitung satu kali di total unik kelas. Nominal jelas terbaca dari 100 dolar AS sampai 1.500 dolar AS. Satu report terbukti dibayar dengan nominal tersembunyi. Empat report lain tidak terbukti bayar dan hanya menjadi bukti mekanisme.

Report pendukung:

1. Automattic untuk WooCommerce, status bayar nominal jelas 100 dolar AS. Draft lama tetap bisa dibayar sesudah batas global kupon habis karena jalur pembayaran pesanan lama tidak mengecek batas global. Report ini juga mendukung kartu 2 dari sisi kuponnya dan dihitung satu kali di total unik kelas. https://www.baradika.web.id/blog/woocommerce-coupon-bypass-bounty
2. Perusahaan browser service yang namanya tidak disebut, status bayar nominal jelas 500 dolar AS. Invitation stacking mengirim banyak undangan sebelum ada yang menerima, lalu semuanya diterima sehingga lebih dari 6 user masuk team plan tanpa biaya tambahan. https://infosecwriteups.com/1-program-4-business-logic-bugs-and-cashing-in-2300-299b42236993
3. Program publik Intigriti yang namanya tidak disebut, status bayar dibayar nominal tersembunyi. Undangan dikirim saat trial atau plan lebih tinggi, plan turun ke Free dengan satu seat sesudah downgrade, undangan lama tetap bisa diterima banyak akun sehingga team melewati batas satu seat. https://kh3dr.medium.com/security-in-order-logic-in-chaos-49da807fc622
4. Uber, status bayar nominal jelas 1.500 dolar AS. Tiga karakter acak ditambahkan ke paymentProfileUuid, ride tetap jalan lalu hilang dari riwayat rider dan driver, rider tidak ditagih dan driver tidak dibayar. https://hackerone.com/reports/574638
5. Shopify, status bayar nominal jelas 1.000 dolar AS. Theme berbayar di subdomain staging themes terinstal tanpa pembayaran sesudah approve charge, konteksnya staging dan bukan checkout produksi. https://hackerone.com/reports/273557
6. Solidus, status bayar tidak terbukti, bukti mekanisme saja dan tidak ikut hitungan. Tamu mengganti varian barang di keranjang dan harga lama tidak dihitung ulang sampai pesanan selesai. https://bugbounty.wiki/r/solidus-incomplete-fix-for-ghsa-r9gh-7v7c-6g4j-guests-still-buy-any-variant-at
7. Shopify, status bayar tidak terbukti, bukti mekanisme saja dan tidak ikut hitungan. Biaya query negatif mengisi ulang ember rate limit GraphQL, diakui dan diperbaiki tetapi tidak layak bounty. https://hackerone.com/reports/481518
8. SingleStore, status bayar tidak terbukti, bukti mekanisme saja dan tidak ikut hitungan. Pengguna paket gratis melewati batas 5 workspace dengan permintaan pembuatan bersamaan. https://hackerone.com/reports/3226838
9. Doppler, status bayar tidak terbukti, bukti mekanisme saja dan tidak ikut hitungan. Trial premium hidup lagi sesudah dibatalkan, pindah ke mode gratis, lalu kembali ke mode berbayar, nominal tidak diceritakan. https://adityasunny06.medium.com/how-i-identified-a-revenue-loss-bug-in-dopplers-free-trial-system-b88919aa161f

Checklist variant hunt:

- Ubah barang, varian, paket, kursi, atau harga sesudah total dihitung, lalu selesaikan checkout dan periksa total akhir serta isi pengiriman.
- Simpan draft, keranjang, tautan pembayaran, atau tawaran lama, ubah state di belakangnya, lalu pakai lagi benda lama itu.
- Penuhi kuota sampai batas, lalu kirim permintaan pembuatan bersamaan dan hitung hasil akhirnya.
- Cari nilai biaya, kredit, atau hitungan yang bisa negatif dan mengisi ulang kuota atau ember rate.
- Batalkan trial atau langganan, pindah mode atau paket, lalu kembali dan periksa apakah hak premium hidup lagi tanpa pembayaran.
- Lewati langkah tengah alur dengan memanggil langkah akhir langsung, lalu periksa apakah server memeriksa langkah yang dilewati.
- Selalu buat kontrol normal pada build dan akun yang sama agar perbedaan state akhir tidak bisa dibantah.

## Perdalamatan 15 Des 2026

Riset tambahan ada di references/riset-business-logic-berbayar-2026-12-15.md dan references/riset-business-logic-negatif-2026-12-15.md. Tambahan berbayar 19 report dari 10 program bernama, 7 dari 19 di luar HackerOne dan bugbounty.wiki. Delapan dari 19 report itu sekarang masuk kartu 1 sampai 3 di file ini, sedangkan 11 sisanya tetap di file riset dan belum masuk kartu. Pembanding negatif 12 kasus kuat penuh sesudah pencarian lanjutan, target 10 sampai 15 tercapai.

Hitungan akhir kelas sesudah audit status bayar adalah 25 report unik terbukti berbayar persis, dengan 18 nominal jelas dan 7 nominal tersembunyi, plus 12 pembanding negatif. Rinciannya 14 report unik terbukti berbayar di tiga kartu, dengan WooCommerce dihitung satu kali walau muncul di dua kartu, ditambah 11 report riset tambahan yang belum masuk kartu. Delapan report kartu berstatus tidak terbukti bayar hanya menjadi bukti mekanisme dan tidak ikut hitungan. Pola yang menguat adalah saldo dan payout ganda, nominal pembayaran diubah di perjalanan ke provider, payment method tidak valid tetap membuat layanan jalan, kupon ambang tetap hidup sesudah cart turun, dan batas seat sesudah downgrade tidak ditegakkan.

Batas negatifnya harga sama antar mata uang bisa kebijakan bisnis, referral tanpa batas bisa by design, admin tepercaya bukan eskalasi, review manual sebelum fulfillment memutus dampak order harga nol, dan risiko bisnis yang diterima vendor berakhir informational. Bukti berbayar menuntut uang, saldo, kuota, atau layanan benar benar diperoleh, bukan cuma total tampil berubah.
