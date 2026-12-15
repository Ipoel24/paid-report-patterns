# Draf workflow proses hunt

Status draf ini hipotesis. Langkah berlabel dari riwayat kita disusun dari pengalaman dan kegagalan kita sendiri, jadi kegagalan itu bukan bukti langkahnya berhasil. Langkah berlabel dari write-up diambil dari catatan proses report orang dan URLnya dicantumkan. Pembuktian workflow ini hanya lewat kasus baru yang jawabannya disembunyikan dan kontrol positif temuan yang diterima. Hasil tesnya ada di tes-dua-arah.md.

## Langkah 1 pilih permukaan dari sinyal perubahan

Sumber, dari riwayat kita.

Utamakan fitur baru, integrasi baru, scope yang baru diperluas, dan permukaan yang sedikit laporan disclosednya. Program lama yang ramai diburu diturunkan prioritasnya karena risiko duplikatnya tinggi.

## Langkah 2 baca permukaan cari keanehan yang spesifik

Sumber, dari riwayat kita.

Keanehan yang dicari bentuknya beda perilaku antar role, beda redaksi antar jalur API, data yang tampil di satu tempat tapi disembunyikan di tempat lain, sibling method yang satu dicek privilege dan yang lain tidak, dan state yang berubah tanpa validasi ulang di server. Sinyal harus spesifik dan bisa ditunjuk, bukan sekadar kelas bugnya mungkin ada di sini.

## Langkah 3 rumuskan hipotesis dampak sebelum menggali dalam

Sumber, dari riwayat kita.

Tulis satu kalimat. Pihaknya siapa, mulai dari posisi apa yang realistis dicapai tanpa kompromi komponen lain, batas keamanan apa yang ditembus, hasil konkretnya apa. Posisi yang hanya bisa dicapai kalau komponen lain sudah dikompromikan membuat kandidat berhenti di langkah ini. Prasyarat yang bertentangan dengan data production juga berhenti di sini, dicek lawan data live sebelum PoC dibangun.

## Langkah 4 cek novelty known issue dan by design di jam pertama

Sumber, dari riwayat kita.

Tiga pertanyaan dijawab dengan artefak query, tanggal, sumber, jumlah hasil. Mekanisme sama sudah ada di advisory, CVE, disclosed report, atau issue tracker. Sudah dilaporkan atau diakui maintainer. Didokumentasikan sebagai perilaku yang dimaksud, termasuk kebijakan program yang mengecualikan kelasnya. Satu jawaban gagal berarti kandidat dibuang. Cakupan laporan lama dibaca isinya, bukan judulnya saja, karena judul beda bisa berarti root cause sama.

## Langkah 5 naik tangga pembuktian dari mekanisme ke dampak

Sumber, dari riwayat kita.

Anak tangga pertama mekanisme, perilaku anehnya terbukti. Anak tangga kedua batas, pihak yang tidak berhak benar benar menjangkau data atau aksi yang bukan haknya, dengan kontrol pembanding yang menunjukkan jalur resmi menolak atau meredaksi. Anak tangga ketiga dampak, hasil konkretnya ditunjukkan di instance asli atau build asli dengan config yang umum dipakai, versi yang didukung. Berhenti di anak tangga pertama berarti belum layak draf, seberapa rapi pun PoC mekanismenya.

## Langkah 6 catat jalan buntu beserta alasannya

Sumber, dari riwayat kita.

Jalur yang dicoba dan gagal dicatat dengan alasan gagalnya. Catatan ini mencegah pengulangan dan memberi sinyal berhenti yang jujur. Jalan buntu yang alasannya batas memang dijaga di semua jalur adalah vonis berhenti, bukan undangan memaksa.

## Langkah 7 tulis rebuttal triager terkuat dan kalahkan dengan bukti

Sumber, dari riwayat kita.

Rebuttal ditulis dari kebijakan program, dokumentasi perilaku, dan known issue. Bentuk yang sering muncul, ini by design, ini hardening, pihak yang sama di kedua sisi, butuh posisi yang tidak realistis, dampaknya belum terbukti. Tiap rebuttal harus dikalahkan bukti langsung yang sudah ada di tangan. Rebuttal yang hanya bisa dijawab dengan asumsi membuat kandidat dibuang.

## Langkah 8 uji kalimat bayar tanpa kata kalau

Sumber, dari riwayat kita.

Kalimatnya menyebut triager membayar karena pihak X bisa melakukan Y terhadap Z. Kalau kalimat itu hanya bisa ditulis dengan tambahan kondisi yang belum terbukti atau dibantah data live, kandidat belum layak draf.

## Langkah 9 buktikan dampaknya di titik akhir, bukan di tampilan

Sumber, dari write-up https://hackerone.com/reports/1403176 dan https://hackerone.com/reports/1446090

Dua report business logic menunjukkan rebuttal yang sama, perubahan diduga hanya berdampak ke tampilan. Keduanya selesai sesudah dampak ditunjukkan di titik akhir, nominal gateway pembayaran ikut berubah dan checkout benar benar berjalan. Pelajarannya, bukti anak tangga dampak harus menyentuh titik akhir yang dinilai program, bukan layar perantara.

## Langkah 10 sesudah perbaikan pertama, uji varian terdekatnya

Sumber, dari write-up https://hackerone.com/reports/157996

Perbaikan pertama menutup penukaran kupon yang sama, lalu varian dua kode berbeda yang ditebus asinkron masih lolos dan dibayar lagi. Pelajarannya, perbaikan yang menutup satu bentuk pola wajib diuji bentuk tetangganya sebelum lane ditutup.

## Langkah 11 mulai dari request yang membawa nilai yang seharusnya milik server

Sumber, dari write-up https://bugbounty.wiki/r/writeups-how-i-made-5-000-overnight-using-cybersecurity-skills-by-dreadpacket

Sinyal yang diceritakan writeup itu, body request membawa harga poin padahal harga adalah sifat hadiah yang seharusnya diambil server dari katalog. Pelajarannya, field di request yang nilainya seharusnya ditentukan server adalah sinyal curiga yang spesifik dan murah dicek.

Catatan kejujuran sumber. Dari 32 catatan proses angkatan pertama, jalan buntu terisi 17 dan tidak diceritakan 15. Langkah dari write-up di atas hanya diambil dari catatan yang kolomnya benar benar terisi. Langkah 1 sampai 8 tetap berlabel dari riwayat kita dan statusnya hipotesis.
