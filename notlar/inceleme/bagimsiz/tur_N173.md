# N173 Kol G — bağımsız göz turu (tur_N173)

Dal `kol-goz` (n117-yazi 8ff4c7d üstüne). Oyun kodu DEĞİŞTİRİLMEDİ. Başsız (headless) Chrome, kare ölçeği 3, `TEMIZ=1 TAM=1` (2796x1290). Araçlar: `araclar/kalite_gecidi.py` (53 ekran), yeni `araclar/n173_ek_ekranlar.py` (ek ekranlar + pencere açma/kapama hata turu), `araclar/n173_ses_pencere.py`, `araclar/dokunma_olcu.py`.

**Karar yok sayılırsa bile bu tur "temiz" demez.** Aşağıdaki sayılar yalnız bu turda GÖRÜLEN bulgulardır; görülmeyenler "kör noktalar"da.

## 1. Ekran listesi ve kapsam

Geçit (her dil/boy 53 ekran): TR 932x430 ve EN 932x430 tam; TR 844x390 ve EN 844x390 geçitten üretilmiş kareler (53+53) — gözle yalnız örneklendi (brifing_32, harita, zafer vb.); ölçüm (ihlaller.json) hepsinde var.
Ek (n173_ekranlar): TR 932 ve EN 932 tam (~31 kare), TR 844 tam kareler (33), EN 844 ek kare ÜRETİLMEDİ (çalıştırma süresi nedeniyle kesildi; bkz. kör noktalar).

Toplam benzersiz ekran/durum: **84** (53 geçit + 31 ek), x 2 dil x 2 boy hedef; fiilen çekilen kare: TR932 84, EN932 84, TR844 86, EN844 53.

Ekranlar: harita, harita_ilk, brifing_1/5/16/32, savas, savas_kalabalik(+_2), kule_bilgi, kule_menu, kur_menu, kur_secili, kisla_bilgi, dal_bilgi, zafer, zafer_teklifi, yenilgi, ikinci_sans, duraklat, konusma, yeni_dusman, perde_karti, sonsuz, sonsuz_son, mini_* (mahzen vb.), magaza_hazine, magaza_ayricalik, magaza_teklif, magaza_teklif_doldu, takvim, kahraman, detay_aldric/sarya/thorgar/velmora, canta, canta_dolu, emanet, emanet_toreni, run, run_sec, guc, ustalik, basarim, etkinlik, etkinlik_talim, ayarlar, tac_agaci, vakayiname, secim, murekkep, reklam; n173 ek: acilis_bekle, giris_kimlik, giris_isim, giris_kahraman, harita_ilk, bos_canta/kahraman/vakayiname/basarim/magaza/takvim/ayarlar/tac_agaci/emanet/etkinlik, perde_ve_diyalog, ogretici_1..6, savas_ilk_dalga, ogr_dal/fuzyon/maden/ucan/ates/kombo/buyu, savas_kalabalik(+_2)

Yakalanamayan: ittifak/lig (oyunda arayüz yok, yalnız kod yorumları: gelir.js, kozmetik.js, rutbe.js), günlük görev ayrı ekranı (en yakını etkinlik "Günün Savaşı" ve Talimler), gerçek cihaz güvenli alanı (notch).

## 2. Bulgu sayıları

Toplam **56** bulgu: **P1 4**, **P2 37**, **P3 15**. (Dokunma hedefi satırı F19 P3 sayıldı; ayarlar 97 yükseklik P2'ye yaklaşır.)

## 3. GÖZ 1 — "oyuncu" (ilk kez oynayan: ne yapacağını anlıyor mu, okunur mu, tıklanacak yer belli mi)

| No | Ekran | Durum | Dil/boy | Ne | Neden kusur | Önem | Kanıt kare (notlar/inceleme/gecit/ altında, yerel) |
|---|---|---|---|---|---|---|---|
| F02 | savaş | başlangıç | TR+EN 932 | Duraklat ikonu (üç dikey çubuk) duraklatma gibi okunmuyor, kale kapısına benziyor; sol ortadaki "26" madalyonunun ne olduğu etiketsizce belli değil; hız hapı "1×" ikon altına %3 boşlukla biniyor | Simge dili ve etiket yok; hap yuvası küçük | P2 | tr_932x430/savas.jpg |
| F04 | savaş (stage 32), 4 dalga, tüm yuvalar dolu | çok sayı | TR 932 | Düşmanlar kulelerin 1/3-1/4 ölçeğinde, can çubukları ince; hangi dalganın ne kadar düşmanı olduğu belirsiz; yan yana yapılar üst üste biner | Ölçek ve okunurluk dengesi (her hâlde denge: dolu durum) | P2 | n173_tr_932x430/savas_kalabalik.jpg |
| F05 | savaş (stage 32) | çok sayı | TR 932 | Sol üstte iki küçük mavi nokta artığı (ne olduğu belirsiz) | Efekt artığı ya da yetenek küresi | P3 | n173_tr_932x430/savas_kalabalik.jpg |
| F06 | öğretici (stage 1: tut.2-tut.6) ve ilk diyalog | ilk savaş | TR+EN 932/844 | Öğretici eli (eldiven) can sayacının üstüne biniyor; inşa halkası sol üst köşeye sıkışıp yuvalardan ve yoldan geçiyor; diyalog kutusu üç yuvayı örtüyor; "Atla" ve diyalog düğmesi panel çerçevesinden taşıyor; "1 / 2" plakasız, devam üçgeni metne yapışık | Odak ve göz yolu: ilk 30 sn en kritik anda yönlendirme yuvayı örtüyor | P2 | n173_tr_932x430/ogretici_2_menu.jpg, ogretici_3_secili.jpg |
| F07 | brifing (1/5/16/32) | dolu | TR+EN 932/844 | Ana eylem "SAVAŞA BAŞLA / TO BATTLE" sağ altta: kılıç süsü alt çerçeve çizgisine biniyor, düğme çerçeveden <24 birim; EN'de yazı kızıl yüzün iki kenarına dayalı | "Düğme çerçevede mi" ve yazı-yuva oranı; ANAYASA §4 düğme çerçeveden ≥24 birim | P2 | tr_932x430/brifing_5.jpg, en_932x430/brifing_32.jpg, tr_844x390/brifing_32.jpg; kırpık n173_05 |
| F08 | brifing takviyeler | dolu | TR+EN 932/844 | Takviye fiyat plakalarında (120/150/60/İzle-Ad) ikon ve rakam birbirine ve plaka kenarına yapışık; "İzle" oynat ikonu kenara değiyor | k3/k4 sınıfı (plaka içi dengesiz); plaka_fiyat_uzun (11b H2) bekliyor | P2 | tr_932x430/brifing_5.jpg |
| F10 | brifing | dolu | TR+EN 932/844 | İlk bakılan yer ortadaki metin bloğu ve harita küçük resmi; ana eylem sağ altta en kalabalık bölgede ve diğer düğmelerden büyük değil | Odak ve göz yolu: ilk bakılan yer ana eylem değil | P2 | tr_932x430/brifing_5.jpg |
| F11 | kule bilgi / kışla / dal bilgi | dolu | TR+EN 932 | Kapat madalyonu panel sağ üst köşesine biniyor ve çerçeve dışına taşıyor | k6 sınıfı hâlâ var (çerçeve köşesi) | P2 | tr_932x430/kule_bilgi.jpg |
| F12 | kule bilgi | dolu | TR 932 | Kule kartı salt okunur: Yükselt/Sat gibi eylem yok, oyuncu "şimdi ne yapacağım" sorusunda kalıyor; satır biçimi tutarsız (Öncelik etiket/değer alt alta, Hasar/Menzil altın, Atış beyaz) | Odak/ana eylem yok; satır rolü tutarsız | P2 | tr_932x430/kule_bilgi.jpg |
| F13 | inşa halkası (kur_menu, kur_secili) | dolu (9.999 altın) | TR 932 | Halka seçili yuvadan ~600 px uzakta ve yuvayla bağı yok; kartlar halkada üst üste biniyor; fiyat plakalarında altın ikonu rakama yapışık | İnşa halkasında bilgi/yuva bağı kopuk (kalibrasyon vaka 08 sınıfı) | P2 | tr_932x430/kur_menu.jpg; kırpık n173_12 |
| F15 | mağaza (hazine, boş kayıt dahil) | dolu+boş | TR 932 | Hazinedar Corvin altında "Demo:…" yazısı hâlâ duruyor (kesik) | Yarım ürün ifadesi; mağaza reddi riski (ANAYASA §9, P11); geçit YASAK regex'i yakalamadı (kesik "Demo:…" yazısı kaçıyor olabilir) | P1 | tr_932x430/magaza_hazine.jpg, n173_tr_932x430/bos_magaza.jpg; kırpık n173_04 |
| F20 | zafer | dolu | TR+EN 932 | "Tekrar" ve "Harita" düğmeleri panelsiz, rapor panelinin altında yüzüyor; ana panelden kopuk; ana panelle rapor panelinin yükseklikleri farklı | Düğme çerçevede değil; kompozisyon iki ayrı parça | P2 | tr_932x430/zafer.jpg; kırpık n173_06 |
| F23 | yenilgi | dolu | TR 932 | "Dene: ..." uzun açık mavi yazı plakasız ve panel iç kenarına yakın, satır kırılımı kötü; "Tekrar" ve "Harita" eşit düz mavi: ana eylem öne çıkmıyor | Hiyerarşi ve plaka yok | P2 | tr_932x430/yenilgi.jpg |
| F26 | harita | dolu | TR+EN 932/844 | Alt sekme yazıları ("Vakayiname", "Etkinlikler") plaka kenar süsüne dayalı; SONSUZ plakası Ayarlar düğmesinin üstüne biniyor (844'te daha belirgin) | Yazı yuvadan büyük; plakalar çakışıyor | P2 | tr_932x430/harita.jpg, tr_844x390/harita.jpg; kırpık n173_09 |
| F27 | harita | dolu | TR 932 | Sağ sütundaki madalyonlar (hazine sandığı, pusula-güneş, sonsuz) etiketsiz; pusula madalyonu koyu/soluk, ne olduğu anlaşılmıyor; yanlarındaki plakalar yazıya göre değil | Odak/tıklanacak yer belli değil | P2 | tr_932x430/harita.jpg |
| F28 | harita | dolu | TR+EN 932/844 | Sol kenarda yarım düğüm (15) ve yıldız şeridi kesik; kırmızı düğümler (20/24/28/32) ve "?" rozetleri açıklamasız | Yarım öğe; renk anlamı açıklanmamış | P3 | tr_932x430/harita.jpg |
| F30 | ilk harita (rehber açık) | taze kayıt | TR 932 | Rehber diyaloğu bölüm 1 düğümünü örtüyor, tıklanacak yer belli değil; kilitli bölüm sayıları ve sağ plakalar ("İlk zaferden sonra açılır") çok soluk ve küçük; sağdaki sis maskesi dikey düz kenarla bitiyor; "Rehberi geç" plakasız, küçük | Odak ve göz yolu; kodla maske | P2 | n173_tr_932x430/harita_ilk.jpg; kırpık n173_11 |
| F31 | kahraman | dolu | TR+EN 932 | Kart unvanı ("Demir Şövalye", EN "The Iron Knight" / "Mountain Smith") kart yuvasının iki kenarına dayalı; EN'de "Barracks master" iki satıra kırılıp "Develop" düğmesine <20 px; "Geliştir" düğmeleri kart alt süsüne biniyor | Yazı yuvadan büyük (k2 sınıfı); düğme çerçevede değil | P2 | tr_932x430/kahraman.jpg, en_932x430/kahraman.jpg; kırpık n173_08 |
| F32 | çanta (dolu) | 8 ganimet | TR 932 | Kapat madalyonu 6. ganimet kutusuna ve "!" rozetine biniyor; Silah/Zırh/Tılsım yuvaları ve eşya zeminleri düz mavi yüz; sağ/sol alt yarı boş; 8/8 eşyada "!" rozeti | Düz yüz (vaka 15); boş durum S6 | P2 | tr_932x430/canta_dolu.jpg |
| F34 | etkinlik > Talimler | dolu | TR 932/844 | "DEMİRCİ ÖRSÜ / OKÇU TALİMİ / HAZİNE MAHZENİ" başlıkları portre madalyonunun alt kenarına biniyor, harfler kesiliyor; madalyon kartın iç çerçeve çizgisini kesiyor | Yazı yuva dışında; geçit bu plakayı (brf_kahraman_yuva) yuvalar.json dışı tutuyor | P1 | tr_932x430/etkinlik_talim.jpg; kırpık n173_02 |
| F36 | Şan Salonu > Başarımlar | dolu | TR 932 | Kart yazıları kart yuvasının kenarına dayalı (Kusursuz Savunma 4 satır, Yüz Kule); "Komutan Avcısı 6/6" tamamlanmış ama ödül alma/Tamamlandı işareti yok ve üstte "Kazanılan 0/20" çelişkisi; sayfalama yalnız alt çerçeveye binen küçük ▶; kart yüzleri düz mavi | Yazı-yuva; tutarsız sayı; düz yüz | P2 | tr_932x430/basarim.jpg |
| F37 | Şan Salonu > Ustalık | boş (0 kademe) | TR 932/844 | "0 / 100 düşman" ilerleme çubuğuna yapışık ve çubuk ince/boş; başlık ve "Henüz kademe yok" aynı punto; dokuz satır aynı boş durum, kartsız yer tutucu liste | Boş durum S6; hiyerarşi | P2 | tr_932x430/ustalik.jpg; kırpık n173_10 |
| F42 | ayarlar, duraklat | dolu | TR 932 | "Kapat" ve "Yeniden Başla" gri metal bulanık yüz: pasif/devre dışı gibi okunuyor (S5 gri=pasif); duraklatta üç düğme üç malzeme | Renk anlamı | P2 | tr_932x430/ayarlar.jpg, duraklat.jpg |
| F44 | giriş ödülü (takvim) | dolu | TR 932 | Yedi kart pencerenin iç genişliğine sığmıyor (1. ve 7. kart köşe süsü çerçeveye değiyor); "1. Gün/7. Gün" yazıları kurdele üst kenarında, 7. gün tacıyla çakışıyor; 7. kartta sert kesik ışık şeridi | Yazı yuvadan büyük; kart sırası pencereden taşıyor | P2 | tr_932x430/takvim.jpg |
| F45 | giriş ödülü (takvim) | dolu | TR 932 | Hangi gün bugün ve "Al"ın hangi karta ait olduğu belli değil; "İkiye Katla" ikon+yazı düğme yüzünü dolduruyor; "Al" yüzü lekeli | Odak; k4 sınıfı | P2 | tr_932x430/takvim.jpg |
| F48 | açılış | bekleme | TR 932 | TR dilinde logo ve slogan İngilizce ("Dynasty Siege · Betrayed. Besieged. Avenged."), oyunun TR adı "Hanedan Kuşatması" hiçbir yerde görünmüyor | Yerelleştirme/marka kararı (T7) | P2 | n173_tr_932x430/acilis_bekle.jpg |
| F49 | açılış | bekleme | TR 932 | Sağ altta "English" ve "Bilgi" madalyonları küçük, ikonları belirsiz, etiketleri plakasız | Dokunma/okunurluk | P2 | n173_tr_932x430/acilis_bekle.jpg |
| F50 | giriş: kimlik seçimi (3 kart) | taze kayıt | TR+EN 932 | Üç kimlik kartında resim yok: resim yuvası ince gökyüzü şeridi, iç alanı düz koyu mavi metin kutusu kaplıyor; kutular dengesiz (kart1 6 satır kenara dayalı, kart2-3 yarısı boş) | Kart amacı olan resim görünmüyor; yazı-yuva dengesi | P1 | n173_tr_932x430/giris_kimlik.jpg, n173_en_932x430/giris_kimlik.jpg; kırpık n173_01 |
| F51 | giriş: kahraman seçimi | taze kayıt | TR 932/844 | Thorgar kartı açıklaması "…" ile kesik ("kurma ve yükseltme…"): bilgi kaybı (EN'de 4 satıra sığıyor) | Uzun metin durumu; kısaltma anlam kaybı | P1 | n173_tr_932x430/giris_kahraman.jpg; kırpık n173_03 |
| F53 | giriş: isim | taze kayıt | TR 932 | İsim kutusunun yazılabilir olduğu belli değil (imleç/kalem yok); arma ile kutu arası boşluk, "Devam" paneli dışında | Tıklanacak yer belli değil | P2 | n173_tr_932x430/giris_isim.jpg |
| F55 | perde kartı (savaş girişi) | animasyon ortası | TR 932 | "I. PERDE Kıvılcım" başlığı sol alttaki HUD kahraman portresinin üstüne biniyor; karartma altında HUD hayaleti | Animasyon ortası kare: başlık HUD ile aynı alanda | P3 | n173_tr_932x430/perde_ve_diyalog.jpg |

## 4. GÖZ 2 — "sanat yönetmeni" (kompozisyon, malzeme, süs dengesi, dünyanın içinde mi, ambiyans/plaka baskınlığı)

| No | Ekran | Durum | Dil/boy | Ne | Neden kusur | Önem | Kanıt kare (notlar/inceleme/gecit/ altında, yerel) |
|---|---|---|---|---|---|---|---|
| F01 | harita, mağaza, tüm pencereler (üst çubuk) | dolu kayıt | TR+EN 932/844 | "Güç 3.360" yazı kutusu plakadan %12 yüksek; bildirim rozetinde "6" sayısı kenardan %3 içeride | Plaka yazıya göre büyümemiş; rozet yuvası küçük (ANAYASA §4 plaka yazıya göre büyür) | P3 | tr_932x430/harita.jpg |
| F03 | savaş (tüm bölümler), kule bilgi, inşa halkası, öğretici | boş yuva | TR+EN 932/844 | Boş kule yuvaları bej taş elips çıkartması: renk/doku zeminle (çim, taş yol, ıslak liman, mor kemik) uyumsuz, kenarlar keskin, ışık/yansıma almıyor | "Dünyanın içinde mi / yapıştırılmış mı": yapıştırılmış (zemine uyarlanmış yuva yok) | P2 | tr_932x430/savas.jpg, kule_bilgi.jpg |
| F07 | brifing (1/5/16/32) | dolu | TR+EN 932/844 | Ana eylem "SAVAŞA BAŞLA / TO BATTLE" sağ altta: kılıç süsü alt çerçeve çizgisine biniyor, düğme çerçeveden <24 birim; EN'de yazı kızıl yüzün iki kenarına dayalı | "Düğme çerçevede mi" ve yazı-yuva oranı; ANAYASA §4 düğme çerçeveden ≥24 birim | P2 | tr_932x430/brifing_5.jpg, en_932x430/brifing_32.jpg, tr_844x390/brifing_32.jpg; kırpık n173_05 |
| F08 | brifing takviyeler | dolu | TR+EN 932/844 | Takviye fiyat plakalarında (120/150/60/İzle-Ad) ikon ve rakam birbirine ve plaka kenarına yapışık; "İzle" oynat ikonu kenara değiyor | k3/k4 sınıfı (plaka içi dengesiz); plaka_fiyat_uzun (11b H2) bekliyor | P2 | tr_932x430/brifing_5.jpg |
| F09 | brifing | dolu | TR+EN 932 | "NORMAL" etiketi plakasız (arkada yalnız ışık görseli, yazı kutusu yuvadan %16 taşıyor); orta blok 3 farklı renkte 7-8 satır (EN 8 satır), hiyerarşi yok; sondaki minik simge anlamsız | Plakasız etiket + yoğun metin | P3 | tr_932x430/brifing_5.jpg, en_932x430/brifing_32.jpg |
| F11 | kule bilgi / kışla / dal bilgi | dolu | TR+EN 932 | Kapat madalyonu panel sağ üst köşesine biniyor ve çerçeve dışına taşıyor | k6 sınıfı hâlâ var (çerçeve köşesi) | P2 | tr_932x430/kule_bilgi.jpg |
| F14 | kule bilgi | dolu | TR 932 | Panel alt kenarı "Dalgayı Başlat" düğmesine yapışık | Boşluk yok | P3 | tr_932x430/kule_bilgi.jpg |
| F16 | mağaza hazine | dolu | TR 932 | Dört paket kartının fiyat düğmeleri pencere alt çerçeve çizgisine değiyor | Düğme çerçevede değil (<24) | P2 | tr_932x430/magaza_hazine.jpg |
| F17 | mağaza | dolu | TR 932 | Hazine/Ayrıcalıklar sekmeleri başlık kurdelesinin kuyruğuna biniyor; pasif sekme kurdeleyle kesişiyor | Sekme sırası kurdele altında yer bulamamış | P2 | tr_932x430/magaza_hazine.jpg |
| F18 | mağaza | dolu | TR 932 | "EN ÇOK SEÇİLEN" hangi karta ait belli değil (plakasız, satırın üstünde); "+%17" kurdelesi kart dışına taşıyor; arka plandaki "SIN(IR KARAKOLU)" kurdelesi pencere kenarından yarım sızıyor (boş kayıt) | Plakasız etiket; arka plan sızıntısı | P3 | n173_tr_932x430/bos_magaza.jpg |
| F20 | zafer | dolu | TR+EN 932 | "Tekrar" ve "Harita" düğmeleri panelsiz, rapor panelinin altında yüzüyor; ana panelden kopuk; ana panelle rapor panelinin yükseklikleri farklı | Düğme çerçevede değil; kompozisyon iki ayrı parça | P2 | tr_932x430/zafer.jpg; kırpık n173_06 |
| F21 | zafer | dolu | TR+EN 932 | "SONRAKİ BÖLÜM / NEXT STAGE" alt çerçeveye biniyor, kılıç süsü çerçeve çizgisini kesiyor; EN'de yazı yüzü dolduruyor | Düğme çerçevede değil | P2 | tr_932x430/zafer.jpg, en_932x430/zafer.jpg |
| F22 | zafer | dolu | TR 932 | "SEVİYE 2!" XP çubuğuna yapışık, seviye hissi zayıf; "+30 DENEYİM" açık mavi (renk anlamı dışı); "TEKRAR OYNAMA ÖDÜLÜ" plakasız; şövalye kılıcı/pelerini panel çerçevesine biniyor | S5 renk anlamı; plakasız yazı | P3 | tr_932x430/zafer.jpg |
| F23 | yenilgi | dolu | TR 932 | "Dene: ..." uzun açık mavi yazı plakasız ve panel iç kenarına yakın, satır kırılımı kötü; "Tekrar" ve "Harita" eşit düz mavi: ana eylem öne çıkmıyor | Hiyerarşi ve plaka yok | P2 | tr_932x430/yenilgi.jpg |
| F24 | yenilgi | dolu | TR 932 | Yırtık sancak kenarında mor hale, sağ üst ekrana yapışık | Dekupe artığı (T1) | P3 | tr_932x430/yenilgi.jpg |
| F25 | zafer | dolu | EN 932 | "CLOSEST CALL: The castle took no wounds" rapor panelinin iç kenarlarına dayalı küçük punto | Uzun metin: yazı-yuva | P2 | en_932x430/zafer.jpg |
| F26 | harita | dolu | TR+EN 932/844 | Alt sekme yazıları ("Vakayiname", "Etkinlikler") plaka kenar süsüne dayalı; SONSUZ plakası Ayarlar düğmesinin üstüne biniyor (844'te daha belirgin) | Yazı yuvadan büyük; plakalar çakışıyor | P2 | tr_932x430/harita.jpg, tr_844x390/harita.jpg; kırpık n173_09 |
| F30 | ilk harita (rehber açık) | taze kayıt | TR 932 | Rehber diyaloğu bölüm 1 düğümünü örtüyor, tıklanacak yer belli değil; kilitli bölüm sayıları ve sağ plakalar ("İlk zaferden sonra açılır") çok soluk ve küçük; sağdaki sis maskesi dikey düz kenarla bitiyor; "Rehberi geç" plakasız, küçük | Odak ve göz yolu; kodla maske | P2 | n173_tr_932x430/harita_ilk.jpg; kırpık n173_11 |
| F31 | kahraman | dolu | TR+EN 932 | Kart unvanı ("Demir Şövalye", EN "The Iron Knight" / "Mountain Smith") kart yuvasının iki kenarına dayalı; EN'de "Barracks master" iki satıra kırılıp "Develop" düğmesine <20 px; "Geliştir" düğmeleri kart alt süsüne biniyor | Yazı yuvadan büyük (k2 sınıfı); düğme çerçevede değil | P2 | tr_932x430/kahraman.jpg, en_932x430/kahraman.jpg; kırpık n173_08 |
| F32 | çanta (dolu) | 8 ganimet | TR 932 | Kapat madalyonu 6. ganimet kutusuna ve "!" rozetine biniyor; Silah/Zırh/Tılsım yuvaları ve eşya zeminleri düz mavi yüz; sağ/sol alt yarı boş; 8/8 eşyada "!" rozeti | Düz yüz (vaka 15); boş durum S6 | P2 | tr_932x430/canta_dolu.jpg |
| F33 | taç ağacı | dolu | TR 932 | Ahşap ad plakaları farklı boy/yükseklikte, hizasız; "Okçu Ustalığı" yazısı plaka kenarına dayalı; başlık ve açıklama plakasız, parlak yaprak üstünde okunurluk düşük; ilerleme çubuğu boş ve anlamsız | Aynı rol aynı ölçü (≤%5); plakasız yazı | P2 | tr_932x430/tac_agaci.jpg |
| F34 | etkinlik > Talimler | dolu | TR 932/844 | "DEMİRCİ ÖRSÜ / OKÇU TALİMİ / HAZİNE MAHZENİ" başlıkları portre madalyonunun alt kenarına biniyor, harfler kesiliyor; madalyon kartın iç çerçeve çizgisini kesiyor | Yazı yuva dışında; geçit bu plakayı (brf_kahraman_yuva) yuvalar.json dışı tutuyor | P1 | tr_932x430/etkinlik_talim.jpg; kırpık n173_02 |
| F35 | etkinlik > Seferler | dolu | TR 932 | "Başla" düğmeleri kart iç çerçeve çizgisine <24 birim; Günün Savaşı simgesi ince çizgi güneş, diğer ikisi boyalı madalyon (tek simge dili bozuk); pasif "Talimler" sekmesi koyu | S1 simge dili; düğme çerçevede değil | P2 | tr_932x430/etkinlik.jpg |
| F36 | Şan Salonu > Başarımlar | dolu | TR 932 | Kart yazıları kart yuvasının kenarına dayalı (Kusursuz Savunma 4 satır, Yüz Kule); "Komutan Avcısı 6/6" tamamlanmış ama ödül alma/Tamamlandı işareti yok ve üstte "Kazanılan 0/20" çelişkisi; sayfalama yalnız alt çerçeveye binen küçük ▶; kart yüzleri düz mavi | Yazı-yuva; tutarsız sayı; düz yüz | P2 | tr_932x430/basarim.jpg |
| F37 | Şan Salonu > Ustalık | boş (0 kademe) | TR 932/844 | "0 / 100 düşman" ilerleme çubuğuna yapışık ve çubuk ince/boş; başlık ve "Henüz kademe yok" aynı punto; dokuz satır aynı boş durum, kartsız yer tutucu liste | Boş durum S6; hiyerarşi | P2 | tr_932x430/ustalik.jpg; kırpık n173_10 |
| F39 | vakayiname | dolu | TR 932 | Kitap tam ekran değil: iki yanda ~%9 düz siyah bant; sol sayfa alt dördüncü, sağ sayfa alt üçte bir boş | Kompozisyon: ekranı doldurmuyor (kitap masası 11d) | P2 | tr_932x430/vakayiname.jpg |
| F40 | vakayiname | dolu | TR 932 | Kapat madalyonu kitabın üstünde yüzüyor, süs dilinden kopuk | Yapıştırılmış | P3 | tr_932x430/vakayiname.jpg |
| F41 | ayarlar, duraklat | dolu | TR 932 | Müzik/Efekt anahtarlarının yeşil dolgusu düz yeşil dikdörtgen (kodla); etiketler plakasız | Düz yüz; 11b H4/H5 anahtar_dolgu bekliyor | P2 | tr_932x430/ayarlar.jpg, duraklat.jpg; kırpık n173_07 |
| F43 | ayarlar | dolu | TR 932 | İlerlemeyi Sıfırla/Kapat alt çerçeveye <24; dokunma yüksekliği 97; e-posta düz altın yazı, bağlantı mı belli değil | Düğme çerçevede değil | P2 | tr_932x430/ayarlar.jpg |
| F44 | giriş ödülü (takvim) | dolu | TR 932 | Yedi kart pencerenin iç genişliğine sığmıyor (1. ve 7. kart köşe süsü çerçeveye değiyor); "1. Gün/7. Gün" yazıları kurdele üst kenarında, 7. gün tacıyla çakışıyor; 7. kartta sert kesik ışık şeridi | Yazı yuvadan büyük; kart sırası pencereden taşıyor | P2 | tr_932x430/takvim.jpg |
| F46 | duraklat | dolu | TR 932 | Panel gövdesi koyu kahve-mor, diğer pencereler lacivert; alt üçte biri boş | Malzeme tutarlılığı | P3 | tr_932x430/duraklat.jpg |
| F47 | duraklat | dolu | TR 932 | Panel içi denge: üst düğmeler küçük, ayar bölümü ince çizgiyle ayrılmış; etiketler plakasız | Plakasız yazı | P3 | tr_932x430/duraklat.jpg |
| F50 | giriş: kimlik seçimi (3 kart) | taze kayıt | TR+EN 932 | Üç kimlik kartında resim yok: resim yuvası ince gökyüzü şeridi, iç alanı düz koyu mavi metin kutusu kaplıyor; kutular dengesiz (kart1 6 satır kenara dayalı, kart2-3 yarısı boş) | Kart amacı olan resim görünmüyor; yazı-yuva dengesi | P1 | n173_tr_932x430/giris_kimlik.jpg, n173_en_932x430/giris_kimlik.jpg; kırpık n173_01 |
| F51 | giriş: kahraman seçimi | taze kayıt | TR 932/844 | Thorgar kartı açıklaması "…" ile kesik ("kurma ve yükseltme…"): bilgi kaybı (EN'de 4 satıra sığıyor) | Uzun metin durumu; kısaltma anlam kaybı | P1 | n173_tr_932x430/giris_kahraman.jpg; kırpık n173_03 |
| F52 | giriş: kahraman seçimi | taze kayıt | TR+EN 932/844 | "ÖNERİLEN / RECOMMENDED" kurdelesi kart çerçevesinden 12-18 px taşıyor ve kahramanın tüyüne biniyor; Aldric ad satırı diğer üç addan küçük (aynı rol farklı ölçü) | Yazı yuvadan büyük; aynı rol aynı ölçü (≤%5) | P2 | n173_tr_932x430/giris_kahraman.jpg |
| F54 | boş durum pencereleri (etkinlik) | taze kayıt | TR+EN 932/844 | Kilitli etkinlik kartı metni ("İlk bölümü geçince açılır") panel iç kenarından 9-10 px taşıyor | Yazı yuvadan büyük | P2 | n173_tr_932x430/olcu.json (bos_etkinlik) |

## 5. Ölçüm bulguları (gözün kaçırdığı sınıflar için)

1. **Geçit yeşil ama göz çok kusur buldu (kapsam açığı).** `kalite_gecidi.py` 932x430'da TR ve EN için 0 ihlal, 0 küçük yazı verdi; 844x390'da 0 ihlal, ama `kucuk` TR 86 / EN 139. Gözün bulduğu F34 (talim başlığı), F37 (0 / 100 düşman), F09 (NORMAL parıltısı) için neden: `araclar/yuvalar.json` bu plakaları (`bar_cerceve_dost`, `brf_kahraman_yuva`, `z_isik`, `dugme_yuvarlak`, `kahraman_*_portre`, `ganimet_*`) içermiyor. `zemin` satırlarından hesaplanan yazı kutusu/yuva boşlukları:
   - `bar_cerceve_dost` "0 / 100 düşman": yazı kutusu yuvadan üst/alt **%17 taşıyor** (ustalık, 9 satır x 4 tur-dil).
   - `brf_kahraman_yuva` (talim başlıkları): yan **%7/%12/%27**, üst/alt %3 taşma (TR 932+844).
   - `z_isik` (NORMAL parıltısı, Kuzgun Tüyü): yan %12-16, üst/alt %15 (4 tur-dil).
   - `hud_kaynak_plakasi` "Güç 3.360": %12 yüksek; `kahraman_*_portre` yan -%24/-%6; `ganimet_*` -%4.
   - İnce marj (<%7): `bildirim_muhru` %3, `dugme_yuvarlak` "1×" %3, `z_odul_karti` %4, `z_fiyat_plakasi` %5, `takvim_gun_karti` %6.
   - **Öneri:** bu plaka anahtarlarını `yuvalar.json`'a ekleyin; yazı kutusu-yuva kontrolü geçide girsin (P1 için sınıf kapsamı).
2. **Öğretici ve kimlik/kahraman seçimi (ek ekranlar):** `dugme_cerceve` — öğretici "Tamam/Atla" düğmesi çerçeveden 4-16 px (7 öğretici kartı + 6 öğretici adımı + savas_ilk_dalga, TR+EN, 932+844). `tasma` giris_kahraman "ÖNERİLEN/RECOMMENDED" kurdelesi 12-18 px; `kesik` giris_kahraman Thorgar metni; `tasma` bos_etkinlik kilit metni 9-10 px. Geçit bu ekranlarda hiç çalışmıyor (geçit listesinde değiller).
3. **Dokunma hedefi (≥110):** `araclar/dokunma_olcu.py`, TR 932, 50 ekran. 110 altı gerçek düğmeler: mağaza sekmeleri 277x101 ve 300x109; fiyat düğmeleri 218x105 (₺99,99 .. ₺1.199,99) ve 271x105; Başla/Oyna 290x105; Şan Salonu sekmeleri 274x106; ayarlar Dil/Destek/Sıfırla 398x97 ve Kapat 252x97; detay Eğit/Yıldız 280-304 x 102-104 ve Sv./Güç satırı 97-105; harita bölüm düğümleri 108x130 (16 görünmez bölgede). Düğümler yalnız genişlikte 108 (2 birim eksik).
4. **Zemin yok / düz yüz:** `rol_boyutu` 4 (tüm dil/boyda), diğer sınıflar 0. `duz_yuz.py` bu turda çalıştırılmadı (süre); düz yüzler yalnız gözle (F32, F36, F41).
5. **Çalışma anı hataları (ses ve pencere turu):** bölüm 6.

## 6. Ses kolu — pencere açma/kapama hata turu

Yöntem: `araclar/n173_ek_ekranlar.py <dil> 932x430 hata`: her harita penceresi ikişer kez aç/kapat (1,8 sn bekleme + 0,3 sn), 6x hızlı aç/kapat (ayarlar, mağaza, taç ağacı, kahraman paneli), savaşta duraklat, kule kartı, ikinci şans, konuşma, yeni düşman; her adımda pageerror + oyunun HATA paneli (`#hataKutu`, "HATA #n") + konsol hatası sayıldı.

| Derleme | Dil | Kontrol | pageerror | HATA paneli | konsol hatası | açılmayan pencere |
|---|---|---|---|---|---|---|
| n117-yazi (kol-goz, ses kolu YOK) | TR 932 | 150 | 0 | 0 | 0 | 0 |
| n117-yazi (kol-goz) | EN 932 | tamamlandı* | 0 | 0 | 0 | 0 |
| kol-ses2 + n117-yazi birleşimi (malzeme sesleri VAR; geçici derleme, repoya girmedi) | TR 932 | 150 | 0 | 0 | 0 | 0 |

*EN turunun son adımı (yeni_dusman, savas_kapat) hata yok olarak bitti.

**Önemli:** `kol-goz` dalı (n117-yazi) `kol-ses2` dalındaki malzeme seslerini İÇERMİYOR (`git merge-base --is-ancestor n117-yazi kol-ses2` = hayır). Yeni malzeme seslerini gerçekten çalıştırmak için `kol-ses2`'yi n117-yazi'ye birleştirip geçici bir derleme yaptım ve aynı turu orada da koştum: 150 kontrol, hata 0.

Ses dökümü (`araclar/n173_ses_pencere.py`, ses kilidi açık, `context.state = running`, önbellekte olmayan anahtar yok): açılışta çalınan anahtarlar ve kapanışta çalınanlar:
- mağaza: `sandik_mentese_sikke` / `sandik_kapak_kapanis`; ayarlar: `deri_hisirti` / `deri_hisirti`; brifing, vakayiname: `parsomen_acilis` / `parsomen_kapanis`; taç ağacı: `tas_adim` + `plaka_yerlesme` / `pencere_kapanis`; kahraman: `tas_kaydirma` / `pencere_kapanis`.
- takvim, çanta, başarım, etkinlik: yalnız genel `pencere_kapanis` (hem açılış hem kapanışta); duraklat açılışında hiç ses yok. (F56, P3)
- Önbellekte bulunmayan anahtar: 0. Hata: 0.

## 7. Kör noktalar (kör kalan, doğrulanmayan)

- **Ses çalma:** başsız Chrome'da otomatik oynatma bayrağıyla ses bağlamı "running" ama kulak testi yok; mp3 çıkışının duyulabilirliği, seviye, üst üste binme DOĞRULANMADI. Konsol UYARILARI (eksik anahtar uyarısı gibi) yakalanmadı, yalnız konsol hataları.
- **Hareket:** geçişler, parıltı döngüsü, sayaç animasyonu, perde animasyonu yalnız tek karelerle görüldü (F55 gibi animasyon ortası kareler tesadüfi).
- **EN 844x390 ek kareler** üretilmedi; EN 844 yalnız geçit kareleri ve ölçümle. TR/EN 844 karelerinin çoğu gözle bakılmadı (örneklendi: brifing_32, harita, zafer).
- Gözle yeterince bakılmayan geçit kareleri: canta, emanet, run/run_sec, guc, mini_*, magaza_ayricalik, magaza_teklif*, zafer_teklifi, sonsuz, sonsuz_son, kisla_bilgi, dal_bilgi, reklam, secim, murekkep, detay_*, brifing_1/16, kule_menu, kur_secili, emanet_toreni, yeni_dusman, ikinci_sans, konusma — bu karelerde yalnız ölçüm bakıldı; **bu ekranlar için "temiz" denmez**.
- Ittifak/lig: arayüz yok. Günlük görev: ayrı ekran yok. iPad 4:3, 667x375, çentik/güvenli alan, yüksek yazı boyu sistem ayarı çekilmedi.
- `duz_yuz.py` ve konsol-uyarı taraması koşulmadı.
- Oyun kodu bu turda değiştirilmedi; hiçbir bulgu giderilmedi.
- Kanıt kırpıkları (12 adet, 1:1 kırpık, ≤500 KB): `notlar/inceleme/kullanici_gorsel/n173_01..12_*.jpg` (not: görev metni `kullanıcı_görsel/` yazıyor; depodaki gerçek klasör `kullanici_gorsel`).

## 8. KARARLAR (çalışan)

- KARAR (çalışan): kanıt kırpıklarını `notlar/inceleme/kullanici_gorsel/` altına yazdım; `kullanıcı_görsel/` (Türkçe karakterli) klasörü depoda yok, mevcut klasörü kullanmak mevcut araçlarla uyumlu.
- KARAR (çalışan): EN 844 ek kare turunu kestim; neden: iki dil x iki boyun tüm 84 ekran taraması süre aşımına yaklaştı, 844'te ölçüm (ihlaller.json) zaten tüm 53 ekran için var.
- KARAR (çalışan): ses kolunun gerçek çalıştırması için kol-ses2'yi geçici bir yan çalışma klasöründe birleştirdim, repoya almadım; neden: görev "oyun kodu değişmez".
- KARAR (çalışan): bulgu önemi P1 = yanlış/eksik bilgi veya asıl içerik görünmüyor (resim yok, kesik metin, taşan başlık, yarım ürün yazısı); P2 = amaç/odak/çerçeve/renk anlamı bozuk; P3 = süs/denge.

## 9. En önemli 12 bulgu (kırpık dosyaları)

01 F50 kimlik kartlarında resim yok; 02 F34 talim başlıkları portreye biniyor; 03 F51 Thorgar metni "…" ile kesik; 04 F15 mağazada "Demo:…"; 05 F07 brifing ana düğme çerçeveye biniyor; 06 F20 zafer düğmeleri kopuk; 07 F41/F42 duraklat düğme malzemeleri ve düz anahtar; 08 F31 EN kahraman kartı unvan/yuva; 09 F26 SONSUZ plakası Ayarlar'ın üstüne biniyor; 10 F37 ustalık "0 / 100 düşman" çubuğa yapışık; 11 F30 ilk harita kilitli plakalar ve sis kenarı; 12 F13 inşa halkası yuvadan uzak.
