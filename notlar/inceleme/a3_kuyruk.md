# A3 kuyruğu (N173 göz turundan) — arayüz ekibi için

ANAYASA A3 sırası: üst çubuk, savaş HUD, brifing, kule kartı, mağaza/teklifler, zafer/yenilgi, harita, kahraman/taç ağacı, vakayiname, ayarlar/duraklat, açılış/giriş. Her grupta önce P1, sonra P2, P3. Kaynak: `bagimsiz/tur_N173.md` (numaralar aynı). Oyun kodu bu turda DEĞİŞMEDİ.

**Geçit kapsam notu (A0):** önce `araclar/yuvalar.json`'a eksik plakalar (bar_cerceve_dost, brf_kahraman_yuva, z_isik, dugme_yuvarlak, kahraman_*_portre, ganimet_*) ve geçit listesine ek ekranlar (giriş kimlik/kahraman/isim, öğretici, bos_*) eklenmeli; yoksa aşağıdaki düzeltmeler sonradan ölçülemez.

## 1 Üst çubuk / sayaçlar

- [ ] **F01 (P3)** harita, mağaza, tüm pencereler (üst çubuk) — "Güç 3.360" yazı kutusu plakadan %12 yüksek; bildirim rozetinde "6" sayısı kenardan %3 içeride _Neden:_ Plaka yazıya göre büyümemiş; rozet yuvası küçük (ANAYASA §4 plaka yazıya göre büyür) _Kanıt:_ tr_932x430/harita.jpg

## 2 Savaş HUD ve savaş sahnesi

- [ ] **F02 (P2)** savaş — Duraklat ikonu (üç dikey çubuk) duraklatma gibi okunmuyor, kale kapısına benziyor; sol ortadaki "26" madalyonunun ne olduğu etiketsizce belli değil; hız hapı "1×" ikon altına %3 boşlukla biniyor _Neden:_ Simge dili ve etiket yok; hap yuvası küçük _Kanıt:_ tr_932x430/savas.jpg
- [ ] **F03 (P2)** savaş (tüm bölümler), kule bilgi, inşa halkası, öğretici — Boş kule yuvaları bej taş elips çıkartması: renk/doku zeminle (çim, taş yol, ıslak liman, mor kemik) uyumsuz, kenarlar keskin, ışık/yansıma almıyor _Neden:_ "Dünyanın içinde mi / yapıştırılmış mı": yapıştırılmış (zemine uyarlanmış yuva yok) _Kanıt:_ tr_932x430/savas.jpg, kule_bilgi.jpg
- [ ] **F04 (P2)** savaş (stage 32), 4 dalga, tüm yuvalar dolu — Düşmanlar kulelerin 1/3-1/4 ölçeğinde, can çubukları ince; hangi dalganın ne kadar düşmanı olduğu belirsiz; yan yana yapılar üst üste biner _Neden:_ Ölçek ve okunurluk dengesi (her hâlde denge: dolu durum) _Kanıt:_ n173_tr_932x430/savas_kalabalik.jpg
- [ ] **F06 (P2)** öğretici (stage 1: tut.2-tut.6) ve ilk diyalog — Öğretici eli (eldiven) can sayacının üstüne biniyor; inşa halkası sol üst köşeye sıkışıp yuvalardan ve yoldan geçiyor; diyalog kutusu üç yuvayı örtüyor; "Atla" ve diyalog düğmesi panel çerçevesinden taşıyor; "1 / 2" plakasız, devam üçgeni metne yapışık _Neden:_ Odak ve göz yolu: ilk 30 sn en kritik anda yönlendirme yuvayı örtüyor _Kanıt:_ n173_tr_932x430/ogretici_2_menu.jpg, ogretici_3_secili.jpg
- [ ] **F05 (P3)** savaş (stage 32) — Sol üstte iki küçük mavi nokta artığı (ne olduğu belirsiz) _Neden:_ Efekt artığı ya da yetenek küresi _Kanıt:_ n173_tr_932x430/savas_kalabalik.jpg

## 3 Brifing

- [ ] **F07 (P2)** brifing (1/5/16/32) — Ana eylem "SAVAŞA BAŞLA / TO BATTLE" sağ altta: kılıç süsü alt çerçeve çizgisine biniyor, düğme çerçeveden <24 birim; EN'de yazı kızıl yüzün iki kenarına dayalı _Neden:_ "Düğme çerçevede mi" ve yazı-yuva oranı; ANAYASA §4 düğme çerçeveden ≥24 birim _Kanıt:_ tr_932x430/brifing_5.jpg, en_932x430/brifing_32.jpg, tr_844x390/brifing_32.jpg; kırpık n173_05
- [ ] **F08 (P2)** brifing takviyeler — Takviye fiyat plakalarında (120/150/60/İzle-Ad) ikon ve rakam birbirine ve plaka kenarına yapışık; "İzle" oynat ikonu kenara değiyor _Neden:_ k3/k4 sınıfı (plaka içi dengesiz); plaka_fiyat_uzun (11b H2) bekliyor _Kanıt:_ tr_932x430/brifing_5.jpg
- [ ] **F10 (P2)** brifing — İlk bakılan yer ortadaki metin bloğu ve harita küçük resmi; ana eylem sağ altta en kalabalık bölgede ve diğer düğmelerden büyük değil _Neden:_ Odak ve göz yolu: ilk bakılan yer ana eylem değil _Kanıt:_ tr_932x430/brifing_5.jpg
- [ ] **F09 (P3)** brifing — "NORMAL" etiketi plakasız (arkada yalnız ışık görseli, yazı kutusu yuvadan %16 taşıyor); orta blok 3 farklı renkte 7-8 satır (EN 8 satır), hiyerarşi yok; sondaki minik simge anlamsız _Neden:_ Plakasız etiket + yoğun metin _Kanıt:_ tr_932x430/brifing_5.jpg, en_932x430/brifing_32.jpg

## 4 Kule kartı ve inşa halkası

- [ ] **F11 (P2)** kule bilgi / kışla / dal bilgi — Kapat madalyonu panel sağ üst köşesine biniyor ve çerçeve dışına taşıyor _Neden:_ k6 sınıfı hâlâ var (çerçeve köşesi) _Kanıt:_ tr_932x430/kule_bilgi.jpg
- [ ] **F12 (P2)** kule bilgi — Kule kartı salt okunur: Yükselt/Sat gibi eylem yok, oyuncu "şimdi ne yapacağım" sorusunda kalıyor; satır biçimi tutarsız (Öncelik etiket/değer alt alta, Hasar/Menzil altın, Atış beyaz) _Neden:_ Odak/ana eylem yok; satır rolü tutarsız _Kanıt:_ tr_932x430/kule_bilgi.jpg
- [ ] **F13 (P2)** inşa halkası (kur_menu, kur_secili) — Halka seçili yuvadan ~600 px uzakta ve yuvayla bağı yok; kartlar halkada üst üste biniyor; fiyat plakalarında altın ikonu rakama yapışık _Neden:_ İnşa halkasında bilgi/yuva bağı kopuk (kalibrasyon vaka 08 sınıfı) _Kanıt:_ tr_932x430/kur_menu.jpg; kırpık n173_12
- [ ] **F14 (P3)** kule bilgi — Panel alt kenarı "Dalgayı Başlat" düğmesine yapışık _Neden:_ Boşluk yok _Kanıt:_ tr_932x430/kule_bilgi.jpg

## 5 Mağaza / teklifler

- [ ] **F15 (P1)** mağaza (hazine, boş kayıt dahil) — Hazinedar Corvin altında "Demo:…" yazısı hâlâ duruyor (kesik) _Neden:_ Yarım ürün ifadesi; mağaza reddi riski (ANAYASA §9, P11); geçit YASAK regex'i yakalamadı (kesik "Demo:…" yazısı kaçıyor olabilir) _Kanıt:_ tr_932x430/magaza_hazine.jpg, n173_tr_932x430/bos_magaza.jpg; kırpık n173_04
- [ ] **F16 (P2)** mağaza hazine — Dört paket kartının fiyat düğmeleri pencere alt çerçeve çizgisine değiyor _Neden:_ Düğme çerçevede değil (<24) _Kanıt:_ tr_932x430/magaza_hazine.jpg
- [ ] **F17 (P2)** mağaza — Hazine/Ayrıcalıklar sekmeleri başlık kurdelesinin kuyruğuna biniyor; pasif sekme kurdeleyle kesişiyor _Neden:_ Sekme sırası kurdele altında yer bulamamış _Kanıt:_ tr_932x430/magaza_hazine.jpg
- [ ] **F18 (P3)** mağaza — "EN ÇOK SEÇİLEN" hangi karta ait belli değil (plakasız, satırın üstünde); "+%17" kurdelesi kart dışına taşıyor; arka plandaki "SIN(IR KARAKOLU)" kurdelesi pencere kenarından yarım sızıyor (boş kayıt) _Neden:_ Plakasız etiket; arka plan sızıntısı _Kanıt:_ n173_tr_932x430/bos_magaza.jpg
- [ ] **F19 (P3 (ayarlar 97: P2))** mağaza, Şan Salonu, etkinlik, ayarlar — Dokunma hedefi <110: mağaza sekmeleri 277x101, 300x109; fiyat düğmeleri 218x105 (9 adet); Başla/Oyna 290x105; Şan Salonu sekmeleri 274x106; ayarlar 4 düğme 97 yükseklik; detay "Eğit/Yıldız" 102-104; kahraman terfi 97-99 _Neden:_ Dokunma ≥110 kuralı (A3 geçidi için ölçü) _Kanıt:_ kural_denetimi/dokunma_olcu.json (yerel)

## 6 Zafer / yenilgi / ikinci şans

- [ ] **F20 (P2)** zafer — "Tekrar" ve "Harita" düğmeleri panelsiz, rapor panelinin altında yüzüyor; ana panelden kopuk; ana panelle rapor panelinin yükseklikleri farklı _Neden:_ Düğme çerçevede değil; kompozisyon iki ayrı parça _Kanıt:_ tr_932x430/zafer.jpg; kırpık n173_06
- [ ] **F21 (P2)** zafer — "SONRAKİ BÖLÜM / NEXT STAGE" alt çerçeveye biniyor, kılıç süsü çerçeve çizgisini kesiyor; EN'de yazı yüzü dolduruyor _Neden:_ Düğme çerçevede değil _Kanıt:_ tr_932x430/zafer.jpg, en_932x430/zafer.jpg
- [ ] **F23 (P2)** yenilgi — "Dene: ..." uzun açık mavi yazı plakasız ve panel iç kenarına yakın, satır kırılımı kötü; "Tekrar" ve "Harita" eşit düz mavi: ana eylem öne çıkmıyor _Neden:_ Hiyerarşi ve plaka yok _Kanıt:_ tr_932x430/yenilgi.jpg
- [ ] **F25 (P2)** zafer — "CLOSEST CALL: The castle took no wounds" rapor panelinin iç kenarlarına dayalı küçük punto _Neden:_ Uzun metin: yazı-yuva _Kanıt:_ en_932x430/zafer.jpg
- [ ] **F22 (P3)** zafer — "SEVİYE 2!" XP çubuğuna yapışık, seviye hissi zayıf; "+30 DENEYİM" açık mavi (renk anlamı dışı); "TEKRAR OYNAMA ÖDÜLÜ" plakasız; şövalye kılıcı/pelerini panel çerçevesine biniyor _Neden:_ S5 renk anlamı; plakasız yazı _Kanıt:_ tr_932x430/zafer.jpg
- [ ] **F24 (P3)** yenilgi — Yırtık sancak kenarında mor hale, sağ üst ekrana yapışık _Neden:_ Dekupe artığı (T1) _Kanıt:_ tr_932x430/yenilgi.jpg

## 7 Harita

- [ ] **F26 (P2)** harita — Alt sekme yazıları ("Vakayiname", "Etkinlikler") plaka kenar süsüne dayalı; SONSUZ plakası Ayarlar düğmesinin üstüne biniyor (844'te daha belirgin) _Neden:_ Yazı yuvadan büyük; plakalar çakışıyor _Kanıt:_ tr_932x430/harita.jpg, tr_844x390/harita.jpg; kırpık n173_09
- [ ] **F27 (P2)** harita — Sağ sütundaki madalyonlar (hazine sandığı, pusula-güneş, sonsuz) etiketsiz; pusula madalyonu koyu/soluk, ne olduğu anlaşılmıyor; yanlarındaki plakalar yazıya göre değil _Neden:_ Odak/tıklanacak yer belli değil _Kanıt:_ tr_932x430/harita.jpg
- [ ] **F29 (P2)** harita, Şan Salonu sekmeleri, etkinlik, run/ustalik — Okuma ölçüsünün (39 px) altında yazı: TR 86 yazı / EN 139 yazı (harita sağ plakalar, Şan Salonu sekmeleri 37 px, etkinlik kart satırları, EN run/ustalik kule adları 38 px) _Neden:_ 844x390'da yazı küçültülerek sığdırılmış (ANAYASA §4) _Kanıt:_ tr_844x390/ihlaller.json, en_844x390/ihlaller.json (yerel)
- [ ] **F30 (P2)** ilk harita (rehber açık) — Rehber diyaloğu bölüm 1 düğümünü örtüyor, tıklanacak yer belli değil; kilitli bölüm sayıları ve sağ plakalar ("İlk zaferden sonra açılır") çok soluk ve küçük; sağdaki sis maskesi dikey düz kenarla bitiyor; "Rehberi geç" plakasız, küçük _Neden:_ Odak ve göz yolu; kodla maske _Kanıt:_ n173_tr_932x430/harita_ilk.jpg; kırpık n173_11
- [ ] **F28 (P3)** harita — Sol kenarda yarım düğüm (15) ve yıldız şeridi kesik; kırmızı düğümler (20/24/28/32) ve "?" rozetleri açıklamasız _Neden:_ Yarım öğe; renk anlamı açıklanmamış _Kanıt:_ tr_932x430/harita.jpg

## 8 Kahraman / taç ağacı / çanta / ganimet / başarım / etkinlik

- [ ] **F34 (P1)** etkinlik > Talimler — "DEMİRCİ ÖRSÜ / OKÇU TALİMİ / HAZİNE MAHZENİ" başlıkları portre madalyonunun alt kenarına biniyor, harfler kesiliyor; madalyon kartın iç çerçeve çizgisini kesiyor _Neden:_ Yazı yuva dışında; geçit bu plakayı (brf_kahraman_yuva) yuvalar.json dışı tutuyor _Kanıt:_ tr_932x430/etkinlik_talim.jpg; kırpık n173_02
- [ ] **F31 (P2)** kahraman — Kart unvanı ("Demir Şövalye", EN "The Iron Knight" / "Mountain Smith") kart yuvasının iki kenarına dayalı; EN'de "Barracks master" iki satıra kırılıp "Develop" düğmesine <20 px; "Geliştir" düğmeleri kart alt süsüne biniyor _Neden:_ Yazı yuvadan büyük (k2 sınıfı); düğme çerçevede değil _Kanıt:_ tr_932x430/kahraman.jpg, en_932x430/kahraman.jpg; kırpık n173_08
- [ ] **F32 (P2)** çanta (dolu) — Kapat madalyonu 6. ganimet kutusuna ve "!" rozetine biniyor; Silah/Zırh/Tılsım yuvaları ve eşya zeminleri düz mavi yüz; sağ/sol alt yarı boş; 8/8 eşyada "!" rozeti _Neden:_ Düz yüz (vaka 15); boş durum S6 _Kanıt:_ tr_932x430/canta_dolu.jpg
- [ ] **F33 (P2)** taç ağacı — Ahşap ad plakaları farklı boy/yükseklikte, hizasız; "Okçu Ustalığı" yazısı plaka kenarına dayalı; başlık ve açıklama plakasız, parlak yaprak üstünde okunurluk düşük; ilerleme çubuğu boş ve anlamsız _Neden:_ Aynı rol aynı ölçü (≤%5); plakasız yazı _Kanıt:_ tr_932x430/tac_agaci.jpg
- [ ] **F35 (P2)** etkinlik > Seferler — "Başla" düğmeleri kart iç çerçeve çizgisine <24 birim; Günün Savaşı simgesi ince çizgi güneş, diğer ikisi boyalı madalyon (tek simge dili bozuk); pasif "Talimler" sekmesi koyu _Neden:_ S1 simge dili; düğme çerçevede değil _Kanıt:_ tr_932x430/etkinlik.jpg
- [ ] **F36 (P2)** Şan Salonu > Başarımlar — Kart yazıları kart yuvasının kenarına dayalı (Kusursuz Savunma 4 satır, Yüz Kule); "Komutan Avcısı 6/6" tamamlanmış ama ödül alma/Tamamlandı işareti yok ve üstte "Kazanılan 0/20" çelişkisi; sayfalama yalnız alt çerçeveye binen küçük ▶; kart yüzleri düz mavi _Neden:_ Yazı-yuva; tutarsız sayı; düz yüz _Kanıt:_ tr_932x430/basarim.jpg
- [ ] **F37 (P2)** Şan Salonu > Ustalık — "0 / 100 düşman" ilerleme çubuğuna yapışık ve çubuk ince/boş; başlık ve "Henüz kademe yok" aynı punto; dokuz satır aynı boş durum, kartsız yer tutucu liste _Neden:_ Boş durum S6; hiyerarşi _Kanıt:_ tr_932x430/ustalik.jpg; kırpık n173_10
- [ ] **F38 (P3)** Şan Salonu (4 sekme) — Sekme yazıları 37-38 px (39 altı) _Neden:_ Küçük yazı _Kanıt:_ tr_844x390/emanet.jpg

## 9 Vakayiname

- [ ] **F39 (P2)** vakayiname — Kitap tam ekran değil: iki yanda ~%9 düz siyah bant; sol sayfa alt dördüncü, sağ sayfa alt üçte bir boş _Neden:_ Kompozisyon: ekranı doldurmuyor (kitap masası 11d) _Kanıt:_ tr_932x430/vakayiname.jpg
- [ ] **F40 (P3)** vakayiname — Kapat madalyonu kitabın üstünde yüzüyor, süs dilinden kopuk _Neden:_ Yapıştırılmış _Kanıt:_ tr_932x430/vakayiname.jpg

## 10 Ayarlar / duraklat / giriş ödülü

- [ ] **F41 (P2)** ayarlar, duraklat — Müzik/Efekt anahtarlarının yeşil dolgusu düz yeşil dikdörtgen (kodla); etiketler plakasız _Neden:_ Düz yüz; 11b H4/H5 anahtar_dolgu bekliyor _Kanıt:_ tr_932x430/ayarlar.jpg, duraklat.jpg; kırpık n173_07
- [ ] **F42 (P2)** ayarlar, duraklat — "Kapat" ve "Yeniden Başla" gri metal bulanık yüz: pasif/devre dışı gibi okunuyor (S5 gri=pasif); duraklatta üç düğme üç malzeme _Neden:_ Renk anlamı _Kanıt:_ tr_932x430/ayarlar.jpg, duraklat.jpg
- [ ] **F43 (P2)** ayarlar — İlerlemeyi Sıfırla/Kapat alt çerçeveye <24; dokunma yüksekliği 97; e-posta düz altın yazı, bağlantı mı belli değil _Neden:_ Düğme çerçevede değil _Kanıt:_ tr_932x430/ayarlar.jpg
- [ ] **F44 (P2)** giriş ödülü (takvim) — Yedi kart pencerenin iç genişliğine sığmıyor (1. ve 7. kart köşe süsü çerçeveye değiyor); "1. Gün/7. Gün" yazıları kurdele üst kenarında, 7. gün tacıyla çakışıyor; 7. kartta sert kesik ışık şeridi _Neden:_ Yazı yuvadan büyük; kart sırası pencereden taşıyor _Kanıt:_ tr_932x430/takvim.jpg
- [ ] **F45 (P2)** giriş ödülü (takvim) — Hangi gün bugün ve "Al"ın hangi karta ait olduğu belli değil; "İkiye Katla" ikon+yazı düğme yüzünü dolduruyor; "Al" yüzü lekeli _Neden:_ Odak; k4 sınıfı _Kanıt:_ tr_932x430/takvim.jpg
- [ ] **F46 (P3)** duraklat — Panel gövdesi koyu kahve-mor, diğer pencereler lacivert; alt üçte biri boş _Neden:_ Malzeme tutarlılığı _Kanıt:_ tr_932x430/duraklat.jpg
- [ ] **F47 (P3)** duraklat — Panel içi denge: üst düğmeler küçük, ayar bölümü ince çizgiyle ayrılmış; etiketler plakasız _Neden:_ Plakasız yazı _Kanıt:_ tr_932x430/duraklat.jpg
- [ ] **F56 (P3)** pencere sesleri (ses kolu) — Malzeme sesi yalnız mağaza (sandık menteşe/sikke), ayarlar (deri hışırtı), brifing/vakayiname (parşömen), taç ağacı (taş adım + plaka), kahraman (taş kaydırma) açılışında çalıyor; takvim, çanta, başarım, etkinlik, duraklat açılışında malzeme sesi yok ve kapanışta hepsinde genel "pencere_kapanis" _Neden:_ S4 ses dili: her etkileşimin sesi malzemesine uygun olmalı _Kanıt:_ n173_ses_pencere_kg4_ses.json (yerel)

## 11 Açılış / giriş / öğretici

- [ ] **F50 (P1)** giriş: kimlik seçimi (3 kart) — Üç kimlik kartında resim yok: resim yuvası ince gökyüzü şeridi, iç alanı düz koyu mavi metin kutusu kaplıyor; kutular dengesiz (kart1 6 satır kenara dayalı, kart2-3 yarısı boş) _Neden:_ Kart amacı olan resim görünmüyor; yazı-yuva dengesi _Kanıt:_ n173_tr_932x430/giris_kimlik.jpg, n173_en_932x430/giris_kimlik.jpg; kırpık n173_01
- [ ] **F51 (P1)** giriş: kahraman seçimi — Thorgar kartı açıklaması "…" ile kesik ("kurma ve yükseltme…"): bilgi kaybı (EN'de 4 satıra sığıyor) _Neden:_ Uzun metin durumu; kısaltma anlam kaybı _Kanıt:_ n173_tr_932x430/giris_kahraman.jpg; kırpık n173_03
- [ ] **F48 (P2)** açılış — TR dilinde logo ve slogan İngilizce ("Dynasty Siege · Betrayed. Besieged. Avenged."), oyunun TR adı "Hanedan Kuşatması" hiçbir yerde görünmüyor _Neden:_ Yerelleştirme/marka kararı (T7) _Kanıt:_ n173_tr_932x430/acilis_bekle.jpg
- [ ] **F49 (P2)** açılış — Sağ altta "English" ve "Bilgi" madalyonları küçük, ikonları belirsiz, etiketleri plakasız _Neden:_ Dokunma/okunurluk _Kanıt:_ n173_tr_932x430/acilis_bekle.jpg
- [ ] **F52 (P2)** giriş: kahraman seçimi — "ÖNERİLEN / RECOMMENDED" kurdelesi kart çerçevesinden 12-18 px taşıyor ve kahramanın tüyüne biniyor; Aldric ad satırı diğer üç addan küçük (aynı rol farklı ölçü) _Neden:_ Yazı yuvadan büyük; aynı rol aynı ölçü (≤%5) _Kanıt:_ n173_tr_932x430/giris_kahraman.jpg
- [ ] **F53 (P2)** giriş: isim — İsim kutusunun yazılabilir olduğu belli değil (imleç/kalem yok); arma ile kutu arası boşluk, "Devam" paneli dışında _Neden:_ Tıklanacak yer belli değil _Kanıt:_ n173_tr_932x430/giris_isim.jpg
- [ ] **F54 (P2)** boş durum pencereleri (etkinlik) — Kilitli etkinlik kartı metni ("İlk bölümü geçince açılır") panel iç kenarından 9-10 px taşıyor _Neden:_ Yazı yuvadan büyük _Kanıt:_ n173_tr_932x430/olcu.json (bos_etkinlik)
- [ ] **F55 (P3)** perde kartı (savaş girişi) — "I. PERDE Kıvılcım" başlığı sol alttaki HUD kahraman portresinin üstüne biniyor; karartma altında HUD hayaleti _Neden:_ Animasyon ortası kare: başlık HUD ile aynı alanda _Kanıt:_ n173_tr_932x430/perde_ve_diyalog.jpg


## KALAN ISLER (mesai sonrasi) — kol-takim
1. rol_boyutu (n117 birlesik 2 ihlal): kok neden bulundu ve duzeltildi: ogretici kartinda konusan adi 39 (rol pencere_basligi 44/48 ister) ve giris kahraman kartinda pasif metin 42 (govde 39 ister; z() YK ile 42 uretiyor). Duzeltme commit'te; dogrulama: giris_*, ogretici_1-6, harita tr,en 932x430 rol_boyutu 0. Tam tr,en 932x430 ve 844x390 geciti mesai sonrasi kosulmali. Geciti artik her sapma icin "ROL_BOYUTU rol fs xN ekranlar [...]" yazdiriyor.
2. N176-1 harita devam seridi: yapildi (harita_devam tr,en 0, 1:1 baktim). Eksik: 844x390 harita_devam goz kontrolu.
3. N176-2 harita sol kenar yarim dugum: kok neden: dugumKesmesiz yalniz x=sol cizgisini sayiyordu, ekran kenari (0) ve yildiz seridi genisligi sayilmiyordu; dugumler ~150 aralikli oldugundan kaydirma ile hicbir konumda yarim dugumsuz kalmak mumkun degil. Cozum: dugumSolSon(): sol kenara yaklasan dugum yumusakca soner (ya tam gorunur ya tam disarida). Geciti: harita/harita_bas/harita_dar icin DUGUM_YARIM olcumu eklendi (tr 932 0; en harita_bas ve 844 koşulmadı). Ayrica geniş harita yokken (minScroll) ilk dugum kesilmesin diye minScroll duzeltildi. Mesai sonrasi: 844x390 + en dogrula, 1:1 once/sonra gorsel kaydet (notlar/inceleme/kullanici_gorsel).
4. N176-3 zafer RAPOR paneli: panel zaten icerige gore (N153-j: H = 120+178+...); EN zafer 1:1'de icerik panelin ~%90'ini dolduruyor, TR ve kule satirli durum eksik dogrulama. Gecide "panel icerigi >%60 bos" olcusu yazilmadi. Yapilacak: tr zafer + kule satirli rapor 1:1, olcu.
5. a3_kuyruk P2 kalani: F07 (SAVASA BASLA kilic uclari alt cerceve), F20, F13, F17, F18, F22-F28, F30, F32-F33, F36-F37, F39-F49, F56. Ayrinti: a3_kuyruk_durum.md.
6. tr,en 844x390 tam kosu: son kosuda tr rol_boyutu 2 (yukaridaki kok neden), en kosusu bitmedi; yeniden kos, mandal anahtarlarini guncelle.
7. Oyun ici "iyi olanlar" kilidi (N176): savasta bos yuvalar sonuk, '+15 Sonraki Dalgayi Cagir', zaferde iki bilgi ayri satir+simge, odul karti etiketli: gerileme testine alinacak.
