# Peta kegagalan lama ke langkah workflow

Peta ini retrospektif. Workflow disusun dari kegagalan di bawah, jadi kecocokan peta ini bukan bukti workflow berhasil. Bukti hanya datang dari kasus baru yang jawabannya disembunyikan dan dari kontrol positif. Sumber log, learning/2026-11-27-rejection-failure-analysis.md, indeks learning, dan catatan status laporan di memori.

## Superset BUG-3 Not Applicable

Mekanisme key preview lama masih bisa dipakai, tapi permission dataset normal tetap berlaku, kelas hardening dikecualikan kebijakan, dan tes di master bukan rilis didukung. Langkah yang bisa mencegah, langkah 4 membaca kebijakan program dan by design di jam pertama, langkah 5 menuntut dampak terbukti bukan mekanisme, dan anak tangga dampak menuntut versi yang didukung.

## APISIX BUG-3 Not Applicable

Kredensial kedua caller yang sama bocor ke upstream caller itu sendiri, tidak ada pihak ketiga, dan perilakunya didokumentasikan dengan rekomendasi single carrier. Langkah yang bisa mencegah, langkah 3 hipotesis dampak yang menanyakan batas siapa yang ditembus, dan langkah 4 cek dokumentasi by design.

## Frankencoin K-1 Ineligible

Mekanisme untung terbukti di fork, tapi prasyaratnya pengurasan equity 99,97 persen plus 90 hari tanpa redeem, dibantah data live. Langkah yang bisa mencegah, langkah 3 cek prasyarat lawan data production sebelum PoC, dan langkah 8 kalimat bayar tanpa kata kalau.

## Chainlink L2 Not Applicable

Skenario menuntut kontrol atau kompromi external adapter yang sudah menerima kredensial terkonfigurasi, meneruskan header saat redirect adalah perilaku bawaan client HTTP. Langkah yang bisa mencegah, langkah 3 posisi pihak harus realistis dicapai tanpa kompromi komponen lain, dan langkah 7 rebuttal posisi tidak realistis ditulis sebelum draf.

## Caddy Informative

Bypass atau pelemahan pertahanan tanpa sink dampak yang terbukti dinilai informasional. Langkah yang bisa mencegah, langkah 5 tangga pembuktian yang berhenti di mekanisme adalah sinyal berhenti.

## Elastic duplikat laporan belum diungkap

Endpoint dan root cause sama dengan laporan yang belum publik. Langkah yang mengurangi risiko, langkah 1 permukaan ramai diburu diturunkan prioritasnya dan langkah 4 cek novelty jam pertama. Risiko ini tidak bisa nol karena laporannya tidak publik, dan peta ini tidak mengklaim bisa mencegahnya penuh.

## Backstage duplikat cakupan laporan lama

Laporan lama sudah mencakup kredensial cloud backend secara umum, bukan hanya serviceAccount. Langkah yang bisa mencegah, langkah 4 membaca cakupan isi laporan lama, bukan judulnya.

## Twenty duplikat ketahuan terlambat

Kerja belasan jam berakhir duplikat advisory yang sudah ada. Langkah yang bisa mencegah, langkah 4 gerbang novelty di jam pertama sebelum pembuktian dalam. Gerbang ini memang lahir dari kegagalan ini, jadi kecocokannya retrospektif.

## Vendure Informative dan Solr Not Applicable 15 Des 2026

Dua laporan mati payout 0 di hari yang sama. Pelajaran gabungannya bukti mekanisme dan PoC lokal saja tidak cukup bila triager tidak bisa mengulang temuan dari setup bersih di latest stable resmi. Provenance binary atau commit yang tidak jelas, setup yang menyisakan tebakan, dan dampak yang berhenti di bukti synthetic membuat laporan dibaca sebagai belum terbukti menembus batas, walau mekanismenya benar di mesin kita. Langkah yang bisa mencegah, gerbang draf dan lampiran di SKILL.md. Reproduksi latest stable resmi, provenance binary atau commit jelas, setup lengkap bisa diulang triager, ekstraksi atau dampak utuh bukan synthetic saja, dan draf lama diaudit ulang lawan gerbang ini sebelum submit.

## Pembanding negatif access control 15 Des 2026

Lima belas kasus ditolak, duplikat, informative, atau rejected diringkas di references/riset-access-control-negatif-2026-12-15.md. Pelajaran yang masuk workflow adalah buktikan objeknya privat menurut model produk, bukan cuma tersembunyi dari UI. Buktikan hasil akhir data atau aksi terlarang, bukan cuma beda perilaku jalur. Buktikan kunci atau token dipakai di luar fungsi publiknya. Baca peta izin resmi program sebelum mengklaim role sempit, karena role yang dipercaya administrator memutus eskalasi. Cek kontrol manual sesudah aksi dan prasyarat rekayasa sosial sebelum draf.
