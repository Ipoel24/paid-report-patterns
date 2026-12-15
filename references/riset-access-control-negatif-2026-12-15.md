# Riset pembanding negatif access control

Tanggal riset 15 Desember 2026. File ini pembanding negatif untuk kartu kuat di access-control.md. Kasus yang sudah ada di access-control.md, cadangan-access-control.md, dan peta-kegagalan.md tidak dipakai lagi.

Hasil utama 15 kasus dengan status akhir negatif dan alasan triager atau vendor yang terbaca di report asli atau halaman disclosed resmi. Rinciannya HackerOne 13 kasus, Bugcrowd 1 kasus, advisory vendor dan CVE 1 kasus. Intigriti dan YesWeHack dicari juga, tetapi tidak ditemukan report negatif publik dengan alasan triager yang terbaca sebagai teks resmi. Temuan sekunder dari dua platform itu dicatat di lampiran dan tidak dihitung sebagai pembanding kuat.

Kartu kuat yang dirujuk:

Kartu 1 endpoint sensitif bisa dicapai anonim atau orang luar karena cek auth hilang atau hanya di lapisan luar.
Kartu 2 jalur sibling atau jalur alternatif melewati cek yang ada di jalur utama.
Kartu 3 role sempit, scope sempit, atau token sempit ternyata membawa izin yang lebih luas.

## Kartu 1. Endpoint terbuka, tetapi data atau aksinya ternyata publik, tidak sensitif, atau tidak berujung dampak

### 1. Dust, percakapan workspace bisa dibaca dan diubah pengguna biasa

Program Dust. Platform HackerOne. Judul singkat privilege escalation ke percakapan pengguna lain. URL https://hackerone.com/reports/3103849 Tanggal submit 22 April 2025, ditutup 22 April 2025, disclosed 29 April 2025. Status akhir Informative.

Alasan triager diringkas: percakapan di dalam workspace memang bersifat unlisted, bukan privat. Identifier percakapan berfungsi seperti tautan unlisted. Batas yang dijaga adalah lintas workspace dan percakapan yang memakai resource space yang tidak bisa diakses pemanggil, dan dua batas itu dinilai masih ditegakkan.

Mirip kartu kuat: Kartu 1, dengan unsur Kartu 3 karena pengguna biasa workspace mencapai objek pengguna lain.

Pelajaran batas: identifier yang bisa ditebak atau beredar belum cukup bila model produknya memang unlisted di dalam tenant yang sama. Versi berbayar butuh bukti objeknya benar benar privat, atau aksesnya menembus workspace lain, atau resource di balik percakapan ikut terbuka. Tanpa itu triager membaca temuan sebagai desain berbagi tautan, bukan bypass.

### 2. NASA NTRS, PDF internal bisa diunduh anonim lewat identifier sitasi

Program National Aeronautics and Space Administration Vulnerability Disclosure Program. Platform Bugcrowd. Judul singkat expose, unduhan PDF NTRS tanpa auth. URL https://bugcrowd.com/disclosures/becb15bd-039e-4403-b585-1b8ab536d8c5/expose Tanggal disclosed 29 Mei 2025. Status akhir Informational. Ringkasan peneliti di halaman yang sama menyebut submission ini ditandai duplicate, tetapi status resmi yang tampil adalah Informational.

Alasan vendor diringkas: sebagian dokumen masih berlabel classified, tetapi vendor sudah memverifikasi dokumen itu tidak lagi classified dan boleh dipakai serta disebar publik.

Mirip kartu kuat: Kartu 1.

Pelajaran batas: label sensitif di dokumen bukan bukti data masih rahasia. Endpoint anonim yang mengembalikan dokumen publik tidak menembus batas kepercayaan, walau identifiernya bisa ditebak dan judul reportnya terdengar seperti IDOR. Bukti yang menguatkan versi berbayar adalah dokumen yang status publiknya bisa dibantah, misalnya kontrol dokumen yang sama terkunci di jalur resmi dan isinya data produksi yang belum dirilis.

### 3. Shopify, toko buku summit karyawan bisa dipesan anonim saat password mati

Program Shopify. Platform HackerOne. Judul singkat halaman summit karyawan terbuka dan order buku gratis bisa dibuat anonim. URL https://hackerone.com/reports/2552027 Tanggal tidak terbaca di halaman ringkasan yang dibuka. Status akhir Informative.

Alasan program diringkas: toko itu memang dimaksudkan terbuka publik pada periode tertentu, password dipakai sebagai penanda toko sedang buka atau tutup. Order harga nol hasil testing juga tidak akan dipenuhi karena ada verifikasi manual sebelum order diteruskan ke vendor buku, dan order semacam itu sudah diidentifikasi lalu dibatalkan.

Mirip kartu kuat: Kartu 1.

Pelajaran batas: aksi anonim yang berhasil dibuat di sistem belum tentu berdampak bila ada kontrol manual sesudahnya yang memutus pemenuhan. Versi berbayar butuh hasil akhir yang benar benar terealisasi, atau data karyawan yang ikut terbuka, bukan sekadar form order yang menerima input saat jendela testing.

### 4. WordPress, API publik untuk enumerasi username

Program WordPress. Platform HackerOne. Judul singkat open API for username enumeration. URL https://hackerone.com/reports/385322 Tanggal ditutup 23 Juli 2018. Status akhir Not Applicable.

Alasan triager diringkas: username dan user id tidak dianggap informasi privat atau rahasia oleh proyek WordPress dan enumerasi username masuk daftar di luar scope program. Username berfungsi sebagai identifier publik, sedangkan verifikasi adalah tugas password.

Mirip kartu kuat: Kartu 1.

Pelajaran batas: endpoint anonim yang hanya mengembalikan identifier publik tidak dibayar. Enumerasi baru berarti bila identifier itu sendiri rahasia, atau enumerasi membuka jalan terbukti ke data privat dan aksi sensitif. Klaim dampak lanjutan tanpa rantai bukti akan dibaca sebagai hardening.

### 5. Yelp, xmlrpc.php publik dilaporkan sebagai jalan brute force dan DoS

Program Yelp. Platform HackerOne. Judul singkat xmlrpc file enabled. URL https://hackerone.com/reports/1575401 Tanggal submit 19 Mei 2022, ditutup 20 Mei 2022, disclosed 16 Juni 2022. Status akhir Duplicate dari report sebelumnya yang dinilai Not Applicable.

Alasan triager diringkas: interface XML RPC WordPress yang bisa diakses publik tidak dinilai sebagai risiko konkret yang bisa dieksploitasi. Kemampuan memakai endpoint itu untuk DoS dianggap tidak berbeda dari DoS langsung ke situs. Triager membuka peluang menilai ulang bila ada bukti akses data sensitif atau dampak integritas.

Mirip kartu kuat: Kartu 1.

Pelajaran batas: endpoint publik yang memang dirancang menerima request dari luar bukan bypass hanya karena metodenya bisa disalahgunakan secara teori. Yang dibayar adalah metode spesifik yang menembus cek, misalnya membaca draft, mengubah data, atau memakai kredensial orang lain, lengkap dengan hasil yang terbaca.

### 6. Kubernetes, file config Prow dilaporkan berisi informasi sensitif

Program Kubernetes. Platform HackerOne. Judul singkat sensitive information disclosure through config file. URL https://hackerone.com/reports/775123 Tanggal submit 15 Januari 2020, ditutup 15 Januari 2020, disclosed 24 Juli 2020. Status akhir Duplicate.

Alasan program diringkas: ringkasan resmi program menyatakan tidak ada informasi di file config itu yang sensitif. Alasan penutupan report ini sendiri adalah isu yang sama sudah pernah dilaporkan peneliti lain.

Mirip kartu kuat: Kartu 1.

Pelajaran batas: kata config dan dugaan kredensial tidak menggantikan pembacaan isi. Bila isinya metadata operasional publik, tidak ada batas yang ditembus. Duplikat juga menutup peluang bayar walau endpointnya sama, jadi novelty harus dicek sebelum pendalaman.

## Kartu 2. Jalur alternatif memang beda, tetapi aturan yang dilanggar ternyata tidak ada atau dampaknya tidak konkret

### 7. Reddit, badge yang diunpin bisa dideteksi lewat endpoint preview share

Program Reddit. Platform HackerOne. Judul singkat IDOR mengungkap badge pencapaian yang disembunyikan. URL https://hackerone.com/reports/2618486 Tanggal submit 23 Juli 2024, ditutup 30 Juli 2024, disclosed 9 Agustus 2024. Status akhir Informative.

Alasan triager diringkas: pin dan unpin hanya mengatur tampil atau tidaknya badge di profil. Tim produk tidak memberi jaminan orang lain tidak bisa menemukan badge itu lewat cara lain. Program menilai tidak ada dampak keamanan dari terbukanya badge.

Mirip kartu kuat: Kartu 2, karena tampilan profil menyembunyikan badge sedangkan endpoint preview share tetap menjawab ada atau tidaknya badge.

Pelajaran batas: perbedaan perilaku antar jalur belum cukup. Sembunyi dari UI bukan janji kerahasiaan. Versi berbayar butuh data yang memang dijanjikan privat oleh produk, atau konsekuensi nyata dari terbukanya data itu. Di kasus ini sibling path terbukti, tetapi objeknya dinilai tidak sensitif.

### 8. X, tweet protected masih terlihat follower lama lewat mobile

Program X atau xAI, saat report dibuat bernama Twitter. Platform HackerOne. Judul singkat privacy issue on protected tweets. URL https://hackerone.com/reports/55506 Tanggal submit 9 April 2015, ditutup 14 April 2015, disclosed 14 Mei 2015. Status akhir Informative.

Alasan triager diringkas: akun yang sudah menjadi follower sebelum tweet dibuat protected tetap bisa melihat tweet karena status followernya tidak dicabut oleh perubahan setting itu. Blocking juga dinilai bukan alat untuk mencegah orang melihat tweet. Program menyimpulkan fitur bekerja sesuai maksudnya dan tidak ada perubahan yang akan dibuat.

Mirip kartu kuat: Kartu 2, karena perilaku mobile dan web sempat dibaca peneliti sebagai perbedaan jalur, dan Kartu 3 karena relasi follower lama membawa akses yang dikira sudah dicabut.

Pelajaran batas: akses lama yang memang tidak dicabut oleh setting baru berbeda dari revocation yang gagal. Sebelum mengklaim bypass, buktikan setting itu menjanjikan pencabutan akses pihak yang sudah terhubung. Bila janji itu tidak ada, triager akan menyebutnya perilaku yang dimaksud.

### 9. Reddit, registrasi email yang sama sesudah login Google dilaporkan sebagai account takeover

Program Reddit. Platform HackerOne. Judul singkat OAuth misconfiguration lead to account takeover. URL https://hackerone.com/reports/1815463 Tanggal submit 22 Desember 2022, ditutup 23 Desember 2022, disclosed 18 Mei 2023. Status akhir Informative.

Alasan triager diringkas: skenario itu bergantung pada korban yang berhasil direkayasa sosial dan penyerang harus mendaftar sebelum korban, tanpa bisa tahu korban akan mendaftar atau tidak. Karena itu perilaku tersebut dinilai tidak memberi risiko konkret yang bisa dieksploitasi.

Mirip kartu kuat: Kartu 2, karena jalur registrasi email dibaca melewati cek yang diharapkan ada di jalur login OAuth.

Pelajaran batas: pre account takeover yang menuntut urutan waktu khusus dan rekayasa sosial mudah jatuh ke informasional. Versi berbayar butuh bukti akun korban yang sudah ada bisa diambil alih, atau tautan login dan sesi korban benar benar berpindah ke penyerang tanpa langkah korban yang tidak realistis.

### 10. Open WebUI, prompt bersama bisa dibaca pengguna terverifikasi bukan admin

Program Open WebUI. Platform advisory vendor dan CVE, report asal dari huntr atau Protect AI menurut halaman vendor. Judul singkat CVE-2024-7045, endpoint prompt tanpa cek admin. URL https://docs.openwebui.com/security/vendor-dispositions/cve-2024-7045/ Tanggal CVE diterbitkan 20 Maret 2025, disposition vendor 22 Juli 2026, CVE resmi rejected 13 Agustus 2026. Status akhir Rejected, not a vulnerability.

Alasan vendor diringkas: pada versi yang dilaporkan, prompt adalah resource bersama satu instance dan tidak punya field access control, flag publik atau privat, maupun model berbagi per prompt. Semua pengguna terverifikasi memang dimaksudkan membaca dan memakai prompt bersama. Yang dibatasi admin adalah membuat, mengubah, dan menghapus prompt, dan batas mutasi itu ditegakkan.

Mirip kartu kuat: Kartu 2, karena jalur baca dibandingkan dengan jalur mutasi yang terkunci admin, dan Kartu 3 karena role pengguna biasa dikira membawa izin admin.

Pelajaran batas: cek yang ada di aksi mutasi tidak otomatis membuktikan aksi baca juga harus terkunci. Harus ada model kepemilikan atau kerahasiaan objeknya. Bila objeknya bersama secara desain, tidak ada batas isolasi yang ditembus.

## Kartu 3. Role, token, atau kunci ternyata memang seluas itu, atau prasyaratnya sudah setara akses yang diklaim

### 11. 1Password, API key Algolia di file JavaScript situs developer

Program 1Password Enterprise Password Manager. Platform HackerOne. Judul singkat API key exposed in JavaScript file on developer site. URL https://hackerone.com/reports/2923061 Tanggal submit 6 Januari 2025, ditutup 6 Januari 2025, disclosed 18 Juli 2025. Status akhir Not Applicable.

Alasan triager diringkas: kunci itu kunci pencarian Algolia sisi klien yang memang dimaksudkan terbuka publik agar pencarian bekerja, dan izinnya dibatasi untuk pemakaian publik. Ringkasan program juga menyebut aset developer itu di luar scope.

Mirip kartu kuat: Kartu 3.

Pelajaran batas: kunci yang terlihat publik belum tentu scope berlebih. Bukti berbayar menuntut pemakaian kunci itu ke data atau aksi di luar fungsi publiknya, misalnya membaca index privat atau menulis data. Tanpa demonstrasi scope ekstra, report berhenti sebagai temuan scanner.

### 12. Inflection GoodHire, dugaan privilege escalation karena nama role

Program Inflection. Platform HackerOne. Judul singkat business logic flaw allowing privilege escalation. URL https://hackerone.com/reports/280914 Tanggal report 20 Oktober 2017, ditutup 26 Oktober 2017, disclosed 29 November 2017. Status akhir Informative.

Alasan program diringkas: peneliti dinilai salah memahami nama dan izin yang melekat pada berbagai role di aplikasi GoodHire. Izin role itu bekerja sesuai maksudnya.

Mirip kartu kuat: Kartu 3.

Pelajaran batas: nama role yang terdengar sempit bukan bukti batasnya sempit. Peta izin resmi dan kontrol penolakan pada aksi di luar role harus ditunjukkan. Bila aksi yang dicapai memang termasuk paket izin role itu, tidak ada eskalasi.

### 13. MCUboot, private key di repository GitHub

Program MCUboot. Platform HackerOne. Judul singkat private keys exposed on the GitHub repository. URL https://hackerone.com/reports/1255869 Tanggal submit 9 Juli 2021, ditutup 12 Juli 2021, disclosed 4 November 2021. Status akhir Duplicate.

Alasan triager diringkas: kunci itu hanya dipakai untuk testing dan development, bukan kunci produksi. Dokumentasi dan build system proyek membantu memastikan tiap produk yang dibangun dengan MCUboot memakai set kuncinya sendiri. Report juga duplikat dari report sebelumnya.

Mirip kartu kuat: Kartu 3, karena kredensial yang ditemukan dikira membawa akses produksi.

Pelajaran batas: material kunci harus dibuktikan terikat ke lingkungan produksi atau artefak yang dipercaya pengguna. Kunci contoh dan kunci test yang memang diterbitkan untuk pengembangan tidak menembus batas. Novelty juga gugur karena sudah ada report sebelumnya.

### 14. Shopify, script di redirect admin toko oleh store administrator

Program Shopify. Platform HackerOne. Judul singkat XSS URL redirects. URL https://hackerone.com/reports/56662 Tanggal submit 16 April 2015, ditutup 16 April 2015, disclosed 16 Mei 2015. Status akhir Informative, known issue.

Alasan triager diringkas: Shopify memberi merchant kontrol penuh atas storefront dan mengizinkan JavaScript dimasukkan store administrator. Program menolak submission yang membutuhkan privilege store administrator untuk memicu script dan hanya tertarik XSS yang bisa dipicu pengguna tanpa otorisasi. Akses ke bagian admin membuat pemanggil dihitung store administrator dalam aturan program saat itu.

Mirip kartu kuat: Kartu 3, karena role admin toko yang sempit dikira bisa menyerang pemilik akun, tetapi program memperlakukan role itu sebagai administrator tepercaya.

Pelajaran batas: role sempit di UI belum tentu role sempit di model kepercayaan program. Bila dokumentasi program menyatakan admin toko dipercaya setara pengelola penuh, rantai ke pemilik akun dibaca sebagai risiko yang diterima. Versi berbayar butuh posisi penyerang di bawah admin toko atau bukti program menjanjikan pemisahan dari pemilik.

### 15. Liberapay, cookie sesi korban bisa dipakai login tanpa password

Program Liberapay. Platform HackerOne. Judul singkat broken authentication and session management. URL https://hackerone.com/reports/449671 Tanggal submit 26 November 2018, ditutup 26 November 2018, disclosed 26 November 2018. Status akhir Not Applicable.

Alasan triager diringkas: bila penyerang sudah memegang CSRF token dan cookie korban, memakai cookie itu untuk melanjutkan sesi adalah cara browser dan aplikasi web bekerja. Tanpa itu pengguna harus login ulang untuk tiap aksi.

Mirip kartu kuat: Kartu 3, karena token sesi dikira membawa izin berlebih, dan Kartu 1 karena halaman edit akun bisa dicapai dengan cookie curian.

Pelajaran batas: prasyarat memegang kredensial sesi korban sudah setara akses yang diklaim, kecuali ada bukti sesi seharusnya sudah dicabut, misalnya sesudah logout atau ganti password, lalu token lama tetap bekerja. Di report ini pencabutan sesudah logout tidak dibuktikan sebagai janji produk yang dilanggar.

## Lampiran platform yang tidak menghasilkan pembanding kuat

### Intigriti

Pencarian report negatif publik Intigriti tidak menemukan halaman disclosed resmi dengan status dan alasan triager yang terbaca sebagai teks. Yang ditemukan adalah writeup peneliti di Medium tentang program Intigriti dengan target disamarkan. URL https://kh3dr.medium.com/security-in-order-logic-in-chaos-49da807fc622 Tanggal writeup 3 Maret 2026.

Di writeup itu ada dua hasil negatif yang relevan. Pertama, endpoint anggota tim yang mengembalikan tautan undangan aktif dilaporkan peneliti dan disebut triaged lalu acknowledged as duplicate. Kedua, endpoint leave team yang bisa dipakai admin tunggal lewat request langsung, lalu dirangkai peneliti menjadi reset free trial, disebut ditutup Informative. Alasan triager untuk dua hasil itu hanya tampil sebagai gambar tangkapan layar di writeup dan tidak terbaca sebagai teks pada halaman yang dibuka. Programnya juga disamarkan. Karena itu dua kasus ini tidak dihitung sebagai pembanding kuat dan alasannya tidak diringkas lebih jauh.

Pelajaran yang masih bisa dicatat tanpa mengarang alasan: duplikat di Intigriti tetap bisa terjadi pada endpoint yang mengembalikan tautan undangan aktif, dan rantai business logic yang hasil akhirnya reset trial bisa berakhir Informative. Dua hal itu sinyal lemah, bukan bukti batas triager.

### YesWeHack

Pencarian report negatif publik YesWeHack tidak menemukan halaman disclosed resmi dengan status dan alasan triager yang terbaca. Yang ditemukan adalah writeup peneliti yang dimuat ulang sebagai ringkasan di bugbounty.wiki, dengan program YesWeHack dan target aplikasi cloud storage Android yang tidak dinamai. URL https://bugbounty.wiki/r/writeups-i-found-a-real-path-traversal-worth-600-they-called-it-informative-bec

Writeup itu menyebut program mengonfirmasi path traversal lewat exported activity, lalu menutup report sebagai Informative karena eksploitasi membutuhkan aplikasi pihak ketiga berbahaya yang terpasang di perangkat korban dan hal itu dikecualikan ketentuan mobile program. Status dan alasan itu berasal dari writeup peneliti, bukan halaman disclosed resmi YesWeHack, dan nama program tidak disebut. Karena itu kasus ini tidak dihitung sebagai pembanding kuat.

Pelajaran yang masih bisa dicatat tanpa mengarang alasan: prasyarat aplikasi penyerang di perangkat korban bisa menjadi garis eksklusi program mobile walau komponennya exported dan traversal diakui. Itu sinyal lemah untuk membaca ketentuan program sebelum submit, bukan bukti resmi batas YesWeHack secara umum.

### Shopify GraphQL introspection

Satu kandidat HackerOne lain tidak dimasukkan ke hitungan utama. Program Shopify, judul GraphQL introspection enabled on Shopify API endpoint, URL https://hackerone.com/reports/2886723 Halaman yang dibuka hanya memuat ringkasan bahwa introspection sengaja diaktifkan dan tidak dianggap kerentanan. Status akhir dan tanggal tidak terbaca di halaman itu. Alasannya terbaca, tetapi statusnya tidak, jadi tidak dihitung sebagai pembanding kuat.

## Ringkasan batas yang berulang

1. Data publik, identifier publik, dokumen yang sudah dideklasifikasi, dan resource bersama tidak menjadi privat hanya karena endpointnya anonim atau labelnya terdengar sensitif.
2. Sembunyi dari UI, unlisted di dalam tenant, dan follower lama yang tidak dicabut adalah model produk yang harus dibantah dengan janji kerahasiaan atau pencabutan yang eksplisit.
3. Perbedaan jalur sibling harus berujung data atau aksi yang memang dilarang. Beda perilaku saja berhenti informasional.
4. Kunci publik, kunci test, dan token sesi korban tidak membuktikan scope berlebih. Harus ada pemakaian di luar fungsi yang dimaksud, atau revocation yang dijanjikan tetapi gagal.
5. Role yang dipercaya program sebagai administrator, walau UI terlihat sempit, memutus klaim eskalasi. Peta izin resmi dan aturan known issue harus dibaca di jam pertama.
6. Prasyarat urutan waktu, rekayasa sosial, kontrol manual sesudah aksi, dan duplikat report lama masing masing bisa membuat mekanisme yang benar tetap tidak dibayar.
