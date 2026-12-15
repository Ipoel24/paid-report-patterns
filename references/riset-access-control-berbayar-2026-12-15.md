# Riset report access control berbayar, 15 Des 2026

## Angka dulu

18 report inti terverifikasi berbayar, dari 10 program berbeda. Rinciannya 12 report HackerOne dan 6 report Bugcrowd. Jadi 6 dari 18, tepat sepertiga, berasal dari luar bugbounty.wiki dan HackerOne. Programnya Trello, Atlassian, Asana, Shopify, Yelp, Automattic, GitLab, HackerOne, Nextcloud, dan GitHub.

Semua report di daftar inti belum ada di access-control.md dan cadangan-access-control.md. Polanya diutamakan solo atau satu akun: endpoint anonim, sibling bypass, role atau scope sempit, revocation, parameter yang mengendalikan filter atau path, dan integrasi publik yang menembus ke internal. IDOR dua akun tidak masuk daftar inti, contoh tersaringnya ada di bagian akhir.

Catatan sumber apa adanya. Intigriti dan YesWeHack ikut dicari. Yang ketemu dari dua platform itu bentuknya advisory vendor yang mengkreditkan program bug bounty, contohnya advisory SolarWinds yang menyebut Intigriti Bug Bounty Program dan advisory yang mengkreditkan YesWeHack, tetapi nominal payout dan bukti bayar per report tidak terbaca dari advisorynya. Karena itu tidak ada report Intigriti atau YesWeHack yang dihitung di daftar inti. Target sepertiga luar HackerOne dipenuhi lewat Bugcrowd yang header rewardnya terbaca.

Untuk tiga report Trello, tanggal disclosed dan nominal diambil dari indeks bugbounty.wiki program Trello yang menautkan reportnya, dan isi mekanismenya diverifikasi dari report Bugcrowd asli untuk dua report pertama. URL Bugcrowd asli report Butler tidak terbaca dari halaman yang bisa diakses, jadi yang dicatat URL wiki dan writeup penelitinya, ditandai jelas di entrinya.

## Daftar inti

### 1. Trello, member biasa menghapus board lewat move API

Platform Bugcrowd. Disclosed 27 Mar 2025. Payout 1.200 dolar AS.
URL asli https://bugcrowd.com/disclosures/36bcd5a4-4dfb-46f4-9675-f07910eefd2d/privilege-escalation-vulnerability-a-normal-workspace-member-can-bypass-the-restriction-of-board-deletetion-permision-set-by-workspace-admins-to-delete-any-board-in-the-workspace

Posisi penyerang member workspace biasa, satu akun, bahkan board admin pun tidak boleh menghapus. Batas yang ditembus aturan admin workspace bahwa hanya admin yang boleh menghapus board. Jalur DELETE ditolak dan jalur close lalu reopen di workspace lain juga ditolak, tetapi PUT board yang mengubah idOrganization memindahkan board ke workspace milik penyerang. Bukti dampaknya board hilang dari workspace asal lalu bisa dihapus permanen dari workspace penyerang. Diterima karena sibling operation mencapai hasil destruktif yang sama dengan operasi yang dilarang, dan kontras 401 di jalur resmi melawan sukses di jalur move membuat batasnya tidak bisa dibantah.

Pola sibling bypass, verb lain hasil sama.

### 2. Trello, integrasi Slack menembus invite only workspace

Platform Bugcrowd. Disclosed 25 Agu 2025. Payout 1.200 dolar AS.
URL asli https://bugcrowd.com/disclosures/9f625aae-cc37-4b06-9552-d049c2a5c1b9/privilege-escalation-vulnerability-a-non-workspace-member-can-self-join-other-users-trello-workspace-through-slack-integration-even-when-self-join-is-diabled-by-owner

Posisi penyerang member Slack yang bukan member workspace Trello. Batas yang ditembus setting Invite Only yang dipilih owner workspace. Callback joinTeam dari integrasi Slack tidak mengecek setting itu, jadi klik join di Slack langsung menjadikan penyerang member workspace. Bukti dampaknya keanggotaan workspace diperoleh tanpa undangan admin. Diterima karena kontrol yang dipasang owner di permukaan utama tidak ditegakkan di jalur integrasi, dan hasilnya akses member penuh ke workspace orang lain.

Pola integrasi publik ke internal, setting tidak dicek di callback.

### 3. Trello Butler, board button privat dijalankan member lain

Platform Bugcrowd. Disclosed 25 Agu 2025. Payout 300 dolar AS.
URL wiki https://bugbounty.wiki/program/trello dan writeup peneliti https://www.techycodec.com/blog/trello-automation-button-bypass.html . URL Bugcrowd aslinya tidak terbaca dari sumber yang bisa diakses, jadi entri ini diverifikasi dari wiki yang menulis dari report asli dan writeup penelitinya.

Posisi penyerang member board biasa dengan token Butler miliknya sendiri. Batas yang ditembus sifat privat board button lokal yang hanya boleh dilihat dan dijalankan pembuatnya. Endpoint run command Butler tidak memverifikasi pemilik command, sedangkan card button sibling menolak dengan 401 atau 404. Identifier command bisa dibangun dari user ID pemilik yang terlihat member dan nomor urut kecil. Bukti dampaknya automasi milik owner tereksekusi oleh member lain. Diterima walau payout kecil karena kontras siblingnya bersih, card button menolak dan board button menerima request yang setara.

Pola sibling bypass, identifier terprediksi, UI menyembunyikan tetapi API tidak mengecek.

### 4. Atlassian Confluence, file konfigurasi terbaca pengguna lokal rendah

Platform Bugcrowd. Disclosed 19 Jul 2024. Payout 800 dolar AS.
URL asli https://bugcrowd.com/disclosures/a1086522-37fd-4162-89b2-64dec3b05ab2/local-privilege-escalation-via-confluence-server

Posisi penyerang pengguna lokal standar di host Windows yang menjalankan Confluence Server, jadi ini butuh foothold lokal dan bukan pola web solo murni. Batas yang ditembus izin file konfigurasi yang terbaca grup Users lokal. Dari file itu secret database diambil, lalu akun admin Confluence dibuat lewat database, dan dari admin bisa lanjut ke eksekusi sebagai SYSTEM. Bukti dampaknya rantai lengkap sampai nt authority system di report. Diterima karena instalasi bawaan memberi akses baca secret ke semua pengguna lokal, dan dampak akhirnya pengambilalihan server.

Pola izin file terlalu longgar, secret membuka admin. Tandai prasyarat lokalnya kalau dipakai sebagai contoh.

### 5. Atlassian Jira Service Management, reinstall widget app mengambil OAuth token

Platform Bugcrowd. Disclosed 19 Jul 2023. Payout 10.000 dolar AS.
URL asli https://bugcrowd.com/disclosures/be80097a-2ec4-41b2-979c-61a75a81313d/malicious-reinstallation-of-jsm-widget-app-installed-by-default-in-jsm-allows-extracting-private-oauth-tokens-and-user-data

Posisi penyerang pengguna yang bisa mengambil JWT dari console browsernya sendiri. Batas yang ditembus validasi instalasi app internal Atlassian Connect. Endpoint installed tidak memvalidasi qsh claim JWT, jadi request instalasi palsu bisa mengubah record baseurl app. Bukti dampaknya request yang seharusnya kembali ke JSM cloud bisa dicegat penyerang, termasuk credential dan data sensitif. Diterima sebagai P1 karena app bawaan yang terpasang default bisa diarahkan ulang ke server penyerang dan membocorkan token privat.

Pola integrasi app internal, satu claim JWT tidak divalidasi, baseurl bisa diganti.

### 6. Asana, parameter s3_path ditandatangani server

Platform Bugcrowd. Disclosed 10 Nov 2025. Payout 2.500 dolar AS.
URL asli https://bugcrowd.com/disclosures/5399313d-b86d-4965-9c32-dbf77660d4ea/user-data-from-the-asana-s3-bucket-can-be-leaked-via-presigned-url-and-osint

Posisi penyerang satu akun Asana yang bisa mengirim websocket mutation. Batas yang ditembus kepemilikan attachment di bucket S3 Asana. Parameter s3_path yang ditemukan di JavaScript bisa diisi path arbitrer dan server menandatanganinya jadi presigned URL, sedangkan parameter lama key_suffix tidak rentan. Key attachment bisa dicari dari sumber online. Bukti dampaknya attachment pengguna lain berisiko bocor lewat URL yang ditandatangani server sendiri. Diterima karena parameter sibling yang lebih baru mengendalikan path penuh, bukan suffix terbatas seperti jalur lamanya.

Pola parameter mengendalikan path, sibling parameter lama aman.

### 7. Shopify, endpoint internal anonim membaca Zendesk ticket

Platform HackerOne. Disclosed 19 Sep 2018. Payout 5.000 dolar AS.
URL asli https://hackerone.com/reports/397130

Posisi penyerang anonim tanpa akun. Batas yang ditembus login Okta aplikasi internal Shopify. Halaman aplikasi sempat memuat JavaScript sebelum redirect, dari situ endpoint GraphQL internal ketemu dan bisa diquery tanpa autentikasi. Bukti dampaknya metadata dan isi Zendesk ticket terbaca, dan Shopify menutupnya dengan OAuth dalam hitungan jam. Diterima dengan reward tertinggi kategori authentication bypass non core walau aplikasinya disebut out of scope, karena data ticket support yang bocor dinilai berat.

Pola integrasi publik ke internal, JS sebelum redirect membocorkan endpoint.

### 8. Shopify, Cortex API anonim membaca metrics internal

Platform HackerOne. Disclosed 2 Des 2022. Payout 6.300 dolar AS.
URL asli https://hackerone.com/reports/1258871

Posisi penyerang anonim. Batas yang ditembus autentikasi karyawan untuk service internal Cortex. API tersedia tanpa employee authentication dan metrics data di dalamnya bisa diquery. Bukti dampaknya Shopify sendiri memberi confidentiality high untuk service itu dalam rationale bounty. Diterima karena service internal yang tidak sengaja terbuka ke publik memberi data internal ke siapa pun, tanpa akun dan tanpa interaksi korban.

Pola endpoint anonim internal, subdomain service yang lupa dikunci.

### 9. Shopify, staff terbatas tetap mengakses customer sesudah removal

Platform HackerOne. Disclosed 15 Agu 2025. Payout 1.600 dolar AS.
URL asli https://hackerone.com/reports/2855610

Posisi penyerang staff dengan permission Companies terbatas pada company dan customer yang ditugaskan. Batas yang ditembus pencabutan akses sesudah customer dikeluarkan dari company. Customer yang pernah order untuk company tetap muncul di tab customer staff itu, termasuk alamat kirim pribadi terbarunya, dan datanya masih bisa diubah. Bukti dampaknya video PoC dan reproduksi Shopify sendiri. Diterima karena revocation tidak memutus relasi lama yang terbentuk lewat order, jadi data pribadi tetap terbaca dan bisa dimodifikasi sesudah haknya seharusnya hilang.

Pola revocation gagal, relasi historis mempertahankan akses.

### 10. Shopify, staff Apps permission mengambil analytics token

Platform HackerOne. Disclosed 18 Agu 2020. Payout 1.000 dolar AS.
URL asli https://hackerone.com/reports/901775

Posisi penyerang staff hanya dengan Apps permission, tanpa Dashboard atau Reports permission. Batas yang ditembus permission model laporan toko. Endpoint token resmi menolak tanpa permission laporan, tetapi field GraphQL token analytics tertanam pada app bisa diambil lewat app yang boleh membaca analytics. Bukti dampaknya token dipakai membaca report penjualan toko. Diterima di sisi bawah rentang karena dampaknya hanya baca dan butuh Apps permission, dan Shopify menyebut persis dua alasan itu dalam rationale.

Pola role sempit, field GraphQL sibling tidak mengecek permission yang sama.

### 11. Yelp, endpoint debug internal anonim membaca session admin

Platform HackerOne. Disclosed 18 Jan 2025. Payout dibayar, nominal final tidak terbaca. Timeline report menunjukkan tawaran awal 1.250 dolar AS lalu Yelp menaikkan severity ke Medium 6.5 dan bilang payout disesuaikan, nominal sesudah penyesuaian tidak terbaca.
URL asli https://hackerone.com/reports/2891449

Posisi penyerang anonim. Batas yang ditembus login tool admin internal Tailored Mail. Endpoint error log ELMAH pada API internal bisa dibuka tanpa autentikasi dan menampilkan request serta session admin internal. Bukti dampaknya log detail berisi cookie dan data request yang menurut reporter bisa dipakai hijack akun admin. Diterima karena permukaan debug internal yang seharusnya di belakang login admin terbuka ke publik, dan sesudah fix endpointnya mengembalikan 404.

Pola endpoint debug anonim, log membuka session.

### 12. Automattic Sensei LMS, REST endpoint anonim membaca pesan privat

Platform HackerOne. Disclosed 4 Agu 2022. Payout dibayar, nominal tidak terbaca.
URL asli https://hackerone.com/reports/1590237

Posisi penyerang anonim. Batas yang ditembus privasi pesan siswa ke guru di Sensei LMS. Endpoint REST sensei messages tidak punya permission yang benar dan ID numeriknya bisa ditebak berurutan. Bukti dampaknya pesan privat terbaca tanpa login, dan Automattic mengonfirmasi lalu merilis fix di versi 4.5.0. Diterima karena endpoint bawaan WordPress REST mengekspos objek privat ke anonim, bukan karena IDOR dua akun.

Pola endpoint anonim, objek privat di REST API bawaan.

### 13. GitLab, Guest membuat test case lewat issue_type

Platform HackerOne. Disclosed 30 Agu 2021. Payout 650 dolar AS.
URL asli https://hackerone.com/reports/1113289

Posisi penyerang akun Guest di project privat. Batas yang ditembus role minimum Reporter untuk membuat test case menurut dokumentasi permission GitLab. Request pembuatan issue biasa yang parameter issue_type nya diganti jadi test_case diterima server. Bukti dampaknya test case muncul di project walau role Guest tidak berhak membuatnya. Diterima karena handler pembuatan menerima tipe objek tanpa menegakkan role minimum untuk tipe itu.

Pola role sempit, parameter tipe objek mengendalikan otorisasi.

### 14. HackerOne, embedded submission form melewati 2FA dan blacklist

Platform HackerOne. Disclosed 31 Okt 2018. Payout total 10.000 dolar AS, terdiri dari 2.500 dolar AS untuk bypass pembatasan program dan tambahan 7.500 dolar AS karena root cause yang sama membuka akses lampiran pengguna lain.
URL asli https://hackerone.com/reports/418767

Posisi penyerang satu akun reporter yang tidak memenuhi syarat program. Batas yang ditembus syarat 2FA, rate limit, blacklist reporter, dan abuse limit yang ditegakkan form submit utama. Form embedded publik untuk program yang sama tidak menegakkan aturan itu, jadi report tetap bisa masuk. Bukti dampaknya bypass direproduksi di program nyata dan investigasi root cause menemukan akses lampiran pengguna lain. Diterima besar karena sibling form publik melewati semua gerbang form utama sekaligus.

Pola sibling bypass, form publik lupa membawa aturan form utama.

### 15. Nextcloud, apptoken scope sempit mengubah scope dirinya

Platform HackerOne. Disclosed 15 Jul 2021. Payout 1.000 dolar AS.
URL asli https://hackerone.com/reports/1193321

Posisi penyerang pemegang token aplikasi yang sengaja dibatasi tanpa akses filesystem. Batas yang ditembus scope token itu sendiri. Karena permission check hilang, token bisa mengubah permissionnya sendiri dan memberi dirinya akses filesystem. Bukti dampaknya advisory CVE-2021-32688 dan fix di tiga lini versi. Diterima High karena kredensial yang dirancang sempit bisa memperluas dirinya jadi akses data penuh, persis kebalikan tujuan scope.

Pola scope sempit, kredensial mengedit haknya sendiri.

### 16. Nextcloud Mail, autocomplete melewati batas enumerasi admin

Platform HackerOne. Disclosed 4 Sep 2026. Payout 250 dolar AS.
URL asli https://hackerone.com/reports/3617729

Posisi penyerang satu akun terautentikasi di grup mana pun. Batas yang ditembus setting admin yang membatasi enumerasi pengguna hanya segrup atau exact match. Handler autocomplete Mail hanya mengecek setting enumerasi longgar dan tidak menerapkan restriksi grup serta full match yang dipakai permukaan lain. Bukti dampaknya pencarian parsial mengembalikan ID, nama, dan email pengguna grup lain. Diterima karena query parameter pencarian mengendalikan hasil melewati filter yang dipasang admin, dan sibling surface lain menegakkan filter itu dengan benar.

Pola query parameter mengendalikan filter, sibling surface lebih ketat.

### 17. GitHub, scoped user to server token mengambil akses organisasi

Platform HackerOne. Disclosed 26 Jan 2023. Payout dibayar, nominal tidak terbaca.
URL asli https://hackerone.com/reports/1711938

Posisi penyerang GitHub App yang terpasang di organisasi dengan permission terbatas. Batas yang ditembus permission yang diberikan ke app. Lewat GraphQL API, app bisa mengakses dan mengubah resource level organisasi yang tidak terikat repo, termasuk user dan project organisasi, tanpa peduli permissionnya. Bukti dampaknya ringkasan GitHub sendiri dan fix di lima versi GitHub Enterprise Server. Diterima High karena token scoped seharusnya berhenti di izin yang diberikan, tetapi resource organisasi lolos dari pengecekan itu.

Pola scope token, resource non repo lupa dicek.

### 18. GitHub, token instalasi menulis repo publik di luar scope

Platform HackerOne. Disclosed 22 Jul 2026. Payout dibayar, nominal tidak terbaca.
URL asli https://hackerone.com/reports/3641229

Posisi penyerang pemegang user to server token yang terikat satu instalasi GitHub App. Batas yang ditembus scope instalasi token. Pengecekan hanya memastikan instalasi punya read permission ke repo target, bukan memastikan repo itu termasuk yang diberikan ke instalasi. Bukti dampaknya token bisa membuat issue, komentar issue, komentar commit, dan private vulnerability report di repo publik mana pun atas nama user. Diterima karena fixnya menambah repository scope check, yang membuktikan cek lama memang kurang satu lapis.

Pola scope token, cek read menggantikan cek keanggotaan scope.

## Tersaring, tidak dihitung inti

Discord explicit media permission bypass, platform Bugcrowd, payout 2.000 dolar AS, published 16 Jan 2026, URL https://bugcrowd.com/disclosures/9e02d0a1-b625-4b11-966e-757e8fc43cca/permission-bypass-in-explicit-media-endpoints-leading-to-private-message-leakage . VRT resminya Broken Access Control IDOR dengan iterable identifiers, jadi ini contoh IDOR dua akun dan sengaja tidak dijadikan inti.

Acronis IDOR API lead, platform HackerOne, payout 100 dolar AS, URL https://hackerone.com/reports/1182465 . Token integer permanen bisa dienumerasi untuk data bisnis privat. Tersaring IDOR, dicatat hanya sebagai pembanding payout kecil.

## Pola yang menguat dari daftar ini

Sibling operation adalah pengulang terkuat. Move melawan delete di Trello, card button melawan board button di Butler, form embedded melawan form utama di HackerOne, parameter s3_path melawan key_suffix di Asana, dan autocomplete Mail melawan permukaan sharing Nextcloud semuanya dibayar karena jalur resmi menolak dan jalur sibling menerima.

Scope sempit yang bisa memperluas dirinya sendiri juga berulang dan dibayar bersih. Apptoken Nextcloud mengedit haknya, token GitHub keluar dari instalasinya, dan staff Shopify memakai field GraphQL app untuk mengambil token laporan.

Endpoint anonim internal tetap mahal. Zendesk Shopify 5.000 dolar AS, Cortex Shopify 6.300 dolar AS, dan ELMAH Yelp dibayar karena data internal atau session admin terbaca tanpa akun.

Revocation dan setting owner yang tidak ditegakkan di jalur lain muncul di Shopify customer removal dan Trello Slack invite only. Keduanya dibayar karena kontrolnya terlihat ada di UI, tetapi relasi lama atau callback integrasi tidak ikut memutus akses.

Yang masih lemah sebagai fondasi adalah Intigriti dan YesWeHack. Advisorynya ada dan kredit programnya jelas, tetapi payout per report tidak terbaca, jadi belum bisa dipakai sebagai bukti pola berbayar tanpa sumber tambahan.
