# Riset GraphQL Berbayar 2026-12-15

## Angka dulu

38 report unik terbukti berbayar dengan nominal jelas, dari 10 program bernama. Rentang nominal yang terbaca 250 dolar AS sampai 25.000 dolar AS. Semua nominal dalam dolar AS. Kartu kuat yang bisa dibangun dari daftar ini 5 kartu, masing masing minimal 5 report ber URL dan bernominal dari minimal 3 program. Pembanding negatifnya 13 kasus di file riset-graphql-negatif-2026-12-15.md.

Catatan sumber apa adanya. Halaman kelas GraphQL khusus di bugbounty.wiki tidak ditemukan dari pencarian yang dilakukan pada 15 Des 2026. Yang ditemukan halaman riset IDOR di https://bugbounty.wiki/research/idor-bug-bounty-reports dan lesson IDOR di https://bugbounty.wiki/lessons/idor, tempat beberapa report GraphQL authorization ikut tercatat. Jadi pintu masuk riset ini HackerOne disclosed, mirror disclosed buat mengunci nominal dan tanggal, dan writeup peneliti dengan payout eksplisit. Nominal dari skill atau artikel pihak ketiga tidak dipakai tanpa verifikasi report aslinya, karena beberapa klaim nominal GraphQL yang beredar terbukti salah sesudah dicek ke report asli.

Batas kelas yang dipakai. GraphQL authorization field dan object, introspection hanya bila ada dampak yang benar benar dieksekusi, batching dan alias dan rate limit bypass, mutation CSRF, injection lewat argumen GraphQL dicatat sebagai silang kelas, dan subscription websocket auth. Report yang nominalnya tidak terbaca, programnya tidak disebut, atau nominalnya bertentangan antar sumber tidak dihitung inti dan masuk bagian tersaring.

## Daftar inti

1. HackerOne, PolicyPageAssetGroup program privat terungkap lewat GraphQL node. Platform HackerOne. Disclosed 21 Jan 2025. Payout 25.000 dolar AS. https://hackerone.com/reports/1618347
Posisi penyerang pengguna biasa. GID gid://hackerone/PolicyPageAssetGroupsIndex::PolicyPageAssetGroup/{id} yang dimasukkan ke query node mengembalikan grup aset program privat yang tidak boleh dilihat penyerang. Batas yang ditembus authorization object pada node interface. Bukti dampaknya data program privat benar benar kembali, bukan schema terlihat. Pola field dan object authorization, juga pola type confusion GID.

2. HackerOne, aliasing mutation verifyAccountRecoveryPhoneNumber jadi DoS. Platform HackerOne. Disclosed 16 Apr 2026. Payout 12.500 dolar AS. https://hackerone.com/reports/3287208
Posisi penyerang satu akun biasa. Mutation pemulihan akun yang mahal diulang lewat alias dalam satu request, tiap alias menambah sekitar 8 detik proses berurutan. Batas yang ditembus batas biaya dan jumlah operasi per request. Program mencatat report ini dibayar menurut pedoman lama, dan kebijakan DoS diperketat sesudah Oktober 2025. Pola batching alias, masih lemah sebagai kartu sendiri.

3. HackerOne, script Elasticsearch Painless jalan lewat argumen sort_query. Platform HackerOne. Disclosed 17 Jun 2026. Payout 7.000 dolar AS. https://hackerone.com/reports/3694007
Posisi penyerang pengguna yang bisa mencapai query pencarian GraphQL. Argumen Query.search.sort_query diteruskan ke mesin script tanpa sanitasi yang cukup. Batas yang ditembus dari argumen query ke eksekusi script di sisi server. Silang injection dan RCE, GraphQL adalah permukaan masuknya. Pola injection lewat argumen GraphQL.

4. HackerOne, Team object GraphQL mengungkap private_comment. Platform HackerOne. Disclosed 10 Sep 2020. Payout 2.500 dolar AS. https://hackerone.com/reports/978143
Posisi penyerang pengguna biasa yang mengquery Team object. Field private_comment kembali padahal komentar privat program tidak boleh dibaca pihak luar. Batas yang ditembus authorization field turunan. Pola field dan object authorization.

5. HackerOne, atribut report_sources Team object menyimpulkan program privat. Platform HackerOne. Disclosed 10 Feb 2020. Payout 2.500 dolar AS. https://hackerone.com/reports/770209
Posisi penyerang pengguna tidak berwenang. Atribut report_sources pada Team GraphQL object membuka sumber report yang dipakai menyimpulkan keberadaan dan sifat program privat. Batas yang ditembus kerahasiaan program privat. Pola field dan object authorization.

6. HackerOne, field vpn_suspended Team object mengungkap program privat. Platform HackerOne. Disclosed 21 Okt 2019. Payout 2.500 dolar AS. https://hackerone.com/reports/715192
Posisi penyerang pengguna biasa. Satu field status pada Team object cukup membedakan program privat dari program publik. Batas yang ditembus kerahasiaan program privat, dibayar karena fieldnya memang tidak boleh keluar. Pola field dan object authorization.

7. HackerOne, field policy_markdown_html Team node membedakan program invite only. Platform HackerOne. Disclosed 25 Jul 2020. Payout 2.500 dolar AS. https://hackerone.com/reports/877642
Posisi penyerang pengguna biasa. Field policy_markdown_html pada Team node membedakan program eksternal yang juga menjalankan program privat atau invite only. Batas yang ditembus kerahasiaan program privat lewat field turunan. Pola field dan object authorization.

8. HackerOne, Team object GraphQL mengungkap nama grup tim dan permissions. Platform HackerOne. Disclosed 4 Mei 2018. Payout 2.500 dolar AS. https://hackerone.com/reports/343464
Posisi penyerang pengguna biasa. Team object mengembalikan nama grup dan permissions yang bukan haknya. Batas yang ditembus authorization object. Pola field dan object authorization.

9. HackerOne, Team object GraphQL mengungkap industry program privat. Platform HackerOne. Disclosed 23 Nov 2019. Payout 500 dolar AS. https://hackerone.com/reports/707406
Posisi penyerang pengguna biasa. Field industry pada Team object membuka atribut program privat. Nominalnya lebih kecil dari field Team lain, menunjukkan nilai data yang bocor ikut menentukan harga. Pola field dan object authorization, juga permukaan tanpa hak yang membuka data privat.

10. HackerOne, batching nama query buat submit report massal. Platform HackerOne. Disclosed 19 Jun 2024. Payout 500 dolar AS, di luar 50 dolar AS retest. https://hackerone.com/reports/2166697
Posisi penyerang satu akun biasa. Query named based batching membuat sekitar 75 report dalam satu request, dan ribuan report lewat sekitar 100 request, melewati batas yang dimaksudkan program. Batas yang ditembus rate limit submit. Pola batching alias, masih lemah sebagai kartu sendiri.

11. Shopify, IDOR BillingDocumentDownload dan BillDetails membocorkan billing merchant lain. Platform HackerOne. Disclosed 8 Feb 2024. Payout 5.000 dolar AS. https://hackerone.com/reports/2207248
Posisi penyerang merchant biasa. ID BillingInvoice numerik bisa ditebak dan query GraphQL mengembalikan detail billing serta sebagian PII merchant lain tanpa cek kepemilikan. Batas yang ditembus isolasi tenant. Pola field dan object authorization, juga type confusion identifier.

12. Shopify, aplikasi internal athena flex melewati Okta dan GraphQL membuka tiket Zendesk. Platform HackerOne. Disclosed 19 Sep 2018. Payout 5.000 dolar AS. https://hackerone.com/reports/397130
Posisi penyerang anonim yang menemukan aplikasi internal. Jalur GraphQL yang terungkap dari JS membuka isi dan metadata tiket Zendesk. Batas yang ditembus autentikasi permukaan internal. Silang auth bypass dan info disclosure. Pola permukaan internal atau tanpa autentikasi.

13. Shopify, bypass throttle customerAccessTokenCreate Storefront GraphQL. Platform HackerOne. Disclosed 7 Des 2021. Payout 3.500 dolar AS. https://hackerone.com/reports/1363672
Posisi penyerang anonim yang menebak password customer. Whitespace dihitung sebagai karakter sehingga throttle login tidak bekerja sebagaimana mestinya dan brute force bisa jalan. Batas yang ditembus rate limit autentikasi. Pola batching alias dan rate limit, masih lemah sebagai kartu sendiri.

14. Shopify, mutation appCreditCreate lewat GraphiQL membuat kredit aplikasi gratis. Platform HackerOne. Disclosed 10 Sep 2021. Payout 2.900 dolar AS. https://hackerone.com/reports/1257428
Posisi penyerang staff dengan permission apps. Mutation yang tidak seharusnya bisa dipakai staff itu membuat kredit aplikasi tanpa batas lewat aplikasi GraphiQL. Batas yang ditembus permission mutation dan dampak finansial langsung. Pola mutation authorization tidak mengikat aktor.

15. Shopify, GraphQL fileCopy menyalin aset file toko lain. Platform HackerOne. Disclosed 22 Okt 2020. Payout 2.000 dolar AS. https://hackerone.com/reports/981472
Posisi penyerang staff tanpa permission yang cukup. Operasi fileCopy yang tidak terdokumentasi menyalin aset file toko lain ke toko saat ini, dan report yang sama juga menyebut jalur SSRF dari peneliti lain. Batas yang ditembus isolasi tenant dan permission staff. Silang SSRF disebut di reportnya. Pola mutation authorization tidak mengikat aktor ke tenant.

16. Shopify, query shopApps mengembalikan semua aplikasi termasuk aplikasi privat. Platform HackerOne. Tanggal disclosed tidak terbaca di sumber yang dibuka. Payout 1.900 dolar AS. https://hackerone.com/reports/1085332
Posisi penyerang pengguna dengan akses organisasi Plus. Query shopApps di GraphQL /users/api mengembalikan aplikasi yang pernah dibuat termasuk aplikasi privat toko lain. Program menurunkan privileges required dan confidentiality, tetapi tetap membayar. Pola permukaan GraphQL membuka data privat.

17. Shopify, stored XSS lewat mutation productUpdate meledak di domain internal. Platform HackerOne. Disclosed 11 Jul 2022. Payout 1.600 dolar AS. https://hackerone.com/reports/1085546
Posisi penyerang merchant biasa. Deskripsi produk yang disimpan lewat mutation GraphQL productUpdate dieksekusi sebagai script di domain internal Handshake. Batas yang ditembus dari data merchant ke sesi internal. Silang XSS dan client side. Pola injection lewat argumen GraphQL.

18. Shopify, staff tanpa permission mengubah Store Customer Email lewat emailSenderConfigurationUpdate. Platform HackerOne. Disclosed 22 Okt 2020. Payout 1.500 dolar AS. https://hackerone.com/reports/980511
Posisi penyerang staff berhak rendah. Mutation GraphQL yang tidak terdokumentasi mengubah email pengirim toko tanpa permission yang seharusnya. Batas yang ditembus permission staff ke pengaturan sensitif. Pola mutation authorization tidak mengikat aktor.

19. Shopify, pivot GraphQL mengakses informasi nonpublik event H1514. Platform HackerOne. Disclosed 3 Nov 2019. Payout 1.500 dolar AS. https://hackerone.com/reports/423388
Posisi penyerang pengguna terbatas akses aplikasi. Query GraphQL membuka data lokasi, inventory, marketing, dan publikasi yang tidak sesuai permissionnya. Konteksnya event H1514 dengan scope diperluas. Pola field dan object authorization.

20. Shopify, operasi OrderListInitial membocorkan detail order ke staff permission Customers. Platform HackerOne. Disclosed 18 Agu 2020. Payout 1.500 dolar AS. https://hackerone.com/reports/882412
Posisi penyerang staff hanya permission Customers. Operasi GraphQL OrderListInitial mengembalikan hampir semua detail order padahal staff itu hanya boleh melihat ringkasan terkait customer. Batas yang ditembus permission field order. Pola field dan object authorization.

21. Shopify, staff memberi dirinya POS access dan PIN lewat retailUserDataUpdate. Platform HackerOne. Tanggal disclosed tidak terbaca di sumber yang dibuka. Payout 1.100 dolar AS total, terdiri 600 dolar AS dampak saat itu dan bonus 500 dolar AS dampak masa depan. https://hackerone.com/reports/1018094
Posisi penyerang staff berhak rendah. Mutation GraphQL retailUserDataUpdate menaikkan hak POS dan PIN dirinya sendiri. Batas yang ditembus eskalasi permission staff. Pola mutation authorization tidak mengikat aktor.

22. Shopify, staff tanpa permission mengambil detail order lewat exchangeReceiptSend. Platform HackerOne. Tanggal disclosed tidak terbaca di sumber yang dibuka. Payout 1.000 dolar AS. https://hackerone.com/reports/917875
Posisi penyerang staff tanpa permission order, memakai token POS Android. Mutation exchangeReceiptSend mengembalikan detail order yang bukan haknya. Batas yang ditembus permission staff dan batas token. Pola mutation authorization tidak mengikat aktor.

23. Shopify, GraphQL beerify mengungkap konsumsi bir internal kantor. Platform HackerOne. Disclosed 8 Mei 2019. Payout 802 dolar AS. https://hackerone.com/reports/419883
Posisi penyerang anonim. Endpoint GraphQL internal beerify.shopifycloud.com membuka data konsumsi bir kantor tanpa autentikasi. Konteksnya event H1514 dengan scope diperluas, jadi nominalnya jangan digeneralisasi ke endpoint internal sembarang. Pola permukaan internal atau tanpa autentikasi.

24. Shopify, staff permission Customers membaca penuh order lewat GraphQL internal. Platform HackerOne. Disclosed 10 Feb 2022. Payout 800 dolar AS. https://hackerone.com/reports/1392032
Posisi penyerang staff hanya permission Customers. Field harga order yang seharusnya butuh read_orders tetap kembali lewat GraphQL internal. Batas yang ditembus permission field. Pola field dan object authorization.

25. Shopify, staff tanpa permission memakai topic webhook bulk operation lewat GraphQL. Platform HackerOne. Disclosed 4 Des 2021. Payout 600 dolar AS. https://hackerone.com/reports/1350095
Posisi penyerang staff tanpa permission. Topic BULK_OPERATIONS_FINISH, bulkOperationRunQuery, dan currentBulkOperation bisa dipakai tanpa hak, walau hasil akhirnya butuh aksi staff lain sehingga program memberi attack complexity high. Pola mutation authorization tidak mengikat aktor.

26. Shopify, staff tanpa permission eksplisit membaca saldo Shopify Payments lewat GraphQL. Platform HackerOne. Disclosed 4 Apr 2019. Payout 500 dolar AS. https://hackerone.com/reports/417170
Posisi penyerang staff berhak rendah. Query GraphQL mengembalikan saldo pembayaran padahal permissionnya tidak eksplisit. Program menurunkan severity karena sebagian akses memang untuk semua staff dan array saldo kosong di toko uji. Pola field dan object authorization dengan batas nilai rendah yang jelas.

27. GitLab, type check mutation DeleteAnnotation kurang sehingga repo orang bisa dihapus. Platform HackerOne. Disclosed 2 Nov 2020. Payout 5.000 dolar AS. https://hackerone.com/reports/960244
Posisi penyerang developer atau maintainer proyek sendiri. GID Project, Repository, atau Group bisa dimasukkan ke mutation DeleteAnnotation karena tipe objek tidak diasertasi, lalu objek yang bukan haknya terhapus. Batas yang ditembus type confusion GID dan authorization mutation. Pola type confusion GID, juga mutation authorization.

28. GitLab, type check GraphQL kurang sehingga Maintainer menghapus repository. Platform HackerOne. Disclosed 2 Nov 2020. Payout 4.000 dolar AS. https://hackerone.com/reports/858671
Posisi penyerang Maintainer. Resolver menerima GID tanpa assert tipe yang cukup sehingga repository bisa dihapus di luar haknya. Report ini mirip report DeleteAnnotation tetapi report dan mutationnya berbeda. Pola type confusion GID, juga mutation authorization.

29. GitLab, CSRF pada /api/graphql lewat GET tanpa token. Platform HackerOne. Disclosed 2 Agu 2021. Payout 3.370 dolar AS total, bounty awal yang terbaca 500 dolar AS. https://hackerone.com/reports/1122408
Posisi penyerang situs jahat yang dikunjungi korban login. Mutation GraphQL bisa dieksekusi lewat GET tanpa X-CSRF-Token, contohnya membuat snippet publik atas nama korban. Batas yang ditembus proteksi CSRF mutation. Pola mutation CSRF, masih lemah sebagai kartu sendiri.

30. GitLab, IDOR Machine Learning Model Registry lewat /api/graphql. Platform HackerOne. Disclosed 1 Okt 2024. Payout 1.160 dolar AS. https://hackerone.com/reports/2528293
Posisi penyerang pengguna biasa. ID model yang incremental membuka semua model dan versinya lewat GraphQL tanpa cek kepemilikan. Batas yang ditembus isolasi object. Pola field dan object authorization.

31. Mozilla, RCE Taskcluster lewat argumen filter GraphQL dan library sift. Platform HackerOne. Disclosed 5 Agu 2026. Payout 12.000 dolar AS. https://hackerone.com/reports/3782701
Posisi penyerang anonim. Objek JSON filter GraphQL diteruskan ke library sift dan operator $where dikompilasi dengan new Function sehingga kode jalan di web server Taskcluster. Batas yang ditembus dari argumen query ke eksekusi kode. Silang injection dan RCE. Pola injection lewat argumen GraphQL.

32. EXNESS, SSRF query GraphQL allTicks lewat parameter source. Platform HackerOne. Disclosed 24 Jul 2023. Payout 3.000 dolar AS. https://hackerone.com/reports/1864188
Posisi penyerang pengguna query allTicks. Parameter source dipakai server untuk GET arbitrer ke tujuan pilihan penyerang. Batas yang ditembus dari argumen GraphQL ke request server. Silang SSRF. Pola injection lewat argumen GraphQL.

33. Facebook, CSRF Business GraphQL lewat business ID yang tidak divalidasi integer. Platform program Facebook langsung, writeup peneliti. Bounty 19 Okt 2017. Payout 7.500 dolar AS. https://philippeharewood.com/facebook-graphql-csrf/
Posisi penyerang situs jahat yang dikunjungi korban login. Business ID yang tidak divalidasi integer bisa diarahkan ke endpoint graphql sehingga request terautentikasi korban menjalankan mutation arbitrer seperti membuat status. Timeline writeup report 8 Okt 2017, fixed 10 Okt 2017, bounty 19 Okt 2017. Pola mutation CSRF, masih lemah sebagai kartu sendiri.

34. Facebook, mutator profile_picture_remove menghapus foto profil user lain. Platform program Facebook langsung, writeup peneliti. Bounty 24 Jul 2019. Payout 2.500 dolar AS. https://philippeharewood.com/removing-profile-pictures-for-any-facebook-user/
Posisi penyerang pengguna biasa. Mutation yang seharusnya menerima identifier halaman menerima identifier user lain di field profile_id, lalu foto profil korban terlepas. Batas yang ditembus authorization mutation dan type confusion identifier. Pola mutation authorization tidak mengikat aktor ke objek.

35. Enjin, akses GraphQL tanpa autentikasi dengan prepend __schema. Platform HackerOne. Disclosed 5 Des 2025. Payout 500 dolar AS. https://hackerone.com/reports/3452015
Posisi penyerang anonim. Menempelkan __schema di depan operasi privat membuat operasi itu bisa diakses tanpa autentikasi. Yang dibayar bukan introspectionnya, melainkan bypass autentikasi yang dibuktikan operasi privat benar benar jalan. Pola permukaan tanpa autentikasi, introspection hanya sebagai alat bypass.

36. Tools for Humanity, leak data tim lewat operasi FetchMemberships. Platform HackerOne. Disclosed 9 Mei 2024. Payout 500 dolar AS. https://hackerone.com/reports/2381816
Posisi penyerang pengguna biasa yang mengquery POST /api/v1/graphql. Operasi FetchMemberships mengembalikan nama, email, ID, dan member ID tim yang bukan haknya. Batas yang ditembus isolasi object dan tenant. Pola field dan object authorization, juga identifier object.

37. CS Money, ReDoS endpoint GraphQL wiki lewat operasi search. Platform HackerOne. Disclosed 27 Okt 2020. Payout 250 dolar AS. https://hackerone.com/reports/1000567
Posisi penyerang pengguna operasi search. Pola regex bomb pada argumen search membuat endpoint GraphQL wiki.cs.money menghabiskan CPU. Batas yang ditembus biaya komputasi argumen. Silang DoS dan injection. Pola injection lewat argumen GraphQL.

38. GitHub, mutation updateTeamsRepository memberi tim akses Admin lewat GitHub App berpermission minimal. Platform program GitHub langsung, writeup peneliti. Bounty 3 Okt 2026 menurut timeline writeup. Payout 617 dolar AS. https://jeetbhdr.github.io/github-graphql-team-admin.html
Posisi penyerang pemilik GitHub App berpermission minimal. Mutation GraphQL updateTeamsRepository memberi tim akses Admin ke repository padahal jalur REST memblokirnya. Timeline writeup report 29 Apr 2026, triaged 24 Jul 2026, fix dan bounty 3 Okt 2026, severity Low. Batas yang ditembus perbedaan authorization antar permukaan API. Pola mutation authorization tidak mengikat aktor.

## Tidak dihitung dan tersaring

HackerOne nodes field bypass report 489146 tidak dihitung inti. Mekanismenya penting, tetapi bounty tidak dipublikasikan di sumber yang dibaca, dan klaim nominal besar yang beredar di skill pihak ketiga tidak terverifikasi.

Shopify Theme Access PII lewat Admin GraphQL tidak dihitung inti. Token Theme Access ternyata membawa scope read_users selain write_themes dan staff PII terbaca, tetapi nominal tidak terbaca di halaman yang dibuka. Sumbernya https://bugbounty.wiki/r/shopify-theme-access-passwords-could-read-staff-member-pii-through-the-admin-a

Twitter private list members lewat GraphQL report 885539 tidak dihitung inti. Mekanisme persisted query tanpa cek private kuat, statusnya valid low, tetapi nominal tidak terbaca.

GitLab private system note lewat GraphQL report 633001, HackerOne report_retests report 871749, Shopify POS PIN report 1091303, HackerOne pentester structured scope report 781150, Autodesk deleteProfileImages report 2968039, dan Stripe UpdateAtlasApplicationPerson report 1066203 tidak dihitung inti karena nominal tidak terbaca atau bounty tidak dipublikasikan.

HackerOne email disclosure lewat BountiesHistoryQuery report 2382120 tidak dihitung inti. Statusnya valid, tetapi nominal bersihnya tidak terkunci dari sumber yang dibaca.

Writeup anonim bernominal tidak dihitung inti. Contohnya scope bypass account takeover 4.500 dolar AS di program yang disamarkan, subscription websocket BOLA aplikasi transport 250 dolar AS di program privat yang tidak disebut, dan SQL injection GraphQL websocket 2.000 dolar AS tanpa program jelas. Nominalnya terbaca, tetapi programnya tidak bisa diverifikasi, jadi tidak boleh mengangkat kartu kuat.

Klaim nominal GraphQL dari skill pihak ketiga yang tidak lolos verifikasi tidak dipakai sama sekali di daftar inti. Contoh yang terbukti bermasalah Shopify report 481518 yang diklaim berbayar padahal report aslinya menyatakan tidak eligible bounty, dan HackerOne report 489146 yang diklaim bernominal besar padahal bounty tidak dipublikasikan.

## Ringkasan hitungan

38 report inti, 10 program bernama yaitu HackerOne, Shopify, GitLab, Mozilla, EXNESS, Facebook, Enjin, Tools for Humanity, CS Money, dan GitHub. HackerOne sebagai program 10 report, Shopify 16 report, GitLab 4 report, Facebook 2 report, program lain masing masing 1 report. Nominal jelas 250 dolar AS sampai 25.000 dolar AS.
