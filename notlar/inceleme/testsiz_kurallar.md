# N131 (1): kural -> kontrol tablosu

Kaynak: `GOREVLER.md` (kesin kurallar, çalışma düzeni, N notlarındaki kalıcı kurallar) ve `notlar/kullanici_goz_profili.md` (P, O, T maddeleri). Tek seferlik iş tarifleri kural sayılmadı; onların düzeltme kilitleri `gerileme.md`'de.

Okuma:
- **(yeni)**: bu turda `araclar/gerileme.py`'ye eklendi. Hepsi statik, tarayıcısız.
- **mandal**: bugünkü sayı tavandır; yenisi kırmızı yanar, eskiler duruyor.
- **kısmi**: kontrol kuralın bir bölümünü kapsar; kalanı "neden" sütununda.
- **YOK / bağımsız göz**: hüküm gözle verilir; statik kontrol yazılmadı.
- **YOK / tarayıcı**: otomatikleşir ama çalışan oyun ister (bu turda headless açılmadı).
- **YOK / cihaz**, **YOK / süreç**: depodan doğrulanamaz.

Statik imza kontrolleri davranışı kanıtlamaz; düzeltmenin kodda durduğunu gösterir.

## Geçidin kendisiyle ilgili açıklar (önce bunlar)

- `kalite_gecidi.py` yalnız `gerileme` bulgusunda çıkış kodu 1 veriyor. Taşma, binişme, kenar, yuva, eksik doku, cam ihlalleri yazdırılıyor ama geçidi **durdurmuyor**.
- Küçük yazı (`kucuk`) ihlal listesine girmiyor, kontrast yalnız `yazi_dokumu.md` raporunda; ikisi de durdurmuyor.
- `anim_denetimi`, `hz_denetimi`, `kayit_denetimi`, `kesinti_denetimi`, `cokdokunus_denetimi`, `ekonomi_denetimi`, `cevrimdisi_denetimi`, `ekran_denetimi`, `rapor_denetimi`, `yedek_denetimi`, `kare_izci` betikleri var ama geçit bunları çağırmıyor.

## Kesin kurallar ve görsel kuralları

| kural | kontrol | neden yazılamaz / eksik | karşı ölçüsüz (neyi bozabilir / karşı ölçü) |
|---|---|---|---|
| 1. Hiçbir efektten vazgeçilmez | `envanter_eksilmez` (yeni) | Dosya ve ses adları düşerse yanar; aynı efektin kodda zayıflatılması: bağımsız göz | EVET: efekt sayısı kare hızını düşürür; fps/bellek eşiği yok (T8 ile aynı boşluk) |
| 2. Sorun bir kez, kökünden çözülür | kısmi: gerileme kontrollerinin tümü, `gerileme_listesi_tam` (yeni) | "Kökünden" hükmü: bağımsız göz | EVET: 'kökünden' çözerken başka ekranı bozar (N151: 39 tabanı yuvaları taşırdı); aynı kök için ikinci ekran ölçümü yok |
| 3. Kasma olmayacak; ölçmeden "düzeldi" denmez | YOK / tarayıcı + cihaz | `ek_denetim.perf_olc` yalnız PERF=1 ile; eşik ve cihaz ölçümü yok | VAR (kısmi): kasma kuralı efekt/çözünürlüğü kısmaya iter; karşı ölçü: efekt envanteri (kural 1) ve görsel kıyas |
| 4a. Eskisinde olup yenisinde eksik yok | `envanter_eksilmez` (yeni), `derleme_guncel`, `eksik_dosya` | Ekrandan kalkan düğme/satır: bağımsız göz | VAR: yenisi eskisinden bilgi eksiltmesin diye `envanter_eksilmez`; metin kısaltması için N152-1 (anlam kaybı denetimi) eklendi |
| 4b. Telefon boyutunda gerçekten bakıldı | YOK / bağımsız göz | Bakma eylemi ölçülemez | EVET: küçük ekranda bakıp büyük ekranı bozmak; çoklu boy tek geçitte (932x430 + 844x390) yalnız iki boy |
| 4c. İstenen her şey eksiksiz | YOK / bağımsız göz | İstek metni ile sonuç karşılaştırması | EVET: istek yerine 'kısaltılmış' sürüm teslim etmek; kısaltma kuralının karşı ölçüsü N152-1 notunda |
| 5 / P1. Görsel olan kodla çözülmez | `kod_cizimi_graphics`, `kod_cizimi_sekil`, `kod_cizimi_zemin` (yeni, mandal), `dugme_F_gorsel`, `menu_dugme_gorsel`, `kodla_cizilen_yedek` | Kalan 148 graphics ve 93 şekil çağrısının hangisi görünür süs: bağımsız göz (geçit `cizim` listesi yardımcı) | EVET: kodla çizimi yasaklamak, yedeksiz eksik görsel bırakır; karşı ölçü `eksik_doku` ve gelmeyen görsel kuralı |
| Emoji / özel simge yok (P1, N97, T7) | `emoji_yok`, `emoji_kodda_yok` (yeni, mandal) | Kodda 10 kalıntı var (kapatma ve hilal karakteri, `sv_el` yokken "▼") | VAR: emoji yasağı ↔ simge görselinin eksik kalması; `eksik_doku_kaydi` |
| Yedek çizim / yedek görsel yok (N87, P8) | `kodla_cizilen_yedek`, `zorunlu_gorsel_denetimi` | kısmi: `M(x) ? görsel : metin` kalıbındaki yedekler (ör. `sv_el`) yakalanmıyor | EVET: yedeği kaldırmak eksik dokuda boş ekran yapar; karşı ölçü `eksik_doku_kaydi` + açılış seti kilidi |
| Gelmeyen görsel için geçici kod çizimi gösterilmez | `kod_cizimi_*` (yeni, mandal) | | VAR: gelmeyen görsel gizlenir ↔ boş kap; geçit `yuva`/`kesik` boş kap yakalar |
| Dokunulmayacak: `zor` denge değerleri | `denge_zor_kilidi` (yeni) | | EVET: kilit denge değişikliğini engeller ama zayıf oyuncuya geçilemez bölüm bırakabilir; karşı ölçü N152-8 orta oyuncu botu |
| Dokunulmayacak: kayıt biçimi | `kayit_anahtari` (yeni), `kayit_onar` | Alan biçimi değişikliği: `kayit_denetimi.py` (tarayıcı, geçit dışı) | VAR: kayıt biçimi kilidi ↔ yeni özelliğin kaydı; `kayit_onar` geriye uyumu |
| Dokunulmayacak: assets, TABLO yolları/kule yerleri (çalışan için) | kısmi: `gorsel_kilidi`, `envanter_eksilmez` | İnceleyen de yeni görsel/yerleşim veriyor; tam kilit her teslimde yanardı | EVET: yerleşimi dondurmak yeni sanata uyumu engeller (zemin/kule çakışması); karşı ölçü N152-4 yerleşim aralığı |
| N122. Cam yalnız mine/kadife plakada | `cam_kapsami` (yeni), `cam_uret.denetle` | | VAR: cam kapsamı sınırı ↔ cam eksikliği; `cam_uret.denetle` |
| N130-A. Her düzeltmeye kontrol | `gerileme_listesi_tam` (yeni) | Kontrolü hiç yazılmamış düzeltmeyi bilemez: süreç | EVET: test eklemek geçidi sıkılaştırır, ama çok kusurlu test yanlış alarm üretir; karşı ölçü yok |
| N130-B. Yazı/ikon görselin iç yuvasında | `yuva_gecitte` (yeni), geçit `yuva` | `yuvalar.json`'da olmayan görsel denetlenmiyor | EVET: yuvaya sığdırma yazıyı küçültüp 39 tabanıyla çelişti (N151); karşı ölçü: tek rol tablosu (N151-2) + N152-1 |
| N130-C. Onay cihaz çözünürlüğünde, 1:1 kırpıkla | `gecit_cozunurluk` (yeni, kısmi) | **16:9 Android boyu geçit varsayılanında yok (mevcut ihlal)**; kırpığa bakıldığı: bağımsız göz | EVET: 1:1 kırpık ölçeği cihaz oranına göre değişir; kırpığın bakıldığı doğrulanamaz |
| N131(2). Bağımsız göz olmadan "GEÇİT TEMİZ" yok | `bagimsiz_goz_sarti` (yeni) | Yalnız `onay_bekleyen.md`'deki satırı görür; raporun gerçekten temiz oturumdan geldiği: süreç | EVET: bağımsız göz de hata yapar; kalibrasyon kuralı (N132) tek karşı ölçü |
| N132. Kalibrasyon %100 | `bagimsiz_goz_sarti` (yeni, kısmi) | Kalibrasyonun kendisi: bağımsız göz | EVET: kalibrasyon seti eskir; yeni kusur sınıfını kapsamaz |

## Profil P maddeleri

| kural | kontrol | neden yazılamaz / eksik | karşı ölçüsüz (neyi bozabilir / karşı ölçü) |
|---|---|---|---|
| P2 Kap içeriğe göre | geçit `tasma`, `yuva`, `kesik` | Boşlukta yüzen yazı, kap boyu: bağımsız göz | EVET: kabı içeriğe göre büyütmek yerleşimi taşırır (N152-1: büyütme gerek listesi); geçit `tasma` yalnız taşmayı görür |
| P3 Üst üste binme | geçit `binisme`, `kenar`; `boru_menu_gizli`, `bildirim_pencere_bekler`, `hasar_sayisi_topla` | Yazının sanata/karaktere binmesi: bağımsız göz | VAR: binişme ↔ aşırı seyrek yerleşim; karşı ölçü yok (boşluk oranı ölçülmüyor) |
| P4 Okunurluk, kontrast ≥ 4.5 | `yazi_en_kucuk_boy`, `t_yazi_boyu`; kontrast raporu | Kontrast eşiği geçidi durdurmuyor (tarayıcı; eklenebilir) | EVET: kontrast artışı sanatı bozabilir; karşı ölçü: kontrast raporu geçidi durdurmuyor |
| P5 Yazı sistemi, Türkçe harf | `yazi_rol_sistemi`, `cumle_ici_sayi`, `buyuk_harf_yerelsiz`, `yazi_cozunurluk` (yeni) | Aynı rol her ekranda aynı ton: bağımsız göz; eksik glif: tarayıcı | EVET: 39 taban ↔ küçük yuva taşması (N151); karşı ölçü: yuva geçidi |
| P6 Geçişler ve anlar | `gecis_siyah`, `kilit_acilis`, `sayfa_cevirme`, `vaka_tomari`, `giris_odulu_muhur_anim` | "An hissediliyor mu": bağımsız göz | EVET: geçiş süresini uzatmak akışı yavaşlatır (P7 ile çelişir); ortak ölçü yok |
| P7 Akış ve zamanlama | `rehber_tek_sira`, `rehber_vaka_tek`, `boyut_takvim_perde` | Gereksiz bekleme/dokunuş: bağımsız göz | EVET: bekleme kısaltma ↔ 'an' hissini yok etme (P6); ortak ölçü yok |
| P8 Hata ekranı ve yedek yok | `tekrar_dene_yok` (yeni), `dongu_bekcisi` | **DSN boş derlemede oyuncu HATA panelini görür** (bilinçli test davranışı; mağaza derlemesi DSN'yi zorunlu tutmuyor) | EVET: hata panelini gizlemek gerçek hatayı saklar; karşı ölçü `test_uc_hata` panel sayımı |
| P9 Düğme hissi, kilitli görünüm | `dugme_tepkisi`, `dugme_tepkisi_menu` (yeni), `kahraman_rozet_kilitli` | Seçili hâl uzaktan anlaşılıyor mu: bağımsız göz | EVET: kilitli görünüm ↔ seçili hâl ayrımı; renk körlüğü ölçümü yok |
| P10 Durgun karede glitch gibi | YOK / bağımsız göz | Estetik hüküm | EVET: durgun kare tek bakışta; hareketi artırmak performansı etkiler |
| P11 Boş halka, yakında, çeviri | `yakinda_yok`, `ceviri_esit` | Yer tutucu görünümlü boşluk: bağımsız göz | VAR: 'yakında yok' ↔ eksik özellik gizlenmesi; `yakinda_yok`, `ceviri_esit` |
| P12 Ritim | kısmi: `giris_odulu_kart_boyu` | Genel "aynı yapı" hükmü: bağımsız göz | EVET: ritim tek tip kart yapar (monotoni); ölçü yok |
| P13 Eksik doku | `eksik_dosya`, `eksik_doku_kaydi`, `ogretici_doku_bekler`, `t_eksik_doku`, `t_ogretici_kart` | Sıfır kayıtla doğrusal tam oyun: tarayıcı (henüz betik yok) | VAR: eksik doku kaydı ↔ yedek yok kuralı; `eksik_doku_kaydi` |

## Oyuncu gözü O1-O12

| kural | kontrol | neden yazılamaz / eksik | karşı ölçüsüz (neyi bozabilir / karşı ölçü) |
|---|---|---|---|
| O1 İlk 60 sn, O2 açıklık, O4 neden-sonuç, O5 tempo, O7 ödül/adalet, O12 duygu | YOK / bağımsız göz | Oyuncu algısı | EVET: oyuncu algısı; tek ölçüm bot (N152-8 orta oyuncu) ilk 8 bölümde |
| O3 Her dokunuşa tepki | kısmi: `dugme_tepkisi*`, `ses_cagri_dosyali` (yeni) | Düğme dışı dokunuşlar: bağımsız göz | VAR (kısmi): her dokunuşa tepki ↔ ses/titreşim çoğalması; düğme dışı ölçü yok |
| O6 Zorluk eğrisi | kısmi: `denge_zor_kilidi` | Eğri bot turu ister, "duvar" hükmü göz | VAR: N152-8 ilk kez oynayan orta oyuncu botu (uzman bot yetmezdi) |
| O8 Tutarlılık ve doğal Türkçe | YOK / bağımsız göz | | EVET: doğal Türkçe ↔ kısaltma anlam kaybı; karşı ölçü N152-1 |
| O9 Parmak hedefi ≥ 44 pt, renk körlüğü | YOK / tarayıcı | Dokunma alanları çalışma anında ölçülür; renk körlüğü göz | EVET: ≥110 birim büyütme uçları gerer/görseli bozar; karşı ölçü N152-7 (`dokunma_olcu.py`: 3 parça, ucu gerilmeme) |
| O10 Sağlamlık | `dongu_bekcisi`, `isaretci_sifirla`, `gunluk_odul_saat`, `kayit_onar` | Arama/depolama: cihaz | VAR: `kayit_onar`; aşırı onarım veri kaybı: karşı ölçü yok |
| O11 Mağaza gözü | `yakinda_yok`, `magaza_sartlari`, `demo_uygulamada_yok` (yeni), `ios_privacy` | Apple/Google incelemecisinin hükmü | EVET: mağaza uyumu yarım özellik gizler (P11 ile çelişir) |

## Teknik taksonomi T1-T30

| kural | kontrol | neden yazılamaz / eksik | karşı ölçüsüz (neyi bozabilir / karşı ölçü) |
|---|---|---|---|
| T1 Görüntüleme | `eksik_dosya`, `efekt_sayfalari`, geçit `eksik_doku` | Hale, bulanıklık, gerilme: bağımsız göz | EVET: KTX2 sıkıştırma blok/bant izi; karşı ölçü N152-6 (`ktx_olcum.py`) |
| T2 Yerleşim | geçit `tasma`/`binisme`/`kenar`/`yuva` | 4:3, 20:9 boyları geçit varsayılanında yok | VAR: yerleşim aralığı ↔ yuva zemini küçültme; karşı ölçü N152-4 (ZEMIN_MIN_K %15 + aralık) |
| T3 Hareket | `t_titreme`, `pencere_tek_hareket`, `anim_tanim_kilidi` | Döngü dikişi: `anim_denetimi.py` (geçit dışı) + göz | EVET: hareket sadeleştirme canlılığı azaltır |
| T4 / T16 Giriş sınırları, geri tuşu | `geri_ust_katman`, `geri_tusu_bagli`, `t_geri_tusu` | Çift parmak: `cokdokunus_denetimi.py` (geçit dışı) | EVET: geri tuşu üst katman sırası; ölçü `geri_ust_katman` |
| T5 / T17 Durum, kayıt, saat | `kayit_onar`, `kayit_aynasi`, `gunluk_odul_saat` | `kayit_denetimi.py` geçit dışı | VAR: `kayit_onar`/`kayit_aynasi` |
| T6 / T27 Ses | `ses_cagri_dosyali` (yeni), `ses_kahraman`, `ses_resume_reddi` | Yükseklik ölçümü ffmpeg ister; vuruş anı uyumu: cihaz/kulak | EVET: ses kısma ↔ bildirim duyulmaz; yükseklik ölçümü yok |
| T7 Metin | `ceviri_esit`, `emoji_yok`, `emoji_kodda_yok`, `tekrar_dene_yok` | Yazım ve terim tutarlılığı: bağımsız göz | VAR: N152-1 (metin kısaltma anlam kaybı) |
| T8 / T19 Performans, uzun oturum | `kus_tween_sizinti`, `boss_cubugu_sizinti`, `t_tween_sizinti` | `uzun_oturum.py` elle; cihaz | EVET: bellek tasarrufu (KTX2, kırpma) ↔ görüntü kalitesi; karşı ölçü N152-6 |
| T9 / T14 Platform, kesinti | `dongu_bekcisi`, `bekciler_kurulu` | `kesinti_denetimi.py` geçit dışı; cihaz | EVET: platform kurtarma kodu başka platformu bozabilir; cihaz |
| T10 / N53 Hata günlüğü sıfır; test HATA panelini de sayar | `test_uc_hata` (yeni), `t_acilis` | **console.error hiçbir testte toplanmıyor (N53 kısmi)**; eklenmesi tarayıcı koşusuyla doğrulanmalı | VAR: `test_uc_hata`; console.error toplanmıyor |
| T11 Gerçek cihaz yakınlığı | YOK / cihaz | `ekran_denetimi.py webkit` elle | EVET: gerçek cihaz yok |
| T12 Kare hızından bağımsızlık | YOK / tarayıcı | `hz_denetimi.py` var, geçit dışı | EVET: ölçü geçit dışı `hz_denetimi` |
| T13 Ekran çeşitliliği, çentik | YOK / tarayıcı | Geçit boy listesi genişletilmeli (geçit süresi artar) | EVET: boy listesi dar (N152-5 küçük Android boyları eklendi) |
| T15 Ses oturumu | YOK / cihaz | | EVET: cihaz |
| T18 Ağ ve para | `giris_odulu_reklamsiz`, `magaza_sartlari` | `cevrimdisi_denetimi.py` geçit dışı; gerçek satın alma cihaz | VAR: `giris_odulu_reklamsiz`; ağ kesintisi cihazda |
| T20 Mağaza uyumu | `ios_privacy`, `ios_sifreleme`, `ios_uiscene`, `ios_hedef`, `reklam_izin_sirasi` (yeni) | Android hedef API / 16 KB sayfa: derleme çıktısı ister | VAR: `ios_*`; Android 16 KB derleme çıktısı ister |
| T21 Yerel ayar | `en_tekil`, `sayi_cihaz_yereli`, `sayi_binlik`, `buyuk_harf_yerelsiz` (yeni) | | VAR: `sayi_cihaz_yereli` |
| T22 Ekonomi, softlock | YOK / tarayıcı | `ekonomi_denetimi.py` geçit dışı | VAR: N152-8 orta oyuncu botu + `ekonomi_denetimi.py` (geçit dışı) |
| T23 Sanat tutarlılığı, T24 derinlik, T28 animasyon bütünlüğü | kısmi: `gorsel_kilidi`, `efekt_sayfalari`, `anim_tanim_kilidi` | Işık yönü, tarz, derinlik, kare atlaması: bağımsız göz | EVET: tutarlılık için boyut/ışık eşitlemek ayırt edilebilirliği azaltır (N152-5 ölçer) |
| T25 Oyun mantığı | kısmi: `kale_uyarisi`, `fuzyon_kilidi` | Davranış benzetimi ister (tarayıcı) | EVET: davranış benzetimi tarayıcıda; `bot32.py` yalnız bölüm geçişini ölçer |
| T26 Metin-mantık tutarlılığı | `metin_mantik` (yeni, geçide bağlandı), `metin_kod_tutarli` | | VAR: `metin_mantik`; kısaltma karşı ölçüsü N152-1 |
| T29 Hukuk ve lisans | `lisans_font`, `lisans_phaser`, `lisans_dagitimda`, `ses_lisansli`, `gizlilik_destek` | Marka çakışması: insan araştırması | EVET: marka çakışması insan araştırması |
| T30 Yayın sonrası görünürlük, yedek | `hata_raporu`, `dsn_kodda_yok`, `rapor_anonim`, `rapor_replay_yok` (yeni), `kayit_aynasi` | Sentry panosu ve iCloud geri yükleme: cihaz/hesap | EVET: cihaz/hesap |

## Mağaza, reklam, derleme kararları (GOREVLER notları)

| kural | kontrol | neden yazılamaz / eksik | karşı ölçüsüz (neyi bozabilir / karşı ölçü) |
|---|---|---|---|
| N141 Geçiş reklamı yok | `gecis_reklami_yok`, `habercisiz_testleri` | N58 sınırları geçersiz | VAR: reklam yokluğu ↔ gelir; karşı ölçü yok (iş kararı) |
| N58 Önce AB onayı, sonra ATT | `reklam_izin_sirasi` (yeni) | | VAR: sıra kontrolü |
| N58 Olasılık ekranı, geri yükleme, koşullar, gizlilik | `magaza_sartlari` (yeni) | | VAR: mağaza şartları |
| N58 Eklenti sürümleri sabit | `eklenti_surumu_sabit` (yeni) | | VAR: sürüm sabiti ↔ güvenlik yaması gecikir; karşı ölçü yok |
| N62 Puanlama en çok 3, 30 gün, ilk oturumda değil | `puan_penceresi` (yeni) | | EVET: puanlama sınırı ↔ geri bildirim azalır; iş kararı |
| N54 `magaza_sikistir.py` çağrılmaz | `akis_magaza_sikistir_yok` (yeni) | | EVET: sıkıştırma çağrılmazsa boyut sınırı aşılabilir; boyut eşiği geçitte yok |
| N65 / N66 xcode sabit, TestFlight beklemesi kapalı | `ios_xcode_sabit`, `ios_testflight_bekleme` (yeni) | | EVET: sabitleme ↔ eski araç zinciri; süreç |
| N69 Açılış zemini siyah, video sesli | `acilis_zemini_native` (yeni), `siyah_acilis`, `uygulama_siyah_video` | | VAR: `rapor_anonim`; hata görünürlüğü azalır (T30) |
| N113 Hata raporu: DSN kodda yok, IP yok, replay yok | `dsn_kodda_yok`, `rapor_anonim`, `rapor_replay_yok` (yeni) | | EVET: IP/replay yok ↔ hata yeniden üretilemez |
| Demo yazısı uygulamada görünmez | `demo_uygulamada_yok` (yeni) | | VAR: `demo_uygulamada_yok`; mağaza derlemesinde ödeme gerçek mi (T18) |

## Süreç kuralları

| kural | kontrol | neden yazılamaz | karşı ölçüsüz (neyi bozabilir / karşı ölçü) |
|---|---|---|---|
| Dal/push/main düzeni, görev `[x]` ve sonuç satırı, commit'te görev numarası | YOK / süreç | Git davranışı; oyun kodunun denetimi değil | HAYIR (süreç) |
| Ekran görüntüsü repoya konmaz (çalışma düzeni 8) | YOK / süreç | Sonraki notlar `notlar/inceleme/` görüntüsü istiyor: **kurallar çelişiyor**, inceleyen karar vermeli | EVET: bu kural 'onay görüntüsü repoda' ile çelişiyor |
| Soru sorma, boşta kalma, nabız, dinleyici, 20 dk'da DURUM | YOK / süreç | Oturum davranışı | HAYIR (süreç) |
| N81 `GOREVLER.md` < 12 KB, kapanan not arşive | YOK | Yazılabilir ama **bugün ihlalde (yaklaşık 195 KB)**; eklenirse geçit sürekli kırmızı | EVET: arşiv kuralı bilgi kaybettirir |
| N44 İşe başlamadan "etki" cümlesi | YOK / süreç | | HAYIR (süreç) |
| Görsel istekleri tek seferde, `oneriler.md`'de Paket etiketiyle | YOK / süreç | Eksiksizlik hükmü | HAYIR (süreç) |
| İyileştirme önerisi yazılır, kendiliğinden uygulanmaz | YOK / süreç | | EVET: öneri uygulanmazsa kusur kalır; N152 kuralıyla her yeni kural karşı ölçü ister |
| Teslim kontrolü: önce/sonra aynı ölçekte, en kısa/uzun içerikle dene | YOK / bağımsız göz | | VAR: N152-1 kısa/uzun içerik karşı ölçüsü (kısa ölçüt: kısaltma yalnız anlam kaybı yoksa) |
