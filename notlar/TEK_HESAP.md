
## Denge ilkesi (kullanici karari, 25 Ara 23:53)
- Zor kalan bolum KOLAYLASTIRILMAZ; kalici guclendirmelerin etkisi buyutulur (tac agaci, kahraman yildizi, emanet, run, ganimet). Hizli gecmek isteyen odeyerek hizlanir.
- Sinir: hic odemeyen, kazandiklarinin %65'ini kullanan ortalama oyuncu bandi tutar (17-32: 6-12/20). Odeme hiz satar, gecisi satmaz.
- can/aralik/altin ile gevsetme yalniz guclendirme artisi yetmezse, son care.
- Kullanici (23:54): zor bolumu gecmek icin eski bolumu tekrar oynayip (farm) kahramani/ekipmani guclendirmek istenen dongudur. Olcum uc oyuncuyla yapilir: guclenmeyen (17+ cogunlukla kaybeder), %65 pay (6-12/20), tam guclenen (rahat gecer). Tekrar oynama kazancinin bu guclenmeye makul surede yettigi de hesaplanir.
- SORUN: tekrar oynama hazinesi gi(e)=6+bolum (b27: 33), ilk kazanis 3 yildiz toplami ~264; yildiz bedelleri 800/2000/4500/9000 => 2. yildiz 24, 4. yildiz ~136 tekrar. Kazanc buyutulecek; hedef: takilan oyuncu 3-6 tekrarla hissedilir bir guclendirme alir. Odeme ayni yolu kisaltir, tek yol olmaz.

## Para olcegi (kullanici, 26 Ara 00:01-00:06)
- YAPILDI: sayiYaz K/M/B/T (>=10.000), eksikYaz yukari; hazine+demir tozu x100 (HZ, kayit hazineOlcek); tekrar kazanci gi=(24+3b)*HZ. Yildiz ELMASLA alinir (bot duzeltildi). Elmas ve savas altini olceklenmedi.
- SIRADAKI (guclendirme adimiyla birlikte): USSEL buyume. Kazanc ilk yildiz ~2K*1,2^(b-1) (b27 ~229K, b32 ~570K), tekrar = 3 yildiz toplaminin %40'i; ganimet bedeli 8K*(q+1)*1,85^(lv-1) (altin sv10 ~3,3M); egitim bedeli kahraman seviyesiyle; takviye, gunluk/haftalik/akin/takvim/meydan/mini oyun/sezon odulleri ilerlemeyle ayni oranda, yazilar dinamik. Sinama: her asamada bir yukseltme 3-6 tekrar. Yeni kaynak TURU eklenmez (cikistan once).

## Oncelik (kullanici, 26 Ara 00:12): ONCE CIKIS
- Cikis listesi: 1) temiz haritalar ana oyuna 2) guclendirme+zorluk tek tur 3) notlar/play_kapali_test_esigi.md acik maddeleri (demo reklam penceresi, TR dugme tasmalari) 4) ana oyunda tam gerileme 5) imzali AAB + kapali test (12 kisi/14 gun) 6) iOS TestFlight.
- CIKIS SONRASINA: ussel para buyumesi, yeni kaynak, kullanicinin yeni fikirleri. Yeni ozellik eklenmez.
- Reklam (kullanici 26 Ara 02:43): haberci carpani ilerledikce buyur: 1-8 x2, 9-16 x3, 17-24 x4, 25+ x5; yenilgi ekraninda da var. Bedeller (1,3 kat/seviye) kazanctan (1,15 kat/bolum) hizli artar => reklamsiz oyuncu giderek daha cok tekrar oynar. Sinir: reklamsiz oyuncu da gecebilir (zorluk olcumunde "tekrar->gecen").

## Reklam katları ve örs şansı (26 Dec, kullanıcı onayladı)
- Savaş sonu: her reklam bir kat ekler (×2, ×3 …), tavan bölüme göre `haberciKat`. İlk reklama özel ×3 kalktı. Günlük sınır yok. Habercisiz Krallık tavanı tek dokunuşla alır.
- Eşya geliştirme: `ORS_SANS`; eşya yanmaz, seviye düşmez; her tutmama +10, reklam +10 (en çok 3), elmas eksik puanı 2'şer elmasla %100'e tamamlar. Bedel `orsBeklenen`'e bölünür (yardımsız ortalama aynı). Test: `araclar/ors_testi.js`.
- Uzun yol: eşya ve kahraman bedeli 20'den, kule dalları 25'ten sonra 1,12 artar (`seviyeEgrisi`).
- 308a399d zorluk ölçümü bu değişiklikten ÖNCEKİ koddadır.

## 26 Dec sabah
- 34 harita 3 ekranda (844/1050/1194) kuleli kareden + kapı ağzı yakın kesitten tek tek görüldü (koşu 51864359766). Bulunan ve düzeltilen: 23 (sağ üst yuva kale duvarındaydı), Kızıl Ay (alt sıra düşman simgelerinin altında, iPad), 14/22/29 (kapı ağzı boyası). Düzeltilenler oyunda yeniden görüldü.
- "40 tekrar da geçirmiyor" sonucu (51864359766) GEÇERSİZ: bot yıldızı 13 dala dağıtıp hazineyi harcayamıyordu. Yeni koşu 51904551819.
- sayfaBirak artık çizilen dokuyu silmez (glTexture hatasının kök nedeni).

## Örs taşı ekonomisi (26 Dec, karar aşamasında)
- Benzetim: `araclar/ors_ekonomi.py`. Kullanıcı ölçütü: 32 bölüm sınırlı, amaç oyuncuyu oyunda TUTMAK; hızlandırma sınırlı kalmalı.
- Bulgu: taş fiyatı sabitse parasız oyuncu hepsini alıyor, 600 ve 3.200 elmas/ay alan aynı hızda. Öneri: yükseltme başına taş adedi seviyeye göre 1,2,4,7,10; taş tutana kadar kalır; Hazine Sandığı 100 elmas = 3 zafer, günde en çok 2.
- "40 tekrar geçirmiyor" (51864359766 ve 51904551819) GEÇERSİZ: 40'lık ölçüm temel ölçümün kaydını okuyordu; bot da güçlendirmediği kuleyi rastgele yere kuruyordu. Düzeltildi.

## Kullanıcı kararları (26 Dec 12:27, sesli)
- 32 bölüm ortalama oyuncuda yaklaşık 3 ay sürsün; araları günlük etkinlikle dolsun (süre yalnız kuleye yüklenmesin).
- Dört kahramanlı takım boss savaşı: günlük/haftalık rekor. Ödül sıraya değil kişisel rekora/hasar eşiğine bağlı; sıralama Game Center / Play Games. Güce göre mümkün en yüksek hasarın belirgin üstündeki skor gönderilmez, silinir (sınır payı geniş).
- İttifak sunucu ister: ilk büyük güncelleme (öneri, kullanıcı karşı çıkmadı).
- Elmas Pazarı fiyatları kullanıcıya gösterildi, ONAY BEKLİYOR.

## Reklam x ödeme dengesi (26 Dec 12:35)
- Araç: `araclar/ors_denge.py` (en verimli harcama, reklam tek tek sayılır). Eski öneri (taş 1,2,4,7,10; sandık 3 zafer) HATALI: 150 TL/ay yalnız %6 hız.
- 1.152 düzen tarandı. Aday: taş 1,1,2,3,4; Hazine Sandığı 6 zafer / 100 elmas, günde 2; savaş sonu katlama günde en çok 5 savaşta (Habercisiz dahil). 4 oyuncu temposu x 4 bölüm hızında hiçbir basamak %15'ten dar değil.
- Fiyatlar ülke alım gücüne göre; zengin ülke fiyatı abartılmaz (kullanıcı 12:31).
- ONAY BEKLİYOR.

## Elmas Pazarı kuruldu (26 Dec 13:31 onay)
- `ORS_TAS`, `ORS_TAS_ADET` (1,1,2,3,4), `PAZAR`; mağazada üçüncü sekme; örste "Taş Tak". "Kesin Tutsun" kalktı. Taş tutana kadar kalır, sökülünce/eritince döner. Katlama günde 5 savaş (`gunKatlaSinir`). Boss ilk zaferi ve günlük görev 1 Çırak Taşı; ilk örste 1 hediye.
- 4 görsel GEÇİCİ (tas_cirak, tas_usta, tas_kral, ors_sandigi): `araclar/gecici_gorsel_testi.py` kırmızıyken ana oyuna alma. Paket kullanıcıya verildi.
- Ülke fiyat grupları mağaza girişinde yazılacak: %100 / %85 / %58 / %40 (en küçük paket 4,99 / 4,29 / 2,90 / 1,99 $).
- 4 pazar görseli geldi ve bağlandı (26 Dec 15:12). Kullanıcı 15:11: siyah zeminde nesne öne çıkmıyor; BÜTÜN nesne kartlarında zemin olacak (paket_karti, paket_karti_populer, z_odul_karti, ganimet_cerceve_*). Kullanıcı GÜMÜŞ MAVİ seçti (15:12), paket Nesne_Zemini.zip verildi, dosya nesne_zemini. Zemin tek görsel olarak istenecek, kodla çizilmeyecek.

## Sunucu: Firebase (kullanıcı kararı 26 Dec 16:01, sesli)
- İttifak, sıralama ve oyuncular arası savaş (kendi kaleni diz, başkasının kahramanları saldırsın; eş zamanlı değil; eşleştirme güce göre) Firebase üstüne; ilk büyük güncelleme.
- ONAYLANDI (26 Dec 16:04): çıkıştan önce Apple/Google girişi + kayıt yedeği (Firebase). İşler: Apple ile giriş, Google ile giriş, kayıt eşitleme (çakışmada ileri olan), hesap silme düğmesi, gizlilik metni, mağaza veri formları. Sıra: haritalar -> paketler -> giriş, çünkü elmas ve ayrıcalık telefonda duruyor; telefon değişince kaybolur.
- Büyük paketler (6 paket, Hanedan Hamisi / Kral Naibi ayrıcalıkları, yıldızın bölümle açılması): ONAYLANDI (16:01). Paketler 600/1400/3200/5800/16000/35000 elmas, 149,99/299,99/599,99/999,99/2.499,99/4.999,99 TL, 4,99/9,99/19,99/34,99/79,99/149,99 $. Hami: Habercisiz, günde 1 Usta Taşı, Kral Hazinesi 3, unvan+çerçeve. Naip: ayrıca günde 1 Kral Taşı (Usta yerine), katlama 7, günde 1 bedava ikinci şans, Altın Kale. Ayrıcalık kalıcı, katlanmaz. Yıldız: 3★ 8, 4★ 16, 5★ 24. bölümden sonra. SIRA: haritalar ana oyuna girdikten SONRA kurulur. Görsel paketi: Buyuk_Paketler.zip (5 görsel; Altın Kale önce yalnız gündüz örneği, kalenin 12 hali var).
- Kıyafet (26 Dec 16:03, kullanıcı): büyük paketlerde görünüm farkı, savaşçı giydirme. Güç de verir (kullanıcı 26 Dec 16:05: "Güç de versin"); oran denge hesabıyla belirlenecek. Renk değiştirme denendi, YETERSİZ (Thorgar'da görünmüyor, saç altına dönüyor). Gerçek kıyafet: önce Aldric "Naip Zırhı" tasarımı (Aldric_Kiyafet.zip), oyunda gösterilip beğenilirse animasyonları.
- Kıyafetli kahramanda ölüm çizimi YOK (26 Dec 16:05, kullanıcı): düşünce ortak ölüm işareti (isaret_dustu.png) çıkar, süre dolunca kahraman döner. Savaş sonu Zafer/Yenilgi yazısı zaten var, kalır. Kıyafet başına: bekle, yürü, arkadan yürü, saldırı, yetenek (Aldric 94 kare, diğerleri 64'er, toplam 286); sonuç ekranında kıyafetli durağan resim.
- Kıyafet gücü (26 Dec 16:05, kullanıcı: "Küçük değil... kritik damage verecek, pelerin takacak, can verecek"): Naip Takımı 4 parça, tek görünüm: Kılıç kritik +%15, Pelerin can +%30, Zırh hasar +%15 (ayrı çarpan), Taçlı Miğfer yetenek beklemesi −%10. Eşyada ~13-15 seviyelik hasar farkı. esitSart() olan yerde kapalı. heroCarpan'a eklenecek.
- Kıyafet yöntemi (26 Dec 16:06, kullanıcı fikri): kıyafet TEK parça sayfasından kesilip eklemli kukla gibi hareket ettirilecek (aldric_naip_parcalar.png), kare kare çizim yerine. Önce Aldric önden denenecek, savaşta mevcut animasyonun yanında gösterilecek; iyi değilse kare çizime dönülür. Arkadan yürüyüş için ayrı arka parça sayfası gerekir, deneme tutunca istenecek.
- 26 Dec 16:09 kullanıcı (sesli): "Artık hedefimiz 3 aylık değil ki" ve "Kule savunma artık takımları güçlendirmek için önemli olan bir hale gelmiş oluyor". Oyunun ekseni: kaleni savun, takımını güçlendir. 32 bölümün 3 ay sürmesi artık şart değil; bölümler takıma güç kaynağı.
- Nesne zemini bağlandı: paket_karti, paket_karti_populer, z_odul_karti, ganimet_cerceve_0..2 çerçevelerinin boşluğuna işlendi (asılları git geçmişinde).
- Naip Zırhı kuklası: araclar/kukla (k.py iskelet, anim.py yürü/bekle/saldırı, yaz.py sayfa, oyun.py savaşta çekim). Oyuna BAĞLI DEĞİL, kullanıcı kararı bekleniyor. Eksik: yetenek hareketi, arkadan yürüyüş (arka parça görseli), güç oranları, satın alma bağı.
- 26 Dec 17:13 kullanıcı: "Yan yan gidiyor bu" (Naip kuklası). Karede doğrulandı: gövde/ayak izleyiciye dönük, yana kayıyor; hep aynı bacak önde. Çözüm: yandan ve arkadan parça sayfaları (Aldric_Yuruyus.zip); önden kukla yalnız aşağı yürürken. Ayak ayrı parça. Bugünkü Aldric de yatay yolda aynı kusuru daha hafif taşıyor: yandan yürüyüş tutunca dört kahramana da bakılacak.
- Naip kuklası 3 yön (26 Dec 18:05): y.py yandan (yürü/bekle/vur/yetenek) + arkadan yürü, anim.py önden yürü/bekle, yaz2.py sayfalar (7 sayfa, gecici_naip/), oyun2.py savaşta çekim. Yön: |dy|>1.3|dx| yukarı=arka, aşağı=ön, değilse yan. Kare ilerlemesi YOLA bağlı (yan 86, arka/ön 62 dünya birimi = 1 döngü), ayak kaymaz. Kullanıcı görüp beğenirse oyuna bağlanacak (sıra: haritalar önce).
- Koşu 51934860896: 6 harita 3 ekranda temiz; 7/10/27 can yazıldı, 28 bantta, 16 ve 30 15 tekrarla geçiliyor. Kırmızı: t_anlasilirlik_harita (sol kenarda kesik düğme), t_tween_sizinti (takvim, brifing), t_g1 (yavaş çizim), harita_denetim (mandal); gerileme-6 yarıda kesildi. Harita kapısı onayı 'test temizse' şartlı: bunlar kapanmadan ana oyuna alınmaz.
- 26 Dec 18:08 kullanıcı: Naip Zırhı yürüyüşü ONAYLANDI ("Evet oldu"): haritalardan sonra oyuna bağla, yöntemi Sarya/Velmora/Thorgar'a uygula.
- 26 Dec 18:08 kullanıcı 22 (stage12_tam) ve 23 (stage11_donus) kapı ağzını işaretledi, "kale yola çapraz döndürülsün"; üçüncüyü söylemedi, benim bulduğum 28 (stage14_donus). Sebep: yol yatay/yukarıdan geliyor, köprü ekseni ~37° aşağı. Yolun son 260 biriminin açısı 12°'den küçük olanlar: 4t 16d 2t 11d 5d 8d 99 12t 5t 11t 8t 15d 4d + 14d. Çözüm: kapısı sola bakan kale (Kale_Yan.zip, önce tek örnek kale_yan.png), 22/23/28'de gösterilecek; beğenilirse hava+hasar halleri. HARİTALAR ANA OYUNA BUNDAN ÖNCE ALINMAZ. Kızıl Ay: kahraman surun üstünde duruyor, yeri düzeltilecek.
- Altın Kale örneği (Buyuk_Paketler) kale yönü kesinleşene kadar beklesin.
- 26 Dec 18:45 harita ekranı: sıradaki bölüme odaklanırken 1. bölümün yıldız şeridi kesiliyordu, Sonsuz levhası Ayarlar düğmesine biniyordu, iPad'de krallık adı ve alt düğme yazıları taşıyordu: düzeltildi, 667/932/1194'te görüldü. Testler: kayma bitmeden ölçmez; sütun-düğme çakışması eklendi; tween ve açılış testleri yavaş makinede oyun saatiyle.
- 26 Dec 18:48 kullanıcı: bölüm numaraları "3 aydır saçma sapan duruyor". Sebep: rakam elle konmuş -18'de, disk merkezi -8,2'de + yazı kutusunun eşitsiz boşluğu. Düzeltildi: disk merkezi görselden ölçülü, rakam çizilen pikselinden ortalanır, diski doldurur (4 madalyon türü).
- 26 Dec 20:10 kale_yan.png geldi (1536², köprü sola, ağız içerik px (66,1126) = köprü döşemesinin ortası). Denendi: 22 ağız (1235,697) ölçek .69; 23 (1200,742) .70; 28 (1440,737) .72 (dene.py). 22'de alev yuvası (1150,800)->(1218,886), 23'te fırtına yuvası (1082,979)->(1190,1035) kapıyı kapatmasın diye; kahraman 22 (1150,612), 23 (1172,655), 28 (1372,850). 23 zemini ea4fba81 sürümünden, sur dibi lekesi örtülecek. Kalan iş: düşman yolu köprü döşemesinden kapıya, ön korkuluk/sur maskesi, 14 harita, yeniden zorluk ölçümü.
- Haller: 14 haritada yalnız gündüz/gece/fırtına (kış yok): Kale_Yan_Haller.zip 4 görsel (gece, firtina, hafif, hasar); gece/fırtına hasarlısı hasar farkından kodla.
- 5 görsel geldi ve assets'te: isaret_dustu, elmas_paket_5/6, isim_cerceve_hami/naip (naip'te taç yanı kesiği ve mavi uçlar temizlendi). Bağlanacak: büyük paketler işi.
- 26 Dec 20:25 kullanıcı (23): "kale harita ile uyumlu değil, avlu ile haritanın birleştiği yerler yumuşak geçiş olmalı". Yöntem: araclar/kale_yan/oturt.py: kale haritanın havasına çekilir (firtina/gece/mor/gun), temas+düşen gölge, haritanın KENDİ toprağı sur dibine tırtıklı tırmanır, yolun çamuru köprü döşemesine dağılır. 14 haritanın hepsinde uygulanacak; eski kalenin altındaki zemin katmanı (500-1400 birim genişlikte ayrı görsel, 28'de görüldü) yeni kalede gizlenmeli. Oyun içi bağlamada: gölge+geçiş harita başına ayrı katman, kale havaya/hasara göre değişen görsel.
- 26 Dec 20:46 kullanıcı 23 geçişini ONAYLADI ("Olmuş daha iyi"): yandan kapılı kale + yumuşak geçiş 14 haritaya bağlanacak.
- 26 Dec 21:25 Yandan kale OYUNA BAĞLANDI (tek-hesap dalı): TABLO.yan {x,y,g,ton,gecis}, KALE_YAN (oyun.js), görseller uret.py (hal: 9 görsel; harita: gölgeli zemin + gecis katmanı). Bağlı: 22, 23, 28 (telefon boyunda savaşta görüldü: köprüden yürüyüş, korkuluk, ağır hasar, alevler). KALAN 11: stage2_tam 4_tam 4_donus 5_tam 5_donus 8_tam 8_donus 11_tam 15_donus 16_donus 99_tam. Zeminleri: ks.py ile çek, zeminler.py ile yol/yuva çiz. Yol ucu boyası kıvrımı (köprüye eski eğim) temizlenip yol yatay bitirilecek. Sonra 14 haritada 1194 (iPad), zorluk ölçümü. ?eskikale ile eski kale.
- 26 Dec 21:57 Yandan kale 14 haritanın HEPSİNE bağlandı (yer.json: ağız, g, yol kuyruğu, kahraman, taşınan yuvalar 8t, 99, 12t, 11d). Telefon boyunda (844) hepsi görüldü. Kızıl Ay kahramanı surdan indirildi. Sırada: iPad 1194 kareleri, zorluk ölçümü (yuvası/yolu değişenler), 15_donus kahraman yeri (motor başka yere koyuyor).
- gerileme-6'nın saatlerce sürmesi: eskimiş harita kapısı kayıtlarını 34 haritada yeniden ölçüyor.
- 26 Dec 22:25 iPad 1194: 14 harita + Kızıl Ay görüldü, temiz. Kahraman yeri düzeltmesi (kaleYan). Bulut koşusu 51994694948: kare 15 harita + zorluk 13 bölüm.
- 26 Dec 22:25 Kullanıcı: "yolları niye genişletmedik niye bu kadar dar". Ölçüm (yolen.py, boyalı en, dünya birimi): 99t 16, 8t 24, 12t 26, 14d/8d 32, 16d 33, 9d 35, 15d/5d 36, 6t 40, 11d 42; diğerleri 47-64. Deneme: gen2.py (kendi dokusunu iki yönde eşit büyütür) 22'de 74 birim, oyunda görüldü, kullanıcıya eski/yeni yan yana gönderildi. ONAY BEKLİYOR; haritaya yazılmadı. Yol çizgisi değişmediği için zorluk etkilenmez. genislet.py sadece veri() için (eski yöntem kötü).
- 27 Dec 00:50 Koşu 51994694948: 12 bölüm hedefte (9: can 1.3 yazıldı, 16: can 0.81 yazıldı; 14, 21: 5 tekrarla 14-16/20; 16: 15 tekrarla 14/20). 32 sürüyordu, OKUNACAK. gerileme-6 dışı kırmızılar: t_g1 (bulutta 8.8 sn > 8), t_tween_sizinti (takvim 1 yetim).
- Geniş yol (74) 33 haritada /tmp/h/gy altına HAZIRLANDI (hepsi.py + gen2.py), oyuna konmadı, onay bekliyor. stage1_tam iki parçalı (_e_a/_e_b), ayrıca işlenecek. Bakılacak yerler: kaleye bitişen yol uçları (1d, 2d, 3d, 13t, 13d, 15t taranmış uç), 6t/6d/9d köprü-iskele, 99 köşesi. Zaten 60+ olanlar ellenmeyebilir.
- 27 Dec 05:00 BÜYÜK PAKETLER KURULDU (kod: MAGAZA p1..p6, hamiDuzey, HAMI, hamiKontrol, katlaSinir, pazarHazineSinir, bedavaOnarim, yildizKilidi; mağazada "Büyük Paketler" sekmesi; isim çerçevesi + unvan üst plakada). Telefonda görüldü: hazine/pazar/büyük paketler, p6 demo alışı baştan sona, Son Direniş bedava düğmesi, 3★ kilidi. KALAN: Naip Zırhı + Altın Kale (karta YAZILMADI, gelince eklenir), iPad+İngilizce görünüm, mağaza hesaplarında p5/p6 ürünü ve p4'ün yeni fiyatı, ülke fiyatları. ÖNEMLİ: p5/p6 tüketilebilir ürün, "geri yükle" ayrıcalığı getirmez -> bulut kaydı (Apple/Google girişi) çıkıştan önce şart.
- 32: can 0.858 yazıldı; kahraman yeri görüldü, iyi. Takvim yetim tween: test artık nesnenin adını yazıyor (bulutta görülecek).
