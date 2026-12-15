# GraphQL

Kartu di file ini lolos syarat kuat versi tugas GraphQL. Tiap kartu dicek ke minimal 5 report asli ber URL dan bernominal jelas, dari minimal 3 program berbeda. Fondasi kelas ini 38 report berbayar nominal jelas dari 10 program bernama, dengan 13 pembanding negatif. Rincian lengkapnya ada di references/riset-graphql-berbayar-2026-12-15.md dan references/riset-graphql-negatif-2026-12-15.md.

Sumber kelas. Halaman kelas GraphQL khusus di bugbounty.wiki tidak ditemukan dari pencarian 15 Des 2026, yang ada halaman riset IDOR https://bugbounty.wiki/research/idor-bug-bounty-reports tempat report GraphQL authorization ikut tercatat. Fondasi kartu ini HackerOne disclosed dan writeup payout eksplisit.

Syarat kuat pembuka. GraphQL yang dibayar hampir selalu resolver yang lupa cek, bukan schema yang terlihat. Bukti yang mengunci adalah data privat benar benar kembali, mutation benar benar jalan atas objek orang lain, atau argumen benar benar sampai ke sink berbahaya. Introspection, GraphiQL terbuka, dan daftar mutation di schema adalah peta. Shopify dan Bugcrowd sama sama menolak introspection sendirian, dan kasus GraphiQL Swiss membuktikan mutation terlihat bisa tetap ditolak resolver.

## Kartu 1. Field dan object authorization bocor lewat jalur GraphQL alternatif

Bukti: 6 report, 4 program. HackerOne, Shopify, GitLab, Tools for Humanity. Nominal jelas yang terbaca 500 dolar AS sampai 25.000 dolar AS.

Report yang dibaca:

1. HackerOne PolicyPageAssetGroup program privat lewat node, 25.000 dolar AS. https://hackerone.com/reports/1618347
2. Shopify BillingDocumentDownload dan BillDetails billing merchant lain, 5.000 dolar AS. https://hackerone.com/reports/2207248
3. HackerOne Team object private_comment, 2.500 dolar AS. https://hackerone.com/reports/978143
4. HackerOne Team object report_sources menyimpulkan program privat, 2.500 dolar AS. https://hackerone.com/reports/770209
5. GitLab Machine Learning Model Registry ID incremental, 1.160 dolar AS. https://hackerone.com/reports/2528293
6. Tools for Humanity FetchMemberships data tim, 500 dolar AS. https://hackerone.com/reports/2381816

Root cause: query utama atau UI menjaga objek, tetapi field turunan, node interface, filter, atau operasi GraphQL lain mengembalikan field privat tanpa cek ulang kepemilikan dan permission. Authorization dipasang per resolver, jadi satu resolver yang lupa cukup membuka objeknya.

Posisi penyerang: pengguna biasa, merchant biasa, atau staff berhak rendah yang tahu atau bisa menebak identifier objek. Sering cukup satu akun sendiri.

Batas keamanan yang ditembus: isolasi tenant, kerahasiaan program privat, dan permission field. Data yang kembali milik pihak lain atau field yang memang tidak boleh keluar.

Bentuk bukti yang dibayar: respons GraphQL berisi data privat pihak lain, dibandingkan kontrol jalur sah yang menolak atau menyembunyikan data yang sama. Nama field, identifier yang diganti, dan isi sensitif yang kembali adalah artefaknya. Schema terlihat tidak dihitung bukti.

Batas versi yang cuma dihargai rendah atau informasional: field privat bernilai rendah bisa berhenti informative seperti kasus ex reporter HackerOne, dan data terkait yang memang termasuk permission staff bukan bocoran menurut klarifikasi Shopify. Admin membaca record staff satu organisasi juga bukan IDOR.

Daftar cek varian:

1. Minta objek yang sama lewat node, nodes, edges, alias, dan operasi bernama lain, lalu diff field yang kembali.
2. Tambahkan subfield sensitif ke objek yang sah dimiliki, seperti email, pin, token, total_count, dan field status privat.
3. Ganti identifier numerik, GID, dan UUID ke objek tenant atau program lain.
4. Uji filter, search, dan aggregation yang mengembalikan field yang query biasa redaksi.
5. Uji operasi internal dan operasi mobile yang memakai schema sama tetapi permission beda.
6. Catat kontrol penolakannya. Jalur sah yang menolak adalah bukti batas yang dilewati jalur alternatif.

## Kartu 2. Mutation authorization tidak mengikat aktor ke objek atau tenant

Bukti: 7 report, 4 program. Shopify, GitLab, Facebook, GitHub. Nominal jelas yang terbaca 600 dolar AS sampai 5.000 dolar AS.

Report yang dibaca:

1. GitLab DeleteAnnotation menghapus objek bukan haknya, 5.000 dolar AS. https://hackerone.com/reports/960244
2. GitLab Maintainer menghapus repository, 4.000 dolar AS. https://hackerone.com/reports/858671
3. Shopify appCreditCreate kredit aplikasi gratis, 2.900 dolar AS. https://hackerone.com/reports/1257428
4. Facebook profile_picture_remove foto user lain, 2.500 dolar AS. https://philippeharewood.com/removing-profile-pictures-for-any-facebook-user/
5. Shopify fileCopy aset toko lain, 2.000 dolar AS. https://hackerone.com/reports/981472
6. Shopify emailSenderConfigurationUpdate tanpa permission, 1.500 dolar AS. https://hackerone.com/reports/980511
7. GitHub updateTeamsRepository akses Admin lewat App minimal, 617 dolar AS. https://jeetbhdr.github.io/github-graphql-team-admin.html

Root cause: mutation memeriksa aktor boleh memanggil operasi, tetapi tidak mengikat aktor ke objek, tenant, atau permission spesifik yang diubah. Operasi tidak terdokumentasi dan permukaan alternatif seperti GraphiQL app, token POS, dan GitHub App sering melewati cek yang ada di UI atau REST.

Posisi penyerang: staff berhak rendah, maintainer proyek sendiri, pengguna biasa, atau pemilik aplikasi berpermission minimal.

Batas keamanan yang ditembus: permission staff ke pengaturan sensitif, isolasi tenant, kepemilikan objek, dan perbedaan authorization antar permukaan API.

Bentuk bukti yang dibayar: mutation benar benar mengubah, menghapus, menyalin, atau menaikkan hak atas objek yang bukan hak aktor, dengan keadaan sebelum dan sesudah yang terbaca. Dampak finansial langsung, sensitive permission, dan Buyer PII adalah kategori yang diakui Shopify.

Batas versi yang cuma dihargai rendah atau informasional: mutation yang dampaknya sudah bisa dicapai aktor lewat jalan sah gugur seperti kasus Facebook Workplace. Staff menyentuh field di luar daftar permission tanpa tiga kategori dampak Shopify bisa N/A.

Daftar cek varian:

1. Ganti identifier objek di mutation ke objek tenant, user, dan tim lain.
2. Jalankan mutation dari permukaan lain, GraphiQL app, token mobile, token POS, dan aplikasi pihak ketiga.
3. Bandingkan mutation GraphQL dengan endpoint REST yang setara, cari yang ceknya lebih lemah.
4. Uji mutation tidak terdokumentasi yang muncul dari introspection atau bundle JS.
5. Uji aktor berhak rendah menaikkan hak dirinya sendiri, PIN, role, dan akses pembayaran.
6. Buktikan keadaan sesudah mutation berubah, jangan berhenti di respons sukses.

## Kartu 3. Type confusion GID dan node interface

Bukti: 5 report, 4 program. GitLab, HackerOne, Shopify, Tools for Humanity. Nominal jelas yang terbaca 500 dolar AS sampai 25.000 dolar AS.

Report yang dibaca:

1. HackerOne PolicyPageAssetGroup lewat GID node, 25.000 dolar AS. https://hackerone.com/reports/1618347
2. GitLab DeleteAnnotation GID Project dan Repository, 5.000 dolar AS. https://hackerone.com/reports/960244
3. Shopify BillingInvoice identifier numerik ditebak, 5.000 dolar AS. https://hackerone.com/reports/2207248
4. GitLab Maintainer menghapus repository lewat GID, 4.000 dolar AS. https://hackerone.com/reports/858671
5. Tools for Humanity FetchMemberships identifier tim, 500 dolar AS. https://hackerone.com/reports/2381816

Root cause: resolver menerima global ID atau identifier lalu mengambil objek tanpa assert tipe yang diharapkan dan tanpa ikatan tenant. Pemeriksaan permission ditulis buat tipe lemah, objek yang dimasukkan tipe bernilai lebih tinggi atau milik tenant lain.

Posisi penyerang: pengguna biasa atau maintainer yang punya satu objek sah buat dipelajari format identifiernya.

Batas keamanan yang ditembus: batas tipe objek, isolasi tenant, dan kerahasiaan program privat. Node interface mengubah satu identifier jadi pintu ke semua tipe.

Bentuk bukti yang dibayar: GID tipe lain diterima dan data atau aksi atas objek itu benar benar terjadi, dibandingkan GID tipe yang benar yang ditolak atau dibatasi. Format GID yang terdekode dan respons objek asing adalah artefaknya.

Batas versi yang cuma dihargai rendah atau informasional: identifier yang hanya bisa ditebak tanpa data sensitif kembali lemah, dan enumerasi user GraphQL ramai duplicate seperti kasus GitLab query users. Identifier acak yang tidak bisa diperoleh penyerang memutus rantai.

Daftar cek varian:

1. Dekode GID dan base64 identifier, lalu ganti nama tipe di dalamnya.
2. Masukkan GID Project, Group, Repository, User, dan Team ke mutation yang mengharapkan tipe lain.
3. Uji node dan nodes dengan identifier objek privat yang formatnya dipelajari dari objek sendiri.
4. Uji identifier numerik incremental pada query billing, model, order, dan membership.
5. Periksa apakah cek permission berjalan sebelum atau sesudah objek dimuat.
6. Uji tipe yang sama tetapi tenant berbeda, bukan cuma tipe berbeda.

## Kartu 4. Injection dan sink berbahaya lewat argumen GraphQL, silang kelas

Bukti: 5 report, 5 program. Mozilla, HackerOne, EXNESS, Shopify, CS Money. Nominal jelas yang terbaca 250 dolar AS sampai 12.000 dolar AS.

Report yang dibaca:

1. Mozilla Taskcluster filter GraphQL ke sift $where RCE, 12.000 dolar AS. https://hackerone.com/reports/3782701
2. HackerOne sort_query ke Elasticsearch Painless, 7.000 dolar AS. https://hackerone.com/reports/3694007
3. EXNESS allTicks parameter source SSRF, 3.000 dolar AS. https://hackerone.com/reports/1864188
4. Shopify productUpdate stored XSS domain internal, 1.600 dolar AS. https://hackerone.com/reports/1085546
5. CS Money search regex bomb ReDoS, 250 dolar AS. https://hackerone.com/reports/1000567

Root cause: argumen GraphQL yang terlihat seperti data query diteruskan ke sink kelas lain tanpa sanitasi sesuai sinknya, berupa script engine, query builder, fetcher URL, renderer HTML, atau regex. GraphQL adalah permukaan masuk, sinknya menentukan kelas dan harga.

Posisi penyerang: anonim pada permukaan publik, atau pengguna biasa yang bisa mengisi argumen filter, sort, source, deskripsi, dan search.

Batas keamanan yang ditembus: dari argumen query ke eksekusi kode, request server, sesi internal, atau CPU server. Silang kelasnya wajib disebut di laporan, RCE, SSRF, XSS, atau DoS.

Bentuk bukti yang dibayar: sink benar benar tercapai, kode atau script jalan, request server keluar ke tujuan pilihan, script meledak di domain internal, atau CPU habis dengan kontrol pembanding. Argumen yang hanya error bukan bukti.

Batas versi yang cuma dihargai rendah atau informasional: ReDoS dan DoS argumen dibayar kecil dan banyak program menolak DoS. XSS di storefront toko sendiri dianggap perilaku merchant oleh Shopify. Sink yang butuh admin penuh memutus klaim.

Daftar cek varian:

1. Petakan argumen filter, sort, search, dan where yang diteruskan ke query builder atau script engine.
2. Uji operator objek JSON seperti $where pada argumen yang menerima objek bebas.
3. Uji argumen source, url, dan callback yang diambil server.
4. Uji field teks yang dirender di domain internal atau admin pihak lain.
5. Uji pola regex dan string panjang pada search dengan kontrol waktu yang bersih.
6. Sebut silang kelasnya eksplisit dan buktikan sinknya, jangan jual sebagai GraphQL saja.

## Kartu 5. Permukaan GraphQL internal atau tanpa autentikasi membuka data dan operasi privat

Bukti: 5 report, 3 program. Shopify, Enjin, HackerOne. Nominal jelas yang terbaca 500 dolar AS sampai 5.000 dolar AS.

Report yang dibaca:

1. Shopify athena flex tiket Zendesk, 5.000 dolar AS. https://hackerone.com/reports/397130
2. Shopify shopApps aplikasi privat, 1.900 dolar AS. https://hackerone.com/reports/1085332
3. Shopify beerify data internal kantor, 802 dolar AS. https://hackerone.com/reports/419883
4. Enjin prepend __schema operasi privat tanpa autentikasi, 500 dolar AS. https://hackerone.com/reports/3452015
5. HackerOne Team object industry program privat, 500 dolar AS. https://hackerone.com/reports/707406

Root cause: endpoint GraphQL internal, subdomain aplikasi, atau jalur operasi privat bisa dicapai tanpa autentikasi atau tanpa hak yang seharusnya, karena perlindungan berhenti di gerbang utama seperti Okta atau UI. Introspection di sini hanya alat menemukan atau melewati, yang dibayar data dan operasi privat yang benar benar terbuka.

Posisi penyerang: anonim yang menemukan subdomain atau endpoint, atau pengguna berhak rendah di organisasi lain.

Batas keamanan yang ditembus: autentikasi permukaan internal, kerahasiaan data operasional, dan isolasi aplikasi privat.

Bentuk bukti yang dibayar: data internal benar benar kembali tanpa kredensial yang sah, atau operasi privat benar benar jalan. Konteks event dengan scope diperluas seperti H1514 wajib dicatat karena nominalnya tidak otomatis berlaku di program biasa.

Batas versi yang cuma dihargai rendah atau informasional: GraphiQL terbuka dan introspection hidup tanpa data atau operasi yang jalan berhenti informative, seperti kasus Swiss dan kebijakan Shopify. Data internal bernilai rendah dibayar kecil.

Daftar cek varian:

1. Enumerasi subdomain aplikasi dan uji path GraphQL, GraphiQL, dan playground di tiap subdomain.
2. Baca bundle JS aplikasi internal buat path GraphQL dan nama operasi.
3. Uji operasi privat dengan dan tanpa token, dan dengan token organisasi lain.
4. Uji trik parser seperti prepend __schema dan variasi content type yang mengubah jalur autentikasi.
5. Uji query daftar global seperti shopApps yang mengembalikan objek semua tenant.
6. Buktikan data internalnya, jangan berhenti di halaman IDE yang terbuka.

## Pola cadangan

Pola batching, alias, dan rate limit bypass, lemah. Bukti berbayar bernama yang terkunci baru 3 report, HackerOne aliasing mutation 12.500 dolar AS, Shopify throttle customerAccessTokenCreate 3.500 dolar AS, dan HackerOne batching submit report 500 dolar AS. Belum 5 report, jadi belum kartu kuat. Batas negatifnya keras, Shopify menolak negative cost karena dampaknya DoS, alias hanya eligible bila satu request mengganggu seluruh service, dan HackerOne memperketat kebijakan DoS sesudah report aliasingnya dibayar.

Pola mutation CSRF, lemah. Bukti berbayar bernama baru 2 report, Facebook Business GraphQL CSRF 7.500 dolar AS dan GitLab /api/graphql GET CSRF 3.370 dolar AS total. Belum 5 report dan belum 3 program. Varian yang wajib dicek mutation lewat GET, content type sederhana, dan identifier yang bisa diarahkan ke endpoint graphql.

Pola subscription dan websocket auth, lemah. Belum ada report inti bernama program bernominal yang terkunci di riset ini. Yang ditemukan writeup anonim subscription BOLA 250 dolar AS dan kasus permission dicabut yang status akhirnya tidak terbaca. Jangan mengangkat pola ini jadi kartu kuat sebelum ada report bernama yang bisa diverifikasi.

Pola introspection sendirian, bukan pola berbayar. Shopify menyatakannya ineligible, Bugcrowd menaruhnya P5, dan GraphiQL Swiss berhenti informative karena resolver menolak anonymous. Introspection hanya bernilai sebagai peta menuju kartu 1 sampai 5.

Pola persisted query enumeration, lemah. Mekanisme Twitter private list members kuat, tetapi nominal tidak terbaca, jadi tidak masuk bukti kartu.

## Batas negatif yang mengikat semua kartu

Tiga belas pembanding negatif diringkas di file riset negatif. Batas berulangnya introspection dan schema terlihat bukan dampak, mutation terlihat belum tentu bisa dieksekusi, alias dan cost bypass gugur bila dampaknya cuma DoS atau request lambat, permission staff harus sampai ke sensitive permission atau dampak finansial langsung atau Buyer PII, admin mengawasi staff satu organisasi bukan IDOR, mutation tanpa cek gugur bila aktor sudah punya jalan sah ke dampak yang sama, field privat bernilai rendah bisa informative, dan query enumerasi user rawan duplicate. Kartu kuat di file ini semuanya melewati batas itu dengan data, aksi, atau sink yang terbukti.

## Ringkasan hitungan kelas

38 report berbayar nominal jelas, 10 program bernama, HackerOne sebagai program 10, Shopify 16, GitLab 4, Facebook 2, Mozilla 1, EXNESS 1, Enjin 1, Tools for Humanity 1, CS Money 1, GitHub 1. Pembanding negatif 13 kasus, 7 report atau writeup individual dan 6 kasus kebijakan program. Kartu kuat 5, tiap kartu minimal 5 report ber URL dan bernominal, minimal 3 program. Pola cadangan 5, semuanya ditandai lemah atau bukan pola berbayar.
