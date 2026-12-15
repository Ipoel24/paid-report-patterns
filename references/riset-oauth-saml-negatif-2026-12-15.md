# Riset OAuth dan SAML negatif, 15 Des 2026

## Angka dulu

12 pembanding negatif. Rinciannya 2 report individual dengan alasan vendor terbaca dan 10 kasus kebijakan program yang ditandai jelas sebagai kebijakan, bukan report individual. Tema besarnya satu: misconfiguration OAuth atau SAML saja tidak dibayar. Yang dibayar adalah code atau token yang terbukti sampai ke penyerang, consent yang terbukti dilewati, atau sesi user lain yang terbukti terbuka.

## Report individual

### 1. Slack, state parameter missing on Google OAuth
Platform HackerOne report 2688. URL https://hackerone.com/reports/2688
Status akhir resolved, tidak eligible bounty. Alasan vendor diringkas: masalah dipatch, tetapi program menyatakan bukan plausible exploit. Pola mirip state dan login CSRF. Pelajaran batas: missing state saja tanpa rantai login CSRF, account linking, atau token leak yang terbukti bisa gugur walau mekanismenya benar.

### 2. Bohemia Interactive, stealing OAuth tokens via redirect_uri
Platform HackerOne report 405100. URL https://hackerone.com/reports/405100
Status akhir resolved, tidak eligible bounty. Alasan vendor diringkas: issue ada di website berumur pendek yang sudah offline, filter sudah diubah, dan report dianggap duplikat karena masalah tereliminasi sebelum sampai developer. Pola mirip redirect_uri validation. Pelajaran batas: bypass yang asetnya sudah mati atau sudah diketahui tidak dibayar walau kelasnya kelas mahal.

## Kasus kebijakan program

### 3. Mattermost, kebijakan program
Jenis kasus kebijakan. URL https://hackerone.com/mattermost
Status kebijakan: open redirect tanpa dampak tambahan seperti mencuri auth token masuk out of scope atau Not Applicable, dan aplikasi OAuth yang belum mendukung scopes sehingga bisa melakukan apa pun yang user bisa lakukan adalah known issue. Pola mirip redirect dan scope luas. Pelajaran batas: scope luas yang sudah diketahui program dan redirect tanpa token theft gugur.

### 4. lemlist, kebijakan program
Jenis kasus kebijakan. URL https://hackerone.com/lemlist
Status kebijakan: login dan logout CSRF dikecualikan, dynamic client registration by design, dan mengotorisasi aplikasi pihak ketiga lewat consent screen yang memperingatkan aplikasi belum terverifikasi dianggap social engineering. Yang tetap in scope adalah akses tanpa informed consent, code atau token theft tanpa consent, redirect_uri leak, consent clickjacking, dan scope escalation. Pola mirip consent dan malicious app. Pelajaran batas: consent yang jelas dan diperingatkan memutus klaim aplikasi jahat.

### 5. Exodus, kebijakan program
Jenis kasus kebijakan. URL https://hackerone.com/exodus
Status kebijakan: OAuth2 redirect_uri validation bypass dan authorization code interception pada subdomain a.exodus.io masuk known findings. Pola mirip redirect_uri dan code interception. Pelajaran batas: pola yang sudah dikenal program bisa gugur sebagai known issue sebelum mekanisme dinilai.

### 6. Shopify, kebijakan program
Jenis kasus kebijakan. URL https://hackerone.com/shopify/policy_versions?type=team&change=3740142
Status kebijakan: open redirect tidak eligible kecuali dirantai vulnerability lain untuk menunjukkan dampak. Pola mirip redirect pada flow OAuth. Pelajaran batas: redirect saja bukan token theft, rantai dampaknya yang dibayar.

### 7. Flipkart, kebijakan program
Jenis kasus kebijakan. URL https://hackerone.com/flipkart
Status kebijakan: unauthenticated, logout, dan login CSRF out of scope. Pola mirip login CSRF. Pelajaran batas: login CSRF murni sering ditolak, perlu rantai ke linking, data, atau token.

### 8. Paytm, kebijakan program
Jenis kasus kebijakan. URL https://bugbounty.paytm.com/
Status kebijakan: unauthenticated OAuth dynamic client registration dan pemakaiannya untuk MCP Server by design dan out of scope, exposed client_id atau client_secret hanya dibayar bila dampak keamanan nyata ditunjukkan, login dan logout CSRF dikecualikan. Pola mirip dynamic client registration dan secret exposure. Pelajaran batas: bisa mendaftarkan client dan memegang secret saja tidak cukup.

### 9. Auth0 by Okta, ringkasan kebijakan program
Jenis kasus kebijakan. URL https://bugbounty.fyi/programs/auth0-by-okta
Status kebijakan: fokus program mencakup identity protocol, OAuth 2.0, OIDC, dan SAML, tetapi CSRF form anonim dan logout atau login CSRF out of scope. Pola mirip login CSRF pada program identity. Pelajaran batas: bahkan program identity menolak login CSRF murni.

### 10. GitHub, ineligible submissions
Jenis kasus kebijakan. URL https://bounty.github.com/ineligible.html
Status kebijakan: OAuth client ID dan secret di aplikasi desktop atau mobile publik adalah public client yang tidak bisa menyimpan secret, mengambil secret dari aplikasi saja tidak eligible, rantai yang mengubah secret menjadi akses akun orang lain eligible. Pola mirip client secret dan PKCE. Pelajaran batas: public client secret bukan temuan tanpa code interception atau account access.

### 11. Puter, known non issues
Jenis kasus kebijakan. URL https://trylle.com/heyputer/puter/blob/main/BUG-BOUNTY.md
Status kebijakan: missing PKCE, unverified id_token signature, dan hardening OIDC lain dianggap bukan vulnerability dalam arsitektur mereka karena token diperoleh server to server lewat TLS dari token endpoint provider dan callback tidak menerima id_token dari caller. Pola mirip PKCE dan OIDC audience issuer. Pelajaran batas: klaim PKCE atau audience issuer harus menunjukkan token dari caller diterima atau code bisa dicegat, bukan sekadar hardening.

### 12. T-Mobile, kebijakan Bugcrowd
Jenis kasus kebijakan. URL https://bugcrowd.com/engagements/t-mobile
Status kebijakan: open redirect butuh token theft, credential theft, atau trusted domain abuse, dan OAuth atau OIDC misconfiguration seperti PKCE bypass, state manipulation, dan token leakage via referrer butuh credential atau token theft, auth bypass, atau account takeover yang ditunjukkan. Pola mirip semua subkelas OAuth. Pelajaran batas: nama misconfiguration tidak dibayar, dampak credential harus dibuktikan.

## Tidak dihitung

ThisData login CSRF Google OAuth report 118737 resolved bounty None, tetapi alasan triager tidak terbaca, jadi tidak masuk negatif utama. Writeup account pre hijacking yang ditutup Informative tidak menyebut program dengan jelas, jadi tidak dihitung. Klarna dan Snapchat policy open redirect tidak dipakai karena temanya sudah terwakili Shopify, Mattermost, dan T-Mobile.
