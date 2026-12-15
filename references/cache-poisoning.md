# Cache poisoning dan web cache deception

Kartu di file ini lolos syarat kuat. Tiap kartu dicek ke minimal 5 report asli dari minimal 3 program bernama, dengan URL dan nominal dicantumkan per kartu. Fondasi kelas ini 47 report berbayar nominal jelas dengan rentang 100 sampai 25.200 dolar AS, terdiri dari 37 report dari 24 program bernama dan 10 report yang programnya diredaksi atau tidak disebut. Pembanding negatifnya 14 kasus. Rincian lengkapnya ada di references/riset-cache-poisoning-berbayar-2026-12-15.md dan references/riset-cache-poisoning-negatif-2026-12-15.md.

Batas kelas yang dipakai. Cache poisoning dihitung bila respons yang dibentuk input penyerang, error penyerang, redirect penyerang, atau respons hasil desync disimpan cache bersama lalu disajikan ke user lain atau menggantikan aset sah. Web cache deception ikut dihitung sebagai keluarga cache yang sama dan selalu dilabeli deception, karena sumber kelas menggabungkan keduanya dan pola bayarnya saling menguatkan. Build cache CI, DNS cache, dan browser cache tidak dihitung.

Kelas ini tipis di data publik. Angka 47 tercapai sesudah total gabungan beberapa writeup dipecah per report dan report cache yang diklasifikasikan platform sebagai smuggling, XSS, DoS, atau info disclosure ikut ditarik masuk. Bugcrowd, Intigriti, dan YesWeHack menghasilkan 0 report individual bernominal terbaca di daftar inti, ketiganya muncul sebagai kebijakan pembatas di file negatif.

Syarat kuat pembuka. Yang dibayar hampir selalu bukti bahwa user lain menerima racunnya, bukan bukti bahwa respons penyerang sendiri berubah. Klien bersih dari jaringan lain meminta URL bersih lalu menerima error, redirect, script, atau data pilihan penyerang. Harga naik bila hostnya halaman login, script inti, file download, domain utama, atau banyak subdomain sekaligus. Harga turun atau nol bila racun hanya hidup di URL cache buster buatan penyerang, umurnya hitungan detik, permukaannya pinggiran, atau program menulis pengecualian DoS untuk kelas ini.

Catatan hitungan silang. Kartu desync di file ini bersilang dengan kelas request smuggling. Reportnya dihitung satu kali di fondasi 47 kelas ini. Bila report yang sama muncul lagi di file smuggling, jangan jumlahkan fondasi kedua kelas itu, karena reportnya satu dan inti bayarnya di sini adalah respons beracun yang disimpan cache bersama lalu disajikan ke user bersih. Tumpang tindih antar kartu di dalam file ini juga disebut apa adanya di ringkasan hitungan.

## Kartu 1. Header unkeyed jadi error atau redirect yang masuk cache

Bukti: 13 report, 8 program bernama. GitHub, Shopify, GitLab, HackerOne, Exodus, Bitbucket, Tesla, Instagram. Nominal jelas yang terbaca 300 sampai 7.500 dolar AS.

Report yang dibaca:

1. GitHub halaman repo, 7.500 dolar AS. Content-Type tidak valid menghasilkan respons rusak yang masuk cache bersama semua user logout. https://www.youst.in/research/cache-poisoning-at-scale
2. Shopify forwarded scheme, 6.300 dolar AS. Nilai scheme http menghasilkan redirect 301 ke lokasi yang sama dan redirect itu masuk cache di banyak host. https://www.youst.in/research/cache-poisoning-at-scale
3. GitLab aset statis, 4.850 dolar AS. Header x-http-method-override bernilai HEAD menghasilkan body kosong yang menggantikan file statis di cache. https://hackerone.com/reports/1160407
4. Situs Next.js program tidak disebut, 3.000 dolar AS. Header internal x-invoke-status dari client memaksa error page masuk cache sebagai status 200. https://bugbounty.wiki/r/vercel-nextjs-next-js-and-cache-poisoning-a-quest-for-the-black-hole
5. HackerOne forwarded port, 2.500 dolar AS. X-Forwarded-Port dipercaya saat membangun redirect dan port tidak valid masuk redirect yang tersimpan cache. https://hackerone.com/reports/409370
6. HackerOne file statis, 2.500 dolar AS. Teknik forwarded scheme yang sama meracuni file statis, radiusnya dibatasi konfigurasi cache program. https://hackerone.com/reports/1181946
7. Exodus download, 2.500 dolar AS. Authorization tidak valid menghasilkan error 403 dari storage yang masuk cache CDN menggantikan installer. https://hackerone.com/reports/1173153
8. Situs Next.js program tidak disebut, 2.000 dolar AS. Header Rsc menghasilkan payload mentah yang menggantikan halaman utama karena Vary diabaikan CDN. https://bugbounty.wiki/r/vercel-nextjs-next-js-and-cache-poisoning-a-quest-for-the-black-hole
9. Program privat Fastify, 2.000 dolar AS. Header Accept-Version bernilai versi yang tidak ada menghasilkan 404 yang masuk cache aset bersama. https://youst.in/research/cache-key-normalization-dos
10. Bitbucket, 1.800 dolar AS. X-Forwarded-SSL dan Transfer-Encoding menghasilkan pesan error yang menimpa halaman tersimpan cache. https://portswigger.net/research/responsible-denial-of-service-with-web-cache-poisoning
11. Program tidak disebut Varnish, 800 dolar AS. Host huruf kapital menghasilkan 404 backend yang disimpan di bawah kunci ternormalisasi yang sama dengan request normal. https://youst.in/research/cache-key-normalization-dos
12. Instagram encoding, 500 dolar AS. Header Accept_Encoding garis bawah membuat respons brotli tersimpan cache dan disajikan ke client yang tidak bisa membacanya. https://portswigger.net/research/responsible-denial-of-service-with-web-cache-poisoning
13. Tesla halaman blokir WAF, 300 dolar AS. Header berisi domain pemicu blokir menghasilkan halaman blokir yang cacheable dan menimpa halaman sah. https://portswigger.net/research/responsible-denial-of-service-with-web-cache-poisoning

Root cause: header mengubah respons origin, entah jadi error, redirect, body kosong, varian encoding, atau error page, tetapi header itu tidak masuk cache key. Respons hasilnya lalu cacheable secara default, terutama redirect 301 dan error dari storage atau framework, sehingga satu request penyerang menulis entri yang dibaca semua user berikutnya. Segmen bersama memperparah radiusnya, contohnya semua user logout GitHub berbagi satu entri yang sama.

Posisi penyerang: pihak luar tanpa akun ke host, aset statis, atau file download program. Satu request sering cukup, tanpa timing khusus.

Batas keamanan yang ditembus: dari request penyerang ke cache bersama, lalu ke pengunjung berikutnya, halaman repo publik, aset script, dan file download yang dipercaya user.

Bentuk bukti yang dibayar: request bersih sesudahnya menerima error, redirect loop, aset kosong, atau halaman rusak dari cache, persisten untuk user lain, dan radiusnya terukur. Shopify menaikkan nominal dari 1.300 menjadi 6.300 dolar AS sesudah radius banyak host terbukti. CPDoS berulang kali dibayar walau DoS umum dilarang program, asal PoC aman memakai cache buster saat pengujian dan dampak persisten lintas user terbukti pada URL bersih.

Batas versi yang cuma dihargai rendah atau informasional: racun hanya hidup di URL cache buster yang tidak pernah diminta user sah, error singkat satu edge yang merupakan negative caching bawaan CDN, elemen pinggiran tumbang di bawah satu menit, dan header yang hanya terpantul di respons penyerang sendiri. Di program yang menulis pengecualian DoS untuk cache poisoning, pola ini mati total kecuali dieskalasi jadi XSS atau dampak lain.

Daftar cek varian:

1. Inventaris header yang mengubah respons, forwarded scheme, forwarded port, forwarded ssl, method override, Content-Type tidak valid, Authorization tidak valid, Accept-Version, dan header internal framework.
2. Uji status yang cacheable secara default, terutama redirect 301, error 403 dan 404 dari storage, error 501 origin, dan error page yang bisa dipaksa berstatus 200.
3. Petakan segmen cache bersama, user logout, bahasa, encoding, dan cookie apa saja yang masuk atau tidak masuk cache key.
4. Prioritaskan aset script, file download, halaman login, dan host utama sebelum halaman pinggiran, karena permukaan menentukan harga.
5. Ukur umur entri, jumlah edge yang kena, dan apakah URL bersih benar benar menerima racunnya dari jaringan lain.
6. Baca kebijakan DoS dan cache poisoning program sebelum menguji, lalu siapkan jalur eskalasi bila CPDoS saja dikecualikan.

## Kartu 2. Forwarded host masuk cache jadi link, redirect, atau script penyerang

Bukti: 8 report, 5 program bernama. Shopify, Glassdoor, GSA Bounty, InnoGames, Discourse. Nominal jelas yang terbaca 200 sampai 3.000 dolar AS.

Report yang dibaca:

1. Program privat 21 subdomain, 3.000 dolar AS. X-Forwarded-Host dipercaya pada redirect 301 sehingga file JavaScript bisa diarahkan ke JavaScript milik penyerang di situs utama dan lebih dari 21 subdomain. https://www.youst.in/research/cache-poisoning-at-scale
2. Shopify themes, 2.900 dolar AS. Host berisi domain yang sama dengan port yang tidak dibuka masuk respons tersimpan cache dan user berikutnya diarahkan ke port mati. https://hackerone.com/reports/1096609
3. Glassdoor Award, 1.700 dolar AS. Parser path yang beda mengubah self XSS jadi stored XSS di URL Award bersih, anggota ini jembatan parser dan tumpang tindih Kartu 5, bukan forwarded host murni. https://bugbounty.wiki/r/glassdoor-caching-the-un-cacheables-abusing-url-parser-confusions-web-cache-pois
4. Shopify partners blog, 1.000 dolar AS. X-Forwarded-Host mengubah halaman tersimpan cache di domain utama shopify.com dan dibayar sebagai pengecualian eligibility karena radiusnya. https://hackerone.com/reports/977851
5. GSA catalog.data.gov, 750 dolar AS. X-Forwarded-Host masuk atribut root aplikasi, JavaScript mengambil JSON dari domain penyerang dan menulisnya ke DOM tanpa escape, responsnya disimpan CloudFront. https://hackerone.com/reports/303730
6. InnoGames, 550 dolar AS. Path bahasa huruf kapital digabung X-Forwarded-Host menghasilkan redirect 301 yang masuk cache, report ini tumpang tindih Kartu 5. https://hackerone.com/reports/960618
7. Discourse, 256 dolar AS. Payload X-Forwarded-Host terpantul dan tersimpan cache satu menit, request berikutnya menerima payload itu. https://hackerone.com/reports/394016
8. Program privat CloudFront, 200 dolar AS. X-Forwarded-Host masuk link halaman tersimpan cache, eskalasi XSS gagal karena filter, dampak berhenti di pengalihan link. https://bugbounty.wiki/r/writeups-web-cache-poisoning-worth-it

Root cause: aplikasi mempercayai nilai host dari header forwarded atau Host yang lolos validasi domain, lalu nilai itu mengalir ke redirect, link halaman, sumber script, atau konfigurasi JavaScript tanpa masuk cache key. Satu pertanyaan menentukan harga kartu ini, ke mana nilai host yang dipercaya itu mengalir. Mengalir ke script atau konfigurasi JavaScript berarti stored XSS dan harga ribuan. Mengalir ke link saja berarti ratusan. Mengalir ke port mati berarti DoS.

Posisi penyerang: pihak luar tanpa akun ke domain utama atau subdomain program.

Batas keamanan yang ditembus: dari header penyerang ke halaman tersimpan cache di domain resmi, lalu ke browser pengunjung berikutnya dan subdomain lain yang berbagi pola yang sama.

Bentuk bukti yang dibayar: pengunjung bersih menerima halaman domain resmi yang menunjuk script, JSON, atau redirect pilihan penyerang, dengan rantai sampai eksekusi script terbukti pada kasus GSA dan program privat 21 subdomain. Shopify membayar report partners blog sebagai pengecualian karena halaman domain utama bisa diubah penyerang untuk pengunjung berikutnya.

Batas versi yang cuma dihargai rendah atau informasional: host hanya terpantul di respons penyerang sendiri tanpa masuk cache bersama, dampak berhenti di link tanpa script, jendela cache hanya satu menit dan butuh kombinasi header yang sama seperti Discourse 256 dolar AS, dan program yang menulis host header injection sebagai non qualifying. Subdomain yang menjalankan produk pihak ketiga juga bisa ditolak program pemilik domain, reportnya harus masuk ke program produknya.

Daftar cek varian:

1. Telusuri aliran nilai host ke Location redirect, href link, sumber script, dan konfigurasi JavaScript di halaman tersimpan cache.
2. Uji varian port pada Host yang valid, karena validasi domain saja tidak menangkap port mati.
3. Gabungkan forwarded scheme dan forwarded host, pola Shopify dan program privat menunjukkan gabungannya menaikkan DoS jadi stored XSS.
4. Hitung radius subdomain yang berbagi middleware dan konfigurasi cache yang sama.
5. Uji encoding dan karakter penutup konteks pada nilai host yang masuk atribut dan konfigurasi JavaScript.
6. Buktikan pengunjung bersih dari jaringan lain menerima halaman beracun, lalu cek pengecualian host header dan produk pihak ketiga di kebijakan program.

## Kartu 3. Desync mengantar respons beracun ke request bersih user lain

Bukti: 8 report, 4 program bernama ditambah 1 program tidak disebut. PayPal, Airbnb, Microsoft, Goldman Sachs, dan program tidak disebut Kettle. Nominal jelas yang terbaca 100 sampai 25.200 dolar AS. Ini pola termahal kelas ini dan silangnya request smuggling, reportnya tidak dihitung dobel di fondasi kelas ini.

Report yang dibaca:

1. PayPal lewat Akamai, 25.200 dolar AS. Header Connection menamai Content-Length sebagai hop by hop, tier proxy beda membaca batas request, dan respons request selundupan disimpan cache edge. https://medium.com/@jacopotediosi/worldwide-server-side-cache-poisoning-on-all-akamai-edge-nodes-50k-bounty-earned-f97d80f3922b
2. PayPal signin bypass, 20.000 dolar AS. Bypass report sebelumnya memakai smuggling yang mengubah page request jadi cached redirect dan mengembalikan stored XSS di signin. https://hackerone.com/reports/510152
3. PayPal signin, 18.900 dolar AS. Smuggling membuat cache menyimpan respons berisi payload untuk URL signin, user sah yang meminta URL bersih menerima payload itu. https://hackerone.com/reports/488147
4. Airbnb lewat Akamai, 14.875 dolar AS. Teknik hop by hop yang sama dibayar program kedua sesudah dampak di host Airbnb terbukti. https://medium.com/@jacopotediosi/worldwide-server-side-cache-poisoning-on-all-akamai-edge-nodes-50k-bounty-earned-f97d80f3922b
5. Microsoft Azure Front Door redirect, 10.000 dolar AS. URL absolut request selundupan memengaruhi konstruksi redirect request bersih user lain sampai Location mengarah ke hostname penyerang. https://malicious.group/smuggling-through-the-front-door-achieving-global-redirect-poisoning-at-the-edge/
6. Microsoft Azure Front Door error page, 10.000 dolar AS. Bypass fix pertama, Host hasil smuggling dipakai template error tanpa escape dan respons beracun terkirim ke request bersih user lain jadi XSS nol klik. https://malicious.group/smuggling-through-the-front-door-achieving-0-click-xss-with-cache-poisoning/
7. Program tidak disebut Kettle, 7.500 dolar AS. User-Agent lama membuat origin membalas halaman update browser yang menimpa entri cache halaman normal, ditemukan saat pengujian desync dan ikut hitungan pola ini di riset. https://portswigger.net/research/responsible-denial-of-service-with-web-cache-poisoning
8. Goldman Sachs lewat Akamai, 100 dolar AS. Teknik Akamai yang sama dibayar kecil di program ini, harga ditentukan bukti dampak di host program itu sendiri. https://medium.com/@jacopotediosi/worldwide-server-side-cache-poisoning-on-all-akamai-edge-nodes-50k-bounty-earned-f97d80f3922b

Root cause: dua tier, entah edge dan origin atau dua tier proxy CDN, beda membaca batas request. Sisa request penyerang dibaca sebagai request kedua, lalu respons selundupan, redirect selundupan, atau template error hasil smuggling disimpan cache bersama atau disajikan ke request bersih berikutnya. Cache adalah penguatnya, reflected dan desync sesaat berubah jadi stored untuk user yang tidak membuka link payload.

Posisi penyerang: pihak luar yang bisa mengirim request malformed ke host di belakang CDN atau edge platform. Korban tidak membuka link payload dan tidak butuh posisi man in the middle.

Batas keamanan yang ditembus: dari koneksi penyerang ke cache edge dan routing bersama, lalu ke halaman signin, origin situs pelanggan, dan browser user berikutnya di region yang sama atau lebih luas.

Bentuk bukti yang dibayar: klien bersih dari jaringan lain menerima redirect pilihan penyerang atau script jalan di origin korban, bukan hanya koneksi penyerang sendiri yang kacau. Incomplete fix dibayar lagi pada PayPal dan Microsoft sesudah bypass terbukti. Satu bug infrastruktur CDN bisa dibayar berkali kali oleh tiap program yang hostnya terdampak, selama tiap report membuktikan dampak di host program itu.

Batas versi yang cuma dihargai rendah atau informasional: desync hanya mengacaukan koneksi penyerang sendiri, respons beracun tidak pernah sampai ke request bersih, dan klaim radius global tanpa bukti dampak lokal. Teknik yang sama dibayar 25.200 dolar AS di PayPal dan 100 dolar AS di Goldman Sachs, jadi kebaruan teknik bukan penentu harga.

Daftar cek varian:

1. Petakan tier yang membaca request, edge CDN, tier proxy berikutnya, load balancer, dan origin, lalu cari beda tafsir batas request antar tier.
2. Uji header Connection yang menamai header batas body sebagai hop by hop, dan varian Transfer-Encoding yang dibaca beda antar tier.
3. Telusuri URL absolut dan Host hasil smuggling ke konstruksi redirect dan template error, dua permukaan yang dibayar Microsoft.
4. Sesudah fix, uji template dan permukaan lain yang masih memakai nilai hasil smuggling, karena fix pertama sering menutup satu template saja.
5. Buktikan dengan klien bersih dari jaringan lain yang meminta URL bersih, catat region edge dan umur entri beracunnya.
6. Untuk bug CDN bersama, buktikan dampak di host tiap program secara terpisah sebelum mengklaim radius ke program lain.

## Kartu 4. Web cache deception ekstensi statis membocorkan respons terautentikasi

Bukti: 10 report, 7 program bernama. OpenAI, PayPal, Shopify, Postmates, Algolia, Vanilla, Medium. Nominal jelas yang terbaca 100 sampai 6.500 dolar AS. Semua anggota kartu ini berlabel deception, bukan poisoning murni.

Report yang dibaca:

1. OpenAI ChatGPT, 6.500 dolar AS. CDN tidak menormalisasi path traversal ter-encode sedangkan origin menormalisasikannya, endpoint API sensitif masuk cache di bawah URL yang terlihat publik dan auth token korban dipakai mengambil alih akun. https://nokline.github.io/bugbounty/2024/02/04/ChatGPT-ATO.html
2. PayPal myaccount, 3.000 dolar AS. URL akun ditambah nama file css yang tidak ada, origin tetap menyajikan halaman akun dan cache menyimpannya karena ekstensinya terlihat statis. https://omergil.blogspot.com/2017/02/web-cache-deception-attack.html
3. Program tidak disebut ekstensi avif, 1.750 dolar AS. Ekstensi statis di URL akun membuat email, nama, role, user ID, dan CSRF token korban terbaca lintas akun dari body respons 404. https://bugbounty.wiki/r/writeups-my-first-two-valid-and-rewarded-web-cache-deceptions-earning-2250
4. Shopify help, 800 dolar AS. Nama acak berekstensi css membuat halaman error terautentikasi berisi nama, email, foto profil, dan CSRF token masuk cache dan terbaca tanpa cookie dari IP lain. https://hackerone.com/reports/1271944
5. Postmates akun, 500 dolar AS. Path acak berekstensi css membuat informasi user login tersimpan cache. https://hackerone.com/reports/492841
6. Program tidak disebut route php, 500 dolar AS. Nama file js yang tidak ada sesudah route php membuat email, telepon, alamat, dan identifier sesi korban tersimpan cache, takeover gagal karena cookie autentikasi kedua tidak ikut terbaca. https://bugbounty.wiki/r/writeups-my-first-two-valid-and-rewarded-web-cache-deceptions-earning-2250
7. Algolia akun, 400 dolar AS. URL file css acak membuat informasi pribadi user terautentikasi tersimpan cache dan terbaca penyerang sesudahnya. https://hackerone.com/reports/1530066
8. Program privat token API, 250 dolar AS. Halaman profil ditambah nama file css menyimpan user ID dan token API di cache, tokennya dipakai membaca inbox dan mengganti foto korban. https://bugbounty.wiki/r/writeups-web-cache-deception-to-api-endpoint-attack-using-cached-token-header
9. Vanilla pesan pribadi, 150 dolar AS. Path pesan pribadi ditambah resource statis yang tidak ada membuat konten sensitif tersimpan cache. https://hackerone.com/reports/593712
10. Medium username png, 100 dolar AS. Username berakhiran png membuat profil terlihat seperti file gambar, cache menyimpan CSRF token dan info user login korban selama empat jam. https://bugbounty.wiki/r/medium-cache-deception-how-i-discovered-a-vulnerability-in-medium-and-helped

Root cause: cache memutuskan sebuah URL adalah file statis dari ekstensi atau bentuk pathnya, sedangkan origin tetap menyajikan respons dinamis terautentikasi untuk URL itu, termasuk halaman error yang memuat data user login. Respons pribadi itu lalu disimpan di bawah kunci publik dan bisa dibaca penyerang tanpa kredensial korban. Armor cache deception sering hanya menjaga daftar ekstensi dan path tertentu, sehingga ekstensi gambar modern, username yang terlihat seperti file, dan halaman error adalah celah yang berulang.

Posisi penyerang: pembuat link untuk korban yang sedang login, kadang pemilik akun di platform yang sama. Korban membuka link, penyerang membaca salinan cache sesudahnya.

Batas keamanan yang ditembus: dari sesi dan data pribadi korban ke cache publik yang bisa dibaca tanpa login, sampai auth token, CSRF token, inbox, dan profil korban.

Bentuk bukti yang dibayar: isi bocoran terbaca lintas akun atau tanpa cookie dari jaringan lain, dan tokennya benar benar bisa dipakai. Auth token yang berujung account takeover dibayar 6.500 dolar AS, email dan CSRF token dibayar 800 sampai 1.750 dolar AS, data pribadi saja dibayar 100 sampai 500 dolar AS. Rantai token sampai aksi akun terbukti pada program privat walau nominalnya kecil.

Batas versi yang cuma dihargai rendah atau informasional: bocoran hanya keadaan akun bernilai rendah tanpa token atau data pribadi yang bisa dipakai, identifier sesi bocor tetapi takeover gagal, dan syarat korban membuka link dengan isi bocoran terbatas. Harga juga mengikuti tabel program, pesan pribadi Vanilla hanya 150 dolar AS dan token Medium hanya 100 dolar AS walau isinya sensitif.

Daftar cek varian:

1. Uji ekstensi statis di route dinamis terautentikasi, css, js, png, ico, dan ekstensi gambar modern seperti avif yang sering lolos daftar lindung.
2. Uji identitas user yang terlihat seperti file statis, username dan slug berakhiran ekstensi gambar.
3. Periksa halaman error terautentikasi, karena body 404 sering memuat nama, email, dan CSRF token user login.
4. Uji path traversal ter-encode dan pemisah path lain yang dinormalisasi origin tetapi tidak dinormalisasi CDN, anggota OpenAI tumpang tindih Kartu 5.
5. Buktikan token hasil cache bisa dipakai, rantai sampai aksi akun atau takeover dengan akun dummy sendiri sebagai korban.
6. Baca salinan cache tanpa cookie dari jaringan lain dan ukur umur entrinya, jangan berhenti di respons korban sendiri.

## Kartu 5. Normalisasi cache dan origin beda, respons salah masuk kunci sah

Bukti: 6 report, 5 program bernama. OpenAI, Shopify, Glassdoor, Cloudflare, InnoGames. Nominal jelas yang terbaca 500 sampai 6.500 dolar AS.

Report yang dibaca:

1. OpenAI ChatGPT, 6.500 dolar AS. Path traversal ter-encode dinormalisasi origin tetapi tidak dinormalisasi CDN, auth token masuk cache publik, report ini tumpang tindih Kartu 4. https://nokline.github.io/bugbounty/2024/02/04/ChatGPT-ATO.html
2. Shopify CDN backslash, 3.800 dolar AS. Cache menganggap backslash sama dengan slash saat membuat kunci, origin membalas 404, dan error itu disimpan di bawah kunci file JavaScript sah. https://hackerone.com/reports/1695604
3. Glassdoor Award, 1.700 dolar AS. Frontend menormalisasi dot segment sebelum mencocokkan aturan cache sedangkan backend tidak, respons berisi payload disimpan di bawah kunci Award, report ini tumpang tindih Kartu 2. https://bugbounty.wiki/r/glassdoor-caching-the-un-cacheables-abusing-url-parser-confusions-web-cache-pois
4. Cloudflare header overflow, 1.250 dolar AS. Melewati 94 header membuat header sesudah titik overflow, termasuk header yang seharusnya masuk cache key, tidak dievaluasi untuk kunci dan WAF semua pelanggan. https://hackerone.com/reports/3027461
5. InnoGames, 550 dolar AS. Parameter bahasa di path diturunkan hurufnya backend, kombinasi path huruf kapital dan forwarded host menghasilkan redirect yang masuk cache, report ini tumpang tindih Kartu 2. https://hackerone.com/reports/960618
6. Shopify Linkpop, 500 dolar AS. Path produk Amazon yang dimanipulasi membuat cache backend mengikat data produk penyerang ke identifier produk korban. https://hackerone.com/reports/1848940

Root cause: cache dan origin tidak sepakat membaca input yang sama. Backslash lawan slash, dot segment, huruf kapital lawan huruf kecil, traversal ter-encode, dan identifier produk dibaca satu pihak sebagai kunci sah dan pihak lain sebagai respons error atau respons milik orang lain. Header overflow Cloudflare adalah versi batas jumlahnya, header ter-key gugur dari evaluasi sehingga input yang seharusnya membedakan kunci jadi tidak membedakan apa apa. Nilai kartu ini adalah daftar permukaan uji normalisasi, bukan satu mekanisme tunggal.

Posisi penyerang: pihak luar tanpa akun pada kebanyakan anggota, user Linkpop pada anggota cache data backend.

Batas keamanan yang ditembus: dari URL atau header penyerang ke kunci aset sah, halaman sah, token sesi, katalog produk user lain, dan konfigurasi cache key semua pelanggan CDN.

Bentuk bukti yang dibayar: request normal berikutnya ke URL bersih menerima 404 menggantikan file JavaScript sah, stored XSS di URL bersih, token korban dari cache publik, atau produk penyerang dari identifier korban. Radius lintas layanan menaikkan harga Shopify CDN, sedangkan bug platform CDN sendiri dibayar relatif kecil dibanding radiusnya.

Batas versi yang cuma dihargai rendah atau informasional: perbedaan normalisasi hanya mengubah respons URL penyerang sendiri tanpa tabrakan kunci dengan URL sah, dampak identifier terbatas pada satu platform pihak ketiga seperti Linkpop 500 dolar AS, dan klaim normalisasi tanpa bukti request bersih kena. Tanpa tabrakan kunci yang terbukti, ini baru keanehan parser, bukan cache poisoning.

Daftar cek varian:

1. Uji pasangan backslash dan slash, dot segment, dan pemisah path lain pada aset statis dan route dinamis.
2. Bandingkan normalisasi huruf kapital di cache key dengan nilai mentah yang diteruskan ke backend, termasuk parameter bahasa di path.
3. Uji traversal ter-encode dan encoding berlapis yang dinormalisasi origin tetapi lolos aturan cache CDN.
4. Uji batas jumlah header, apakah header ter-key dan aturan WAF masih dievaluasi sesudah titik overflow.
5. Uji pengikatan identifier di cache data backend, apakah data penyerang bisa menempel ke identifier korban.
6. Buktikan tabrakan kuncinya, request bersih ke URL sah menerima respons salah dari cache sesudah satu request penyerang.

## Pola cadangan

Pola cache data backend logika bisnis, lemah sebagai kartu sendiri. Bukti 1 report, Shopify Linkpop 500 dolar AS, yang diracuni data bersama di backend bukan halaman. Reportnya ikut Kartu 5 sebagai anggota normalisasi identifier, tetapi pola logika bisnisnya sendiri belum cukup report buat kartu kuat.

Pola cache key hampir kosong, lemah sebagai kartu sendiri. Bukti 1 report program tidak disebut 1.000 dolar AS, query, path, dan hampir semua header tidak masuk kunci sehingga teks penyerang menggantikan halaman utama. Pelajarannya masuk Kartu 1 sebagai kasus ekstrem, dan kasus ini awalnya ditutup N/A lalu dibayar sesudah izin poison staging dan video PoC user sah menerima teks penyerang.

Pola halaman blokir WAF masuk cache, lemah sebagai kartu sendiri. Bukti 1 report Tesla 300 dolar AS di daftar ini, reportnya ikut Kartu 1. Halaman blokir dan error WAF yang lupa diberi cache control tetap permukaan uji yang murah dicoba.

Report kuat yang belum membentuk pola, jangan jadikan kartu. PayPal Transfer-Encoding tidak valid mengganti file JavaScript inti jadi error tersimpan cache dibayar 9.700 dolar AS satu report, dan Postmates parameter requester_type meracuni halaman login berisi JWT dibayar 1.500 dolar AS satu report. Keduanya bukti bahwa permukaan script inti dan halaman login menaikkan harga, tetapi masing masing baru satu report di fondasi ini.

Report mekanisme tidak publik, bukan bukti pola mana pun. Netflix 10.000 dolar AS dan Mail.ru 400 dolar AS dihitung di fondasi 47 karena nominal dan status bayarnya dinyatakan sumbernya, tetapi mekanismenya tidak dibuka, jadi keduanya tidak masuk kartu mana pun.

## Batas negatif yang mengikat semua kartu

Empat belas kasus negatif atau batas diringkas di file riset negatif, terdiri dari 4 kasus individual berstatus akhir tidak dibayar, 1 kasus awalnya N/A lalu dibayar sesudah bukti diperkuat, dan 9 kasus kebijakan program. Batas berulangnya satu, dampak ke user lain harus terbukti.

Kasus individualnya menunjukkan bukti apa yang kurang. Twitter tidak mempatch dan tidak membayar CPDoS aset twimg lewat Range header tidak valid. Nextcloud menolak cache poisoning subdomain help karena Discourse pihak ketiga, report yang sama dibayar 256 dolar AS di program Discourse. GitHub menutup CPDoS npm registry sebagai informative walau ada token apresiasi 500 dolar AS, karena reproduksi dinilai tidak konsisten dan radiusnya tidak terbukti angka request yang kena. Semrush menutup web cache deception earning state sebagai informative. Kasus CloudFront awalnya N/A lalu dibayar 1.000 dolar AS sesudah izin poison staging membuktikan user sah menerima teks penyerang.

Kebijakan program menunjukkan gerbang yang tertulis sebelum report dikirim. Dyson menolak cache poisoning yang bergantung cache buster acak, hanya URL aset standar tanpa parameter arbitrer yang dinilai. Epic Games hanya mengakui cache poisoning atau deception yang kena user lain beda IP atau browser dan persisten untuk banyak target. Capital One menaruh cache poisoning berujung DoS di luar scope, yang berujung XSS dinilai kasus per kasus. Marriott menaruh web cache poisoning di daftar luar scope tanpa membedakan dampak. Trello di Bugcrowd mengecualikan HTTP dan DNS cache poisoning secara khusus, pola kalimat pengecualian standar di banyak program Bugcrowd. Swiss Post di YesWeHack menaruh cache poisoning sebagai non qualifying kecuali terbukti jadi stored XSS. Ninja Kiwi di Intigriti menolak CDN cache poisoning singkat lewat querystring custom tanpa dampak ke traffic sah. Fifth Third Bank menjelaskan negative caching Akamai 400 selama 10 detik di satu edge adalah baseline platform, bukan kerentanan. Starbucks mengecualikan cache poisoning berdampak DoS atau risiko minimal, contohnya elemen berdampak rendah tumbang di bawah satu menit.

Pelajaran gabungannya, membaca kebijakan program sebelum menguji sama pentingnya dengan menemukan bugnya di kelas ini. Pola yang sama dibayar ribuan di satu program dan mati total di program yang menulis pengecualiannya. Report yang lolos selalu membawa tiga angka, URL bersih yang diracuni, umur entri beracunnya, dan bukti user lain dari jaringan lain benar benar kena.

## Ringkasan hitungan kelas

47 report berbayar nominal jelas, rentang 100 sampai 25.200 dolar AS, 37 report dari 24 program bernama dan 10 report programnya diredaksi atau tidak disebut. Deception menyumbang 10 report, desync menyumbang 8 report, sisanya 29 report poisoning dan CPDoS termasuk 2 report mekanisme tidak publik. Bugcrowd, Intigriti, dan YesWeHack 0 report individual bernominal di daftar inti. Pembanding negatif 14 kasus, 4 kasus individual tidak dibayar, 1 kasus N/A lalu dibayar, dan 9 kasus kebijakan program.

Kartu kuat 5, tiap kartu minimal 5 report dan minimal 3 program bernama. Kartu 1 header unkeyed 13 report, Kartu 2 forwarded host 8 report, Kartu 3 desync 8 report, Kartu 4 deception 10 report, Kartu 5 normalisasi 6 report. Jumlah keanggotaan kartu 45, tetapi 3 report masuk dua kartu, OpenAI ChatGPT di Kartu 4 dan 5, Glassdoor di Kartu 2 dan 5, dan InnoGames di Kartu 2 dan 5, jadi report unik di dalam kartu 42. Lima report fondasi di luar kartu adalah PayPal script inti 9.700 dolar AS, Netflix 10.000 dolar AS, Postmates halaman login 1.500 dolar AS, CloudFront cache key hampir kosong 1.000 dolar AS, dan Mail.ru 400 dolar AS. Total uniknya 42 tambah 5 sama dengan 47, tanpa hitung dobel. Silang smuggling pada Kartu 3 juga tidak dihitung dobel, report yang sama di file smuggling adalah report yang sama, bukan report tambahan.
