# Usulan perbaikan skill paid report patterns versi 2

Status usulan ini belum disetujui dan skill tetap di folder draf, belum dipasang.

## Konteks hasil tes blind

Tes blind memakai tiga kasus, AutoGPT, Zitadel, dan AccessControl. Tiap kasus dijalankan tanpa skill dan dengan skill dari arsip yang sama persis, batas 60 menit per kasus, maksimal tiga temuan per kasus. Bug target tidak ketemu di ketiga kasus pada kedua kondisi, skor 0 dari 3 dua arah.

Target AutoGPT adalah race condition refresh token. Run tanpa skill menemukan race lain, run dengan skill bergerak ke access control dan info disclosure. Target Zitadel adalah pembuatan project yang menerima role instance IAM_OWNER dari client tanpa validasi. Run dengan skill menemukan masalah izin lain, tetapi tidak menyapu jalur pembuatan objek yang menerima role dari client. Target AccessControl adalah format dan format_map subclass str yang lolos guard. Run dengan skill menemukan mekanisme yang sama di tainted.py, tetapi tidak sampai file target ImplPython.py.

## Diagnosis

1. Workflow lama mulai dari sinyal perubahan dan keanehan spesifik, tetapi tidak mewajibkan inventaris permukaan. Pada repo besar, hunter bisa menghabiskan waktu di permukaan yang salah tanpa catatan cakupan.
2. Tiga kelas awal, access control, info disclosure, dan business logic, bisa mempersempit pencarian. Target race berada di luar tiga kelas itu, jadi kartu pola berisiko mengarahkan hunter menjauh dari bug target.
3. Pengenalan pola terbukti membantu sebagian pada AccessControl, tetapi sapuan sibling belum tuntas. Masalahnya bukan hanya isi kartu, melainkan tidak ada kewajiban menuntaskan semua file dan fungsi sekelas sesudah satu mekanisme ditemukan.
4. Langkah workflow lama masih berupa penilaian umum. Belum ada operator pencarian mekanis seperti enumerasi entrypoint, pemetaan batas kepercayaan, daftar penulis dan pembaca field otoritatif, perbandingan sibling handler, dan penelusuran sink.
5. Gerbang novelty, rebuttal, dan kalimat bayar penting untuk presisi, tetapi bila dipakai terlalu awal bisa membunuh eksplorasi sebelum permukaan yang benar ditemukan.
6. Evaluasi lama hanya mengukur bug target ketemu atau tidak. Ukuran itu tidak menunjukkan apakah workflow memperbaiki cakupan permukaan, urutan prioritas, kecepatan menemukan sinyal, atau kualitas temuan sampingan.

## Usulan workflow versi 2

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

Tes berikutnya memakai snapshot subsistem yang lebih kecil dan sebanding, ground truth dipegang pihak luar, waktu sama, dan jawaban dikunci sebelum ground truth dibuka. Kondisi yang dibandingkan adalah tanpa skill, workflow lama, dan workflow versi 2 bila jumlah kasus cukup. Selain bug target ketemu atau tidak, ukur peringkat permukaan target dalam inventaris, cakupan file dan fungsi relevan, waktu sampai sinyal pertama, jumlah sibling yang disapu, dan validitas temuan sampingan sesudah verifikasi.

## Pertanyaan untuk penilai luar

1. Diagnosis mana yang paling lemah atau keliru.
2. Perubahan tunggal apa yang memberi kenaikan peluang terbesar dengan kompleksitas paling kecil.
3. Alokasi 60 menit yang masuk akal untuk inventaris, sapuan, pendalaman, dan verifikasi itu berapa.
4. Invariant penting apa yang belum masuk.
5. Risiko overfitting dari tiga kasus ini di mana, dan bagaimana menghindarinya.
6. Ukuran proses apa yang cukup kuat untuk memutuskan workflow versi 2 lebih baik, bukan hanya terasa lebih rapi.
7. Bagian workflow lama apa yang sebaiknya dibuang, bukan ditambah.

Minta jawaban dalam bentuk vonis singkat, keberatan terkuat, workflow revisi yang siap dites, dan protokol tes yang bisa membuktikan atau menggugurkan revisi itu.
