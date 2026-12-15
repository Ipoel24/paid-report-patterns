# Riset GraphQL Negatif 2026-12-15

## Angka dulu

13 pembanding negatif dengan alasan triager atau vendor yang terbaca. Rinciannya 7 report atau writeup individual dan 6 kasus kebijakan program. Kasus kebijakan ditandai jelas dan tidak dihitung sebagai report individual. Status saja tanpa alasan tidak dihitung.

## Introspection dan schema terlihat bukan dampak

1. Shopify, GraphQL introspection storefront. Report individual. Platform HackerOne. Disclosed 17 Sep 2025. Status akhir Informative. https://hackerone.com/reports/2886723
Alasan program introspection sengaja diaktifkan, schema yang kembali bukan akses data atau modifikasi tanpa izin, dan peneliti justru dianjurkan memakai schema buat mencari isu sah. Pelajaran batas introspection sendirian bukan kerentanan. Pola mirip permukaan tanpa autentikasi dan introspection.

2. Shopify, kebijakan GraphQL introspection. Kasus kebijakan, bukan report individual. https://www.shopify.com/bugbounty/criteria
Alasan vendor introspection sengaja diekspos, ineligible buat dilaporkan, dan silakan dipakai sebagai resource. Pelajaran batas schema adalah peta, bukan bukti. Yang dibayar operasi privat yang benar benar bisa dieksekusi, seperti kasus Enjin di daftar berbayar.

3. Bugcrowd, taksonomi GraphQL Introspection Enabled P5. Kasus kebijakan platform, bukan report individual. https://github.com/bugcrowd/vulnerability-rating-taxonomy/releases
Alasan platform introspection masuk Sensitive Data Exposure dengan prioritas P5 informational. Pelajaran batas di platform Bugcrowd introspection tanpa rantai dampak berhenti di informational.

4. Program Swiss tidak disebut, GraphiQL dan introspection terbuka tetapi mutation ditolak resolver. Writeup individual, program disamarkan. Writeup 22 Mei 2026. Status akhir Informative dengan bonus courtesy 50 CHF. https://static.rdintel.com/news/item/medium_bb/https://infosecwriteups.com/rejected-but-rewarded-what-a-graphql-misconfiguration-taught-me-about-bug-bounty-triage-a69a9f42e12c%3Fsource=rss------bug_bounty-5
Alasan triager yang diceritakan writeup mutation memang terlihat di schema, tetapi resolver punya authorization check dan role anonymous tidak bisa menjalankannya. Pelajaran batas schema visibility tidak sama exploitability. Uji eksekusi aman dulu sebelum menilai severity.

## Batching, alias, cost, dan DoS dibatasi keras

5. Shopify, bypass rate limit lewat negative cost query. Report individual. Platform HackerOne. Status akhir Resolved tetapi tidak eligible bounty. https://hackerone.com/reports/481518
Alasan program dampak eksploitasinya DoS, tipe itu ineligible di programnya, dan membayar report ini tidak adil buat peneliti lain yang melaporkan isu serupa. Mekanismenya first bernilai negatif mengisi ulang bucket rate limit. Pelajaran batas bypass cost yang dampaknya cuma DoS bisa nol walau mekanismenya rapi.

6. Shopify, kebijakan GraphQL alias dan directive overloading. Kasus kebijakan, bukan report individual. https://www.shopify.com/bugbounty/criteria
Alasan vendor alias dan directive overloading hanya eligible bila memenuhi kriteria DoS, yaitu satu user satu request menyebabkan gangguan signifikan ke seluruh service. Request lambat yang akhirnya selesai tidak dihitung. Pelajaran batas alias banyak belum tentu dampak.

7. HackerOne, kebijakan DoS diperketat sesudah report aliasing dibayar. Kasus kebijakan, bukan report negatif individual. https://hackerone.com/reports/3287208
Alasan program report aliasing mutation dibayar menurut pedoman lama, dan sejak Oktober 2025 kebijakan DoS diperketat dengan syarat keamanan dan pengujian yang lebih ketat. Pelajaran batas nominal aliasing lama tidak bisa digeneralisasi ke program dan waktu sekarang. Cek kebijakan DoS program tujuan sebelum menguji beban.

## Batas permission yang ternyata bukan batas keamanan

8. Shopify, kebijakan staff member permissions. Kasus kebijakan, bukan report individual. https://www.shopify.com/bugbounty/criteria
Alasan vendor permission staff hanya relevan bila eskalasi ke sensitive permissions seperti Manage Settings, Manage Payment Settings, dan Themes, atau dampak finansial langsung, atau Buyer PII yang belum diizinkan. Di luar kategori itu report bisa ditutup N/A. Pelajaran batas staff bisa menyentuh field lain belum cukup, harus sampai ke tiga kategori dampak itu.

9. Shopify, klarifikasi permissions dan data terkait yang memang termasuk permission. Kasus kebijakan, bukan report individual. https://www.shopify.com/bugbounty/resources/clarifications-to-the-shopify-bug-bounty-program
Alasan vendor sebagian permission memang sengaja mencakup data terkait, contohnya staff Orders bisa melihat detail customer pada order by design. Reward permissions juga dibatasi modelnya sendiri. Pelajaran batas baca model permission program sebelum mengklaim field bocor.

10. Shopify, admin mengawasi record staff dalam organisasi yang sama. Writeup individual, ID report tidak disebut. Writeup 1 Apr 2026. Status akhir Informative. https://static.rdintel.com/news/item/medium_bb/https://medium.com/@jmaablogs/my-first-bug-bounty-report-526f34c83ea3%3Fsource=rss------bug_bounty-5
Alasan tim keamanan yang diceritakan writeup admin memang dirancang mengawasi dan mengelola record staff dalam organisasi yang sama. IDOR valid harus lintas organisasi, atau staff naik ke hak admin. Pelajaran batas beda role dalam satu organisasi belum tentu batas kepercayaan.

11. Facebook Workplace, lower privileged user menghapus frontline member lewat GraphQL. Writeup individual. Report 31 Jul 2020, patched 17 Sep 2020, ditutup Informative 22 Sep 2020. https://shubhamchaskar.com/vpe-facebook-workplace/
Alasan tim keamanan yang dikutip writeup dampaknya tidak mencapai minimum impact bar, karena user yang sama juga bisa menghapus user dari instance dan mencapai efek harga yang sama, beda log saja tidak cukup. Pelajaran batas mutation tanpa authorization check tetap bisa gugur bila aktornya sudah punya jalan sah ke dampak yang sama.

## Data yang dinilai tidak sensitif dan duplicate

12. HackerOne, akses info terbatas program privat sebagai ex reporter, participant, dan ex staff. Report individual. Platform HackerOne. Disclosed 24 Des 2024. Status akhir Informative. https://hackerone.com/reports/2632876
Alasan yang diceritakan report program menutup bypass ini sebagai informative dengan klaim data yang terekspos tidak sensitif, sesudah report asalnya sempat dihargai low. Ini klaim peneliti di report, bukan kutipan triager yang terverifikasi terpisah. Pelajaran batas field program privat yang nilainya rendah bisa berhenti informative, beda dengan private_comment dan asset group yang dibayar.

13. GitLab, GraphQL query sensitive information disclosure. Report individual. Platform HackerOne. Disclosed 8 Mar 2021. Status akhir Duplicate. https://hackerone.com/reports/985124
Alasan status duplicate terbaca dari mirror disclosed, detail report asalnya tidak dibaca penuh. Pelajaran batas query users dan field email adalah permukaan yang ramai, risiko duplicate tinggi, dan novelty harus dicek sebelum deep dive.

## Tidak dihitung

Report GraphQL informative lain yang statusnya terbaca tetapi alasan triagernya tidak terbaca tidak dihitung di daftar ini. Contohnya beberapa report HackerOne informative dan introspection duplicate yang hanya muncul sebagai baris status di mirror. Status tanpa alasan tidak cukup buat jadi pembanding negatif.

Kasus subscription websocket staff yang permissionnya dicabut di Shopify tidak dihitung. Writeupnya menyebut program mengandalkan token berumur pendek sebagai mitigasi, tetapi status akhir dan nominal tidak terbaca dari potongan yang dibuka.

## Ringkasan batas

Introspection dan schema terlihat bukan dampak. Alias, batching, dan cost bypass gugur bila dampaknya cuma request lambat atau DoS di program yang menolak DoS. Permission staff harus sampai ke sensitive permission, dampak finansial langsung, atau Buyer PII. Admin mengawasi staff satu organisasi bukan IDOR. Mutation tanpa cek tetap gugur bila aktor sudah punya jalan sah ke dampak yang sama. Field privat bernilai rendah bisa informative. Query enumerasi user ramai dan rawan duplicate.
