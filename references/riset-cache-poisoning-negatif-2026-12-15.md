# Riset report cache poisoning negatif, 15 Des 2026

## Angka dulu

14 kasus negatif atau batas. Rinciannya 4 kasus individual berstatus akhir tidak dibayar, 1 kasus awalnya N/A lalu dibayar sesudah bukti diperkuat, dan 9 kasus kebijakan program yang menolak atau membatasi kelas ini. Kasus individual dan kebijakan dipisah jelas karena pelajarannya beda. Kasus individual menunjukkan bukti apa yang kurang. Kebijakan menunjukkan gerbang yang sudah tertulis sebelum report dikirim.

Pesan utamanya satu. Cache poisoning ditolak paling sering bukan karena mekanismenya salah, tetapi karena dampak ke user lain tidak terbukti, dampaknya hanya DoS, atau PoCnya bergantung cache buster acak. Kelas ini juga sering masuk daftar pengecualian standar platform, jadi membaca kebijakan program sebelum menguji sama pentingnya dengan menemukan bugnya.

## Kasus individual

### 1. Twitter, Range header tidak valid di aset twimg tidak dipatch dan tidak dibayar

Program Twitter. Status akhir tidak dibayar dan tidak dipatch menurut writeup peneliti.
URL asli https://portswigger.net/research/responsible-denial-of-service-with-web-cache-poisoning

Mekanismenya header Range berisi nilai tidak valid membuat aset di abs.twimg.com dan ton.twimg.com membalas error 400 yang bisa menimpa entri cache aset. Peneliti melaporkan sebagai cache poisoning DoS. Twitter memilih tidak mempatch dan tidak membayar. Alasan rinci program tidak dikutip writeup, yang terbaca hanya keputusan akhirnya. Mirip pola kartu 1 header unkeyed jadi error ter-cache. Pelajaran batasnya aset statis besar kadang diterima program sebagai permukaan yang boleh rusak sesaat, dan report DoS aset tanpa bukti user sah benar benar kehilangan fungsi bisa berhenti di nol walau mekanismenya benar.

### 2. Nextcloud, cache poisoning di help.nextcloud.com ditolak karena Discourse pihak ketiga

Program Nextcloud di HackerOne. Disclosed 2019. Status akhir resolved tanpa bounty.
URL asli https://hackerone.com/reports/429747

Mekanismenya cache poisoning di subdomain help yang menjalankan Discourse. Nextcloud menjawab Discourse adalah perangkat lunak pihak ketiga dan tidak eligible bounty di program Nextcloud, perbaikan harus lewat program Discourse sendiri. Report Discourse yang sama kemudian dibayar 256 dolar AS di program Discourse, ada di file berbayar nomor 42. Mirip pola kartu 2 forwarded host ter-cache. Pelajaran batasnya permukaan subdomain yang menjalankan produk pihak ketiga sering di luar eligibility program pemilik domain, report yang sama harus dikirim ke program produknya, bukan program domainnya.

### 3. GitHub npm registry, CPDoS informative walau token apresiasi 500 dolar AS

Program GitHub, writeup peneliti. Status akhir informative, token apresiasi 500 dolar AS, bukan bounty.
URL asli https://bugbounty.wiki/r/github-npm-how-a-single-vulnerability-can-bring-down-the-javascript-ecosystem

Mekanismenya request malformed ke registry.npmjs.org menghasilkan error yang ter-cache dan mengganggu unduhan paket. GitHub menjawab risiko tidak signifikan, reproduksi tidak konsisten, dan eksekusi butuh DDoS atau volumetric abuse yang di luar scope. Peneliti membantah karena satu mesin cukup dan sekitar seperempat request kena. Vonis akhirnya tetap informative. Mirip pola kartu 1 header unkeyed jadi error ter-cache, dengan radius ekosistem JavaScript. Pelajaran batasnya klaim radius besar tanpa angka request kena yang konsisten dan tanpa bukti user sah terganggu membuat triager menurunkan report jadi informative, dan token apresiasi bukan bukti report diterima sebagai kerentanan.

### 4. Semrush, web cache deception earning state informative

Program Semrush di HackerOne. Disclosed 2019. Status akhir informative.
URL asli https://hackerone.com/reports/439021

Judul reportnya web cache deception pada earning state, status disclosednya informative tanpa bounty. Isi dan alasan triager tidak terbaca dari sumber yang dibuka, jadi alasan tidak dikarang di sini. Yang bisa disimpulkan hanya kelas deception di permukaan earning tidak otomatis dibayar di program ini. Mirip pola kartu 4 web cache deception ekstensi statis. Pelajaran batasnya deception yang isi bocorannya keadaan akun bernilai rendah dan tidak ada token atau data pribadi yang bisa dipakai rawan informative, bandingkan report deception berbayar yang bocorannya auth token, CSRF token, atau data pribadi jelas.

### 5. Program tidak disebut CloudFront, awalnya N/A lalu dibayar 1.000 dolar AS sesudah izin poison staging

Program tidak disebut, writeup peneliti. Status awal N/A, status akhir dibayar 1.000 dolar AS severity P3.
URL asli https://bugbounty.wiki/r/writeups-web-cache-poisoning-capability-to-disable-deface-the-app-com-a-tale-of

Mekanismenya cache key CloudFront hampir tidak memasukkan query, path, dan header, header unkeyed panjang menghasilkan teks penyerang yang disimpan di bawah key halaman utama. Report pertama ditutup N/A. Peneliti lalu minta izin meracuni staging, merekam video PoC user sah menerima teks penyerang, dan report dibayar. Kasus ini ada juga di file berbayar nomor 30, di sini dihitung sebagai kasus batas, bukan negatif final. Mirip pola kartu 1 header unkeyed jadi error ter-cache, versi ekstrem cache key kosong. Pelajaran batasnya bukti yang hanya menunjukkan respons penyerang sendiri berubah akan ditolak, bukti user bersih menerima racun yang mengubah vonis, dan izin poison staging adalah jalur resmi membuktikannya tanpa mengganggu produksi.

## Kebijakan program

### 6. Dyson, cache poisoning yang bergantung cache buster acak tidak eligible

Program Dyson di HackerOne. Status kebijakan tertulis.
URL asli https://hackerone.com/dyson

Kebijakannya menyatakan cache poisoning yang bergantung query cache buster acak tidak eligible, hanya dampak pada URL aset default atau standar tanpa parameter arbitrer yang dinilai. Alasannya URL dengan parameter acak buatan penyerang tidak pernah diminta user sah, jadi entri beracunnya tidak pernah disajikan ke siapa pun. Mirip semua pola kartu, ini gerbang buktinya. Pelajaran batasnya cache buster hanya alat uji yang aman, report harus menunjukkan URL bersih yang benar benar diminta user sah bisa diracuni, atau membuktikan cache key mengabaikan query sehingga racun cache buster bocor ke URL bersih.

### 7. Epic Games, cache poisoning hanya valid bila kena user lain beda IP dan persisten

Program Epic Games di HackerOne. Status kebijakan tertulis, CPDoS diklasifikasikan low dengan contoh bounty 500 dolar AS.
URL asli https://hackerone.com/epicgames

Kebijakannya menyatakan cache poisoning atau deception hanya valid bila dampaknya ke user lain dari IP atau browser berbeda dan persisten untuk banyak target. Alasannya tanpa itu yang terbukti hanya cache lokal atau sesi penyerang sendiri. Mirip semua pola kartu. Pelajaran batasnya PoC dua jaringan adalah syarat masuk kelas ini di banyak program, satu browser yang sama tidak membuktikan apa apa soal cache bersama.

### 8. Capital One, cache poisoning yang berujung DoS di luar scope

Program Capital One di HackerOne. Status kebijakan tertulis.
URL asli https://hackerone.com/capital-one-bounty

Kebijakannya menaruh web cache poisoning yang berujung denial of service di luar scope, sedangkan yang berujung XSS atau kerentanan lain dinilai kasus per kasus. Alasannya program bank ini tidak membayar dampak ketersediaan dari kelas ini. Mirip pola kartu 1 header unkeyed jadi error ter-cache, yang di program lain justru paling sering dibayar. Pelajaran batasnya CPDoS adalah pola berbayar di Shopify, GitHub, dan GitLab, tetapi mati total di program yang menulis pengecualian DoS untuk cache poisoning, jadi pola yang sama harus diarahkan ke eskalasi XSS atau dibuang sebelum diuji.

### 9. Marriott, web cache poisoning masuk daftar di luar scope

Program Marriott di HackerOne. Status kebijakan tertulis.
URL asli https://hackerone.com/marriott

Kebijakannya menaruh web cache poisoning di daftar submission di luar scope tanpa membedakan dampak. Roche dan Goldman Sachs menulis pengecualian serupa, Goldman Sachs juga mengecualikan host header injection kecuali akses interim proxy. Alasannya kelas ini dianggap tidak memberi dampak keamanan yang dibayar program. Mirip semua pola kartu. Pelajaran batasnya sebagian program menutup kelas ini total, menemukan bugnya di sana bernilai nol sejak awal, cek daftar pengecualian sebelum satu jam pun dipakai menguji.

### 10. Trello, HTTP dan DNS cache poisoning dikecualikan khusus

Program Trello di Bugcrowd. Status kebijakan tertulis.
URL asli https://bugcrowd.com/engagements/trello

Kebijakannya menyatakan HTTP atau DNS cache poisoning specifically excluded, pola kalimat yang sama muncul sebagai pengecualian standar di banyak program Bugcrowd. EPAM juga mengecualikan cache poisoning tanpa dampak keamanan yang ditunjukkan dan cache control misconfiguration. Alasannya pengecualian standar platform untuk kelas yang dianggap bising. Mirip semua pola kartu. Pelajaran batasnya di Bugcrowd kelas ini mulai dari posisi ditolak, report harus membuktikan dampak keamanan konkret yang keluar dari pengecualian standar, dan banyak program tidak memberi celah itu sama sekali.

### 11. Swiss Post, cache poisoning non qualifying kecuali jadi stored XSS

Program Swiss Post di YesWeHack. Status kebijakan tertulis.
URL asli https://yeswehack.com/programs/swiss-post

Kebijakannya menaruh cache poisoning sebagai non qualifying kecuali penyerang bisa menunjukkan eksploitasi kerentanan qualifying seperti stored XSS lewat cache. vidaXL dan VFS Global menulis pengecualian cache poisoning serupa tanpa celah eskalasi. Alasannya poison saja tanpa muatan dianggap belum dampak. Mirip pola kartu 2 forwarded host ter-cache dan kartu 3 desync. Pelajaran batasnya di program seperti ini target uji bukan membuktikan cache bisa diracuni, melainkan membuktikan rantai sampai script jalan di browser user lain.

### 12. Ninja Kiwi, CDN cache poisoning singkat lewat querystring custom ditolak

Program Ninja Kiwi di Intigriti. Status kebijakan tertulis.
URL asli https://app.intigriti.com/programs/ninjakiwigames/ninjakiwigames/detail

Kebijakannya menolak CDN cache poisoning atau DoS tanpa metode eksploitasi dunia nyata, contoh yang disebut adalah poison singkat memakai custom querystring tanpa dampak ke traffic sah. BMW Group di Intigriti juga melarang DoS termasuk cache poisoning DoS sebagai serangan. Alasannya entri beracun yang hanya hidup di URL buatan penyerang tidak menyentuh user. Mirip pola kartu 1 header unkeyed jadi error ter-cache. Pelajaran batasnya umur entri, URL yang diracuni, dan bukti traffic sah kena adalah tiga angka yang harus ada di report, poison beberapa detik di URL custom adalah contoh penolakan yang tertulis.

### 13. Fifth Third Bank, negative caching Akamai 400 sepuluh detik adalah baseline platform

Program Fifth Third Bank VDP di HackerOne. Status kebijakan tertulis.
URL asli https://hackerone.com/fifth_third_bank_vdp

Kebijakannya menjelaskan Akamai menyimpan respons 400 selama 10 detik di satu edge sebagai negative caching bawaan platform, submission yang tidak memperhitungkan perilaku itu tidak diterima. Alasannya error singkat satu edge adalah perilaku CDN yang disengaja, bukan kerentanan program. Mirip pola kartu 1 header unkeyed jadi error ter-cache. Pelajaran batasnya sebelum mengklaim CPDoS di belakang Akamai atau CDN lain, ukur umur entri, jumlah edge, dan apakah URL bersih user lain benar benar kena, negative caching pendek adalah baseline yang harus dikalahkan bukti.

### 14. Starbucks, cache poisoning berdampak DoS atau risiko minimal masuk pengecualian

Program Starbucks di HackerOne. Status kebijakan tertulis.
URL asli https://hackerone.com/starbucks

Kebijakannya mengecualikan web cache poisoning yang dampaknya DoS atau risiko minimal, contohnya elemen berdampak rendah tumbang di bawah satu menit. Alasannya dampak singkat di permukaan pinggiran tidak sebanding biaya triase. Mirip pola kartu 1 header unkeyed jadi error ter-cache. Pelajaran batasnya durasi dan permukaan menentukan, racun di script inti atau halaman login dibayar ribuan di program lain, racun semenit di elemen pinggiran ditulis sebagai contoh penolakan di sini.

## Tidak dihitung

curl HTTP/2 push cache key poisoning di HackerOne 3630310 statusnya informative dan bugnya diperbaiki maintainer, tetapi itu cache client, bukan web cache bersama, jadi dipakai sebagai pengingat batas kelas saja dan tidak dihitung. Shopify themes awalnya informative lalu dibayar 2.900 dolar AS, pelajarannya sama dengan kasus CloudFront nomor 5 soal bukti lintas cache, tidak dihitung dobel. Report valid tanpa nominal seperti Automattic, Lyst, dan Smule bukan negatif, hanya tidak terbukti berbayar, jadi tidak masuk file ini.
