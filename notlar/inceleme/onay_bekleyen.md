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

## N105 yazı tabanı — durum (18 Ara, bilgisayar kapanmadan önce devir)
- Kök değişiklik: `okunur()` her yazıyı en az 39 birime çıkarır; düğme yazısı (`dugmeYazisi`) tabanı 39; `sayiYaz` 10 milyon üstünü sıkıştırır (TR "20 Mn", EN "20M"); uzun metinler kısaltıldı (usta.alt, mg.*, glory.lockedRelic, priority.*, etk.*, rapor.baslik, end.next, unvan.hedef, sandik.adK, map.endlessK, weekly.d); başarımlar 6'lı sayfa; brifing resim solda, yazılar yanında 39 punto.
- Tam geçit TR+EN 932x430, EK+PERF: TOPLAM 0, fps 60.5. Yazı dökümünde 39 altı: 2 satır kaldı → etkinlik kartı "Cam Kale + Devler Yürüyor" (36/38, haftalık sefer kural satırı) — kart genişliğine sığmıyor; çözüm: kural adlarını iki satıra bölmek ya da kısa kural adları.
- `yaziRol(sahne, rol, metin, kap)` tek yardımcı HENÜZ YAZILMADI (N112-e): 316 `add.text` çağrısı hâlâ doğrudan; taban kökte (okunur) sağlandığı için ölçüm sıfıra yakın, ama rol tablosu/migrasyon açık iş.
- Açık: Android emülatör (SDK kurulumu onaylı) + `bmgr` yedek testi; PrivacyInfo.xcprivacy'nin codemagic'e bağlanması; T15/T23/T26–29; 5 farklı ekran boyutunda (667x375, 844x390, 1000x430) yazı dökümü yeniden ölçülmedi — yalnız 932x430 temiz.

## N114 Sentry — durum (18 Ara 17:50)
- Hesap kullanıcı tarafından Google ile açıldı, veri bölgesi AB seçildi. "Set up manually" ile JavaScript projesi oluşturuluyor (depo bağlanmadı, ajan komutu kullanılmadı).
- Kalan (kullanıcıyla): proje ayarlarında IP saklama kapalı + Data Scrubber açık; DSN'yi Codemagic'te gizli `SENTRY_DSN` olarak ekle; auth token yalnız kaynak haritası gerekirse (kod küçültülmediği için şimdilik gerekmiyor); test hatası → panoda görünme doğrulaması.
- Yerel doğrulama zaten var: `araclar/rapor_denetimi.py` (sahte alıcıyla zarf biçimi, çevrimdışı kuyruk, PII yok).

## N114 Sentry — kurulum tamam (18 Ara 18:00)
- Kuruluş `dynastysiege` (AB), proje `javascript` (Error monitoring yalnız; replay/tracing kapalı). Kuruluş ayarları: Require Data Scrubber açık, Prevent Storing of IP Addresses açık, Default Scrubbers açık (kullanıcı onayladı).
- DSN Codemagic'te `sentry` grubunda gizli `SENTRY_DSN` olarak eklendi; `codemagic.yaml` iki akışta `groups: - sentry` okuyor (yaml yerelde ayrıştırılamadı, ilk derlemede görülecek).
- Açık: bir derleme sonrası uygulamadan test hatası göndermek → Sentry panosunda görünme doğrulaması (cihaz/TestFlight gerekir). Kaynak haritası gerekmiyor (kod küçültülmüyor).

## N115 — Sentry derlemesiz doğrulandı (21 Ara)
- Yerel web kopyası `www_hazirla.js` + `SENTRY_DSN`, `SENTRY_ENV=test` ortam değişkenleriyle hazırlandı; üç olay gitti, Sentry 200 döndü, panoda göründü: `N115_sentry_pano.jpg`.
- Oyun içinden atılan hata okunur yığın iziyle geldi (`index.html:4370:21 in Ge`, `index.html:7990:6`). `index.html` küçültülmediği için kaynak haritası ve sentry-cli/auth token GEREKMİYOR.
- Bulgu ve düzeltme: panoda IP'den türetilmiş ŞEHİR görünüyordu (IP saklama kapalı olduğu hâlde). Olaya boş `user.geo` eklendi; sonraki olayda konum yok.
- İlk iki sınama olayında şehir bilgisi Sentry'de kayıtlı kaldı (yalnız kendi sınamamız).

## T26 (21 Ara) — çalışan kararı ve kullanıcı kararları
- KARAR (çalışan): Sarya'nın 5 yıldız üstün büyüsü kodda etkisizdi; Avcı İşareti süresi 10 → 16 sn, arama alanı x1,6 (öteki üstün büyülerin katsayısı). Kartal Yuvası/Ok Yağmuru kritiği, Thorgar'ın Rün Taşı bonusu, kışla ustalığı ve Ateş rününün asker hasarı artık gerçekten uygulanıyor. Denge tabloları değişmedi; bu dört durumda oyun biraz güçlendi, denge simülasyonu koşulmadı.
- Kullanıcı kararı: Rün Taşı menzilindeki kulede Ejder Kalbi / Demirci Ateşi / Örs / Mabet çarpanları toplanmıyor (büyüğü alınıyor). Varsayılan: böyle kalıyor (toplamak dengeyi değiştirir).
- Kullanıcı kararı: günlük/haftalık/akında kahraman güçleri kapalıyken ganimetin kule hızı ve asker canı açık kalıyor. Varsayılan: böyle kalıyor.

## Görsel istekleri
- Hanedan rütbesi (N142-8; kapalı): Bey / Paşa / Sultan için isim yanı nişanı (küçük, 3 adet), sıralama satırı çerçevesi (3), ittifak unvan plakası, rütbe rengi (taslak: #b08d57 / #8fb4d9 / #c2403f), rütbe atlama töreni (≤3 sn, Taç Giyme düzeni) ve sesi. Karar: eşikler (toplam harcama, USD liste): Bey 4,99; Paşa 29,99; Sultan 99,99. Sunucuda rütbeyi yazacak makbuz doğrulama işlevi henüz yok.
- Kozmetik mağaza "Hanedan Hazinesi" (N143; görseller gelmeden oyuncuya kapalı): önce **Kızıl Ay** seti (`kizil_ay`), sonra `buz_tahti`, `altin_cag`. Set başına: kale görünümü (`kale_<set>`, hasar/hava halleriyle), 6 kule x 3 seviye (`kule_archer|barracks|fire|frost|ballista|storm_<set>`), sancak, arma motifi, zafer gösterisi, set nişanı halesi, Efsane mermi/isabet sayfaları ve sesi, Taç Giyme animasyonu + 4 kahraman repliği sesi, gravür, mağaza önizlemeleri. Temel arma motifleri: kalkan, kılıç, kule. Referans kırpıkları: `notlar/kozmetik_ref/`. Sefer Sancağı ücretli şeridi için ayrıca `arma_sN`, `sancak_sN`, `kale_sN`.
- N143 için karar istenenler: (a) "%8 tavan" savaş değerlerinin (kule hızı, kale canı) her birine uygulandı; savaş altını (+%5 / +%10) ekonomi payı sayıldı, tavana girmiyor. (b) Kale canı aşağı yuvarlanıyor: 20-24 canda Soylu +%3 sıfır can ekler. (c) Sezon ödülü ve temel görünümler güç vermiyor. (d) Elmas fiyatları (Soylu 300, Hanedan 1600, Efsane 3500, Sandık 7000) ve USD basamakları (1,99 / 9,99 / 19,99 / 39,99) öneridir; güç satıldığı için mağaza metninde açıkça yazılmalı.
- Vakayiname boss gravürleri (N140-4), 10 adet, mürekkep çizimi, saydam zemin: Goblin Şefi (`goblinChief`), Ulu Kurt (`alphaWolf`), Haydut Yüzbaşı (`banditCaptain`),
  Garrik (`garrik`), Iskar (`iskar`), Kemik Kral (`kemikKral`), Kızıl Haberci (`kizilHaberci`), Varhol Komutanı (`varholKomutani`), Buz Trolü Reisi (`buzTroluReisi`),
  Kemik Dev Atası (`kemikDevAta`).
- Vakayiname çağ sonu illüstrasyonları (N140-5): 8 adet (her 4 bölümlük perdeye bir tane).
- Zafer animasyonu videoları (`anim_kh_zafer_aldric`, `_velmora`; tur 2 bulgu 1): kılıç kalkık karelerde kabzanın çevresinde koyu kırmızı kutu, namlunun üstünde kahverengi ikinci kenar, pelerinde dikdörtgen yama; Velmora asa yatık karelerde dikey ek izi. Kusur 1280×720 kaynak videonun içinde (kesim değil). Gereken: aynı hareketin lekesiz, en az 1920×1080 yeniden üretimi. Eski sayfa daha kötüydü (elin altında bulanık şerit, mor saçak), yenisi kaldı; bulanıklık kesim ölçeğindendi ve giderildi (figür 346 → 640 px).
- Geri sayım halkası (tur 2 bulgu 33): dalga borusu ve "ikinci şans" sayacının çevresindeki halka düz kod çizgisi. Gereken: süslü altın halka (boş yatak ve dolgu, saydam zemin, 512×512). Sayının plakası eklendi.
- Savaş haritası tabloları (görsel denetim bulguları 24, 25): 932×430 gibi geniş ekranda görüş tablodan geniş kalıyor (2796 birim görüş, 2304 birim tablo; her yanda ~246 birim). Bu şerit tablonun aynalanmış kopyasıyla dolduruluyor; simetrik ağaç, ev, kemik, meşale çiftleri görünüyor. Gereken: aynı tabloların iki yana çizilerek genişletilmiş hâli (her yanda en az %12, toplam en boy ≈ 2800×1536 oranı); mevcut orta alan piksel piksel aynı kalmalı. Kodla yalnız karartmadaki dikiş şeritleri giderildi.
- Ses anahtarının dolgusu (`kh_anahtar_yatak` için): açık ve kapalı iki iç dolgu (cam/mine dokulu). Şu an kodla çizilen düz yeşil/kömür kutu (ayarlar, duraklat; bulgu 34).
- Takvim 7. gün kartı (`takvim_gun_karti_yedinci`): taç şeridin üstüne biniyor, "7. Gün" yazısı öteki günlerle aynı hizaya gelemiyor (bulgu 52).
- Zafer/yenilgi sancakları (`z_yenilgi_sancagi`, `z_zafer_sancagi`): kenardaki mor hale temizlenmiş kesim (bulgu 63).
- Tur 3 (savaş kolu) düşman giriş sancağı: yol girişindeki kodla çizilen üçgen bayraklar kaldırıldı. İstenirse girişler için boyalı küçük sancak (saydam zemin, 256×384).
- Tur 3 (savaş kolu) düğme yüzleri: mavi, kırmızı ve pasif cam yüzler (kenarda testere dişi/beyaz şerit; `z_dugme_*`), temiz kesim.
- Tur 3 (savaş kolu) kapatma düğmesi: çapraz kılıç "savaş" gibi okunuyor; süslü X ikonu (saydam zemin, 256×256).
- Tur 3 (savaş kolu) savaş HUD: hız "1×" hapı, savaş bilgi tablosu satır ayıracı ve xp çubuğu dolgusu.
- Kuş sürüsü (`anim_dunya_kus_suru`, tur 3): haritada mor kenarlı bulanık leke gibi duruyor. Temiz kesilmiş, koyu, net 4 karelik sürü.
- Karşı saldırı kartı (`karsi_saldiri_karti`, tur 3): pencere boşluğu keskin dikdörtgen ve kılıçları kesiyor; kemerli/süslü iç çerçeve. Harita küçük resimlerindeki gri fırça izi yol da düzeltilmeli.
- Günün Savaşı rozeti (`rozet_gunluk`, tur 3): öteki iki etkinlik madalyonu gibi dolu zeminli ve çerçeveli olmalı.
- Kahraman kartı seçim ışığı (`kh_kart_isik`, tur 3): kemerli kart biçimine uyan ışık (yuvarlak dikdörtgen değil).
- Kitap zemini (vakayiname, tur 3): geniş ekranda iki yanda siyah şerit kalıyor; 2796×1290'ı dolduran masa/kitap zemini.
- Başlangıç paketi afişi ve çerçevesi (tur 3): sandık alttan üstten kırpık, çerçeve ince düz çizgi; 1200×210 oranında süslü şerit.
- Duraklat "Yeniden Başla" yüzü (tur 3): taçlı gümüş düğme ana eylem gibi duruyor; "Al/pasif" yüzündeki sürtme izleri de temizlenmeli.

## Kullanıcı kararı — kapalı test analitiği (21 Aralık, KARAR (çalışan): şimdilik yalnız cihazda)
Analitik olayları cihazda tutuluyor; harici testçilerin sayaçları bize ulaşmaz. Seçenekler (ayrıntı `kapali_test.md`): destek e-postasına kısa özet eklemek, ya da var olan Sentry'ye kimliksiz özet göndermek (gizlilik etiketi ve metni önce değişmeli).

## KOL D — vakayiname / destan (21 Ara)
KARARLANDI (N140): 1-8 ve 12 uygulandı; 10-11 kararı GOREVLER N140'ta; 9 kullanıcı cevabı bekliyor. Aşağısı soruların ilk hâli.

1. **Patent (öncelikli, hukukçu).** US10926179B2 (Nemesis), bitiş 2036. 1. istem geniş görünüyor. Oyunda ZATEN iki yakın mekanik var: "ezeli düşman" (kaçan düşman ad alıp döner) ve boss "kin" direnci. Seçenek: (a) yayından önce üçü birlikte hukukçuya sorulsun (öneri); (b) görüş gelene kadar ezeli düşman kapatılsın; (c) olduğu gibi kalsın.
2. **İki "Vakayiname".** Oyunda 32 hikâye sayfalı Vakayiname ekranı zaten var; yeni tasarım oyuncunun savaş kayıtları. Seçenek: (a) aynı kitapta hikâye sayfasının altına savaş kaydı (öneri); (b) ayrı sekme; (c) yenisi eskisinin yerine.
3. **Eski oyuncunun boş kitabı.** Geçilmiş bölümlere geriye dönük sayfa yazılsın mı? Ayrıntılar (kıl payı vb.) bilinmiyor. Şu an: yazılmıyor.
4. **Boss gravürü sayısı.** Tasarım 8 diyor; kodda 7 boss + 3 bölge şampiyonu = 10 (şu an 10'una da başlık veriliyor).
5. **Çağ sonu sayfası** her 4 bölümlük perdede mi (8 illüstrasyon, şu anki kod), 16 bölümlük çağda mı (2)?
6. **Ferman ödülü.** Yalnız mühür mü (şu anki kod), hazine/elmas da mı?
7. **Fermanlar ne zaman açılır?** Bölüm geçilince mi (şu anki kod), sefer bitince mi?
8. **Ad karışıklığı.** "Fermanlar" (kural modu) ile "Sefer Fermanı" (sezon kartı) aynı kelime. Birinin adı değişsin mi?
9. **Zorla reklam.** Gelir modeli "zorla reklam yok" diyor; oyunda bölüm arası reklam ve "Reklamsız Krallık" ürünü var. Bölüm arası reklam kaldırılsın mı, ürün ne olsun? **Güncel (N141, 21 Ara):** bölüm arası reklam kaldırıldı; ürün "Habercisiz Krallık".
10. **Abonelik + sezon kartı** ikisi birden mi, önce yalnız kart mı? (öneri: önce kart, abonelik veriye göre)
11. **Günün Kuşatması ve ligler.** Günlük savaş zaten var. Tek deneme + sıralama için sunucu gerekir: kapalı test sonrasına bırakılsın mı? (öneri: evet)
12. **İki yol sorusu** ilk açılışta sorulsun mu? (öneri: hayır; "geç" düğmesi + Ayarlar anahtarı)

## Takip — 21 animasyonun KTX2 kayıtları (21 Aralık)
Yeni sayfalar webp yükleniyor; ekran kartı belleği arttı. KTX2 yeniden üretilmeli (kaynak webp -> kaynak-gorseller dalı).
## KOL E — sunucu (N139, 21 Aralık)
1. **Java (JDK 21).** Firebase emülatörü ve güvenlik kuralı testleri Java ister; bu iş bilgisayarına kurulmadı. Seçenek: (a) Java kurmaya izinli bir
   bilgisayar/CI (GitHub Actions) üzerinde çalıştırmak (öneri), (b) bu bilgisayara kurulum izni. O ana dek kurallar ÇALIŞTIRILMADI.
2. **Firebase projesi.** Kendi Google hesabınızla siz açacaksınız (`notlar/firebase_kurulum.md` B).
3. **Blaze planı.** Cloud Functions için kart gerekir; 10 USD bütçe uyarısı (harcamayı durdurmaz).
4. **Hukuk.** Gizlilik eki, KVKK yurt dışı aktarım yükümlülüğü, veri sorumlusu adı/adresi (`notlar/inceleme/N139/gizlilik_taslagi.md`).
5. **Sohbet moderasyonu.** Apple 1.2 için şikâyetlere bakacak biri gerekir (hedef 24 saat). Kim bakacak? Seçenek: (a) siz, (b) ilk sürümde sohbet
   kapalı, yalnız hazır mesajlar (öneri: kalabalık oluşana dek b).
6. **Skor hilesi.** Savaş yeniden oynatılamadığı için sınır denetimi aşılabilir. Sıralamada değerli ödül açmadan önce tohumlu/kayıtlı simülasyon
   yapılsın mı? (öneri: evet; o zamana dek ödüller küçük ve kozmetik)
7. **Günün Kuşatması sunucuda** herkese aynı bölüm (5–32) ve kural; henüz o bölümü açmamış oyuncu da oynar. Uygun mu? Deneme hakkı 1. Uygun mu?

## Kullanıcı kararı — Android SDK lisansları (N140)
Android SDK kurulumu lisans sözleşmesi kabulü istiyor. Sözleşmeyi sizin adınıza kabul etmiyorum; isterseniz kurulumda lisansları kendiniz onaylayın ya da pencereden açıkça "Android SDK lisanslarını kabul et" yazın.

- **ElevenLabs ödemesi (22 Ara) — KAPANDI:** fatura ödendi, 02:07 denemesi başarılı; tac_giyme_fanfar ve kizilay_isabet üretildi, işlenip ses/ klasörüne bağlandı (notlar/ticari_sesler.txt).
- **Hedef API 36 (kendim karar verdim):** Play 31 Ağu 2026'dan beri yeni uygulamada API 36 ister; `codemagic.yaml` Android hattı Capacitor 7 ile bunu elle sağlıyor. İlk derleme düşerse Capacitor 8'e geçiş (iOS'u da etkiler) gerekebilir: haber veririm, sizden karar istemem.
- **Yeni keystore üretimi ve Codemagic'e `hanedan_keystore` olarak yüklenmesi:** yalnız siz yapabilirsiniz; şifreleri ve .jks dosyasını yedekleyin (kaybolursa güncelleme imzalanamaz).
- **Play'de dil/ad:** varsayılan dil Türkçe, ad "Dynasty Siege: Kale Savunması" (metinler.md ile aynı). Uygun mu?
- **Gizlilik/destek URL'si:** site deposu yarın; o zamana dek mağaza formunda yer tutucu. Depo gizliye alınırsa mevcut github.io gizlilik adresi düşer: önce site, sonra gizliye alma sırası korunmalı.
- **Hedef kitle 13+** (çocuklara yönelik değil; AdMob çocuk işaretlemesi yok): onay?
- **Telefon denemeleri:** ilk Android kurulumda geri tuşu, ödüllü reklam (deneme kimliği), lisans testçisiyle bir satın alma ve kenar boşlukları gözle bakılacak.

## A5 hukuk kararları (N171 Kol C, 22 Ara) — kullanıcı onayı/kararı gerekenler
Belgeler: `magaza/kosullar.md`, `magaza/gizlilik.md`, `magaza/uyum_listesi.md`, `lisanslar.md`, `magaza/marka.md`. Hepsi TASLAK; hukuk danışmanı bakmalı.
1. **Yayıncı kimliği** (ad/adres; bireysel mi şirket mi) ve **destek e-postası** — belgelerde `<YER TUTUCU>`; Apple/Play ticari satıcı (trader) bilgisi de buradan.
2. **Uygulanacak hukuk ve yetkili mahkeme** (`kosullar.md` madde 14).
3. **Kullanım Koşulları metnini onayla**; özellikle iade/sanal para (4.1-4.2), sorumluluk sınırı (10), yaş 13+ (2).
4. **Koşullar bağlantısı:** Apple standart EULA'da kalsın mı, özel koşullar (`kosullar.html`) mı? (oyun.js ~19245 şu an Apple EULA'ya gider.)
5. **Sentry saklama süresi** (öneri 90 gün; Sentry panosundan ayarla) ve silme isteği yolu (e-posta) — `gizlilik.md`.
6. **Hareketsiz çevrimiçi hesap saklama süresi** ve Firestore veri konumu (çevrimiçi açılırken).
7. **OpenAI (ChatGPT görselleri) ve ElevenLabs ticari kullanım koşulları** güncel metninden doğrula, "doğrulandı + tarih" yaz (`lisanslar.md` §3-4).
8. **Marka:** USPTO/EUIPO/TÜRKPATENT/mağaza adı sorgularını yap (`marka.md` §4); en yakın rakip "Dynasty War: Tower Defense". Ad değişir mi kararı sorgu sonucuna göre.
9. **PrivacyInfo.xcprivacy / App Privacy:** Sentry kurulum kimliği (Identifiers) ve AdMob kalemleri formda nasıl işaretlenecek (`uyum_listesi.md` tutarsızlık 4).

## Tasarım kararı: brifing orta sütun, 'Meydan' ödül satırı düşebilir (N171, 22 Ara)

Durum: bölüm brifinginin orta sütunundaki durum bloğu (olay/hikâye, ganimet odağı, hava, meydan, kin) yazı küçültülmeden sığmıyorsa meydan, sonra ganimet odağı satırı bloktan düşer. Zor bölümlerde (örn. 16, 32) beş satır birden olunca meydan 'En fazla 4 kule türü + hazine ödülü' satırı görünmez.
Neden: kullanıcı kuralı yazı küçültmeme; kutu 660 geniş ve 'Takviyeler' başlığına kadar ~200 birim yükseklik.
Öneri (yerleşim): meydan satırını orta sütundan çıkarıp haritanın altındaki yıldız tepsisinin yanına ya da 'Önerilen' bloğunun altına tek satırlık plaka olarak taşımak (rozet + kısa metin, yazıdan büyür); orta sütunda hikâye, ganimet, hava, kin kalır. Alternatif: hikâye cümlesini ilk açılışta göstermek, tekrar oynamada gizlemek.
Karar bekliyor: yerleşim önerisi onaylanırsa brifing grubunda uygulanır (kompozisyon notu kompozisyon/brifing.md yazılacak).

## A3 (c) karar kalemleri — arayüz ekibi (N186)
- F22 zafer: "+30 DENEYİM" açık mavi (renk anlamı dışı). Öneri: kahraman XP rengi altın (#f4dc90) olsun; mavi yalnız elmas/büyü için kalsın.
- F28 harita: kırmızı düğümler (20/24/28/32) ve "?" rozetleri açıklamasız. Öneri: ilk görülüşte tek seferlik kısa ipucu ("Kırmızı: patron bölümü", "?: gizli ödül"); metin onayı gerekli.
- F36 Şan Salonu > Başarımlar: tamamlanmış ama ödül alınmamış kartta "Tamamlandı/Al" işareti ve "Kazanılan 0/20" çelişkisi. Öneri: tamamlanan kartta Al düğmesi, sayaç alınmış sayısını göstersin.
- F37 Şan Salonu > Ustalık: dokuz satır aynı boş durum. Öneri: boş kademeli satırlar tek "Henüz kademe yok" kartına birleşsin.
- F48 açılış: TR dilinde logo/slogan İngilizce, "Hanedan Kuşatması" görünmüyor. Öneri: TR'de logo yine İngilizce marka görseli kalır, altına TR slogan metni; marka adı kararı sahibinde (T7).
- F56 pencere sesleri: malzeme sesi yalnız bazı pencerelerde. Öneri: kalan pencerelere (etkinlik, takvim, çanta) mevcut ses setinden aynı aileyle atama; ses kolu kararı.

## A3 (c) ek — arayüz ekibi (N186 turu 3)
- F26 EN harita sağ sütun: "HERALD / Double today / 3 left" 3 satıra sarılıyor (plaka yüksek), SONSUZ plakası Ayarlar düğmesine ~4 birim. TR 932/844 temiz. Dikey bütçe (üst çubuk ile alt şerit arası) 3 madalyon+plaka için bitti; sütun ölçeği (0.82) küçültmek yazıyı da küçültür (ANAYASA 4). Öneri: Sonsuz madalyonunu alt şeride (Ayarlar yanına) ya da Günün Savaşı plakasına birleştir; ya da Haberci plakasını tek satırlık kısa metne indir ("Çift: 3 kaldı" / "Double: 3 left", anlam kaybı yok). Karar bekliyor.
- F45 takvim: bugünün kartı ayrı görselle (takvim_gun_karti_bugun, parlama ışığı + nabız) zaten işaretli; "Al" tek ana eylem olarak pencerede ortada. Ek işaret koyulmadı (gerekçe: görsel kimlik zaten var; ikinci işaret karmaşa yaratır). Bugün etiketi istenirse metin onayı gerekir.
- F27/F30 harita: pusula madalyonu soluk ve sis maskesi kenarı görsel (11c'de). Rehber diyaloğunun bölüm 1 düğümünü örtmesi için rehber konumu: tek ekran gate harita_ilk yok; sürücü eklenmeden yapılmadı (KALAN).
