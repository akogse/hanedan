# N130-A gerileme kilidi

Komut: `python araclar/gerileme.py` (çıkış 0 temiz, 1 bulgu; `--statik`, `--sec ad,ad`). `kalite_gecidi.py` TOPLAM satırında `gerileme`; bulgu varsa geçit çıkış kodu 1.
Bilerek değiştirilen kilitli görsel/tanım sonrası: `python araclar/gerileme.py --kilitle`. Yuva (iç dikdörtgen) kuralı burada yok (ayrı yazılıyor).

Statik kontrollerin çoğu düzeltmenin kod imzasını arar: düzeltme kaybolursa yanar, ama kod yeniden yazılırsa da yanar (o zaman kontrol güncellenir) ve davranışı kanıtlamaz.

| kontrol | kusur | nasıl yakalar |
|---|---|---|
| `t_magaza_demo` | N148-3: mağaza paketinde demo etiketi / örnek fiyat | tarayıcı: dagitim ve Capacitor taklidiyle mağaza pencereleri |
| `panel_zemini_var` | N166: modal pencere açılış hareketinin ortasında (alfa<1) çekilip panel zemini yok sanıldı | geçit her modal karede `MODAL_HAZIR` (üst kat alfası ≥0,99, tween yok) bekler; 12 sn sonra hâlâ değilse `zemin_yok` KIRMIZI. Neyi bozabilir: kalıcı animasyonlu modal öğesi (üst katta sonsuz tween) yanlış kırmızı verir; karşı ölçü: 12 sn zaman aşımı yalnız hareketi doğrular, zemin için `us()` içinde brf_zemin imzası da aranır. |
| `t_tween_yetim_sayac` | N166: brifing kapanışındaki yetim tween temizliği `addCounter` açılış sayacını (hedefi düz nesne) öldürüyordu; `_aciliyor` takılı kalıp pencere yeniden sığdırması kapanıyordu | imza: temizlik yalnız `scene` alanı olup boş olan (yok edilmiş GameObject) hedefleri siler. Neyi bozabilir: gerçek yetim tween'ler yine silinmeli; karşı ölçü: geçit `panel_zemini_var` (`zemin_yok`) |
| `sabit_fiyat_metni` | N171: Kızıl Ay mağaza kartı harness çizimi sabit '$19,99' yazıyordu (fiyat her zaman mağazadan yerel olmalı) | `kizilay_arayuz.py` ve oyun kaynağında `Satın Al · $/₺` sabit metni aranır. Neyi bozabilir: gerçek fiyat metnini sabit sanan yanlış kırmızı yok (yalnız bu kalıp); karşı ölçü: `t_magaza_demo` tarayıcı kontrolü yerel fiyatı mağazadan ister |
| `arayuz_mandal` | N134: bileşen dışı serbest yazı (Plaka/Kurdele/Dugme/Kutu dışında add.text) | `kaynak/arayuz.js` dışındaki add.text sayısı `ARAYUZ_TAVAN`dan farklıysa (hedef 0) |
| `dagitim_isareti` | N148-3: paket dağıtım diye işaretlenmiyor | `www_hazirla.js` statik |
| `ucan_saldiri_yok` | N148-4: uçan düşmanın hiç oynamayan saldırı animasyonu kayıtlı | tanım statik |
| `duz_yuz` | N119/N148: düğme/sekme yüzü düz boya | `duz_yuz.py`: yüz şeridinde ton aralığı en az 60; eski vaka parçası hâlâ yakalanmalı |
| `brifing_tween_hedefsiz` | Brifingde durdurulmuş tween (targets yok) hata paneli açıyordu | kaynak/dosya üzerinde statik |
| `brifing_tween_hedefsiz_2` | Aynı kusur: hedefsiz tween korumasız geziliyor | kaynak/dosya üzerinde statik |
| `solarak_sil_ic_tween` | Kapanan pencerede iç nesnelerin döngülü tween'i birikiyordu | kaynak/dosya üzerinde statik |
| `doku_birakma_destroy` | Kapanan pencerenin dokusu solma bitmeden bırakılıyordu (glTexture) | kaynak/dosya üzerinde statik |
| `doku_birakma_sure` | Doku sabit süreyle (260 ms) bırakılıyordu | kaynak/dosya üzerinde statik |
| `doku_sekme_koru` | Mağazada sekme değişince kayıp görsel kutusu | kaynak/dosya üzerinde statik |
| `pencere_tek_hareket` | N100: pencereler açılırken titriyordu | kaynak/dosya üzerinde statik |
| `pencere_sigdir_kilidi` | N100: açılış sürerken yeniden sığdırma pencereyi oynatıyordu | dosya/tanım parmak izi (`gerileme_kilit.json`) |
| `bildirim_pencere_bekler` | Başarım şeridi açık pencerenin / ZAFER tacının üstüne iniyordu | kaynak/dosya üzerinde statik |
| `geri_ust_katman` | N102: Android geri tuşu üstteki katmanı kapatmıyordu | kaynak/dosya üzerinde statik |
| `geri_tusu_bagli` | Android geri tuşu dinlenmiyor | kaynak/dosya üzerinde statik |
| `rehber_tek_sira` | N79: iki rehber anlatımı üst üste açılıyordu | kaynak/dosya üzerinde statik |
| `rehber_vaka_tek` | N77: Vakayiname kendiliğinden açılıyordu; artık tek cümle + mühür | kaynak/dosya üzerinde statik |
| `dongu_bekcisi` | N84: arka plandan dönünce Devam Et / Savaşa Başla çalışmıyordu | kaynak/dosya üzerinde statik |
| `isaretci_sifirla` | N84: takılı işaretçi | kaynak/dosya üzerinde statik |
| `bekciler_kurulu` | Ses/döngü bekçisi kurulmuyor | kaynak/dosya üzerinde statik |
| `ses_resume_reddi` | N72: iOS "Failed to start the audio device" hata paneli | kaynak/dosya üzerinde statik |
| `gunluk_odul_saat` | N102: saat geri alınınca günlük ödül yeniden veriliyordu | kaynak/dosya üzerinde statik |
| `kayit_onar` | G20: bozuk/eski kayıt açılışı kilitliyordu; yedeklenir | kaynak/dosya üzerinde statik |
| `kayit_aynasi` | N113: kayıt Preferences aynasından geri yüklenmiyor | kaynak/dosya üzerinde statik |
| `hata_raporu` | N113: otomatik hata raporu (çevrimdışı kuyruk) | kaynak/dosya üzerinde statik |
| `kale_uyarisi` | T25: kale tehlike sesi hiç çalmıyordu (maxCastleHp) | kaynak/dosya üzerinde statik |
| `kale_uyarisi_2` | Tanımsız alan adı | kaynak/dosya üzerinde statik |
| `boss_cubugu_sizinti` | T19: boss çubuğu her boss için Graphics sızdırıyordu | kaynak/dosya üzerinde statik |
| `kus_tween_sizinti` | T19: kuş kanat tween'i kuş silinince kalıyordu | kaynak/dosya üzerinde statik |
| `en_tekil` | N102: İngilizcede "1 days / 1 stars" | kaynak/dosya üzerinde statik |
| `gecis_siyah` | N76: sahne geçişinde kahverengi kare | kaynak/dosya üzerinde statik |
| `ogretici_doku_bekler` | N99: öğretici kartında eksik doku (siyah kare) | kaynak/dosya üzerinde statik |
| `eksik_doku_kaydi` | N99: eksik doku kalıcı denetimi | kaynak/dosya üzerinde statik |
| `yazi_en_kucuk_boy` | N105: okuma boyunun altında yazı | kaynak/dosya üzerinde statik |
| `yazi_rol_sistemi` | N117: yazılar "yapıştırılmış" duruyordu (rol başına dolgu/kontur/gölge) | kaynak/dosya üzerinde statik |
| `cumle_ici_sayi` | N91: cümle içindeki sayı altın rakam görseliyle yazılıyordu | kaynak/dosya üzerinde statik |
| `hasar_sayisi_topla` | N94: hasar sayıları iç içe biniyordu | kaynak/dosya üzerinde statik |
| `rakam_tek_cizim` | H2: hasar rakamları her vuruşta 6 kez çiziliyordu | kaynak/dosya üzerinde statik |
| `dul_satir` | N119: son satırda tek kelime | kaynak/dosya üzerinde statik |
| `ceviri_esit` | N105/P11: İngilizce ekranda Türkçe (ya da eksik) metin | kaynak/dosya üzerinde statik |
| `emoji_yok` | N97: emoji/özel simge iOS'ta renkli kutu çıkıyor | kaynak/dosya üzerinde statik |
| `yakinda_yok` | N112: "YAKINDA" yazısı (yarım özellik) | kaynak/dosya üzerinde statik |
| `metin_kod_tutarli` | N127/T26: metinde yazıp kodda uygulanmayan etkiler | kaynak/dosya üzerinde statik |
| `dugme_F_gorsel` | N97: F() düğmeleri kodla çiziliyordu | kaynak/dosya üzerinde statik |
| `dugme_F_cizim` | F() yine graphics ile çiziyor | kaynak/dosya üzerinde statik |
| `menu_dugme_gorsel` | N88: menü düğmeleri kodla çiziliyordu | kaynak/dosya üzerinde statik |
| `muhur_gorseli` | Ödül mührü kodla çizim yerine alindi_muhru | kaynak/dosya üzerinde statik |
| `bildirim_muhru` | N88: yeni işareti tek görsel | kaynak/dosya üzerinde statik |
| `menu_ad_plakasi` | N91: ana menü adı plakasız, şövalyeye biniyordu | kaynak/dosya üzerinde statik |
| `takviye_karti` | N93: brifing takviyeleri okunmuyordu / konuşma kutusu geriliyordu | kaynak/dosya üzerinde statik |
| `bilgi_karti` | N87: kule bilgisi kodla çizilmiş kutu | kaynak/dosya üzerinde statik |
| `kimlik_plakasi` | N80/N88: kimlik kartında kodla geçiş | kaynak/dosya üzerinde statik |
| `sayfa_cevirme` | N77-3: Vakayiname sayfa geçişi kötüydü | kaynak/dosya üzerinde statik |
| `vaka_tomari` | N77-2: yeni sayfa bildirimi kaba | kaynak/dosya üzerinde statik |
| `kilit_acilis` | P6: kilit açılışı animasyonsuz | kaynak/dosya üzerinde statik |
| `ad_alani_gorsel` | N128: ad ekranında görsel yazı alanı | kaynak/dosya üzerinde statik |
| `kahraman_rozet_kilitli` | N70-B: katılmamış kahramanda seviye rozeti | kaynak/dosya üzerinde statik |
| `kodla_cizilen_yedek` | N87: görsel yoksa dikdörtgen çizen yedek dallar | kaynak/dosya üzerinde statik |
| `zorunlu_gorsel_denetimi` | N87: derle.py eksik görselde durmalı | kaynak/dosya üzerinde statik |
| `giris_odulu_kart_boyu` | Giriş Ödülü: gün yazısı altın şeride sığmıyordu (kart 1.25 büyütüldü) | kaynak/dosya üzerinde statik |
| `giris_odulu_muhur_anim` | N128: muhur_basma animasyonu bağlı değil | kaynak/dosya üzerinde statik |
| `giris_odulu_muhur_oynar` | N128: mühür basma videosu oynatılmıyor | kaynak/dosya üzerinde statik |
| `giris_odulu_reklamsiz` | N104: reklam gelmezse düğme sessizce ölüydü | kaynak/dosya üzerinde statik |
| `giris_odulu_ikon_dugme` | N97: "İkiye katla" simgesi emoji yerine görsel | kaynak/dosya üzerinde statik |
| `boyut_takvim_perde` | N90: Giriş Ödülü rehberin hemen ardından açılıyordu | kaynak/dosya üzerinde statik |
| `lisans_font` | T29: Crimson Text OFL bildirimi dağıtımda yoktu | kaynak/dosya üzerinde statik |
| `lisans_phaser` | T29: Phaser MIT bildirimi dağıtımda yoktu | kaynak/dosya üzerinde statik |
| `lisans_basis` | T29/A5: Basis Universal (Apache-2.0) atfı dağıtımda yoktu | kaynak/dosya üzerinde statik |
| `lisans_dagitimda` | Lisans bildirimi index.html'e girmemiş | kaynak/dosya üzerinde statik |
| `ios_hedef` | N65: iOS derleme hedefi | kaynak/dosya üzerinde statik |
| `ios_sifreleme` | N65-3: şifreleme beyanı | kaynak/dosya üzerinde statik |
| `ios_uiscene` | N67: iOS 27 açılışta çöküyordu (UIScene) | kaynak/dosya üzerinde statik |
| `ios_privacy` | T20: PrivacyInfo.xcprivacy derlemeye girmiyor | kaynak/dosya üzerinde statik |
| `sw_capacitor` | N52: uygulama kabuğunda servis çalışanı kaydediliyordu | kaynak/dosya üzerinde statik |
| `siyah_acilis` | N69: uygulamada açılış zemini siyah | kaynak/dosya üzerinde statik |
| `derleme_guncel` | Birleştirmede index.html eski kalır: kaynaktaki düzeltme oyuna gitmez | kaynak/dosya üzerinde statik |
| `eksik_dosya` | Koddaki görsel/ses yolu dosyasız (eksik doku, sessiz an) | kaynak/dosya üzerinde statik |
| `paket_kullanilan` | Mağaza paketinde savaş haritasının dosyası eksik kalır | kaynak/dosya üzerinde statik |
| `sahne_temiz` | Yarım bırakılan savaştan yeni savaşa eski ipucu, duyuru sırası veya eski eşya gücü taşınır | kaynak/dosya üzerinde statik |
| `ses_kahraman` | N106/N108: kahraman yetenek sesleri ve İngilizce replikler eksikti | kaynak/dosya üzerinde statik |
| `ses_lisansli` | T29: ticari kaydı olmayan ses dosyası | kaynak/dosya üzerinde statik |
| `efekt_sayfalari` | N128: efekt sayfası eski/küçük kalırsa kareler kayar | kaynak/dosya üzerinde statik |
| `gizlilik_destek` | N60: destek adresi gizlilik sayfasında yok | kaynak/dosya üzerinde statik |
| `uzaklasma` | N73-2: savaşta iki parmakla uzaklaşılamıyordu | kaynak/dosya üzerinde statik |
| `boru_menu_gizli` | Dalga borusu açık kule menüsünün düğmelerini örtüyordu | kaynak/dosya üzerinde statik |
| `fuzyon_kilidi` | Birleşme sırasında ikinci füzyon/satış oyunu çökertiyordu | dosya/tanım parmak izi (`gerileme_kilit.json`) |
| `brf_zemin_cerceve` | N93: pencere zemini çerçeveye taşıyordu | kaynak/dosya üzerinde statik |
| `uygulama_siyah_video` | N69: uygulamada video sessiz / açılışta siyah dışında görüntü | kaynak/dosya üzerinde statik |
| `destek_dugmesi` | N60/N62: destek e-postası / geri bildirim | kaynak/dosya üzerinde statik |
| `gorsel_kilidi` | N128/N129: yenilenen görsel (zafer sayfaları, ulu kurt, Paket 10) eski hâline döndü | dosya/tanım parmak izi (`gerileme_kilit.json`) |
| `anim_tanim_kilidi` | N128/N129: kare boyu / ayak hizası eski değere dönerse figür sıçrar | dosya/tanım parmak izi (`gerileme_kilit.json`) |
| `t_acilis` | Açılışta hata paneli / eksik doku | headless oyunda davranışı ölçer |
| `t_yazi_boyu` | N105: pencerelerde 39 punto altı yazı | headless oyunda davranışı ölçer |
| `t_titreme` | N100: pencere açılış titremesi | headless oyunda davranışı ölçer |
| `t_hiza` | Yan yana yazılar farklı yükseklikte / boyda (28 Ara, kullanıcı) | tarayıcı: 8 pencerede taban çizgisi ve satır boyu ölçümü |
| `t_tween_sizinti` | Kapanan pencerede döngülü tween birikmesi | headless oyunda davranışı ölçer |
| `t_doku_birakma` | Solan pencerenin dokusu erken bırakılıyor | headless oyunda davranışı ölçer |
| `t_brifing_tween` | Brifing kapanırken hedefsiz tween hatası | headless oyunda davranışı ölçer |
| `t_takvim_kart` | Giriş Ödülü kart boyu / gün yazısı şeritte | headless oyunda davranışı ölçer |
| `t_muhur_basma` | Giriş Ödülü mühür basma animasyonu | headless oyunda davranışı ölçer |
| `t_geri_tusu` | Android geri tuşu pencereyi kapatmıyor | headless oyunda davranışı ölçer |
| `t_eksik_doku` | Pencerelerde eksik doku / HATA paneli | headless oyunda davranışı ölçer |
| `t_ogretici_kart` | N99: öğretici kartında siyah kare | headless oyunda davranışı ölçer |
| `yuva_belirgin` | N153-a: boş taş yuvalar yalnız kurulabilirken belirgin (altın yeterli/yuva seçili; öğretici ayrı) | kaynak imzası |
| `hud_kale_serbest` | N153-b: hız/duraklat düğmeleri kalenin üstüne binmez (sol kümede) | kaynak imzası |
| `dalga_dugme_anlam` | N153-c: dalga sürerken düğme "Sonraki dalgayı çağır +altın" | kaynak imzası |
| `can_bari_okunur` | N153-d: düşman can çubuğu 12 px / 90 birim | kaynak imzası |
| `harita_kesik_dugum` | N153-e: dinlenen haritada kesik düğme yok | kaynak imzası |
| `cag_plakali` | N153-f: "3. ÇAĞ" plakalı | kaynak imzası |
| `siradaki_belirgin` | N153-g: sıradaki bölüm nabız, geçilen yol sakin | kaynak imzası |
| `zafer_duzen` | N153-h..l: zafer ekranı düzeni | kaynak imzası |
| `t_anlasilirlik_harita` | N153-e/g ilk kez oynayan: kesik düğme, sıradaki bölüm nabzı | headless oyunda davranışı ölçer (araclar/ilk_kez_oynayan.py) |
| `t_anlasilirlik_savas` | N153-a/c ilk kez oynayan: yuva belirgin/sönük oranı ≥1.8, dalga düğmesi/sayaç durumu | headless oyunda davranışı ölçer (araclar/ilk_kez_oynayan.py) |
## Geri alma denemesi (21 Ara)
Düzeltme geçici olarak geri alınıp kontrolün kırmızı yandığı görülenler: brifing hedefsiz tween, solarakSil iç tween, doku bırakma (260 ms ve destroy satırı), Giriş Ödülü kart boyu, muhur_basma, yazı 39 tabanı, lisans bildirimi, pencere açılış sıçraması (Back.Out) ve sığdırma kilidi, geri tuşu, kale uyarısı, emoji, dikdörtgen yedek, öğretici `dokuHazir`, görsel kilidi (eski logo), derleme güncelliği. Kalan kontroller tek tek geri alınıp denenmedi.
`t_ogretici_kart` `await dokuHazir` geri alınınca yanmadı (C() güvenlik ağı dokuyu yine yüklüyor); o düzeltmeyi statik `ogretici_doku_bekler` kilitliyor.

## N notları
N70: yazi_en_kucuk_boy, pencere_tek_hareket, kahraman_rozet_kilitli. N71/N93: takviye_karti, brf_zemin_cerceve. N72: ses_resume_reddi. N73: uzaklasma. N75: kısmen (bildirim_pencere_bekler). N76: gecis_siyah. N77: rehber_vaka_tek, sayfa_cevirme, vaka_tomari. N79: rehber_tek_sira. N84: dongu_bekcisi, isaretci_sifirla. N87: kodla_cizilen_yedek, zorunlu_gorsel_denetimi. N88: menu_dugme_gorsel, bildirim_muhru, kimlik_plakasi. N90: boyut_takvim_perde, bildirim_pencere_bekler. N91: cumle_ici_sayi, menu_ad_plakasi. N94: hasar_sayisi_topla. N97: dugme_F_*, emoji_yok, giris_odulu_ikon_dugme. N99: ogretici_doku_bekler, eksik_doku_kaydi, t_ogretici_kart. N100: pencere_*, t_titreme. N102: geri_*, gunluk_odul_saat, en_tekil. N104: giris_odulu_*. N105/N117: yazi_*. N106-N109: ses_kahraman, eksik_dosya, ses_lisansli. N112: yakinda_yok. N113/N114: hata_raporu, kayit_aynasi. N127: metin_kod_tutarli. N128: gorsel_kilidi, anim_tanim_kilidi, efekt_sayfalari, ad_alani_gorsel, giris_odulu_muhur_*. N129: gorsel_kilidi, anim_tanim_kilidi.

## Kontrol YAZILAMAYAN ya da yazılmayan
- Göz hükmü isteyenler: sanat tutarlılığı, despill/pembe hale, derinlik, "yama gibi" duruş (P1 geneli), P10 glitch görünümü, yerleşim zevki (N71, N93, N112 ekran retleri), animasyon kalitesi ve kesik kareler (N126).
- Cihaz/hesap isteyenler: iOS/Android gerçek derleme, ses oturumu kesintisi, titreşim, Sentry panosuna olayın düşmesi (N114/N115), satın alma/reklam, gerçek telefonda açılış videosu (N69).
- Gerçek zamanlı his: sesin vuruş anına denk gelmesi (N109), ses yüksekliği (loudnorm, N107), kare hızı/bellek hedefleri (N85; ayrı araçlar var).
- Bu betikte olmayıp geçidin başka yerinde olanlar: taşma/binişme/kontrast (`kalite_gecidi.py`), cam oturması (`cam_uret.denetle`), yuva kuralı.
- Süreç kuralları (N92, N96, N101, N110, N111, N116, N118, N123, N131): kod kusuru değil.
- Henüz kontrolü olmayan kod düzeltmeleri: N74 kule zemine oturma değerleri (Simyacı/Balista originleri), N75 sandık üstü yazı, N83 küçük ekran taramasında düzeltilen tekil hizalamalar, N92/N94/N95 tekil yerleşim düzeltmeleri, N118-B rozet/hap görselleri, N119-N122 cam kapsamı (yalnız cam oturması), N124 tekil taşmalar.

## N131: yazılı kurallardan gelen kontroller

Kural -> kontrol eşlemesi: `notlar/inceleme/testsiz_kurallar.md`.

| kontrol | kural | nasıl yakalar |
|---|---|---|
| `kod_cizimi_graphics` | Kural 5: kodla yeni çizim (graphics) eklendi | statik (N131 kural kontrolü) |
| `kod_cizimi_sekil` | Kural 5: kodla yeni şekil (rectangle/circle/...) eklendi | statik (N131 kural kontrolü) |
| `kod_cizimi_zemin` | Kural 5: düz renk zeminli yazı etiketi | statik (N131 kural kontrolü) |
| `buyuk_harf_yerelsiz` | T21/N83: yerelsiz toUpperCase (i → I, İ kaybolur) | statik (N131 kural kontrolü) |
| `sayi_cihaz_yereli` | T21: sayı biçimi oyunun diline değil cihaza bağlı | statik (N131 kural kontrolü) |
| `sayi_binlik` | N105: binlik ayırıcı TR "." EN "," | statik (N131 kural kontrolü) |
| `yazi_cozunurluk` | N117: yazı dokusu cihaz piksel oranında üretilmiyor (bulanık) | statik (N131 kural kontrolü) |
| `tekrar_dene_yok` | P8: oyuncuya "Tekrar dene" ekranı | statik (N131 kural kontrolü) |
| `dugme_tepkisi` | P9/O3: düğme dokununca basılma ve ses vermiyor | statik (N131 kural kontrolü) |
| `dugme_tepkisi_menu` | P9/O3: menü düğmesi tepkisiz | statik (N131 kural kontrolü) |
| `emoji_kodda_yok` | N97/P1: sözlük dışında, koddaki bir metinde emoji/özel simge | statik (N131 kural kontrolü) |
| `ses_cagri_dosyali` | N106: kodda çağrılan sesin dosyası yok (sessiz an) | statik (N131 kural kontrolü) |
| `metin_mantik` | N127/T26: ekrandaki sayı/vaat koddaki değerle tutmuyor (araclar/metin_mantik.py, node ister) | statik (N131 kural kontrolü) |
| `tablolar_gecerli` | A1: yazı rolleri / süsleme / malzeme / hareket / terim tabloları şemaya ya da birbirine uymuyor (araclar/tablolar.py) | kaynak/dosya üzerinde statik |
| `envanter_eksilmez` | Kural 1/4a: eski sürümde olan efekt, görsel ya da ses yenisinde yok | statik (N131 kural kontrolü) |
| `zemin_kucultme_sinirli` | N152-4: kule/yuva zemini komşuya değmesin diye %15'ten fazla küçültülmez; çakışma yuva aralığıyla çözülür | statik (N152) |
| `denge_zor_kilidi` | Dokunulmayacaklar: bölüm zorluk (zor) değerleri değişti | statik (N131 kural kontrolü) |
| `kayit_anahtari` | Dokunulmayacaklar: kayıt anahtarı/biçimi değişirse eski ilerleme kaybolur | statik (N131 kural kontrolü) |
| `cam_kapsami` | N122: cam parşömen/kurdele/madalyon/mühür gibi malzemeye uygulanmış | statik (N131 kural kontrolü) |
| `gecis_reklami_yok` | N141: geçiş reklamı kodu/birimi geri gelmemeli | kaynak/dosya üzerinde statik |
| `habercisiz_testleri` | N141: sahipken anında ödül, sandıkta günlük sınır | birim testi |
| `reklam_izin_sirasi` | N58: önce AB onay formu, sonra iOS izleme izni; reddedilirse kişiselleştirilmemiş | statik (N131 kural kontrolü) |
| `puan_penceresi` | N62: puanlama en çok 3 kez, 30 gün arayla, ilk oturumda değil | statik (N131 kural kontrolü) |
| `magaza_sartlari` | N58: olasılıklar, geri yükleme, koşullar ve gizlilik bağlantısı (Apple) | statik (N131 kural kontrolü) |
| `demo_uygulamada_yok` | N118/N103: "Demo: örnek fiyatlar" gerçek uygulamada görünüyor | statik (N131 kural kontrolü) |
| `dsn_kodda_yok` | N113: Sentry DSN koda gömülmüş | statik (N131 kural kontrolü) |
| `rapor_anonim` | N113: hata raporunda IP/konum çıkarımı açık | statik (N131 kural kontrolü) |
| `rapor_replay_yok` | N113: oturum tekrarı (replay) eklendi | statik (N131 kural kontrolü) |
| `eklenti_surumu_sabit` | N58: mağaza/reklam eklentisi sürümü sabit değil (^ ya da ~) | statik (N131 kural kontrolü) |
| `ios_xcode_sabit` | N65: xcode "latest" bırakılmış | statik (N131 kural kontrolü) |
| `ios_testflight_bekleme` | N66: submit_to_testflight false olmalı | statik (N131 kural kontrolü) |
| `acilis_zemini_native` | N69: iOS/Android açılış görseli siyah değil | statik (N131 kural kontrolü) |
| `akis_magaza_sikistir_yok` | N54: magaza_sikistir.py (kalite kaybı) bir iş akışında çağrılıyor | statik (N131 kural kontrolü) |
| `gerileme_listesi_tam` | N130-A: kontrolün notlar/inceleme/gerileme.md satırı yok | statik (N131 kural kontrolü) |
| `yuva_gecitte` | N130-B: yuva kuralı geçitten düşmüş | statik (N131 kural kontrolü) |
| `gecit_cozunurluk` | N130-C: geçit görüntüsü cihaz çözünürlüğünde değil | statik (N131 kural kontrolü) |
| `test_uc_hata` | N53: test pageerror yanında oyunun HATA panelini de saymalı | statik (N131 kural kontrolü) |
| `bagimsiz_goz_sarti` | N131/N132: kalibrasyonsuz ve bağımsız rapor olmadan "GEÇİT TEMİZ" yazılmış | statik (N131 kural kontrolü) |
| `brf_tam_boy` | Brifing küçültülüyordu (0,92) | kaynak/dosya üzerinde statik |
| `brf_komutan_ad_arasi` | Komutan adları bitişik | kaynak/dosya üzerinde statik |
| `halka_menu_hud` | Kule menüsü HUD altında, düz bağlantı çizgisi | kaynak/dosya üzerinde statik |
| `harita_disi_dikissiz` | Harita dışı karartmasında dikiş şeritleri; N177: tablo kamerasında aynalı/gradyan dolgu geri gelmemeli | kaynak/dosya üzerinde statik |
| `duz_ara_zemin` (N183) | Savaş haritasında geçici düz kenar-renk ara zemini oyuncuya gider; karşı ölçü: tablo/alan verisinden setupCamera'nın aynasıyla 4 ekran sınıfında yan şerit hesabı (`harita_genislet.py --durum`); BEKLEYEN 'B bekleniyor'; `--dagitim` / `HK_DAGITIM=1` ve `www_hazirla.js` kapısı KIRMIZI; hesap oyun içi ölçümle (zoom_olcum.py) doğrulandı, 21:9 yalnız uyarı | kaynak/dosya üzerinde statik |
| `ara_zemin_durumu_guncel` (N183) | `araclar/ara_zemin_durumu.json` (mağaza paketi kapısı) eski kalırsa kapı yanlış geçer; karşı ölçü: dosya == hesap | kaynak/dosya üzerinde statik |
| `harita_genislet_sentetik` (N183) | Birleştirme betiği orta alanı bozar ya da dikiş bırakır; karşı ölçü: sentetik orijinal+yeni görselle orta alan piksel piksel aynı, dikiş basamağı < 2/255; gerçek model çıktısı ve göz: 11c görselleri gelince | kaynak/dosya üzerinde statik |
| `titresim_anahtari_kodda` (N177) | Titreşim anahtarı: We() kapalıyken çıkmazsa ya da düğme kaydetmezse kapatma çalışmaz; karşı ölçü: kod imzaları (Ayarlar düğmesi etiketi `settings.haptik`); gerçek titreşim cihaz | kaynak/dosya üzerinde statik |
| `tarayici_hissi_css` (N177) | Sablondan overscroll/touch-callout/user-drag/tap-highlight/user-select/touch-action/user-scalable/gesturestart/contextmenu biri düşerse oyun tarayıcı gibi hissettirir; karşı ölçü: kaynak imzası | kaynak/dosya üzerinde statik |
| `t_tarayici_hissi` (N177) | Aynı maddelerin computed style + contextmenu olayı ölçümü; iOS Safari'nin gerçek jest davranışı ve lastik kayma cihazda doğrulanır | davranış (tarayıcı) |
| `zoom_uclari_kod` (N177) | Pinch sınırları: en uzak = `kaplaZoom` (harita ekranı doldurur), en yakın = doku 1:1 (`maxZoom = max(z0, bire)`), yakın uçta lastik + geri oturma, ara zemin düz renk; karşı ölçü: kod imzaları | kaynak/dosya üzerinde statik |
| `t_zoom_uclari` (N177) | En uzakta harita dışı piksel > 0 ve ara zemin yok; kapla sınırında dış şerit; en yakın ölçek > doku 1:1; karşı ölçü: headless Chrome 932x430@3, bölüm 1/14/28 (`araclar/zoom_olcum.py` OLC); diğer ekran oranları ve KTX2 cihaz dokusu: `zoom_olcum.py` elle / cihaz | davranış (tarayıcı) |
| `bilgi_karti_kapat` | Bilgi kartında kapatma yok | kaynak/dosya üzerinde statik |
| `kd_son_sans` | §12: "son şans" baskısı | kaynak/dosya üzerinde statik |
| `kd_cift_birim` | §12: çift para birimi | kaynak/dosya üzerinde statik |
| `kd_sans_kutusu` | §12: şans kutusu | kaynak/dosya üzerinde statik |
| `kd_sahte_sayim` | §12: sahte geri sayım | kaynak/dosya üzerinde statik |
| `kd_sezon_testleri` | §12: gerçek sayaç, şanssız ödül (birim testi) | kaynak/dosya üzerinde statik |
| `kd_sezon_kapali` | N138: sezon mantığı oyuncuya kapalı | kaynak/dosya üzerinde statik |
| `gelir_kurallari` | N142: teklif süresi/tek gösterim, son direniş sıralama modlarında kapalı, uzak ayar ağsız | `node --test araclar/gelir_testi.js` |
| `kozmetik_kurallari` | N143: kozmetik sahipliği, güç yalnız seferde ve en çok %8, oyuncuya kapalı | `node --test araclar/kozmetik_testi.js` |
| `t_kozmetik_guc` | N143: rekabette kozmetikli/kozmetiksiz aynı tohumla birebir aynı; seferde artış %8 içinde | tarayıcı |
| `hanedan_rutbesi` | N142-8: rütbe yalnız statü, güç vermez, oyuncuya kapalı | `node --test araclar/rutbe_testi.js` |
| `yorum_nobeti` | N142-7: şikâyet başlığı sayımı ve artış uyarısı | `python araclar/yorum_testi.py` |
| `yazilmis_rakip` | N140: oyuncu geçmişine bağlı düşman (ezeli/kin) geri gelmesin | birim testi |
| `kd_sezon_adi` | N140: sezon kartı adı Sefer Sancağı | kaynak/dosya üzerinde statik |
| `t2_zafer_cozunurluk` | Zafer figürü video çözünürlüğünün yarısında kesilmişti (bulanık) | kaynak/dosya üzerinde statik |
| `t2_onerilen_portre` | ÖNERİLEN etiketli portre soluk kalıyordu | kaynak/dosya üzerinde statik |
| `t2_canta_yuva` | Çanta yuvaları düz kod kutusuydu | kaynak/dosya üzerinde statik |
| `t2_ondalik` | Atış süresi noktalı yazılıyordu; halka bilgisi ile kart farklı birimdeydi | kaynak/dosya üzerinde statik |
| `t2_kule_adi` | Kule adı haritada çıplak ve iki kez yazılıyordu | kaynak/dosya üzerinde statik |
| `t2_bilgi_onizleme` | Bilgi kartının altından dalga simgeleri sızıyordu | kaynak/dosya üzerinde statik |
| `t2_sutun` | Günün Savaşı plakası sağ kenara dayanıyordu | kaynak/dosya üzerinde statik |
| `t2_brifing` | Zorluk madalyonları ve dalga plakası sıkışık/okunmuyordu | kaynak/dosya üzerinde statik |
| `t2_kahraman` | Çanta düğmesi çerçeveye biniyor, seçili olmayanlar kilitli gibi karanlıktı | kaynak/dosya üzerinde statik |
| `t2_kartlar` | Etkinlik/mağaza kartları düz kod dikdörtgeniydi | kaynak/dosya üzerinde statik |
| `t2_emanet_plaka` | Kilitli emanet kartının alt plakası boştu | kaynak/dosya üzerinde statik |
| `t2_yeni_dusman` | Başlık ve ad farklı taban çizgisindeydi | kaynak/dosya üzerinde statik |
| `t2_zafer_bosluk` | Deneyim çubuğu SONRAKİ tacına değiyordu | kaynak/dosya üzerinde statik |
| `t2_kitap` | Kitap ekranının yanlarında yarım harita görünüyordu | kaynak/dosya üzerinde statik |
| `t2_dalga_sayac` | Dalga sayacı plakasızdı | kaynak/dosya üzerinde statik |
| `t2_anahtar_artik` | Aç/kapa anahtarının yanında kesim artığı (eski KTX2 geri dönmesin) | kaynak/dosya üzerinde statik |
| `t2_sutun_nabiz` | Sağ sütun nabzı alt çubuğa biniyordu | kaynak/dosya üzerinde statik |
| `t2_sutun_nabiz_eski` | Sağ sütun nabzı mutlak ölçekle büyüyor | kaynak/dosya üzerinde statik |
| `t2_bulut_dikisi` | Kenar bulut şeridinde dikdörtgen yamalar (dikiş) | kaynak/dosya üzerinde statik |
| `t2_dalga_dugmesi` | Geri sayımlı dalga düğmesi ekrandan taşıyordu, birim "Sn" | kaynak/dosya üzerinde statik |
| `t2_konusma_oku` | Konuşma devam oku çerçevenin iç kenarına biniyordu | kaynak/dosya üzerinde statik |
| `t2_baslik_tac` | Madalyon taçları brifing başlığına biniyordu | kaynak/dosya üzerinde statik |
| `t2_elmas_boslugu` | Elmas sayısı Takviyeler plakasına yapışıktı | kaynak/dosya üzerinde statik |
| `t2_yildiz_yuva` | Kazanılan yıldız boş yuvadan ayırt edilmiyordu | kaynak/dosya üzerinde statik |
| `t2_soluk_yazi` | Boş rün yuvası ve kademe yazısı soluktu | kaynak/dosya üzerinde statik |
| `t2_ayricalik_karti` | Ayrıcalık kartında başlık ve görsel çerçeve pervazına biniyordu | kaynak/dosya üzerinde statik |
| `t2_gecit_ortu` | Geçitte örtü açık kalıyordu | kaynak/dosya üzerinde statik |
| `t3b_krem_govde` | Krem gövde yazısı altın sanılıyordu | kaynak/dosya üzerinde statik |
| `t3b_cok_satir_duz` | Paragrafa renk gradyanı biniyordu | kaynak/dosya üzerinde statik |
| `t3b_dugme_kontur` | Düğme etiketinde tek tip kalın kontur | kaynak/dosya üzerinde statik |
| `t3b_dugme_orta` | Küçük düğmede yazı altta | kaynak/dosya üzerinde statik |
| `t3b_dalga_onizleme` | Dalga önizleme kart altından taşıyordu | kaynak/dosya üzerinde statik |
| `t3b_boru_yeri` | Boru yapıların üstüne biniyordu | kaynak/dosya üzerinde statik |
| `t3b_boru_perde` | Boru karartmanın üstünde kalıyordu | kaynak/dosya üzerinde statik |
| `t3b_kodla_bayrak` | Kodla çizilmiş giriş bayrağı | kaynak/dosya üzerinde statik |
| `t3b_kodla_iz` | Kodla çizilmiş menü izi | kaynak/dosya üzerinde statik |
| `t3b_bilgi_menzil` | Seçili yapı vurgulanmıyordu | kaynak/dosya üzerinde statik |
| `t3b_kur_fiyat` | Onayda fiyat kayboluyordu | kaynak/dosya üzerinde statik |
| `t3b_mini_plaka` | Mini oyun yazıları plakasız, yönergesiz | kaynak/dosya üzerinde statik |
| `t3b_yildiz_nedeni` | Boş yıldız yuvasının nedeni yazmıyordu | kaynak/dosya üzerinde statik |
| `t3b_zirh_onerisi` | Zırh önerisinde Balista yoktu | kaynak/dosya üzerinde statik |
| `t3_rozet_kilit` | Açık bölüm rozetlerinde rakamın üstünde asma kilit vardı | kaynak/dosya üzerinde statik |
| `t3_bulut_gizlenmez` | Pencere açılınca kenar bulutları gizlenip harita katmanları dikdörtgen dikiş olarak açılıyordu | kaynak/dosya üzerinde statik |
| `t3_pencere_golgesi` | Pencere altında/sağında düz karartma dikdörtgeni taşıyordu | kaynak/dosya üzerinde statik |
| `t3_magaza_sekme` | Mağazada seçili sekme ayırt edilmiyordu | kaynak/dosya üzerinde statik |
| `t3_konusma_ok` | Konuşma devam oku metnin son harflerine biniyordu | kaynak/dosya üzerinde statik |
| `t3_takvim_al` | Giriş ödülünde "Al" pasif gri düğmeydi | kaynak/dosya üzerinde statik |
| `t3_ayarlar_duzen` | Ayarlar düğme süsleri birbirine ve pencereye biniyordu | kaynak/dosya üzerinde statik |
| `t3_etkinlik_dugme` | "Başla/Oyna" düğmeleri kart çerçevesine biniyordu | kaynak/dosya üzerinde statik |
| `t3_canta_muhur` | Çantada "yeni" mührü boş kırmızı daireydi | kaynak/dosya üzerinde statik |
| `t3_guc_ayrac` | Seçili unvan plakası üstündeki ayıracı kesiyordu | kaynak/dosya üzerinde statik |
| `t3_run_sec_bilgi` | Rün seçiminde rakamın anlamı ve etki yazmıyordu | kaynak/dosya üzerinde statik |
| `t3_brifing_soz` | Komutan sözünde "·" satır başında kalıyor, italik tırnak kesiliyordu | kaynak/dosya üzerinde statik |
| `t3_onerilen_plaka` | "ÖNERİLEN" alttaki seçili kahraman adıyla karışıyordu | kaynak/dosya üzerinde statik |
| `t3_kus_lekesi` | Haritadaki kuş sürüsü mor haleli leke gibi duruyordu | kaynak/dosya üzerinde statik |
| `t3_demirci_unvan` | Thorgar kartında öteki kahramanlar gibi "ustası" yoktu | kaynak/dosya üzerinde statik |
| `sahte_profil_yasagi` | N144: gerçek oyuncu gibi görünen sahte sıralama / lig / ittifak kaydı | kaynak/dosya üzerinde statik |
| `gorsel_kilidi` (N146a) | Kurt ölümünde figür ~%18 küçülüyor, renk soluyordu | md5 |
| `gorsel_kilidi` (N146b) | Goblin şefi ölümü yürümeden önden duruşa sıçrıyordu | md5 |
| `gorsel_kilidi` (N146c) | İskar ölüm sonunda figür %8 büyüyordu, tepede artık noktalar | md5 |
| `gorsel_kilidi` (N146d) | Gargoyle heykeli tek karede yok oluyordu | md5 |
| `gorsel_kilidi` (N146e) | Kemik Kralı yeteneği mavi alev kalıntısıyla bitiyordu | md5 |
| `gorsel_kilidi` (N146f) | Garrik saldırı 9/12: bacak üstünde gri kılıç izi | md5 |
| `kirp_ktx` | yalniz KTX2 sayfanin kare yerlesimi kaydi silinmis: animasyonlar yanlis dilimlenir (ikinci sopa/pelerin parcasi) | kaynak/dosya üzerinde statik |
| `can_bari_tepede` | Can bari sabit yukseklikteydi: Garrik ve askerlerde kafayi ortuyordu; bar artik figurun cizili boyunun ustunde | kaynak/dosya üzerinde statik |
| `can_bari_sabit_boy` | Ayni kusur: s.y eksi elle yazilmis sayi geri donmesin | kaynak/dosya üzerinde statik |

## ANAYASA kapsam kontrolleri (A0, 22 Ara)

Kaynak: `notlar/inceleme/anayasa_kapsam.md`. Hepsi statik (tarayıcısız). `BEKLEYEN` listesindeki kontroller bugün gerçekten karşılanmayan maddelerdir: sorun varken kırmızı yanmaz; madde karşılanınca satırı listeden silinmezse kırmızı yanar. Liste artamaz (`bekleyen_tavan`), hedef 0. Mandal kontrollerinin tavanı bugünkü sayıdır, artamaz; azalınca kontrol tavanı indirmeyi söyler.

| kontrol | kusur / madde | nasıl yakalar | neyi bozabilir / karşı ölçü |
|---|---|---|---|
| `bekleyen_tavan` | §0.3: bekleyen madde artamaz | `BEKLEYEN` uzunluğu `BEKLEYEN_TAVAN` ile eşit olmalı | Yeni açığı "bekleyen" diye gizlemek: ekleme tavanı aştığı için kırmızı; tavanı elle yükseltmek diff'te görünür ve DEĞİŞİKLİK KAYDI ister |
| `a1_yazi_rolleri` | S2/A1: yazı rolleri tablosu | `araclar/yazi_rolleri.json` var ve geçerli JSON | Boş/bozuk dosya: yalnız ayrıştırma bakılır, içerik doğruluğu A1 göz turu |
| `a1_susleme_seviyeleri` | A1: süsleme seviyeleri tablosu | `araclar/susleme_seviyeleri.json` var ve geçerli | Aynı: içerik göz |
| `a1_malzemeler` | A1/S4: malzeme tablosu | `araclar/malzemeler.json` var ve geçerli | Aynı: içerik göz |
| `a1_hareket` | S3: hareket dili süre tablosu | `araclar/hareket.json` var ve geçerli | Tablo var ama kod kullanmıyor: hareket kodu bağlantısı A3 grup turunda |
| `a1_terimler` | H3: terim sözlüğü | `araclar/terimler.json` var ve geçerli | Eş anlamlı taraması sözlük gelince yazılır; o zamana dek yalnız varlık |
| `a1_dunya_kitabi` | H1/H2: dünya kitabı | `notlar/tasarim/dunya_kitabi.md` var, ≥200 bayt | İçerik boş laf olabilir: göz (O8) |
| `a1_ilk10dk` | G1: ilk 10 dakika senaryosu | `notlar/tasarim/ilk10dk.md` var, ≥200 bayt | Senaryo ile oyunun gerçeği ayrışabilir: O1/O2 göz turu |
| `a1_ekonomi_tablosu` | G3: ekonomi tablosu | `notlar/tasarim/ekonomi_tablosu.md` var, ≥200 bayt | Tablo koddan sapabilir: `araclar/ekonomi_denetimi.py` ile karşılaştırma (geçide bağlı değil) |
| `a1_rol_ailesi` | S2: en çok 4 rol ailesi | `yazi_rolleri.json` içindeki `aile` değerleri 1..4 | Dosya `aile` alanı olmadan yazılırsa kırmızı (alan adı sözleşmedir) |
| `a2_paket11_listesi` | A2: Paket 11 ana listesi | `notlar/inceleme/paket11/liste.md` var, ≥200 bayt | Liste eksik olabilir: inceleyen A2 onayı |
| `a4_yeni_baslayan_bot` | G2: ikinci bot | `araclar/bot_yeni_baslayan.py` var | Yalnız varlık; zorluk bandı sonucu A4 ölçümü |
| `s4_ses_en_cok_3` | S4/T27: aynı sesten ≤3 örnek (bugün 5, bekleyen A4) | `V()` varsayılan `maxLive` ve her `maxLive:` ≤3 | Sınırı düşürmek bazı ses çağrılarını sessizleştirir: ses geçişinde (A4) kulakla dinleme |
| `a5_kullanim_kosullari` | Bölüm 7/11: Kullanım Koşulları sayfası | `kosullar.html` var | Sayfa var ama oyundan bağlı değil: `magaza_sartlari` bağlantıyı ayrıca arar |
| `a5_uyum_listesi` | Bölüm 9: mağaza uyum listesi | `magaza/uyum_listesi.md` var, ≥200 bayt | Maddelerin işaretli olması insan |
| `a5_marka` | Bölüm 11: marka araması | `magaza/marka.md` var, ≥200 bayt | Sonucun doğruluğu insan |
| `a5_lisanslar` | Bölüm 11: lisans kaynakları | `lisanslar.md` var, ≥200 bayt | Her kaynağın listede olması: `lisans_font`, `ses_lisansli` ile birlikte |
| `h2_ad_politikasi` | H2: lakap/yer adı çevrilir (mandal, tavan 0: N171 Kol B ile 10 satır giderildi) | `$t` içinde "Redclaw", `Ls` içinde "Kızıl Pençe" sayısı 0'dan fazla olamaz | Kişi adı (Garrik) yanlışlıkla çevrilmez; yalnız bu iki sözcüğe bakar, geri kalanı `ad_tutarliligi` |
| `ad_tutarliligi` | H2: ad tablosu (dünya kitabı §6, kullanıcı onaylı): TR metinde EN lakap/yer adı (Redclaw, Ironshield, Ravenseye, Anvilfist, Sir, Misty/Swamp/Marsh, Fortress/Keep, Raven Pass...), EN metinde TR lakap (Kızıl, Pençe, Demirkalkan, Kuzgungöz, Örsyumruk, Sör), "Kuzgunların Geçidi", "I./II./III. Çağ", Kızıl Pençe + ek, yer adı başında "The", abonelik adında "Aylık Mühür/Monthly Seal/Mühür etkin/Seal active" (ad "Hanedan Üyeliği/Dynasty Membership"; `magaza/*.md` de taranır; ürün kimliği muhur serbest), harf arası düz kesme ' ve izinli ad tablosundan (stage/vaka/donus/hero/speaker/enemy/map.eraLocked) sapma yok; `hikaye32.py` (hy/olay/vaka kaynağı), `vakayiname.js`, `sunucu/functions/cekirdek/dunya.js` aynı kurallarla taranır | Meşru kullanım (EN replikte "keep" fiili, "Kuzey Kalesi" gibi başka bir ad) yanlış alarm verir: yasak desenler yalnız büyük harfli özel ad kalıplarına ve tam sözcüğe bakar; yeni yer adı eklenince tabloya (AD_IZINLI) eklenmeli, yoksa tutarlılık denetlenmez; EN "Keep" ortak ad olarak serbest | Tek yönlü: yeni yazılan satırda eski ad geri gelirse yakalar, ama yeni bir yer adının ÇEVİRİSİNİ seçmez; sesli satırlarda (ses/) ad geçip geçmediğini bakmaz: `notlar/inceleme/yeniden_seslendirme.md` elle tutulur |
| `h7_ton` | H7: kanlı şiddet/argo yok (mandal, bugün 1 satır: "kana bulanacak") | TR/EN tablolarda yasak sözcük kalıbı sayısı tavandan fazla olamaz | Meşru kullanım ("kan" geçen masum cümle) yanlış alarm verir: kalıp dar tutuldu, yanlış alarmda kalıp daraltılır |
| `b7_sabit_fiyat_yok` | Bölüm 7: sabit fiyat yazısı yok | Metin tablolarında para birimi+rakam kalıbı sayısı tavan (0) | Sahte tutarlar ("1000 altın") para birimi sayılmaz; yalnız ₺ $ € £ TL USD EUR |
| `b7_sans_kutusu_yok` | Bölüm 7: şans kutusu yok | gacha, lootbox, mystery box, sans_kutusu, gizemli sandık imzası kodda yok | Başka adlı rastgele ödül kutusu: göz (O7, O11) |
| `s2_buyuk_harf` | S2: büyük harf yalnız başlıkta (mandal, bugün 9 çağrı) | `toUpperCase`/`toLocaleUpperCase` çağrı sayısı tavan | Çağrının başlıkta olup olmadığı: göz (P5) |
| `g6_yenilgide_ilerleme` | G6: yenilgide teselli | `e.teselli = hz` ve `heroXpReward(e.victory)` imzası | Kod yeniden yazılırsa imza yanar: kontrol güncellenir; davranış kanıtı değil (`kd_son_sans` ile birlikte) |
| `g7_yerel_kayit_imzasi` | G7: yerel kayıt imzalı (bekleyen A5) | Kayıt yazımında `crypto.subtle`/özet/hmac var | İmza kırılmaz sanılabilir: istemci imzası caydırıcıdır, otorite sunucu |
| `b4_guvenli_alan` | Bölüm 4: güvenli alan | `viewport-fit=cover` ve `safe-area-inset-left/right/bottom` | Kullanımın doğru yerde olması: cihaz (T13, çentik/Dinamik Ada) |
| `b8_kurallar_istemci_yazamaz` | Bölüm 8: sunucu otoritesi | `firestore.rules` içinde istemci yazması yalnız `cihaz` ve `engelli` yollarında | Yeni yol eklenirse kırmızı; meşru yeni yazma için DEĞİŞİKLİK KAYDI + emülatör testi |
| `b8_kural_test_dosyalari` | Bölüm 8: kural/servis testleri | `sunucu/test/*` dosyaları var | Testlerin geçmesi: `npm test` sunucuda (geçide bağlı değil) |
| `b8_sohbet_sunucu` | Bölüm 8 (Apple 1.2/Play UGC) | Sunucu sohbetinde küfür filtresi, şikâyet, engelle; hesap silme işlevi | 24 saat işlem süresi operasyon: insan |
| `a5_hesap_silme_istemci` | Bölüm 8 (Apple 5.1.1(v)): oyun içinden hesap silme (bekleyen A5) | İstemcide silme çağrısı/düğmesi imzası | Düğme var ama sunucuya bağlı değil: sunucu testi |
| `a5_sohbet_istemci` | Bölüm 8: sohbette şikâyet/engelle arayüzü (bekleyen A5) | İstemcide şikâyet/engelle imzası | Aynı |
| `sir_yok` | Bölüm 8: sır depoya girmez | `git ls-files` metin dosyalarında özel anahtar/AIza/AKIA/sk_live/xox/ghp kalıpları; `.env`, `.p12`, `.jks`, `google-services.json` türü dosyalar | Geçmiş commit'lerdeki sırlar taranmaz (yalnız çalışma ağacı): geçmiş taraması insan |
| `a5_uzaktan_kapatma_istemci` | Bölüm 10: Remote Config ile kapatma (bekleyen A5) | İstemci uzak ayarı çekiyor (`uzakAyarUygula` çağrısı + fetch imzası) | Çevrimdışı varsayılan: kapalı anahtarlar varsayılan davranışla aynı kalmalı (`gelir_kurallari`) |
| `b10_uzak_anahtar_sablonu` | Bölüm 10: uzak anahtar şablonu | `remoteconfig.template.json` içinde `cevrimici_acik`, `gelir`, `icerik` | Şablonun yayınlanmış olması: insan (Firebase konsolu) |
| `a5_surum_tutarli` | Bölüm 12: tek sürüm kuralı (bekleyen A5: package 0.9.0, mağaza 1.0, ayarlar sözlüğü 0.2) | `package.json` major.minor = `MARKETING_VERSION` = `versionName` = ayarlar ekranı metni | Ayarlar metni sürümü elle yazılıdır: sürüm kodla yazdırılırsa kontrol sadeleşir |
| `b12_derleme_no` | Bölüm 12: her derleme numaralı | `codemagic.yaml` içinde `PROJECT_BUILD_NUMBER` kullanımı | Kullanımın çalışır olması: derleme çıktısı |
| `b13_titresim_ayari` | Bölüm 13: titreşim kapatılabilir (bekleyen A3) | Kodda titreşim varsa `settings.*` anahtarlarında titreşim ayarı | Ayar var, kod saymıyor: cihaz |
| `b13_dil_ayri` | Bölüm 13: dil ayrı seçilir | `settings.language` + cihaz dilinden yalnız ilk varsayılan | Cihaz dili değişince oyun dili sıfırlanır mı: cihaz |
| `a0_gecit_siniflari` | A0: geçit her sınıfta çıkış kodu 1, mandal eksiksiz | `kalite_gecidi.py` `SINIFLAR` + `mandal_asan` + `sys.exit(1)`; `araclar/gecit_mandal.json` tr/en 932x430 her sınıf tamsayı | Mandalı elle yükseltmek diff'te görünür; yükseltme DEĞİŞİKLİK KAYDI ister |
| `a0_mandal_davranisi` | A0: mandal artamaz, azalınca iner; düğme-çerçeve ve plakasız sayı ölçümleri doğru | Sentetik girdiyle `mandal_degerlendir`, `dugme_cerceve`, `plakasiz_sayi` | Gerçek oyunda ölçümün yanlış alarmı: ilk gerçek koşuda `ihlaller.json` kırpığına bakılır |
| `anayasa_kapsam_dolu` | §0.3: kapsam tablosu eksiksiz | Her madde (S1–S6, G1–G7, H1–H7, Bölüm 4,7–14) satırı var, kontrol sütunu boş değil, adı geçen kontrol/dosya var | Tablo "dolu" ama kontrol zayıf olabilir: zayıflık notu sütunu ve göz turu |

| `panel_golge_dilim` (N164) | Gölge 9 dilim çizgileri ölçüden (L225 R202 T260 B262 / 627 px) kayarsa köşe-kenar dikişi görünür; karşı ölçü: dilim çizgileri kenar profilinin sabit olduğu aralıkta, araclar/paket11a_isle.py ile aynı | kaynak/dosya üzerinde statik |
| `panel_golge_sinirsiz` (N164) | Gölge getBounds'a katılırsa pencereSigdir/tam ekran denetimi tüm pencereleri küçültür/kaydırır; karşı ölçü: gölge nesnesinde getBounds = void 0 | kaynak/dosya üzerinde statik |
| `panel_golge_kod_golgesi` (N164) | us() altına eski kayık siyah dikdörtgen gölge dönerse gölge ikilenir; karşı ölçü: gölge yalnız panelGolge() | kaynak/dosya üzerinde statik |
| `panel_golge_kartsiz` (N164) | Mağaza/ödül kartlarına gölge eklenirse ızgara kirlenir, doku/çizim yükü artar; karşı ölçü: us(..., !1) | kaynak/dosya üzerinde statik |
| `ambiyans_dokunmaz` (N164) | Ambiyans pencere kapanınca yok edilmezse bellek sızar, etkileşimli olursa düğmeleri yutar, ADD dışı karışım pencereyi boyar; karşı ölçü: ADD+alfa 0 başlangıç, closeModal/Hud a() içinde ambiyansBirak, PERF=1 bellek | kaynak/dosya üzerinde statik |
| `ambiyans_etkilesimli` (N164) | Ambiyans videosuna setInteractive eklenirse dokunmayı engeller | kaynak/dosya üzerinde statik |
| `ambiyans_dosyalari` (N164) | canli/amb_*.mp4 ya da assets/ui/panel_golge.webp eksik/yeniden adlanırsa ambiyans/gölge sessizce kaybolur; karşı ölçü: dosya var (döngü ilk-son farkı araclar/paket11a_isle.py'de doğrulanır) | kaynak/dosya üzerinde statik |
| `reklam_demo_magazada_yok` | magaza derlemesinde 'Demo: burada gercek bir reklam oynar' penceresi oyuncuya gorunur (Apple 2.1/2.3) | kaynak/dosya üzerinde statik |
| `ambiyans_webm` (N167-3) | Ambiyans webm/VP9'a dönerse iOS WebView oynatamaz, ekran ambiyanssız kalır; karşı ölçü: tek biçim H.264 mp4, kaynakta amb_*.webm adı yok | kaynak/dosya üzerinde statik |

| `g1_yeni_oyuncu_dogrudan_savasa` (N171 Kol D) | G1: yeni oyuncu ilk savaştan önce kimlik/ad/kahraman ekranı görürse ilk 10 dk uzar; karşı ölçü: `acilisHedef()` kimlik yok + 1. bölüm kazanılmamış = Battle(1) | statik; davranış: `t_g1_ilk_savas_oncesi` |
| `g1_secim_zaferden_sonra` (N171 Kol D) | Harita seçimi atlarsa yeni oyuncu kahramanını/adını hiç seçemez; karşı ölçü: `Map.create` başında `ilkSecimBekler()` ise Intro'ya yönlendirir | kaynak/dosya üzerinde statik |
| `g1_kimlik_sonda_yazilir` (N171 Kol D) | Kimlik adım 1'de yazılırsa yarım kalan seçim (uygulama kapanır) kalıcı atlanır, kahraman/katılım kaydı eksik kalır; karşı ölçü: kimlik yalnız kahraman adımı sonunda yazılır | kaynak/dosya üzerinde statik |
| `g1_kimlik_erken_yazim` (N171 Kol D) | Aynı kusurun eski imzası geri gelmesin | kaynak/dosya üzerinde statik |
| `g1_eski_kayit_haritaya` (N171 Kol D) | Eski kayıt (kimlik seçilmiş) seçim ekranını yeniden görürse ilerleme bozulmuş sanılır; karşı ölçü: kimlik varsa hedef Harita | statik; davranış: `t_g1_ilk_savas_oncesi` |
| `g1_sonraki_bolum_kapisi` (N171 Kol D) | Zaferde SONRAKİ düğmesi seçimi atlayıp 2. savaşa geçerse seçim hiç sorulmaz; karşı ölçü: seçim bekliyorsa Harita (oradan Intro) | kaynak/dosya üzerinde statik |
| `g1_intro_eski_cagri` (N171 Kol D) | Sıfırlama/açılış doğrudan Intro'yu başlatırsa yeni oyuncu yine savaştan önce 3 ekran görür; karşı ölçü: tüm girişler `acilisHedef()` | kaynak/dosya üzerinde statik |
| `g1_acilis_8sn` (N171 Kol D) | Açılış videosu hızlandırılır/kesilirse sanat bozulur (yasak); BAŞLA video üstünde gelmezse ilk dokunuş >8 sn olur; karşı ölçü: ACILIS_HIZ/setPlaybackRate/son saniye atlama imzası yok, `baslaGor` ≤2 sn, erken BAŞLA doğrudan savaşa, `acilisGoruldu` ile ikinci açılışta video yok | statik; davranış: `t_g1_ilk_savas_oncesi` |
| `t_g1_ilk_savas_oncesi` (N171 Kol D) | Temiz kayıtta BAŞLA istemi >8 sn, BAŞLA'dan savaşa kadar Opening dışında ekran görünür, `acilisGoruldu` yazılmaz ya da ikinci açılışta video yine oynar; karşı ölçü: headless Chrome, yerel sunucu, 50 ms sahne izi (kısa ekranlar kaçabilir); telefon çözünürlüğü/soğuk açılış: cihaz | davranış (tarayıcı) |
| `s4_malzeme_sesleri` (N173 Kol F) | Malzeme sesi dosyası silinir/tabloya bağlanmaz ya da çağrı kaldırılırsa pencere sessiz kalır; `MALZEME_PENCERE` ve `V()` eşzamanlı sınırı (varsayılan 3) değişirse sesler üst üste biner/kesilir; karşı ölçü: 14 dosya var + tabloda + kodda çağrılıyor, `s4_ses_en_cok_3` (BEKLEYEN'den çıktı, tavan 9), `ses_lisansli`; kulakla seçim yapılmadı (v1 alındı, ölçüt LUFS/tepe), mum_citirti (döngü ambiyans) sonraki tura | kaynak/dosya üzerinde statik |
| `kale_yolu_yamasi` (N179) | Kale ile boyalı yol arasındaki boşluk doku yamasıyla kapatılırsa yama sınır yerlerinde görünür (P1/P8); karşı ölçü: `kaleYolu` çağrısı/dokusu kaynakta yok | kaynak/dosya üzerinde statik |
| `kale_ankraj_tablosu` (N179) | Ankrajsız harita kaleyi yolun sonundan 70 birim önceye koyar, kapı-yol boşluğu 100+ birim; karşı ölçü: oyun.js ankraj okur ve F = ankraj | kaynak/dosya üzerinde statik |
| `kale_ankraj_her_haritada` (N179) | Yeni/değişen haritada `ankraj` unutulursa eski boşluk geri gelir; karşı ölçü: 34 TABLO girişinin hepsinde `ankraj: b(` | kaynak/dosya üzerinde statik |
| `kale_kapi_yuvalar` (N179) | Kale kapı/köprü noktası yuvalar.json'dan sapar ya da iki görünümde ayrışırsa kale yolla tutmaz; karşı ölçü: iki anahtar var, fark <=0,02 | kaynak/dosya üzerinde statik |
| `t_kapi_yol` (N179) | Köprü ayağı yola >12 birim, kale yolun ucunu örtmüyor (>40 birim açık yol), yama geri gelmiş ya da yollar kapıda birleşmiyor; karşı ölçü: headless Chrome, 34 harita (32 bölüm, Sonsuz, Kızıl Ay) x normal/Kızıl Ay kale, yol çizgisine en yakın nokta | tarayıcı |

## N184: harita denetimi ve 11c-1 hazırlığı
- `harita_denetim`: 34 harita ölçümü (ayna/tekrar, sert yol kenarı, düz yol, plaka karşıtlığı, yol sonu, ekran kenarı) mandalı; sayı artamaz, bayat ölçüm kırmızı (`araclar/harita_denetim_mandal.json`).
- `harita_baglama_sentetik`: dönen görseli 3:2/3072x2048'e oturtma ve yol (<=16) / plaka (<=12 birim) sapma ölçümü sentetik testi.
- `t_plaka_boyali` / `plaka_boyali_kodu`: N186 TABLO.plakaBoyali true iken kule_zemin sprite çizilmez, yuva etkileşimi kalır; kapalıyken davranış aynı (araclar/plaka_boyali_testi.py).
- `t_alan_ex` / `tablo_alan_ex_veri`: N186 alan bandı verisi kameraya aynen uygulanır, ex>0 görsel genişliği uyumu, >1030 bantta exHedef kararı.
- `t_kalkan_duvari`: N189 Kalkan Duvarı (summons düz nesnesi) hasar alınca drawBars/figurUstu `reading 'texture'` TypeError atmaz (duvarın `img` çıpası); negatif kontrol: img silinince hata çıkar (araclar/kalkan_duvari_testi.py).
| `kule_dokunma_resme_gore` (N249) | hitTower resim boyuna göre bölge kurar ve en öndeki adayı seçer (sabit kutu + ilk dizin kusuru) |
| `kule_dokunma_ilk_dizin` (N249) | hitTower findIndex ile ilk dizini seçerse aynı kusur geri gelir |
| `dalga_dugmesi_yuva_oncelik` (N255) | Dalgayı Başlat düğmesi altındaki yuva/kule dokunmasını yutmasın; çakışmada yuva/kule öncelikli |
| `genis_resim_kapisi` (N264) | B+ zoom gevşetme yalnız `genis_resim`/`eGen` bayrağı olan haritada açılır; kapı en geniş ekranda görünen dünya + 40 resmin içinde değilse kapanır |
| `genis_resim_video_pad` (N264) | genişletilmiş resimde video ve maske eski orta alanda kalır (vx = G.x + pad, vw = G.w - 2 pad) |
| `genis_resim_serit_yok` (N264) | bayraklı haritada 3 ekran + 21:9'da resim dışı alan 0 (araclar/serit_olc.py --analitik --kapi) |
| `avlu_kapali_bayrak` (N270/G10b) | TABLO.avlu bayraklı haritada kale ankrajı avlu verisinden, ön sur parçası depth 700 ile kale üstüne, yol AV.yol + kapıda biter; `?avlu=0` eski yerleşim |
| `avlu_kilidi` (N270/G10b) | kale ayak izi avlu poligonunda / ön surun arkasında; kapı avlu.json'la ≤20; ön sur parçası kapı ağzını örtmez (araclar/avlu_kilit.py) |
| `harita_kapisi` (N376) | bağlı (takim.acik) haritanın ölçüm kapısı kaydı yok / eski / ihlalli / ölçülemiyor; tarayıcılı koşuda eski kayıtlar yeniden ölçülür (araclar/harita_kapisi.py --denetle) |
| `kale_dyn_bayrak` (N278) | kale görseli boyu çalışma anında ekrandan hesaplanır (n278KaleOlcek); `?kale_dyn=0` kapatır; oyun mantığı sabit |
| `kale_sabit_bayrak` (N299) | kale boyu harita başına sabit (TABLO.avlu.kaleG); n278KaleOlcek yalnız güvenlik kıskacı min(kaleG, ekran sınırı) |
| `hayalet_kilidi` (N299) | hayaletin ayak izi avlu istemi çerçevesinde >= %90 (araclar/n299_hayalet_kilit.py) |
| `kale_dyn_birim` (N278) | n278KaleOlcek: tepe HUD altında >= 8 px, kenar içinde, kmax üstüne çıkmaz; 10 ekran oranı (araclar/n278_kale_test.js) |
