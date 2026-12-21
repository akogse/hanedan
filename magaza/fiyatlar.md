# Fiyat önerisi (N142-4): bölgesel basamaklar

**Durum: ÖNERİ.** İnceleyen onaylayacak, kullanıcı mağaza panolarına girecek. Kodda fiyat değişmedi; uygulamada fiyat her zaman mağazadan gelir (`MAGAZA.*.fiyat` yalnız web demosu ve mağaza cevabı gelmeden görünür).

**Doğrulanmadı:** ağ kullanılmadan yazıldı. Aşağıdaki yerel tutarlar hedeftir; güncel Apple ve Google basamak listesinden, kur ve vergi (KDV dahil gösterim) görülerek en yakın basamak seçilmelidir.

## Mağazada nasıl girilir
- **Apple:** App Store Connect → ürün → Price Schedule. Temel ülke ABD; aşağıdaki ülkelerde otomatik karşılık yerine ülkeye özel fiyat seçilir.
- **Google Play:** Play Console → Monetize → ürün → ülke/bölge fiyatları; her ülke tek tek yazılır.

## Basamaklar
- **A** (ABD, AB, İngiltere, Japonya, Körfez ve benzeri): USD liste fiyatı.
- **B** (Türkiye): A'nın yaklaşık yarısı.
- **C** (Hindistan, Endonezya, Vietnam, Filipinler, Pakistan, Mısır, Nijerya ve benzeri): A'nın yaklaşık %35-45'i.
- **D** (Brezilya, Meksika, Güneydoğu Avrupa ve benzeri orta gelir): A'nın yaklaşık %60-70'i.

| ürün | A (USD, Apple/Play basamağı) | B: TR (TRY) | bugün kodda (TRY) | C: IN (INR) | C: ID (IDR) | D: BR (BRL) | D: MX (MXN) |
|---|---|---|---|---|---|---|---|
| baslangic | 2,99 | 69,99 | 99,99 | 99 | 19.000 | 9,90 | 35 |
| p1 (600 elmas) | 4,99 | 119,99 | 149,99 | 179 | 35.000 | 17,90 | 59 |
| p2 (1.400) | 9,99 | 229,99 | 299,99 | 349 | 69.000 | 34,90 | 119 |
| p3 (3.200) | 19,99 | 449,99 | 599,99 | 699 | 139.000 | 69,90 | 239 |
| p4 (7.000) | 39,99 | 899,99 | 1.199,99 | 1.399 | 279.000 | 139,90 | 469 |
| reklamsiz (Habercisiz Krallık) | 6,99 | 149,99 | 199,99 | 249 | 49.000 | 24,90 | 85 |
| muhur (aylık) | 4,99 | 99,99 | 149,99 | 149 | 29.000 | 14,90 | 49 |
| sefer_sancagi (kapalı) | 4,99 | 119,99 | - | 179 | 35.000 | 17,90 | 59 |
| uyelik_aylik (kapalı) | 4,99 | 99,99 | - | 149 | 29.000 | 14,90 | 49 |
| kozmetik Soylu parça (kapalı) | 1,99 | 49,99 | - | 69 | 15.000 | 6,90 | 25 |
| kozmetik Hanedan set (kapalı) | 9,99 | - | - | - | - | - | - |
| kozmetik Efsane set (kapalı) | 19,99 | - | - | - | - | - | - |
| Hükümdar Sandığı (kapalı) | 39,99 | - | - | - | - | - | - |

## Uyarılar
- Elmas paketlerinde "+%N" rozeti elmas miktarından hesaplanır; bir ülkede basamak oranları bozulursa rozet yanıltıcı olmamalı (p1-p4 aynı oranda indirilmeli).
- Fiyat değişikliğinde üstü çizili eski fiyat yalnız o fiyattan gerçekten satıldıysa gösterilir.
- Abonelik fiyatını yükseltmek mevcut aboneden onay ister; düşük başlamak geri alınması zor bir karardır.
- İlk sürümde fiyat değiştirmek kolaydır; kapalı test verisi olmadan C/D basamakları kesin sayılmaz.
