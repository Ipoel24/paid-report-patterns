# Riset pembanding negatif SQL injection

Tanggal riset 15 Desember 2026. File ini pembanding negatif untuk kartu kuat di sql-injection.md.

Hasil utama 12 kasus negatif dengan alasan triager atau kebijakan program yang terbaca dari sumber yang dibuka. Rinciannya 3 kasus report individual atau keputusan report, yaitu CS Money, AWS VDP, dan Grab soal duplikat satu fix, plus 9 kasus kebijakan program yang menyatakan batas penolakannya secara eksplisit, dari KuCoin lewat Bugcrowd, Netflix, OKG, Socrata lewat Bugcrowd, Informatica, Omise, Anker, Varonis, dan YesWeHack. Kasus kebijakan ditandai jelas sebagai kebijakan, bukan report individual, supaya tidak tercampur hitungannya. Intigriti untuk report negatif individual tidak menghasilkan alasan triager yang terbaca. Google VRP dan Microsoft MSRC juga tidak menghasilkan kasus negatif SQL injection individual yang alasannya terbaca.

## Tema 1. Klaim scanner dan error saja bukan injeksi terbukti

### 1. CS Money, blind SQL injection tidak ditemukan jejaknya

Program CS Money. Platform HackerOne. URL https://hackerone.com/reports/1107536 Tanggal disclosed 16 Apr 2021. Status akhir Informative.

Alasan triager diringkas: program tidak menemukan jejak kerentanan yang dilaporkan dan menutup report sebagai informative sesudah peneliti sendiri membuka opsi penutupan itu bila program yakin masalahnya tidak ada.

Mirip pola blind boolean.

Pelajaran batas: oracle blind harus bisa diulang triager. Klaim boolean tanpa pasangan kontrol benar dan salah yang stabil akan mati sebagai tidak ditemukan.

### 2. Kebijakan Netflix, klaim SQL injection hanya dari scanner

Program Netflix. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/netflix Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah tidak diterima.

Alasan vendor diringkas: klaim SQL injection hanya dari scanner tanpa query pendukung masuk daftar yang tidak diterima, dan submission tanpa payload yang bekerja dinilai tidak lengkap.

Mirip pola blind dan error based.

Pelajaran batas: keluaran scanner adalah sinyal awal. Yang dibayar adalah query pendukung, oracle terkontrol, atau data yang terinferensi.

### 3. Kebijakan KuCoin lewat Bugcrowd, false positive SQL injection

Program KuCoin. Platform Bugcrowd, kasus kebijakan bukan report individual. URL https://bugbounty.fyi/programs/kucoin-managed-bug-bounty-program Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah out of scope.

Alasan vendor diringkas: false positive SQL injection tidak diterima, peneliti diminta memberi PoC yang bekerja dan menunjukkan kemampuan mengambil nama database atau nama user saat ini.

Mirip pola semua SQL injection.

Pelajaran batas: di program finansial, bukti minimumnya sering disebut eksplisit. Ambil nama database dan user database sendiri sebagai penanda, berhenti sebelum data pengguna asli.

### 4. Kebijakan OKG, false positive tanpa PoC ekstraksi

Program OKG. Platform HackerOne, kasus kebijakan bukan report individual. URL https://bugbounty.fyi/programs/okg Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah tidak diterima.

Alasan vendor diringkas: false positive SQL injection tanpa PoC yang bekerja dan menunjukkan ekstraksi nama database atau user tidak diterima, report alat otomatis juga tidak diterima.

Mirip pola blind dan union.

Pelajaran batas: batasnya sama dengan KuCoin. Tanpa ekstraksi penanda yang terkontrol, klaimnya dianggap false positive.

### 5. Kebijakan Anker, false positive SQL injection

Program Anker. Platform HackerOne, kasus kebijakan bukan report individual. URL https://bugbounty.fyi/programs/anker Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah tidak diterima.

Alasan vendor diringkas: false positive SQL injection masuk daftar tidak diterima dan peneliti diminta PoC yang menunjukkan nama database atau nama user saat ini.

Mirip pola semua SQL injection.

Pelajaran batas: tiga program berbeda memakai kalimat batas yang sama. Itu sinyal kuat bahwa penanda database adalah gerbang intake kelas ini.

### 6. Kebijakan Informatica, report alat otomatis ditutup Not Applicable

Program Informatica. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/informatica Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah Not Applicable untuk kategori non qualifying.

Alasan vendor diringkas: report dari alat otomatis atau scan masuk non qualifying dan ditutup Not Applicable, walau SQL injection sendiri termasuk qualifying.

Mirip pola scanner SQL injection.

Pelajaran batas: kelasnya qualifying tidak menyelamatkan report scanner. Bukti manual tetap wajib.

## Tema 2. Bypass filter tanpa sink dan query bahasa khusus tanpa data privat

### 7. AWS VDP, bypass deteksi WAF berakhir Informative

Program AWS VDP. Platform HackerOne. URL https://hackerone.com/reports/3591725 Tanggal disclosed 15 Apr 2026. Status akhir Informative.

Alasan triager diringkas dari sumber yang dibuka: payload mutasi memang melewati managed rule set sensitivitas rendah dan jalan di backend demo yang sengaja rentan, tetapi temuan itu dinilai informative karena butuh backend yang sudah rentan SQL injection, spesifik MySQL, dan demo memakai multi statement, sedangkan konfigurasi yang diperkuat tidak berhasil dilewati secara andal.

Mirip pola union dan bypass WAF.

Pelajaran batas: melewati WAF bukan SQL injection itu sendiri. Versi berbayar butuh sink nyata di aset program dan data atau oracle dari sink itu, seperti union Zomato yang sampai hasil terbaca.

### 8. Kebijakan Socrata lewat Bugcrowd, injeksi SoQL tanpa data privat

Program Tyler Technologies Data and Insights Socrata. Platform Bugcrowd, kasus kebijakan bukan report individual. URL https://bugcrowd.com/engagements/tyler-tech-data-insights Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah tidak diterima untuk kategori yang dikecualikan.

Alasan vendor diringkas: report injeksi terhadap SoQL dan API di atasnya tidak diterima kecuali menunjukkan data yang tidak berhak dilihat peneliti, dataset privat, data tenant lain, atau aksi tulis.

Mirip pola query analitik dan filter.

Pelajaran batas: bahasa query khusus yang memang dirancang buat query publik bukan SQL injection hanya karena sintaksnya bisa dibentuk. Batasnya data privat, tenant lain, atau tulis.

### 9. Kebijakan YesWeHack, hipotesis tanpa PoC eksploitable

Program YesWeHack. Platform YesWeHack, kasus kebijakan bukan report individual. URL https://yeswehack.com/programs/yes-we-hack Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah non qualifying.

Alasan vendor diringkas: code injection termasuk SQL adalah qualifying, tetapi celah hipotetis dan best practice tanpa PoC eksploitable, CVE dikenal tanpa PoC yang bekerja, dan library usang tanpa dampak terbukti masuk non qualifying.

Mirip pola semua SQL injection.

Pelajaran batas: di YesWeHack kelasnya diterima, buktinya yang menentukan. Hipotesis sink tanpa oracle atau ekstraksi berhenti di non qualifying.

## Tema 3. Duplikat satu fix, pihak ketiga, dan tidak bisa diulang

### 10. Grab Formidable Pro, report saudara dianggap duplikat satu fix

Program Grab. Platform HackerOne. URL https://hackerone.com/reports/273946 Tanggal disclosed 17 Nov 2017. Status akhir report utama resolved berbayar, dua report saudara pada plugin yang sama dianggap duplikat karena satu fix.

Alasan triager diringkas: bila satu fix menyelesaikan beberapa kerentanan, program memperlakukannya sebagai satu kerentanan. Menghapus plugin adalah satu fix, jadi dua report lain dianggap duplikat walau tetap diberi 250 dolar AS masing masing sebagai apresiasi.

Mirip pola plugin pihak ketiga dan permukaan saudara.

Pelajaran batas: banyak sink pada komponen yang sama tidak otomatis banyak bounty. Kelompokkan berdasarkan root cause dan fix, dan jangan mengklaim RCE yang tidak terkonfirmasi karena program menolak menaikkan bounty untuk klaim itu.

### 11. Kebijakan Omise, perangkat lunak di luar kendali dan duplikat

Program Omise. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/omise Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah Not Applicable atau Duplicate untuk kategori pengecualian.

Alasan vendor diringkas: isu pada perangkat lunak yang tidak berada di bawah kendali Omise, termasuk dependensi eksternal, tidak eligible, dan report pengecualian bisa ditutup Not Applicable atau Duplicate.

Mirip pola plugin dan perangkat lunak pihak ketiga.

Pelajaran batas: plugin pihak ketiga hanya hidup bila aset program yang memakainya masuk scope dan dataset program ada di baliknya, seperti Grab dan Uber. Library rentan sendirian tanpa aset dan data program akan gugur.

### 12. Kebijakan Varonis, tidak bisa diulang dan tanpa dampak praktis

Program Varonis. Platform HackerOne, kasus kebijakan bukan report individual. URL https://hackerone.com/varonis Tanggal tidak berlaku. Status akhir yang dinyatakan kebijakan adalah Not Applicable.

Alasan vendor diringkas: injeksi tanpa jalur eksploitasi praktis tidak eligible, dan report yang tidak bisa diulang, buktinya kurang, atau dampak keamanannya tidak ditunjukkan bisa ditutup Not Applicable.

Mirip pola blind dan order.

Pelajaran batas: jalur eksploitasi praktis harus ditunjukkan, bukan disebut. Oracle yang tidak bisa diulang triager sama lemahnya dengan klaim scanner.

## Tidak dihitung

Report Starbucks SQL injection proof of concept yang berakhir Not Applicable terbaca statusnya dari hacktivity peneliti, tetapi alasan triagernya tidak terbaca, jadi tidak dihitung. Bugcrowd NASA order parameter SQL injection berakhir resolved P1 di program disclosure, tetapi nominal bounty tidak ada karena programnya disclosure, jadi tidak dihitung sebagai berbayar dan tidak dihitung sebagai negatif. Intigriti challenge Critter Gallery SQL injection tidak dihitung karena challenge tanpa bounty dan bukan report program. YesWeHack dojo SQL injection tidak dihitung karena itu latihan. Report Automattic yang resolved tanpa nominal tidak masuk negatif karena vonisnya positif. Kebijakan PubNub soal scanner dan teori tanpa PoC dicari dan terbaca, tetapi tidak dimasukkan ke hitungan utama supaya tema scanner tidak dobel berlebihan, arahnya sejalan dengan Netflix dan Informatica.
