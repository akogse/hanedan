# N387 madde 3-5 (BILGISAYAR, n385-kirmizi)

## 3. Genişlik x1,6

22 haritanın hepsi aynı yoğunlukta (dünya birimi başına 1,067 resim pikseli), yani "en düşük üç" diye bir sıra yok.
Açılışta ekrandaki büyütmesi en yüksek gruptan (0,91) üçü alındı: bölüm 13 (stage7_tam), 17 (stage9_tam), 27 (stage13_donus).
Kareler (932x430 DPR 3, oyun içi, en yakın zoom; resim pikseli = 1,00 cihaz pikseli): `b13_…`, `b17_…`, `b27_…`. Üçünde de resim net.

Yeni ölçü (`tablo_alan_ex_veri`): ekranda bir resim pikseli <= 1,3 cihaz pikseli (932x430 DPR 3 ve 1366x1024 DPR 2; en büyüğü).
Gerekçe: oyun resmi TABLO dikdörtgenine gerer, netliği doku sayısı değil ekrandaki büyütme belirler. Bugünkü en yüksek değer 0,91.

Eklediğim ikinci koşul (kaldırılabilir): resmin yatay ve dikey yoğunluğu %1'den fazla ayrışmasın. Eski "genişlik = (sw+2ex) x 2"
koşulu ex/görsel uyuşmazlığını (gerilme) da yakalıyordu; yalnız 1,3 ölçüsü bunu yakalamaz.
Bu koşul bir gerçek kusur buluyor: **bölüm 24 (stage12_donus) dikeyde %10,9 gerilmiş.** ey 304,5 güncellenmiş, eski `eyb: 127` girdide kalmış.
TABLO'ya dokunmadım (24 zaten yeni resim bekliyor); yeni resim bağlanırken `eyb` silinmeli ya da düzeltilmeli.

Yan gözlem: bölüm 13 karesinde kahramanın ayağının altında yeşil kenarlı koyu bir paralelkenar var; 17 ve 27'deki halkaya benzemiyor. İncelenmedi.

## 4. harita_denetim: 44 bulgu (mandal değişmedi)

Kareler: `harita_denetim_bulgular.jpg` (numaralar tabloyla aynı; `araclar/harita_denetim_kareler.py` üretir). Doku dosyasından kesildi, oyun içi değil.
Yol ölçülerinde kare, ölçütün yol boyunca en kötü penceresidir.

| no | bölüm (tablo) | ölçüt | gözle |
|---|---|---|---|
| 1 | 30 (stage16_tam) | ayna | yanılgı: tekrar eden kemik sütunları, ayna dikişi görünmüyor |
| 2, 44 | 28 (stage14_donus) | ayna, yapıştırma | **gerçek**: haç biçimli yol, dört köşede simetrik kristal, dokusuz boş zemin |
| 41 | 16 (stage8_donus) | yapıştırma | **sınırda, bence gerçek**: ıslak parke üstünde düz açık renk şerit, yapıştırılmış duruyor |
| 3-18 | 5, 7, 10, 12, 15, 17, 18, 20, 21, 23, 24, 26, 27, 29, 30, 31 | dokusuz (16) | yanılgı: yol çizgili/çakıllı boyalı toprak, kenarı belli; çevresindeki ot ve taştan daha sakin. 6 (stage6_donus) ahşap iskele, ölçü yola uymuyor. 3 (stage3_tam) karesi diğerlerinden yumuşak, oyunda bakılmalı |
| 19-40, 42, 43 | kalan 24 yapıştırma | yapıştırma (24) | yanılgı: aynı sebep; kopukluk, dikiş ya da boş şerit görmedim |

Gerçek kusur: 2 harita. Bölüm 28 (bulut kolunun haritası; inceleyen boş zeminini N387 madde 2'de zaten anıyor) ve bölüm 16 (sınırda).
Kontrol kırmızı kalır: yanılgılar mandalı yükseltmeden ancak ölçü yeni boyama üslubuna göre yeniden tanımlanırsa düşer (karar inceleyenin).

## 5. Halef eşlemesi ve birleştirme

Halef eşlemesi aynen duruyor. n368-birlestirme'ye birleştirme YAPILMADI; tam koşu sonucu ve yazan kol yüzünden önce koordinatöre bildirilecek.

## Tam koşu (bae3e711, 25.12 16:41, kilitle)

26 bulgu / 323 kontrol: t_kapi_yol 18, harita_denetim 6, tablo_alan_ex_veri 1 (bölüm 24 gerilmesi), zemin_kucultme_sinirli 1 (bölüm 24).
Diğer 319 kontrol yeşil. Koşu "temiz" değil; kalanların hepsi yukarıda sınıflandırılan bulgular.
