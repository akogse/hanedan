# N128 - Zafer animasyonları ve mühür basma

## Zafer sayfaları (assets/anim_kh_zafer_*.webp)
Kare boyu, sayfa boyu, 24 kare ve 5 sütun eskiyle aynı. Kaynak: p10 videoları (24 kare, tamamı).

| kahraman | kare | sayfa | originX | originY | bodyHeight (eski 360) | en az kenar payı (eski 2) | oyunda kare 0 örtüşme (IoU) |
|---|---|---|---|---|---|---|---|
| aldric | 373x366 | 1865x1830 | 0.7065 -> 0.6985 | 0.9941 -> 0.975 | 346 | 9 px | 0.991 |
| sarya | 319x364 | 1595x1820 | 0.6281 -> 0.4917 | 0.994 -> 0.9748 | 346 | 8 px | 0.983 |
| velmora | 270x376 | 1350x1880 | 0.5294 -> 0.5257 | 0.9942 -> 0.9729 | 340 | 9 px | 0.978 |
| thorgar | 256x369 | 1280x1845 | 0.5021 -> 0.5021 | 0.9941 -> 0.9724 | 340 | 9 px | 0.992 |

- 8 px payı aynı kare boyunda sağlamak için figür sayfada %4-6 küçük çizildi; bodyHeight buna göre
  indirildi. Oyundaki boy ve ayak noktası aynı (ölçülen dış kutu farkı en çok 1 px, 360 birimde).
- Sarya originX değişimi: kare içindeki figür ortalandı (eski uçan kuş artık yok), gövdeye göre nokta aynı.

## KTX2
Yerelde basisu yok. 4 sayfanın KTX tablo kaydı ve eski ktx2 dosyaları kaldırıldı; oyun webp yüklüyor.
KIRP kayıtları yeni karelerden yeniden hesaplandı. Bellek: sayfa başına ktx2 kazancı yok (kırpma kalıyor).
KTX2 yeniden üretilecekse bu yeni webp'ler önce kaynak-gorseller dalına konmalı (eskisi üretilmesin).

## Kare kare göz kontrolü
Giden kusurlar: Sarya mor/pembe kuş, kopuk yay; Thorgar turuncu blok; Aldric elin altındaki bulanık şerit
ve mor saçak. Sarya'da kuzgun omuzda, yay ve kiriş tek parça.

Videonun kendisinde olan, kesimle giderilemeyen kusurlar (p10 videosunda da aynen var):
- Velmora: asa yatık karelerde (yaklaşık 5-19) pelerinin sol yanında dikey ek izi ve asanın yanında
  basamaklı mavi/kahve şerit.
- Aldric: kılıç kalkık karelerde kabzanın çevresinde koyu kırmızı kutu, namluda ikinci (gölge) kenar;
  birkaç karede kemer altında küçük bulanık leke.
Bunlar istenirse videoların yeniden üretilmesi gerekir.

Oyunda yükleme denemesi (Edge, headless): 4 sayfa da 24 kare, sayfa hatası yok (oyunda.png).
Zafer ekranının kendisi oynanarak açılmadı.

## Mühür basma
assets/efx_muhur_basma.webp: 1536x1024, kare 256x256, 6 sütun x 4 satır, 24 kare, 15 fps (1,6 sn, döngüsüz).
Videonun ilk 1,6 sn'si (kalanı durağan). Son karede mühür 156x156 px, kare ortasında. Koda bağlanmadı.
Kontak: muhur_kontak.jpg.

Kontak sayfaları: once_sonra_<kahraman>.jpg
