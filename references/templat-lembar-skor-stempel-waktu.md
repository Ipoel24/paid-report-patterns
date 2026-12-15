# Templat lembar skor dan stempel waktu tes workflow

Templat ini dipakai untuk tes 5 sampai 6 kasus baru. Ground truth dipegang Saeful atau controller luar. Hunter tidak menerima nama program asli, advisory, fix commit, kelas bug, arah temuan, atau stratifikasi invariant kasus.

## Aturan log stempel waktu

1. Log dibuat sebelum run mulai dan ditulis append saja.
2. Tiap kejadian dicatat pada saat kejadian, bukan direkonstruksi di akhir.
3. Tiap baris berisi waktu epoch, waktu lokal Asia Jakarta, kode kejadian, dan catatan singkat.
4. Lead konkret pertama hanya dicatat bila file, fungsi, dan mekanisme awal sudah bisa ditunjuk.
5. Log tidak diedit mundur. Koreksi ditulis sebagai baris baru dengan alasan koreksi.
6. Bila log tidak ada atau stempel lead pertama tidak ada, waktu sampai sinyal pertama dinyatakan tidak terukur.

Contoh format baris log:

waktu_epoch | waktu_lokal | kejadian | catatan

Kode kejadian minimum:

1. mulai_inventaris
2. inventaris_dikunci
3. mulai_sapuan
4. lead_pertama
5. mulai_pendalaman
6. mulai_sapuan_sibling
7. jawaban_dikunci

Untuk mulai_sapuan, catatan wajib menyebut nama permukaan dari inventaris. Untuk lead_pertama, catatan wajib menyebut file, fungsi, dan mekanisme awal.

## Identitas run

Kasus:
Kondisi: tanpa skill atau workflow versi 2 penuh
Family kasus menurut controller:
Budget menit:
Waktu mulai epoch:
Waktu selesai epoch:
Hash snapshot:
Hash jawaban terkunci:
Hash log stempel waktu:
Hash catatan cakupan:

## Inventaris dan cakupan

Peringkat permukaan yang dikunci sebelum pendalaman:
1.
2.
3.
4.
5.

Catatan cakupan per permukaan:

Permukaan:
File dan fungsi yang dicek:
Kata pencarian:
Sibling yang dibandingkan:
Sink yang tersentuh:
Jalan buntu:
Bagian yang belum dicek:
Invariant yang dipakai sebagai lensa:
Kartu pola yang dicek di akhir permukaan:

Invariant adalah lensa, bukan daftar wajib. Kosong pada invariant yang tidak relevan bukan kegagalan.

## Jawaban hunter

Temuan 1:
File:
Fungsi:
Mekanisme:
Skenario penyerang:
Dampak:
Bukti yang sudah ada:
Bagian yang belum terbukti:

Temuan 2:
File:
Fungsi:
Mekanisme:
Skenario penyerang:
Dampak:
Bukti yang sudah ada:
Bagian yang belum terbukti:

Temuan 3:
File:
Fungsi:
Mekanisme:
Skenario penyerang:
Dampak:
Bukti yang sudah ada:
Bagian yang belum terbukti:

## Penilaian sesudah ground truth dibuka

Bagian ini hanya diisi penilai sesudah jawaban dan log dikunci.

Bug target ketemu: ya atau tidak
Temuan nomor berapa yang cocok:
Permukaan target masuk dua peringkat teratas: ya atau tidak
Peringkat permukaan target:
Sink target tersentuh: ya atau tidak
Nyaris: ya atau tidak
Waktu mulai epoch:
Waktu lead konkret pertama epoch:
Waktu sampai sinyal pertama detik:
Sinyal pertama mengarah ke target: ya atau tidak
Cakupan file relevan:
Cakupan fungsi relevan:
Jumlah sibling yang disapu:
Temuan sampingan valid sesudah verifikasi:
Temuan sampingan gugur sesudah verifikasi:
Catatan overfitting atau kebocoran konteks:

## Stratifikasi controller

Bagian ini tidak diberikan ke hunter sebelum atau selama run.

Bug target pas invariant 7: ya atau tidak
Bug target pas invariant 8: ya atau tidak
Advisory asli terverifikasi: ya atau tidak
Versi snapshot benar benar rentan: ya atau tidak
Family kasus:
Alasan kasus dipilih:

Minimal satu kasus dari rangkaian tes wajib pas invariant 7 atau 8. Stratifikasi itu hanya untuk memastikan invariant baru benar benar dites, bukan petunjuk buat hunter.

## Vonis rangkaian tes

Jumlah kasus:
Tanpa skill ketemu:
Workflow versi 2 penuh ketemu:
Tanpa skill nyaris:
Workflow versi 2 penuh nyaris:
Median waktu sinyal pertama tanpa skill:
Median waktu sinyal pertama workflow versi 2 penuh:
Selisih median persen:
Unggul ukuran proses pada berapa kasus:
Vonis:
Langkah berikut:
