# OAuth dan SAML, pola report berbayar

Kartu kuat syaratnya minimal 5 report dengan URL dan nominal jelas, dari minimal 3 program. Di bawah syarat itu pola ditandai cadangan lemah dan tidak boleh jadi dasar keputusan hunt atau argumen rebuttal. Fondasi kelas ini 33 report unik terbukti berbayar dan 12 pembanding negatif, rinciannya di riset-oauth-saml-berbayar-2026-12-15.md dan riset-oauth-saml-negatif-2026-12-15.md. Syarat bukti pembuka semua kartu: code, token, consent, atau sesi harus terbukti berpindah ke penyerang atau terbuka untuk user lain. Misconfiguration saja gugur, lihat file negatif.

## Kartu 1. Tujuan callback tidak exact, code atau token dikirim ke penerima salah

Bukti: 6 report, 3 program yaitu Google, GitHub, Meta. Rentang 4.000 sampai 32.500 dolar AS.
Report yang dibaca: Google Apigee duplicate redirect_uri 5.000 https://bugbounty.wiki/r/google-the-callback-apigee-checked-and-then-ignored, GitHub Homakov redirect traversal 4.000 https://bugbounty.wiki/r/github-how-i-hacked-github-again, Meta app_id canvas 7.500 https://bugbounty.wiki/r/meta-facebook-facebook-oauth-bypass, Meta Crowdtangle callback redirect 28.800 https://ysamm.com/uncategorized/2021/04/30/facebook-account-takeover-due-to-unsafe-redirects-after-the-oauth-flow.html, Meta FXAuth 32.500 dan bypassnya 32.500 https://ysamm.com/uncategorized/2026/01/16/leaking-fxauth-token.html

Root cause: nilai yang divalidasi bukan nilai yang dipakai, atau validasi hanya prefix, host, dan path longgar. Bentuknya parameter duplikat dengan parser berbeda, traversal dot segment, parameter tambahan yang mengubah penerima code, callback yang redirect lagi ke tujuan dari cookie, dan redirect account linking yang membawa token.

Posisi penyerang: pemilik aplikasi OAuth atau halaman web, korban cukup membuka link authorize atau menyetujui flow yang terlihat sah.

Batas keamanan yang ditembus: authorization code atau access token korban diterbitkan ke client atau origin penyerang.

Bentuk bukti yang dibayar: kontrol negatif ditolak dan serangan diterima dalam satu rangkaian, code atau token benar benar sampai ke tujuan penyerang, lalu token dipakai atau code ditukar. Apigee kuat karena urutan parameter terbalik ditolak. Meta app_id baru dibayar sesudah ada penukar code menjadi token, versi code saja pernah Not Applicable.

Batas versi rendah atau informasional: redirect ke situs penyerang tanpa code atau token, error redirect yang hanya membawa parameter error, dan open redirect polos di origin yang sama. Itu wilayah kebijakan negatif Shopify, Mattermost, dan T-Mobile.

Checklist varian:
- Parameter redirect_uri duplikat, urutan dibalik, encoding ganda, dan parameter mirip seperti redirect_url, fallback_redirect_uri, return_to, next.
- Traversal dot segment, encoded slash, backslash, dan path tambahan sesudah callback terdaftar.
- Parameter tambahan app_id, client_id kedua, organization_id, dan tenant yang mengubah penerima code.
- Callback yang redirect lagi berdasarkan cookie, header Referer, atau parameter redir.
- Error path yang tetap redirect ke redirect_uri tidak terdaftar.
- post_logout_redirect_uri dan deep link mobile yang validasinya lebih longgar dari callback login.

## Kartu 2. Code dan token bocor lewat fragment, postMessage, dan Referer

Bukti: 8 report, 7 program bernama yaitu Meta, Reddit, Airbnb, Yahoo, PlayStation, Rockstar Games, Phabricator, plus satu program diredaksi. Rentang 400 sampai 55.000 dolar AS.
Report yang dibaca: Meta Facebook OAuth Framework 55.000 https://bugbounty.wiki/r/meta-facebook-facebook-oauth-framework-vulnerability, Meta Pixel code steal 32.500 https://ysamm.com/uncategorized/2026/01/16/leaking-fbevents-ato.html, Reddit Sign in with Apple 10.000 https://hackerone.com/reports/1567186, Airbnb fragment token 5.000 https://bugbounty.wiki/r/airbnb-authentication-bypass-on-airbnb-via-oauth-tokens-theft, Yahoo Flickr fragment code 4.000 https://bugbounty.wiki/r/yahoo-verizon-media-yahoo-bug-bounty-exploiting-oauth-misconfiguration-to-takeover-flickr, PlayStation postMessage targetOrigin 1.200 https://bugbounty.wiki/r/playstation-access-token-stealing, program diredaksi Referer token 1.200 https://bugbounty.wiki/r/writeups-full-account-takeover-via-referer-header-oauth-token-steal-open-redire, Rockstar Referer code 750 https://hackerone.com/reports/342709, Phabricator OAuth stealing 400 https://hackerone.com/reports/3930

Root cause: rahasia flow ditaruh di tempat yang dibaca pihak lain. Fragment terbawa redirect, response_type atau response_mode diubah penyerang, halaman callback postMessage ke origin dari parameter atau wildcard, token di query URL bocor sebagai Referer, dan halaman sandbox membocorkan URL penuh.

Posisi penyerang: pemilik halaman web yang dikunjungi korban login, kadang tanpa klik tambahan.

Batas keamanan yang ditembus: code, id_token, atau access token korban sampai ke origin penyerang dan bisa ditukar atau dipakai.

Bentuk bukti yang dibayar: token atau code korban tertangkap di infrastruktur penyerang lalu dipakai login atau memanggil API sebagai korban. Bukti fragment di browser korban saja tidak cukup, harus ada penerima dan pemakaian.

Batas versi rendah atau informasional: token di URL tanpa penerima eksternal, referer ke domain tepercaya yang sama, dan code yang sudah terpakai atau kedaluwarsa sebelum bisa ditukar. Rockstar 750 adalah contoh batas bawah karena dampaknya potensial dan rantainya dua issue.

Checklist varian:
- response_type ditambah token atau id_token, response_mode diubah ke fragment atau form_post.
- Halaman callback, response, dan sandbox yang membaca location.hash, window.name, atau document.referrer.
- postMessage dengan targetOrigin dari query, wildcard, atau origin check regex longgar.
- Script pihak ketiga tepercaya di origin callback yang meneruskan pesan lintas window.
- Token di query yang diikuti redirect eksternal atau resource pihak ketiga.
- Analytics dan error reporting pada halaman tujuan code yang mencatat URL penuh.

## Kartu 3. Consent dan scope tidak sama dengan token yang diterbitkan

Bukti: 7 report, 6 program yaitu GitHub, GitLab, X, Meta, Dropbox, Coinbase. Rentang 100 sampai 25.000 dolar AS, bukti kuatnya 1.728 sampai 25.000.
Report yang dibaca: GitHub HEAD consent bypass 25.000 https://bugbounty.wiki/r/github-bypassing-github-s-oauth-flow, Meta Instagram unrestricted permissions 18.000 https://ysamm.com/uncategorized/2021/05/05/account-takeover-of-instagram-accounts-due-to-unrestricted-permissions-of-third-party-ig-applications-generated-tokens.html, GitLab trusted application mint token 5.580 https://bugbounty.wiki/r/gitlab-mint-oauth2-access-token-for-targeted-user-1148364, Coinbase consent clickjacking 5.000 https://hackerone.com/reports/65825, X permissions screen DM 2.940 https://hackerone.com/reports/434763, Dropbox account_info.read scope tulis 1.728 https://hackerone.com/reports/1031240, Coinbase tapjacking 100 https://hackerone.com/reports/87561

Root cause: keputusan consent dan isi token dipisahkan oleh bug. Method request ditafsir beda, flag trusted bisa disetel peran rendah, layar izin menyembunyikan permission, token membawa permission lebih luas dari grant, scope baca diterima endpoint tulis, dan halaman consent bisa diframe atau ditapjack.

Posisi penyerang: pemilik aplikasi OAuth, group owner, atau pemilik halaman frame. Korban login dan cukup membuka halaman atau link.

Batas keamanan yang ditembus: aplikasi penyerang mendapat akses akun korban tanpa consent yang sah atau melebihi consent yang terlihat.

Bentuk bukti yang dibayar: token hasil grant dipakai membaca atau mengubah data korban, dengan perbandingan jelas antara yang ditampilkan ke user dan yang bisa dilakukan token. GitHub dan GitLab kuat karena consent hilang penuh. Dropbox kuat karena scope baca terbukti menulis.

Batas versi rendah atau informasional: aplikasi jahat yang user setujui sesudah consent screen jujur dan memperingatkan, scope luas yang known issue program, dan tapjacking tanpa demonstrasi otorisasi selesai. Coinbase 100 adalah batas bawah itu.

Checklist varian:
- Endpoint authorize yang menerima GET dan POST di URL sama, uji HEAD, PUT, dan method override.
- Flag trusted, verified, first party, dan auto approve yang bisa disetel peran di bawah admin.
- Scope di consent screen dibandingkan scope di token hasil tukar dan aksi API nyata.
- Scope baca diuji ke endpoint tulis profil, email, dan pengaturan.
- Halaman consent diuji frame, overlay, dan sentuhan terhalang.
- Reauthorize dan refresh token yang mempertahankan scope lama sesudah scope dicabut.

## Kartu 4. State tidak mengikat flow ke browser dan sesi yang memulai

Bukti: 7 report, 5 program yaitu Google, Airbnb, Linode, Reddit, X. Rentang 1.260 sampai 10.000 dolar AS.
Report yang dibaca: Reddit state Apple 10.000 https://hackerone.com/reports/1567186, Google Workstations state target_host 6.000 https://bugbounty.wiki/r/google-bypassing-authorization-in-google-cloud-workstations-google-vrp, Airbnb login CSRF 5.000 https://bugbounty.wiki/r/airbnb-authentication-bypass-on-airbnb-via-oauth-tokens-theft, Google Cloud Shell state redirect 5.000 https://bugbounty.wiki/r/google-the-oauth-token-hijacking-in-google-cloud-shell-editor, Linode state cookie wildcard 2.000 dan CSRF fixation 1.750 https://bugbounty.wiki/r/writeups-abusing-feature-to-steal-your-tokens, X login CSRF pihak ketiga 1.260 https://bugbounty.wiki/r/x-problem-with-oauth

Root cause: state tidak terikat sesi browser, berisi tujuan redirect yang bisa diubah, cookie pengikat state bisa disetel dari subdomain user, token CSRF tidak dirotasi sesudah login, atau link otorisasi bisa dipakai ulang lintas sesi.

Posisi penyerang: pengirim link, pemilik halaman web, atau pemilik subdomain customer pada parent domain yang sama.

Batas keamanan yang ditembus: flow korban selesai sebagai sesi, token, atau linking yang dipilih penyerang.

Bentuk bukti yang dibayar: rantai selesai sampai token bocor, scope wildcard diterbitkan, aplikasi penyerang terotorisasi, atau sesi korban terbuka. State yang hilang saja tidak cukup, Slack report 2688 gugur di titik itu.

Batas versi rendah atau informasional: login CSRF murni yang hanya meloginkan korban ke akun penyerang tanpa data, linking, atau token lanjutan. Banyak program menolaknya mentah, X 1.260 adalah pengecualian program lama.

Checklist varian:
- State dibuat di browser penyerang lalu diselesaikan di browser korban, dan sebaliknya.
- State berisi URL, host, tenant, atau return path yang bisa diubah tanpa tanda tangan.
- Cookie pengikat state pada parent domain, path longgar, atau bisa ditimpa subdomain.
- Token CSRF authorize yang sama sebelum dan sesudah login.
- Login CSRF dilanjut flow kedua response_type token pada sesi hasil login pertama.
- Account linking yang menerima callback tanpa state atau dengan state flow lain.

## Pola cadangan lemah

SAML assertion validation. Bukti inti kelas ini hanya 2 report, Slack audience dan expiry 3.000 dan GitHub XSW 25.000, dari 2 program. Di bawah syarat kartu kuat. Contoh kuat lain sudah inti auth bypass, yaitu Uber SAML 8.500 dan Superhuman entityId 10.500, dan GitLab RelayState 2.450 sudah inti CSRF redirect. Root cause yang terbayar adalah signature yang divalidasi bukan assertion yang dipakai, audience dan expiry tidak diperiksa, dan NameID subject lain diterima. Bukti yang dibutuhkan sesi user lain terbuka dari assertion racikan. Assertion replay, NameID comment injection, dan XXE SAML tidak punya report berbayar nominal jelas yang lolos saringan di riset ini, jadi ketiganya hanya checklist, bukan pola terbukti. Checklist: assertion untuk SP lain, assertion kedaluwarsa, destination dan InResponseTo tidak cocok, assertion kedua disisipkan, NameID dengan komentar atau whitespace, dan parser XML yang menerima DTD.

Code lifecycle dan PKCE. Bukti inti hanya Mozilla reusable code 2.000, satu program. PKCE bypass berbayar nominal jelas tidak ketemu, Grammarly PKCE nominal tidak tampil, dan kebijakan Puter serta T-Mobile menolak klaim hardening tanpa code interception. Root cause yang terbayar adalah code tidak dikonsumsi dan expiry salah kolom. Checklist: replay code, code kedaluwarsa, code ditukar client lain, redirect_uri beda saat tukar, code_challenge dihapus atau diturunkan ke plain, dan verifier tidak diperiksa. Semua itu baru bernilai bila code korban benar benar bisa dicegat dan ditukar.

Account linking, pre hijacking, dan OIDC audience issuer. Bukti inti tersebar, Meta FXAuth dua report satu program, Mapbox fail open 4.000, Meta android_key client impersonation 12.000, Google IAP client binding 5.000. Belum 5 report sekeluarga dari 3 program untuk satu root cause yang sama. Contoh unverified email dan pre hijacking yang kuat sudah inti auth bypass, nOAuth email claim total gabungan tanpa nominal per report, dan audience confusion Salt Labs tanpa nominal publik. Checklist: email belum terverifikasi dipakai kunci akun, email claim mutable dari tenant penyerang, token client lain diterima relying party, issuer dan audience tidak diperiksa pada token dari caller, linking tanpa reautentikasi, dan callback linking tanpa state.

## Batas negatif yang mengikat semua kartu

Missing state, missing PKCE, open redirect, scope luas, dynamic client registration, dan client secret public client semuanya pernah ditolak atau dinyatakan by design oleh program bernama di file negatif. Kartu di atas hanya hidup bila rantai dampaknya selesai. Consent screen yang jujur memutus klaim aplikasi jahat. Known issue dan aset mati memutus klaim redirect_uri. Token atau code harus sampai ke penyerang dan terbukti bisa dipakai, bukan hanya terlihat di URL korban.

## Ringkasan hitungan kelas

33 report inti terbukti berbayar, 12 pembanding negatif, 4 kartu kuat. Kartu kuatnya tujuan callback tidak exact, kebocoran code dan token lewat fragment postMessage Referer, consent dan scope tidak sama dengan token, dan state tidak mengikat flow. SAML, PKCE, account linking pre hijacking, OIDC audience issuer, dan XXE SAML berstatus cadangan lemah karena bukti nominal per report di kelas ini belum mencapai syarat, bukan karena mekanismenya tidak berbahaya.
