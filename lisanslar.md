# Lisanslar ve üçüncü taraf bildirimleri — 22 Ara 2026

> **TASLAK — inceleyen onaylar, hukuk danışmanı bakmalı.** Hukuki görüş değildir. "Kullanıcı doğrulamalı" satırları kullanıcının hesabından/sözleşmesinden okunacak şeylerdir; burada doğrulanamadı.
> Kaynak: depo dosyaları (`kaynak/sablon.html` bildirim bloğu, `notlar/ticari_sesler.txt`, `package.json`, `sunucu/`), `notlar/inceleme/T29_hukuk.md`. Yerelde `node_modules` YOK: paket lisans metinleri derleme makinesinde (Codemagic) ya da `npm install` sonrası doğrulanmalı.
> Not: Oyun kodu, görsel ve ses varlıkları yayıncıya aittir; aşağıdakiler yalnız dışarıdan gelen parçalardır.

## 1. Özet tablo
| bileşen | nerede | lisans / koşul | dağıtımda bildirim | durum |
|---|---|---|---|---|
| Crimson Text (yazı tipi) | `index.html` gömülü (base64 woff), `kaynak/sablon.html` | SIL OFL 1.1 | VAR (`sablon.html` başı) | K |
| Phaser 3.90.0 (oyun motoru) | `index.html` içine gömülü | MIT | VAR (aynı blok) | K |
| Basis Universal çözücü (KTX2) | `assets/basis/basis_transcoder.js/.wasm`, `isci.js` | Apache-2.0 (BinomialLLC/basis_universal) | VAR (22 Ara eklendi) | K |
| Capacitor (core, android, ios, app, preferences) | `package.json` ^7 | MIT | uygulama içinde listelenmedi | CI (paket lisansı doğrula) |
| @capacitor-community/admob 7.2.0 | `package.json` | MIT (paket) | — | CI |
| @capacitor-community/in-app-review 7.1.0 | `package.json` | MIT (paket) | — | CI |
| cordova-plugin-purchase 13.20.1 + storekit2 1.1.0 | `package.json` | MIT (paket) | — | CI |
| Google Mobile Ads SDK + UMP SDK (AdMob eklentisi getirir) | Android/iOS yerel | Google'ın SDK koşulları (açık kaynak değil); AdMob/AdSense program politikaları | Gizlilik metninde anılır | CI (AdMob hesabı koşulları) |
| Google Play Billing, Apple StoreKit | mağaza SDK'ları | Google/Apple geliştirici sözleşmeleri | — | CI |
| Sentry | HTTP zarf biçimi, SDK YOK (`Rapor`, oyun.js ~3706) | Hizmet koşulları (veri işleyen); koda lisans yüklemez | Gizlilik metninde anılır | K |
| Firebase / Firestore / Functions (sunucu; oyuncuya KAPALI) | `sunucu/`, `kaynak/sunucu/istemci.js` (derlemede yok) | `firebase-admin`, `firebase-functions`: Apache-2.0 (paket); Google Cloud/Firebase koşulları | İstemcide yok (dağıtılmaz) | K (dağıtılmıyor) |
| Sunucu geliştirme bağımlılıkları | `sunucu/package.json`: `firebase-tools`, `firebase`, `@firebase/rules-unit-testing` | MIT / Apache-2.0 (paket) | Dağıtılmaz (yalnız geliştirme) | K |
| ElevenLabs sesleri ve müzik | `ses/` | Ücretli plan ticari lisansı (aşağıda §3) | Gerekmez; kayıt tutulur | K + kullanıcı doğrulamalı |
| ChatGPT ile üretilen görseller ve videolar | `assets/`, `acilis/`, `canli/`, `kalkan.png`, simgeler | OpenAI koşulları (aşağıda §4) | Gerekmez | **Kullanıcı doğrulamalı** |
| Araçlar (python, opencv, ffmpeg, basisu, node) | `araclar/` | Geliştirme aracı; çıktıya lisans yüklemezler | Dağıtılmaz | K |

## 2. Yazı tipleri
- **Tek yazı tipi: Crimson Text** (Copyright 2010 The Crimson Text Project Authors, github.com/googlefonts/Crimson). Lisans: **SIL Open Font License 1.1** — ticari kullanım, **uygulamaya gömme**, değiştirme serbest; yazı tipi tek başına satılamaz; telif ve lisans metni her kopyada bulunmalı; Ayrılmış Yazı Adı değiştirilmiş sürümde kullanılmaz.
- Kullanım: `index.html` içinde base64 olarak gömülü (`@font-face 'Crimson Text'`), oyunda `D`/`DD`/`z()` (oyun.js 4394, 4552). Yedek `Georgia, serif` sistem yazı tipidir, dağıtılmaz.
- Bildirim: lisans metni ve telif `kaynak/sablon.html` başındaki "ÜÇÜNCÜ TARAF LİSANSLARI" bloğunda ve çıktı `index.html` içinde (dağıtımda var).
- Başka yazı tipi dosyası depoda yok (`git ls-files` .ttf/.otf/.woff: yok). Görsellerin içine çizilmiş yazılar (logo, plakalar) yazı tipi lisansı konusu değildir ama **hangi yazı tipiyle üretildikleri bilinmiyor** (ChatGPT üretimi) → §4 kapsamı.
- Gömme izni (ANAYASA §11 "ticari, gömme izni"): OFL bunu açıkça verir. **Karşılandı.**

## 3. Sesler ve müzik (ElevenLabs)
- Kayıt: `notlar/ticari_sesler.txt`: **ElevenLabs STARTER (ticari lisans)** planında üretilen TTS/Voice Design, Sound Effects ve Music dosyaları, üretim tarihleri 20 Kas 2026 ve sonrası. `ses/` altındaki 212 dosyanın tamamı bu listede (kontrol: 212/212; 206 satır doğrudan ElevenLabs, geri kalanı perde kaydırmayla türetilmiş).
- Ücretsiz plan sesi yok: `notlar/ucretsiz_sesler.txt` boş.
- Koşul özeti (**kullanıcı doğrulamalı; ElevenLabs güncel Hizmet Koşulları ve Ticari Kullanım sayfasından**): ücretli plandaki çıktılar ticari kullanılabilir; ses/müzik ticari lisansı **aboneliğin etkin olduğu dönemde üretilen çıktılar** için geçerli sayılır, plan bittikten sonra da önceden üretilenler kullanılabilir olmalıdır ama bu belirli koşul metninden okunmalı. Müzik ve ses klonlama için ek kısıtlar olabilir; üçüncü tarafın sesini taklit eden/klonlanan ses KULLANILMADI (Voice Design ile tasarlanmış özgün sesler).
- Yapılacak (kullanıcı): ElevenLabs hesabından plan geçmişinin ve fatura kayıtlarının üretim tarihlerini kapsadığının kontrolü; bir tarih dışı dosya (ör. `ses-cikti` dalından gelenler: `muzik_gece/kis/firtina/sampiyon/kizilay`) için aynı plan geçerliyse sorun yok.
- Yapay zekâ ile üretilmiş ses bilgisi: Apple/Google formlarında "AI ile üretilmiş içerik" sorusu çıkarsa dürüstçe "evet, ses ve görsel" yanıtlanır (CI).

## 4. Görseller (ChatGPT ile üretilen)
- Kullanıcının planı: tüm görsel/animasyon kaynakları kullanıcının ChatGPT hesabıyla üretilir (ANAYASA §14b, değişmez). Harita tabloları, plakalar, animasyon sayfaları, kahraman/düşman çizimleri, arma, simge, açılış ve ambiyans videoları (`acilis/`, `canli/`) bu kaynaktan işlenir. Her ham görselin hangi istekle üretildiği `notlar/` ve `araclar/kaynak_gorsel/` içinde kısmen izlenir; **tek tek hak kaydı yok**.
- **Telif/ticari kullanım — KULLANICI DOĞRULAMALI:**
  - OpenAI koşulları genel olarak çıktı üzerindeki hakları kullanıcıya bırakır (ticari kullanım dahil) ve kullanıcının girdisinin yasal olmasını, başkasının haklarını ihlal etmemesini ister; ücretli plan koşulları ve güncel "Terms of Use / Usage Policies" metni kullanıcının hesabında okunmalıdır. Bu doğrulama burada yapılamadı.
  - **ABD telif ofisi görüşü (genel bilgi, hukuki görüş değil):** yalnız yapay zekâ ile üretilen içerik telif koruması alamayabilir; yani başkaları görselleri kopyalasa dahi telifle engellemek zor olabilir. Oyunun kodu, düzeni, adı, metni, özgün insan düzenlemesi ve işlenmiş bileşimi ayrıca korunur. Depo public olduğu sürece bu risk büyür: **gizliye alma kararı (ANAYASA §15-1) doğru**.
  - Üçüncü taraf marka/karakter benzerliği: görsellerde bilinen bir oyun/film karakterini andıran öğe var mı, 1:1 gözle taranmadı (inceleyen işi). İstekler "ezeli düşman yok, özgün" ilkesiyle yazıldı (ANAYASA §11).
  - Mağaza formları (Apple, Google Play) yapay zekâ ile üretilmiş içerik beyanı isteyebilir (CI).
- Yapılacak (kullanıcı): OpenAI hesap koşullarında "ticari kullanım ve mülkiyet" maddesini okuyup `notlar/inceleme/onay_bekleyen.md`'ye "doğrulandı, tarih" yazmak.

## 5. Üçüncü taraf bildirim metni (uygulama içi "Lisanslar" ekranı / web sayfası için)
> Hanedan Kuşatması aşağıdaki açık kaynak bileşenleri kullanır. Her biri kendi lisansı altındadır.
>
> **Crimson Text** — Copyright 2010 The Crimson Text Project Authors (https://github.com/googlefonts/Crimson). SIL Open Font License, Version 1.1 (https://openfontlicense.org).
>
> **Phaser 3.90.0** — Copyright (c) 2024 Richard Davey, Phaser Studio Inc. MIT License.
>
> **Basis Universal transcoder** — Copyright Binomial LLC. Apache License 2.0 (https://github.com/BinomialLLC/basis_universal).
>
> **Texturina** — Copyright 2020 The Texturina Project Authors (https://github.com/Omnibus-Type/Texturina). SIL Open Font License 1.1.
>
> **Fondamento** — Copyright (c) 2011 Brian J. Bonislawsky DBA Astigmatic. **MedievalSharp** — Copyright (c) 2011 wmk69. İkisi de SIL Open Font License 1.1 (oyunda aile adı "Parsomen").
>
> **Google "G" simgesi** — Google'ın FirebaseUI-Android deposundan (Apache License 2.0), değiştirilmeden; yalnız "Google ile Giriş Yap" düğmesinde. Google markasıdır.
>
> **Capacitor** — Copyright Ionic / Capacitor contributors. MIT License. **@capacitor-community/admob**, **@capacitor-community/in-app-review**, **cordova-plugin-purchase** (+ storekit2): ilgili paket yazarları, MIT License.
>
> Reklamlar Google AdMob (Google Mobile Ads SDK) ile gösterilir; satın almalar Apple StoreKit ve Google Play Billing ile yapılır.
>
> Ses ve müzik ElevenLabs ile üretilmiştir. Görseller yapay zekâ destekli araçlarla üretilip işlenmiştir.
>
> (English) Hanedan Kuşatması / Dynasty Siege uses the open-source components listed above, each under its own licence. Audio was generated with ElevenLabs; artwork was created with AI-assisted tools and edited by us.

- Metinlerin tam lisans metinleri: Crimson (OFL) ve Phaser (MIT) `index.html` başında zaten var; **Basis (Apache-2.0) tam metni ve eklenti MIT metinleri eklenmeli**. MIT'in şartı telif satırı + izin metnidir; her pakette adı geçen telif satırı derleme makinesinde `node_modules/*/LICENSE` ile doğrulanmalı (burada okunamadı, telif satırları yukarıda genel yazıldı).
- Yer: önce web sayfası (`lisanslar.html`, site deposu) ve Ayarlar'dan bağlantı; uygulama içi listeyi eklemek zorunlu DEĞİL (MIT/OFL/Apache dağıtılan kopyada metin bulunmasını ister; `index.html` ve bu sayfa bunu sağlar).

## 6. Bu belgenin bulduğu eksikler / kararlar
1. **K — Basis Universal (Apache-2.0) bildirimi eklendi** (22 Ara): `kaynak/sablon.html` bildirim bloğu madde 3, derlemeyle `index.html`'e girer; gerileme `lisans_basis`. Tam Apache metni yerine atıf + lisans bağlantısı + garanti reddi yazıldı (hukuk danışmanı yeterliliğe baksın). Karar (çalışan): bildirim yalnız `sablon.html`/web sayfasında; wasm ikilisine ayrı dosya eklenmez.
2. **CI — Eklenti paket lisansları** derleme makinesinde `npm ls`/`license-checker` ile doğrulanmalı (burada `node_modules` yok).
3. **Kullanıcı — OpenAI ve ElevenLabs koşullarının güncel metni** okunup "ticari kullanım doğrulandı" notu düşülmeli (§3-4).
4. **CI — AdMob hesabı** program politikaları ve ödüllü reklam koşulları (gerçek birim kimliği alınırken).
5. Önceki T29 notu "Phaser/Crimson bildirimi dağıtımda YOKTU" eskidir: bildirim bloğu şimdi `index.html` içinde (K).
