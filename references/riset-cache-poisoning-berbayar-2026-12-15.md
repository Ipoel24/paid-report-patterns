# Riset report cache poisoning berbayar, 15 Des 2026

## Angka dulu

47 report inti terverifikasi berbayar dengan nominal jelas per report. Dari jumlah itu 37 report berasal dari 24 program bernama, yaitu PayPal, Airbnb, Microsoft, Netflix, GitHub, OpenAI, Shopify, GitLab, HackerOne, Exodus, Bitbucket, Glassdoor, Postmates, Cloudflare, GSA Bounty, InnoGames, Instagram, Algolia, Mail.ru, Tesla, Discourse, Vanilla, Medium, dan Goldman Sachs. Sepuluh report lain programnya diredaksi atau tidak disebut di writeup, jadi reportnya dihitung tetapi programnya tidak ikut hitungan program.

Kelas ini tipis di data publik. bugbounty.wiki mencatat 314 report disclosed kelas web cache poisoning dan deception, tetapi daftar berbayarnya hanya menampilkan 24 entri bernominal dan beberapa entri adalah total beberapa report. Angka 47 di file ini tercapai sesudah total itu dipecah per report dan report cache yang diklasifikasikan platform sebagai smuggling, XSS, DoS, atau info disclosure ikut ditarik masuk. Tanpa pemecahan dan penarikan silang kelas itu, daftar inti akan jauh di bawah target.

Batas kelas yang dipakai. Cache poisoning dihitung bila respons yang dibentuk input penyerang, error penyerang, redirect penyerang, atau respons hasil desync disimpan cache bersama lalu disajikan ke user lain atau menggantikan aset sah. Web cache deception ikut dihitung sebagai keluarga cache yang sama dan selalu dilabeli deception, karena bugbounty.wiki menggabungkan keduanya dalam satu kelas dan pola bayarnya saling menguatkan. Build cache CI, DNS cache, dan browser cache tidak dihitung. Report yang nominalnya hanya total gabungan tidak dihitung sebagai satu report, totalnya dipecah bila sumber menyebut nominal per report dan dibuang ke bagian tidak dihitung bila tidak bisa dipecah.

Catatan sumber apa adanya. Pintu masuk utama bugbounty.wiki kelas cache urut bounty, daftar disclosed HackerOne, writeup peneliti, dan kebijakan program yang menyebut angka bayar nyata. Bugcrowd, Intigriti, dan YesWeHack dicari untuk report individual berbayar, yang ketemu adalah halaman program dan pengecualian kebijakan, bukan report individual dengan nominal terbaca, jadi ketiganya 0 di daftar inti dan muncul di file negatif. Ada dua jebakan nominal yang ditemukan dan dikoreksi di file ini. Report Shopify 977851 dibayar 1.000 dolar AS menurut HackerOne, bukan 6.300 dolar AS seperti ditulis beberapa skill turunan, angka 6.300 dolar AS adalah report Shopify lain dari writeup Youstin dengan mekanisme x-forwarded-scheme. Report GitLab assets dibayar 4.850 dolar AS menurut writeup penelitinya, bukan 2.500 dolar AS seperti ditulis skill turunan, nominal di HackerOne reportnya sendiri tidak tampil.

## Daftar inti

### 1. PayPal lewat Akamai, hop by hop header membuat respons smuggling ter-cache di edge

Platform program PayPal, writeup peneliti 2022. Payout 25.200 dolar AS.
URL asli https://medium.com/@jacopotediosi/worldwide-server-side-cache-poisoning-on-all-akamai-edge-nodes-50k-bounty-earned-f97d80f3922b

Posisi penyerang pihak luar ke host PayPal di belakang Akamai. Batas yang ditembus cache edge Akamai dan user berikutnya di region yang sama. Mekanismenya header Connection menamai Content-Length sebagai hop by hop, proxy tier pertama membuangnya, tier berikutnya membaca body sebagai request kedua, dan respons request selundupan itu disimpan cache edge. Bukti dampaknya poisoned response tersaji server side lintas edge node, bukan hanya di browser penyerang. Diterima karena satu desync di infrastruktur CDN berubah jadi konten penyerang untuk user sah. Silangnya request smuggling, inti bayarnya cache poisoning di edge.

Pola desync antar tier proxy, respons selundupan masuk cache bersama.

### 2. PayPal signin, bypass report sebelumnya mengembalikan stored XSS lewat cache

Platform HackerOne. Disclosed 7 Agu 2019. Payout 20.000 dolar AS.
URL asli https://hackerone.com/reports/510152

Posisi penyerang pihak luar ke permukaan PayPal. Batas yang ditembus halaman signin paypal.com dan sesi user sah. Mekanismenya bypass report 488147 memakai request smuggling yang mengubah page request jadi cached redirect, sehingga user sah menerima konten penyerang termasuk di signin. Bukti dampaknya stored XSS di halaman login utama menurut ringkasan program. Diterima karena konten penyerang tampil di origin paling sensitif tanpa korban membuka link payload. Silangnya request smuggling dan XSS, inti tembusnya respons beracun yang disimpan dan disajikan ulang.

Pola incomplete fix desync, cached redirect jadi stored XSS.

### 3. PayPal signin, stored XSS via cache poisoning

Platform HackerOne. Disclosed 7 Agu 2019. Payout 18.900 dolar AS.
URL asli https://hackerone.com/reports/488147

Posisi penyerang pihak luar yang bisa mengirim request malformed ke stack PayPal. Batas yang ditembus halaman signin dan browser user berikutnya. Mekanismenya smuggling membuat cache menyimpan respons berisi payload untuk URL signin, lalu user sah yang meminta URL bersih menerima payload itu. Bukti dampaknya script jalan di origin signin korban. Diterima karena reflected berubah jadi stored lewat cache, korban tidak perlu membuka link berisi payload. Silangnya smuggling dan XSS.

Pola cache mengubah reflected jadi stored di origin sensitif.

### 4. Airbnb lewat Akamai, teknik hop by hop yang sama dibayar program kedua

Platform program Airbnb, writeup peneliti 2022. Payout 14.875 dolar AS.
URL asli https://medium.com/@jacopotediosi/worldwide-server-side-cache-poisoning-on-all-akamai-edge-nodes-50k-bounty-earned-f97d80f3922b

Posisi penyerang pihak luar ke host Airbnb di belakang Akamai. Batas yang ditembus cache edge dan user Airbnb berikutnya. Mekanismenya sama dengan report PayPal di atas, Connection header membuat tier Akamai beda membaca batas request dan respons selundupan ter-cache. Bukti dampaknya poisoned response di edge untuk host program ini. Diterima sebagai report terpisah oleh program terpisah dengan nominal terpisah, jadi dihitung sendiri. Pelajarannya satu bug infrastruktur CDN bisa dibayar berkali kali oleh tiap program yang hostnya terdampak, selama tiap report membuktikan dampak di host program itu.

Pola satu bug CDN, banyak program membayar masing masing.

### 5. Microsoft Azure Front Door, desync meracuni redirect user lain

Platform Microsoft MSRC. Dilaporkan 27 Apr 2025. Payout 10.000 dolar AS.
URL asli https://malicious.group/smuggling-through-the-front-door-achieving-global-redirect-poisoning-at-the-edge/

Posisi penyerang pihak luar yang mengirim request malformed ke hostname di belakang Azure Front Door. Batas yang ditembus routing edge dan browser user berikutnya. Mekanismenya komponen edge dan downstream beda membaca batas request, URL absolut dari request selundupan memengaruhi konstruksi redirect untuk request bersih user lain, Location mengarah ke hostname Azure Front Door milik penyerang. Bukti dampaknya klien bersih dari jaringan lain menerima redirect pilihan penyerang, MSRC case VULN-152925. Diterima karena korban tidak membuka link payload dan tidak butuh posisi man in the middle.

Pola desync edge, redirect korban dipilih penyerang.

### 6. Microsoft Azure Front Door, bypass fix pertama jadi XSS nol klik lewat error page

Platform Microsoft MSRC. Dilaporkan 4 Jul 2025, bounty 28 Agu 2025. Payout 10.000 dolar AS.
URL asli https://malicious.group/smuggling-through-the-front-door-achieving-0-click-xss-with-cache-poisoning/

Posisi penyerang pihak luar ke hostname di belakang Azure Front Door. Batas yang ditembus origin situs pelanggan dan browser user berikutnya. Mekanismenya desync yang sama bertahan sesudah fix redirect, Host hasil smuggling dipakai template error Azure tanpa escape, respons 400 beracun terkirim ke request bersih user lain. Bukti dampaknya klien bersih menerima halaman berisi payload dan script jalan di origin korban, MSRC case 99278 VULN-157984. Diterima karena incomplete fix terbukti dengan report dan bounty kedua. Silangnya smuggling dan XSS.

Pola fix menutup satu template, desync mencari template lain.

### 7. Netflix, cache poisoning di host berdampak tinggi

Platform HackerOne, angka dari kebijakan program yang menyebut angka nyata dari report yang sudah dibayar. Payout 10.000 dolar AS.
URL asli https://hackerone.com/netflix

Posisi penyerang dan mekanisme rinci tidak dibuka program. Batas yang ditembus host produksi berdampak tinggi menurut kebijakan Netflix, yang juga menyatakan pernah membayar cache poisoning di host produksi dan menaruh cache poisoning sebagai focus area. Bukti dampaknya hanya pernyataan program bahwa angka itu diambil dari report yang ditutup dan dibayar. Diterima masuk daftar karena nominal dan status bayarnya dinyatakan program sendiri, tetapi report ini tidak dipakai sebagai bukti mekanisme pola mana pun. Catatan apa adanya, ini report paling tipis buktinya di daftar inti.

Pola host produksi berdampak tinggi menaikkan harga kelas ini.

### 8. PayPal, Transfer-Encoding tidak valid mengganti file JavaScript penting jadi error ter-cache

Platform HackerOne. Disclosed 23 Okt 2019. Payout 9.700 dolar AS.
URL asli https://hackerone.com/reports/622122

Posisi penyerang pihak luar ke paypal.com dan paypalobjects.com. Batas yang ditembus file JavaScript inti yang dimuat user PayPal. Mekanismenya header Transfer-Encoding tidak valid membuat origin membalas 501 Not Implemented, respons error itu ter-cache menggantikan file JavaScript sah. Bukti dampaknya fungsi inti PayPal rusak untuk user berikutnya menurut writeup PortSwigger. Diterima dengan tier tertinggi program walau dampaknya DoS, karena aset yang diracuni adalah script inti, bukan halaman pinggiran.

Pola error response menggantikan aset script inti.

### 9. GitHub, header Content-Type tidak valid meracuni halaman repo untuk user logout

Platform program GitHub, writeup peneliti 23 Des 2021. Payout 7.500 dolar AS.
URL asli https://www.youst.in/research/cache-poisoning-at-scale

Posisi penyerang pihak luar tanpa akun. Batas yang ditembus halaman repository publik untuk semua pengunjung yang tidak login. Mekanismenya nilai Content-Type request yang tidak valid menghasilkan respons rusak, header itu tidak masuk cache key, dan cookie autentikasi yang masuk cache key membuat semua user logout berbagi satu entri yang sama. Bukti dampaknya repo tidak bisa dibuka user logout sesudah satu request beracun. Diterima sebagai report cache poisoning termahal peneliti ini. Kuncinya unkeyed header bertemu cache key bersama untuk segmen user terbesar.

Pola unkeyed header plus cache key bersama segmen logout.

### 10. Program tidak disebut Kettle, User-Agent lama menimpa halaman ter-cache jadi halaman update browser

Platform tidak disebut di writeup PortSwigger 24 Okt 2019. Payout 7.500 dolar AS.
URL asli https://portswigger.net/research/responsible-denial-of-service-with-web-cache-poisoning

Posisi penyerang pihak luar yang sedang menguji desync ke target yang tidak boleh disebut. Batas yang ditembus halaman ter-cache target dan user berikutnya. Mekanismenya User-Agent Internet Explorer 9 membuat origin membalas halaman please update your browser, respons itu menimpa entri cache halaman normal karena User-Agent tidak dikunci penuh. Bukti dampaknya halaman normal terganti untuk user lain, ditemukan tidak sengaja saat pengujian desync. Diterima lebih mahal dari report desyncnya sendiri menurut peneliti. Pelajarannya varian respons berdasarkan User-Agent adalah unkeyed input klasik yang masih dibayar.

Pola varian User-Agent tidak masuk cache key.

### 11. OpenAI ChatGPT, wildcard web cache deception mencuri auth token

Platform program OpenAI, writeup 4 Feb 2024. Payout 6.500 dolar AS.
URL asli https://nokline.github.io/bugbounty/2024/02/04/ChatGPT-ATO.html

Posisi penyerang pembuat link untuk korban yang sedang login ChatGPT. Batas yang ditembus sesi dan auth token korban. Mekanismenya CDN tidak menormalisasi path traversal ter-encode, origin menormalisasikannya, sehingga endpoint API sensitif bisa di-cache di bawah URL yang terlihat publik. Bukti dampaknya token korban terbaca dari cache dan dipakai mengambil alih akun. Diterima karena deception berujung account takeover penuh, bukan sekadar email bocor. Labelnya deception, bukan poisoning murni.

Pola parser path CDN dan origin beda, token sesi masuk cache publik.

### 12. Shopify, x-forwarded-scheme membuat redirect loop ter-cache di banyak host

Platform program Shopify, writeup peneliti 23 Des 2021. Payout naik dari 1.300 menjadi 6.300 dolar AS.
URL asli https://www.youst.in/research/cache-poisoning-at-scale

Posisi penyerang pihak luar ke www.shopify.com. Batas yang ditembus host utama, subdomain terlokalisasi, dan apps.shopify.com. Mekanismenya middleware Rack mempercayai x-forwarded-scheme, nilai http menghasilkan redirect 301 ke lokasi yang sama, HTML memang tidak di-cache tetapi respons 301 di-cache secara default, satu request tanpa timing cukup meracuni. Bukti dampaknya redirect loop untuk user sah di banyak host. Diterima dan nominalnya dinaikkan sesudah radius host terbukti lebih luas. Report ini beda dari report Shopify 977851 di bawah, mekanismenya beda dan nominalnya beda.

Pola forwarded scheme dipercaya, redirect 301 selalu cacheable.

### 13. GitLab, x-http-method-override HEAD mengosongkan aset statis ter-cache

Platform HackerOne, nominal dari writeup peneliti. Disclosed 22 Des 2021. Payout 4.850 dolar AS.
URL asli https://hackerone.com/reports/1160407

Posisi penyerang pihak luar ke assets.gitlab-static.net. Batas yang ditembus file statis GitLab untuk semua pengunjung. Mekanismenya bucket Google Cloud menghormati x-http-method-override, nilai HEAD menghasilkan body kosong yang di-cache Fastly menggantikan file asli, method PURGE yang aktif menurunkan kompleksitas serangan. Bukti dampaknya aset statis kosong tersaji dari cache. Diterima tier tertinggi program walau DoS biasanya di luar scope, karena satu header mengosongkan aset bersama.

Pola method override dari header, body kosong masuk cache.

### 14. Shopify CDN, backslash dan slash dibaca beda cache dan origin

Platform HackerOne. Disclosed 4 Jun 2025. Payout 3.800 dolar AS.
URL asli https://hackerone.com/reports/1695604

Posisi penyerang pihak luar ke cdn.shopify.com dan shopify-assets.shopifycdn.com. Batas yang ditembus file statis yang dipakai banyak layanan Shopify. Mekanismenya cache menganggap backslash sama dengan slash saat membuat key, origin membalas 404 untuk path backslash, error 404 itu disimpan di bawah key file sah. Bukti dampaknya file JavaScript sah terganti 404 untuk request normal berikutnya. Diterima karena normalisasi path yang beda antara cache dan origin adalah akar bug yang jelas dan radiusnya lintas layanan.

Pola normalisasi path beda, error origin masuk key aset sah.

### 15. PayPal, web cache deception klasik ekstensi css di halaman akun

Platform program PayPal, writeup Omer Gil Feb 2017. Payout 3.000 dolar AS.
URL asli https://omergil.blogspot.com/2017/02/web-cache-deception-attack.html

Posisi penyerang pembuat link untuk korban login PayPal. Batas yang ditembus halaman myaccount korban. Mekanismenya URL akun ditambah nama file css yang tidak ada, origin tetap menyajikan halaman akun, cache menyimpan respons pribadi itu karena ekstensinya terlihat statis, penyerang membaca salinannya tanpa login. Bukti dampaknya data akun korban terbaca dari cache, salah satu dari tiga perusahaan pertama yang ditemukan rentan teknik ini. Diterima dan tekniknya dinamai web cache deception dari report ini. Labelnya deception.

Pola ekstensi statis palsu di route dinamis terautentikasi.

### 16. Program privat tidak disebut, X-Forwarded-Host di redirect 301 jadi stored XSS 21 subdomain

Platform program privat, writeup peneliti 23 Des 2021. Payout 3.000 dolar AS, disebut maksimum program.
URL asli https://www.youst.in/research/cache-poisoning-at-scale

Posisi penyerang pihak luar ke subdomain program privat. Batas yang ditembus situs utama dan lebih dari 21 subdomain. Mekanismenya x-forwarded-scheme meracuni redirect seperti report Shopify, ditambah server mempercayai X-Forwarded-Host pada redirect 301 sehingga file JavaScript bisa diarahkan ke JavaScript milik penyerang. Bukti dampaknya jalur stored XSS di situs utama dan banyak subdomain dinilai Critical. Diterima karena redirect ter-cache yang menunjuk script penyerang adalah eksekusi untuk semua pengunjung, bukan sekadar DoS.

Pola forwarded host di redirect script, DoS naik jadi stored XSS.

### 17. Situs Next.js program tidak disebut, header internal x-invoke-status memaksa error page ter-cache sebagai 200

Platform program tidak disebut, writeup peneliti 2024. Payout 3.000 dolar AS.
URL asli https://bugbounty.wiki/r/vercel-nextjs-next-js-and-cache-poisoning-a-quest-for-the-black-hole

Posisi penyerang pihak luar ke situs Next.js di belakang cache. Batas yang ditembus halaman utama situs target. Mekanismenya header internal x-invoke-status dari client tidak dibuang, nilainya menimpa status code dan memanggil error page, memilih status 200 membuat error page lolos aturan cache yang biasanya menolak error. Bukti dampaknya error page ter-cache menggantikan halaman normal di program nyata. Diterima walau framework dan program sempat berdebat soal tanggung jawab CDN, karena header internal yang bisa diatur client adalah akar yang bisa diperbaiki. Programnya tidak disebut, jadi tidak ikut hitungan program.

Pola header internal framework bocor ke client, status dipilih penyerang.

### 18. Shopify themes, Host dengan port mati ter-cache jadi DoS

Platform HackerOne. Disclosed 8 Apr 2021. Payout 2.900 dolar AS.
URL asli https://hackerone.com/reports/1096609

Posisi penyerang pihak luar ke themes.shopify.com. Batas yang ditembus halaman themes untuk pengunjung berikutnya. Mekanismenya Host header berisi domain yang sama dengan port yang tidak dibuka diterima dan masuk respons ter-cache, user berikutnya diarahkan ke port mati. Bukti dampaknya awalnya ditutup informative karena dikira cache lokal curl, lalu dibuka lagi, ditriase, dan dibayar sesudah program menemukan masalah lanjutan di pembuatan cache key yang bisa menyajikan konten salah ke user tidak login. Diterima karena host dengan port adalah varian host header yang lolos validasi domain.

Pola Host valid plus port mati, validasi domain saja tidak cukup.

### 19. HackerOne, X-Forwarded-Port meracuni redirect ke port tidak valid

Platform HackerOne. Disclosed 22 Dec 2018. Payout 2.500 dolar AS.
URL asli https://hackerone.com/reports/409370

Posisi penyerang pihak luar ke www.hackerone.com. Batas yang ditembus redirect situs utama untuk semua pengunjung. Mekanismenya X-Forwarded-Port dipercaya saat membangun Location redirect, port tidak valid masuk redirect ter-cache, user berikutnya timeout. Bukti dampaknya redirect beracun persisten dari satu request, dibuktikan aman memakai cache buster. Diterima walau DoS, karena redirect situs utama bisa dimatikan satu request. Report ini beda dari report HackerOne berikutnya, header dan penelitinya beda.

Pola forwarded port dipercaya di redirect ter-cache.

### 20. HackerOne, x-forwarded-scheme meracuni file statis

Platform HackerOne, nominal dari writeup peneliti. Disclosed 22 Dec 2021. Payout 2.500 dolar AS.
URL asli https://hackerone.com/reports/1181946

Posisi penyerang pihak luar ke file statis hackerone.com. Batas yang ditembus aset statis platform untuk pengunjung berikutnya. Mekanismenya teknik Rack x-forwarded-scheme yang sama dengan report Shopify, dibatasi konfigurasi cache HackerOne yang hanya meng-cache file statis. Bukti dampaknya file statis tidak bisa diakses user lain. Diterima walau DoS saat itu di luar scope program. Nominal report ini tidak tampil di halaman HackerOne yang dibuka, angka 2.500 dolar AS dari writeup penelitinya.

Pola teknik forwarded scheme yang sama, radius dibatasi konfigurasi cache.

### 21. Exodus, Authorization tidak valid membuat error 403 ter-cache di subdomain download

Platform HackerOne, nominal dari writeup peneliti. Disclosed 22 Dec 2021. Payout 2.500 dolar AS.
URL asli https://hackerone.com/reports/1173153

Posisi penyerang pihak luar ke downloads.exodus.com. Batas yang ditembus file installer wallet Exodus. Mekanismenya file disimpan di Azure Storage Blob di belakang Cloudflare, Authorization header yang dibuat khusus menghasilkan error 403 yang saat itu di-cache Cloudflare tanpa cache control. Bukti dampaknya download sah terganti error untuk user berikutnya, tim Exodus memperbaiki dalam hitungan jam. Diterima karena aset download adalah permukaan kepercayaan, error ter-cache di sana berdampak langsung.

Pola error storage bucket di-cache CDN secara default.

### 22. Situs Next.js program tidak disebut, payload RSC ter-cache menggantikan halaman utama

Platform program tidak disebut, writeup peneliti 2024. Payout 2.000 dolar AS.
URL asli https://bugbounty.wiki/r/vercel-nextjs-next-js-and-cache-poisoning-a-quest-for-the-black-hole

Posisi penyerang pihak luar ke situs Next.js di belakang CDN. Batas yang ditembus halaman root situs target. Mekanismenya request payload React Server Component membawa header Rsc, framework mengandalkan Vary untuk memisahkan key, beberapa CDN besar mengabaikan atau membuang Vary selain accept-encoding, penyerang mengirim header Rsc tanpa cache buster bawaan framework. Bukti dampaknya halaman utama mengembalikan payload RSC mentah ke pengunjung normal. Diterima di program nyata dan jadi pintu scanning massal peneliti ke program lain. Programnya tidak disebut.

Pola Vary diabaikan CDN, varian respons framework masuk key halaman.

### 23. Program privat tidak disebut, Accept-Version Fastify membuat 404 ter-cache di subdomain aset

Platform program privat, writeup peneliti 2020. Payout 2.000 dolar AS.
URL asli https://youst.in/research/cache-key-normalization-dos

Posisi penyerang pihak luar ke subdomain aset program privat yang melayani semua file js dan css. Batas yang ditembus aset bersama program itu. Mekanismenya Fastify menghormati header Accept-Version untuk memilih versi resource, header itu tidak masuk cache key, nilai versi yang tidak ada menghasilkan 404 yang ter-cache untuk request normal. Bukti dampaknya file js dan css terganti 404, dan karena Fastify tidak punya opsi mematikan header itu, bugnya diberi CVE-2020-7764. Diterima karena header fitur framework adalah unkeyed input yang tidak terpikirkan pemilik situs.

Pola header fitur framework tidak masuk cache key.

### 24. Bitbucket, X-Forwarded-SSL dan Transfer-Encoding menimpa halaman ter-cache

Platform program Bitbucket, writeup PortSwigger 24 Okt 2019. Payout 1.800 dolar AS.
URL asli https://portswigger.net/research/responsible-denial-of-service-with-web-cache-poisoning

Posisi penyerang pihak luar ke bitbucket.org. Batas yang ditembus halaman Bitbucket ter-cache untuk user berikutnya. Mekanismenya X-Forwarded-SSL menghasilkan respons contradictory scheme headers yang menimpa halaman, Transfer-Encoding bisa menimpa halaman arbitrer dengan cara serupa. Bukti dampaknya halaman sah terganti pesan error ter-cache. Diterima karena dua header berbeda mencapai entri cache yang sama, menunjukkan key tidak mencakup input yang mengubah respons.

Pola forwarded scheme versi lain, pesan error framework ter-cache.

### 25. Program tidak disebut, ekstensi avif di halaman akun membocorkan email dan CSRF token

Platform program tidak disebut, writeup peneliti Mei 2023. Payout 1.750 dolar AS.
URL asli https://bugbounty.wiki/r/writeups-my-first-two-valid-and-rewarded-web-cache-deceptions-earning-2250

Posisi penyerang pemilik akun di platform yang sama, korban user login yang membuka link. Batas yang ditembus data akun dan CSRF token korban. Mekanismenya ekstensi statis seperti avif, js, css, dan ico ditambahkan ke URL akun, cache menyimpan halaman akun terautentikasi, penyerang yang login dengan akunnya sendiri membaca email, nama, role, user ID, dan CSRF token korban dari body respons 404. Bukti dampaknya data korban terbaca lintas akun. Diterima severity P2. Labelnya deception. Ekstensi avif penting karena sering lolos daftar ekstensi yang dilindungi armor cache deception.

Pola ekstensi gambar modern lolos daftar lindung cache.

### 26. Glassdoor, parser dot segment beda mengubah self XSS jadi stored XSS ter-cache

Platform program Glassdoor, writeup 2 Sep 2022. Payout 1.700 dolar AS.
URL asli https://bugbounty.wiki/r/glassdoor-caching-the-un-cacheables-abusing-url-parser-confusions-web-cache-pois

Posisi penyerang pihak luar tanpa akun. Batas yang ditembus pengunjung halaman Award Glassdoor. Mekanismenya cookie optimizelyEndUserId dipantulkan di dekat titik injeksi script sehingga XSS hanya self XSS, CDN meng-cache semua path Award, frontend menormalisasi dot segment sebelum mencocokkan aturan cache sedangkan backend tidak, respons Job berisi payload disimpan di bawah key Award. Bukti dampaknya stored XSS di URL Award bersih, varian survey endpoint bahkan tanpa parameter. Diterima karena cache poisoning adalah jembatan yang mengubah self XSS tidak berguna jadi stored XSS ke user lain.

Pola self XSS plus parser path beda sama dengan stored XSS.

### 27. Postmates support, parameter requester_type meracuni halaman login berisi JWT

Platform program Postmates, writeup peneliti, tanggal tidak disebut di sumber yang dibuka. Payout 1.500 dolar AS.
URL asli https://bugbounty.wiki/r/postmates-web-cache-poisoning-in-postmates-1500

Posisi penyerang pihak luar ke support.postmates.com. Batas yang ditembus halaman login dan token di dalamnya. Mekanismenya endpoint experiments dengan parameter requester_type di-cache dan responsnya disajikan ke halaman login, mengganti nilai parameter dengan payload membuat respons beracun masuk halaman login ter-cache yang memuat JSON Web Token. Bukti dampaknya token tampil di halaman login ter-cache menurut screenshot peneliti, walau jumlah user terdampak dan umur token tidak diukur. Diterima sebagai bounty pertama peneliti. Catatan apa adanya, mekanisme key persisnya tidak dianalisis writeup, yang terbukti adalah parameter endpoint API memengaruhi respons login ter-cache.

Pola parameter varian endpoint API masuk respons login ter-cache.

### 28. Cloudflare, header overflow membuang header ter-key dari cache key semua pelanggan

Platform HackerOne Cloudflare Public Bug Bounty. Payout 1.250 dolar AS.
URL asli https://hackerone.com/reports/3027461

Posisi penyerang pihak luar ke situs pelanggan Cloudflare mana pun. Batas yang ditembus konfigurasi cache key dan WAF pelanggan. Mekanismenya melewati 94 header membuat header sesudah titik overflow, termasuk header yang seharusnya masuk cache key seperti X-HTTP-Method-Override, tidak dievaluasi untuk key dan WAF. Bukti dampaknya cache poisoning DoS dan stored XSS bisa dicapai di pelanggan Cloudflare, termasuk lewat manipulasi User-Agent. Diterima karena bugnya di platform CDN sendiri, radiusnya semua pelanggan. Nominalnya relatif kecil dibanding radius, pola harga vendor platform memang sering begitu.

Pola batas jumlah header membuang input ter-key dari key.

### 29. Shopify partners blog, X-Forwarded-Host mengubah halaman ter-cache shopify.com

Platform HackerOne. Disclosed 11 Sep 2020. Payout 1.000 dolar AS.
URL asli https://hackerone.com/reports/977851

Posisi penyerang pihak luar ke www.shopify.com/partners/blog. Batas yang ditembus halaman ter-cache di domain utama Shopify. Mekanismenya X-Forwarded-Host memengaruhi pembuatan URL di respons dan tidak masuk cache key, host penyerang bertahan di salinan ter-cache. Bukti dampaknya halaman shopify.com bisa diubah penyerang untuk pengunjung berikutnya. Diterima sebagai pengecualian, program menyatakan perilaku ini di luar tipe kerentanan yang eligible tetapi kemampuan mengubah halaman ter-cache di domain utama cukup parah untuk dibayar. Nominal resmi report ini 1.000 dolar AS, angka 6.300 dolar AS yang sering ditempel ke report ini adalah report Shopify lain di nomor 12.

Pola forwarded host di domain utama, pengecualian eligibility karena radius.

### 30. Program tidak disebut, cache key CloudFront hampir kosong membuat deface staging

Platform program tidak disebut, writeup peneliti, tanggal tidak disebut di sumber yang dibuka. Payout 1.000 dolar AS, severity P3.
URL asli https://bugbounty.wiki/r/writeups-web-cache-poisoning-capability-to-disable-deface-the-app-com-a-tale-of

Posisi penyerang pihak luar ke aplikasi di belakang CloudFront, demonstrasi di staging dengan izin. Batas yang ditembus halaman utama untuk semua user. Mekanismenya query string dan path tidak masuk cache key, hampir semua header juga unkeyed, header x-amz-server-side-encryption panjang yang unkeyed menghasilkan respons berisi teks penyerang yang disimpan di bawah key halaman utama, timingnya menunggu entri cache kedaluwarsa. Bukti dampaknya user sah melihat teks penyerang menggantikan portal, sesudah izin poison staging dan video PoC diberikan. Diterima sesudah awalnya ditutup N/A, pelajaran batasnya ada di file negatif.

Pola cache key terlalu sempit, semua request berbagi satu entri.

### 31. Shopify help, ekstensi css di halaman error membocorkan data dan CSRF token

Platform HackerOne. Disclosed 21 Oct 2021. Payout 800 dolar AS.
URL asli https://hackerone.com/reports/1271944

Posisi penyerang pembuat link, korban user login Shopify. Batas yang ditembus data pribadi dan CSRF token korban. Mekanismenya path confusion ditambah nama acak berekstensi css membuat cache menganggap respons file statis, origin membalas halaman error 404 yang memuat nama, email, foto profil, dan CSRF token user login, penyerang membaca salinannya tanpa cookie dari IP lain. Bukti dampaknya data dan token korban terbaca lintas jaringan, varian lain disebut membocorkan API key toko pihak ketiga. Diterima walau severity Low, karena token yang bocor membuka jalur CSRF. Labelnya deception.

Pola halaman error terautentikasi ikut ter-cache sebagai file statis.

### 32. Program tidak disebut, Host huruf kapital membuat 404 Varnish ter-cache di key ternormalisasi

Platform program tidak disebut, writeup peneliti 2020. Payout 800 dolar AS.
URL asli https://youst.in/research/cache-key-normalization-dos

Posisi penyerang pihak luar ke host di belakang Varnish konfigurasi khusus. Batas yang ditembus halaman sah untuk pengunjung berikutnya. Mekanismenya cache menurunkan huruf Host saat membuat key tetapi meneruskan Host apa adanya ke backend, load balancer HAProxy membalas 404 untuk Host huruf kapital, error itu disimpan di bawah key ternormalisasi yang sama dengan request normal. Bukti dampaknya DoS ter-cache dari perbedaan case saja. Diterima dan diperbaiki cepat. Teknik yang sama kemudian ditemukan berlaku di Cloudflare dan Fastly tanpa konfigurasi khusus menurut peneliti, lalu diperbaiki kedua vendor.

Pola normalisasi case di key, backend membaca nilai mentah.

### 33. GSA catalog.data.gov, X-Forwarded-Host ter-cache CloudFront jadi DOM XSS

Platform HackerOne GSA Bounty. Disclosed 4 May 2018. Payout 750 dolar AS.
URL asli https://hackerone.com/reports/303730

Posisi penyerang pihak luar ke catalog.data.gov. Batas yang ditembus browser pengunjung berikutnya. Mekanismenya X-Forwarded-Host tidak masuk cache key tetapi masuk atribut root aplikasi, JavaScript halaman mengambil JSON dari domain penyerang dan menulisnya ke DOM tanpa escape, CloudFront menyimpan respons beracun. Bukti dampaknya XSS tersimpan untuk pengunjung normal. Diterima karena rantai forwarded host sampai eksekusi script terbukti utuh, bukan reflected saja.

Pola forwarded host masuk konfigurasi JavaScript ter-cache.

### 34. InnoGames, path bahasa huruf kapital membuat redirect X-Forwarded-Host ter-cache

Platform HackerOne, report tidak lagi publik, nominal dari indeks disclosed. Disclosed 1 Oct 2020. Payout 550 dolar AS.
URL asli https://hackerone.com/reports/960618

Posisi penyerang pihak luar ke host InnoGames. Batas yang ditembus halaman ter-cache untuk pengunjung berikutnya. Mekanismenya parameter bahasa di path diturunkan hurufnya backend, kombinasi path huruf kapital dan X-Forwarded-Host berisi path tidak ada menghasilkan redirect 301 yang ter-cache. Bukti dampaknya hanya judul dan metadata disclosed yang terbaca, isi report tidak publik lagi. Diterima dan dibayar menurut metadata disclosed. Catatan apa adanya, bukti mekanisme di file ini berhenti di judul report.

Pola normalisasi case path bertemu forwarded host.

### 35. Shopify Linkpop, path produk Amazon yang dimanipulasi meracuni data produk korban

Platform HackerOne. Disclosed 14 Agu 2025. Payout 500 dolar AS.
URL asli https://hackerone.com/reports/1848940

Posisi penyerang user Linkpop. Batas yang ditembus katalog produk user Linkpop lain. Mekanismenya path produk Amazon yang dimanipulasi membuat cache backend mengikat data produk penyerang ke identifier produk korban. Bukti dampaknya user lain melihat dan bisa menautkan produk penyerang dari identifier korban, dampak dinyatakan terbatas pada satu platform pihak ketiga. Diterima severity Low. Ini varian cache poisoning logika bisnis, yang diracuni bukan halaman melainkan data bersama di backend.

Pola cache data backend, identifier korban menunjuk produk penyerang.

### 36. Postmates, halaman user login ter-cache lewat URL css acak

Platform HackerOne, report tidak lagi publik, nominal dari indeks disclosed. Disclosed 18 Oct 2019. Payout 500 dolar AS.
URL asli https://hackerone.com/reports/492841

Posisi penyerang pembuat link, korban user login Postmates. Batas yang ditembus informasi akun korban. Mekanismenya URL berisi path acak berekstensi css membuat informasi user login disimpan cache. Bukti dampaknya judul dan metadata disclosed, isi report tidak publik lagi. Diterima dan dibayar menurut metadata disclosed. Report ini beda dari report Postmates nomor 27, writeup nomor 27 menyebut report lama ini sudah diperbaiki sebelum report baru ditemukan. Labelnya deception.

Pola ekstensi css di route akun, report lama yang memicu pencarian ulang.

### 37. Program tidak disebut, file js palsu di route php membocorkan sesi dan data pribadi

Platform program tidak disebut, writeup peneliti Mei 2023. Payout 500 dolar AS.
URL asli https://bugbounty.wiki/r/writeups-my-first-two-valid-and-rewarded-web-cache-deceptions-earning-2250

Posisi penyerang pembuat link, korban user login platform PHP. Batas yang ditembus data pribadi dan identifier sesi korban. Mekanismenya nama file js yang tidak ada ditambahkan sesudah route bussines.php, cache menyimpan halaman terautentikasi berisi email, telepon, alamat, dan PHPSESSID korban. Bukti dampaknya data dan sesi korban terbaca, account takeover gagal karena cookie autentikasi kedua tidak ikut terbaca. Diterima severity P3. Labelnya deception. Perbandingan dengan report nomor 25 menunjukkan token yang bisa dipakai langsung menaikkan harga, identifier sesi saja tidak cukup.

Pola ekstensi statis di route php, sesi bocor tanpa jalur takeover penuh.

### 38. Instagram, header Accept_Encoding garis bawah meracuni encoding ter-cache

Platform program Instagram, writeup PortSwigger 24 Okt 2019. Payout 500 dolar AS, digandakan jadi 1.000 dolar AS karena didonasikan.
URL asli https://portswigger.net/research/responsible-denial-of-service-with-web-cache-poisoning

Posisi penyerang pihak luar ke host Instagram. Batas yang ditembus browser lama dan proxy yang tidak mendukung brotli. Mekanismenya header Accept_Encoding dengan garis bawah membuat cache melewatkan variasi encoding, respons terkompresi brotli disimpan dan disajikan ke client yang tidak bisa membacanya. Bukti dampaknya halaman rusak untuk segmen client itu. Diterima dengan nominal dasar 500 dolar AS, angka 1.000 dolar AS adalah hasil penggandaan donasi, bukan bounty murni, jadi rentang pola memakai 500.

Pola nama header mirip varian encoding, key melewatkan varian.

### 39. Algolia, URL css acak membocorkan informasi user login

Platform HackerOne. Disclosed 2 Jun 2022. Payout 400 dolar AS.
URL asli https://hackerone.com/reports/1530066

Posisi penyerang pembuat link, korban user login Algolia. Batas yang ditembus informasi pribadi korban. Mekanismenya korban membuka URL file css acak, cache menyimpan informasi pribadi user terautentikasi, penyerang membacanya sesudahnya. Bukti dampaknya informasi pribadi korban terbaca tanpa kredensial korban. Diterima Low. Labelnya deception. Syarat korban membuka link dan isi bocoran yang terbatas menjelaskan nominalnya yang kecil.

Pola deception link saja, bocoran terbatas, harga kecil.

### 40. Mail.ru sbermarket, web cache information leakage

Platform HackerOne, nominal dari indeks disclosed. Disclosed 17 Jun 2020. Payout 400 dolar AS.
URL asli https://hackerone.com/reports/893353

Posisi penyerang, mekanisme rinci, dan isi bocoran tidak terbaca dari sumber yang dibuka, judul reportnya web cache information leakage di sbermarket. Batas yang ditembus informasi lewat cache bersama menurut judul. Bukti dampaknya tidak dikarang di file ini. Diterima dan dibayar menurut metadata disclosed. Report ini dihitung sebagai report berbayar kelas cache tetapi tidak dipakai sebagai bukti mekanisme pola mana pun, sama seperti report Netflix nomor 7.

Pola information leakage lewat cache, detail tidak publik.

### 41. Tesla, halaman blokir WAF ter-cache menumbangkan halaman dengan satu request

Platform program Tesla, writeup PortSwigger 24 Okt 2019. Payout 300 dolar AS.
URL asli https://portswigger.net/research/responsible-denial-of-service-with-web-cache-poisoning

Posisi penyerang pihak luar ke www.tesla.com. Batas yang ditembus halaman Tesla untuk pengunjung berikutnya. Mekanismenya header apa pun berisi domain burpcollaborator.net memicu halaman blokir WAF, halaman blokir itu cacheable dan menimpa halaman sah. Bukti dampaknya satu request menumbangkan halaman, ditemukan tidak sengaja saat menguji desync dan sampai mengganggu pemantauan peneliti sendiri. Diterima walau nominal kecil. Pelajarannya halaman blokir dan error WAF sering lupa diberi cache control.

Pola halaman blokir WAF tanpa cache control.

### 42. Discourse, X-Forwarded-Host ter-cache satu menit jadi XSS lintas request

Platform HackerOne. Disclosed 5 Oct 2018. Payout 256 dolar AS.
URL asli https://hackerone.com/reports/394016

Posisi penyerang pihak luar ke instance Discourse program. Batas yang ditembus browser pengunjung berikutnya. Mekanismenya payload X-Forwarded-Host dipantulkan di respons dan respons itu di-cache satu menit, request berikutnya dengan kombinasi Accept dan Accept-Encoding yang sama menerima payload. Bukti dampaknya XSS untuk request lain dalam jendela cache, dan report ini yang dirujuk program Nextcloud saat menolak report serupa karena Discourse pihak ketiga. Diterima dengan nominal kecil karena jendela cache pendek dan butuh kombinasi header yang sama. Judul report menyebut deception, mekanismenya poisoning.

Pola forwarded host reflected plus jendela cache pendek.

### 43. Program privat tidak disebut, token API ter-cache dipakai membaca inbox dan mengganti foto korban

Platform program privat, writeup peneliti, tanggal tidak disebut di sumber yang dibuka. Payout sekitar 250 dolar AS menurut writeup.
URL asli https://bugbounty.wiki/r/writeups-web-cache-deception-to-api-endpoint-attack-using-cached-token-header

Posisi penyerang pembuat link, korban user login. Batas yang ditembus inbox dan profil korban. Mekanismenya halaman profil ditambah nama file css, cache menyimpan halaman berisi user ID, header X-access-token, dan X-app-key, token hasil cache dipakai memanggil endpoint API membaca inbox korban dan mengunggah foto profil. Bukti dampaknya rantai token sampai aksi akun terbukti. Diterima dengan nominal yang ditulis peneliti sebagai sekitar 250 dolar AS, jadi angka ini perkiraan peneliti, bukan nominal resmi program. Labelnya deception.

Pola token API di halaman ter-cache, rantai sampai aksi akun.

### 44. Program privat tidak disebut, X-Forwarded-Host meracuni link halaman CloudFront

Platform program privat, writeup peneliti, tanggal tidak disebut di sumber yang dibuka. Payout 200 dolar AS.
URL asli https://bugbounty.wiki/r/writeups-web-cache-poisoning-worth-it

Posisi penyerang pihak luar ke situs di belakang CloudFront. Batas yang ditembus pengunjung halaman ter-cache. Mekanismenya X-Forwarded-Host masuk link di halaman dan tidak masuk cache key, pengunjung berikutnya menerima link ke domain penyerang, eskalasi XSS gagal karena filter. Bukti dampaknya link halaman resmi menunjuk domain penyerang untuk user lain. Diterima dengan nominal kecil karena dampak berhenti di pengalihan link. Report ini pembanding harga yang bersih, forwarded host tanpa XSS dan tanpa host sensitif dihargai ratusan, bukan ribuan.

Pola forwarded host jadi link poisoning, tanpa eskalasi script.

### 45. Vanilla, pesan pribadi ter-cache lewat resource statis palsu

Platform HackerOne. Disclosed 26 Oct 2019. Payout 150 dolar AS.
URL asli https://hackerone.com/reports/593712

Posisi penyerang pembuat link, korban user login Vanilla. Batas yang ditembus pesan pribadi korban. Mekanismenya path pesan pribadi ditambah resource statis yang tidak ada, konten sensitif tersimpan cache dan bisa dibaca penyerang. Bukti dampaknya pesan pribadi korban terbaca dari cache. Diterima Low. Labelnya deception. Isi bocorannya sensitif tetapi program menghargainya kecil, pengingat harga ditentukan tabel program, bukan sensitivitas semata.

Pola deception pesan pribadi, harga mengikuti tabel program.

### 46. Medium, username berakhiran png membuat halaman terautentikasi ter-cache empat jam

Platform program Medium, writeup peneliti, tanggal tidak disebut di sumber yang dibuka. Payout 100 dolar AS dan kaos.
URL asli https://bugbounty.wiki/r/medium-cache-deception-how-i-discovered-a-vulnerability-in-medium-and-helped

Posisi penyerang pemilik akun username yuval.png, korban user login yang mengunjungi profil itu. Batas yang ditembus CSRF token dan info user login korban. Mekanismenya username berakhiran png membuat profil terlihat seperti file gambar, cache menyimpan respons berisi CSRF token dan info korban selama empat jam, penyerang membacanya tanpa login. Bukti dampaknya token korban terbaca dari cache profil penyerang sendiri. Diterima dan diperbaiki. Labelnya deception. Varian username adalah permukaan yang sering luput dari armor cache deception yang hanya menjaga path.

Pola identitas user yang terlihat seperti file statis.

### 47. Goldman Sachs lewat Akamai, teknik yang sama dibayar kecil

Platform program Goldman Sachs, writeup peneliti 2022. Payout 100 dolar AS.
URL asli https://medium.com/@jacopotediosi/worldwide-server-side-cache-poisoning-on-all-akamai-edge-nodes-50k-bounty-earned-f97d80f3922b

Posisi penyerang pihak luar ke host Goldman Sachs di belakang Akamai. Batas yang ditembus cache edge untuk host program ini. Mekanismenya sama dengan report Akamai nomor 1 dan 4. Bukti dampaknya host program ini terdampak teknik yang sama, program membayar 100 dolar AS. Diterima sebagai report terpisah nominal kecil. Pembandingnya tajam, teknik global yang sama dibayar 25.200 dolar AS di PayPal dan 100 dolar AS di sini, harga ditentukan program dan dampak yang dibuktikan di hostnya, bukan kebaruan teknik.

Pola teknik sama, harga ditentukan program dan bukti dampak lokal.

## Pola kandidat kartu

Lima pola kuat di bawah memenuhi syarat minimal 5 report dari minimal 3 program bernama. Report program diredaksi ikut hitungan report, tidak ikut hitungan program. Report boleh masuk lebih dari satu pola bila mekanismenya memang tumpang tindih, tumpang tindihnya disebut. Netflix nomor 7 dan Mail.ru nomor 40 tidak masuk pola mana pun karena mekanismenya tidak publik.

### Kartu 1. Header unkeyed jadi error atau redirect ter-cache

13 report, 8 program bernama yaitu GitHub, Shopify, GitLab, HackerOne, Exodus, Bitbucket, Tesla, dan Instagram, rentang 300 sampai 7.500 dolar AS. Anggotanya GitHub 7.500, Shopify x-forwarded-scheme 6.300, GitLab 4.850, HackerOne dua report 2.500, Exodus 2.500, Fastify program privat 2.000, Bitbucket 1.800, Varnish program tidak disebut 800, Instagram 500, Tesla 300, dan dua report Next.js program tidak disebut 3.000 dan 2.000 yang header internalnya juga unkeyed. Isi kartunya daftar header yang mengubah respons tanpa masuk key, yaitu forwarded scheme, forwarded port, method override, Content-Type tidak valid, Authorization tidak valid, Accept-Version, header internal framework, dan pemicu blokir WAF. Harga naik bila asetnya script, download, atau host utama, turun bila hanya satu halaman pinggiran.

### Kartu 2. Forwarded host ter-cache jadi link, redirect, atau script penyerang

8 report, 5 program bernama yaitu Shopify, Glassdoor, GSA Bounty, InnoGames, dan Discourse, rentang 200 sampai 3.000 dolar AS. Anggotanya program privat 21 subdomain 3.000, Shopify themes 2.900, Glassdoor 1.700, Shopify partners blog 1.000, GSA 750, InnoGames 550, Discourse 256, dan program privat link poisoning 200. Isi kartunya satu pertanyaan, ke mana nilai host yang dipercaya itu mengalir. Mengalir ke script source atau konfigurasi JavaScript berarti stored XSS dan harga ribuan. Mengalir ke link saja berarti ratusan. Mengalir ke redirect port mati berarti DoS. Glassdoor tumpang tindih kartu 5 karena parser path adalah jembatannya.

### Kartu 3. Desync mengantar respons beracun ke request bersih user lain

8 report, 4 program bernama yaitu PayPal, Airbnb, Microsoft, dan Goldman Sachs, ditambah satu program tidak disebut Kettle, rentang 100 sampai 25.200 dolar AS. Anggotanya PayPal Akamai 25.200, PayPal bypass 20.000, PayPal signin 18.900, Airbnb 14.875, Microsoft Azure Front Door dua report 10.000, program tidak disebut Kettle 7.500, dan Goldman Sachs 100. Ini pola termahal kelas ini dan silangnya request smuggling. Isi kartunya perbedaan membaca batas request antar tier, lalu respons selundupan atau redirect selundupan disajikan ke user bersih. Syarat buktinya klien bersih dari jaringan lain menerima respons beracun, bukan hanya koneksi penyerang sendiri yang kacau.

### Kartu 4. Web cache deception ekstensi statis membocorkan respons terautentikasi

10 report, 7 program bernama yaitu OpenAI, PayPal, Shopify, Postmates, Algolia, Vanilla, dan Medium, rentang 100 sampai 6.500 dolar AS. Anggotanya OpenAI ChatGPT 6.500, PayPal 3.000, program tidak disebut 1.750, Shopify 800, Postmates 500, program tidak disebut PHP 500, Algolia 400, program privat token 250, Vanilla 150, dan Medium 100. Mail.ru 400 tidak dimasukkan karena mekanismenya tidak publik. Isi kartunya permukaan path yang terlihat statis di route dinamis, ekstensi gambar modern seperti avif, username berakhiran png, halaman error terautentikasi, dan traversal ter-encode. Harga ditentukan isi bocoran dan apakah tokennya bisa dipakai, auth token takeover 6.500, email dan CSRF token 800 sampai 1.750, PII saja 100 sampai 500.

### Kartu 5. Normalisasi cache dan origin beda, error atau respons salah masuk key sah

6 report, 5 program bernama yaitu OpenAI, Shopify, Glassdoor, Cloudflare, dan InnoGames, rentang 500 sampai 6.500 dolar AS. Anggotanya OpenAI ChatGPT 6.500, Shopify CDN backslash 3.800, Glassdoor 1.700, Cloudflare header overflow 1.250, InnoGames 550, dan Shopify Linkpop 500. Isi kartunya daftar perbedaan tafsir, backslash lawan slash, dot segment, case huruf, traversal ter-encode, identifier produk, dan header ter-key yang gugur karena overflow. Pola ini tumpang tindih kartu 2 dan 4, nilainya sebagai daftar permukaan uji normalisasi, bukan mekanisme tunggal.

Kandidat lemah yang belum layak kartu. Cache data backend logika bisnis hanya Linkpop 500 satu report. Cache key hampir kosong hanya report CloudFront program tidak disebut 1.000 satu report, walau pelajarannya masuk kartu 1 sebagai kasus ekstrem. Halaman blokir WAF hanya Tesla 300 satu report di daftar ini.

Pesan harga yang konsisten dari 47 report. Reflected header sendirian murah atau nol. Harga naik bila respons beracun terbukti sampai ke user lain, hostnya login atau script atau download, token bocoran bisa dipakai, atau satu request meracuni banyak host. CPDoS berulang kali dibayar walau DoS umum dilarang program, asal PoC aman memakai cache buster dan dampak persisten lintas user terbukti. Teknik yang sama bisa beda harga 250 kali lipat antar program, jadi bukti dampak di host program itu sendiri yang menentukan.

## Tidak dihitung dan tersaring

Total gabungan yang dipecah, bukan dihitung utuh. Writeup Akamai menyebut total lebih dari 50.000 dolar AS, yang dihitung adalah PayPal 25.200, Airbnb 14.875, dan Goldman Sachs 100 sebagai report terpisah. Writeup Youstin menyebut 70 report dan lebih dari 40.000 dolar AS, yang dihitung hanya report yang disebut satu per satu dengan nominalnya. Entri Next.js 5.000 dolar AS di bugbounty.wiki adalah gabungan dua report, yang dihitung 2.000 dan 3.000 terpisah. Writeup dua web cache deception total 2.250 dolar AS dihitung 1.750 dan 500 terpisah.

Report valid tanpa nominal terbaca, tidak dihitung. Automattic 591302, Twitter 84601, Expedia 1760213, Lyst 631589, Smule 504514, Cloudflare ekstensi avif 1391635, dan Rockstar 1219038 yang bountynya ada tetapi nominalnya tidak tampil. Report GitLab 1160407 dan Exodus 1173153 nominal HackerOnenya tidak tampil, keduanya tetap dihitung dari nominal writeup penelitinya dan sumbernya disebut apa adanya di entri.

Silang kelas yang dikeluarkan. GitHub Private Pages 35.000 dolar AS intinya header injection dan XSS, cache poisoning hanya mata rantai, jadi tidak dihitung di kelas ini. GitHub Actions build cache 1.000 dolar AS adalah build cache, bukan web cache. DNS cache poisoning 100 dolar AS di HackerOne 487 bukan web cache. npm registry CPDoS statusnya informative dengan token apresiasi 500 dolar AS, masuk file negatif, bukan daftar inti.

Sumber lemah yang dikeluarkan. Report program alias Cindergate 7.000 dolar AS sumbernya mirror dan nama programnya fiktif menurut syarat disclosure, tidak cukup kuat. Writeup web cache deception platform booking 2.000 dolar AS sumbernya mirror dan programnya diredaksi tanpa jangkar platform, tidak dihitung. Dua report web cache deception 150 dolar AS dari satu writeup programnya tidak jelas, tidak dihitung. Preview cache Twitter 1.120 dolar AS mekanismenya belum terverifikasi cukup, tidak dihitung.

Angka kelas apa adanya. Poisoning murni tanpa deception dan tanpa desync jauh lebih tipis dari 47. Dari daftar inti, deception menyumbang 10 report dan desync menyumbang 8 report, sisanya 29 report poisoning dan CPDoS termasuk dua report mekanisme tidak publik. Kelas ini hidup dari keluarga cache utuh, bukan dari poisoning murni sendirian.
