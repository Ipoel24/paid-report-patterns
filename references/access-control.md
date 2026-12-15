# Access control

Kartu di file ini lolos syarat kuat. Tiap kartu dicek ke minimal 5 report asli dari minimal 3 program berbeda, minimal 1 berbayar dengan nominal jelas, rentang nominal dicatat, dan URL report dicantumkan. Pola dua akun dan pola IDOR atau BOLA tidak masuk file ini. Pola itu ada di file cadangan.

Sumber kelas: https://bugbounty.wiki/class/access-control dan lessonnya https://bugbounty.wiki/lessons/access-control

## Kartu 1. Endpoint sensitif bisa dicapai anonim atau orang luar karena cek auth hilang atau hanya di lapisan luar

Bukti: 6 report, 6 program. Shopify, Google, Snapchat, CIRCL Lookyloo, NASA, GeoServer. Nominal jelas yang terbaca 3.100 dolar AS sampai 15.000 dolar AS. Report NASA dinyatakan tanpa bounty tunai. Report Lookyloo dan GeoServer tidak menyebut nominal di sumber yang dibaca.

Report yang dibaca:

1. Shopify Checkout Blocks, 3.100 dolar AS. Rute staff dilindungi aturan edge berbasis awalan URL, lalu handler yang sama menjawab anonim lewat URL data framework. https://bugbounty.wiki/r/shopify-unauthenticated-access-to-checkout-blocks-employee-only-endpoints-expo
2. Google panel admin internal, 13.337 dolar AS. Panel internal menerima submit login kosong dan bisa dicapai lewat proxy yang dipercaya jaringan internal. https://bugbounty.wiki/r/google-bypassing-googles-authentication-to-access-their-internal-admin-panels
3. Snapchat Jenkins produksi, 15.000 dolar AS. Instance publik menerima login akun Google mana pun tanpa cek keanggotaan organisasi, lalu membuka token dan konsol script. https://bugbounty.wiki/r/snapchat-open-prod-jenkins-instance
4. CIRCL Lookyloo, nominal tidak disebut. Handler pembuat capture privat tidak mengecek sesi, kepemilikan, maupun status privat yang sudah ada, lalu menerbitkan seed akses ke pemegang UUID. https://bugbounty.wiki/r/writeups-an-unauthenticated-admin-route-in-lookyloo-exposed-every-private-captu
5. NASA GeoServer, tanpa bounty tunai. Konsol admin dan operasi discovery meminta auth, tetapi operasi pengambil data dan skema menjawab anonim. https://bugbounty.wiki/r/writeups-how-i-pulled-1-14-million-records-from-a-nasa-server-without-any-login
6. GeoServer OGC API Styles, nominal tidak disebut. Operasi ubah dan hapus style berjalan anonim, padahal operasi setara di REST API khusus admin. https://bugbounty.wiki/r/geoserver-geoserver-geoserver-two-chained-flaws-unauthenticated-style-planting-stored-xss

Root cause: cek identitas atau keanggotaan tidak ada di handler yang melakukan aksi, atau cek hanya hidup di aturan URL, nama path, jaringan, dan penyedia login. Handler percaya begitu request sampai kepadanya. Varian pentingnya adalah representasi URL kedua, operasi sibling yang lupa dikunci, dan login pihak ketiga yang membuktikan identitas tanpa membuktikan keanggotaan.

Posisi penyerang: anonim dari internet, atau orang luar dengan akun publik biasa. Satu satunya prasyarat tambahan yang muncul di bukti adalah identifier yang memang beredar seperti UUID capture, build id publik, atau alamat host yang bisa ditemukan.

Batas keamanan yang ditembus: dari publik ke konsol staff, data merchant, panel admin internal, capture privat, data pengguna beserta koordinat, dan aksi ubah konfigurasi.

Bentuk bukti yang dibayar: kontrol negatif dan positif dalam satu rangkaian. Rute langsung menolak, rute alternatif menjawab 200 tanpa cookie. Rute pembanding yang mengecek sesi sendiri tetap menolak. Skala dibuktikan dari total yang dilaporkan server atau halaman terakhir, bukan dengan mengunduh semua data. Untuk panel admin, bukti berhenti di tampilan panel dan tidak mengutak atik aksi operasional.

Batas versi yang cuma dihargai rendah atau informasional: data yang memang publik, identifier yang benar benar rahasia dan tidak beredar, host staging tanpa data produksi dan tanpa tanda niat dikunci, serta halaman login yang terbuka tanpa data atau aksi di baliknya. Tanda niat dikunci yang menguatkan report adalah 401 atau redirect login di rute langsung, data produksi yang sama terkunci, dan operasi sibling yang meminta auth.

Daftar cek varian:

1. Petakan awalan internal, admin, dan api internal, lalu cari representasi URL kedua dari framework yang sama.
2. Enumerasi operasi dalam satu layanan, bukan hanya URL. Operasi discovery terkunci tidak membuktikan operasi data terkunci.
3. Uji handler yang menerbitkan token, seed, link, atau kredensial. Penerbitan kredensial adalah aksi sensitif walau datanya belum dibaca.
4. Uji login pihak ketiga dengan akun luar organisasi. Identitas valid bukan keanggotaan valid.
5. Bandingkan host produksi, staging, dan host lama. Catat bukti niat dikunci di tiap host.
6. Ambil build id atau identifier publik dari halaman publik saat runtime, jangan pakai nilai lama yang bisa memberi 404 palsu.

## Kartu 2. Jalur sibling atau jalur alternatif melewati cek yang ada di jalur utama

Bukti: 6 report, 5 program. GitHub, Solidus, django CMS, Jenkins, HackerOne. Nominal jelas yang terbaca 10.000 dolar AS sampai 25.000 dolar AS.

Report yang dibaca:

1. GitHub fork collaboration, 20.000 dolar AS dan 10.000 dolar AS untuk dua bug terkait. Pembuatan pull request menolak pemberian akses tulis, tetapi pengeditan lewat REST dan GraphQL menerima perubahan yang sama. https://bugbounty.wiki/r/github-messing-with-github-s-fork-collaboration-for-fun-and-profit
2. GitHub pull request inputs, 25.000 dolar AS. Pembuatan menolak base berupa commit hash, pengeditan menerimanya, lalu workflow tepercaya berjalan dengan secret repo induk. https://bugbounty.wiki/r/github-stealing-arbitrary-github-actions-secrets
3. Solidus solidus_admin, nominal tidak jelas di sumber yang dibaca. Admin lama dan API membuang field password tanpa izin khusus, aksi simpan alamat di admin baru menerimanya. https://bugbounty.wiki/r/solidus-ghsa-rw5f-incomplete-fix-solidus-admin-address-save-lets-user-managers
4. django CMS, nominal tidak disebut. Form edit melindungi flag superuser, endpoint ganti password terpisah tetap bisa dipakai admin delegasi terhadap superuser. https://bugbounty.wiki/r/django-cms-django-cms-delegated-django-cms-administrators-can-take-over-superuser-accounts
5. Jenkins MCP Server Plugin, nominal tidak disebut. Tool getQueueItem tidak mengecek izin Item Read yang seharusnya membatasi detail antrean job. https://bugbounty.wiki/r/jenkins-missing-permission-check-in-mcp-server-plugin-security-3906
6. HackerOne export zip, 12.500 dolar AS. Lampiran yang sudah dicabut dari thread tetap ikut terpaket di arsip export. https://bugbounty.wiki/r/security-internal-attachments-can-be-exported-via-export-as-zip-feature

Root cause: satu keputusan akses diimplementasikan berkali kali di permukaan berbeda dan salinannya menyimpang. Permukaan itu bisa create lawan edit, UI lawan REST lawan GraphQL, admin lama lawan admin baru, form lawan endpoint aksi, tampilan thread lawan export, dan tool MCP lawan UI utama. Cek yang benar di satu jalur memberi rasa aman palsu.

Posisi penyerang: satu akun biasa atau satu akun staff sempit. Bukti bisa dibangun di objek milik sendiri atau objek uji, karena yang dibandingkan adalah perilaku dua jalur terhadap aturan yang sama.

Batas keamanan yang ditembus: pemberian akses tulis ke branch orang lain, secret repo induk, password admin, akun superuser, detail job tanpa izin baca, dan lampiran internal yang sudah dicabut.

Bentuk bukti yang dibayar: pasangan kontrol dan serangan dengan input yang sama. Jalur utama menolak atau membuang field berbahaya, jalur sibling menerima dan dampaknya terbaca kembali. Contoh kuatnya adalah password benar benar berubah dan login baru berhasil, akses tulis benar benar bisa dipakai, dan arsip benar benar berisi file yang sudah dicabut.

Batas versi yang cuma dihargai rendah atau informasional: perbedaan redaksi tanpa data sensitif, field tambahan yang diterima tetapi tidak disimpan, metadata yang berubah tanpa mengubah izin nyata, dan export yang hanya berisi data yang memang boleh dilihat peminta. Perbedaan perilaku saja belum cukup. Harus ada hasil akhir yang melintasi batas.

Daftar cek varian:

1. Untuk tiap aksi sensitif, daftar semua permukaan yang bisa melakukannya. UI, REST, GraphQL, MCP, CLI, export, dan admin baru.
2. Uji create lawan edit dan edit lawan delete. Validasi sering hanya dipasang saat pembuatan.
3. Tambahkan field kredensial atau field izin ke form sibling yang menulis record yang sama.
4. Bandingkan tampilan hidup dengan export, arsip, backup, dan sinkronisasi. Yang dicabut di tampilan bisa tetap hidup di paket.
5. Setelah fix atau advisory keluar, cari jalur ketiga yang menulis field yang sama. Dua report di kartu ini adalah sisa fix yang tidak lengkap.
6. Catat kontrolnya secara eksplisit. Penolakan di jalur utama adalah bukti aturan yang dilanggar jalur sibling.

## Kartu 3. Role sempit, scope sempit, atau token sempit ternyata membawa izin yang lebih luas

Bukti: 6 report, 4 program. Shopify, Nextcloud, Jenkins, GitHub. Nominal jelas yang terbaca 25.000 dolar AS dari report GitHub. Report Shopify dinyatakan dibayar tetapi nominalnya disembunyikan. Report Nextcloud dan Jenkins di kartu ini tidak memberi nominal jelas di sumber yang dibaca, jadi rentang kartu ini hanya bertumpu pada satu angka pasti dan harus dibaca apa adanya.

Report yang dibaca:

1. Shopify Theme Access, dibayar dengan nominal disembunyikan. Password yang didokumentasikan khusus tema ternyata membawa scope baca pengguna dan membuka data staff. https://bugbounty.wiki/r/shopify-theme-access-passwords-could-read-staff-member-pii-through-the-admin-a
2. Nextcloud delegated admin API, nominal tidak jelas. Admin delegasi khusus API bisa menambahkan grupnya ke Team Folder mana pun karena cek berhenti di level admin pemanggil, bukan hak mengelola folder itu. https://bugbounty.wiki/r/nextcloud-critical-broken-access-control-api-only-delegated-admin-can-enumerate
3. Nextcloud subadmin, nominal tidak diungkap. Penjaga target admin memakai fungsi yang bergantung pada IP peminta, sehingga subadmin dari luar rentang tepercaya bisa mereset password admin. https://bugbounty.wiki/r/nextcloud-subadmin-admin-takeover-when-allowed-admin-ranges-is-set-sub
4. Jenkins OpenText Application Automation Tools Plugin, nominal tidak disebut. Pengguna Overall Read bisa mengenumerasi server dan workspace dari konfigurasi global karena endpointnya tanpa cek izin. https://bugbounty.wiki/r/jenkins-missing-permission-checks-in-opentext-application-automation-tools-plu-security-3952
5. Jenkins GitLab Branch Source Plugin, nominal tidak disebut. Pengguna Item Read bisa memakai endpoint tanpa cek untuk terhubung ke server GitLab terkonfigurasi dan mengenumerasi path proyek. https://bugbounty.wiki/r/jenkins-missing-permission-checks-in-gitlab-branch-source-plugin-allow-enumera
6. GitHub Actions, 25.000 dolar AS. Job dari pull request fork berjalan dengan token repo induk sehingga pihak tanpa izin commit bisa menulis ke branch utama yang tidak terproteksi. https://bugbounty.wiki/r/github-gain-write-permission-of-repositories-with-a-bug-in-github-actions

Root cause: cek berhenti di level yang terlalu kasar. Server bertanya apakah pemanggil punya badge admin, token, atau izin baca umum, lalu berhenti. Server tidak bertanya apakah badge itu mencakup aksi, scope, folder, target, atau repo yang sedang disentuh. Bentuk lain adalah scope ekstra yang ikut diterbitkan sejak awal dan token job yang mewarisi izin repo induk.

Posisi penyerang: satu akun dengan role sempit yang realistis diberikan ke staff, developer tema, subadmin grup, pengguna baca saja, atau kontributor fork. Posisi ini harus bisa dicapai tanpa mengasumsikan korban menyerahkan kredensial admin.

Batas keamanan yang ditembus: dari tema ke data pribadi staff, dari admin API ke semua folder tim, dari subadmin grup ke admin penuh, dari izin baca ke konfigurasi global, dan dari kontributor fork ke tulis branch utama.

Bentuk bukti yang dibayar: buktikan dulu role itu memang sempit, lalu tunjukkan aksi di luar sempitnya berhasil dan terbaca kembali. Bukti scope paling bersih adalah menanyakan ke API scope apa yang benar benar dibawa token, lalu memakai scope ekstra itu untuk membaca data yang dilarang dokumentasi. Bukti role paling bersih adalah kontrol penolakan pada aksi admin biasa, disusul keberhasilan pada aksi admin yang bocor.

Batas versi yang cuma dihargai rendah atau informasional: enumerasi nama tanpa data atau aksi lanjutan, scope ekstra yang tidak bisa dipakai ke endpoint mana pun, role yang memang dipercaya setara admin oleh dokumentasi program, dan prasyarat konfigurasi langka yang tidak dijelaskan sejak awal. Prasyarat seperti setting nondefault harus ditulis di depan, bukan disembunyikan, karena prasyarat itu menurunkan nilai walau dampaknya penuh.

Daftar cek varian:

1. Minta daftar scope token ke API dan bandingkan dengan dokumentasi serta layar persetujuan.
2. Buat role dengan satu izin sempit, lalu putar ulang request aksi istimewa lain dengan role itu.
3. Uji admin delegasi terhadap target di luar wilayah delegasinya, termasuk target admin dan folder yang tidak ia kelola.
4. Periksa fungsi penjaga yang membaca konteks peminta seperti IP, sesi, atau grup peminta untuk mengklasifikasikan target.
5. Uji token job, token integrasi, dan token proxy. Tanyakan izin siapa yang diwarisi token itu saat pemicunya pihak luar.
6. Pisahkan hasil enumerasi dari hasil aksi. Enumerasi adalah sinyal, aksi atau data sensitif adalah dampak.

## Perdalamatan 15 Des 2026

Riset tambahan ada di references/riset-access-control-berbayar-2026-12-15.md dan references/riset-access-control-negatif-2026-12-15.md. Tambahan berbayar 18 report dari 10 program, 12 HackerOne dan 6 Bugcrowd. Pembanding negatif 15 kasus, 13 HackerOne, 1 Bugcrowd, 1 advisory vendor. Intigriti dan YesWeHack dicari, payout dan alasan triager resminya tidak terbaca, jadi tidak dihitung.

Hitungan kelas sesudah perdalaman adalah 18 report kartu awal, 18 report berbayar tambahan, dan report cadangan yang sebagian berbayar, total fondasi berbayar kelas ini masuk rentang 30 sampai 50. Pembanding negatif 15 kasus memenuhi rentang 10 sampai 15.

### Kartu 4. Revocation atau setting owner tidak ditegakkan di relasi lama dan jalur integrasi

Bukti minimal 4 report independen. Vercel token kolaborator dicabut lalu hidup lagi, Nextcloud mantan anggota memposting lewat bot, Shopify staff tetap mengakses customer sesudah removal dengan payout 1.600 dolar AS di HackerOne, Trello integrasi Slack menembus invite only workspace dengan payout 1.200 dolar AS di Bugcrowd. URL dan rincian ada di file riset dan cadangan.

Root cause pencabutan dicatat di permukaan utama, relasi historis, callback, dan sinkronisasi tidak membaca ulang hak saat aksi terjadi. Bukti berbayar adalah akses sesudah pencabutan benar benar membaca atau mengubah data, bukan sekadar objek lama masih terlihat. Batas negatifnya akses lama yang memang tidak dijanjikan dicabut oleh setting baru, contoh follower lama X yang berakhir Informative.

### Kartu 5. Parameter dari client mengendalikan filter, tipe objek, atau path yang seharusnya ditentukan server

Bukti minimal 4 report independen. WordPress o2 queryVars membuka draft trash, Nextcloud Mail autocomplete melewati batas enumerasi admin dengan payout 250 dolar AS, GitLab Guest membuat test case lewat issue_type dengan payout 650 dolar AS, Asana s3_path ditandatangani server dengan payout 2.500 dolar AS di Bugcrowd.

Root cause parameter pencarian, tipe, dan path diterima tanpa allowlist sempit. Bukti berbayar adalah hasil akhir melewati filter admin, role minimum, atau kepemilikan file. Batas negatifnya parameter yang hanya mengembalikan identifier publik atau data publik, contoh enumerasi username WordPress yang berakhir Not Applicable.

### Kartu 6. Integrasi publik atau app internal menembus batas ke sistem internal

Bukti minimal 4 report independen. HackerOne Confluence internal terbuka lewat sistem support dengan payout 12.500 dolar AS, Trello Slack callback menembus invite only, Atlassian JSM widget reinstall mengambil OAuth token dengan payout 10.000 dolar AS di Bugcrowd, Shopify endpoint internal anonim membaca Zendesk ticket dengan payout 5.000 dolar AS.

Root cause kredensial integrasi, callback, dan endpoint app internal dipercaya tanpa cek setting, claim, atau keanggotaan yang sama dengan permukaan utama. Bukti berbayar adalah data internal, token, atau keanggotaan workspace benar benar diperoleh. Batas negatifnya integrasi yang datanya memang publik atau bersama secara desain.

## Batas negatif yang mengikat semua kartu

Lima belas pembanding negatif diringkas di file riset negatif. Batas berulangnya data publik dan identifier publik bukan privat, sembunyi dari UI bukan janji kerahasiaan, beda jalur sibling harus berujung data atau aksi terlarang, kunci publik dan kunci test bukan scope berlebih, role yang dipercaya program sebagai administrator memutus klaim eskalasi, dan prasyarat rekayasa sosial atau kontrol manual sesudah aksi bisa membuat mekanisme benar tetap tidak dibayar.
