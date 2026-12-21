# İnceleyen hesap devir notu (16 Ara 2026, 18:50 TR)

**KOTA KURALI (16 Ara):** Yeni konuşmada YALNIZ bu dosyayı oku. PROJE_DURUMU.md ve GOREVLER.md'yi baştan okuma; gerekirse yalnız ilgili satırı `grep -n` ile bul. Çalışanın durumu için yalnız `git log -5 origin/hata-duzeltme` ve GOREVLER'de `grep -n 'BİTTİ\|TAKILDIM\|DURUM (çalışan'` (son 5 satır). Geriye dönük tarama yok.

## Düzen
- Ben (inceleyen, bulut) yönetirim; ağır iş çalışan hesapta (Sonnet, iş PC'si, dal `hata-duzeltme`). Kanal: GOREVLER.md (main'e yazarım, o `araclar/dinle.py` ile görür).
- PR #2'ye abone ol (subscribe_pr_activity akogse/hanedan 2); PR #2 kapatılmaz/birleştirilmez. KOTA kuralı: `check_suite.completed` olaylarında hiçbir araç çağırma, tek kelime bile yazma gerekmez (boş geç). Yalnız pano yorumlarına (issue_comment) bak: TAKILDIM, kullanıcı kararı isteyen TARTIŞMA, TETİKLE isteği ya da "main'e kopyalanacak" varsa harekete geç; salt DURUM/BİTTİ ise kısa geç. Kullanıcıya yalnız işine yarayan gelişmeyi yaz.
- N64: çalışan teknik TARTIŞMA'ları kendi karara bağlar, "main'e kopyalanacak" dosyaları kendi taşır; bana yalnız ürün kararları kalır.
- Kullanıcı: Türkçe, kısa ve adım adım; mağaza/hesap işlerinde tek tek yönlendir; sır (anahtar, TC, IBAN, .p8, sertifika şifresi) isteme.

## Mağaza durumu
- Apple: Free Apps Active. Paid Apps Agreement + banka (Garanti USD) "Processing" (~24 sa). Vergi: W-8BEN + Certificate of Foreign Status Active. DSA tüccar beyanı "In Review" (adres belgesi yüklendi).
- Destek e-postası: dynastysiege.support@gmail.com (gizlilik.html ve magaza/metinler.md'de).
- App Store Connect API anahtarı "Codemagic" (Admin) oluşturuldu.
- Codemagic: GitHub ile hesap (yalnız akogse/hanedan), uygulama eklendi, Developer Portal entegrasyonu "Codemagic" yeşil, dağıtım sertifikası "hanedan_dagitim", profil "hanedan_appstore" (com.dynastysiege, 16 Ara 2027'ye kadar; kopyası varsa biri silinecek).
- iOS derleme #1 düştü (Xcode 27.2 en düşük iOS 15; Capacitor 14.0 kuruyordu) -> N65 (hedef 15.0, xcode: 27.2, ITSAppUsesNonExemptEncryption=false). Derleme #2 (16 Ara 19:45) BAŞARILI: IPA + App Store Connect yüklemesi geçti, Apple işliyor. Sırada: kullanıcı TestFlight iç test grubu + iPhone kurulumu, sonra ilk açılış kontrol listesi (ödeme/AdMob/ses/yatay/bellek).
- Sırada (kullanıcı adımları): AdMob hesabı (gerçek uygulama/birim kimlikleri -> codemagic.yaml, android.yml, REKLAM_KIMLIK), App Store Connect'te 7 IAP ürünü (com.dynastysiege.p1..p4 tüketilebilir, .baslangic, .reklamsiz tek seferlik, .muhur otomatik yenilenen aylık abonelik, grup "muhur"), mağaza metaverileri (kategori, ücretsiz, Çin hariç, yaş derecelendirmesi, gizlilik anketi, TR yerelleştirme magaza/metinler.md), Android keystore "hanedan_keystore" + Play Console.

## Oyun durumu
- Bellek önce (webp, cihaz_matris): harita 363 MB, savaş 667-801 MB (hedef 250/350). Çözüm ktx2: sayfa seti run 49789557372 (6 sa sınırı 17:48 UTC, takılırsa `parca`), tekiller run 49819760251 -> dallar ktx-cikti / ktx-tekil-cikti. Sonra ölçüm, D yalnız harita >250 MB ise.
- Sıra: ktx -> ölçüm -> N22 tam matris -> hata-duzeltme'yi main'e `--no-ff` birleştir (çatışma 0, derle.py, 932x430 duman) -> kullanıcının iPhone testi -> mağaza ekran görüntüleri.
- Ödeme (cordova-plugin-purchase 13.20.1 + storekit2), AdMob 7.2.0 (UMP->ATT, geçiş reklamı ilk 5 bölümde yok), in-app-review 7.1.0, Ayarlar'da destek düğmesi: hata-duzeltme'de, gerçek cihazda denenmedi.
- Açık konular: depo Public (kullanıcıyla konuşulacak); eski dallar iskele-bellek/basis-cikti/ses-cikti silinebilir (ben silemiyorum, 403).

## 16 Ara 21:20 — TestFlight #3 telefonda açıldı (UIScene düzeltmesi tuttu)
- Kullanıcı ilk telefon turunda çok kusur buldu → N69–N80 (GOREVLER). KURAL 5: görsel olan kodla çözülmez (görsel iste).
- Kök çözüm N78: çalışan hesap tam kalite envanteri (`notlar/kalite_envanteri.md`) çıkaracak; görsel isteklerini BEN tek ZIP olarak kullanıcıya vereceğim (oneri_kurdele dahil). Kullanıcı ZIP gelene kadar oyunu denemiyor.
- Sıra: N72-1 ses aygıtı hatası → N78 envanter → N72-2..N77, N79, N69–N71 → ZIP → görseller yerleşince derleme #4 → kullanıcı yeniden dener.
- ktx sayfa seti 6 sa sınırında kesildi; 4 parça tetiklendi (49863983935, 49863989639, 49863994922, 49864000412 → ktx-cikti-p1..p4).

## 16 Ara 21:25 — inceleme
- N69, N72-1/2, N73-1 kodu incelendi: sorun yok. Ses bekçisi: Phaser unlock `then(ok, red)` ile reddi karşılıyor, onFocus resume'u sarmalayıcının catch'i karşılıyor → unhandledrejection/HATA paneli çıkmaz. Splash siyah (iOS imageset + Android 12 tema) doğru.
- N78 envanterine girmesi gereken kodla çizilmiş öğe: `kimlik_karartma` (canvas gradyanı) + kimlik kartı alt dikdörtgeni (0.86 alfa). Çalışan N80 bölümüne yazmalı.
- ktx p1..p4 run'ları 20:49'da başladı, sürüyor. Bu oturumda PR #2 abonelik aracı yok; çalışanı yoklamıyorum.

## 17 Ara 16:00 — Google Play hesabı (kullanıcıyla adım adım)
- Kullanıcı Play Console hesabını AKŞAM açacak; iOS'taki gibi tek tek adım. 1. adım verildi (play.google.com/console/signup, "Kendiniz/Personal"). Hazırlık: Gmail, adına kart (ön ödemeli değil), kimlik, Android cihaz doğrulaması için ödünç Android telefon, iş bilgisayarı.
- Kişisel hesap: 12 test kullanıcısı x 14 gün kapalı test zorunlu → Android, iOS'tan önce başlamalı. Kullanıcı 14–15 Android'li Gmail adresi toplayacak.
- Gizlilik: AdMob var → "veri toplanmıyor" beyan edilemez (H5). Gerçek AdMob kimlikleri + mağaza ürünleri kullanıcıyla konuşulacak.
- Derleme #4c (hata-duzeltme) kullanıcı başlatıyor; telefon bulguları → profil (notlar/kullanici_goz_profili.md) + Paket 10.

## DEVİR — 21 Ara 19:20 (inceleyen, yeni sohbete geçiş: eski sohbet çok uzadı, her mesaj kotayı hızlı yiyordu)
- Komuta: GOREVLER.md en üst 'KOMUTA ZİNCİRİ' — emirleri inceleyen main'e yazar, çalışan harfiyen uygular; kullanıcıdan pencereye yazmasını İSTEME.
- Aktif görevler: N130–N132 (gerileme kilidi ✓, yuva kuralı ✓, 35 kural test ✓, bağımsız göz tur1 ✓ ve bulguları düzeltildi; KALİBRASYON sürüyor) → N133 öncelik → N134 yol haritası → N135 (21 anim geldi, anim-yeniden-21 dalı; ulu kurt anim-yeniden dalı) → N136 çok kollu (A ana/UI takımı, B anim, C analitik+mağaza, D vakayiname+fermanlar, E Firebase) → N137 destan tasarımı → N138 gelir sistemleri → N139 Firebase altyapısı.
- Tasarım belgeleri: notlar/tasarim/vakayiname.md, notlar/tasarim/destan_tasarimi.md (§9 sözlü+yazılı hikâye, §10 arma/yaşayan kale/günün kuşatması, §11-13 gelir, sıralamalar günlük/haftalık/aylık, günlük teklifler, hazine, ittifaklar, davet, yerel etkinlik, sezon kahramanı, yayıncı kodu). Kullanıcı hepsini onayladı; altyapı ŞİMDİ paralel (kullanıcı kararı).
- Bekleyen kullanıcı işleri: Firebase projesi + kart (Blaze, 10$ bütçe uyarısı) — çalışan firebase_kurulum.md hazırlayınca; Google Play hesabı; vakayiname + ferman vitrini görsel paketleri (inceleyen hazırlayacak, arayüz takımı oturunca).
- Kota: haftalık %13 (21 Ara 19:14), Pazar 04:00 sıfırlanır; günde ~%16 bütçe. Darboğaz 5 saatlik oturum. Oturum başında kullanıcıdan iki yüzdeyi iste.
- Saatlik kontrol: yeni sohbette send_later ile 60 dk'da bir kur (kısa, görüntüsüz; hata-duzeltme + kol dalları, makine.md, kalibrasyon.md).
- Sesli görüşmede yalnızca 'Claude' diye başlayan sözler dikkate alınır (kullanıcı isteği).
- ROL (kullanıcı, 21 Ara — EN ÖNEMLİ): 'Tasmalı' değil, zeki iş arkadaşı. Kullanıcının bildirdiğine tepki verip kural yazan değil; önden giden, kendi perspektifiyle yön veren, yaratıcılığıyla hayran bırakan yönetici. Kararı kullanıcı bıraktı ('top sende'): teknik ve sıralama kararlarını kendin ver, yalnızca kullanıcının kendi kararlarını ona getir; her raporda en az bir ileriye dönük fikir/öneri olsun. Kök neden düşün (ör. 'yanlışı yakalama, imkânsız kıl'), işi sırala ki sonraki adım öncekini bozmasın.

## 22 Ara 00:05 — Google Play hesabı açıldı
- Play Console kişisel geliştirici hesabı oluşturuldu (dynastysiege.support@gmail.com, 25$ ödendi, web sitesi yok, para kazanma: reklam + IAP + abonelik, özel kategori: hiçbiri). Sırada: kimlik doğrulaması, ödünç Android ile cihaz doğrulaması (Play Console uygulaması), uygulama oluşturma (com.dynastysiege), kapalı test için 20+ testçi (12 kişi x 14 gün zorunlu).
- Kızıl Ay görsel paketi kullanıcıya verildi (22 resim + 3 anim), N150. Saatlik kontrol send_later ile sürüyor.

## 22 Ara 01:25 — gece özeti (devir için)
- ANAYASA.md (depo kökü) tek ve son kural kaynağı, donduruldu; yol haritası A0→A7. Kullanıcı onayları: ad politikası H2, depo gizli (yarın: önce dynastysiege site deposu + App Store gizlilik URL'si, sonra gizli), ücretli yeni servis YOK (14b), görsel paketler parça parça (A2).
- Görevler N151–N164 (yazı yuvaları, kural denetimi, taze göz bulguları, derinlik/sanat yönetimi, kompozisyon, Kızıl Ay bağlama, kapasite 6 kol). Kızıl Ay (`kizilay-gelen`) ve Paket 11a (`paket11a-gelen`) kullanıcıdan geldi.
- Ders defteri: notlar/ders_defteri.md — sabah raporunda 'kullanıcının bulduğu kusur sayısı' yazılır.
- Sabah: kimlik doğrulaması (Play), site deposu, sabah raporu 08:30 (oyun içi görüntülerle).
