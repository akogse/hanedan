# Kullanıcının gözü: neyi beğenmez (ret profili)

Kaynak: kullanıcının bugüne kadar telefonda bulduğu ve reddettiği her şey + açıkça koyduğu kurallar.
Amaç: kullanıcı telefonda bulmadan önce bizim bulmamız. Her H4 turunda ve her "DERLEME HAZIR" demeden önce
bu listeyle EKRAN EKRAN tara (932x430 + 844x390, TR + EN). Bulguyu yalnız "hata" diye değil, aşağıdaki
madde numarasıyla yaz (ör. "P3 ihlali"). Liste kullanıcının her yeni şikâyetiyle büyür (inceleyen ekler).

Kullanıcının genel tavrı: "ufacık detayda bile kalitesizliğe tahammül etmiyorum". Şüphedeysen kusur say.
Kullanıcıya "dene/oyna/kontrol et" ancak N98 kalite geçidi sıfır bulguyla geçip inceleyen onayladıktan sonra denir. Kullanıcı oyunu açar açmaz kusur görürse geçit başarısız sayılır.

## P1 — Kodla çizilmiş görsel = yama
Düz dikdörtgen, düz renk kutu, düz çizgi, gradyan karartma, graphics ile çizilmiş çerçeve/düğme/şerit/rozet/
parıltı/geçiş efekti. Sanatın üstüne kodla eklenen her şey yama gibi görünür. Görsel istenir (Paket ZIP'i).
Örnekler (reddedildi): kimlik kartı karartması, menü düğmeleri, ilerleme çubukları, öğretici izi ve halkası,
"yeni sayfa" düz kırmızı yazısı, yedek dikdörtgen kutular, `F()` ile kodla çizilen bütün düğmeler (Giriş Ödülü "Al").
Emoji ve özel Unicode simgeler (▶ ✓ ★ ⚔ ♥ …) de P1: iOS'ta renkli emoji kutusu çıkar ("İkiye Katla"daki mavi ▶). Simge her zaman görsel.

## P2 — Ahenk: kap içeriğine göre
Kutu/balon/panel/plaka içeriğin boyuna göre boylanır. Sabit kutuda sıkışmış ya da boşlukta yüzen yazı YOK.
Yazı kenara yapışmaz, çerçeveye binmez, kutudan taşmaz. İç zemin çerçevenin dışına taşmaz.
Örnekler: brifing iç zemini çerçeveye taştı; takviye yazısı çerçeveye bindi; "English/Bilgi" alt kenara yapıştı.

## P3 — Üst üste binme
Hiçbir şey başka bir şeyin üstüne binmez: pencere HUD sayaçlarını, kurdele kaleyi/sanatı, yazı karakter
resmini, başarım şeridi ZAFER tacını, iki rehber anlatımı birbirini, hasar sayıları birbirini, seçim kartları
birbirini ve can çubuklarını örtmez. Örnekler: brifing tacı altın sayacını örttü; ad yazısı şövalyenin
bacaklarına bindi; "Günün savaşı" kurdelesi kuleleri kapattı; 5 tapınak kartı iç içe girdi; Giriş Ödülü düğmeleri pencerenin alt çerçevesine bindi; "7. Gün" yazısı tacın arkasında kaldı.

## P4 — Okunurluk
Yazılar telefonda rahat okunur (OKUMA_PX altı yok). Küçük fiyat, küçük komutan adı, küçük rehber yazısı ret.
Açık zemin üstünde açık yazı (altın ışık üstünde altın yazı) ret. Düğme yazısı iç plakaya göre küçük/ince kalıp 'kayboluyorsa' ret (Giriş Ödülü 'Al'/'İkiye Katla'): yazı iç plaka yüksekliğinin ~yarısı, kalın, konturlu; kontrast ≥ 4.5.

## P5 — Yazı tutarlılığı (oyun geneli yazı sistemi, N105)
Kullanıcı bir yerde yazı kusuru gösterdiğinde düzeltme o yerle sınırlı kalmaz: aynı rolü taşıyan BÜTÜN yazılar, bütün düğmeler, bütün rakamlar birlikte düzeltilir.
Cümle içindeki sayı metnin yazı tipinde (altın rakam seti yalnız tek başına duran sayılarda).
Türkçe karakterler eksiksiz (Ğ, Ş, İ, ı; büyük harfte de). Aynı türden yazılar her ekranda aynı boy ve tonda.

## P6 — Geçişler ve anlar
Ani beliren/kaybolan ekran ret: kahverengi/boş kare, sert kesme, sayfanın birden değişmesi, düğmenin birden
belirmesi. Önemli an (zafer, seviye atlama, kilit açılması, yeni sayfa) hissedilmeli: animasyon + ses + gerekirse
titreşim. "Çubuk doldu, o kadar" ret.

## P7 — Akış ve zamanlama
Aynı anda iki pencere/anlatım açılmaz. Rehberin hemen ardından ödül penceresi açılmaz. Oyuncu bir şeyi okumadan
yenisi gelmez. Gereksiz dokunuş, gereksiz bekleme ret. İlk dakikalar (açılış → menü → ilk bölüm) kusursuz olmalı:
kullanıcı oyunu ilk açtığında gördüğü her şeye en sert bakar.

## P8 — Hata ekranı ve yedek yok
Oyuncuya hata paneli, "Tekrar dene", boş ekran gösterilmez. "Görsel yoksa kutu çiz", "video oynamazsa resim göster"
gibi yedekler ret: sorun kökten çözülür. Arka plandan dönünce her şey ilk dokunuşta çalışır.

## P9 — Seçim ve dokunma hissi
Düğme düğmeye benzer (kabarık, basılabilir); seçili hâl uzaktan anlaşılır; dokununca tepki verir (basılma, ses).
Kilitli şey kilitli görünür ama yanlış bilgi göstermez (kilitli kahramanda seviye rozeti ret).

## P10 — Durgun karede glitch gibi görünen şey
Ekran görüntüsünde bozuk doku/hata gibi okunan efekt ret (yarı saydam, mor parlayan, iç içe geçmiş sprite'lar).
Her ekranı durdurulmuş tek kare olarak da değerlendir: mağaza görüntüsü olsa utandırır mı?

## P13 — Eksik doku
Siyah kare + yeşil çapraz (Phaser eksik doku) EN AĞIR kusur: kullanıcı 2. bölümde öğretici kartında gördü. Her görselin gösterilmeden önce yüklendiği garanti edilir; test sıfır kayıtla, doğrusal oynanarak yapılır.

## P12 — Ritim
Aynı sıradaki öğeler aynı yapıda: bir kartın altında etiket varsa hepsinde olur (Giriş Ödülü'nde yalnız 3 kartta etiket vardı).

## P11 — Boşluk ve yarım iş
Ekranda boş halkalar, "YAKINDA", yer tutucu, eksik çeviri, İngilizce ekranda Türkçe (ya da tersi) kalıntı ret.
Bir bölümün eksik yönü varsa listelenir, "sonra bakarız" bırakılmaz.

## Kullanıcının beklentisi
Kusurları kullanıcı tek tek söylemek zorunda kalmayacak. Oyun bir pencerede oyuncu gibi oynanır, kare kare izlenir; kusuru biz buluruz.

## Nasıl kullanılır
1. Ekranı aç, önce 1 saniye "ilk bakış": göze batan ilk şey ne? (Kullanıcı tam böyle bakar.)
   (N154 sınaması: iki bağımsız göz P14 olmadan 6 ekranda derinlik/yapıştırılmış kusurunu YAKALAMADI; "ilk bakış"ta P14 sorusu ayrıca, açıkça sorulur: düz baskı mı, yapıştırılmış mı?)
2. P1–P11'i sırayla uygula.
3. Bulgu: ekran | P no | ne | öneri | tür (kod/görsel/animasyon/ses).
4. Kod olanı düzelt; görsel/animasyon olanı `notlar/oneriler.md`'ye "Paket 10" etiketiyle yaz (inceleyen ZIP'e koyar).
5. Hissi gerçek telefonda anlaşılacak şeyleri (titreşim gücü, dokunuş gecikmesi) "cihazda bakılmalı" diye işaretle.

# BÖLÜM 2 — OYUNCU GÖZÜ (kullanıcının söylediklerinden bağımsız, genel ölçüt)
Yukarıdaki P maddeleri kullanıcının bugüne kadar yakaladıklarıdır; yeterli DEĞİLDİR. Oyunu mağazadan indirmiş,
bizi tanımayan, sabırsız bir oyuncu gibi de bak. Çıta: türün en iyileri (Kingdom Rush, Iron Marines, Bloons TD 6,
Rush Royale): her ekranı "bunların yanında amatör görünür mü?" diye sor.

O1 İlk 60 saniye: oyuncu ne olduğunu, ne yapacağını ve neden önemli olduğunu anlıyor mu? Bekleme, boş ekran, okunacak duvar yazı var mı? İlk dokunuşa kadar kaç saniye?
O2 Açıklık: her ekranda "şimdi ne yapmalıyım?" sorusunun cevabı tek bakışta görünüyor mu? Dokunulabilen şey dokunulabilir görünüyor mu, görünmeyen dokunulamıyor mu?
O3 Geri bildirim: her dokunuşa anında görsel + ses tepkisi; her kazanç (altın, yıldız, seviye) hissediliyor mu? Sessiz/tepkisiz an var mı?
O4 Neden-sonuç: kaybeden oyuncu NEDEN kaybettiğini anlıyor mu? Kule/düşman güçlü-zayıf yanları görünüyor mu?
O5 Tempo: bölüm içinde ve bölümler arasında sıkıcı bekleme, gereksiz pencere, art arda açılan diyalog, uzun yükleme var mı? Hızlandırma ve atlama mantıklı yerlerde mi?
O6 Zorluk eğrisi: ani duvar ya da hiç zorlanmadan geçilen uzun bölüm var mı? Bot turu sonuçlarını (kalan can, yıldız) bölüm bölüm grafikle.
O7 Ödül ve adalet: ödüller tatmin edici mi? Reklam/satın alma itici, zorlayıcı ya da yanıltıcı mı? Oyuncu kandırılmış hisseder mi?
O8 Tutarlılık: aynı işi yapan düğmeler, pencereler, sesler, yazı tonu her yerde aynı mı? Türkçe doğal mı (çeviri kokmuyor mu)?
O9 Erişilebilirlik ve cihaz: küçük ekranda parmak hedefleri ≥ 44 pt, renk körlüğünde ayırt edilebilirlik, ses kapalıyken oynanabilirlik, çentik/güvenli alan, düşük cihazda akıcılık, pil ve ısınma.
O10 Sağlamlık: arka plana alma, telefon araması, bildirim, internet kopması, uygulamayı savaş ortasında kapatma, saat değişimi, düşük depolama: oyun her durumda kaldığı yerden düzgün mü?
O11 Mağaza gözü: Apple/Google inceleyicisi ret sebebi bulur mu (çökme, yarım özellik, "yakında", sahte düğme, gizlilik beyanı, reklam kuralları)?
O12 Duygu: zafer anı coşku veriyor mu, yenilgi "bir daha" dedirtiyor mu, hikâye anları sinema gibi mi? Hiçbir an "teknik demo" gibi durmamalı.

Her oturumda O1–O12'den en az üçüne derinlemesine bak; bulguları "O no" ile yaz. Kullanıcı kararı gerektirenler (denge, para, tasarım yönü) öneri olarak inceleyene.

# BÖLÜM 3 — GENEL TEKNİK KUSUR TAKSONOMİSİ (T1–T30) (oyun kalite güvencesi; kullanıcı söylemese de aranır)
Kullanıcı: "Bu tarz kusurların bulunması gerektiğini defalarca söyledim; ben söyleyip kural olmadan da bulunmalı."
P maddeleri ÖRNEKTİR, sınır değildir. Aşağıdaki her sınıf, her ekranda ve her durumda, kullanıcı hiç söylemese de
aranır. Yeni bir kusur türü bulunduğunda sınıf buraya eklenir.

T1 Görüntüleme: eksik doku, yanlış doku, geç beliren (pop-in) doku, gerilmiş/basık görsel (en-boy bozulması), bulanık/pikselli görsel (yanlış ölçek), kenarda magenta/siyah hale, şeffaflık hatası, kırpılmış görsel, dikiş/çizgi, yanlış katman sırası (öndeki arkada), ekrandan taşan öğe, yanlış renk tonu.
T2 Yerleşim: taşma, çakışma, hizasızlık (aynı sıradaki öğeler farklı hizada), merkez kayması, güvenli alan/çentik, farklı ekran oranlarında (19.5:9, 16:9, 20:9, iPad 4:3) bozulma, uzun EN/TR metinde bozulma, büyük sayılarda (999.999) bozulma.
T3 Hareket: titreme, sıçrama, ani belirme/kaybolma, takılma (kare düşüşü), yanlış hız, döngü dikişi (animasyon başa dönerken sıçrama), yarıda kesilen animasyon, aynı anda çakışan iki animasyon, geçişte boş/beyaz/kahverengi kare.
T4 Giriş: çalışmayan düğme, iki kez tetiklenen düğme, çok küçük/kaymış dokunma alanı, arkadaki öğeye geçen dokunuş, takılı basılı hâl, hızlı ardışık dokunuşta bozulma, sürükleme/yakınlaştırmada sapma.
T5 Durum: kayıt/yükleme hatası, ilerlemenin kaybolması, aynı ödülün iki kez alınması, kilitlenme (softlock: çıkışı olmayan ekran), yanlış kilit/açık durumu, sayaçların tutarsızlığı, zaman/gün hesaplama hatası.
T6 Ses: eksik ses, kesilen ses, üst üste binen/çatlayan ses, ses seviyesi dengesizliği, sessiz modda davranış, müziğin geçişte kesilmesi, arka plandan dönüşte ses.
T7 Metin: yazım hatası, çevrilmemiş metin, yanlış dil, eksik glif (Ğ Ş İ ı), kesik metin, emoji/özel simge, tutarsız terim (aynı şeye iki ad).
T8 Performans: kare hızı, bellek, yükleme süresi, ısınma, düşük cihazda takılma, uzun oturumda bellek sızıntısı (30+ dk).
T9 Platform: arka plan/ön plan, kesinti (arama, bildirim, Denetim Merkezi), internet kopması, ilk kurulum, güncelleme sonrası kayıt, yön/çentik, iOS ve Android farkları, mağaza kuralları.
T10 Hata günlüğü: konsol hatası, uyarı, yakalanmamış söz (promise), __MISSING, 404 dosya: SIFIR olmalı.


T11 Gerçek cihaz yakınlığı: Playwright WebKit (iOS Safari motoru) + Android benzeticisi düşük profil (2 GB RAM, eski GPU); KTX2/basis dokuları cihazdaki biçimle (ASTC/ETC2) çözülmüş hâliyle: bantlaşma, bloklaşma, ön-çarpılmış alfa halesi; webp aslıyla yan yana karşılaştır.
T12 Kare hızından bağımsızlık: iPhone 14 Pro Max 120 Hz (ProMotion), Düşük Güç Modu 30 Hz, Android 90 Hz: oyun hızı, mermi, animasyon, tween süreleri, zamanlayıcılar AYNI olmalı (kareye değil zamana bağlı). 30/60/120 Hz'de aynı bölümü oynat, sonuçlar ve süreler eşit mi?
T13 Ekran çeşitliliği: 16:9 (iPhone SE/8), 19.5:9, 20:9 ve 21:9 uzun Android, iPad 4:3, katlanır; yatayda çentik/Dinamik Ada SOLDA ve SAĞDA (telefon iki yöne de çevrilebilir, oyun sırasında çevirme); alt ana ekran çubuğuna yakın düğmeler (iOS kenar kaydırma hareketi çakışması).
T14 Kesintiler: gelen arama, alarm, Siri, Denetim Merkezi, bildirim, ekran görüntüsü, uygulama değiştirici, kilit ekranı, arka planda sistemin uygulamayı öldürmesi ve geri açılış (kaldığı yer), ödül alınırken/satın alma sürerken arka plana alma (çifte ödül, kayıp ödül).
T15 Ses oturumu: sessiz düğmesi, başka uygulama müzik çalarken (oyun müziği ne yapmalı), Bluetooth kulaklık takıp çıkarma, ses kısma, reklam sesi sonrası oyun sesinin dönüşü.
T16 Giriş sınırları: iki parmakla aynı anda iki düğme, çok hızlı art arda dokunma, geçiş/animasyon sırasında dokunma, uzun basma, düğmeden kaydırarak çıkma, Android GERİ tuşu/hareketi (her ekranda ne yapar; pencereyi kapatmalı, savaşta duraklatmalı, ana menüde çıkış onayı).
T17 Kayıt ve sürüm: önceki derlemelerin (#1–#4c) kayıtlarından açılış (ilerleme, altın, kahraman, ayar kaybı yok), bozuk/yarım kayıt, ilk kurulum, güncelleme sonrası; cihaz saati/saat dilimi değiştirilerek günlük ödül istismarı ve gün atlaması.
T18 Ağ ve para akışları: internetsiz açılış, yavaş ağ, reklam yok/yüklenemedi (ödüllü düğme ne gösterir), reklam yarıda kapatma, satın alma iptali/hatası/bekleyen ödeme, "Satın Alımları Geri Yükle" (Apple zorunlu), aynı satın almanın iki kez işlenmesi.
T19 Uzun oturum: 90 dk kesintisiz oyun: bellek büyümesi (sızıntı), kare hızı düşüşü, ısınma; 32 bölümü art arda oynayınca bellek başa dönüyor mu?
T20 Mağaza uyumu: iOS PrivacyInfo.xcprivacy (AdMob için zorunlu), App Tracking Transparency izni ve metni, AB/GDPR için UMP izin penceresi, yaş derecesi ile reklam içeriği; Android hedef API (güncel Play şartı), 16 KB sayfa boyutu uyumu, Android 15 kenardan kenara (edge-to-edge) zorlaması ve sistem çubukları, uygulama boyutu ve ilk açılış süresi.
T21 Yerel ayar: Türkçe yerel ayarda büyük/küçük harf (i/İ, ı/I), sayı biçimi (1.000 / 1,000) her iki dilde tutarlı, İngilizcede tekil/çoğul ("1 waves" olmamalı), cihaz dili Türkçe ama oyun İngilizce (ve tersi).
T22 Ekonomi ve kilitlenme: gerçek oyuncu becerisiyle (bot değil, orta beceri benzetimi) zorluk eğrisi; parasız/çıkışsız kalınan durum var mı (softlock); ödül ve satın alma çifte tetiklenmesi.
T23 Sanat tutarlılığı: cihaz ölçeğinde her görselin netliği (biri bulanık/pikselli kalmasın), ışık yönü (sol üst), gölge, renk sıcaklığı, çizim tarzı; yeni gelen görselin eskilerle yan yana uyumu; birim/kule/kahraman boy oranları.
T24 Derinlik ve sıralama: yürüyen birimlerin kule/ağaç/kalenin ÖNÜNDE mi ARKASINDA mı geçtiği (y'ye göre derinlik), mermi/efektin yanlış katmanda kalması, can çubuklarının birbirinin üstüne binmesi.
T25 Oyun mantığı: menzil dışına ateş, ölü/kaybolan hedefe giden mermi, yoldan sapan düşman, eksi can, yanlış hasar sayısı, etkinin (yanma, yavaşlatma) görselinin süresiyle uyumu, aynı anda ölen düşmanların ödülü.
T26 Metin–mantık tutarlılığı: ekranda yazan her sayı ve vaat (%35 can, +150 altın, "en fazla 6 kule", yetenek açıklamaları, mağaza paket içerikleri) koddaki gerçek değerle AYNI mı; her birini oyunda ölçerek doğrula.
T27 Ses–görüntü uyumu: saldırı/vuruş/ölüm sesi doğru karede mi, sesi olmayan önemli eylem, aynı sesin aşırı tekrarı (40 okçu aynı anda), müzik geçişlerinin zamanı.
T28 Animasyon bütünlüğü: bekleme döngüsünün dikişi, saldırı animasyonunun vuruş anı, ölüm animasyonunun yarıda kesilmesi, ters yöne bakan birim, kare atlaması.
T29 Hukuk ve lisans: yazı tipleri, sesler, müzik (ElevenLabs ticari koşulları), görsellerin ticari kullanımı, "Dynasty Siege" adının mağazada çakışması/marka; gizlilik politikası sayfasının erişilebilir ve koddaki gerçek davranışla uyumlu olması.
T30 Yayın sonrası görünürlük: çökme/hata kaydı yayında da görülebiliyor mu (şu an yok: oyuncunun yaşadığı hatayı hiç bilmeyeceğiz), kaydın cihaz değişiminde/silip yüklemede korunması (bulut kayıt yok: ilerleme kaybolur). Bunlar KULLANICI KARARI: seçenekleri ve gizlilik etkisini yaz, uygulama.

YÖNTEM: her sınıf için otomatik denetim (kalite_gecidi.py + kare_izci.py) + oyuncu gibi oynarken göz. Hangi sınıfın hangi ekranda nasıl denetlendiği `notlar/inceleme/kapsam.md` tablosunda; boş hücre = denetlenmemiş = geçit geçmedi.

## Sık kaçan denetimler (kalibrasyon sonrası eklendi; her ekranda ayrı ayrı yap)
- **Yuvaya oturma:** kule, yapı, kahraman, rozet kendi taban/yuva dairesinin tam ortasında mı? Her birini 1:1 kırpıp taban merkeziyle karşılaştır (10 px kayma bile kusur).
- **Yazı sanata ait mi:** yazı ve rakamlar plakaya işlenmiş gibi mi (kabartma, mürekkep, ışık yönü), yoksa üstüne yapıştırılmış düz dolgu + aynı kalın kontur mu? Her rol için sor.
- **Düğme ve sekme derinliği:** plaka hacimli mi (cam/metal ışığı, gölge, kenar pahı) yoksa düz boyanmış renk alanı mı? Süslü çerçevenin içindeki düz mavi/kırmızı yüzey kusurdur.
- **Harita mantığı:** her yol kesintisiz olarak kalenin kapısına/köprü ayağına ulaşıyor mu? Başlangıçtan kapıya parmakla izle; arada çimen, su, boşluk kalıyorsa kusur.
- **Yüzey testi (her düğme ve sekme için zorunlu):** yüzün ortasından 4 kat büyütülmüş kırpık al; ışık yansıması, ton geçişi, doku ya da kabarıklık yoksa (tek renk ya da neredeyse tek renk alan) bunu AYRI bir bulgu olarak "düz boyalı yüz" diye yaz; hizalama ve yazı bulguları bunun yerine geçmez.
- **Yüzey/yuva testi — yazı yuvası (N151; yazı veya rakam taşıyan HER plaka, hap, rozet, kurdele, sekme, fiyat plakası, HUD yuvası için zorunlu):** yazının yanındaki iç yuvayı 1:1 kırp ve üç şeyi ayrı ayrı ölç/yaz: (a) yazı yuvadan büyük mü: harf yüksekliği yuva iç yüksekliğinin %70'inden fazlaysa, ya da soldaki/sağdaki boşluk yuva genişliğinin %8'inden azsa, ya da yazı yuvanın kenarına/çerçevesine değiyor veya dışına taşıyorsa = 'yazı yuvaya sığmıyor' bulgusu; (b) yuvanın içinde boşluk var mı: yazı bir yana yaslı, ikon ile yazı sıkışık/bitişik, yazının bir ucu kesik ya da yuvanın diğer yarısı boş ise = 'yuva içi dengesiz' bulgusu (örn. 'İzle' kesik, '11 DALGA' kenara değiyor); (c) plakasız sayı var mı: kaynak/fiyat/miktar sayısı (örn. 1.000.010, 20 Mn) bir plaka/yuva bileşeninin içinde değil, havada duruyorsa = 'plakasız sayı' bulgusu. 'Yazı iyi okunuyor' bu üçünün yerine geçmez; her biri ayrı bulgu satırıdır.

## P14 — Düz baskı gibi mi, resimler yapıştırılmış gibi mi? (N154/N155, kullanıcı gözlemi 22 Ara)
Kullanıcı: "ekranlar A4 kâğıda basılmış gibi; içteki resimler Paint'le kesilip yapıştırılmış gibi, rödaj yok." Her ekranda şunları sor:
1. **Düz baskı mı (aynı düzlem, gölge/derinlik yok)?** Ölçülebilir ipuçları: (a) panelin alt/sağ kenarından 10-60 piksel ötede parlaklık profili düz mü (gölge geçişi yok = kusur; panel altı gölge ≥%15 koyulaşma ve yumuşak eğim beklenir); (b) arka plan Laplace-varyans/ortalama² oranı perdesiz kareye göre düşmüyorsa arka plan netliği korunuyor (bulanık değil); yalnız karartma = kusur; (c) panel içi yüzey tek ton mu (merkez ile köşe parlaklık farkı <%10 = ışık/vinyet yok); (d) hiçbir canlı ayrıntı (dalgalanma, titreme, toz, parıltı) yok, iki ardışık kare arası fark sıfır.
2. **Resimler yapıştırılmış gibi mi (çıplak dikdörtgen, rödajsız kenar)?** İpuçları: resim kenarında 1-2 piksellik keskin geçiş (kenar boyunca parlaklık sıçraması >%30, yumuşak geçiş yok); resim ile çerçeve arasında iç gölge/koyulaşma yok; figür zemine basmıyor (ayağın altında gölge yok); iç içe resim ve plaka aynı ışık yönünü almıyor; harita düğümleri aynı boy ve gölgesiz.
Tam ekran kareyi 1:1 kırp: resim kenarını, paneli ve altını ayrı bak. Bulgu P14 + (a/b/c/d) ya da 2 ile yazılır. Ölçüt cümlesi (N155): "Bu ekran oyunun dünyasının içinde mi, yoksa dünyanın üstüne konmuş bir form mu?" — ikincisiyse KIRMIZI.

- **Yakınlaştırma uçları (N177/N178; her savaş ekran sınıfı için ZORUNLU, 3 durum: en uzak, varsayılan, en yakın):** savaş ekranında iki parmakla en uzağa ve en yakına getirilmiş kareye bak. (a) En uzak: harita kenarının dışında aynalı/gerilmiş/karartılmış şerit, dikey çizgi veya ızgara, baş aşağı sarkan dağ/ağaç var mı; çıkarsa BULGU (ölçüt: harita dışı piksel 0, ya da düz tek renk geçici zemin işaretli). (b) En yakın: sanat 1:1 kırpıkta bulanık/pikselli mi (doku 1:1 ölçeğinden fazla büyütülmüş mü), kale/kule HUD ile çakışıyor ya da kenardan kesik mi. (c) Varsayılan: oyun alanı (yol girişi, kule yuvaları, kale kapısı) üst-alt menüden kesik mi. Ölçüm: `python araclar/zoom_olcum.py <bölümler> <sınıflar> --kare`.
