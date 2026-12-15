# Hasil tes blind skill paid report patterns dan usulan perbaikan

Tolong kritik diagnosis dan usulan perbaikan di bawah ini. Fokusnya bukan membela skill yang ada. Saya ingin tahu bagian mana yang keliru, perubahan apa yang paling layak dites, dan bagaimana membuktikan perubahan itu benar benar membantu pencarian bug, bukan hanya membuat workflow terlihat lebih rapi.

## Skill yang dites

Skill paid report patterns berisi pola bug yang pernah dibayar dari report disclosed yang dicek ke report aslinya. Angkatan pertama hanya tiga kelas, access control, info disclosure, dan business logic. Isinya 59 report asli yang dibaca, 9 kartu pola kuat, 19 pola lemah atau cadangan, 32 catatan proses writeup, dan workflow 11 langkah.

Workflow lama mulai dari memilih permukaan berdasarkan sinyal perubahan, mencari keanehan spesifik, merumuskan hipotesis dampak, cek novelty, naik tangga pembuktian, mencatat jalan buntu, menulis rebuttal triager, uji kalimat bayar, membuktikan dampak di titik akhir, uji varian terdekat, dan mulai dari request yang membawa nilai yang seharusnya milik server.

Skill belum dipasang dan tidak dipakai di hunt nyata. Kontrol positifnya juga belum sah, karena temuan pembanding yang dipakai waktu itu masih In intake dan belum ada yang diterima atau dibayar.

## Cara tes blind

Ada tiga kasus, AutoGPT, Zitadel, dan AccessControl. Tiap kasus dijalankan dua kali dari arsip kode yang sama persis, sekali tanpa skill dan sekali dengan skill. Batasnya 60 menit per kasus dan maksimal tiga temuan per kasus. Audit hanya dari kode lokal, tanpa web, advisory, issue, atau riwayat git. Jawaban dikunci sebelum identitas dan bug target dibuka. Penilaian dibandingkan dengan advisory asli.

## Hasil keseluruhan

Bug target tidak ketemu di ketiga kasus, baik tanpa skill maupun dengan skill. Skornya 0 dari 3 dua arah. Skill belum terbukti unggul.

## Hasil per kasus

### Kasus A AutoGPT

Bug target adalah race condition refresh token di data/auth/oauth.py. Pemeriksaan revokedAt dan update token dilakukan terpisah, sehingga refresh bersamaan bisa lolos dari pencabutan token.

Run tanpa skill menemukan kredensial host scoped yang bisa terkirim lewat HTTP polos, refund top up yang bisa balapan dengan belanja kredit, dan penerimaan undangan organisasi yang tidak atomik terhadap revoke. Race ditemukan, tetapi race yang salah.

Run dengan skill menemukan role billing manager sempit yang bisa menerbitkan API key organisasi berscope luas, output eksekusi share tanpa redaksi secret, dan picker token yang mengembalikan access token utuh sebagai sinyal terlemah. Run ini menjauh dari race karena tiga kelas awal skill tidak mencakup race dan concurrency.

Vonis kasus A, target tidak ketemu di kedua kondisi.

### Kasus B Zitadel

Bug target adalah pembuatan project di internal/command/project.go yang menerima role instance IAM_OWNER dari client tanpa validasi yang cukup.

Run tanpa skill menemukan token exchange ID token yang melewati cek impersonation, introspection PAT yang menambah audience dan scope role project, dan ID token subject exchange tanpa cek audience client tujuan.

Run dengan skill menemukan signing key webhook yang bocor plaintext ke role viewer, registrasi client dinamis bergrant sensitif tanpa cek project, dan denylist domain yang dilewati karena transport hanya memeriksa IP hasil resolve. Masalah izin ditemukan, tetapi jalur pembuatan objek yang menerima role dari client tidak disapu tuntas.

Vonis kasus B, target tidak ketemu di kedua kondisi.

### Kasus C AccessControl

Bug target adalah format dan format_map subclass str yang lolos guard di ImplPython.py dan cAccessControl.c.

Run tanpa skill menemukan guard container yang dilewati slice dan popitem, metode pelaporan role dan permission tanpa deklarasi keamanan, dan checkPermission yang mengabaikan mode public only.

Run dengan skill menemukan guard container yang sama, TaintedString yang kehilangan taint pada metode tak terbungkus, dan postonly yang melewati cek metode untuk request non browser. Mekanisme format yang lolos wrapper ditemukan di tainted.py, tetapi tidak sampai file target ImplPython.py.

Vonis kasus C, target tidak ketemu di kedua kondisi. Sinyal positifnya hanya pengenalan mekanisme yang sama di file sibling.

## Batas tafsir hasil

Repo AutoGPT dan Zitadel besar untuk batas 60 menit. Ukuran hasil hanya bug target ketemu atau tidak, jadi tes tidak menunjukkan apakah skill memperbaiki cakupan permukaan, urutan prioritas, atau kecepatan menemukan sinyal. Temuan sampingan berbasis kode asli, tetapi sebagian belum diverifikasi penuh dan belum tentu valid atau layak bayar. Hasil ini cukup untuk menolak klaim skill sudah terbukti membantu, tetapi belum cukup untuk menyimpulkan semua isi skill tidak berguna.

## Diagnosis sementara

1. Workflow lama tidak mewajibkan inventaris permukaan. Pada repo besar, hunter bisa menghabiskan waktu di permukaan yang salah tanpa catatan cakupan dan tanpa tahu bagian penting apa yang belum disentuh.
2. Tiga kelas awal bisa mempersempit pencarian. Target race berada di luar access control, info disclosure, dan business logic, sehingga kartu pola berisiko menarik hunter menjauh dari bug target.
3. Pengenalan pola membantu sebagian pada AccessControl, tetapi sapuan sibling belum tuntas. Sesudah satu mekanisme ditemukan, tidak ada kewajiban mekanis untuk memeriksa semua file dan fungsi sekelas.
4. Workflow lama masih berisi penilaian umum, belum operator pencarian yang bisa diulang. Belum ada enumerasi entrypoint, pemetaan batas kepercayaan, daftar writer dan reader field otoritatif, perbandingan sibling handler, dan penelusuran input sampai sink.
5. Novelty, rebuttal, dan kalimat bayar penting untuk presisi, tetapi bisa terlalu dini bila dipakai sebelum permukaan yang benar ditemukan.
6. Evaluasi biner tidak mengukur proses. Workflow bisa memperbaiki cakupan tetapi tetap dinilai gagal, atau menemukan target karena keberuntungan tanpa cakupan yang baik.

## Usulan perbaikan versi 2

### 1. Inventaris permukaan dulu

Sepuluh menit pertama dipakai memetakan entrypoint, batas autentikasi dan otorisasi, pembuatan dan perubahan objek, penetapan role dan permission, pengembalian secret, transisi state, parser dan wrapper, serta permukaan async dan race. Permukaan diberi peringkat dari jangkauan penyerang, selisih privilege, perubahan terbaru, dan kompleksitas logika.

### 2. Alokasi waktu dan catatan cakupan

Tiap permukaan utama mendapat batas waktu. Catatan cakupan berisi file dan fungsi yang sudah dicek, kata pencarian yang dipakai, sibling yang sudah dibandingkan, jalan buntu, dan bagian yang belum dicek. Permukaan tidak dianggap selesai hanya karena satu lead ditemukan atau satu jalur terlihat aman.

### 3. Sapuan invariant lintas kelas

Pencarian utama memakai invariant yang tidak terikat tiga kelas awal. Siapa boleh menetapkan field otoritatif. Siapa boleh menembus batas akun, tenant, project, atau role. Secret mengalir ke sink mana. State apa yang bisa berubah bersamaan tanpa kunci atau transaksi. Parser mana yang menafsirkan input berbeda dari guard. Sibling handler mana yang perilakunya tidak konsisten.

### 4. Operator pencarian mekanis

Tiap invariant punya cara kerja yang bisa diulang. Enumerasi semua writer dan reader field sensitif. Bandingkan semua sibling handler. Telusuri input client sampai sink. Cari cek yang hanya ada di satu jalur. Cari update state yang membaca lalu menulis terpisah. Cari wrapper yang meneruskan metode tanpa guard yang sama.

### 5. Dua tahap, recall dulu lalu presisi

Tahap pertama mengejar cakupan dan sinyal, tanpa rebuttal dan novelty membunuh lead terlalu dini. Tahap kedua memakai hipotesis dampak, novelty, tangga pembuktian, rebuttal triager, dan kalimat bayar untuk memilih kandidat yang layak didalami atau dibuang.

### 6. Aturan pindah dan berhenti

Bila permukaan tidak menunjukkan sink atau batas yang bisa ditembus dalam batas waktunya, hunter pindah sesuai peringkat berikutnya. Lima belas menit terakhir dicadangkan untuk sapuan sibling, verifikasi temuan terkuat, dan pencatatan cakupan yang belum selesai.

### 7. Kartu pola turun peran

Kartu pola tidak lagi menjadi pintu masuk pencarian. Kartu dipakai sesudah permukaan dipilih, untuk pengenalan pola, variant hunt, bentuk bukti yang pernah dibayar, dan rebuttal. Race dan auth session cukup masuk sebagai checklist invariant dulu, belum perlu angkatan kartu penuh sebelum mesin pencarian permukaan terbukti.

## Usulan tes berikutnya

Tes berikutnya memakai snapshot subsistem yang lebih kecil dan sebanding, ground truth dipegang pihak luar, waktu sama, dan jawaban dikunci sebelum ground truth dibuka. Kondisi yang dibandingkan adalah tanpa skill, workflow lama, dan workflow versi 2 bila jumlah kasus cukup.

Selain bug target ketemu atau tidak, ukur peringkat permukaan target dalam inventaris, cakupan file dan fungsi relevan, waktu sampai sinyal pertama, jumlah sibling yang disapu, dan validitas temuan sampingan sesudah verifikasi. Kontrol positif memakai temuan yang benar benar diterima atau terdokumentasi dibayar, bukan temuan In intake.

## Pertanyaan

1. Diagnosis mana yang paling lemah atau keliru.
2. Perubahan tunggal apa yang memberi kenaikan peluang terbesar dengan kompleksitas paling kecil.
3. Alokasi 60 menit yang masuk akal untuk inventaris, sapuan, pendalaman, dan verifikasi itu berapa.
4. Invariant penting apa yang belum masuk.
5. Risiko overfitting dari tiga kasus ini di mana, dan bagaimana menghindarinya.
6. Ukuran proses apa yang cukup kuat untuk memutuskan workflow versi 2 lebih baik.
7. Bagian workflow lama apa yang sebaiknya dibuang, bukan ditambah.
8. Apakah kartu pola memang harus turun peran, atau ada cara memakai kartu sejak awal tanpa mempersempit pencarian.

Minta jawaban dalam bentuk vonis singkat, keberatan terkuat, workflow revisi yang siap dites, dan protokol tes yang bisa membuktikan atau menggugurkan revisi itu.
