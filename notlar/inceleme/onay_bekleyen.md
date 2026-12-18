# Onay bekleyenler (N111)

Görüntüler "sonra" hâlidir (932x430 TR). "Önce" için 17 Ara akşamındaki derleme (c. N105 öncesi) gerekir; ayrı kesit alınmadı.

## İnceleyen onayı

| ekran | kesit | açıklama |
|---|---|---|
| detay_aldric | onay/detay_aldric.jpg | Kahraman detayı: 39 punto için yeniden yerleşim; ağaç açıklaması düğümlere binmiyor |
| kule_bilgi | onay/kule_bilgi.jpg | Kule bilgi kartı: satırlar çerçeve içinde |
| dal_bilgi | onay/dal_bilgi.jpg | Dal kulesi kartı: açıklama kesilmiyor |
| reklam | onay/reklam.jpg | Demo reklam penceresi: yazı düğmeden ayrıldı |
| run_sec | onay/run_sec.jpg | Rün seçimi: seviye sayısı ada binmiyor |
| sonsuz_son | onay/sonsuz_son.jpg | Sonsuz sonucu: dalga sayısı kurdelenin üstünde |
| brifing_1 | onay/brifing_1.jpg | Brifing: boş yuvalar soluk yıldız; madalyon adları kahraman sırasından ayrıldı |
| harita | onay/harita.jpg | Harita: Vakayiname mühründe ünlem |
| kule_menu | onay/kule_menu.jpg | Kule menüsü: dalga borusu menünün üstüne binmiyor |
| vakayiname | onay/vakayiname.jpg | Vakayiname: yazı kontrastı 4,5 üstü |
| takvim | onay/takvim.jpg | Giriş ödülü: miktar yazısı koyulaştı |
| giriş kahraman seçimi | onay/giris_kahraman.jpg | Ayraç unvanın altında; açıklama çerçeveden ayrıldı |

## İnceleyen onayı — görüntüsü olmayanlar
- Giriş kahraman kartlarında pasif açıklaması sığdırmayla 39 puntonun altında (onay/giris_secim.jpg); metin kısaltma ya da kart yerleşimi kararı gerekir.
- N107/N108/N109 sesler: N107/ses_anlari.webm (kulakla dinlenmedi; son yedi ses doğrudan çalındı).
- Android geri tuşu artık rün seçimi ve demo reklam katmanını kapatıyor (önce perde açık kalıyordu).
- N105 kalanı: yaziRol yardımcısı yazılmadı; sığdırmayla 38 ve altına inen satırlar yazi_dokumu.md'de.
- "DERLEME HAZIR" yazılmadı.

## Kullanıcı kararı gerekenler
- T30 (oyun içi hata bildirimi ve kayıt yedeği): T30_secenekler.md.
- Brifing 16/32: olay ve hava yazısı sığdırmayla ~24 punto; yerleşim kararı/taslak gerekiyor (N71).
- Android benzeticisi: SDK kurulumu ve lisans kabulü.
- Gizlilik dosyası (PrivacyInfo.xcprivacy) depoda yok; App Store yüklemesinde doğrulanmalı.

- **PrivacyInfo.xcprivacy (T20, karar gerekli):** `cap add ios` şablonu uygulama düzeyinde bu dosyayı üretmiyor (Capacitor 7.6 CLI şablonu elle tarandı). Taslak `magaza/PrivacyInfo.xcprivacy` hazır: reklam için izleme + cihaz kimliği/reklam verisi, UserDefaults (CA92.1). AdMob/Capacitor kendi manifestlerini taşır ama uygulama dosyası Xcode hedefine eklenmeli (codemagic.yaml'a pbxproj adımı). Derleme hattını denemeden değiştirmedim: çalışan TestFlight derlemesi bozulmasın. Onaylanırsa ayrı dalda eklenip bir derlemede denenmeli.

## N112 ret düzeltmeleri (çalışan, 18 Ara)

- **harita:** 'YAKINDA' yazısı kalktı; 3. Çağ bölgesi kararmış halede büyük kilit mührü + '3. ÇAĞ / AGE III' ile duruyor; dokununca 'Önce 1. ve 2. Çağ'ı bitir' toast'ı. Tüm oyun metinlerinde 'yakında / coming soon' tarandı: kalan yok (ölü anahtarların değerleri de 'Kilitli/Locked' yapıldı). Önce: n112_harita_once.jpg, sonra: n112_harita_sonra_tr.jpg / _en.jpg
- **run_sec:** Rün Seç açılınca arkadaki Rün Kesesi pencereleri tamamen gizleniyor (seçim bitince geri geliyor); pencere rün sayısına göre boylanıyor (1 sıra ≈ 300 px, 2 sıra ≈ 490 px), sıralar ortalı. n112_run_sec_*
- **reklam (demo):** ödüllü ve geçiş reklamı kutuları içeriğe göre boylanıyor: mektup, açıklama, geri sayım bildirim_muhru rozetinde, düğme aynı yerde (Vazgeç → Haberciyi Dinle / Geç). Geçiş reklamı geçit durumlarında yok, kodu aynı şekilde yazıldı, görüntüsü aşağıdaki not: n112_reklam_*

## N112 karar (a)+(b)
- (a) Giriş kahraman kartları: pasif metin 2-3 satıra kısaltıldı, 39 punto: `onay/n112_giris_kahraman_{tr,en}.jpg`
- (b) Brifing 16/32: harita resmi solda; olay/ganimet/hava/meydan yazıları resmin yanında 39 punto, en fazla 2 satır sarma; yazı dökümünde brifing satırlarında <39 kalmadı: `onay/n112_brifing{16,32}_{tr,en}.jpg`
