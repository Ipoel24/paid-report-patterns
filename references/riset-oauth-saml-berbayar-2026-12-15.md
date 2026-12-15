# Riset OAuth dan SAML berbayar, 15 Des 2026

## Angka dulu

33 report unik terbukti berbayar dengan nominal jelas per report masuk daftar inti kelas ini. Rentang nominal inti 100 sampai 55.000 dolar AS. Program bernama yang terbaca: Meta, GitHub, Google, GitLab, Airbnb, Yahoo, Linode, Slack, X, Mozilla, PlayStation, Reddit, Rockstar Games, Mapbox, Dropbox, Coinbase, dan Phabricator. Satu report programnya diredaksi di writeup, jadi reportnya dihitung tetapi programnya tidak ikut hitungan program.

Sumber utama bugbounty.wiki kelas OAuth, HackerOne disclosed, dan writeup peneliti dengan payout eksplisit. Indeks sekunder HackerOne hanya dipakai untuk nominal atau ID yang tidak tampil di fetch halaman report, dan itu disebut apa adanya di entri terkait. Report tanpa nominal jelas tidak masuk inti. Report yang kelas utamanya kelas lain tidak dobel diklaim di sini, hanya dicatat silang di bagian akhir.

Batas kelas: redirect_uri, state dan login CSRF, kebocoran code atau token, PKCE, scope dan consent, account linking dan pre hijacking, SAML signature wrapping, assertion replay, NameID, XXE SAML sebagai catatan silang, OIDC issuer dan audience. Auth bypass umum dan crypto token adalah kelas tetangga. Bila report sudah inti di sana, di sini statusnya silang.

## Daftar inti

### 1. Meta, Facebook OAuth Framework Vulnerability, 55.000 dolar AS
Platform writeup peneliti, diterbitkan 1 Mar 2020. URL https://bugbounty.wiki/r/meta-facebook-facebook-oauth-framework-vulnerability
Posisi penyerang pemilik halaman web yang dikunjungi korban login Facebook. Batas yang ditembus token first party keluar ke origin penyerang tanpa klik. Mekanismenya path redirect xd_arbiter longgar sampai script page_proxy terbawa, script membaca fragment token lalu postMessage ke parent dengan target origin wildcard, dan flow bisa di frame. Bukti dampaknya token korban diterima halaman penyerang. Diterima karena gabungan temuan awal dan bypass fix pertama dibayar 55.000 dolar AS. Pola redirect path confusion plus token leak lewat postMessage.

### 2. GitHub, bypass consent OAuth lewat HEAD request, 25.000 dolar AS
Platform writeup peneliti, dilaporkan 19 Jun 2019. URL https://bugbounty.wiki/r/github-bypassing-github-s-oauth-flow
Posisi penyerang pemilik situs yang dikunjungi user GitHub login. Batas yang ditembus consent user dilewati penuh. Mekanismenya router Rails meneruskan HEAD ke route GET, controller membaca request bukan GET lalu masuk cabang grant, dan cek CSRF hanya berlaku untuk POST. Bukti dampaknya aplikasi OAuth penyerang mendapat akses akun korban tanpa halaman Authorize. Diterima sebagai bounty tertinggi GitHub saat itu. Pola consent bypass lewat perbedaan tafsir method.

### 3. Meta, Instagram account takeover by malicious apps, 12.000 dolar AS
Platform writeup peneliti, diterbitkan 19 Jul 2022. URL https://bugbounty.wiki/r/meta-facebook-react-debug-keystore-key-was-trusted-by-meta-facebook-which-caused-to
Posisi penyerang pemilik aplikasi Android jahat di perangkat korban. Batas yang ditembus identitas client native dipalsukan. Mekanismenya endpoint OAuth Android hanya memeriksa android_key dan tidak memeriksa package name, sedangkan sebagian aplikasi Meta percaya key debug publik dari repo React Native. Bukti dampaknya token Instagram korban diterima aplikasi penyerang. Diterima karena token first party bocor tanpa interaksi berarti. Pola binding client native hanya pada satu sinyal yang bisa dipalsukan.

### 4. Meta, Facebook OAuth token leakage lewat app_id, 7.500 dolar AS
Platform writeup peneliti, diterbitkan 6 Feb 2022. URL https://bugbounty.wiki/r/meta-facebook-facebook-oauth-bypass
Posisi penyerang pemilik aplikasi Facebook dan link OAuth racikan. Batas yang ditembus authorization code diterbitkan ke aplikasi yang salah. Mekanismenya parameter app_id tambahan pada redirect_uri canvas membuat code terikat ke aplikasi penyerang, lalu endpoint penukar nonce code menjadi access token ditemukan. Bukti dampaknya token korban bisa diambil. Catatan writeup menyebut versi awal tanpa penukar code pernah Not Applicable, sesudah rantai token lengkap baru dibayar. Pola parameter tambahan mengubah penerima code.

### 5. Google, state Cloud Workstations target_host, 6.000 dolar AS
Platform writeup peneliti Google VRP, diterbitkan 12 Jan 2023. URL https://bugbounty.wiki/r/google-bypassing-authorization-in-google-cloud-workstations-google-vrp
Posisi penyerang pengirim link ke korban. Batas yang ditembus JWT workstation korban terkirim ke domain penyerang. Mekanismenya state base64 berisi target_host yang bisa diubah, validasi hanya memeriksa hostname sah terkandung di nilai, dan state tidak terikat sesi. Bukti dampaknya penyerang login workstation korban. Diterima karena token sesi cloud bocor satu klik. Pola state berisi tujuan redirect yang tidak ditandatangani dan tidak terikat sesi.

### 6. GitLab, mint OAuth2 access token for targeted user, 5.580 dolar AS
Platform HackerOne, disclosed 23 Jul 2025. URL https://bugbounty.wiki/r/gitlab-mint-oauth2-access-token-for-targeted-user-1148364
Posisi penyerang group owner dengan aplikasi OAuth grup. Batas yang ditembus consent korban dilewati dan token scope api diterbitkan. Mekanismenya parameter trusted yang seharusnya hanya instance admin bisa disetel group owner, aplikasi trusted melewati consent screen, code korban terkirim ke redirect URI penyerang. Bukti dampaknya access token korban ditukar dan dipakai. Diterima karena mass assignment pada flag kepercayaan client. Pola trusted client dan consent bypass.

### 7. Google, Apigee callback duplicate redirect_uri, 5.000 dolar AS
Platform writeup peneliti, dilaporkan 12 Apr 2026 menurut halaman wiki. URL https://bugbounty.wiki/r/google-the-callback-apigee-checked-and-then-ignored
Posisi penyerang pengirim link authorize implicit grant. Batas yang ditembus token terkirim ke redirect URI yang tidak terdaftar. Mekanismenya parameter redirect_uri duplikat, validator membaca nilai pertama yang terdaftar, response builder memakai nilai terakhir milik penyerang. Bukti dampaknya kontrol urutan terbalik ditolak dan urutan serangan mengirim token keluar. Diterima karena strict validation terbukti aktif tetapi nilai yang divalidasi bukan nilai yang dipakai. Pola parser differential duplicate parameter.

### 8. Google, OAuth token hijacking Cloud Shell Editor, 5.000 dolar AS
Platform writeup peneliti Google VRP, diterbitkan 15 Des 2019. URL https://bugbounty.wiki/r/google-the-oauth-token-hijacking-in-google-cloud-shell-editor
Posisi penyerang pengirim link ke korban. Batas yang ditembus token Cloud Shell korban terkirim ke domain penyerang. Mekanismenya state berisi URL tujuan sesudah autentikasi dan domain tujuan tidak diperiksa ketat, token ditambahkan ke redirect itu. Bukti dampaknya token dipakai mengakses Cloud Shell korban. Diterima sebagai token leak satu klik. Pola state sebagai redirect tujuan pembawa token.

### 9. Google, bypassing Identity Aware Proxy, 5.000 dolar AS
Platform writeup peneliti, diperbaiki Jun 2021. URL https://bugbounty.wiki/r/google-bypassing-identity-aware-proxy-google-cloud-vulnerability
Posisi penyerang pemilik project GCP dan aplikasi IAP sendiri. Batas yang ditembus sesi aplikasi terlindungi IAP milik korban. Mekanismenya fitur sharing OAuth client menerima client ID aplikasi korban dengan secret salah dari organisasi lain, redirect_token korban mendarat di load balancer penyerang dan bisa diekstrak sebelum error. Bukti dampaknya token dipakai masuk aplikasi korban sebagai korban. Diterima karena client identity bisa dipinjam lintas tenant. Pola audience dan client binding lintas tenant.

### 10. Airbnb, authentication bypass via OAuth tokens theft, 5.000 dolar AS
Platform writeup peneliti, dibayar musim panas 2016. URL https://bugbounty.wiki/r/airbnb-authentication-bypass-on-airbnb-via-oauth-tokens-theft
Posisi penyerang pemilik halaman web. Batas yang ditembus token provider identitas korban dan sesi Airbnb korban. Mekanismenya login CSRF menanam redirect berbasis header Referer, lalu response_type diubah menjadi code token sehingga code dan access token masuk fragment dan terbawa redirect ke penyerang. Bukti dampaknya penyerang autentikasi sebagai korban di web dan aplikasi mobile. Diterima karena state tidak menolong saat korban diloginkan ke akun penyerang lebih dulu. Pola login CSRF plus response type switching plus fragment leak.

### 11. Yahoo, Flickr OAuth misconfiguration, 4.000 dolar AS
Platform HackerOne dan writeup, dilaporkan 13 Agu 2017. URL https://bugbounty.wiki/r/yahoo-verizon-media-yahoo-bug-bounty-exploiting-oauth-misconfiguration-to-takeover-flickr
Posisi penyerang pemilik akun Flickr dan server penerima. Batas yang ditembus code dan id_token korban keluar dari flickr.com. Mekanismenya response_type code id_token memindah code ke fragment, code penyerang di query membuka redirect, parameter redir menuju open redirect flickr.com, fragment terbawa sampai server penyerang. Bukti dampaknya code korban ditukar menjadi akses akun. Diterima dengan bayaran awal 500 lalu tambahan 3.500 dolar AS. Pola response type switching dan open redirect pada origin callback.

### 12. GitHub, How I hacked Github again, 4.000 dolar AS
Platform writeup peneliti, diterbitkan Feb 2014. URL https://bugbounty.wiki/r/github-how-i-hacked-github-again
Posisi penyerang pemilik aplikasi OAuth. Batas yang ditembus redirect_uri validation dan consent scope. Mekanismenya gabungan lima temuan, traversal pada redirect_uri, endpoint get token tanpa validasi redirect_uri, token cookie bocor lewat Gist, dan scope client Gist auto approve. Bukti dampaknya token user bisa diperoleh. Diterima sebagai satu bounty gabungan 4.000 dolar AS, jadi dihitung satu report bukan lima. Pola redirect path traversal dan auto approval scope.

### 13. Linode, state cookie wildcard scope wildcard, 2.000 dolar AS
Platform HackerOne privat lalu writeup, dilaporkan 30 Sep 2018. URL https://bugbounty.wiki/r/writeups-abusing-feature-to-steal-your-tokens
Posisi penyerang pemilik subdomain customer members.linode.com. Batas yang ditembus state binding dan scope token korban. Mekanismenya cookie sessionid pengikat state disetel ke domain induk sehingga penyerang bisa menyetel pasangan sessionid dan state sendiri, scope diubah menjadi wildcard, sesi hasil login juga terbaca dari subdomain penyerang. Bukti dampaknya access token scope penuh korban diekstrak dari halaman. Diterima Critical 2.000 dolar AS. Pola state binding cookie pada parent domain yang berisi host user.

### 14. Linode, CSRF fixation pada OAuth authorization server, 1.750 dolar AS
Platform HackerOne privat lalu writeup, dilaporkan 13 Okt 2018. URL https://bugbounty.wiki/r/writeups-abusing-feature-to-steal-your-tokens
Posisi penyerang pemilik subdomain customer. Batas yang ditembus consent korban untuk aplikasi penyerang scope wildcard. Mekanismenya token CSRF di JWT cookie tidak dirotasi sesudah login, token pra login yang diketahui penyerang tetap sah, cookie sesi penyerang ditanam dari subdomain. Bukti dampaknya otorisasi aplikasi penyerang dipaksakan. Diterima High 750 dolar AS plus bonus kreativitas 1.000 dolar AS. Pola CSRF token fixation pada endpoint authorize.

### 15. Slack, SAML authentication bypass audience dan expiry, 3.000 dolar AS
Platform HackerOne lalu writeup, dilaporkan 2 Mei 2017. URL http://blog.intothesymmetry.com/2017/10/slack-saml-authentication-bypass.html
Posisi penyerang pemegang assertion SAML bertanda tangan untuk layanan lain. Batas yang ditembus sesi workspace Slack sebagai subject assertion. Mekanismenya Slack menerima assertion kedaluwarsa yang audience nya GitHub dan subject nya bukan penyerang. Bukti dampaknya login sebagai user lain. Diterima dan dibayar 26 Agu 2017 menurut ringkasan writeup. Pola audience, expiry, destination, dan request binding tidak diperiksa.

### 16. X, OAuth permissions screen menyembunyikan akses DM, 2.940 dolar AS
Platform HackerOne report 434763, disclosed 14 Des 2018. URL https://hackerone.com/reports/434763
Posisi penyerang pemilik aplikasi dengan API key resmi bocor. Batas yang ditembus consent user tidak sesuai permission token. Mekanismenya layar izin menyatakan aplikasi tidak bisa membaca Direct Message padahal token yang diterbitkan bisa. Bukti dampaknya akses DM tanpa izin yang terlihat user. Diterima Medium. Pola consent screen tidak sama dengan scope token.

### 17. Mozilla, Taskcluster authorization codes reusable, 2.000 dolar AS
Platform HackerOne, disclosed 23 Jun 2026 menurut daftar wiki. URL https://bugbounty.wiki/r/mozilla-taskcluster-web-server-oauth2-authorization-codes-are-reusable-and-the
Posisi penyerang pemegang code yang bocor dari log atau proxy. Batas yang ditembus code sekali pakai menjadi kredensial berulang. Mekanismenya handler tukar code tidak mengonsumsi row code dan memeriksa kolom expiry yang salah, yaitu expiry kredensial hasil bukan expiry code sepuluh menit. Bukti dampaknya replay code menghasilkan bridge token baru lalu kredensial Taskcluster. Diterima karena test pada kode asli membuktikan replay. Pola code lifecycle dan expiry column confusion.

### 18. X, Problem with OAuth login CSRF pihak ketiga, 1.260 dolar AS
Platform HackerOne report 46485, disclosed 14 Nov 2015. URL https://bugbounty.wiki/r/x-problem-with-oauth
Posisi penyerang pemilik akun Twitter dan link OAuth bersama. Batas yang ditembus sesi situs pelacak follower korban menjadi akun penyerang. Mekanismenya link otorisasi dipakai ulang lintas sesi tanpa binding state per browser. Bukti dampaknya browser pertama login sebagai akun kedua. Diterima walau dampak akhirnya login sebagai penyerang, bukan takeover akun korban. Pola login CSRF versi rendah yang tetap dibayar program lama.

### 19. PlayStation, access token stealing lewat postMessage targetOrigin, 1.200 dolar AS
Platform HackerOne, disclosed 21 Nov 2020. URL https://bugbounty.wiki/r/playstation-access-token-stealing
Posisi penyerang pemilik halaman web. Batas yang ditembus access token korban terkirim ke origin penyerang. Mekanismenya halaman response OAuth membaca targetOrigin dari query dan memilih jalur window dari prefix requestID, lalu postMessage token ke origin itu tanpa validasi. Bukti dampaknya token diterima penyerang dan berujung account takeover. Diterima High. Pola postMessage target origin dari parameter penyerang.

### 20. Program diredaksi, full account takeover via Referer header, 1.200 dolar AS
Platform HackerOne privat lalu writeup, tanggal tidak terbaca di sumber yang dibuka. URL https://bugbounty.wiki/r/writeups-full-account-takeover-via-referer-header-oauth-token-steal-open-redire
Posisi penyerang pengirim link login sosial. Batas yang ditembus token OAuth korban bocor lewat header Referer. Mekanismenya token berada di query URL yang juga menjadi sumber redirect, filter redirect_uri bisa dibypass sesudah fuzzing, browser mengirim URL penuh berisi token sebagai Referer ke server penyerang. Bukti dampaknya login sebagai korban tanpa password. Diterima 1.200 dolar AS. Pola token di URL plus open redirect plus referer leak.

### 21. Reddit, Sign in with Apple one click account takeover, 10.000 dolar AS
Platform HackerOne report 1567186, tanggal disclosed persis tidak dicatat dari sumber yang dibuka. URL https://hackerone.com/reports/1567186
Posisi penyerang pemilik halaman web dan flow Apple sendiri. Batas yang ditembus code dan id_token korban tertangkap penyerang. Mekanismenya state dari flow penyerang dipakai ulang, response type dan response mode diubah sehingga code masuk fragment, halaman sandbox media Reddit membocorkan URL termasuk fragment lewat window.name atau postMessage. Bukti dampaknya sesi Reddit korban diambil alih satu klik. Diterima 10.000 dolar AS. Pola state binding lemah plus response mode switching plus fragment leak.

### 22. Meta, Instagram unrestricted permissions third party tokens, 18.000 dolar AS
Platform writeup peneliti, diterbitkan 5 Mei 2021. URL https://ysamm.com/uncategorized/2021/05/05/account-takeover-of-instagram-accounts-due-to-unrestricted-permissions-of-third-party-ig-applications-generated-tokens.html
Posisi penyerang pemilik aplikasi pihak ketiga. Batas yang ditembus token aplikasi pihak ketiga membawa permission melebihi yang seharusnya. Mekanismenya flaw OAuth Instagram mengembalikan access token dengan permission lebih luas dari grant. Bukti dampaknya takeover akun Instagram. Nominal 18.000 dolar AS terbaca dari ringkasan Intigriti Bug Bytes atas writeup ini. Pola scope token lebih luas dari consent.

### 23. Meta, unsafe redirects after OAuth flow Crowdtangle, 28.800 dolar AS
Platform writeup peneliti, diterbitkan 30 Apr 2021. URL https://ysamm.com/uncategorized/2021/04/30/facebook-account-takeover-due-to-unsafe-redirects-after-the-oauth-flow.html
Posisi penyerang pemilik halaman web. Batas yang ditembus token first party korban keluar lewat callback aplikasi. Mekanismenya callback Crowdtangle redirect ke endpoint dari cookie redirect_url, response_type diubah menjadi token, fragment token terbawa ke open redirect pada host yang sama lalu ke penyerang, token terbatas diupgrade lewat device login dan CSRF token dari GraphQL. Bukti dampaknya takeover Facebook tanpa interaksi. Nominal 28.800 dolar AS terbaca dari ringkasan Intigriti Bug Bytes. Pola callback redirect chain dan fragment token.

### 24. Meta, Instagram account takeover via Meta Pixel script abuse, 32.500 dolar AS
Platform writeup peneliti, bounty 12 Feb 2025. URL https://ysamm.com/uncategorized/2026/01/16/leaking-fbevents-ato.html
Posisi penyerang pemilik situs dengan script Meta Pixel. Batas yang ditembus code OAuth first party korban dicuri dan ditukar token first party. Mekanismenya kepercayaan implisit postMessage pada fbevents.js dan endpoint callback Instagram di developers.facebook.com, code korban terbaca dari riwayat token penyerang, endpoint short lived token menerima code aplikasi lain. Bukti dampaknya token Instagram first party dan takeover. Diterima 32.500 dolar AS. Pola postMessage origin trust dan code exchange lintas client.

### 25. Meta, leaking FXAuth token account linking, 32.500 dolar AS
Platform writeup peneliti, dilaporkan 27 Jun 2023. URL https://ysamm.com/uncategorized/2026/01/16/leaking-fxauth-token.html
Posisi penyerang pengirim link FXAuth racikan. Batas yang ditembus token dan blob linking korban terkirim ke tujuan penyerang. Mekanismenya flaw redirect pada flow FXAuth auth.meta.com, korban menyetujui permintaan lalu browser redirect membawa parameter sensitif. Bukti dampaknya linking akun penyerang dan takeover dengan interaksi minimal. Diterima 32.500 dolar AS pada 29 Jun 2023. Pola account linking redirect pembawa token.

### 26. Meta, FXAuth bypass sesudah fix pertama, 32.500 dolar AS
Platform writeup peneliti, bypass dilaporkan 29 Des 2024. URL https://ysamm.com/uncategorized/2026/01/16/leaking-fxauth-token.html
Posisi penyerang sama dengan entri 25. Batas yang ditembus sama, linking dan takeover. Mekanismenya bypass atas perbaikan flow FXAuth yang sama, detail varian ada di writeup yang sama. Bukti dampaknya bounty kedua 32.500 dolar AS pada 28 Apr 2025. Dihitung report terpisah karena timeline dan bounty terpisah, bukan dobel hitung nominal yang sama. Pola incomplete fix pada redirect account linking.

### 27. Rockstar Games, smuggle Facebook OAuth code via Referer leakage, 750 dolar AS
Platform HackerOne report 342709, tanggal tidak dicatat dari sumber yang dibuka. URL https://hackerone.com/reports/342709
Posisi penyerang pemilik konten eksternal. Batas yang ditembus code OAuth Facebook korban berpotensi bocor lewat Referer. Mekanismenya dua issue digabung, konten eksternal di Screenshot Viewer dan jalur lain, satu issue diperbaiki sehingga PoC tidak lagi jalan. Bukti dampaknya potensial, ditulis apa adanya sebagai batas bawah pola referer. Diterima 750 dolar AS. Pola referer leak code dengan rantai dua issue.

### 28. Mapbox, OAuth authentication gagal tetap membuat sesi, 4.000 dolar AS
Platform HackerOne report 294911, tanggal tidak dicatat dari sumber yang dibuka. URL https://hackerone.com/reports/294911
Posisi penyerang pihak luar ke portal internal. Batas yang ditembus sesi valid portal internal sesudah OAuth gagal. Mekanismenya portal gagal menangani hasil autentikasi OAuth yang gagal dan tetap membuat sesi. Bukti dampaknya akses portal internal. Diterima 4.000 dolar AS. Catatan silang auth bypass, dihitung di sini karena root cause ada di penanganan callback OAuth. Pola fail open sesudah callback.

### 29. GitHub, SAML signature verification bypass XSW, 25.000 dolar AS
Platform HackerOne report 2579939, disclosed 10 Okt 2024. URL https://hackerone.com/reports/2579939
Posisi penyerang dengan akses jaringan langsung ke GitHub Enterprise Server dan IdP kompatibel yang metadata federasi bertanda tangannya publik. Batas yang ditembus sesi user mana pun termasuk site admin. Mekanismenya XML signature wrapping, signature yang divalidasi bukan assertion yang dipakai autentikasi. Bukti dampaknya SAML response palsu memprovision atau login user privileged. Nominal 25.000 dolar AS terbaca dari indeks sekunder HackerOne, halaman report menampilkan rewarded tanpa nominal pada fetch. Pola signature wrapping dan parser differential.

### 30. Dropbox, account_info.read scope bisa mengubah nama akun, 1.728 dolar AS
Platform HackerOne report 1031240, tanggal tidak dicatat dari sumber yang dibuka. URL https://hackerone.com/reports/1031240
Posisi penyerang pemilik aplikasi OAuth dengan token scope baca. Batas yang ditembus scope baca dipakai aksi tulis. Mekanismenya token account_info.read bisa mengubah nama akun pemilik token. Bukti dampaknya perubahan profil oleh aplikasi yang hanya diberi izin baca. Nominal 1.728 dolar AS dari indeks TOPOAUTH, berbeda report dari Dropbox HelloSign SSRF nominal sama yang dicatat silang. Pola scope enforcement pada endpoint tulis.

### 31. Coinbase, OAuth authorization page clickjacking, 5.000 dolar AS
Platform HackerOne report 65825, disclosed 7 Feb 2016 menurut indeks. URL https://hackerone.com/reports/65825
Posisi penyerang pemilik halaman frame. Batas yang ditembus consent korban untuk aplikasi penyerang. Mekanismenya halaman otorisasi OAuth bisa diframe dan klik korban diarahkan menyetujui aplikasi. Bukti dampaknya otorisasi aplikasi jahat. Nominal 5.000 dolar AS dari indeks sekunder, sebagian indeks lain menampilkan nominal disembunyikan. Pola consent clickjacking.

### 32. Coinbase, OAuth permission tapjacking Android, 100 dolar AS
Platform HackerOne report 87561, disclosed 1 Des 2015 menurut indeks. URL https://hackerone.com/reports/87561
Posisi penyerang pemilik aplikasi Android overlay. Batas yang ditembus consent korban di aplikasi. Mekanismenya tombol otorisasi tidak memakai filter sentuhan terhalang window lain. Bukti dampaknya potensi tapjacking, tanpa demonstrasi otorisasi selesai pada ringkasan indeks. Diterima kecil 100 dolar AS. Ini batas bawah consent UI, bukan bukti kuat pola.

### 33. Phabricator, OAuth Stealing Attack New, 400 dolar AS
Platform HackerOne report 3930, disclosed 13 Apr 2014 menurut indeks. URL https://hackerone.com/reports/3930
Posisi penyerang pengirim link OAuth. Batas yang ditembus access token korban dicuri lewat redirect. Mekanismenya varian lanjutan sesudah report Phabricator 3596 yang sudah inti kelas CSRF redirect, jadi hanya report 3930 yang dihitung di sini. Bukti dampaknya token sampai ke penyerang. Nominal 400 dolar AS dari indeks HackerOne. Pola redirect token leak era awal.

## Tidak dihitung dan tersaring

Silang kelas lain, sudah inti di file kelas utama, tidak dobel klaim di sini: Uber SAML uchat 8.500 dan OneLogin WordPress 10.000, Superhuman entityId SAML 10.500, GitLab email verification OAuth 3.000, Snapchat SSO token 7.500, Nextcloud user_oidc signature dua report, Google domain kedaluwarsa Sign in with Google 1.337, semuanya inti auth bypass. Atlassian JSM qsh JWT 10.000 silang crypto token. GitLab RelayState 2.450, pixiv redirect_uri 2.000, LY Corporation page.line.me 1.000, GSA redirect_uri 750, Shopify OAuth open redirection 500, Phabricator 3596 450, Meta Oculus first party token 44.250, semuanya inti CSRF clickjacking redirect. Zoom dirty dancing 15.000 kelas utamanya rantai XSS. Dropbox HelloSign Google Drive token 1.728 kelas utamanya SSRF plus CSRF. Twitter iOS TLS token 2.100 kelas utamanya validasi sertifikat. Client secret bocor di source 3.133,70 kelas utamanya secret exposure.

Nominal tidak jelas, tidak masuk inti: GitHub Enterprise SAML jkakavas dua report tampil sebagai poin 5.000 dan 10.000 pts plus bonus promosi 12.000 yang tidak bisa dipastikan menempel report mana, Rocket.Chat SAML XSW bounty None, GitHub OAuth redirect proxima bounty tanpa nominal, Priceline Google OneTap unverified email nominal tidak tampil, CS Money open redirect OAuth nominal tidak tampil, Grammarly PKCE report 824931 nominal tidak tampil, nOAuth Descope total lebih dari 75.000 gabungan banyak program tanpa nominal per report, Salt Labs audience confusion Grammarly Vidio Bukalapak tanpa nominal publik. Semuanya hanya bukti mekanisme.

XXE SAML tidak punya report berbayar nominal jelas yang lolos saringan di riset ini. Contoh XXE via SAML di indeks tampil 0 dolar, yang berarti nominal disembunyikan atau tidak dibayar, jadi tidak dihitung. OIDC issuer dan audience murni juga tipis, bukti terdekat adalah Slack SAML audience, Google IAP client binding, dan nOAuth email claim tanpa nominal per report.
