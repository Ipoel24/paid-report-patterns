# Kartu pola deserialization XXE SSTI

Syarat kartu kuat di file ini minimal 5 report terbukti berbayar dengan URL dan nominal jelas dari minimal 3 program. Di bawah syarat itu pola ditandai cadangan lemah dan tidak boleh jadi dasar keputusan hunt atau rebuttal. Fondasi kelas ini 39 report inti dari riset 15 Des 2026, deserialization 24, XXE 9, SSTI 6, plus 14 pembanding negatif dan rendah. Rincian per report ada di riset-deserialization-xxe-ssti-berbayar-2026-12-15.md dan riset-deserialization-xxe-ssti-negatif-2026-12-15.md.

Syarat bukti pembuka untuk semua kartu. Tunjukkan data penyerang benar benar mencapai loader, parser, atau template engine di server atau alat korban, lalu dampak melintasi batas kepercayaan berupa perintah, berkas, data layanan internal, atau field tersembunyi. Mekanisme saja, callback saja tanpa konteks program, dan reproduksi harness sendiri adalah versi lemah. Prasyarat konfigurasi nondefault, peran admin, secret bocor, dan versi lama wajib ditulis di depan.

## Kartu kuat 1. YAML dan tag yang menamai kelas

Bukti 6 report, 4 program, rentang 250 sampai 4.860 dolar AS. Report yang dibaca Internet Bug Bounty RDoc 4.860 https://hackerone.com/reports/2438265, RubyGems 1.500 https://hackerone.com/reports/274990, Kubernetes 1.000 https://hackerone.com/reports/1167773, Kubernetes Dynamics 1.000 https://hackerone.com/reports/1807214, Kubernetes insecure YAML load 250 https://hackerone.com/reports/1051192, New Relic 768 https://hackerone.com/reports/1109620.

Root cause loader YAML tanpa batas kelas, misalnya unsafe load, restore Psych tanpa permitted classes, atau SnakeYAML yang menerima tag kelas Java. Posisi penyerang pemasok berkas konfigurasi, metadata gem, dokumen import, atau berkas opsi yang diproses alat korban. Batas keamanan berkas yang seharusnya data berubah menjadi konstruksi objek di proses korban. Bentuk bukti yang dibayar dokumen penyerang diproses dan objek berbahaya terbentuk atau perintah jalan, bukan sekadar grep nama fungsi loader. Batas versi rendah reproduksi lokal bergantung versi dibayar 250 dolar AS, dan loader di library tanpa aplikasi korban yang mengeksposnya bisa Informative seperti Ruby XMLRPC 1189419.

Checklist varian. Cari pemuat konfigurasi dari upload, import, repo, dan metadata paket. Cek apakah loader membatasi kelas atau hanya mengganti nama fungsi. Cek rantai loader kedua seperti YAML ke Marshal. Cek agent dan client yang membaca berkas dari direktori proyek. Tulis siapa yang memasok berkas dan siapa yang menjalankannya.

## Kartu kuat 2. PHP unserialize dan object injection

Bukti 7 report, 3 program, rentang 25 sampai 2.500 dolar AS. Report yang dibaca Vanilla Forums 600 https://hackerone.com/reports/410237, Vanilla Forums 600 https://hackerone.com/reports/410882, Vanilla Forums 600 https://hackerone.com/reports/407552, Vanilla Forums 300 https://hackerone.com/reports/410212, Ian Dunn plugin 50 https://hackerone.com/reports/185909, Ian Dunn plugin 25 https://hackerone.com/reports/185907, Magento lewat eBay 2.500 https://rstforums.com/forum/topic/97352-csrf-to-code-execution-and-post-auth-rce-via-object-injecti/.

Root cause string penyerang mencapai unserialize atau phar metadata tanpa allowed classes yang ketat. Posisi penyerang pengguna aplikasi, dan pada Magento admin terautentikasi yang wajib disebut sebagai prasyarat. Batas keamanan data klien membangun objek PHP dan memicu magic method gadget. Bentuk bukti yang dibayar object injection terjangkau input nyata, harga naik saat gadget chain sampai code execution. Batas versi rendah sink tanpa gadget terbukti hanya 25 sampai 50 dolar AS, dan admin yang sudah bisa upload kode rawan ditolak karena tidak ada batas baru yang ditembus.

Checklist varian. Petakan cookie, parameter, cache, dan berkas phar yang mencapai unserialize. Inventaris magic method di dependensi yang benar benar terpasang. Bedakan allowed classes kosong, daftar sempit, dan tanpa batas. Uji dampak gadget paling ringan yang membuktikan batas, misalnya tulis berkas canary milik sendiri. Tulis peran penyerang persisnya.

## Kartu kuat 3. Java gadget dan layanan terekspos

Bukti 5 report, 5 program, rentang 100 sampai 15.000 dolar AS. Report yang dibaca PayPal 15.000 https://www.theregister.com/security/2016/01/27/paypal-patches-deadly-server-remote-code-execution-flaw/414761, Aiven 5.000 https://hackerone.com/reports/1529790, Internet Bug Bounty Tomcat 4.323 https://hackerone.com/reports/3031518, Hyperledger 200 https://hackerone.com/reports/801370, Basecamp JMX 100 https://hackerone.com/reports/1456063.

Root cause objek Java tidak tepercaya mencapai readObject, JNDI LDAP, session file, atau layanan JMX terekspos, lalu gadget di classpath menjalankan dampak. Posisi penyerang pengirim form, pengguna layanan terkelola, pengirim PUT parsial dengan prasyarat konfigurasi Tomcat, atau penjangkau jaringan manajemen. Batas keamanan server membangun graf objek pilihan penyerang. Bentuk bukti yang dibayar perintah atau akses data terbukti, atau kombinasi konfigurasi nyata yang membuat session file penyerang dibaca server. Batas versi rendah SDK dan JMX terekspos tanpa rantai dampak penuh hanya 100 sampai 200 dolar AS.

Checklist varian. Cari hidden field base64 berisi objek serial, endpoint RMI dan JMX, konfigurasi connector yang bisa menunjuk LDAP, dan session store berkas. Fingerprint library classpath sebelum mengklaim gadget. Pisahkan bukti deserialization terjadi dari bukti gadget jalan. Tulis prasyarat konfigurasi di kalimat pertama. Jangan klaim RCE dari callback DNS saja.

## Kartu kuat 4. XXE file read dan SSRF dari parser XML

Bukti 7 report, 6 program, rentang 500 sampai 33.500 dolar AS. Report yang dibaca Facebook 33.500 https://www.securityweek.com/facebook-pays-33500-security-researcher-uncovering-bug/amp/, Google 500 dari sumber yang sama, Uber Code42 9.000 https://threatpost.com/uber-com-backup-bug-nets-researcher-9k/123370/, Rockstar Games 1.500 https://hackerone.com/reports/347139, VK 500 https://hackerone.com/reports/296622, Uber Movement 500 https://hackerone.com/reports/154096, Open Xchange 2.000 https://hackerone.com/reports/334488.

Root cause parser XML menyelesaikan DTD dan entitas eksternal dari dokumen penyerang, termasuk XML tersembunyi di SAML, OpenID discovery, SVG, dan dokumen Office. Posisi penyerang remote tanpa akun pada endpoint identitas, pengguna upload, atau pengirim berkas import. Batas keamanan parser membaca berkas server atau membuat request internal atas nama server. Bentuk bukti yang dibayar isi berkas atau direktori keluar, fetch internal terbukti, atau blind out of band dengan eksfiltrasi. Batas versi rendah callback saja pernah dibayar 500 dolar AS di Uber Movement tetapi juga bisa Informative seperti Coinbase 104620, dan harga awal ALR hanya 1.000 dolar AS sebelum layanan internal terbukti lalu naik 10.000 dolar AS di program yang namanya tidak terbaca.

Checklist varian. Inventaris permukaan XML termasuk SAMLResponse, RSS dan Atom, SOAP, SVG, DOCX, PPTX, dan metadata gambar. Bedakan in band, blind callback, dan blind eksfiltrasi. Naikkan bukti dari callback ke berkas canary atau layanan internal milik sendiri. Cek parser pihak ketiga di perimeter program. Tulis apakah data benar benar keluar atau hanya request keluar.

## Kartu kuat 5. SSTI input menjadi template source

Bukti 6 report, 5 program, rentang 1.500 sampai 75.000 dolar AS. Report yang dibaca Google Formbox 75.000 https://www.securityweek.com/researcher-earns-75000-for-google-com-vulnerability/, Uber Jinja2 10.000 https://hackerone.com/reports/125980, Shopify Handlebars 10.000 https://hackerone.com/reports/423541, Mail.ru 2.000 https://hackerone.com/reports/536130, Shopify Liquid 1.500 https://hackerone.com/reports/98259, Wordfence WPML Twig 1.639 https://securityaffairs.com/167673/hacking/wpml-wordpress-plugin-rce-1m-websites.html.

Root cause input penyerang digabung ke template source, shortcode dirender engine tanpa sanitasi, atau template yang boleh diedit peran rendah bocor melewati sandbox ke objek host. Engine yang terbukti berbayar di daftar ini Django, Jinja2, Handlebars, Liquid, dan Twig. Freemarker, Velocity, dan ERB belum punya report nominal jelas di riset ini, jadi tidak ada kartu per engine untuk ketiganya. Posisi penyerang pendaftar, merchant, contributor, atau penulis template toko. Batas keamanan ekspresi penyerang dievaluasi server atau field tersembunyi objek host terbaca. Bentuk bukti yang dibayar evaluasi server terbukti lalu naik ke data, berkas, atau perintah. Uber membayar 10.000 dolar AS untuk evaluasi Jinja2 tanpa RCE terbukti, jadi marker aritmetika tidak otomatis informasional, tetapi rantai Twig yang berhenti di SSRF dan IP leak hanya 150 dolar AS. Batas versi rendah template yang memang hak admin tepercaya ditolak sebagai perilaku disengaja menurut kebijakan Infomaniak, dan template library pengembang seperti lodash ditutup Informative 904672.

Checklist varian. Cari field profil, nama, dan subjek yang masuk email atau notifikasi. Cari template email, tema, dan shortcode yang bisa diedit peran rendah. Bedakan evaluasi client side dari server side dengan bukti render server. Enumerasi objek yang diekspos sandbox sebelum mengklaim RCE. Tulis peran penyerang dan apakah peran itu memang berhak menulis template.

## Pola cadangan lemah

Sesi dan secret penandatangan bocor, 4 report dari Google pickle 90.000, GitLab 33.510, Rails 1.500, dan Algolia 500 dolar AS. Nominalnya besar tetapi jumlah report di bawah syarat kartu kuat dan polanya bergantung secret bocor atau rantai import. Pakai sebagai pengingat varian, bukan dasar rebuttal. .NET serializer settings baru 1 report kuat 8x8 3.000 dolar AS. Python pickle murni baru Google yang nominal jelas. Billion laughs 2 report, Google Sites 500 sebagai pengecualian kebijakan DoS dan Razer 375 dolar AS, ditambah Pippo Informative di harness library. XXE dokumen Office baru Open Xchange yang nominal jelas di dalam kartu XXE. Sandbox escape murni tersebar di Handlebars dan Liquid, belum cukup report untuk kartu sendiri. Freemarker, Velocity, dan ERB nol report nominal jelas di riset ini.

## Batas negatif yang mengikat semua kartu

Gadget tanpa sink mandiri ditutup informative di Kiwi.com Flask Ninja. Loader tanpa batas kelas di library bisa Informative seperti Ruby XMLRPC dan Django. Entity expansion di harness sendiri Informative seperti Pippo, dan DoS murni umumnya tidak dibayar. XXE dan SSTI valid tetap nol bila program tidak membayar, seperti Zivver dan Glovo. Template admin tepercaya adalah perilaku disengaja. Klaim RCE di judul tidak menggantikan jalur input, posisi penyerang, dan dampak yang terbukti.

## Ringkasan hitungan kelas

39 report inti, deserialization 24, XXE 9, SSTI 6. Kartu kuat 5, yaitu YAML tag kelas, PHP unserialize, Java gadget, XXE file read dan SSRF, dan SSTI template source. Pola cadangan lemah sesi secret bocor, .NET, Python pickle murni, billion laughs, XXE dokumen sendiri, sandbox escape murni, dan engine Freemarker Velocity ERB.
