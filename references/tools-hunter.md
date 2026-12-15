# Tools hunter dan kebutuhan pasang

Tools melayani workflow, bukan menggantikannya. Inventaris permukaan dan catatan cakupan dulu, scanner belakangan. Output scanner bukan temuan, temuan wajib PoC manual yang bisa diulang triager.

## Aturan aman pakai semua tahap

Scope tertulis dulu, baru tool jalan. Host di luar scope tidak disentuh walau muncul di hasil recon. Batas program menang atas batas tool. Patokan konservatif default 1 request per detik per host, naik ke 5 hanya API atau recon pasif yang aturan programnya jelas mengizinkan, concurrency 2 sampai 5, satu host aktif dalam satu waktu, berhenti saat 429 atau 403 beruntun. Header identifikasi sesuai aturan program dan dicatat di catatan cakupan.

Dilarang brute force, credential stuffing, password spraying, DoS, scanner agresif ke produksi, nuclei semua template, ffuf wordlist besar, sqlmap dump, dalfox massal, hashcat ke hash orang lain. Tool yang bisa agresif hanya mode sempit satu target satu parameter sesudah hipotesis manual. Akun tes sendiri saja, lintas akun hanya dua dummy sendiri, data pengguna asli tidak diambil.

## Per tahap

Recon pasif: subfinder mode pasif, httpx ProjectDiscovery threads kecil rate 5 per detik hanya host in scope, dnsx resolusi saja tanpa brute force, gau URL lama pasif, dig buat cek manual. Port scan luas dan masscan diskip kecuali scope eksplisit mengizinkan.

Permukaan: katana depth 2 concurrency rendah rate 5, jangan crawl logout dan aksi destruktif. ffuf wordlist kecil terarah dari inventaris rate 5 threads 5. Arjun satu URL sesudah katana dan baca JS. nuclei template dipilih manual sesuai teknologi, template intrusive dan dos mati, hasil verifikasi manual. interactsh client buat callback blind satu sesi per hipotesis. Browser DevTools buat network, storage, JS bundle, HAR diredaksi tokennya.

Auth: satu proxy saja, mitmproxy buat agent headless, Caido Basic atau Burp Community alternatif manual. Hanya traffic akun tes sendiri. curl plus jq buat ulang request persis, openssl buat sertifikat dan token sendiri. Hydra dan brute force login diskip.

Logic: proxy repeater ubah satu variabel per percobaan, Python script sendiri buat flow uang dan race batch 5 sampai 20 request objek sendiri, curl script urutan kontrol dulu baru serangan.

Code review lokal: rg operator pencarian writer reader sibling, git log diff blame catat commit persis, semgrep rule terarah per permukaan hasil ditriase manual, gitleaks secret diredaksi jangan dipakai login. trivy atau osv-scanner buat dependensi, CVE saja bukan temuan tanpa jalur eksploitasi. CodeQL dan SAST per bahasa hanya bila bahasa target jelas.

PoC: curl bukti utama kontrol dan serangan berdampingan Authorization diredaksi, Python dan Node buat multi langkah. Docker atau Podman instance latest stable resmi config default provenance dicatat, bersihkan stack sesudah zonk. sqlmap dan dalfox hanya konfirmasi satu parameter sesudah bukti manual dan policy program mengizinkan, tanpa dump.

Bukti: asciinema plus agg rekam terminal asli render GIF, ffmpeg jadi MP4, screenshot crop panel hasil label PoC, sha256sum kunci artefak, grep cast pastikan password dan base64 kredensial tidak bocor, path netral.

Laporan: draft lint wajib PASS, Markdown plus jq JSON bukti diredaksi, pencarian novelty dengan artefak query tanggal sumber jumlah hasil, kalkulator CVSS resmi vektor ditulis bukan angka saja.

## Status di VM dan cek di Hermes

Di VM Muse tools ada di ~/workspace/tools/bin, semgrep, gitleaks, nuclei, subfinder, ffuf, httpx, katana, agg, plus curl, jq, rg, git, python3, ffmpeg di PATH, node dan go di ~/workspace/tools. VM belum ada docker, podman, mitmproxy, asciinema, dnsx, gau, interactsh client, arjun.

Hermes di VPS belum terverifikasi dari sini. Sebelum install apa pun, cek dulu di Hermes.

```text
for t in curl jq python3 node go git rg semgrep gitleaks subfinder httpx katana nuclei ffuf mitmproxy docker podman asciinema agg ffmpeg tmux dig openssl; do command -v $t || echo "TIDAK $t"; done; ls ~/workspace/tools/bin 2>/dev/null
```

Prioritas install bila belum ada di Hermes: mitmproxy, asciinema, docker atau podman, lalu pastikan subfinder, httpx, katana, semgrep, gitleaks, rg masuk PATH. Berikutnya dnsx, gau, interactsh client, trivy, SAST per bahasa target. Tunda CodeQL, trufflehog, sqlmap, dalfox, jwt_tool, fuzzing native sampai hipotesis manual membutuhkannya.

## Kebutuhan non tools

Scope tertulis satu program, host dan repo in scope, out of scope, aturan scanner, batas rate, header wajib, kelas dilarang, safe harbour. Gerbang fee submit 0 dolar terbukti dari form login sebelum predive, KYC gratis hanya sesudah temuan layak submit. Akun tes solo dulu, dua dummy sendiri hanya bila kelasnya butuh lintas akun dan disetujui, password tes tidak masuk chat atau laporan. Catatan cakupan sel per charter, hipotesis dampak satu kalimat, rebuttal triager, kalimat bayar. Bukti latest stable, provenance, setup bisa diulang, dampak utuh. Slot submit dan go ahead eksplisit per laporan gerbang terakhir, skill ini mengumpulkan draf saja. Ruang disk dan RAM instance uji plus bersih bersih sesudah zonk.

## Health check sebelum hunt

Enam cek, catat keluaran persisnya di catatan cakupan. curl ke host in scope yang diizinkan membuktikan egress dan TLS. dig membuktikan DNS. python3 membuktikan script PoC bisa jalan. rg membuktikan pencarian kode lokal. subfinder atau httpx membuktikan recon pasif, fallbacknya dig dan curl manual. proxy mitmproxy, Caido, atau Burp membuktikan traffic akun tes bisa direkam, fallbacknya curl verbose diredaksi. Tool gagal bukan alasan berhenti total, fallback manualnya yang dipakai dan dicatat. Scanner tidak pernah jadi health check.
