# Riset pembanding negatif race condition

Tanggal riset 15 Desember 2026. File ini pembanding negatif untuk kartu kuat di race-condition.md.

Hasil utama 14 kasus negatif dengan alasan triager atau kebijakan program yang terbaca dari sumber yang dibuka. Rinciannya 3 kasus report individual atau keputusan direct, yaitu Stripe promotion code, WakaTime organisasi nama sama, dan Starbucks gift card direct, plus 11 kasus kebijakan program yang menyatakan batas penolakannya secara eksplisit, dari Shopify, FetLife, HubSpot, Basecamp, pixiv, Matomo, Airtable, Privy, Mattermost, Netflix, dan Bitwarden. Kasus kebijakan ditandai jelas sebagai kebijakan, bukan report individual, supaya tidak tercampur hitungannya. Intigriti dan YesWeHack untuk report negatif individual tidak menghasilkan alasan triager yang terbaca. Google VRP dan Microsoft MSRC juga tidak menghasilkan kasus negatif race condition individual yang alasannya terbaca.

## Tema 1. Dampak berhenti di satu jendela race atau tidak bisa diulang

### 1. Stripe, promotion code melewati limit redemption berakhir Informative

Program Stripe. Platform HackerOne. URL https://hackerone.com/reports/1717650 Tanggal disclosed 13 Feb 2023. Status akhir awal Informative.

Alasan triager diringkas: program awalnya mengira race hanya menambah sedikit redemption. Sesudah PoC 25 redemption program meninjau ulang, tetapi tetap menilai dampak terbatas karena race tidak bisa dipicu lagi untuk promotion code yang sama sesudah pemicuan pertama.

Mirip pola kupon dan kredit sekali pakai.

Pelajaran batas: buktikan pengulangan, skala, atau kerugian yang tidak berhenti pada satu jendela race. Satu kode yang hanya bisa dirace sekali dinilai jauh lebih ringan daripada kredit yang bisa dicetak berulang.

### 2. Starbucks direct, gift card race terbukti tetapi tanpa bounty

Program Starbucks. Platform direct, bukan report platform. URL https://www.josipfranjkovic.com/blog/race-conditions-on-web Tanggal kejadian 2015. Status akhir tidak ada bounty.

Alasan perusahaan diringkas dari cerita peneliti: saldo gift card terbukti naik dari 15 menjadi 20 dolar AS lewat transfer paralel, tetapi respons perusahaan bernada fraud dan malicious actions, bukan penghargaan report.

Mirip pola gift card dan saldo dipakai berulang.

Pelajaran batas: bukti dampak saja tidak cukup tanpa program bounty yang jelas dan jalur disclosure yang diakui. Di program resmi pun saldo yang bisa dibalik logika belakang layar menurunkan nilai report.

## Tema 2. Limit plan, kuota, dan counter tanpa uang data atau privilegenya

### 3. Kebijakan Shopify, race plan limit tidak eligible

Program Shopify. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/shopify/policy_versions?type=team&change=3740142 Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah tidak eligible.

Alasan vendor diringkas: race harus exploitable dan memberi akses informasi sensitif. Race yang hanya memberi akses fitur berbayar atau melewati limit staff dan plan tidak eligible. Report lokasi 413759 juga menyatakan Shopify tidak lagi menerima report race bypass plan limits.

Mirip pola limit objek dan jendela provisioning.

Pelajaran batas: limit plan yang dulu dibayar 500 dolar AS sekarang ditutup kebijakan. Versi yang hidup harus membuka data sensitif, uang, atau akses pihak lain.

### 4. Kebijakan FetLife, race numerical limits dan counters di luar scope

Program FetLife. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/fetlife Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah out of scope.

Alasan vendor diringkas: race bypass numerical limits atau counters, termasuk invite, favorite, collection, dan poll votes, tidak eligible tanpa paparan data sensitif atau eskalasi privilegenya.

Mirip pola limit undangan dan counter duplikat.

Pelajaran batas: invite dan counter yang sama persis dengan pola berbayar lama bisa mati total oleh kebijakan program. Baca pengecualian race sebelum menghabiskan waktu di limit.

### 5. Kebijakan HubSpot, race bypass subscription limits tidak rewardable

Program HubSpot. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/hubspot/policy_scopes Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah tidak rewardable.

Alasan vendor diringkas: race condition yang melewati subscription limits masuk daftar yang dikecualikan dari bounty.

Mirip pola limit objek dan plan.

Pelajaran batas: subscription limit adalah soft boundary di banyak SaaS. Tanpa data tenant lain, privilegenya, atau denial of service ke pelanggan lain, reportnya berhenti.

### 6. Kebijakan Basecamp, race tanpa kompromi keamanan di luar scope

Program Basecamp. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/basecamp Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah out of scope.

Alasan vendor diringkas: race yang tidak mengompromikan keamanan user atau Basecamp di luar scope, termasuk race yang melewati limit plan saat ini.

Mirip pola limit objek.

Pelajaran batas: kalimat batasnya keamanan user atau vendor, bukan sekadar aturan fitur yang dilanggar. Tunjukkan siapa yang dirugikan dan batas apa yang runtuh.

### 7. Kebijakan pixiv, race tanpa risiko privasi atau uang di luar scope

Program pixiv. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/pixiv Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah out of scope.

Alasan vendor diringkas: race condition yang tidak melibatkan risiko privasi atau uang masuk daftar out of scope dan known issues.

Mirip pola counter duplikat dan limit objek.

Pelajaran batas: privasi dan uang adalah dua kata kunci gerbangnya. Counter kosmetik tanpa dua hal itu tidak punya jalan.

### 8. Kebijakan Matomo, race bypass limits dan quotas di luar scope

Program Matomo. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/matomo Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah Not Applicable untuk daftar out of scope.

Alasan vendor diringkas: race condition untuk melewati limits atau quotas di luar scope, dan kerentanan race atau rantai yang bergantung padanya dibatasi low severity.

Mirip pola limit objek dan TOCTOU.

Pelajaran batas: bahkan race yang lolos di program ini plafonnya low. Rantai yang bergantung pada race tidak otomatis naik severity.

### 9. Kebijakan Airtable, plan limit race adalah soft boundary

Program Airtable. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/airtable Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah out of scope.

Alasan vendor diringkas: melewati plan atau billing limits workspace sendiri lewat request concurrent atau race adalah kontrol billing yang ditegakkan lunak by design, bukan batas keamanan, kecuali ada akses data tenant lain, privilegenya melewati workspace sendiri, atau denial of service ke pelanggan lain.

Mirip pola limit objek dan counter.

Pelajaran batas: ini rumusan paling jelas soal soft boundary. Tiga jalan keluarnya disebut eksplisit, yaitu data tenant lain, privilegenya, atau gangguan pelanggan lain.

### 10. Kebijakan Privy, race soft limited features di luar scope

Program Privy. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/privy-bbp Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah out of scope.

Alasan vendor diringkas: race untuk menambah member, app, atau fitur soft limited lain di luar scope, dan bypass feature gating atau billing controls juga dianggap soft boundary yang disengaja.

Mirip pola limit objek dan klaim unik.

Pelajaran batas: kata soft limited di kebijakan adalah tanda berhenti. Cari permukaan uang, data, atau privilegenya, bukan jumlah objek.

### 11. Kebijakan Mattermost, race bypass limit adalah known issue

Program Mattermost. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/mattermost Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah Not Applicable.

Alasan vendor diringkas: race condition yang melewati limit masuk daftar known issues yang tidak akan diperbaiki dan ditutup Not Applicable.

Mirip pola limit objek.

Pelajaran batas: known issue menutup report walau mekanismenya benar. Cek daftar known issues program sebelum submit kelas limit.

### 12. Kebijakan Netflix, profile creation race adalah known issue

Program Netflix. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/netflix Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah known dan actively tracked.

Alasan vendor diringkas: profile creation race pada limit profil per akun dan masalah PIN disebut kelas yang sudah diketahui dan sedang ditangani. Di sisi lain kebijakan yang sama menyebut signal handler race native pernah dibayar 4.000 dolar AS, tetapi angka kebijakan saja tidak dihitung sebagai report inti.

Mirip pola limit objek dan state bersama native.

Pelajaran batas: program yang sama bisa membayar race native dan menolak race limit profil. Kelasnya sama, batas yang ditembus beda jauh.

### 13. Kebijakan Bitwarden, race business logic di luar scope

Program Bitwarden. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/bitwarden Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah out of scope.

Alasan vendor diringkas: race condition yang memengaruhi business logic masuk daftar kelas di luar scope, bersama client manipulation untuk fitur premium.

Mirip pola kupon, limit, dan counter.

Pelajaran batas: di program keamanan produk, business logic race bisa dikecualikan sebagai kelas. Baca pengecualian kelas sebelum membangun PoC.

## Tema 3. Unik nama tanpa dampak lanjutan

### 14. WakaTime, organisasi nama sama dinilai bug bukan kerentanan

Program WakaTime. Platform HackerOne. URL https://hackerone.com/reports/3248712 Tanggal disclosed 14 Jul 2025. Status akhir Not Applicable.

Alasan triager diringkas: request paralel memang melewati cek unik nama organisasi dan membuat banyak organisasi bernama sama, tetapi program menilai itu bug, bukan kerentanan, dan menutupnya Not Applicable sesudah peneliti membantah.

Mirip pola klaim unik dan registrasi.

Pelajaran batas: unik nama saja tidak cukup. Klaim unik yang dibayar membuka registrasi, keanggotaan, atau akses, bukan sekadar label duplikat.

## Tidak dihitung

Malwarebytes report 3020733 email verification bypass via race berstatus Informative, tetapi alasan triagernya tidak terbaca dari sumber yang dibuka, jadi tidak dihitung negatif.

Kiteworks YesWeHack tidak dihitung karena kalimat pengecualian race condition tidak terbaca pada halaman program yang dibuka.

curl report TOCTOU symlink dan HTTP2 connection reuse berstatus N/A pada daftar disclosed, tetapi alasan triagernya tidak terbaca cukup jelas dari sumber yang dibuka, jadi tidak dihitung negatif.

Bugcrowd marketplace gift card race dari cerita peneliti tidak dihitung karena program tidak disebut dan alasan triager tidak terbaca dari sumber asli.

Netflix signal handler race 4.000 dolar AS pada kebijakan tidak dihitung berbayar karena report individualnya tidak ditemukan.
