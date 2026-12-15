# Paid Report Patterns

Skill ini menyimpan pola bug yang terbukti pernah dibayar, disaring dari report disclosed di bugbounty.wiki dan dicek ke report aslinya. Angkatan pertama hanya tiga kelas. Kelas lain belum dikerjakan dan tidak boleh dikarang isinya. Perdalamatan 15 Des 2026 menyelesaikan access control dulu, fondasi berbayar kelas itu masuk rentang 30 sampai 50 report dengan 15 pembanding negatif, sumbernya diperluas ke Bugcrowd selain bugbounty.wiki dan HackerOne. Info disclosure selesai dengan standar sama, tambahan 18 report berbayar dan 13 pembanding negatif, sumber diperluas ke Google VRP, Bugcrowd, Microsoft, dan YesWeHack. Business logic selesai dengan standar sama, tambahan 19 report berbayar dan 12 pembanding negatif kuat. Tiga kelas awal selesai diperdalam satu satu. Skill belum dipasang global.

## Kapan dipakai

- Pakai saat kandidat hunt muncul dan kelasnya salah satu dari tiga kelas di bawah. Baca file referensi kelas itu saja, jangan baca semuanya.

- Pakai saat menulis rebuttal triager. Kartu pola kuat menunjukkan bentuk bukti yang pernah dibayar untuk pola yang sama dan batas harga yang pernah diberikan.

- Pakai saat mencari varian. Tiap kartu ditutup checklist tempat pola yang sama biasanya bersembunyi.

- Pakai draf workflow di references/workflow.md saat merencanakan hunt dan saat memutuskan kandidat lanjut atau berhenti.

## Peta referensi

- Access control ada di references/access-control.md. Catatan prosesnya di references/proses-access-control.md. Pola lemah dan tersaring di references/cadangan-access-control.md.

- Info disclosure ada di references/info-disclosure.md. Catatan prosesnya di references/proses-info-disclosure.md. Pola lemah dan tersaring di references/cadangan-info-disclosure.md.

- Business logic ada di references/business-logic.md. Catatan prosesnya di references/proses-business-logic.md. Pola lemah dan tersaring di references/cadangan-business-logic.md.

- Draf workflow dan peta kegagalan ada di references/workflow.md dan references/peta-kegagalan.md. Hasil tes dua arah ada di references/tes-dua-arah.md.

## Aturan kartu pola

- Kartu masuk file utama hanya bila dicek ke minimal 5 report asli dari minimal 3 program berbeda, minimal 1 berbayar dengan nominal jelas, rentang nominal dicatat, dan URL kelima report dicantumkan.

- Kartu di bawah syarat itu ditandai lemah dan tinggal di file cadangan. Kartu lemah tidak boleh jadi dasar keputusan hunt atau argumen rebuttal.

- Pola yang butuh dua akun dan pola IDOR atau BOLA tinggal di file cadangan dengan alasan saringnya, selama aturan solo only dan aturan jauhi IDOR BOLA masih berlaku. Jangan hapus pola itu.

- Tiap kartu berisi root cause, posisi pihak yang menyerang, batas keamanan yang ditembus, bentuk bukti yang dibayar, batas versi yang cuma dihargai rendah atau informasional, dan checklist variant hunt.

- Ringkasan pola ditulis dengan kata sendiri. Jangan menyalin teks writeup orang. URL sumber asli selalu dicantumkan.

## Aturan catatan proses

- Untuk writeup yang menjelaskan proses, catat titik awal, sinyal yang bikin curiga, langkah pembuktian, dan jalan buntu.

- Kolom yang tidak diceritakan writeupnya ditulis tidak diceritakan. Jangan mengarang jalan buntu atau sinyal yang tidak ada di sumbernya. Banyak writeup memang tidak menceritakan jalan buntu, itu wajar dan dicatat apa adanya.

- Tiap langkah di draf workflow wajib berlabel sumber, persis dari write-up plus URL, atau dari riwayat kita. Langkah tanpa label tidak boleh masuk workflow.

- Draf workflow adalah hipotesis sampai teruji di kasus baru yang jawabannya disembunyikan. Kegagalan lama yang dipakai menyusun workflow bukan bukti workflow itu berhasil.

## Gerbang awal sebelum menggali dalam

- Rumuskan hipotesis dampak dalam satu kalimat sebelum PoC dalam. Siapa pihaknya, mulai dari posisi apa yang realistis dicapai, batas apa yang ditembus, hasil konkretnya apa.

- Cek novelty, known issue, dan by design di jam pertama dengan artefak query, tanggal, sumber, jumlah hasil. Satu gagal berarti berhenti.

- Naik tangga pembuktian dari mekanisme ke dampak terbukti. Berhenti di mekanisme berarti kandidat belum layak draf.

- Tulis rebuttal triager terkuat dari kebijakan program dan known issue. Kandidat yang rebuttalnya tidak dikalahkan bukti langsung dibuang, bukan dibungkus jadi draf.

- Gerbang ini wajib lolos kontrol positif. Temuan kita yang diterima atau In intake harus lolos gerbang yang sama. Gerbang yang membunuh temuan yang diterima itu gerbang yang salah dan wajib diperbaiki, perbaikannya dicatat di references/tes-dua-arah.md.

## Websites

- [bugbounty.wiki reports](https://bugbounty.wiki/reports) untuk daftar report disclosed terurut payout tertinggi. Saring per kelas dulu, jangan baca halaman mentah berurutan.

- [bugbounty.wiki access control](https://bugbounty.wiki/class/access-control) untuk lesson dan daftar report kelas access control.

- [bugbounty.wiki business logic](https://bugbounty.wiki/class/business-logic) untuk lesson dan daftar report kelas business logic.

- [bugbounty.wiki info disclosure lesson](https://bugbounty.wiki/lessons/information-disclosure) untuk lesson kelas info disclosure.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
