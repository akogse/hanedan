# Açık maddeler (N100 eki, 17 Aralık)

Kapsam: GOREVLER.md, notlar/gorevler_arsiv.md ve GOREVLER.md git geçmişi (geçmişten silinmiş N/G maddesi bulunmadı).
Yöntem: rapor satırları, git log, kaynak/oyun.js ve repodaki mevcut ekran görüntüleri. Tarayıcı ya da derleme çalıştırılmadı; telefonda denenmedi.
"Şikâyet = evet": kullanıcının sözü, telefon bulgusu ya da açık isteğinden doğan madde.

## Kullanıcı şikâyetleri (önce)

| # | id | İstenen (kısa) | Durum | Kanıt | Şikâyet |
|---|---|---|---|---|---|
| 1 | N99-5 | Savaşta havada duran taç + can çubuğu sahibine otursun | yapılmadı | notlar/inceleme/N99/OZET.md "henüz bulunamadı"; gecit/tr_932x430/savas.jpg'de taç ve çubuk kahramanın çok üstünde; oyun.js ~21320 `marker` y = -238 (olası kaynak) | evet |
| 2 | N74-1 | Kule atışta zıplamasın (10 karelik şerit, tüm kuleler) | doğrulanamadı | ARA RAPOR: "Zıplama ÜRETİLEMEDİ, yeni derlemede yeniden bakılmalı"; sonrasında commit yok; BİTTİ N74 yok; şerit/ızgara yok | evet |
| 3 | N75 | Zafer sandığı üstündeki yazı düzelsin | doğrulanamadı | BİTTİ N75: "hangi yazı kesin değil"; yalnız balon ve başarım şeridi değişti (8c84f20) | evet |
| 4 | N99-3/4 | Sıfır kayıtla doğrusal tam oyun, TR+EN, WebKit + Chromium (eksik doku) | kısmen | OZET.md: WebKit TR yalnız 1-17; Chromium düzeltilen botla yeniden koşulmadı; EN koşulmadı; BİTTİ N99 yok | evet |
| 5 | N98 | Tam kalite geçidi (envanter, otomatik denetim, göz taraması, döngü) | kısmen | envanter.md: 118 satırda "denetlenmedi"; gecit yalnız 932x430 (istenen 2796x1290, 2532x1170, 844x390 yok); kalite_gecidi derlemeye bağlı değil; geçit temiz denmedi | evet |
| 6 | N101 / H0 | Tek birleşik tarama: oyuncu gibi, 60 fps kare kaydı, P+O+T, kapsam tablosu | yapılmadı | notlar/inceleme/kapsam.md yok; kare_izci yalnız N100 için; kalite_gecidi.py'de titreme denetimi yok | evet |
| 7 | N70-B4 | Brifing önizlemesi altındaki boş halkalar kalksın ya da yıldız olarak tanınsın | kısmen | gecit/tr_932x430/brifing_1.jpg: 3 yıldızın yanında 2 boş halka duruyor; hiçbir raporda geçmiyor | evet |
| 8 | N71 (simge adı) | "Gözcü Kulesi yazısı simgenin dibinde" (ad-simge arası en az 16 birim) | kısmen | brifing_1.jpg: adlar madalyona hâlâ bitişik; BİTTİ N71 bu maddeyi anmıyor | evet |
| 9 | N71 (yerleşim) | Sadeleştirme: iki taslak; zorluk seçimi önizlemenin altında | kısmen | BİTTİ N71 "Yapılmayanlar": taslak sunulmadı, zorluk madalyonları önizleme üstünde (görüntüde de öyle) | evet |
| 10 | N97 | Bütün F() düğmeleri görsel; emoji/simge kalmasın; 2796x1290 yakın kesitlerle onay | kısmen | F_listesi.md'de çekilmeyen ekran listesi; ✕ yedeği ve ☾ yazı karakteri kodda (oyun.js 11655, 16308); inceleyen onayı yok | evet |
| 11 | N100 | Pencere titremesi: EN ve telefon doğrulaması; geçide "açılış titremesi" denetimi | kısmen | BİTTİ N100: "EN ve telefon denenmedi"; kalite_gecidi.py'de denetim yok | evet |
| 12 | N22 | Açılış/yükleme kesin sağlam: tam test matrisi (WebKit+Chromium, 3G, çevrimdışı, arka plan, J/A/iPhone profilleri) | kısmen | Yalnız "N22 ARA RAPOR: BİTMEDİ"; sonraki ölçümler parça parça; BİTTİ N22 yok | evet |
| 13 | N79 | Tek rehber kuyruğu; tüm z adımları ve kilit açılışları (4, 9, 14, 16. bölüm sonrası) uçtan uca, yeniden başlatınca kaldığı yerden | kısmen | BİTTİ N77/N79: "Diğer z adımları uçtan uca yeniden oynanmadı"; G17 5. bölüme kadar oynamadı | evet |
| 14 | N76 | Zaferden haritaya geçişte boş/kahverengi kare olmasın, kesintisiz | doğrulanamadı | ARA RAPOR: siyah bekleme kalıyor; N86 tarayıcıda 0,25-0,45 sn; iPhone'da bakılmadı; perde görseli istenmedi | evet |
| 15 | N84 | Arka plandan dönünce "Savaşa Başla"/"Devam Et" çalışsın | doğrulanamadı | 94ccdf7; yalnız dokunmatik taklidi; gerçek iPhone sonucu yazılmamış | evet |
| 16 | N72-1 | iOS ses aygıtı hatası; HATA panelinin mağaza sürümündeki davranışı | doğrulanamadı | 803168d; resume reddi yalnız taklitle; panel kararı hiç konuşulmadı | evet |
| 17 | N73-2 | İki parmakla uzaklaşma; uzakken dokunma alanları en az 44 pt | kısmen | BİTTİ N73-2: CDP taklidi, tek FPS ölçümü (en uzun kare 67→117 ms); 44 pt kontrolü raporda yok; iPhone yok | evet |
| 18 | N72-3 | Kule bilgisi dokunulan seçeneğin yanında (yükseltme halkası dahil) | kısmen | BİTTİ N72-3: dal/füzyon seçimi eski alt şeritte; yer yoksa alt şerit | evet |
| 19 | N70-A5/A6 | Rehber kutusunun kırık köşe süsü; kutu harita etiketini kapatmasın | doğrulanamadı | 674d63b yalnız yazı boyu/kutu boyu; köşe süsü raporda yok; etiket çakışması için özel denetim görülmedi (oyun.js rehber()) | evet |
| 20 | N70-B1 | Brifing açılış titremesi (N100 ile çözüldü): EN, 844x390, telefon | doğrulanamadı | N100 kanıtı yalnız TR tarayıcı | evet |
| 21 | N69-1 | Kimlik ekranında en az 5 somut kusur listele ve düzelt ("içime sinmeyen şeyler var") | kısmen | BİTTİ N69: metin hizası ve okunurluk düzeltildi; kusur listesi yazılmamış | evet |
| 22 | N69-3/4 | Uygulamada video sesli, sessiz düğmesi kararı; açılışta yalnız siyah | doğrulanamadı | ea17581; "cihazda denenmedi"; Capacitor kaynağı doğrulaması raporda yok | evet |
| 23 | N83-a | "OGUZHAN"da Ğ kayboluyor mu; tüm TR büyük harfler | doğrulanamadı | kalite_envanteri E: "büyük olasılıkla Ğ'siz girildi", iPhone'da denenmedi | evet |
| 24 | N77-3 | Vakayiname sayfa çevirme animasyonu; düşük cihazda 60 fps ölç | doğrulanamadı | 03ef772 bağladı; BİTTİ N89: "iPhone denenmedi, FPS ölçülmedi" | evet |
| 25 | N80 / kural 5 | Kodla çizilen görsel öğe kalmasın | kısmen | oneriler.md "Paket 10": ad yazı alanı ve kalem, Geliştir ağacı daire/çizgileri, ✕/oklar; rehber kutusu gölgesi ve adım noktaları kodla (oyun.js rehber()) | evet |
| 26 | G25 | Kale-yol bağlantısı tüm haritalarda kesintisiz | kısmen | "BİTTİ G25: KISMEN"; Kızıl Ay, Sonsuz, dönüş haritaları elle bakılmadı | evet |
| 27 | G25a / G26 | Kuleler üst üste binmesin; ölçekler oturaklı | kısmen | Zemin çakışması giderildi; G26: yüksek gövdeler hâlâ örtüşüyor (93 çift), "sıfıra inmiyor" | evet |
| 28 | G22b (kasma kuralı) | Gerçek telefonda kasma olmadığını ölç | doğrulanamadı | Yalnız masaüstü + CPU yavaşlatma; 4x'te p99 100 ms; iPhone ölçümü yok | evet |
| 29 | N85 / N20 | iPhone bellek çöküşü ve ktx sayfaları gerçek telefonda | doğrulanamadı | BİTTİ N85: "Gerçek telefonda denenmedi" (TestFlight açılışı sonradan doğrulandı, savaş belleği değil) | evet |
| 30 | N13 EK-2 / N15 | Her haritanın kendi dinamiği; kurulum zamanı; her seviyede mermi/vuruş efekti değişsin | kısmen | Yalnız analiz (DEGERLENDIRME.md I); kurulum süresi eklendi (G28b); 1-16 mekaniksiz ve mermi dokusu aynı: uygulama görevi açılmamış | evet |
| 31 | G24 | Kahraman kontrolü: gerçek parmakla doğrulama | doğrulanamadı | Yalnız dokunma taklidi; yakınlaştırılmış halde hedef sıkıştırma denenmedi | evet |
| 32 | N20-2 / N18 | İskele: yükseltme iskelesi görünür olsun; dal/füzyon kontrolü | kısmen | BİTTİ N20: yükseltme çiti çok küçük, yalnız seviye 1→2 denendi; sonrasında iş yok | evet |
| 33 | N91 A#14a | Cümle içi sayılar: tüm ekranlarda tara | doğrulanamadı | BİTTİ N91: "Her ekran tek tek gezilmedi" | evet (N83-b, telefon görüntüsü) |
| 34 | N73-1 | Öğretici kahraman izi telefonda seçilsin | doğrulanamadı | ogretici_iz bağlı; oneriler.md: tarlada zor seçiliyor | evet |

## Diğer açıklar (inceleyen bulgusu ya da iç iş)

| # | id | İstenen (kısa) | Durum | Kanıt | Şikâyet |
|---|---|---|---|---|---|
| 35 | N96 | Son sahne, ilk akışın EN ve 844x390 hâli, diyalog EN, öğretici halkasında yüzen kule adı | yapılmadı | BİTTİ N95 "TARANMAYAN"; sonrasında rapor yok | hayır |
| 36 | N96 / P10 | 3 kahramanın zafer animasyonları; Aldric lekesi; BAŞLA sonrası beyaz kare | yapılmadı | oneriler.md Paket 10 (diğer 3 bakılmadı); gecit zafer.jpg'de leke duruyor | hayır |
| 37 | A#2 | "Habercinin ilk hediyesi" sıkışık olmasın | kısmen | gecit zafer.jpg: simge yazıya bitişik/biniyor, düğme sırasına sıkışık | hayır |
| 38 | N78 / N82 | Envanter A/E kalanları; C#34 (boss, mektup, düğüm halkaları) görsel listesine | kısmen | kalite_envanteri.md: C#34 B'ye eklenmemiş; EN başarım açıklaması kesilmesi için kapanış yok | hayır |
| 39 | N93-2 / N94-3 | Takviye fiyatı ve komutan adları okuma boyunda | kısmen | BİTTİ N93/N94: "rakam hâlâ küçük", "okuma boyuna yakın" | hayır |
| 40 | N89 / N90 | Emanet töreni yolu, titreşim, efekt FPS | doğrulanamadı | BİTTİ N90: denenmedi | hayır |
| 41 | G16 | Sekiz harita mekaniği ve yol/kale gözle | kısmen | BİTTİ G16: "gözle İNCELENMEDİ" | hayır |
| 42 | G17 | Yeni oyuncu 5. bölüme kadar, geri tuşu, EN tam | kısmen | BİTTİ G17 kendi notu | hayır |
| 43 | G9 / G15 | "Texture key already in use" kökü | doğrulanamadı | Üretilemedi; koruma eklendi (YUKLENIYOR) | hayır |
| 44 | N81 | GOREVLER.md 12 KB altı | yapılmadı | Dosya hâlâ 151 KB; N1-N99 notları içinde | hayır |
| 45 | N52 / E5 / H6 | Android derleme ve cihaz/benzetici açılış testi; geri tuşu | kısmen | "Havuz H6: ÇALIŞTIRILMADI"; geri tuşu oneriler.md'de karar bekliyor | hayır |
| 46 | N58 / N62 | Gerçek satın alma, AdMob kimlikleri, puanlama penceresi | doğrulanamadı | Sahte eklentiyle denendi; test kimlikleri, kullanıcıdan gerçekleri bekleniyor | hayır |
| 47 | N48 | Yeni sesleri dinleyerek kontrol (döngü, seviye) | doğrulanamadı | BİTTİ N48/N50: "Kulakla dinlenmedi" | hayır |
| 48 | N43 / N49 | 3G ilk anlamlı görüntü 20 sn altı (web) | kısmen | 39,7 sn (yerel, sıkıştırmasız); Pages'te ölçüm yok | hayır |
