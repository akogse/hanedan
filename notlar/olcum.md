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
