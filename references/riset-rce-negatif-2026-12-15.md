# Riset pembanding negatif RCE

Tanggal riset 15 Desember 2026. File ini pembanding negatif untuk kartu pola di rce.md.

Hasil utama 12 kasus dengan status akhir negatif dan alasan triager atau vendor yang terbaca dari sumber yang dibuka. Rinciannya semua 12 kasus HackerOne. Status akhirnya Informative 7 kasus, Not Applicable 4 kasus, dan Duplicate 1 kasus. Intigriti, YesWeHack, Bugcrowd, Google VRP, dan Microsoft MSRC dicari juga, tetapi tidak ditemukan kasus negatif RCE publik dengan alasan triager yang terbaca sebagai teks resmi. Kasus yang alasannya tidak terbaca tidak dihitung dan dicatat di bagian akhir.

Catatan sumber apa adanya. Sebagian alasan terbaca dari komentar vendor di report, ringkasan disclosure program, kebijakan resmi program, atau advisory vendor. Tiap kasus menyebut sumber alasannya supaya tidak diklaim sebagai kata triager bila yang terbaca kebijakan program.

## Tema fitur memang menjalankan kode, extension tepercaya, dan self RCE

### 1. PortSwigger, extension Burp menjalankan kode dengan izin pengguna

Program PortSwigger Web Security. Platform HackerOne. Judul singkat Burp Suite extensions can execute arbitrary code. URL https://hackerone.com/reports/3014158 Tanggal disclosed 26 Feb 2025. Status akhir Informative.

Alasan vendor diringkas dari kebijakan program yang terbaca: extension dan file konfigurasi dianggap tepercaya, Bambdas dan extension memang bisa menjalankan kode arbitrer by design, dan PoC yang bertumpu eksekusi kode lokal tidak diterima kecuali menargetkan sistem eksternal. Korban harus memasang dan menjalankan extension itu sendiri.

Mirip pola klien desktop dan extension menjembatani konten ke host.

Pelajaran batas: kode yang sengaja dimuat korban sebagai extension tepercaya bukan penembusan batas. Versi berbayar butuh website atau file tidak tepercaya yang mencapai eksekusi tanpa korban memasang kode, seperti report scanner debugging yang dibayar.

### 2. AWS VDP, tool diagram MCP menjalankan Python yang diserahkan pengguna

Program AWS VDP. Platform HackerOne. Judul singkat arbitrary code execution via scanner bypass in aws-diagram-mcp-server exec namespace. URL https://hackerone.com/reports/3557138 Tanggal disclosed 9 Mar 2026. Status akhir Informative.

Alasan program diringkas dari ringkasan disclosure yang terbaca: report ini informative terkait fitur yang dimasukkan menanggapi masukan sebelumnya di repo open source. Tool memang menerima kode Python untuk membuat diagram dan menjalankannya dengan exec, scanner string bisa dilewati refleksi sampai perintah OS dan baca file.

Mirip pola evaluator kode dan sandbox yang dijanjikan mengisolasi.

Pelajaran batas: exec atas kode yang memang diserahkan pengguna ke tool lokal sering dibaca self RCE. Scanner denylist yang lemah belum cukup. Versi berbayar butuh kode pihak lain jalan di host korban tanpa persetujuan, atau layanan bersama tempat satu tenant mencapai host tenant lain.

### 3. AWS VDP, konfigurasi MCP workspace Amazon Q menjalankan perintah

Program AWS VDP. Platform HackerOne. Judul singkat command injection on Amazon Q Developer CLI via malicious mcp.json. URL https://hackerone.com/reports/3427370 Tanggal disclosed 16 Jan 2026. Status akhir Informative.

Alasan vendor diringkas dari liputan sekunder yang terbaca: AWS menutupnya sebagai fungsi yang dimaksud, file konfigurasi workspace memang bisa diedit pengguna by design dan mempercayai konfigurasi workspace adalah tanggung jawab sisi pelanggan. Report serupa di permukaan lain kemudian jadi CVE pada laporan berbeda, jadi kasus ini tidak dicampur dengan temuan itu.

Mirip pola konfigurasi repo atau workspace mencapai shell host.

Pelajaran batas: file konfigurasi yang memang mendefinisikan perintah untuk dijalankan tool lokal berada dekat wilayah tepercaya. Versi berbayar butuh bukti tool menjalankan konfigurasi repo asing tanpa prompt persetujuan dan tanpa tanda workspace dipercaya, dibedakan jelas dari perilaku yang didokumentasikan.

### 4. curl, opsi engine memuat library atas perintah pengguna sendiri

Program curl. Platform HackerOne. Judul singkat RCE via arbitrary library loading in engine option. URL https://hackerone.com/reports/3293801 Tanggal disclosed 10 Aug 2025. Status akhir Not Applicable.

Alasan vendor diringkas dari kebijakan disclosure curl yang terbaca: menipu pengguna menjalankan command line tertentu bukan masalah keamanan curl, karena penyerang yang bisa membuat korban menjalankan command line pilihan sudah bisa menyuruh perintah yang jauh lebih buruk. Opsi engine memang memuat library yang ditunjuk pemanggil.

Mirip pola argument injection ke tool eksternal.

Pelajaran batas: opsi lokal yang memang diperintah pengguna sendiri bukan injection. Versi berbayar butuh aplikasi server yang meneruskan input penyerang ke opsi itu tanpa pemisahan argumen, dengan bukti aplikasi nyatanya.

### 5. curl, wcurl meneruskan opsi curl dari pemanggilnya

Program curl. Platform HackerOne. Judul singkat wcurl argument injection via unquoted variable. URL https://hackerone.com/reports/3523953 Tanggal disclosed 26 Jan 2026. Status akhir Not Applicable.

Alasan vendor diringkas dari manual wcurl yang terbaca: opsi curl memang diteruskan apa adanya ke invokasi curl, semua isinya menjadi bagian command line curl, dan manualnya memperingatkan jangan membangunnya dari input tidak tepercaya. Pass through itu perilaku yang didokumentasikan.

Mirip pola argument injection ke tool eksternal.

Pelajaran batas: wrapper yang mendokumentasikan pass through opsi tidak otomatis rentan. Yang rentan adalah aplikasi yang mengisi opsi itu dari input penyerang. Report harus menunjuk aplikasi atau jalur servernya, bukan wrappernya saja.

## Tema sink tidak nyata dan input memang tepercaya

### 6. Nextcloud, fungsi exec hanya dipanggil nilai hard coded

Program Nextcloud. Platform HackerOne. Judul singkat Nextcloud Server Remote Command Execution. URL https://hackerone.com/reports/226896 Tanggal disclosed 10 May 2017. Status akhir Not Applicable.

Alasan vendor diringkas dari ringkasan program di report: kode itu hanya dipanggil dengan nilai hard coded dan input tepercaya. Fungsi yang bisa menerima input dan mengevaluasinya bukan risiko keamanan dengan sendirinya kecuali input pengguna benar benar diteruskan ke fungsi itu. CVE yang diminta reporter kemudian ditolak.

Mirip pola input pengguna masuk shell.

Pelajaran batas: keberadaan sink exec di kode bukan temuan. Wajib tunjukkan jalur input penyerang mencapai sink itu di versi yang didukung, lengkap request dan output eksekusinya.

### 7. curl, klaim SSTI command injection dengan opsi yang tidak ada

Program curl. Platform HackerOne. Judul singkat SSTI leads to command injection. URL https://hackerone.com/reports/3584149 Tanggal disclosed 4 Mar 2026. Status akhir Not Applicable.

Alasan vendor diringkas dari komentar penutup yang terbaca: curl tidak punya opsi yang disarankan report, command line yang diajukan halusinasi, dan versi yang diuji 7.55.1 dari 2017. Staff menyuruh uji ulang versi terbaru dan memeriksa kesalahan yang jelas sebelum submit.

Mirip pola template injection dan argument injection.

Pelajaran batas: nama parameter dan payload template tidak cukup. Buktikan opsi atau endpoint ada di versi yang didukung dan sink benar benar mengevaluasi, dengan output perintah yang teramati.

### 8. curl, broker MQTT jahat mengirim paket di luar urutan

Program curl. Platform HackerOne. Judul singkat MQTT CONNACK packet type bypass leads to RCE via malicious broker. URL https://hackerone.com/reports/3712343 Tanggal disclosed 5 May 2026. Status akhir Informative.

Alasan vendor diringkas dari kebijakan disclosure curl yang terbaca: bila celah hanya terpicu karena server atau proxy jahat, celahnya harus lebih buruk dari kerusakan yang sudah bisa dilakukan penyerang itu agar dianggap masalah keamanan. Broker yang dipilih pengguna memang mengendalikan data yang diterima curl dari broker itu.

Mirip pola parser protokol mencapai eksekusi.

Pelajaran batas: server jahat yang memang sumber data korban adalah posisi penyerang yang lemah. Versi berbayar butuh dampak yang melampaui data yang memang dikirim server itu, misalnya eksekusi tanpa korban mengarahkan output ke shell.

## Tema prasyarat config, secret, dan versi lama

### 9. AWS VDP, Airflow lama di MWAA dengan izin upload DAG

Program AWS VDP. Platform HackerOne. Judul singkat RCE in Amazon MWAA due outdated Apache Airflow version. URL https://hackerone.com/reports/3217840 Tanggal disclosed 14 Aug 2025. Status akhir Informative.

Alasan vendor diringkas dari writeup peneliti yang terbaca: AWS menutup Informative, menurunkan severity High ke Low, menyebut risikonya rendah, dan memberi reward merchandise 40 dolar AS, bukan bounty. Mekanismenya CVE publik SSTI doc_md Airflow versi lama, perlu izin edit DAG atau upload DAG ke S3.

Mirip pola template injection di lingkungan workflow.

Pelajaran batas: RCE di lingkungan workflow tempat pengguna memang mengunggah kode DAG dinilai jauh lebih rendah, apalagi CVE publik dan versi lama. Versi berbayar butuh bukti lintas tenant atau keluar dari lingkungan workflow pelanggan sendiri.

### 10. Ruby on Rails, traversal Active Storage perlu secret key base

Program Ruby on Rails. Platform HackerOne. Judul singkat path traversal in ActiveStorage and lead RCE. URL https://hackerone.com/reports/2334455 Tanggal disclosed 8 Oct 2024. Status akhir Informative.

Alasan diringkas dari issue GitHub Rails yang dibuka: report diperlakukan Informative dan penyerang harus tahu nilai secret key base untuk memalsukan token storage bertraversal. Tanpa secret itu token tidak bisa dibuat.

Mirip pola tulis file di luar direktori dan deserialization sesi.

Pelajaran batas: prasyarat secret aplikasi yang belum bocor memutus rantai. Versi berbayar butuh jalur bocornya secret itu sendiri, seperti cookie yang membawa secret penandatangannya, atau traversal yang bekerja tanpa token palsu.

### 11. curl, OpenSSL config dari environment variable akun sendiri

Program curl. Platform HackerOne. Judul singkat curl on Windows can be forced to execute code via OpenSSL environment variables. URL https://hackerone.com/reports/714215 Tanggal disclosed 8 Feb 2021. Status akhir Informative.

Alasan vendor diringkas dari advisory curl yang terbaca: celah engine OpenSSL Windows CVE-2019-5443 sudah diperbaiki di build resmi, versi sesudahnya tidak terpengaruh, dan jalur environment variable mensyaratkan penyerang sudah bisa mengatur environment akun korban. Itu posisi yang sudah dekat eksekusi di mesin sendiri.

Mirip pola konfigurasi lokal memuat library.

Pelajaran batas: known CVE yang sudah diperbaiki dan prasyarat akses environment sendiri menurunkan klaim jadi informasional. Buktikan versi yang didukung masih terpengaruh dan penyerang tidak perlu foothold lokal lebih dulu.

## Tema duplikat

### 12. U.S. Dept Of Defense, RCE website DoD sudah dilaporkan lebih dulu

Program U.S. Dept Of Defense. Platform HackerOne. Judul singkat Remote Code Execution in a DoD website. URL https://hackerone.com/reports/213069 Tanggal disclosed 31 May 2017. Status akhir Duplicate.

Alasan triager diringkas dari status resmi yang terbaca di tabel disclosed: report ditutup Duplicate. Ringkasan program mengakui demonstrasi perintah jinak di web server, tetapi temuan yang sama sudah masuk lebih dulu.

Mirip semua pola RCE server, terutama kelas ramai seperti RCE komponen lama.

Pelajaran batas: bukti eksekusi yang bersih tetap nol bila mekanismenya sudah dilaporkan. Di program ramai, novelty mekanisme dan permukaan baru menentukan, bukan sekadar shell yang berhasil.

## Tidak dihitung

Concrete CMS report 982130 awalnya Informative karena perlu admin mengatur proxy dan izin upgrade, tetapi kemudian fix masuk dan status akhir Resolved. Tidak dihitung negatif final.

SideFX report 2264982 awalnya Informative untuk klaim RCE hipotetis lewat log poisoning, lalu dibuka lagi, status akhir Resolved dengan token reward. Tidak dihitung negatif final.

Node.js report 3817602 status Informative terbaca dari tabel, tetapi alasan triager resmi tidak terbaca dari report asli yang dibuka. Tidak dihitung.

Beberapa kandidat curl, Node.js, dan Rails lain statusnya terbaca dari tabel disclosed, tetapi alasan resmi penutupnya tidak terbaca dari sumber yang dibuka. Tidak dihitung supaya angka negatif tidak diisi kasus lemah.
