# Ölçüm paneli (N138)

## Veri nereden
| ölçüm | kaynak |
|---|---|
| D1 / D7 / D30, ödeme oranı, ARPDAU, LTV30, reklam oranları | cihazdaki `Analitik.ozet()` + `Analitik.panel([...])` |
| Mağaza tarafı tutunma ve satış (kod gerekmez) | App Store Connect → App Analytics / Sales and Trends (tutunma yalnız paylaşımı açan kullanıcılardan) |
| Reklam geliri, gösterim | AdMob panosu (cihaz reklam gelirini bilmez) |

**Sınır:** özetler cihazdan çıkmıyor; elde toplanmadan panel hesaplanamaz. Toplama yolu karar bekliyor (`inceleme/kapali_test.md` §1). O zamana kadar App Store Connect + AdMob kullanılır.

## Hesap
`Analitik.panel(ozetler, { bugun, reklamGeliri, net, fiyat })`
- `bugun`: gün numarası (yerel gün, 1970'ten). `reklamGeliri`: aynı dönemin AdMob USD toplamı. `net`: mağaza payından sonra kalan (küçük işletme programı 0,85; standart 0,70). `fiyat`: ürün → USD (`MAGAZA[k].fiyat.en`, örn. `{ p1: 4.99, muhur: 4.99 }`). Verilmeyen ürün 0 sayılır.
- **Dn** = n. günü bitmiş cihazlar içinde n. gün açanlar. Ölçüm öncesinden kaydı olan (`eski`) girmez.
- **Ödeme oranı** = en az bir satın alması olan / cihaz.
- **ARPDAU** = (satın alma × fiyat × net + reklam geliri) / etkin cihaz-gün.
- **LTV30** = ARPDAU × (D0–D1–D7–D30 arası doğrusal tutunma toplamı). D30 ölçülmeden boş. 30 günden ötesi uydurulmaz.
- **Reklam izleme:** `reklamTamamlama` (izlenen / başlatılan ödüllü), `reklamIzleyenOrani`, `odulluGunBasina`. Habercisiz Krallık sahibinin beklemesiz aldığı ödül izleme sayılmaz; hiç reklam izlememiş sahip `reklamIzleyenOrani` ve `odulluGunBasina` paydasına girmez. Teklifin görülüp hiç dokunulmaması ölçülmüyor (arayüz çağrısı gerekir).

- **Habercisiz Krallık dönüşümü:** `habercisizDonusum` = ürünü olan (satın alma ya da geri yükleme) / cihaz.

## Ana bağlı teklif ve A/B (N142)
- **Gösterim → satın alma:** `teklifDonusum` = teklifi süresi içinde alan / teklif penceresini gören cihaz (mağazadan alsa da sayılır). `teklifGrup.a` / `.b` aynı oranın grup kırılımı.
- **A/B altyapısı:** `kaynak/gelir.js` `uzakAyarUygula({genel, gruplar:{a,b}})`; anahtarlar `teklifAcik`, `teklifSaat` (24-72), `sonDirenisSn` (0-15), sınır dışı değer yok sayılır. Grup cihazda teklif başlarken çekilir (`kayit.ab`). Şablon `sunucu/remoteconfig.template.json` → `gelir`.
- **Bağlı değil:** istemci Remote Config'i okumuyor (Kol E canlı değil); şu an iki grup aynı varsayılanı alır, aradaki fark anlamsızdır. **Fiyat A/B** kodda yok: mağaza fiyatı ürüne bağlıdır; ya Play fiyat deneyi / App Store fiyat denemesi ya da ikinci ürün kimliği gerekir.
- **Ödüllü reklam noktaları:** `odullu.ganimet` (zafer ganimetini katla) ve `odullu.ikinciSans` (son direniş).
- Örneklem küçükken (< 100 gösterim) gruplar karşılaştırılmaz.

## Kapalı test sonu (N141)
Reklam geliri hedefin altındaysa `odulluGunBasina`, `reklamIzleyenOrani` ve `habercisizDonusum` ile yeniden değerlendirilir. Geçiş reklamı geri gelmez; tek seçenek yeni gönüllü ödüllü reklam noktası eklemek. Hedef rakamı henüz yazılmadı.

## Yorum nöbeti (N142-7, yayında haftalık)
1. Yorumları indir: Play Console → Ratings and reviews → Reviews → CSV; App Store: App Store Connect API `customerReviews` yanıtı (JSON) ya da `date,rating,title,text` sütunlu CSV. Betik ağa çıkmaz. Dosyalar depoya konmaz (yorum metinleri kişisel veri içerebilir).
2. `python araclar/yorum_nobeti.py dosya...` (son 5 haftayı kapsayan dosyalar). Çıkış 2 = artış.
- Başlıklar: pay to win, para, geçilmiyor, reklam. Hücre: 3 yıldız ve altındaki şikâyet (parantezde toplam anma). Anahtar sözcük sayımıdır; artışta yorumlar okunarak doğrulanır.
- **Artış:** son haftada ≥10 yorum, başlıkta ≥3 şikâyet, oran ≥%10 ve önceki 4 takvim haftasının 1,5 katından fazla.
- **Yapılacak:** "geçilmiyor" → ilgili bölümlerin dengesi gevşetilir (analitikte bölüm yenilgi oranı); "pay to win / para" → kozmetik güç ve teklif sıklığı; "reklam" → ödüllü reklam noktaları. Eşikler örnek veriyle seçildi, gerçek yorumla ayarlanacak.

## Karar eşiği (destan §12)
Reklam bütçesi ancak LTV / CPI > 1,3 iken. LTV30 alt sınırdır; küçük örneklemde (< 100 cihaz) karar verilmez.

## Süzme ve bilinen sapmalar
- `gelir.yerli = false` (web demosu) özetleri panele verilmez. TestFlight satın almaları gerçek para değildir: kapalı test ARPDAU/LTV'si gelir sayılmaz.
- Yeniden kurulumda geri yüklenen kalıcı ürünler yeni satın alma gibi sayılabilir.
- Abonelik yenilemesi yalnız mağaza işlemi uygulamaya iletirse sayılır; kesin rakam mağaza raporundadır.

## Bot ile 32 bölüm (N148-2)
`python -u araclar/bot32.py` · kale canı gerçek; son direniş, reklam, elmaslı canlanma, kozmetik yok.

- **Botun kullandıkları:** iki kahraman büyüsü, kahraman yönlendirme (pasif kendiliğinden), taç ağacı, yetenek ağacı, kahraman yıldızı, rün, emanet, ganimet, kule ustalığı, yer bonusu, kazanılan hazine/elmasla takviye, kışla, maden, kartal, dal (14. bölümden), füzyon (17. bölümden), erken dalga, inşa süresi.
- **İlerleme varsayımı:** önceki her bölüm bir kez 3 yıldızla geçilmiş; başarım, meydan, rozet, etkinlik ödülü yok. 1–2 yıldızla ilerleyen ya da büyü/kahraman kullanmayan oyuncu bu tabloda ölçülmedi.
- **Sonuç:** 32/32 ilk stratejide geçildi; zorluk değiştirilmedi.
- **32. bölüm, diğer stratejiler:** eski koşuda (adım sınırı 2000 sn iken) Aldric/alan 10/16 ve Thorgar/kışla 7/16 dalgada kale yıkıldı; Velmora ve Sarya 14/16'da süre sınırına takıldı (sınır bot hatasıydı, 6000 sn yapıldı). Yani 32. bölüm strateji seçimine duyarlı.
- **Süre:** 1x hızda savaş saniyesi; 26–32. bölümler 22–43 dk.

| bölüm | deneme | kale | dalga | süre (sn) | kahraman (sv/yıldız) | büyü |
|---|---|---|---|---|---|---|
| 1 | 1 geçti | 20/20 | 3/3 | 50 | velmora (1/1) | 0 |
| 2 | 1 geçti | 22/22 | 3/3 | 46 | velmora (2/1) | 0 |
| 3 | 1 geçti | 22/22 | 4/4 | 82 | velmora (3/1) | 0 |
| 4 | 1 geçti | 22/22 | 5/5 | 136 | velmora (4/1) | 0 |
| 5 | 1 geçti | 27/27 | 5/5 | 107 | velmora (6/1) | 4 |
| 6 | 1 geçti | 28/28 | 6/6 | 172 | velmora (7/1) | 5 |
| 7 | 1 geçti | 28/28 | 6/6 | 454 | velmora (8/1) | 16 |
| 8 | 1 geçti | 28/28 | 7/7 | 533 | velmora (10/1) | 18 |
| 9 | 1 geçti | 29/29 | 7/7 | 418 | velmora (12/1) | 18 |
| 10 | 1 geçti | 29/29 | 8/8 | 824 | velmora (13/1) | 24 |
| 11 | 1 geçti | 29/29 | 8/8 | 616 | velmora (14/1) | 47 |
| 12 | 1 geçti | 29/29 | 9/9 | 710 | velmora (14/2) | 50 |
| 13 | 1 geçti | 30/30 | 9/9 | 533 | velmora (15/2) | 40 |
| 14 | 1 geçti | 30/30 | 10/10 | 1192 | velmora (16/2) | 79 |
| 15 | 1 geçti | 33/33 | 10/10 | 875 | velmora (16/2) | 66 |
| 16 | 1 geçti | 33/33 | 11/11 | 1205 | velmora (17/2) | 74 |
| 17 | 1 geçti | 28/28 | 9/9 | 1014 | velmora (17/2) | 76 |
| 18 | 1 geçti | 28/28 | 9/9 | 515 | velmora (18/2) | 37 |
| 19 | 1 geçti | 28/28 | 10/10 | 1050 | velmora (18/2) | 83 |
| 20 | 1 geçti | 26/28 | 10/10 | 1005 | velmora (18/2) | 74 |
| 21 | 1 geçti | 30/30 | 10/10 | 668 | velmora (19/2) | 46 |
| 22 | 1 geçti | 30/30 | 11/11 | 1303 | velmora (19/2) | 84 |
| 23 | 1 geçti | 30/30 | 11/11 | 1174 | velmora (19/3) | 95 |
| 24 | 1 geçti | 30/30 | 12/12 | 1474 | velmora (20/3) | 105 |
| 25 | 1 geçti | 32/32 | 12/12 | 747 | velmora (20/3) | 61 |
| 26 | 1 geçti | 32/32 | 13/13 | 1677 | velmora (20/3) | 97 |
| 27 | 1 geçti | 32/32 | 13/13 | 1745 | velmora (20/3) | 146 |
| 28 | 1 geçti | 32/32 | 14/14 | 1846 | velmora (20/3) | 118 |
| 29 | 1 geçti | 34/34 | 14/14 | 2075 | velmora (20/3) | 81 |
| 30 | 1 geçti | 34/34 | 15/15 | 2243 | velmora (20/3) | 164 |
| 31 | 1 geçti | 37/37 | 15/15 | 1318 | velmora (20/3) | 92 |
| 32 | 1 geçti | 37/37 | 16/16 | 2579 | velmora (20/3) | 175 |

## N152-8: orta oyuncu botu (ilk kez oynayan) - ilk 8 bölüm

`python -u araclar/bot32.py --orta --hepsi` (kozmetiksiz; rastgele kule türü/yer, rün/emanet/taç/yetenek ağacı/takviye/füzyon/maden/bomba yok, büyü yalnız kale <%50 iken ve nadiren, kahraman yönlendirilmez; bölüm başı 3 deneme).
- Bölüm 1-7: geçildi (ilk denemede 7/7; bölüm 6'da bir deneme kaybetti).
- Bölüm 8 (Redclaw / Garrik): 0/3 (dalga 5-6/7'de kale düşüyor). Deneysel `--zorK` (yalnız ölçüm): x1,00 -> 0/3, x0,85 -> 0/6, x0,70 -> 2/6, x0,55 -> 4/6.
- ÖNERİ (uygulanmadı; yalnız bölüm 8): `harita_stage8_tam` zor 0,75 -> 0,55 ve `harita_stage8_donus` 0,83 -> 0,61 (x0,73). TABLO.zor/kayıt biçimi değişmedi. Ayrıntı: `notlar/inceleme/kural_denetimi.md`.

## N171 bölüm 8 (sefer 8): kök neden ve çözüm

ÖN NOT: önceki not "Garrik" ve `harita_stage8_*` zor x0,73 önerisi YANLIŞ yere bakıyordu. Sefer 8 "düşen yer" bölümüdür: Goblin Şefi (4. dalga, kinli: okçu/kılıç %40 azalır) ve Alfa Kurt (7. dalga, kaçar); Garrik yok (16. ve 20. bölümde). Sefer 8 haritası seçime göre `harita_stage3/4_donus` (zor 0,96 / 0,93); `harita_stage8_*` zoru sefer 14 ve 16'yı etkiler, sefer 8'i DEĞİL. Bu dalda x0,73 uygulanmadı (zor 0,75 / 0,83 aynen); yapılsaydı sefer 14 ve 16 yanlışlıkla kolaylaşırdı.

Orta oyuncu botu (`--orta`) önce: sefer 8 0/10 (hepsi dalga 5'te, elit kurt sürüsünden: 58 kurt, kale 21 can). Uzman: 10/10 ve kale hiç hasar almıyor (28-30 can).
KÖK: (1) `araclar/denge_k.json` zorluk katsayısı K 6. bölümde 1,0, 7'de 6,5, 8'de 8,5: tırmanış rampasız sıçrama; K eski bir uzman botuna göre ayarlanmıştı. Düşman canı bölüm 6/7/8: 8,6k / 50k / 68k, altın 1.590 / 1.840 / 2.013 (can/altın 5,4 / 27 / 34); en yoğun dalganın saniyelik canı 51 / 170 / 231. (2) Uzman ile orta arasında ~x3 güç farkı (zorK ölçümü: orta x0,55'te geçmeye başlar; uzman x2'ye kadar hasarsız; x2'de bazı stratejiler 11/28'e düşer). Fark TEK sistemden değil birikimden: orta bota tek tek verince (Taç Ağacı, yetenek ağacı, ganimet geliştirme, kahraman yıldızı, takviye, büyü, kahraman yönlendirme, rün) hiçbiri 6 denemede geçiş getirmedi (kale 21 -> 23/26/28); Taç + yetenek ağacı + takviye + büyü + kahraman yönlendirme birlikte 3/6 (kale 28). Yani bölüm 8, oyuncunun keşfetmediği/öğretilmemiş güç sistemlerinin toplamını bekleyen ilk duvar; sayı oyunuyla orta için x0,55 gerekirken uzman için x1,5-2 gerekir, tek bölüm iki oyuncuyu birden tutmaz. (3) Kurt sürüsü (bölüm 8'in 5. ve 6. dalgasında 58-68 hızlı kurt) ilk kez önceden duyurulmadan geliyordu; diğer sürü türleri (zırhlı, kuzgun, hayalet) şeritle duyuruluyor.
ÇÖZÜM (sayı yerine rampa + öğretme): (a) 8. bölüm K 8,5 -> 3,5 (`araclar/denge_k.json`, `araclar/sefer_dalga.py` ile yeniden üretildi; yalnız sefer 8 içeriği değişti, `TABLO.zor` dokunulmadı); denenen K: 6,5 -> 2/10, 5,0 -> 5/10, 4,5 -> 9/16, 4,0 -> 10/16, 3,5 -> 13/20. (b) Kurt sürüsü şeridi: bir dalgada >=40 kurt varsa (bölüm 7-16) "Kurt sürüsü / Hızlı kurtlar yola doluyor. Ateş, fırtına ve kışla sürüyü yavaşlatır." (`uyari.kurt`, TR/EN; yalnız metin, denge aynı; bölüm 7 2. ve 3. dalgada başlıyor, yani 8'den ÖNCE öğretiyor). (c) Ölçüm: `araclar/bot32.py --zorK` artık uzman kipinde de uygulanıyor.
SONUÇ (`bot32 --orta`, kozmetiksiz): bölüm 8 orta 13/20 = %65 (hedef >=%60; ilk 16 denemede 10/16); bölüm 1-7 orta (10 deneme): 10, 10, 10, 10, 10, 8, 7 geçti (7/7 bölüm geçildi; 6 ve 7 önceki ölçümlerle aynı bantta); uzman bölüm 8: normal kipte hâlâ hasarsız (28-30/28-30); zorK 1,5 (Kahramanca ~x1,5 kip eşdeğeri) 28-30 can; zorK 2,0: kale 11/28, 19/30, 8/30'a düşen stratejiler var (kalan can <=%70 ancak Kahramanca/Demir kipte). `bot32` (uzman, 32 bölüm) 32/32, hata 0. UZMAN HEDEFİ ("normal kipte kalan can <=%70") karşılanamadı: orta >=%60 iken bu tek bölümde ikisi birden mümkün değil; uzmanın zorlanacağı yer 4*/5* zor kipler. Orta bot gelişirse (otomatik Taç dağıtımı, bölüm 7 sonrası hediye Sur Taşı) K yeniden yükseltilebilir.
