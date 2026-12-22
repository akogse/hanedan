# Kırmızı takım denetimi: ANAYASA neyi kapsamıyor? (22 Ara 2026)

Yöntem: ANAYASA.md (tamamı) ve `anayasa_kapsam.md` okundu; oyun headless Chrome (playwright, `kalite_gecidi.py` altyapısı, 932x430, 667x375, 430x932) ile çalıştırıldı; ilk kurulum akışı (kayıtsız) ve kayıtlı oyuncu akışı (savaş, kalabalık, yakınlaştırma uçları, duraklat, zafer, yenilgi, harita, mağaza, kahraman, çanta, ayarlar, takvim, taç ağacı, brifing) kare olarak alındı; kaynak (`kaynak/oyun.js`, `codemagic.yaml`, `package.json`, `araclar/www_hazirla.js`) tarandı; Apple/Google güncel durumu için web araması yapıldı (iki sorgu; sonuçlar "web" ile işaretli, kalanı genel bilgi ve işaretlidir).
Sınırlar (dürüstlük): gerçek cihaz yok; yalnız TR görüntü alındı (EN yalnız kaynak metinlerinden okundu); AdMob/ATT/UMP/IAP yalnız web derlemesinde çalışmadığı için KOD okumasıyla değerlendirildi ("kod" işareti); kare tablosunda HATA paneli görünen kareler (`h_*`) benim tarama betiğimin kendi hatasıdır (kanıt karelerinde kırpıldı); panel varlığı K07'de ayrı madde.
Önem: P1 = ret ya da kayıp riski, yayın öncesi kural şart; P2 = oyuncu etkisi/inceleme riski, A3–A5 içinde kural; P3 = rekabet farkı/ileri tarih.

## Özet
- 50 madde: P1 = 8, P2 = 30, P3 = 12.
- Kanıt kareleri: `notlar/inceleme/kullanici_gorsel/kt_*.jpg`.

## Maddeler

### A. İlk izlenim ve öğretici
**K01 (P1) Paket boyutu bütçesi yok.** Neden: `www_hazirla.js` `assets` (685 MB: ktx2 469 MB, webp 191 MB), `canli` 51 MB, `ses` 31 MB, `acilis` 8 MB ≈ 775 MB'yi tek pakete koyuyor. Google Play temel modül 200 MB sınırını aşar (Play Asset Delivery gerekir, yoksa derleme/yükleme reddi); Apple'da 200 MB üstü hücresel indirme uyarısı, indirme terki, her güncellemede büyük fark. Kanıt: `du -sh assets canli ses acilis`; `capacitor.config.json` webDir=www; `codemagic.yaml`'da asset pack yok. Öneri: ANAYASA §10'a "indirme boyutu bütçesi" (ör. ilk indirme ≤150 MB, kalan on-demand/PAD) + geçit denetimi (AAB temel modül boyutu, IPA boyutu). Test: derleme sonrası boyut ölçümü, eşik aşımı kırmızı.

**K02 (P1) Soğuk açılış süresi için ölçülü hedef yok.** Neden: G1 yalnız "ilk dokunuş ≤10 sn" der. Ölçtüm: hızlı masaüstünde açılışta dokunulabilir ekrana 9,4–10,0 sn, tam hazır 11,0–11,4 sn; ilk ~1 sn tam siyah, ardından yalnız toz parçacıkları (kt_acilis). Gerçek orta sınıf telefonda daha uzun olması beklenir; yükleme ilerlemesi/ipucu yok. Öneri: orta sınıf hedef cihazda (K20'deki liste) soğuk açılış ≤6 sn, ilk 1 sn'de marka karesi, ilerleme göstergesi; `ilk10dk_olc.py`'ye soğuk açılış kapısı. Önem P1 (ilk izlenim + terk).

**K03 (P2) "Başlamak için dokun" ipucu sağ üst köşede küçük.** Kanıt: kt_acilis_ilk_ekran.jpg (sağ üst, logoya göre çok küçük, başparmak bölgesi dışı). Neden: ilk dokunuş keşfedilemezse terk; S1/B4.2 "ana eylem başparmak bölgesi" kuralı bu ekranı tutmuyor. Öneri: ipucu alt orta, nabız animasyonlu, ≥ gövde boyu; geçide "açılış ekranı tek eylem" göz sorusu.

**K04 (P2) Ürün adı/logo/slogan yerelleştirme politikası yok.** Kanıt: TR cihazda logo "Dynasty Siege" ve slogan "Betrayed. Besieged. Avenged." İngilizce (kt_menu_bilgi_english.jpg); `capacitor.config.json` appName "Dynasty Siege", mağaza TR adı "Hanedan Kuşatması". H2 yalnız karakter/yer adlarını kapsıyor. Neden: ana ekranda dil karışımı, mağaza adı ile cihazdaki ad farklı (kullanıcı uygulamayı bulamaz), marka araması tek ada bağlı. Öneri: "marka adı = logo = ana ekran adı = cihaz simge adı" tablosu; slogan TR'de yerel; Test: geçit "logo metni dil uyumu".

**K05 (P1) İzin/rıza sırası ve konumu tanımsız (kod).** Kanıt: `reklamBaslat()` (oyun.js ~14299): `AdMob.initialize()` rıza formundan ÖNCE çağrılıyor; UMP ve ATT penceresi `deviceready`'de soğuk açılışta hemen, tanıtım/ön açıklama ekranı olmadan çıkıyor; ayarlarda "gizlilik seçenekleri / rıza tercihini değiştir" girişi yok (kt_ayarlar.jpg: yalnız müzik, efekt, dil, destek, sıfırla, kapat). Neden: Google UMP `isPrivacyOptionsRequired` olduğunda giriş noktası şart; Apple 5.1.2 ATT öncesi ön açıklama önerilir; oyuncu ilk 10 sn'de sistem pencereleriyle karşılaşır (ret ve ilk izlenim riski). Öneri: §8'e "rıza sırası ve yeri" kuralı: ilk zafer sonrası, ön ekran, initialize rıza sonrası, ayarlarda tercih girişi; test: sahte `requestConsentInfo` ile sıra testi (kod testi) + ayar girişi geçit kontrolü.

**K06 (P3) Hata raporlamanın (Sentry) rıza/ret davranışı sınanmıyor.** Kanıt: `Rapor` (oyun.js 3722–3795) kurulum kimliği üretip rıza kapısı olmadan gönderiyor; `rapor_anonim` kontrolü yalnız anonimliği bakar. Neden: AB'de cihaz tanımlayıcı + IP, gizlilik etiketi/Data Safety beyanı ile tutarlılık. Öneri: rıza reddedilirse raporlama kapalı mı testi; beyanda "Crash data, Device ID".

**K07 (P2) HATA paneli mağaza paketinde de açılabilir.** Kanıt: `hataGoster` (oyun.js 3819–3841): `Rapor.acik` yoksa (DSN boş ya da `SENTRY_DSN` ortam değişkeni unutulursa; `www_hazirla.js` yalnız uyarı yazar) oyuncuya ham yığın izli kırmızı monospace panel çıkar; sol altta 70vw, savaş düğmelerini örter (benim taramada tüm `h_*` karelerinde göründü). ANAYASA §14 "hata ekranı yok" ama test yalnız geliştirme hâlini sayıyor. Öneri: `dagitim:1` derlemede panel kodu çıkarılsın; DSN boşsa derleme KIRMIZI; geçit "dağıtım derlemesinde #hataKutu üretilemez".

**K08 (P1) Test reklam kimlikleri yayına gidebilir.** Kanıt: oyun.js 14292–14298 `deneme: !0` ve Google'ın test kimlikleri (`ca-app-pub-3940256099942544/...`); kodda "yayından önce değiştirilecek" notu var, `gerileme.py`'de bu değeri denetleyen kontrol yok (arandı, bulunmadı). Neden: test reklamıyla yayın = gelir yok ve AdMob politikası ihlali (test kimliğiyle canlı), yanlış gerçek tıklama riski ters yönde. Öneri: §9'a "dağıtım derlemesi: deneme:false, gerçek kimlik, app-ads.txt, Apple/Google reklam birimi eşleşmesi" + gerileme kontrolü.

### B. Mağaza uyumu ve hukuk
**K09 (P1) Yaş derecesi sistemi ve yaş sinyali yasaları (web).** Apple yaş derecelerini 4+/9+/13+/16+/18+ olarak yeniledi, yeni zorunlu sorular (uygulama içi kontroller, yetenekler, tıbbi/sağlık, şiddet) 31 Ocak 2026'ya kadar yanıtlanmalıydı; yanıtsız uygulamanın güncellemesi bloklanır. Bölge yasaları gerektirdiğinde Declared Age Range (Apple) ve Play yaş sinyali API'si ile yaş kategorisi kontrolü istenir. ANAYASA B7.7 ve `anayasa_kapsam.md` "yaş derecesi anketi: insan" der; sohbet (UGC), ödüllü reklam ve IAP birlikte hangi derece sınıfını doğurur, yeni anket yanıtları ve yaş-sinyali kararı yazılı değil. Öneri: `magaza/yas_derecelendirme.md` yeni sisteme göre yeniden; sohbet/ittifak için "yalnız 13+/16+" kararı; yaş sinyali bölge listesi; test: yanıt tablosu ile oyun özellikleri çapraz kontrol (metin_mantik gibi).

**K10 (P1) Android hedef API ve Faturalama Kütüphanesi son tarihleri geçti (web).** Google: yeni uygulama/güncelleme API 36'yı hedeflemeli; mevcut uygulamalar için 31 Ağu 2026 (uzatma 1 Kas 2026); Play Billing Library 8 ve üstü de 31 Ağu 2026 (uzatma 1 Kas 2026; başka bir kaynak farklı tarih veriyor, doğrulanmadı). Bugün 22 Ara 2026. `codemagic.yaml` targetSdk 36'yı yazıyor ama `cordova-plugin-purchase` 13.20.1'in hangi Billing sürümünü getirdiği doğrulanmamış; AAB'de yalnız `.so` listelenir. Öneri: derleme sonrası AAB denetimi (manifest targetSdk, bağımlılık ağacında `billing` ≥ 8, 16 KB hizası `check_elf_alignment`) ve Play Console "pre-launch" raporu eşiği; §9'a her çeyrek "politika tarih taraması".

**K11 (P2) Android geliştirici doğrulaması ve hesap güvenliği.** Google 2026'da Play uygulamalarının Play Console'da kayıtlı olmasını şart koştu (web: "Updated policies"); ANAYASA §9 bunu, imza anahtarı yedeğini, Play uygulama imzalama ve Apple sertifika devrini içermiyor. Öneri: §12'ye "anahtar/sertifika yaşam döngüsü" (yedek, süre sonu takvimi, ikinci yönetici) maddesi; test: takvim kaydı.

**K12 (P2) AB yükümlülükleri (genel bilgi, doğrulanmadı).** Digital Services Act "tacir" durumu (mağazada adres/telefon/e-posta herkese açık), Avrupa Erişilebilirlik Yasası (28 Haz 2025'ten beri tüketici e-ticaret arayüzlerine; mağaza ekranları kapsamda sayılabilir, mikro işletme muafiyeti var). ANAYASA §13 bunu anmıyor. Öneri: işletme türüne göre muafiyet kararı yazılsın (`magaza/uyum_listesi.md`), muaf değilse mağaza ekranı erişilebilirlik kontrolleri.

**K13 (P2) Apple "Accessibility Nutrition Labels" ve Play erişilebilirlik beyanı (genel bilgi, doğrulanmadı).** Apple 2025'te ürün sayfasında erişilebilirlik özellikleri beyanını açtı (başta isteğe bağlı, ileride zorunlu olacağı duyuruldu); oyun tuval olduğu için VoiceOver/Dinamik Yazı/Ses Kontrolü beyanı "hayır" olacak. Öneri: hangi özellikleri beyan edeceğimiz (altyazı, yeterli kontrast, hareket azaltma, renk dışı ayırt etme) önceden kararlaştırılıp §13'e yazılsın.

**K14 (P2) Abonelik koşulu bağlantısı platforma uygun değil (kod).** Kanıt: oyun.js 19308: "Kullanım Şartları" düğmesi her platformda Apple'ın standart EULA'sına gidiyor; Android'de Play için kendi koşullarımız gerekir; `a5_kullanim_kosullari` bekleyen. Gizlilik bağlantısı kişisel `akogse.github.io` (ANAYASA §15.1 yeri değiştiriyor). Öneri: B7.6'ya "koşul URL'si platforma ve dile göre, mağaza metniyle aynı" + URL canlılık testi (zaten `gizlilik_destek`'te var, koşulları da kapsasın).

**K15 (P1) Abonelik kartında fiyat+dönem+yenileme kart yüzünde doğrulanmıyor.** Kanıt: kt_magaza_ayricalik.jpg: "Hanedan Üyeliği" kartında yalnız "₺149,99" var, "/ ay" ve "otomatik yenilenir" kart yüzünde yok; açıklama (`mg.aboneMetni`, 19 birim yazı) kartın altında ayrı satırda. Apple 3.1.2: fiyat ve süre en belirgin olmalı, vaat ("Hemen 300 elmas, 30 gün her gün 150" = toplam değer) açık hesaplanmalı. ANAYASA B7.6 yazar, gözle denetleyen ölçü yok. Öneri: ölçü: abonelik kartında dönem ve fiyat aynı satırda, punto ≥ ödül yazısı; geçit "abonelik kartı: dönem metni görünür ve ≥ 39 px". (Not: kartın alt bölümü tarama karelerimde örtüldü; bu yüzden "doğrulanamadı → test eksik" olarak yazıldı.)

**K16 (P2) Satın alma iade/iptal sonrası hak düzeltme yok.** Kanıt: kodda ve sunucuda iade/iptal (voided purchase, Apple REFUND/REVOKE, abonelik süresi bitti) işleyen yol aranmadı, bulunmadı. Neden: iade edilmiş elmasla harcamaya devam (dolandırıcılık) ya da haksız kesinti şikâyeti. Öneri: §7/§10'a "iade ve iptal olayları" kuralı; sunucu tarafı bildirim uç noktası ve test.

**K17 (P2) Bekleyen/onay gerektiren satın alma durumları.** Apple "Satın Almak İçin Sor" ve Play "bekleyen işlem" durumlarının oyun içi gösterimi tanımlı değil (ANAYASA §10 yalnız "yarıda kalma"). Neden: aile hesabında ödeme onaylanmadan hak verilirse/verilmezse destek ve ret. Öneri: bekleyen durum için sanatlı ekran (S6) ve test (sahte `pending`).

**K18 (P3) Paket bonus yüzdeleri ve "En çok seçilen" iddiası sabit.** Kanıt: kt_magaza (h_tr_magaza_hazine): +%17/+%33/+%46 elde yazılı, demo fiyatlarıyla doğru (600/149,99 tabana göre) ama gerçek yerel fiyat kademelerinde farklı çıkabilir; "En çok seçilen" etiketi veriye bağlı değil. Neden: yanıltıcı iddia (Apple 2.3, Play yanıltıcı sunum). Öneri: bonus yüzdesi mağaza fiyatından hesaplanır ya da yazı kaldırılır; "en çok seçilen" gerçek satış verisiyle (G5 kapsamına).

**K19 (P3) Yapay zekâ üretimi varlıkların hukuki konumu.** ChatGPT görselleri ve ElevenLabs sesleri: ABD'de salt YZ çıktısı telif koruması bulamayabilir (marka/ticari koruma ve "kopyalayan" riski, bkz. B8.7 depo açık). Öneri: §11'e "varlık sahipliği dosyası": insan düzenlemesi/özgün unsur kaydı, lisans sürümü ve tarih; Apple 5.2 fikri mülkiyet itirazına karşı belge.

### C. Anlaşılırlık ve okunurluk
**K20 (P1) "En zayıf hedef cihaz" tanımsız; bellek bütçesi sayısız.** Kanıt: `PROJE_DURUMU.md`: açılış ~514 MB, savaş ~712 MB; ANAYASA §10 "en zayıf hedef cihazda" der ama cihaz listesi/sayı yok; iOS 2–3 GB cihazlarda ve Android 3–4 GB cihazlarda 700 MB üstü sistem tarafından öldürülme riski. Öneri: hedef cihaz listesi (ör. iPhone XR/SE2, Android 4 GB Mali-G52) + bütçeler (savaş tepe belleği ≤ 500 MB, ilk 30 dk'da çöküş ≤ %0,5) + `akis_perf.py`/`uzun_oturum.py` geçide; çökme eşiği §12'de (≥%1) mağaza sonrası, öncesinde değil.

**K21 (P2) Düşman/dost ve düşman/zemin ayırt edilebilirliği ölçülmüyor.** Kanıt: kt_renk_koru_yanyana.jpg ve normal kare: yağmurlu, sisli zeminde düşman ve kışla askerleri benzer boy/ton, birimler 25–30 css px; HP çubukları 4–6 px yüksekliğinde. Geçit yalnız YAZI kontrastını ölçer. Neden: Bloons/Kingdom Rush birim silüetini zeminden ayırır (kontur/gölge). Öneri: savaş sahnesi için "birim kontrastı" ölçüsü: birim ortalama parlaklığı/zemin ΔL ≥ eşik, kontur kalınlığı; test: `kule_siluet.py` benzeri düşman siluet kontrastı.

**K22 (P2) Kalabalık savaş senaryosu otomatik değil.** Kanıt: kendi taramam 60 düşmanı tek noktaya yığdığında (yapay) üst üste binip okunamaz küme oluştu; geçit ise durağan/az birimli kareleri ölçer. Öneri: en kalabalık dalga için doğal oynatım karesi (ör. 25. saniye, en yüksek eşzamanlı düşman sayısı) + eşzamanlı birim, efekt ve hasar sayısı tavanları + okunurluk ölçüsü (HP çubuğu çakışma yüzdesi). (Not: bu kare yapaydır; yalnız boşluk kanıtı.)

**K23 (P2) Fiziksel (pt) punto ve dokunma hedefi ölçülmüyor.** Kanıt: oyun 2341x1080 (932x430) ya da 1921x1080 (16:9) tasarım uzayında; 667x375'te ölçek 0,347 → "39 px okuma sınırı" ≈ 13,5 css px, 932x430'da ≈ 15,5 px. Kural piksel cinsinden; mağaza kılavuzu pt ister (Apple min ~11 pt gövde, 44 pt hedef; Google 48 dp). `anayasa_kapsam.md` kendisi "44 pt ölçümü YAZILMADI" der. Öneri: geçit, her `dil_boy` için ölçeği hesaplayıp punto ve hedef ölçülerini cihaz pt'ye çevirsin (ölçek = canvas css px / oyun px); en küçük hedef cihaz (667x375, 844x390) için eşik: gövde ≥ 12 pt, etkileşimli ≥ 44 pt. P2 → A0'a girmeli.

**K24 (P2) Renk körlüğü için ölçü yok.** Kanıt: kt_renk_koru_yanyana.jpg (sol normal, sağ deuteranopi benzetimi): kırmızı ve yeşil HP çubukları ayırt edilemez, sarı/altın baskın. §13 "biçimle de ayrılır" der, `anayasa_kapsam.md` "renk körlüğü gözle". Öneri: geçide protan/deutan/tritan benzetimli ΔE ve "yalnız renk taşıyan öğe" listesi (HP çubuğu, tehlike halkası, menzil), HP çubuğuna doluluk deseni/sayı; test: benzetim karesi + göz sorusu.

**K25 (P2) Fotosensitivite (nöbet) kuralı yok.** Kanıt: kaynakta şimşek/fırtına efektleri (16. bölüm fırtına haritası, zafer ışın patlaması, `branch.chainLightning`), kuralı veya ölçeği yok. Neden: Apple ve Play politikaları değil ama WCAG 2.3.1 (saniyede 3 flaş) ve platform incelemeleri; çocuk/ergen kitle. Öneri: §13'e "saniyede ≥3 geniş alan parlaması yok" ölçüsü; kare farkı parlaklık dalgalanması testi (`kare_izci.py`); ayarlarda "Parlama azalt".

**K26 (P2) Hareket azaltma / sistem erişilebilirlik tercihleri dinlenmiyor.** Kanıt: kaynakta `prefers-reduced-motion` ve iOS Reduce Motion için arama 0 sonuç. Neden: ekran sarsıntısı, yoğun parçacık; kullanıcı bunu sistemde kapatmış. Öneri: sistem tercihi okunsun, "hareket azalt" kipi (sarsıntı, parçacık, geçiş) ve test.

**K27 (P2) Metin ölçeği / Dinamik Yazı yok; ekran okuyucu yok.** Tuval oyun; ayarlarda yazı boyutu seçeneği yok (kt_ayarlar). Neden: yaşlı/az gören oyuncu; mağaza "erişilebilirlik" beyanı (K13). Öneri: en az "yazı büyük" seçeneği (rol tablosuna ×1,15 ölçek, yerleşim yazıya göre büyür kuralı §4 ile zaten uyumlu) ve açıkça "ekran okuyucu desteklenmiyor" kararı.

**K28 (P3) Kamera yakınlaştırma yalnız iki parmak jestiyle (kod).** Kanıt: `setupInput` pinch; HUD'da yakınlaştır düğmesi yok (kt_zoom_min, normal kare). Neden: tek elle oynayan veya motor kısıtlı oyuncu (Apple/Google erişilebilirlik kılavuzu: çoklu parmak jestinin alternatifi). Öneri: çift dokunma ya da +/- düğmesi; test: jest alternatifi bulunur.

### D. Dokunma, giriş ve cihaz
**K29 (P2) İşletim sistemi kenar hareketleriyle çakışma (kod, cihazda doğrulanmadı).** Kanıt: kahraman portresi ve "Dalgayı Başlat" ekranın alt-sol/alt-sağ kenarında; HUD üstte (savaş kareleri). Android hareketli gezinmede kenardan kaydırma "geri" olarak gelir ve oyun `backButton` → savaşta duraklat, haritada `minimizeApp` (oyun.js 12195–12209); iOS'ta alt ana ekran çubuğu ve üst kontrol merkezi. `b4_guvenli_alan` yalnız güvenli alan ölçer. Öneri: iOS `preferredScreenEdgesDeferringSystemGestures`, Android sistem hareketi dışlama bölgeleri (`setSystemGestureExclusionRects`) ve kenardan başlayan sürüklemeyi kameraya vermeme kuralı; cihaz testi maddesi.

**K30 (P2) Pencere/yön esnekliği: portre, bölünmüş ekran, katlanabilir, Android 16 büyük ekran.** Kanıt: kt_portre_ve_667x375.jpg: 430x932'de oyun 198 px yüksekliğinde şeride düşüyor, yön uyarısı yok; `codemagic.yaml` Android 16'da büyük ekranlarda yön kilidinin yok sayıldığını kendisi yazıyor ("oyun kategorisi muaf, geçici muafiyet"). Neden: iPad Split View/Stage Manager ve katlanabilirde kullanılabilir olmayan görünüm; muafiyet süresi bitince. Öneri: en-boy oranı sınırı dışında "cihazı yatay çevirin" ekranı + iPad `UIRequiresFullScreen` kararı; matris sütunu "pencere oranı".

**K31 (P2) Yıkıcı eylemlerde geri alma ilkesi yok (kısmen kodla doğrulandı).** Kanıt: "İlerlemeyi sıfırla" onayı aynı düğmenin etiketini değiştirip aynı konumda ikinci dokunuşla siler, zaman aşımı yok (oyun.js 19818–19824); çift dokunma kazayla bütün ilerlemeyi siler. Kule satışı/yıkma için geri alma kuralı yazılı değil (doğrulanmadı). Kingdom Rush ve PvZ2'de satış onaylıdır. Öneri: kural "yıkıcı eylem = ayrı onay penceresi veya basılı tut + geri al süresi"; test: çift dokunuşla silinmez.

**K32 (P2) Ses oturumu politikası (iOS/Android) tanımsız.** Neden: sessiz anahtar, başka uygulamanın müziği (Spotify), kulaklık/Bluetooth çıkarılınca duraklatma, telefon araması dönüşü (T14 var); `ses_resume_reddi` yalnız bağlam yeniden başlatma. Öneri: §6'ya ses oturumu kararı (iOS ambient/mixWithOthers mu, müzik yalnız oyuncu isterse), kulaklık çıkışında otomatik duraklat; cihaz testi.

**K33 (P2) Ses ayarı ayrıntısı yetersiz; altyazı kapatma yok.** Kanıt: kt_ayarlar.jpg ve kt_duraklat.jpg: yalnız "Müzik" ve "Efekt ve Konuşma" aç/kapa; seviye kaydırıcısı ve konuşma için ayrı anahtar yok. §13 "ses kapalıyken oynanabilir" der; "yalnız konuşma kapalı, efekt açık" ya da altyazı tercihi (H5) kapsam dışı. Öneri: müzik/efekt/konuşma üç ayrı düğme + seviye, altyazı ayarı; Kingdom Rush ve Clash Royale'de ayrı ses ayarları vardır.

**K34 (P3) Titreşim ayarı bekleyen; ayrıca titreşim süresi ve türü kural dışı.** `b13_titresim_ayari` bekleyen. Kodda yalnız `navigator.vibrate` 8–30 ms (oyun.js 7841); iOS'ta Capacitor Haptics şart. Neden: iOS'ta `navigator.vibrate` çalışmaz. Öneri: ayar eklenirken iOS yolunun testi (Capacitor Haptics eklentisi `package.json`'da yok → bağımlılık eksik).

**K35 (P2) Pil/ısınma/düşük güç modu uyarlaması yok.** Kanıt: kodda `lowPower`, `getBattery`, `deviceMemory`, `hardwareConcurrency`, sabit FPS seçeneği için arama 0 sonuç; ayarlarda kalite/FPS seçimi yok (kt_ayarlar). ANAYASA §10 "ısınma bütçesi" der, sayı vermez. Neden: iOS Düşük Güç Modu'nda 30 FPS, uzun oturumda ısınma, pil şikâyetleri; Clash Royale kare sınırı ve düşük güç davranışı sunar. Öneri: sayısal bütçe (30 dk oturumda pil ≤ %X, yüzey sıcaklığı sınıfı) ve kalite/FPS ayarı + düşük güç algılama.

### E. Denge, ilerleme, ekonomi
**K36 (P2) Terk eden oyuncu ölçümü ve telemetri şeması kural dışı.** Kanıt: `kaynak/analitik.js` var, ANAYASA'da olay listesi/huni tanımı yok. Neden: G1/G2/G4 hedefleri (ilk 10 dk, ilk zafer, geri dönüş) kapalı testte (A6) ölçülemez; Apple veri etiketi "Analytics" beyanı. Öneri: huni olayları (ilk dokunuş, ilk kule, ilk zafer, 1. gün/7. gün geri dönüş, bölüm terk/yenilgi sayısı) ve eşik tablosu; ölçüm olmayan hedef "yok" sayılır kuralı bu maddeye uygulanır.

**K37 (P3) Yayın sonrası içerik ve canlı operasyon takvimi yok.** Neden: 32 bölüm + sonsuz mod; rakipler yüzlerce bölüm/etkinlik ve sezon sunar (Bloons haftalık Challenge, PvZ2 yeni dünyalar). ANAYASA §12 yalnız yorum nöbeti ve sürüm numarası. Öneri: ilk 90 gün içerik ritmi ve hangi içeriğin uzaktan açılacağı (§10 Remote Config ile bağlı).

**K38 (P3) Zorluk yardım/erişilebilirlik seçeneği (yavaş mod, ek can, "ipucu aç") yok.** Kanıt: brifingte yalnız "NORMAL" zorluk rozeti (h_tr_brifing_5). G2/G6 yenilgide ilerleme der, ama motor/bilişsel kısıtlı oyuncuya "yavaşlat" yok. Öneri: oyun hızı 0,5× ve "sınırsız ek can" benzeri yardım kipi (yıldız verilmeyen) + test.

**K39 (P2) Çevrimdışıyken günlük ödül ve sunucu saati çelişkisi.** G7 "sunucu saati" ile B8.1 "çevrimdışı tam oynanır" aynı anda: çevrimdışıyken günlük ödül verilir mi/geciktirilir mi tanımsız. Neden: ya sömürü ya "ödül gelmedi" şikâyeti. Öneri: kuralı tablolaştır (çevrimdışı: ödül bekler, çevrimiçi olunca doğrulanır) ve test.

### F. Kayıt, yedek, cihaz değişimi, kesinti
**K40 (P2) Platformlar arası ve cihaz değişimi yolu yok.** Kanıt: kayıt Preferences aynası ile iCloud/Android yedeğine gider (oyun.js 7883–7899) — aynı platform; hesap bağlama/aktarım kodu yok; "Satın alımları geri yükle" yalnız hakları getirir, elmas/ilerleme getirmez. Neden: iOS→Android geçişi, telefon kaybı, kayıt silme şikâyetleri; Clash Royale/Bloons hesap sistemi sunar. B10.2 yalnız iCloud/Google yedeğini ister. Öneri: "cihaz değiştirme yolu" tanımı (kimlik + sunucu kaydı ya da aktarım kodu), test senaryosu (silip yeniden kurma, farklı platform).

**K41 (P2) Eski istemci / zorunlu güncelleme kapısı yok.** Kanıt: kodda ve `remoteconfig.template.json`'da `minSurum`/zorunlu güncelleme araması 0 sonuç. Neden: sunucu şeması değişince eski istemci lig/ittifak/ödülü bozar ("sunucu otoritesi" eski istemciyi reddeder, oyuncu ne olduğunu anlamaz). Öneri: Remote Config'te `minSurum` ve sanatlı "güncelle" ekranı (S6); test: eski sürüm taklidi.

**K42 (P2) Bildirimler: bilinçli karar yok.** Kanıt: kodda yerel/push bildirim eklentisi yok (`package.json`). G4 "her gün geri gelme sebebi" der ama kanal tanımsız. Neden: Clash Royale/PvZ2 hatırlatma kullanır; eklenirse izin zamanı (ilk oturumda değil), Android 13 `POST_NOTIFICATIONS`, Apple 4.5.4 (zorunlu değil, pazarlama yasağı), sessiz saatler. Öneri: ya "bildirim yok" kararı yazılır ya da kural seti; test: izin istemi ilk zaferden önce çıkmaz.

**K43 (P3) Uygulama arka planda uzun kalıp (saatler/gün) dönünce durum kuralı.** Kesinti denetimi savaş ve ses için var; harita/mağaza/zafer-teklifi/ödüllü reklam geri sayımı/günlük sayaçlar gün değişimini (gece yarısı) geçerek dönünce davranışı tanımsız (sunucu saati–cihaz saati–saat dilimi değişimi). Öneri: "gün sınırı dönüş testi" matris sütununa: arka plan ≥ 24 saat, saat dilimi değişimi, yaz saati.

**K44 (P3) Uygulama içi satın alma sonrası kayıt kaybı (silme/yeniden kurma) senaryosu.** İlerleme silinirse "Satın alımları geri yükle" sonrası hakların (Habercisiz, Üyelik) otomatik geri gelmesi ve elmas bakiyesinin gelmemesi açıkça oyuncuya anlatılmalı. Öneri: geri yükleme sonrası özet ekranı (ne geri geldi/ne gelmedi) ve test.

### G. Rakip karşılaştırması: türün en iyilerinde olup ANAYASA'da olmayanlar
**K45 (P2) Savaş anı kolaylıkları: kule yeri önerisi, menzil önizlemesi, yeniden başlama sonrası "son dalga tekrar" ve ayrıntılı "yenilgi nedeni".** Kingdom Rush/BTD6'da menzil önizlemesi ve tehdit uyarısı standarttır; oyunda yenilgi ekranında ipucu var (iyi), ama bu davranışlar için kural yok. Öneri: §5'e "karar anı bilgisi" maddesi: kule yerleştirmeden önce menzil/etki önizlemesi, gelen tehdit uyarısı (hava/boss) ve testi.

**K46 (P3) Sosyal/rekabet güvenliği: ittifak/liglerde hile ve kötüye kullanım sinyalleri.** Sunucu otoritesi var, ama hile tespiti/oranlama/ban süreci (Clash Royale benzeri) kural dışı. Öneri: §8'e "hile işlemi süreci ve itiraz yolu".

**K47 (P3) Sezon/etkinlik zamanı ve geri sayım doğruluğu (yerel saat).** "Sahte kıtlık yok" (B7.4) var ama zaman dilimi/yaz saati/dil biçimi (12/24 saat) için biçim kuralı yok. Öneri: T21 sayı biçimine tarih/saat/süre biçimi.

**K48 (P3) Yorum/puan isteme anı kuralı yazılı değil.** Kod: ilk oturum hariç, 30 günde 1, en çok 3 (oyun.js 14366–14375, iyi); ama hangi anlarda (zafer sonrası, yenilgi sonrası değil, reklamdan sonra değil) tetiklendiğine dair yazılı kural yok. Öneri: §12'ye tetik koşulları; test: yenilgi/reklam sonrası çağrılmaz.

### H. Süreç boşlukları
**K49 (P2) Kırmızı takım bulguları için "kapanış" ölçüsü yok.** §0b.4 haftalık kırmızı takımı ister, bulgunun kapanma yolunu (sahip, süre, geçit kuralına dönüşme) tanımlamaz; bu belgeyi de aynı akıbet bekler. Öneri: her K maddesi için "kural + test" bağlandığında kayıt silinsin; açık sayısı §0b tablosunda sayılsın (gerileme `BEKLEYEN` gibi tavan).

**K50 (P2) Web demosu ile mağaza paketi arasındaki fark denetimi yetersiz.** Kanıt: `DEMO_ODEME`, "Demo: fiyatlar örnektir" etiketi ve `reklam.demo` yalnız `dagitim` işaretiyle kapanır; bu işaret `www_hazirla.js` sonunda yerine yazılıyor (elle atlanırsa demo davranışı mağazaya gider). `demo_uygulamada_yok` kontrolü kaynağa bakar, derlenmiş `www/index.html`'e bakmaz (kodla kontrol: doğrulanmadı). Öneri: derlenmiş `www/` ve AAB/IPA içi `index.html` üstünde `dagitim:1`, `deneme:false`, `DSN` varlığı denetimi (K07/K08 ile birleşik "dağıtım paketi kapısı").

## En kritik 10
1. K01 Paket boyutu (~775 MB, Play 200 MB temel modül sınırı).
2. K08 Test reklam kimlikleri yayına gidebilir (gerçek denetim yok).
3. K10 Play hedef API/Billing 8 son tarihleri geçti; Billing sürümü doğrulanmıyor.
4. K05 Rıza/ATT/UMP sırası ve ayarlarda gizlilik seçenekleri girişinin yokluğu.
5. K09 Yeni yaş dereceleri ve yaş sinyali yasaları.
6. K20 "En zayıf cihaz" yok, savaş belleği ~712 MB.
7. K02 Soğuk açılış ölçüsü (10 sn sınırında).
8. K15 Abonelik kartında dönem/yenileme kart yüzünde doğrulanmıyor.
9. K07/K50 HATA paneli ve demo bayrağı mağaza paketinde (dağıtım paketi kapısı).
10. K23 Fiziksel punto/dokunma hedefi (667x375'te 13,5 pt) ölçülmüyor.

## Kör noktalar (bu denetimin göremedikleri)
- Gerçek cihaz yok: ısınma, pil, bellek, dokunma hassasiyeti, ses oturumu, sistem hareketi çakışması, ATT/UMP penceresi görünüşü, Dinamik Ada.
- IAP, AdMob, Remote Config, Firebase sunucusu çalıştırılmadı (yalnız kod okuma); sohbet/ittifak ekranları (istemci arayüzü yok) ve EN ekran görüntüleri alınmadı.
- Dalga içi doğal kalabalık (en yoğun dalga) alınmadı; yalnız yapay 60 düşman.
- Apple/Google politika özetleri iki web sorgusuna ve genel bilgiye dayanır; sürüm tarihleri resmi sayfalardan tekrar doğrulanmalı (özellikle K09, K10, K12, K13).
