# HANEDAN KUŞATMASI — ANAYASA (tek ve son kural kaynağı)

> **0. SAHNE ÖNCE, KURAL SONRA (kullanıcı ilkesi, 23 Ara, N271):** "Sadece kurallarla bakarsan sadece kuralları görürsün, resmin tamamını göremezsin." Her oyun içi kare incelemesi ve raporu ölçümlerden ÖNCE bir **SAHNE OKUMASI** ile başlar: bir oyuncu bu kareye ilk kez bakınca ne görür, neyi garip bulur (ışık, ölçek, oturma, renk, derinlik)? Ölçüm tablosu ondan sonra gelir; ölçüm temiz olsa da sahne okuması garip diyorsa kare geçmez.

Yazan: inceleyen, 22 Ara 2026 01:10. Kullanıcının isteği: "A'dan Z'ye bütün kuralları gözden geçir; mağazaya çıktığında hiçbir problem çıkmasın, yazılmamış kural kalmasın; bir kere tam kural yap, geriye dönüşsüz bundan sonra sadece hedefe gidelim."

## 0. Bu belge nasıl çalışır
1. **En üst kaynak budur.** Eski kurallar silinmez; bu belge onları BÖLÜM BÖLÜM bağlar (KALITE_STANDARDI, TESLIM_KONTROLU, kullanici_goz_profili P/O/T, sanat_yonetimi 1–10, destan_tasarimi §12, kozmetik §0). Çelişkide bu belge geçerlidir.
2. **Donduruldu.** Bundan sonra kural eklemek ya da değiştirmek yalnız en alttaki DEĞİŞİKLİK KAYDI'na satır yazarak olur; her satırda: kural, neden, **neyi bozabilir / karşı ölçüsü**, testi. Bu üçü olmayan değişiklik geçersizdir.
3. **Her kural bir testtir.** Her maddenin yanında ya otomatik geçit kontrolü ya bağımsız göz sorusu ya da cihaz kontrolü vardır; hiçbiri yoksa madde "yok" sayılır. Kapsam tablosu: `notlar/inceleme/anayasa_kapsam.md` (boş hücre = geçit geçmedi).
4. **Çatışma sırası:** (1) oyuncunun güvenliği, hukuk ve mağaza kuralları → (2) çökme/veri kaybı yok → (3) okunurluk ve anlaşılırlık → (4) sanat ve ambiyans → (5) gelir → (6) hız.
5. **Gör, algıla, sonra çöz.** Kullanıcının ya da gözün bildirdiği her şey önce 1:1 kırpıkla doğrulanır, kökü yazılır, sonra çözülür. Kanıt her zaman OYUN İÇİ görüntüdür (kare tablosu değil).

## 0b. TAMLIK YÖNTEMİ (kullanıcı, 22 Ara 08:50: 'en önemli kusur, hiçbir eksik kalmayan bir kural kitabının olmayışı')
Kural kitabı aklımızdan konu sayarak yazıldığı için eksik kaldı (kamera uçları, kapı-yol gibi). Bundan sonra kapsam OYUNUN KENDİSİNDEN türetilir, akıldan değil:
1. **Durum matrisi (otomatik):** koddan çıkarılan her sahne × her pencere × her öğe grubu × her hâl (boş/dolu, kısa/uzun TR-EN, küçük/büyük sayı, kilitli/açık, animasyon ortası) × her oyuncu eylemi (dokunma, sürükleme, iki parmak yakın/uzak UÇLARI, kaydırma sınırları, çift dokunma, uzun basma, geri tuşu, arka plan/ön plan, bildirim, ekran çevirme) × her cihaz koşulu (4 ekran oranı, çentik iki yanda, 30/60/120 Hz, düşük bellek, çevrimdışı). Her hücre: otomatik kontrol ya da göz sorusu. Boş hücre = geçit geçmedi. `notlar/inceleme/durum_matrisi.md` (üretici betik: `araclar/durum_matrisi.py`).
2. **Varlık matrisi:** her görsel/animasyon/ses × kendi kontrolleri (siluet, ayak noktası, kapı noktası, kenar dolgusu, sıkıştırma izi, döngü dikişi, ses seviyesi). Her harita × (kapı-yol, kenar/harita dışı, yuva düzeni, iki kale görünümü).
3. **Sınıf genellemesi:** kullanıcının bulduğu HER kusur önce sınıfa çevrilir, sınıf matrisin bütün hücrelerinde aranır, sonra kural+test olur.
4. **Kırmızı takım:** her hafta bu belgeyi görmemiş temiz bir oturum yalnız 'ANAYASA neyi kapsamıyor?' sorusuyla türün en iyi oyunları, mağaza kuralları ve oyuncu yorumlarıyla karşılaştırır; bulduğu her boşluk DEĞİŞİKLİK KAYDI'na.

## 1. Geriye dönüşsüz yol haritası (sıra kesin; bir aşama bitmeden sonraki başlamaz, bitmiş aşamaya geri dönülmez)
- **A0 — Geçidin kendisi (ilk iş, bugün).** `kalite_gecidi.py` şu an yalnız gerileme bulgusunda başarısız oluyor; taşma, binişme, kenar, yuva, eksik doku, küçük yazı, kontrast yalnız YAZDIRILIYOR. "Geçit temiz" kararlarının çoğunun yanlış çıkmasının kök nedeni bu. Her bulgu sınıfı çıkış kodu 1 verir; mandal (tavan) kullanılan yerlerde tavan sıfıra doğru düşürülür, artamaz.
- **A1 — Tasarım sistemi (yazı rolleri, plaka türleri, süs seviyeleri, kompozisyon kuralları, derinlik katmanları, malzemeler).** Tablolar: `araclar/yazi_rolleri.json`, `susleme_seviyeleri.json`, `malzemeler.json`. Önce bunlar, sonra ekran.
- **A2 — TEK BÜYÜK GÖRSEL PAKETİ (Paket 11).** Yayına kadar gereken HER görsel/animasyon tek listede toplanır: derinlik (çerçeve, rödaj maskesi, gölge, ambiyans), büyük plakalar, malzemeye göre ekran zeminleri (çadır masası, kadife, taş galeri, deri), harita düğüm sancakları, menzil vb. eksikler, Kızıl Ay yeniden üretimleri, vakayiname ve ferman vitrini, mağaza ekran görüntüsü arka planları, uygulama simgesi son hâli. Kullanıcı bir kere üretir; sonradan "unuttuk" paketi YOK. Liste A1 tablolarından türetilir. **Teslim PARÇA PARÇA (kullanıcı 01:12: ChatGPT günlük kotasına takılmamak için):** ana liste tektir ama ZIP'ler öncelik sırasıyla küçük parçalar hâlinde verilir (11a, 11b, …; her biri yaklaşık bir günlük ChatGPT kotası); bir parça ancak içindeki görsellerin tasarım kararları (A1 tablosu, kompozisyon notu) kesinleştiyse verilir — sonradan değişip yeniden üretim gerektirmesin. Sıra: en çok görünen ekranlar önce.
- **A3 — Ekranlar, grup grup** (üst çubuk → savaş HUD → brifing → kule kartı → mağaza/teklifler → zafer/yenilgi → harita → kahraman/taç ağacı → vakayiname → ayarlar/duraklat → açılış/giriş). Her grup: kompozisyon notu → uygulama → geçit → bağımsız göz → inceleyen → KİLİT. Kilitlenen grup bir daha açılmaz (yalnız DEĞİŞİKLİK KAYDI ile).
- **A4 — İçerik geçişi:** hikâye, metinler, ses, denge (yeni başlayan + uzman bot), ekonomi.
- **A5 — Mağaza ve hukuk geçişi** (Bölüm 8–9 eksiksiz).
- **A6 — Kapalı test** (Play 12+ kişi x 14 gün; TestFlight dış grup), ölçüm, düzeltme.
- **A7 — Yayın** (aşamalı), yayın sonrası nöbet.

## 2. Kalite geçidi ve göz (meta kurallar)
- Geçit kırmızıyken hiçbir şey "bitti" sayılmaz; kullanıcıya hiçbir derleme denettirilmez.
- Bağımsız göz kalibrasyonu: kullanıcının bulduğu her kusur yeni vaka olur; göz ilk denemede bulmadıkça kalibrasyon AÇIK.
- Her ekran: 932×430 (19,5:9) + 844×390 + 16:9 (667×375) + iPad 4:3; TR + EN; en kısa ve en uzun içerik; boş/dolu; küçük/büyük sayı; animasyon ortası.
- Her bulgu yazılırken sınıf numarası (P/O/T/S/K…) ve kök neden.

## 3. Sanat yönetimi ve arayüz (bağlı: `notlar/tasarim/sanat_yonetimi.md` 1–10, profil P1–P13, T1–T3, T23–T24)
Eklenen (önceden yazılmamış):
- **S1 Tek simge dili:** bütün simgeler aynı çizim ailesinde (boyalı, sol üst ışık, aynı kontur kalınlığı); gerçekçi sandık ile düz glif yan yana YOK.
- **S2 Tipografi hiyerarşisi:** en çok 4 rol ailesi (başlık, alt başlık, gövde, sayı); rol yalnız boyutla değil ağırlık/renk/malzemeyle ayrılır; büyük harf yalnız başlıkta.
- **S3 Hareket dili:** aynı tür olay aynı hareketle (pencere açılışı, ödül uçuşu, düğme basışı); süreler tabloda (`hareket.json`); 120 Hz/30 Hz'de aynı süre (T12).
- **S4 Ses dili:** her etkileşimin sesi malzemesine uygun (parşömen, metal, ahşap, kadife); aynı anda aynı sesten en çok 3 örnek (T27).
- **S5 Renk anlamı sabit:** kızıl = tehlike/geri alınamaz, safir = ana eylem, altın = ödül/değer, gri = pasif. Başka anlamda kullanılmaz.
- **S6 Boş ve yükleme durumları tasarlanır:** boş liste, kilitli içerik, yükleniyor, çevrimdışı — her biri sanatla çizilmiş hâliyle (yer tutucu kutu YOK).

## 4. Yerleşim ve kompozisyon (bağlı: sanat_yonetimi 9–10, N151, N157)
- Önce okunurluk → plaka yazıya göre büyür; yazı küçültülerek sığdırılmaz; içerik kısaltılarak sığdırılmaz (anlam kaybı yoksa kısaltma serbest).
- Çapa yok, öğe grubu kompozisyonu; her ekranın tek odak noktası, göz yolu, başparmak bölgesinde ana eylem.
- Düğme ve süsü çerçeve çizgisinden ≥24 birim içeride; panel boyu gruplardan çıkar.
- Plakasız sayı yok; aynı rol her ekranda aynı ölçü (fark ≤%5).
- Güvenli alan: çentik/Dinamik Ada sağda ve solda, alt ana ekran çubuğu; Android 15 kenardan kenara.

## 5. Oyun tasarımı ve mantık
- **G1 İlk 10 dakika senaryosu yazılıdır** (`notlar/tasarim/ilk10dk.md`): saniye saniye ne görülür, ne öğretilir, ilk zafer kaçıncı dakikada, ilk ödül, ilk seçim. İlk dokunuş açılıştan ≤10 sn. Okuma duvarı yok; her şey oynayarak öğretilir.
- **G2 Zorluk iki botla ölçülür:** uzman (hedef bandı) + ilk kez oynayan (sistemleri geç keşfeden, rastgele kule seçen); yeni başlayan ilk 8 bölümü geçer; hiçbir bölüm kozmetik/satın alma gerektirmez; duvar bölümleri (8/16/24/32) uzmanı zorlar.
- **G3 Ekonomi tablosu:** her kaynak (altın, elmas, hazine, mühür, rün…) için giriş/çıkış tablosu ve 7/30 günlük benzetim; enflasyon yok, çıkmaz (softlock) yok, hiçbir oyuncu "hiçbir şey alamıyorum" noktasına düşmez (T22).
- **G4 Ödül ritmi:** her oturumda (≈8 dk) en az bir hissedilen kazanç; her gün bir geri gelme sebebi; ödüller abartılı sayılarla değil anlamla.
- **G5 Ekrandaki her sayı ve vaat kodla aynı** (T26) — otomatik test her metin anahtarındaki sayıyı koddaki değerle karşılaştırır.
- **G6 Hiçbir şey kayıpla cezalandırılmaz:** yenilgide de küçük ilerleme; oyuncu "boşa oynadım" demez.
- **G7 Hile ve zaman:** günlük/haftalık sayaçlar sunucu saatine göre (çevrimdışıyken cihaz saati ileri alınarak istismar edilemez); yerel kayıt imzalı.

- **G8 Harita düzeni (kullanıcı, 22 Ara 12:11):** (a) GİRİŞ KOŞUSU: her yol kolunun ilk %15'i (ve en az 3 sn yürüyüş) hiçbir yuvanın hiçbir kule menzilinde değildir — oyuncu canavarı gelirken görür; doğduğu yerde vurulmaz. (b) ALAN: oyun alanı ekran genişliğinin ≥%85'ini kullanır; kale avlusu ekranın ≤%6'sı; yol toplam uzunluğu ≥ 1,4 × ekran genişliği (en uzun kol); kavisler yumuşak (iç yarıçap ≥ 2 yol genişliği), sinüs/zikzak testere dişi YOK, kollar birbirini kesmez, kendi üstüne düğüm atmaz; yol bir ressamın çizeceği doğal güzergâhtır (arazi, hendek, sur onu yönlendirir). (c) YUVA: her yuva yolun ≥%8'ini görür, kavşak/dönemeç gibi değerli yerlerde toplanır; arkadaki yuvanın önünü başka yuva kesmez; yola uzak, kenarda, ikinci sırada 'dolgu' yuva yok. Sayı haritanın ihtiyacına göre (bot ölçer), sabit değil. (d) Önce düzen tasarlanır, SONRA resim; resim serbest boyanır, veri resme uydurulur (resmi kurala boğmak sanatı öldürür). Test: `yuva_yarar.py` + `harita_denetim.py` mandal.
- **G8g Yol kaleye değmez:** yol, kale sprite'ının sınır kutusunun her yerinden ≥60 px uzak durur; kaleye yalnız kapı köprüsünün ayağında bağlanır (birimler kalenin üstünden ya da arkasından geçiyormuş gibi görünmesin).
- **G8e Dönüş = aynı arazi, farklı tehdit:** aynı yerin dönüş haritası ilk ziyaretin arazisini taşır ama en az bir yeni yol kolu ya da değişmiş güzergâhla ayrılır; fark bölüm anlatısından gelir (oyuncu ezberlediği yolu aynen tekrar oynamaz).
- **G8f Çeşitlilik:** 32 haritada aynı yol şablonu art arda iki bölümde kullanılmaz ve hiçbir şablon 4'ten fazla haritada yer almaz; kale en az 4 farklı konumda (sağ orta, sağ üst, üst orta, tepe/merkez — kapı köprüsü sol-alta baktığı için yol kaleye daima sol-alttan varır); girişler sol, üst, alt, köşe arasında dağılır. Haritanın silueti küçük resimde (dünya haritası düğümü) bile başka haritayla karıştırılmamalı. Şablon kataloğu ve dağılım tablosu `notlar/inceleme/harita_yenileme_plani.md`'de.
- **G9 Harita hikâyeyi anlatır:** her haritada bölüm anlatısından 1 ODAK sahne (ışığın düştüğü, ilk bakışta okunan büyük öğe) + 2-3 ikincil hikâye öğesi; çıkartma boyutunda serpiştirilmiş nesne sayılmaz. Göz testi: haritaya 3 sn bakan kişi hikâyeyi tek cümleyle söyleyebilmeli.

- **G9b Birim sanılan figür yok:** harita resminde yolun ve plakaların yakınında insan, hayvan, yaratık boyanmaz; oyun birimine benzeyen hiçbir şey yok. Hikâye nesne, iz, ışık, duman, sancak ve uzak arka plandaki küçük siluetlerle anlatılır.
- **G10 Kale = o bölümde tutulan yerin kalesi (kullanıcı onayı 'en mantıklısını seç', 22 Ara 14:00; inceleyen seçimi: kale sprite'ı korunur):** Oyunun çizdiği kale her haritada O YERİN savunulan kalesidir (Kuzey Kalesi'nde Kuzey Kalesi, köprüde köprü başı kalesi, ocakta ocak kalesi…); kale görünümü = hanedanın o yeri kendi üslubuyla tahkim etmesi. Harita resmi kaleyle ÇELİŞMEZ, onu TAMAMLAR: kalenin çevresini (dış sur, kapı önü, köprü ayağı, avlu) boyar, ikinci bir kale/kale binası boyamaz; arka plandaki yapılar kaleden ayrı ve uzak (ör. düşmanın elindeki başka bir yer) ya da kalenin parçası (dış sur) olarak anlatılır. Bölüm metni ve diyaloglar kaleyi o yerin adıyla anar. Test: harita kılavuzuna kale gerçek ölçekte yapıştırılır (N198), göz testi 'iki kale var mı'.

## 6. Hikâye, metin ve ses
- **H1 Dünya kitabı** (`notlar/tasarim/dunya_kitabi.md`): her karakterin adı, unvanı, sesi (konuşma biçimi), görünüşü; her yer adı; zaman çizelgesi. Metin yazan herkes buna bakar; çelişki geçitte aranır.
- **H2 Ad politikası — KULLANICI ONAYLADI (22 Ara 01:05).** Kişi adları her dilde AYNI (Aldric, Garrik, Sarya, Velmora, Thorgar…); anlamı olan lakap ve yer adları oyuncunun dilinde ÇEVRİLİR ve her yerde aynı çeviri (TR 'Kemik Kral' / EN 'Bone King'; TR 'Kızıl Pençe Limanı' / EN 'Redclaw Harbor'; TR 'Garrik Kızıl Pençe' / EN 'Garrik Redclaw'). Bugünkü tutarsızlık (TR ekranda 'Redclaw'un Kalesi' + 'Kızıl Pençe Limanı') düzeltilir. Tam tablo dünya kitabında; geçit TR metinde EN lakap/yer adı, EN metinde TR lakap/yer adı arar; seslendirilmiş satırlar da aynı tabloya uyar (gerekirse yeniden seslendirme listesi).
- **H3 Terim sözlüğü:** bir kavram = bir ad (ör. Fermanlar ≠ Sefer Sancağı; hazine/altın/elmas karışmaz). `araclar/terimler.json`; geçit eş anlamlı kaçağını arar.
- **H4 Türkçe doğal yazılır**, çeviri kokmaz; İngilizce de yerel okur için yazılır (çeviri değil uyarlama). Tekil/çoğul, i/İ, sayı biçimi (T21).
- **H5 Sözlü + yazılı:** her seslendirilmiş satır ekranda yazılı; altyazı satır başına ≤2 satır, okuma hızı ≤17 karakter/sn; ses ile yazı aynı metin; atlanabilir ama atlanınca hikâye özeti vakayinamede kalır.
- **H6 Hikâye isteğe bağlı derinlikte:** yalnız oynamak isteyen 2 dokunuşla geçer; hikâyeyi seven her bölümde yeni bir şey bulur; süreklilik (önceki bölümde olan sonrakinde unutulmaz).
- **H7 Ton:** heybetli karanlık fantastik; şiddet kanlı değil (yaş derecesi), alay ve argo yok.

## 7. Gelir ve etik (bağlı: destan_tasarimi §11–12, kozmetik §0, N141–N144)
- Sıralama satın alınmaz; rekabet modlarında satın alınan güç SIFIR. Hikâye modunda kozmetik gücü toplam ≤%8.
- Zorunlu reklam yok; reklam yalnız gönüllü ödüllü; satın alan "Habercisiz Krallık" ile atlar.
- Şans kutusu yok (her şey doğrudan ve içeriği görünerek satılır).
- Sahte kıtlık yok: süresi biten teklif gerçekten biter; "son 1 tane" gibi yalan yok; geri sayım gerçek.
- Fiyatlar her zaman mağazadan gelen yerel fiyat; oyunda sabit fiyat yazısı yok.
- **Abonelik ekranı (Apple 3.1.2 / Play):** fiyat ve süre en belirgin bilgi; otomatik yenileme ve iptal metni; deneme varsa bitiş sonrası fiyat; Kullanım Koşulları (EULA) ve Gizlilik Politikası bağlantıları ekranda; "Satın Alımları Geri Yükle" görünür. **Kullanım Koşulları metni şu an YOK → A5'te yazılır.**
- Çocuk hedeflenmez (Aileler programı yok); yaş derecesi metin ve reklam içeriğiyle uyumlu.

## 8. Çevrimiçi, gizlilik, güvenlik
- Çevrimdışı önce: sunucu yokken oyun tam oynanır; çevrimiçi özellikler sessizce bekler, hata ekranı yok.
- Sunucu otoritesi: puan, ödül, lig, ittifak boss canı sunucuda doğrulanır; istemci yazamaz (kural testleri).
- **Sohbet (Apple 1.2, Play UGC):** küfür filtresi TR/EN, şikâyet et, engelle, rapor kuyruğu ve 24 saat içinde işlem, kötüye kullanan hesabı kapatma; kurallar oyunda okunur.
- **Hesap ve veri silme** oyunun içinden (Apple 5.1.1(v), Play hesap silme şartı) + web formu (Play için bağlantı).
- KVKK/GDPR: veri envanteri, açık rıza (UMP), ATT metni, gizlilik politikası koddaki gerçek davranışla aynı (T29).
- Sır yok: anahtar, sertifika, DSN dışındaki gizliler depoya girmez; geçit tarar.
- **Depo herkese açık (public) — kod, görsel, ses ve plan herkesin kopyalayabileceği durumda. KULLANICI KARARI: gizliye (private) alınmalı.**

## 9. Mağaza uyumu (yayından önce tek tek işaretlenir: `magaza/uyum_listesi.md`)
- **Apple:** 2.1 çökme/yarım özellik yok, demo yazısı yok; 2.3 ekran görüntüleri ve metin oyunun gerçeği; 3.1.1 dijital ürün yalnız IAP; 3.1.2 abonelik bilgileri; geri yükle; 4.2 yeterli işlev; 5.1.1 hesap silme, gizlilik etiketi; PrivacyInfo.xcprivacy; ATT; ihracat şifreleme beyanı; yaş derecesi anketi; destek URL'si ve gizlilik URL'si çalışır.
- **Google Play:** güncel hedef API; Play Billing güncel sürüm; 16 KB sayfa; Data Safety formu kodla aynı; reklam politikası (ödüllü gönüllü, yanıltıcı düğme yok); IARC derecesi; hesap silme bağlantısı; kapalı test 12+ kişi 14 gün; cihaz doğrulaması.
- Ortak: mağaza metinleri TR/EN, ekran görüntüleri gerçek oyundan (A3 kilitlendikten sonra çekilir), tanıtım videosu, simge.

## 10. Teknik sağlamlık (bağlı: T4–T22, bellek bütçesi)
- Bellek, kare hızı, ısınma bütçeleri en zayıf hedef cihazda; sıkıştırma izi kontrolü (KTX2 → 1:1 karşılaştırma).
- **Kayıt sürümü ve göç:** her kayıtta sürüm numarası; eski derlemelerin kayıtlarıyla açılış testi; bozuk kayıtta oyuncu ilerlemesi korunur; iCloud/Google yedeği ve bulut kayıt eşitlemesi; çakışmada en ileri ilerleme kazanır.
- Kesintiler, ağ, satın alma yarıda kalması, reklam yüklenmemesi: her biri test senaryosu.
- **Uzaktan kapatma anahtarları:** her çevrimiçi özellik ve her teklif Remote Config ile güncelleme beklemeden kapatılabilir.

## 11. Hukuk ve lisans
- Özgünlük: yordamsal "ezeli düşman" yok, yazılmış rakip (N140-1).
- Marka: "Dynasty Siege" ve "Hanedan Kuşatması" için App Store/Play/marka veritabanı araması (yayından önce, sonuç `magaza/marka.md`).
- Lisanslar: yazı tipleri (ticari, gömme izni), ElevenLabs ticari koşulları, ChatGPT görsellerinin ticari kullanımı, her ses/görsel kaynağı `lisanslar.md`'de.
- Kullanım Koşulları + Gizlilik Politikası (TR/EN) yayımlanmış ve oyundan erişilebilir.

## 12. Yayın operasyonu
- Sürüm numarası kuralı (anlamlı sürüm + derleme no), her derlemenin notu.
- Aşamalı yayın (Play %10→50→100; Apple aşamalı yayın), çökme oranı eşiği (≥%1 çökmeyen oturum altına düşerse dur).
- Yorum nöbeti haftalık; destek e-postasına 48 saat içinde yanıt; iade talepleri mağaza üzerinden.
- Her güncellemeden önce önceki sürüm kaydıyla açılış testi.

## 13. Erişilebilirlik ve yerelleştirme
- Ses kapalıyken oynanabilir (görsel geri bildirim); renk körlüğünde düşman/kule türleri biçimle de ayrılır; titreşim kapatılabilir; dokunma hedefi ≥44 pt.
- TR ve EN eksiksiz; cihaz dili ile oyun dili ayrı seçilebilir.

## 14. Süreç kuralları (iki hesap)
- İnceleyen yönetir, karar verir, görsel paketi hazırlar; çalışan uygular ve oyuncu gibi oynayıp kare kare bulur; boşta kalan kol olmaz.
- "Bitti" = geçit yeşil + bağımsız göz temiz + inceleyen oyun içi görüntüyü 1:1 gördü.
- Kullanıcıya yalnız kendi kararları gelir; denemesi istenen derleme ancak A3 grubu kilitliyken.
- Görsel olan kodla çözülmez; yedek/geçici çözüm yok; hata ekranı yok.

## 14b. Maliyet ve kullanıcı emeği (kullanıcı, 22 Ara 01:10)
- Yeni ücretli servis, abonelik ya da kullandıkça öde hesabı ÖNERİLMEZ ve kurulmaz; ücretsiz katman yeterli değilse önce kullanıcıya maliyetle birlikte sorulur. Görseller kullanıcının mevcut ChatGPT'siyle üretilir (değişmez).
- Kullanıcının emeği en kıt kaynaktır: görsel paketleri EN AZ istekle tasarlanır — tek istekte birden çok parça (aynı stil ailesinden 4–9 parçayı ızgara hâlinde tek resimde isteyip çalışanın kesmesi), 3 parçalı/döşenebilir doku ile tek görselden çok boyut, mevcut görselin yeniden kullanımı; istek sayısı paket başında yazılır ve her pakette düşürülmeye çalışılır.

## 15. Kullanıcı kararı bekleyenler (bu belgenin ortaya çıkardıkları)
1. Depoyu gizliye almak — KULLANICI ONAYLADI; yarın: önce yalnız gizlilik/destek/koşullar sayfasını tutan küçük açık depo (dynastysiege), sayfa taşınır, App Store Connect gizlilik/destek adresi güncellenir, SONRA hanedan gizliye alınır (yoksa gizlilik URL'si bozulur). Gizliye almadan önce geçmişte sır taraması.
2. H2 ad politikası — KULLANICI ONAYLADI.
3. Kullanım Koşulları metni: inceleyen taslak yazar, kullanıcı onaylar.

## DEĞİŞİKLİK KAYDI
| tarih | madde | değişiklik | neden | neyi bozabilir / karşı ölçü | test |
|---|---|---|---|---|---|
| 22.12 | — | Belge oluşturuldu | Kullanıcı isteği | — | anayasa_kapsam.md |
| 22.12 | G10 | Kale = o yerin kalesi | Kullanıcı: 'savunulan hep aynı kaleyse yol neden farklı?' — Kuzey Kalesi haritasında boyalı sur + kale = iki kale | Kozmetik kale görünümleri korunur; boyalı yapılar kaleyle çelişebilir → kılavuzda kale | göz testi |
| 22.12 | G8b | Yol uzunluğu 2,2W→1,4W + doğallık şartı | 11c-1c (a) krokisi algoritmik zikzak/düğüm üretti; 2,2W kuralı yapaylığa itti | Kısa yol zorluğu düşürür → bot denge | duzen_tasarim.py |
| 22.12 | G8, G9 | Harita düzeni ve hikâye kuralları | 11c-1b reddi: yuvalar girişe çok yakın, alan dar, 2 yuva fazla, savaş/hikâye yok | Yuva sayısı ve yol uzunluğu değişir → bot denge koşusu | yuva_yarar.py, harita_denetim.py |
| 22.12 | §0b | Tamlık yöntemi: kapsam oyundan türetilir (durum/varlık matrisi, sınıf genellemesi, kırmızı takım) | Kullanıcı: kitap eksik (kamera uçları, kapı-yol) | Matris çok büyür → öncelik: oyuncunun ilk 10 dk'da gördüğü hücreler önce | durum_matrisi.md boş hücre sayısı |
| 22.12 | §1 A2 | Görsel paketi parça parça teslim | Kullanıcı: günlük kota | Kararı kesinleşmemiş görsel erken istenirse yeniden üretim → parça yalnız kararları kesin görsellerle | parça listesinde 'karar kesin' sütunu |
| 22.12 | 14b | Maliyet ve kullanıcı emeği kuralı | Kullanıcı: ücretli yeni servis yok | Izgara isteklerde stil tutarsızlığı → kesimden sonra referansla renk/ölçek eşleme testi | paket başına istek sayısı + eşleme testi |
| 22.12 | H2, §15 | Ad politikası ve depo gizliliği onaylandı | Kullanıcı kararı | Çeviri seslendirilmiş satırlarla çelişebilir → yeniden seslendirme listesi; gizlilik URL'si bozulabilir → önce ayrı site deposu | ad_tutarliligi (geçit), URL canlılık kontrolü |
| 22.12 | A2, harita | Harita denetimi sayısal mandal (`harita_denetim.py`) + yeniden boyama önce, genişletme sonra (N184) | Kullanıcı: 'bir daha buraya geri dönmeyelim' | Ölçü gözün yalnız bir kısmını yakalar (kaleydoskop/yapıştırma NCC'de görünmez) → mandal gözün yerine DEĞİL yanında; eşik/ölçü gözle çelişirse göz kazanır | `gerileme.py harita_denetim`, `harita_baglama_sentetik`, `notlar/inceleme/harita_denetim.md` |
| 23.12 | §4, harita | G10b: kale sprite'ı resimdeki boyalı avlunun İÇİNDE, ön surun ARKASINDA; yol boyalı KAPIDA biter, düşman kapıya vurur, kale canı oradan düşer; kale gövdesi (0,95 G) avlu iç genişliğinin %60-95'i (N272: %80-90 denemesi, kale surları boyalı surun hemen içinde) | Kullanıcı (h02 karesi): kale boyalı kapının önüne oturup kapıyı ve suru örtüyordu (N250 'yol ucu = köprü ayağı' kuralı) | Avlu resimde yoksa kural uygulanmaz → kale meydanın ortasına; avlu poligonu/maske gözle çizilir → kenarda kayma 1:1 kırpıkla bakılır; yol uzar → süre/denge farkı yazılır | `gerileme.py avlu_kilidi` (araclar/avlu_kilit.py: ayak izi poligon içinde, kapı-yol ucu ≤20, ön sur kapıyı örtmez) + `avlu_kapali_bayrak` |
| 23.12 | §4, harita (G10b ek) | G10b kilit tanimi uzlasmasi: (a) AYAK IZI = kale sprite'inin alt %38'indeki opak pikseller; >= %60'i avlu poligonunda ya da on sur parcasi kutusunda (resim kolu tanimi); (b) KAPI GECIDI = dusmanin yurudugu dogru (son yol noktasi -> kapi merkezi) boyunca 8 birim seritte on sur maskesi opak orani < %15 (kapi yaricapi=genislik/2 diski yerine; disk duvar kenarlarini katiyordu); (c) kale avlunun gorsel merkezinde (N273: h02 dx 150 varsayilan, iç kale + dis sur okunur) | Kilit yalniz kapi merkezi noktasina bakinca duvar ustune dusen olcum yanlis gecti | Yol ucundan kapiya dogrusal gecit dusmanin gercek yolu degil olabilir (yol egrisi) → gorsel karede dusman yaklasirken bakilir | `gerileme.py avlu_kilidi` (araclar/avlu_kilit.py) |
| 23.12 | §4, harita (G10c) | G10c: kale ekranda en uzun kulenin EN AZ 2 kati yukseklikte (>= ~2,5 kati genislikte); TABANI ve ayak izi avlunun icinde; yuksekligi arka sur/citin ustune tasabilir; on sur maskesi tabani orter | Kullanici: 'Kale hala ufak degil mi?' (G545 = 1,34x kule) | Cok buyuk kale (2,5x) ust cubuga tasar ve ekrani ele gecirir; avlu iç genisligi yetmezse genis resim ya da kale meydani da kullanir | `avlu_kilit.py` G10c (ZORUNLU: stage2_tam; digerlerinde UYARI), olcum araclar/n274_olcek.py (stage2 844x390: kule 86x54 px, kale G815 = 172x178 px = 2,0x / 3,3x) |
