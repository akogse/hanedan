# N260 seçenek analizi: açılışta yuva/kale/giriş görünürlüğü (madde 1, 2, 3)

DURUM: yalnız ANALİTİK kısım (tarayıcı yok, RAM %65). B ve C için gerçek oyun karesi önce/sonra ölçümü ve h09/h07/h11 karelerini 18:00 sonrası (ya da RAM ≤%55) yapacağım; bu belgede kare yok. Kod: `notlar/inceleme/n260/model.js`, `secenek.js`, `zoom.js` (node, `n260/tablo_x.js` = oyun.js içindeki TABLO'nun kopyası: yeniden üretmek için `sed -n 13779,14353p kaynak/oyun.js`).

## KÖK NEDEN (ölçüldü, model ile doğrulandı)
Açılış zoom'u z0 = harita genişliğini ekrana doldurma (zc = W/G.w), yalnız yuva bandı çok taşarsa en çok %20 kısılıyor (`setupCamera`, satır ~24291-24310). Ekran genişledikçe zc büyür, görünen dünya yüksekliği (H/z0) küçülür: 21:9 ekranda zoom, 3:2 resme göre daha büyük (görünen dünya yüksekliği azalır; oran haritaya bağlı, ölçülmedi). Yuva açıklığı (en üst kule tepesi ile en alt plaka arası) çoğu haritada 900-1100 dünya birimi; 844x390'da menü bantları çıkınca bant yüksekliği ~820/z0. Sonuç: 844x390'da 34 haritanın yalnız 2'sinde madde 1 geçer, 1050x450'de 0'ında. Sistemik; tek tek harita hatası değil.

Model gerçek kareye karşı: h09t/h07t/h11t 844 ve 1050'de madde 1 yuva listeleri birebir; kale girişi gerçekten 6-7 px aşağıda hesaplıyor (ankraj+58 uydurması), ±7 px.

## Sonuç tabloları (34 harita)
Aşağıdaki 1. tabloda "Mevcut" = bugünkü oyun. "C1/C2/C3" = HUD bant inceltme (kamera yine bugünkü kuralla yeniden hesaplanır). "B: tek kaydırma ile yuva sığar" = yakınlık sabit, tek bir kamera konumu hem en üst kafayı hem en alt plakayı bant içine alabilir mi (kaydırma serbest; yani B'nin madde 1 için üst sınırı).
# N260 seçenek analizi (tarayıcısız, analitik)

Model: oyundaki `setupCamera` (tek tablo kolu) birebir koda dökülmüş (`n260/model.js`), 34 TABLO kaydı (onaylı + DENEME), tasarım alanı 1080 yüksek, W=1080*en/boy. Yuva modeli: plaka ±53 (yuva y+22), kule tepesi T=316 (en uzun kule, L3 fırtına/simyacı; N259 ile ±5 px kilitli). Kale tabanı = ankraj+58 (h09t/h11t 844+1050 ölçümüne göre uydurulmuş, ±7 px). Giriş = ilk yolun görünür sol kenarı. Maddeler: 1 = tüm plaka ve kafalar üst/alt HUD bandı ve ekran içinde, 2 = yol girişi bantta açılışta görünür, 3 = kale tabanı alt bandın üstünde.

Doğrulama (model vs gerçek kare): h09t/h07t/h11t 844 ve 1050 için madde 1 yuva listesi birebir aynı (örn. h09t 844: model 1,2,6-11; gerçek kare 1,2 kafa + 6-11 plaka); madde 2 h07t giriş görünmüyor birebir; kale girişi model 34,5/69,6 px (h09t) gerçek 28,5/62,2 px, h11t 38,3/74,3 gerçek 32,3/66,9 (model 6-7 px fazla). Tablodaki tüm sayılar bu modelle, kare ölçümü DEĞİL.

## 1. Mevcut durum ve seçeneklerin etkisi (34 harita; sayı = o maddeyi GEÇEN harita)

| ekran | HUD senaryosu | madde 1 geçer | madde 2 geçer | madde 3 geçer | 1+2+3 hepsi (açılış) | B: tek kaydırma ile yuva sığar (madde 1) | ortalama eksik px | %90 eksik px |
|---|---|---|---|---|---|---|---|---|
| 844x390 | Mevcut | 2/34 | 22/34 | 26/34 | 1/34 | 7/34 | 34.8 | 91 |
| 844x390 | C1 ince HUD (üst 70, alt 100) | 9/34 | 23/34 | 30/34 | 5/34 | 17/34 | 21.4 | 60.6 |
| 844x390 | C2 çok ince (üst 50, alt 70) | 12/34 | 25/34 | 32/34 | 8/34 | 19/34 | 16.7 | 53.9 |
| 844x390 | C3 yarı saydam (üst 30, alt 40) | 14/34 | 25/34 | 32/34 | 9/34 | 21/34 | 14 | 51.8 |
| 667x375 | Mevcut | 11/34 | 25/34 | 32/34 | 7/34 | 21/34 | 12.3 | 44.4 |
| 667x375 | C1 ince HUD (üst 70, alt 100) | 15/34 | 27/34 | 32/34 | 10/34 | 27/34 | 3.7 | 13.2 |
| 667x375 | C2 çok ince (üst 50, alt 70) | 19/34 | 29/34 | 34/34 | 15/34 | 31/34 | 1 | 0 |
| 667x375 | C3 yarı saydam (üst 30, alt 40) | 20/34 | 31/34 | 34/34 | 17/34 | 34/34 | 0 | 0 |
| 1050x450 | Mevcut | 0/34 | 22/34 | 25/34 | 0/34 | 2/34 | 63.5 | 139.9 |
| 1050x450 | C1 ince HUD (üst 70, alt 100) | 4/34 | 22/34 | 26/34 | 2/34 | 10/34 | 39.9 | 102.4 |
| 1050x450 | C2 çok ince (üst 50, alt 70) | 6/34 | 23/34 | 30/34 | 4/34 | 13/34 | 29.9 | 81.6 |
| 1050x450 | C3 yarı saydam (üst 30, alt 40) | 10/34 | 24/34 | 31/34 | 6/34 | 18/34 | 23.6 | 68.4 |

## 2. Seçenek A: resim/video yeniden (oyun alanını banda sıkıştır)

Resimde yuva dikey açıklığı (en üst kafa ile en alt plaka arası) bant yüksekliğinden büyük olan harita: 844x390'da 26/34, 1050x450'de 32/34. Bunların video bağlı olanı: 19. Sıkıştırma gereken oran (bant/açıklık): ortalama 0.84, en kötü 0.69. Bu, yuvaların dikey aralığını %16 azaltmak demek ve SERT mesafe kuralı (156 birim) ile çelişir: dikey aralık 132-144'e düşmesi N249'da kule örtüşmesi yapar. Yani A tek başına uygulanamaz; yuva sayısını azaltmak gerekir.

| harita | yuva | video | açıklık (dünya) | bant@1050 | bant@844 | sıkış oranı @1050 |
|---|---|---|---|---|---|---|
| harita_stage6_donus | 10 | - | 1367 | 937 | 1010 | 0.69 |
| harita_stage7_tam | 11 | var | 1344 | 937 | 1010 | 0.7 |
| harita_stage7_donus | 10 | - | 1342 | 937 | 1010 | 0.7 |
| harita_stage9_tam | 11 | var | 1321 | 937 | 1010 | 0.71 |
| harita_stage11_tam | 11 | - | 1258 | 937 | 1010 | 0.74 |
| harita_stage99_tam | 24 | - | 1197 | 937 | 1010 | 0.78 |
| harita_stage8_donus | 19 | - | 1197 | 937 | 1010 | 0.78 |
| harita_stage16_tam | 12 | var | 1188 | 937 | 1010 | 0.79 |
| harita_stage16_donus | 21 | - | 1173 | 937 | 1010 | 0.8 |
| harita_stage2_tam | 12 | var | 1153 | 937 | 1010 | 0.81 |
| harita_stage2_donus | 12 | var | 1157 | 937 | 1010 | 0.81 |
| harita_stage8_tam | 19 | var | 1137 | 937 | 1010 | 0.82 |
| harita_stage12_tam | 20 | - | 1137 | 937 | 960 | 0.82 |
| harita_stage14_donus | 20 | - | 1137 | 937 | 1010 | 0.82 |
| harita_stage1_donus | 12 | var | 1119 | 937 | 1010 | 0.84 |
| harita_stage1_tam | 12 | var | 1110 | 936 | 1009 | 0.84 |
| harita_stage6_tam | 10 | var | 1106 | 937 | 1010 | 0.85 |
| harita_stage3_tam | 12 | var | 1089 | 937 | 1010 | 0.86 |
| harita_stage3_donus | 13 | - | 1017 | 870 | 870 | 0.86 |
| harita_stage14_tam | 12 | var | 1073 | 937 | 1010 | 0.87 |
| harita_stage15_tam | 12 | var | 1074 | 937 | 1010 | 0.87 |
| harita_stage9_donus | 17 | - | 1005 | 870 | 870 | 0.87 |
| harita_stage11_donus | 19 | - | 981 | 870 | 870 | 0.89 |
| harita_stage4_tam | 12 | var | 1027 | 937 | 1010 | 0.91 |
| harita_stage4_donus | 12 | var | 1027 | 937 | 1010 | 0.91 |
| harita_stage10_tam | 12 | var | 1014 | 937 | 1010 | 0.92 |
| harita_stage10_donus | 12 | var | 1003 | 937 | 1010 | 0.93 |
| harita_stage13_tam | 12 | var | 1006 | 937 | 1010 | 0.93 |
| harita_stage13_donus | 12 | var | 1006 | 937 | 1010 | 0.93 |
| harita_stage12_donus | 11 | var | 999 | 935 | 1008 | 0.94 |
| harita_stage15_donus | 9 | - | 962 | 937 | 1010 | 0.97 |
| harita_stage5_donus | 17 | - | 885 | 870 | 870 | 0.98 |
| harita_stage5_tam | 9 | var | 931 | 937 | 1010 | 1.01 |
| harita_kizilay_tam | 12 | - | 897 | 937 | 1010 | 1.04 |
## 3. Seçenek B+: yakınlık kilidini gevşet (açılış zoom ≤ doldurma zoom'u); tek kaydırmada tüm yuva sığar

Gereken zoom = (ekran-üst-alt bant)/(yuva açıklığı). Oran = gereken / mevcut açılış zoom'u (zc). Oran < 1: harita ekranı doldurmaz, yanlarda düz/koyu zemin görünür (oyundaki mevcut kural zc*0.8 ve %20 e kadar izinli, N177/N225). Sayı = o oranın altında kalan haritaya kadar sığdırılabilen harita sayısı.

| ekran | HUD | oran ≥1.0 (zoom artmadan sığar) | ≥0.9 | ≥0.8 (mevcut kuralın sınırı) | ≥0.7 | ≥0.6 | en kötü oran | medyan |
|---|---|---|---|---|---|---|---|---|
| 844x390 | Mevcut | 6/34 | 17/34 | 23/34 | 31/34 | 34/34 | 0.68 | 0.90 |
| 844x390 | C1 | 17/34 | 21/34 | 28/34 | 34/34 | 34/34 | 0.75 | 1.00 |
| 844x390 | C2 | 19/34 | 24/34 | 32/34 | 34/34 | 34/34 | 0.79 | 1.06 |
| 667x375 | Mevcut | 21/34 | 27/34 | 34/34 | 34/34 | 34/34 | 0.82 | 1.07 |
| 667x375 | C1 | 27/34 | 34/34 | 34/34 | 34/34 | 34/34 | 0.91 | 1.18 |
| 667x375 | C2 | 31/34 | 34/34 | 34/34 | 34/34 | 34/34 | 0.96 | 1.25 |
| 1050x450 | Mevcut | 1/34 | 9/34 | 19/34 | 25/34 | 34/34 | 0.63 | 0.84 |
| 1050x450 | C1 | 9/34 | 18/34 | 24/34 | 32/34 | 34/34 | 0.70 | 0.93 |
| 1050x450 | C2 | 12/34 | 20/34 | 28/34 | 34/34 | 34/34 | 0.73 | 0.98 |

## Seçenek yorumu

### B) Kamera
- Kod: `setupCamera` tek tablo kolu, satır ~24310 `cy` kuralı. Şimdi "bant fazla uzunsa üst hizalı", yani alt yuvalar kesiliyor. B: bant ortası; tek konum yetmiyorsa açılışta oyuncuyu kaydırmaya zorlayan KÖTÜ durum yerine giriş yolu görünür.
- Madde 1 için B tek başına YETMEZ: yakınlık kilitli iken tek kaydırmayla bütün yuvaların sığması 844x390'da 7/34, 667x375'te 21/34, 1050x450'de 2/34 (tablo 1, "B: tek kaydırma" sütunu, Mevcut satırı).
- Madde 2 ve 3'ü B dinamik çözer (dalga başlarken giriş gösterilir, kale kendiliğinden görünür): modelde madde 2 geçmeyen 12/34 (844) ve 12/34 (1050), madde 3 geçmeyen 8/34 ve 9/34 harita; hepsinde kale/giriş kaydırma sınırları içinde (kamera alanı yeterli) ama bunun kare ölçümü yok.
- Kule seçilince kamera ortalama: yan etki, menü yarıçapı 333 ile zoom'u etkilemez; kamera pan'ı mevcut (satır ~25235 boss pan'ı örnek), maliyet küçük.

### B+) Yakınlık kilidini gevşet (B'nin eksik tamamlayıcısı, tablo 3)
Açılış zoom'unu sığdırma zoom'una (yuva açıklığı bant içine) çekmek madde 1'i kod tarafından çözer ama harita ekranı doldurmaz: yanlarda düz/koyu zemin. Oyundaki mevcut kural zaten zc*0.8 e kadar izin veriyor. Mevcut HUD ile 0.8 sınırında: 844x390 23/34, 1050x450 19/34, 667x375 34/34 haritada tek kaydırmada sığar. N225 kuralı (yan şerit olmasın) ile çelişir: kararı kullanıcı verecek. Bu seçenek 'hiç resim değişmez, HUD değişmez' çözümü.

### C) HUD inceltme
- Kod: `buildTopBar` (plakalar y=70 civarı, plaka genişliği 380-520, `hud_kaynak_plakasi` görseli ASSET, `setDisplaySize` ile ölçekleniyor), `buildHeroPanel` (portre, büyü düğmeleri), `buildWaveButton` (O-282, w-92; 490x120 tasarım birimi). Bantlar `MENU_UST=110`, `MENU_ALT=150`.
- C1 (üst 70, alt 100) madde 1'i 844x390'da 2'den 9'a, 1050x450'de 0'dan 4'e çıkarır; C3 (30/40, yarı saydam) 14/34 ve 10/34. Ortalama eksik px 34,8'den 14'e iner (844). Yani HUD tek başına da bütün haritaları yeşile çekmez, özellikle 21:9'da.
- Okunurluk uyarısı: rakamlar şimdi 46 tasarım birimi; üst plaka %64'e inerse 844x390'da yazı ~10 px (okunur sınırın altında). Yeni daha ince plaka ASSET'i istenmeli (kod çizimi değil): üst çubuk 70 birim, alt çubuk 100 birim, portre ve büyü düğmeleri kenara toplu.

### A) Resim/video
Yuva dikey açıklığı 21:9 (1050x450) için banta sığmayan harita 32/34, 844x390 için 26/34; bunların videolu olanı 19. Sıkıştırma oranı 0,69 (en kötü), medyan 0,85, en iyi 0,98 (tabloda harita bazında); N249'un SERT dikey aralık kuralı (≥156 birim) ile bu sıkıştırma çelişir: 11 yuvalı haritalarda 21:9 için yuva sayısını azaltmak gerekir. A tek başına uygulanamaz ve en pahalı seçenek (32 resim, 19 video + yuva/yol/kale yeniden). Önermiyorum.

### D) Karışım (en az resim değişikliği ile yeşile çeken)
Model sayımına göre (844x390, madde 1): B+ (zoom gevşet ≥0.8) + C1 → 28/34, B+ + C2 → 32/34; 1050x450: 24/34 ve 28/34. Kalan 2-10 harita için küçük resim/yuva düzeltmesi (A'nın yalnız o haritalar için uygulanması). Madde 2, 3 B dinamik kamera ile. Önerilen D: (1) HUD C1 (yeni ince plaka asset'i), (2) açılış zoom'u zc*0.8'e kadar gevşet (karar kullanıcıda), (3) dalga başlarken kamera giriş, süzülme kale; (4) kalan ≤10 haritada yuva düzeltmesi.

## Dürüst sınırlar
- Her sayı model sayısıdır; kare ölçümü yok (gerçek doğrulama yalnız h09t/h07t/h11t 844/1050 madde 1 listeleri ve kale giriş px'i).
- Yasak alan (portre/büyü düğmeleri kutuları) modelde yok: bu maddeyi daha da kötüleştirir, N259'a göre SERT. Gerçek örtüşme sayısı bu yüzden daha düşük geçer.
- Madde 2 modeli "girişin sol kenar kesişimi" ile: yol bandı HUD altı örnekleme (madde 2 ikinci yarısı) modele girmedi.
- Kale 58 birim kalibrasyon sabiti 3 haritaya uydurulmuş.
- Kule tepesi T=316 en uzun kule; çoğu oyuncu karışık/alçak kule kuracağı için gerçek eksik daha küçük (N259: kısa kulelerde model 27-34 px fazla).
