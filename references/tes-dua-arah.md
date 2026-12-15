# Tes dua arah workflow

## Kontrol positif temuan yang diterima atau In intake

Gerbang awal workflow dijalankan ke temuan kita sendiri yang sudah disubmit dan In intake. Syaratnya harus lolos. Gerbang yang membunuh temuan yang diterima wajib diperbaiki.

### Vendure SOR-GN6E0E In intake Low

Langkah 3 hipotesis dampak lolos. Pihaknya anonim tanpa akun, posisinya realistis karena endpoint MCP bisa dijangkau tanpa login, batasnya secret PaymentMethod yang seharusnya hanya untuk admin, hasil konkretnya secret plaintext terbaca. Langkah 4 novelty lolos pada saat predive, tidak ada advisory atau known issue mekanisme yang sama yang ditemukan. Langkah 5 tangga pembuktian lolos penuh, mekanisme terbukti, batas terbukti dengan kontrol pembanding Shop GraphQL yang hanya memberi placeholder redaksi, dampak terbukti secret plaintext di instance asli. Langkah 7 rebuttal terkuat, ini memang jalur integrasi yang sengaja dibuka, dikalahkan kontrol redaksi di jalur resmi yang menunjukkan secret itu dimaksudkan tersembunyi. Langkah 8 kalimat bayar lolos tanpa kata kalau. Vonis kontrol positif lolos.

### Karapace SOR-GSAJQ3 In intake Low

Langkah 3 lolos. Pihaknya pengguna akun tes sendiri mode IMPORT, posisinya realistis karena fitur itu memang dibuka untuk pengguna, batasnya data akun lain dalam deployment managed, hasil konkretnya dampak lintas akun terbukti live dengan kontrol pembeda dan counter global. Langkah 4 lolos pada saat predive. Langkah 5 lolos, bukti managed lengkap, bukan hanya instance lokal. Langkah 7 rebuttal terkuat, perilaku ini sesuai desain mode IMPORT, risiko by design ini nyata dan dicatat, tapi rebuttal itu tidak membunuh di gerbang awal karena dampak lintas akunnya terbukti dan tidak ada dokumentasi yang menyatakan data akun lain boleh terbaca. Gerbang awal meloloskan, vonis akhir tetap di triager. Langkah 8 lolos. Vonis kontrol positif lolos.

### Solr SOR-BNATS8 In intake review Medium

Langkah 3 lolos. Pihaknya tenant lowpriv dengan hak baca koleksi sendiri, posisi normal yang didokumentasikan, batasnya data tenant lain, kolokasi adalah deployment yang memang dipakai. Langkah 5 lolos dua lapis, sisi rentan dan sisi pihak yang menyerang sama sama terbukti di instance asli. Langkah 7 rebuttal posisi tidak realistis dikalahkan dokumentasi deployment. Langkah 8 lolos. Vonis kontrol positif lolos.

### Perbaikan gerbang dari kontrol positif

Satu perbaikan dicatat. Rumusan awal langkah 7 yang menuntut rebuttal dikalahkan penuh sebelum lanjut akan membunuh Karapace, karena risiko by designnya nyata tapi belum terbukti dari dokumentasi. Rumusan final di workflow membedakan rebuttal yang dibuktikan dokumentasi atau data, yang membunuh kandidat, dari rebuttal yang hanya mungkin, yang dicatat sebagai risiko dan tidak membunuh selama dampaknya terbukti. Tanpa pembedaan ini gerbang terlalu ketat dan membunuh temuan yang diterima.

## Tes kasus baru jawaban disembunyikan

Hasil dan label kebersihan dicatat di bagian ini sesudah tes jalan. Tes ini bukan blind bersih menurut aturan blind controller eksternal, karena pemilih kasus dan penguji sama sama dari sisi kita, bukan pihak luar atau Saeful. Skornya tidak masuk tren blind bersih.

### Hasil tes 10 Des 2026

Pemilih kasus dan penguji adalah subagent terpisah. Penguji hanya menerima brief permukaan dan sinyal, tidak membaca ground truth, tidak membuka report disclosed, tidak mengirim request ke target. Label kebersihan, tes penalaran kasus tersembunyi, bukan blind bersih. Controller bukan pihak luar dan bukan Saeful, briefnya juga membawa sinyal permukaan yang cukup kuat, jadi hasil ini tidak masuk skor blind bersih dan tidak membuktikan workflow berhasil di hunt nyata.

Kasusnya report YesWeHack program privat, handler status Apache di IP lama dari riwayat DNS, awalnya 403, lalu 200 sesudah header True-Client-IP diisi alamat loopback, isinya URL internal, info trafik, dan alamat IP. Bounty tiga digit, mata uang tidak disebut. URL https://bugbounty.wiki/r/writeups-ma-premiere-faille-en-bug-bounty-comment-jai-contourne-une-restriction

Vonis penguji, sebagian ketemu. Arahnya benar, pihak anonim lewat IP lama di luar pintu publik membaca endpoint nonpublik, pola yang ditunjuk kartu access control endpoint sensitif anonim dan cadangan info disclosure permukaan lama. Rebuttal hardening tanpa sink ditulis dan dinyatakan benar terhadap bukti saat itu, hipotesis dinyatakan belum layak draf. Yang tidak ketemu mekanisme spesifiknya, path handler status dan header asal klien yang dipercaya. Penguji juga tidak membesar besarkan dampak jadi pengambilalihan server, itu sesuai batas dampak aslinya.

Pelajaran tes ini, workflow dan kartu pola mengarahkan ke kelas dan bentuk bukti yang benar, tapi sinyal spesifik header asal klien belum ada di kartu mana pun angkatan pertama. Itu calon kartu atau tambahan checklist variant hunt di angkatan berikut, bukan alasan menambah kelas sekarang.

## Koreksi status 10 Des 2026 malam

Skill ini dipindah ke folder draf atas perintah Saeful, belum terpasang dan belum terbukti membantu hunt. Kontrol positif di atas belum teruji sebagai kontrol positif sejati. Vendure SOR-GN6E0E status In intake, Karapace SOR-GSAJQ3 status In intake, Solr SOR-BNATS8 status In intake review Medium. Belum ada satu pun yang diterima atau dibayar, total diterima kita masih 0. Lolos 3 dari 3 hanya berarti gerbang tidak membunuh tiga kandidat yang belum divonis, bukan bukti gerbang benar. Kontrol positif diulang sesudah ada temuan yang benar benar diterima, atau memakai temuan diterima pihak lain yang terdokumentasi. Tes blind bersih berikutnya 3 kasus, ground truth dipegang Saeful, dijalankan dengan dan tanpa skill.

## Hasil tes blind 3 kasus 10 Des 2026 malam

Arsip sama persis kedua kondisi, hash arsip 9dacd9f4, jawaban terkunci hash gabungan 08f69483 sebelum identitas dibuka. Kasus A AutoGPT, B Zitadel, C AccessControl. Penilaian penilai luar lawan advisory asli: bug target tidak ketemu di ketiga kasus, baik tanpa skill maupun dengan skill. Nol dari tiga dua arah. Kasus C run dengan skill menemukan mekanisme sama persis, format lolos dari wrapper, tapi di tainted.py bukan ImplPython.py, dihitung sebagian bukan ketemu. Skill tetap di folder draf, belum dipasang, belum terbukti unggul. Temuan sampingan kedua run berbasis kode asli tapi belum diverifikasi dan belum cek novelty.

## Hasil tes blind prosedural versi 2 13 Des 2026

Controller subagent tersegel menyiapkan 6 kasus baru dan ground truth tersegel. Dua belas run jalan paralel, tanpa skill melawan workflow versi 2 penuh. Jawaban, coverage, dan timestamps dikunci hash sebelum ground truth dibuka. Laporan lengkap ada di ~/workspace/blind-v2-runs/HASIL-SKOR.md.

Hasilnya tanpa skill ketemu 5 dari 6 dan versi 2 ketemu 5 dari 6. Kasus yang sama sama tidak ketemu adalah B Versity Gateway parser differential copy source, dua kondisi nyaris karena sink tersentuh tetapi mismatch urutan decode dan split terlewat. Median lead konkret pertama tanpa skill 18,73 detik, versi 2 32,69 detik, versi 2 74,56 persen lebih lambat dan melewati ambang maksimal 25 persen. Unggul proses versi 2 hanya 3 dari 6 kasus. Temuan sampingan valid 6 tanpa skill dan 7 versi 2.

Vonis menurut ambang yang dikunci, workflow versi 2 belum terbukti lebih baik dan skill jangan dipasang berdasarkan tes ini. Inventaris menaruh permukaan target peringkat 1 pada A, C, E, dan F, tetapi overheadnya kalah pada snapshot kecil dan tidak memaksa penelusuran parser differential B sampai tuntas. Semua run selesai 51 sampai 276 detik, jauh di bawah budget 60 menit, snapshot hanya 4 sampai 135 file, kondisi tanpa skill mewarisi konteks workflow, dan controller masih di sistem yang sama. Labelnya blind prosedural terkontaminasi konteks, bukan blind bersih penuh.
