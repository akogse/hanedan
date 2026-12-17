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
Açık zemin üstünde açık yazı (altın ışık üstünde altın yazı) ret.

## P5 — Yazı tutarlılığı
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
2. P1–P11'i sırayla uygula.
3. Bulgu: ekran | P no | ne | öneri | tür (kod/görsel/animasyon/ses).
4. Kod olanı düzelt; görsel/animasyon olanı `notlar/oneriler.md`'ye "Paket 10" etiketiyle yaz (inceleyen ZIP'e koyar).
5. Hissi gerçek telefonda anlaşılacak şeyleri (titreşim gücü, dokunuş gecikmesi) "cihazda bakılmalı" diye işaretle.
