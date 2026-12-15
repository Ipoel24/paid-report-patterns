# Race condition

Kartu di file ini lolos syarat kuat. Tiap kartu dicek ke minimal 5 report asli dari minimal 3 program berbeda, minimal 1 berbayar dengan nominal jelas, dan minimal 3 report independen, sesuai aturan kartu di SKILL.md. Fondasi kelas ini 32 report berbayar nominal jelas dari 20 program bernama plus 2 program yang namanya tidak disebut di writeup penelitinya, dengan 14 pembanding negatif. Rincian lengkapnya ada di references/riset-race-condition-berbayar-2026-12-15.md dan references/riset-race-condition-negatif-2026-12-15.md.

Sumber kelas: https://bugbounty.wiki/class/race-condition

Syarat kuat pembuka. Race condition yang dibayar hampir selalu menunjukkan invarian yang runtuh dan bisa diukur, yaitu saldo atau kredit bertambah, limit terlampaui dengan objek nyata, verifikasi atau persetujuan menempel ke objek yang salah, file privileged berubah, atau memori proses privilegenya tinggi rusak. Request paralel yang hanya menghasilkan error, duplikat kosmetik, atau limit plan tanpa uang data dan privilegenya adalah sinyal awal yang sering ditutup kebijakan. Bila hasil akhirnya auth bypass, access control, atau memory corruption tetapi mekanisme utamanya balapan, reportnya tetap di file ini dan silangnya disebut.

## Kartu 1. Nilai sekali pakai dipakai berulang karena cek dan penandaan tidak atomik

Bukti: 8 report, 8 program. Stripe, Cosmos, Helium, Reddit, InnoGames, Bugcrowd yang namanya tidak disebut, Facebook, dan Mega. Nominal jelas yang terbaca 250 dolar AS pada Helium sampai 7.500 dolar AS, dan terpisah satu report 250 euro pada Mega.

Report yang dibaca:

1. Facebook kupon iklan, 7.500 dolar AS. Beberapa kupon single use ditumpuk ke satu akun iklan. https://www.josipfranjkovic.com/blog/race-conditions-on-web
2. Stripe fee discount, 5.000 dolar AS. Penerimaan tawaran berulang dan sesudah fix pertama masih lolos 23 dari 30 race. https://hackerone.com/reports/1849626
3. Cosmos faucet Starport, 5.000 dolar AS. Request paralel melewati batas kredit per penerima. https://hackerone.com/reports/1438052
4. InnoGames aktivasi email, 2.000 dolar AS. Token aktivasi dirace menjadi diamond tanpa batas. https://hackerone.com/reports/509629
5. Bugcrowd gift card Yunani, 650 dolar AS. Satu gift card diterapkan ke dua akun dalam 90 persen percobaan. https://kallenosf.com/blog/2024/bug-bounty/
6. Reddit verifikasi Google Play, 500 dolar AS. Satu pembelian koin dikreditkan berkali kali. https://hackerone.com/reports/801743
7. Helium data credits, 250 dolar AS. Transfer antar organisasi sendiri menciptakan kredit ekstra. https://hackerone.com/reports/974892
8. Mega kupon dan premium, 250 euro. Kupon dipakai ulang dan pembelian premium paralel menambah masa premium. https://www.josipfranjkovic.com/blog/race-conditions-on-web

Root cause: server membaca saldo, sisa kuota, atau status belum terpakai, lalu menulis hasil sebagai langkah terpisah tanpa lock, transaksi atomik, atau idempotency key yang ditegakkan di database.

Posisi penyerang: pemilik akun biasa, pemegang kupon atau gift card sah, peminta faucet, dan pemilik dua akun atau organisasi sendiri.

Batas keamanan yang ditembus: konservasi nilai. Satu unit nilai yang seharusnya habis sekali berubah menjadi banyak unit.

Bentuk bukti yang dibayar: saldo sebelum dan sesudah yang berlipat, jumlah request yang lolos dari total percobaan, dan pengulangan prosesnya. Stripe dibayar sesudah retest membuktikan race masih hidup sesudah fix pertama.

Batas versi yang cuma dihargai rendah atau informasional: promotion code Stripe yang hanya bisa dirace sekali untuk kode yang sama berakhir Informative, gift card sandbox yang dibalik logika belakang layar diturunkan nilainya, dan Starbucks direct tanpa program bounty tidak dibayar walau saldonya naik.

Daftar cek varian:

1. Uji redeem kupon, gift card, voucher, dan kredit dengan request identik paralel.
2. Uji redeem yang sama dari dua akun sendiri untuk melihat penandaan lintas akun.
3. Uji transfer saldo antar akun atau organisasi sendiri dengan jumlah penuh.
4. Uji verifikasi pembelian dan callback pembayaran dengan token transaksi yang sama.
5. Uji faucet, bonus aktivasi, dan klaim harian pada batas maksimumnya.
6. Catat berapa request lolos dari berapa percobaan dan apakah prosesnya bisa diulang.

## Kartu 2. Limit kuota dan klaim unik dilewati request paralel

Bukti: 8 report, 7 program. Tools for Humanity, Shopify, HackerOne, Keybase, Chaturbate, Judge.me, dan Figma. Nominal jelas yang terbaca 100 dolar AS sampai 3.000 dolar AS.

Report yang dibaca:

1. Tools for Humanity World ID, 3.000 dolar AS. Batas verifikasi per nullifier dilewati request paralel. https://hackerone.com/reports/2110030
2. HackerOne grup CTF, 500 dolar AS. Satu pengguna bergabung berkali kali ke grup yang sama. https://hackerone.com/reports/1540969
3. Shopify lokasi toko, 500 dolar AS. Jumlah lokasi melewati limit plan. https://hackerone.com/reports/413759
4. Keybase registrasi undangan, 350 dolar AS. Satu undangan mendaftarkan banyak pengguna. https://hackerone.com/reports/148609
5. Keybase limit undangan, 350 dolar AS. Undangan terkirim melewati limit per pengguna. https://hackerone.com/reports/115007
6. Judge.me follower, 250 dolar AS. Follow dirace menjadi follower palsu. https://hackerone.com/reports/1566017
7. Figma love react, 150 dolar AS. Satu pengguna menghapus banyak like. https://hackerone.com/reports/996141
8. Chaturbate subdomain, 100 dolar AS. Limit 5 subdomain whitelabel dilewati. https://hackerone.com/reports/395351

Root cause: jumlah objek atau keunikan klaim dicek di aplikasi lalu objek dibuat sebagai langkah terpisah, tanpa constraint unik atau lock yang membuat cek dan buat menjadi satu operasi.

Posisi penyerang: pengguna biasa, pemegang undangan, pemilik toko, dan pengguna fitur sosial.

Batas keamanan yang ditembus: kuota plan, keanggotaan unik, gerbang registrasi, dan integritas counter publik.

Bentuk bukti yang dibayar: objek nyata melewati angka limit, anggota duplikat tampil ke pemilik grup, atau counter berubah melewati hak satu pengguna. Tools for Humanity dibayar high karena batasnya menjaga satu manusia satu verifikasi.

Batas versi yang cuma dihargai rendah atau informasional: kebijakan Shopify, FetLife, HubSpot, Basecamp, Matomo, Airtable, Privy, Mattermost, dan Netflix menutup race limit plan, counter, dan profil tanpa uang data sensitif atau privilegenya. WakaTime organisasi nama sama ditutup Not Applicable karena unik label saja bukan kerentanan.

Daftar cek varian:

1. Buat objek sampai satu di bawah limit lalu kirim pembuatan paralel.
2. Uji klaim unik seperti username, nama organisasi, slug, dan kode undangan.
3. Uji join grup, follow, like, vote, dan react dengan request identik paralel.
4. Uji undangan dari sisi kirim dan sisi registrasi, keduanya bisa balapan terpisah.
5. Baca kebijakan program soal soft limit dan known issue sebelum membangun PoC.
6. Tunjukkan dampak lanjutan objek berlebih, bukan hanya angkanya.

## Kartu 3. Verifikasi dan persetujuan tidak terikat objek yang diverifikasi

Bukti: 6 report, 5 program. Google Android, Google Cloud Build, Shopify, InnoGames, dan Keybase. Nominal jelas yang terbaca 350 dolar AS sampai 70.000 dolar AS.

Report yang dibaca:

1. Google Android Pixel, 70.000 dolar AS. Dismiss layar PUK menutup layar kunci yang salah. https://slf.fish/mirror/23q2/pixelscreen.pdf
2. Google Cloud Build, 30.000 dolar AS. Persetujuan maintainer menjalankan commit yang didorong sesudah persetujuan. https://adnanthekhan.com/posts/cloud-build-toctou/
3. Shopify email partner, 15.250 dolar AS. Email karyawan terkonfirmasi ke akun partner penyerang. https://hackerone.com/reports/300305
4. Shopify tema berbayar, 2.000 dolar AS. Publish dikirim pada jendela instalasi sebelum entitlement ditegakkan. https://hackerone.com/reports/953083
5. InnoGames aktivasi email, 2.000 dolar AS. Bonus aktivasi diberikan berkali kali dari token yang sama. https://hackerone.com/reports/509629
6. Keybase registrasi undangan, 350 dolar AS. Satu undangan dipakai banyak registrasi paralel. https://hackerone.com/reports/148609

Root cause: aksi verifikasi, persetujuan, atau publish menyebut target secara longgar seperti layar saat ini, head terbaru, email yang sedang berubah, atau objek yang masih provisioning, tanpa mengikat aksi ke identitas dan versi yang sudah dicek.

Posisi penyerang: pihak dengan akses fisik dan SIM sendiri, kontributor pull request, pemilik akun partner, pengguna toko, dan pemegang undangan.

Batas keamanan yang ditembus: kunci perangkat, review maintainer, kepemilikan email, entitlement berbayar, dan gerbang registrasi. Silangnya auth bypass dan access control, inti tembusnya balapan status.

Bentuk bukti yang dibayar: objek yang disetujui dan objek yang jalan ditunjukkan beda, misalnya commit sebelum dan sesudah komentar, layar yang dimaksud dan layar yang tertutup, atau tema yang belum dibeli tetapi terpublish dan bisa diunduh.

Batas versi yang cuma dihargai rendah atau informasional: verifikasi yang hanya mengubah label tampilan tanpa membuka akses, persetujuan yang tetap terikat hash atau versi, dan jendela provisioning yang tidak memberi file atau privilegenya.

Daftar cek varian:

1. Petakan aksi yang menyebut objek saat ini, terbaru, atau aktif tanpa ID dan versi.
2. Ubah nilai yang diverifikasi di antara permintaan verifikasi dan konfirmasi.
3. Dorong commit, file, atau konfigurasi baru sesudah persetujuan maintainer.
4. Ambil ID objek dari respons antara saat provisioning lalu panggil aksi privilegenya.
5. Uji token aktivasi dan undangan paralel sebelum penanda terpakai tercatat.
6. Tulis pasangan objek yang dicek dan objek yang benar benar dipakai.

## Kartu 4. TOCTOU file, symlink, dan izin pada library dan updater

Bukti: 6 report, 4 program. Microsoft, Internet Bug Bounty, PlayStation, dan Google Chrome, dengan Internet Bug Bounty menyumbang 3 report. Nominal jelas yang terbaca 2.000 dolar AS sampai 10.000 dolar AS.

Report yang dibaca:

1. PlayStation socket IPv6, 10.000 dolar AS. Missing locks menjadi primitif baca tulis kernel. https://hackerone.com/reports/826026
2. Microsoft Windows Admin Center, 5.000 dolar AS. DLL disalin sesudah validasi signature dan sebelum updater load. https://cymulate.com/blog/cve-2025-64669-windows-admin-center/
3. Internet Bug Bounty Rust remove_dir_all, 4.000 dolar AS. Subdirektori ditukar symlink di antara cek dan hapus. https://hackerone.com/reports/1520931
4. Internet Bug Bounty curl fopen, 2.480 dolar AS. Race pembukaan file pada libcurl. https://hackerone.com/reports/2078571
5. Google Chrome V8 signature race, 5.000 dolar AS. Signature diperiksa lalu dimodifikasi bersamaan. https://issues.chromium.org/issues/349529650
6. Internet Bug Bounty Adobe Flash, 2.000 dolar AS. Worker dan main thread balapan lifecycle objek COM. https://hackerone.com/reports/119657

Root cause: path, file, atau struktur diperiksa berdasarkan nama atau keadaan sesaat, lalu dipakai lagi tanpa handle yang terikat, lock, atau validasi ulang pada objek yang sama.

Posisi penyerang: pengguna lokal standar, pihak yang bisa menukar isi direktori bersama, konten web dengan worker, dan aplikasi multithread pemakai library.

Batas keamanan yang ditembus: pohon direktori yang boleh dihapus, DLL yang boleh dimuat proses SYSTEM, file aplikasi, sandbox, dan memori kernel. Silangnya privilege escalation dan memory corruption, inti tembusnya cek lalu pakai yang balapan.

Bentuk bukti yang dibayar: file penanda di luar pohon yang dimaksud, DLL penyerang jalan sebagai SYSTEM, atau primitif memori yang ditunjukkan, bukan sekadar jendela race di kode.

Batas versi yang cuma dihargai rendah atau informasional: TOCTOU yang butuh penyerang sudah bisa menulis direktori privilegenya yang sama, symlink di direktori per pengguna sendiri tanpa proses privilegenya, dan race library tanpa aplikasi pemakai yang menyeberangi batas.

Daftar cek varian:

1. Cari cek keberadaan, symlink, izin, dan signature yang diikuti buka file berdasarkan path.
2. Tukar file atau direktori menjadi symlink di antara cek dan pakai.
3. Uji updater dan installer yang memvalidasi di proses satu lalu menjalankan di proses lain.
4. Periksa fungsi library standar yang menghapus, mengekstrak, atau membuka path dari pengguna.
5. Uji worker thread yang mengubah struktur saat main thread memeriksanya.
6. Tunjukkan proses privilegenya dan file atau memori yang benar benar berubah.

## Kartu 5. State bersama native tanpa locking menjadi korupsi memori

Bukti: 8 report, 3 program. PlayStation, Google Chrome, dan Internet Bug Bounty, dengan Chrome menyumbang 4 report, PlayStation 2 report, dan Internet Bug Bounty 2 report. Nominal jelas yang terbaca 480 dolar AS sampai 10.000 dolar AS.

Report yang dibaca:

1. PlayStation socket IPv6, 10.000 dolar AS. Struktur dibebaskan saat masih diproses. https://hackerone.com/reports/826026
2. PlayStation syscall path, 10.000 dolar AS. Pointer stack kernel dibebaskan waiter lain. https://hackerone.com/reports/2900606
3. Google Chrome V8, 5.000 dolar AS. Concurrent modification melewati pemeriksaan signature. https://issues.chromium.org/issues/349529650
4. Google Chrome organize tabs, 3.000 dolar AS. Penutupan tab balapan organisasi tab menjadi use after free. https://issues.chromium.org/issues/325293263
5. Internet Bug Bounty Adobe Flash, 2.000 dolar AS. Inisialisasi ganda dan uninisialisasi balapan antar thread. https://hackerone.com/reports/119657
6. Google Chrome Dawn, 2.000 dolar AS. Error handling tanpa device lock menjadi heap use after free GPU. https://issues.chromium.org/issues/354748063
7. Google Chrome overlay observer, 2.000 dolar AS. Free dan use provider overlay antar thread. https://issues.chromium.org/issues/354824998
8. Internet Bug Bounty curl resolver, 480 dolar AS. Buffer global siglongjmp tanpa mutex. https://hackerone.com/reports/1990421

Root cause: dua thread atau proses mengubah lifecycle, hitungan referensi, atau buffer bersama tanpa lock, urutan wakeup yang aman, atau kepemilikan yang jelas.

Posisi penyerang: pengguna lokal, konten web, halaman media, dan aplikasi multithread pemakai library.

Batas keamanan yang ditembus: memori kernel, sandbox browser, proses GPU, dan integritas proses aplikasi. Silangnya memory corruption dan privilege escalation, inti tembusnya ketiadaan sinkronisasi.

Bentuk bukti yang dibayar: stack trace ASan, primitif baca tulis, atau analisis root cause yang menunjukkan thread mana membebaskan dan thread mana memakai. Chrome tetap membayar beberapa report walau PoC stabil sulit karena race.

Batas versi yang cuma dihargai rendah atau informasional: crash sendiri tanpa proses privilegenya, race yang hanya bisa dipicu konfigurasi langka, dan deadlock tanpa korupsi atau akses yang ditembus.

Daftar cek varian:

1. Petakan callback yang bisa jalan sesudah objek pemiliknya dibebaskan.
2. Uji tutup, batal, dan hapus bersamaan dengan operasi yang sedang berjalan.
3. Periksa hitungan referensi yang diubah dari worker dan main thread.
4. Cari buffer global dan state resolver yang dipakai multithread tanpa mutex.
5. Ulangi pemicuan dengan timing bervariasi dan catat tingkat keberhasilannya.
6. Tulis urutan thread yang membebaskan dan memakai secara eksplisit.

## Kartu 6. Pembayaran capture void dan transfer tidak idempotent

Bukti: 6 report, 6 program. Stripe, Bugcrowd yang namanya tidak disebut, Reddit, Helium, Mega, dan YesWeHack yang namanya tidak disebut. Nominal jelas yang terbaca 200 euro sampai 5.000 dolar AS.

Report yang dibaca:

1. Stripe fee discount, 5.000 dolar AS. Kredit fee diterima berulang dan tetap bisa dirace sesudah fix pertama. https://hackerone.com/reports/1849626
2. Bugcrowd gift card Yunani, 650 dolar AS. Gift card yang sama diterapkan ke dua akun. https://kallenosf.com/blog/2024/bug-bounty/
3. Reddit pembelian koin, 500 dolar AS. Verifikasi transaksi yang sama dikreditkan berkali kali. https://hackerone.com/reports/801743
4. Helium data credits, 250 dolar AS. Transfer paralel menciptakan kredit ekstra. https://hackerone.com/reports/974892
5. Mega pembelian premium, 250 euro. Pembelian paralel menambah masa premium sampai saldo negatif. https://www.josipfranjkovic.com/blog/race-conditions-on-web
6. YesWeHack payment gateway, 200 euro. Enam capture lolos untuk item yang sama dan void ikut berlipat. https://www.jojinjohn.me/writeups

Root cause: operasi uang memeriksa keadaan transaksi lalu mencatat hasil tanpa idempotency key, constraint unik transaksi, atau transaksi database yang mengikat cek dan catat.

Posisi penyerang: pemilik akun pembayaran, pembeli sah satu kali, pemilik dua organisasi, dan pengguna API gateway.

Batas keamanan yang ditembus: authorized amount, saldo pengirim, dan penandaan transaksi sudah diproses.

Bentuk bukti yang dibayar: invarian uang yang runtuh dalam angka, misalnya capture 180 euro untuk item 30 euro, saldo koin berlipat dari satu pembelian, atau kredit penerima bertambah tanpa pengurangan yang setara.

Batas versi yang cuma dihargai rendah atau informasional: duplikat yang otomatis dibalik ledger, race yang hanya bisa dipicu sekali per kode, dan sandbox tanpa jalan ke transaksi asli.

Daftar cek varian:

1. Uji capture, void, refund, dan withdraw paralel untuk transaksi yang sama.
2. Uji callback dan verifikasi pembayaran dengan token transaksi yang sama.
3. Uji transfer penuh antar akun sendiri dan periksa kedua sisi saldo.
4. Uji pembelian premium, kredit, dan mata uang game dengan request identik paralel.
5. Hitung invarian akhirnya, bukan hanya jumlah respons sukses.
6. Periksa apakah ledger membalik duplikat dan apakah pembalikan itu terbukti.

## Pola cadangan

Pola counter kosmetik sendirian, lemah. Bukti Judge.me follower 250 dolar AS dan Figma love react 150 dolar AS memang dibayar, tetapi kebijakan FetLife, pixiv, dan Netflix menunjukkan counter dan profil tanpa uang data atau privilegenya sering ditutup. Hanya hidup bila metriknya membuka akses, uang, atau keputusan privilegenya.

Pola unik nama dan label duplikat, lemah. WakaTime organisasi nama sama ditutup Not Applicable. Klaim unik hanya kuat bila membuka registrasi, keanggotaan, atau objek yang memberi akses seperti Keybase dan grup CTF.

Pola deadlock dan lock tertahan, lemah. Xen deadlock 2.162 dolar AS tersaring dari daftar inti karena bukan cek lalu pakai yang balapan. Deadlock butuh dampak lintas tenant atau host yang jelas sebelum jadi kartu.

Pola double spend protokol crypto, belum dinilai di file ini. Across dan Spark tersaring karena wilayah crypto dikerjakan peneliti lain sesi ini dan mekanisme Across utamanya inkonsistensi state, bukan timing race murni.

## Batas negatif yang mengikat semua kartu

Empat belas pembanding negatif diringkas di file riset negatif. Batas berulangnya limit plan dan counter tanpa uang data sensitif atau privilegenya ditutup sebelas kebijakan program, race yang hanya bisa dipicu sekali per kode dinilai terbatas, unik label tanpa dampak lanjutan bukan kerentanan, dan bukti saldo naik tanpa program bounty yang jelas tidak dibayar. Kartu kuat di file ini semuanya melewati batas itu dengan nilai yang berlipat, akses yang terbuka, file atau memori privilegenya yang berubah, atau invarian uang yang runtuh dalam angka.

## Ringkasan hitungan kelas

32 report berbayar nominal jelas, 20 program bernama plus 2 program yang namanya tidak disebut di writeup penelitinya, HackerOne 21, Google VRP 6, direct program 2, Bugcrowd 1, YesWeHack 1, Microsoft MSRC 1, Intigriti 0. Pembanding negatif 14 kasus, 3 kasus report individual atau keputusan direct dan 11 kasus kebijakan program. Kartu kuat 6, tiap kartu minimal 5 report, minimal 3 program, minimal 3 report independen, dan minimal 1 berbayar nominal jelas. Pola cadangan 4, semuanya ditandai lemah atau belum dinilai.
