# Kalite envanteri (N78): 932x430, TR

Kaynak: ekran görüntüleri (açılış, harita, rehber z1-z2, 20 pencere, savaş, inşa halkası, düşman kartı, zafer, yenilgi, ikinci şans, duraklatma, Vakayiname) ve `kaynak/oyun.js` taraması.
**17 Ara (N86):** daha önce görülmeyen ekranlar test kancalarıyla açılıp görüntülendi (bölüm E). Yalnız iPhone'da denenmeyenler orada ayrıca yazılı. İlk notlar 16 Ara'dandır.

Tür: **kod** = yerleşim/hizalama/boyut/zamanlama/okunurluk/akış. **görsel** / **animasyon** = görünüşe dair (kural 5).

## A. Yerleşim ve okunurluk (kod; görsel beklemez)

| # | Ekran | Sorun | Tür |
|---|---|---|---|
| 1 | Zafer | "Kalan kale canı: %100" satırı "Tekrar oynama ödülü" başlığının üstüne biniyor | kod |
| 2 | Zafer | "Habercinin ilk hediyesi" yazısı düğmelerle ödüller arasına sıkışmış, çok küçük | kod |
| 3 | Rehber (z2) | Metnin son satırı "Tamam ›" ile çakışıyor, kutu metne göre büyümüyor | kod (N70-A) |
| 4 | Rehber | Metin ve unvan çok küçük (astigmat okuma ölçütü), portre metne yapışık | kod (N70-A) |
| 5 | Harita dönüşü | Rehber ile giriş ödülü/vurgular ortak sıraya bağlı değil | kod (N79) |
| 6 | Brifing | Sayfa dolu ve karışık; takviyeler düğme gibi görünmüyor; simge adları dibinde | kod (N71), kartlar için #20 |
| 7 | Brifing | Seviye "1" rozeti kilitli kahramanda; önizleme altında anlamsız 5 boş halka; "NORMAL" rozeti hizasız | kod (N70-B) |
| 8 | Kahraman detayı | Alt açıklamalar ve yetenek yazıları okunmayacak kadar küçük | kod |
| 9 | Şan Salonu / Başarımlar | 12 kart üst üste sıkışık, ilerleme sayıları çerçeve kenarında | kod |
| 10 | Mağaza | "Demo: fiyatlar örnektir" ve paket açıklaması çok küçük; "Tek seferlik teklif" görselin üstünde okunmuyor | kod |
| 11 | Savaş (inşa halkası) | Halka ekran kenarında HUD ve yetenek düğmesiyle çakışıyor | kod |
| 12 | Güç penceresi | Sol liste ince çizgili tablo gibi, satır yazıları küçük | kod (boyut), çizgiler #24 |
| 13 | Ayarlar | Anahtar altındaki "Açık" yazıları ve destek adresi küçük | kod |
| 14a | Ana menü | İç metinlerde sayılar altın rakam setiyle çiziliyor, cümle içinde farklı taban/renk duruyor (N83-b; tasarım kararı gerekiyor: altın rakam bilerek kurulmuştu) | karar |
| 15a | Ana menü | Ad + bölüm yazısı şövalye resminin üstüne zeminsiz biniyor (N83-c) | kod (yer) ya da görsel zemin |
| 16a | Ana menü | "English" / "Bilgi" etiketleri alt kenara yapışık (N83-d) | kod |
| 17a | Ana menü | "Günün savaşı hazır" kurdelesi kale kulelerinin üstünde (N83-e) | kod |
| 18a | Brifing | Başlık tacı/kurdelesi üstteki altın sayacının simgesini örtüyor (N84 eki) | kod |
| 19a | Sonsuz sonu | "DALGA DAYANDIN" yazısı altın ışığın üstünde okunmuyor | kod |
| 20a | Savaş (füzyon) | Füzyon sonrası çıkan kule adı yazısı üst sayaçların altında kalıyor | kod |
| 21a | Mağaza | İndirim kurdeleleri (%17/%33/%46) sandık görselinin üstüne biniyor (#10 ile birlikte) | kod |

## B. Görsel gerekli (tek ZIP olarak istenecek)

Hepsi şeffaf PNG/WebP (aksi yazılmadıysa), yazısız, mevcut lacivert-altın boyalı tarzda.

| # | Dosya | Boyut (px) | Nerede / nasıl | Seçerken bakılacak | Tarz örneği |
|---|---|---|---|---|---|
| 14 | `oneri_kurdele` | 340x340 | Kahraman seçiminde önerilen kartın sol üst köşesi; yazı kod ile üstüne | Köşeye çapraz oturmalı, düz alan yazıya yetmeli | `ana_kurdele` |
| 15 | `kimlik_metin_zemini` | 420x380 | Kimlik kartında metnin arkası (bugün kodla geçiş ve dikdörtgen) | Üstü tamamen erimeli, kart içine sığmalı, kenar çizgisi olmamalı | kimlik kartı çerçevesi |
| 16 | `vakayiname_yeni_seridi` | 900x160 | "Yeni sayfa eklendi" (bugün düz kırmızı etiket) | Parşömen şerit + mühür; ortada yazı alanı | Vakayiname kitabı |
| 17 | `vakayiname_rozet` | 96x96 | Haritadaki Vakayiname düğmesinde yeni sayfa işareti (N77) | 40 px'te seçilebilmeli | `ui` mühür görselleri |
| 18 | `sayfa_cevir_00..11` | 12 kare, 960x1200 | Vakayiname sayfa çevirme (N77-3) | Kareler aynı hizada, sayfa sırtı sabit, arka yüz kâğıt | açık kitap görseli |
| 19 | `ogretici_iz` | 48x48 | Kahraman sürükleme gösteriminde iz noktası (bugün gösterimde iz yok) | Altın boncuk, küçükte net | `sv_hedef` |
| 20 | `brf_takviye_karti` + `_secili` | 300x340 | Brifing takviye düğmeleri (N71) | Basılabilir durduğu belli olmalı; seçili halde parıltılı çerçeve ve onay. ŞU AN GEÇİCİ: `konusma_kutusu` geriliyor, bu görsel gelince değişecek | brifing çerçevesi |
| 21 | `bilgi_balonu` | 560x300 | Kule/Kışla bilgisi, seçeneğin yanında (N72-3); kahraman bilgisi | 9 parçaya bölünebilir düz kenar | `panel_kucuk` |
| 22 | `rozet_zemin_kirmizi` | 160x80 | Mağazadaki "+%17" köşe etiketi (bugün düz kırmızı kutu) | Kumaş/mühür dokusu | `ana_kurdele` |
| 23 | `agac_ad_plakasi` | 320x72 | Taç Ağacı dal adları (bugün düz koyu dikdörtgen) | Dar, iki satıra da uyan | Taç Ağacı arkaplanı |
| 24 | `satir_ayraci` | 800x16 | Güç penceresi ve listelerdeki düz çizgiler | İnce altın süs, uçları eriyen | pencere süsleri |
| 25 | `takvim_gun_karti` + `_bugun` + `_yedinci` | 260x360 | Giriş ödülü gün kutuları (bugün kodla kutu) | Üstte gün, ortada ödül, altta sayı alanı | pencere çerçevesi |
| 26 | `ustalik_cubuk` + `_dolu` | 420x36 | Ustalık ve başarım ilerleme çubukları (bugün ince kod çubuğu) | Yatayda uzatılabilir | `bar_cerceve_dost` |
| 27 | `ors_cubugu` + `ors_isaret` | 900x70, 30x100 | Demirci Örsü zamanlama çubuğu (bugün düz renkli dikdörtgenler) | Hedef bölgesi belirgin | mini örs arkaplanı |
| 28 | `rehber_vurgu` | 360x160 | Rehberin hedef düğme çevresindeki parıltı (bugün kod çerçevesi) | 9 parçaya bölünebilir, ortası boş | `sv_secim` |
| 29 | `perde_gecis` | 1920x1080 | Sahne geçişlerindeki perde (N76: kahverengi kare) | Koyu, desen sakin | açılış arkaplanı |
| 30 | `kazanim_parilti_00..07` | 8 kare, 512x256 | Başarım şeridinin üstünden geçen parıltı (bugün soluk paralelkenar gibi duruyor) | Yumuşak kenar, sert şekil yok | zafer ışıkları |
| 31 | `menu_dugme` + `_basili` | 640x120 | Duraklatma ve menü düğmeleri (`menuDugme`, bugün kodla çizim; kural 5, N84 eki) | Basılı hali ayrı, 9 parçaya bölünebilir | brifing düğmesi |
| 32 | `bildirim_muhru` | 96x96 | Etkinlikler sayı rozeti, çanta "yeni" noktası (bugün kod dairesi) | Ortada sayı alanı, 40 px'te net | `ui` mühür görselleri |
| 33 | `harita_zemin_parsomen` | 512x512, döşenebilir | Kodla üretilen parşömen zemini (dosyası yok; çim ve yolun dosyası var) | Ek yeri görünmemeli | kitap sayfası |
| 34 | `seviye_atlama_00..07` | 8 kare, 512x512 | Zaferde kahraman portresinin arkasında (D) | Ortası boş, yumuşak kenar | zafer ışıkları |
| 35 | `kilit_acilis_00..09` | 10 kare, 256x256 | Haritada yeni düğme/özellik açılırken (D) | Kilit kırılır, altın parçacık | `ui` kilit simgesi |
| 36 | `son_sahne` | 2532x1170 | 32. bölüm sonu konuşmasının arkasında (ayrı epilog sahnesi yok) | Tahtın arkasında buzun altına inen kapı; alt üçte bir yazıya uygun sade | zafer ve perde kartları |
| 37 | `vaka_isaret` | 128x128 | Vakayiname düğmesinin köşesinde okunmamış sayfa işareti (şimdilik kızıl mektup görseli) | Küçükte okunur mühür/kurdele | `kizil_muhur_mektup` |
| 38 | `vaka_yazildi_00..11` | 12 kare, 900x200 | "Yeni sayfa yazıldı" anı: parşömen açılır, tüy yazar, mühür basılır | Yazı alanı boş kalsın | kitap sayfası |

## C. Kodla çizilen, görünür ama görüntüde kusur seçilmeyen öğeler (kural 5 gereği karar bekliyor)

| # | Öğe | Kodda | Öneri |
|---|---|---|---|
| 31 | Kahraman sürükleme izi ve hedef halkası | `kahramanIz` | #19 + `sv_hedef` görseli |
| 32 | Bulut gölgesi, yumuşak ışık, kenar yumuşatma, vinyet, gökyüzü | `createCanvas` dokuları | Atmosfer efekti: görünür yama değil; istenirse görselle değiştirilir |
| 33 | Harita zemin dokuları (çim, yol, parşömen) | `generateTexture` | Görsel yoksa yedek; kullanılıp kullanılmadığı doğrulanmalı |
| 34 | Boss tanıtımı, mektup "Dokun!" halkası, düğüm halkaları | `showBoss`, `mektupGoster`, `stageNode` | Görüntüsü alınıp ayrıca değerlendirilecek |

`kule_zemin` prosedürel değil: `assets/kule_zemin.webp` dosyasından geliyor.

## D. Animasyonsuz "an"lar
Vakayiname yeni sayfa (#16, #18), kilit açılışı (haritada yeni düğme/özellik), kahraman seviye atlaması zafer ekranında (yalnız çubuk doluyor), unvan atlaması. Kilit açılışı ve seviye atlama görüntüsü alınmadığı için görsel isteği henüz yazılmadı.

## E. 32 bölüm ve ek ekran taraması (16 Ara, N82)

- 1-32 oynanarak tarandı (giriş, ilk dalga, yoğun an, sonuç). Kare kayması, eksik görsel (yeşil kutu) görülmedi. Tek hata penceresi asker animasyonuydu; düzeltildi. 24, 27-30, 32. bölümlerde bot süre içinde bitiremedi (sonuç ekranı yok).
- Yoğun anda hasar sayıları, "SEVİYE 3" ve "KATLİAM!" yazıları üst üste yığılıyor, yol okunmuyor (kod, A).
- EN: başarım şeridinde açıklama "Win a stage without the castle..." diye kesiliyor; "Unlocks after stage 16" çok küçük (kod, A).
- Pencere açıkken Etkinlikler rozeti ekranda kalıyordu: düzeltildi.
- Kızıl Ay, Sonsuz (brifing ve savaş), karşı saldırı seçimi, emanet töreni, mini oyun sonucu, boss şeridi (görsel, sorun yok) görüldü.
- #19 eski #31'i (kahraman izi) karşılıyor.
**N86 (17 Ara), tarayıcıda test kancalarıyla görüldü, sayfa hatası yok:**
- 24, 27, 28, 29, 30, 32: zafer ve yenilgi ekranları. 24 yenilgide ikinci şans penceresi açılıyor. Yenilgideki "Zafere {n} düşman" sayısı bütün kalan dalgaların toplamıdır (doğru).
- Haberci sandığı (küçük, büyük), mektup "Dokun!" ve alınışı, füzyon (halka, an, sonuç), Sonsuz sonu, satın alma onayı (demo penceresi), oyun bittikten sonra ana menü ve harita (ayrı bir "bitti" hâli yok).
- 32. bölüm: savaş öncesi 3, sonrası 3 konuşma, zafer, emanet, başarımlar.
- Çevrimdışı: yerel sunucu dışı her istek engellenerek açıldı; dışarıya hiç istek yok.
- Açılış ve giriş videosu kare kare: "Başla"ya basınca video küçük siyah bir kutu olarak menünün üstünde duruyordu; **düzeltildi** (ekran karışımı + yumuşak karartma).
- Geçişler (menü→harita, harita→brifing→savaş, savaş→zafer→harita): boş kahverengi kare yok; düz kareler karartma/açılma kareleri. Zafer→harita 0,25–0,45 sn.
- **Yalnız iPhone'da kalan:** açılış videosu ve "Başla" geçişi (SCREEN karışımı WebKit'te denenmedi), çevrimdışı uygulama açılışı, gerçek satın alma.
- N83-a: "OGUZHAN": yazı tipinde Ğ var, "Oğuzhan" kaydı tarayıcıda Ğ ile çiziliyor (ana menü ve harita denendi); büyük olasılıkla ad Ğ'siz girildi. iPhone WebKit'te denenmedi.
- Logodaki İngilizce slogan TR'de kalıyor (logo kararı; değiştirilmedi, N83-f).
