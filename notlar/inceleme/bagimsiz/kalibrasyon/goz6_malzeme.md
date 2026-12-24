# Malzeme ve yazı denetimi: kal_t2/14 ve /15

Ekranlar 2796x1290. 1:1 görünüm ve 2x-5x kırpıklarla bakıldı (kirp.py).
14 = a.png (Hazinedar mağazası) + b.png (Zafer). 15 = a.png (mağaza).

Genel hüküm: çerçeveler, sancaklar, kartlar, yıldızlar ve madalyonlar birinci sınıf boyalı sanat.
Onların içine oturan yüzeyler ve yazıların çoğu ise arayüz kodu gibi duruyor. İki ayrı el hissediliyor.
Türün iyilerinde (Royal Match, Rise of Kingdoms, Empires & Puzzles) düğme yüzü de en az çerçevesi kadar hacimlidir.

Ölçüt referansı ekranın içinde zaten var: kart rakamları (600, 1.400, 11) ve 999.999. Kabartmalı altın, üstten ışık, ince koyu kenar.
Diğer yazılar buna çekilmeli.

Karar anahtarı: GEÇER / ZAYIF / KALDI.

## 14/a ve 15/a: mağaza (ortak öğeler)

### Malzeme
| Öğe | Karar | Not ve düzeltme |
|---|---|---|
| Pencere çerçevesi, köşeler | GEÇER | Metal, pah, mücevher tam. |
| Başlık sancağı, taç | GEÇER | Kadife kıvrımı ve altın iyi. |
| Kapatma madalyonu (çapraz kılıç) | GEÇER (malzeme) | Hacimli. |
| Pencere iç zemini | ZAYIF | Neredeyse düz lacivert. Çerçeve dibine iç gölge gerekli. |
| Sekme "Hazine" | KALDI | Sütunlu altın kenar hacimli, yüz düz mavi dolgu. Üst parlama, alt koyulaşma, kenar iç gölgesi ekle. |
| Sekme "Ayrıcalıklar" | KALDI | Düz koyu lacivert, boş bir delik gibi. Seçili/seçisiz farkı yalnız renk. Seçisiz basık ve mat, seçili kabarık ve ışıklı olmalı. |
| Portre çerçevesi | KALDI | Tek düz sarı çizgi (vektör kenarlık). Süslü pencerenin yanında taslak gibi. Boyalı pahlı çerçeve gerekli. |
| Teklif şeridi çerçevesi | KALDI | Aynı düz çizgi. Zemin düz. |
| Fiyat düğmeleri (5 adet) | ZAYIF | Kenar iyi, mavi yüz düz. Satın alma ekranın ana eylemi ama sekmeyle aynı kalıp. |
| Ürün kartları, madalya halkaları, ürün çizimleri | GEÇER | Ekranın en iyisi. |
| Miktar yuvaları | GEÇER | Oyulmuş his var. |
| Yüzde kurdeleleri | GEÇER | Kumaş ve altın kenar iyi. |
| HUD plakaları (isim, hazine, elmas, yıldız) | GEÇER | Boyalı metal. |
| HUD "Güç 3.360" hapı | KALDI | Düz koyu hap ve ince çizgi. Komşu plakayla ilgisiz. |
| HUD "+" düğmesi | KALDI | Düz mavi daire, font artısı. En belirgin yer tutucu görünümü. |

### Yazı
| Rol | Karar | Not |
|---|---|---|
| Pencere başlığı "KRALİYET HAZİNEDARI" | ZAYIF | Düz hardal dolgu, hafif gölge. Kabartma ve ışık yok, taç altında küçük ve sönük. |
| Sekme yazıları | KALDI | Düz krem ve kalın siyah-kahve kontur. Yapıştırma etiket. |
| Fiyatlar | KALDI | Rakam altın, "₺" düz beyaz. Tek kelimede iki malzeme, beşinde de. Kontur ağır. |
| "BAŞLANGIÇ PAKETİ" | 14 ZAYIF / 15 daha iyi | 14 düz soluk sarı. 15'te altın geçişli. |
| Teklif gövdesi | 14 KALDI / 15 ZAYIF | Aşağıda. |
| "Tek seferlik" | KALDI | Düz somon rengi, plakasız, mühür veya şerit yok. Palete yabancı. |
| "EN ÇOK SEÇİLEN" | KALDI | Düz soluk sarı, zeminde sahipsiz. Küçük şerit veya iki yana filigran gerekli. Hangi karta ait olduğu da belli değil. |
| "HAZİNEDAR CORVİN" | ZAYIF | Düz sarı. İsimlik plakası yok. |
| Alıntı | ZAYIF | Düz krem italik. Gövde için sade olabilir ama parşömen veya ayraç ister. |
| "Demo: örnek fiyatlar" | KALDI | Gri-mavi düz, web dipnotu gibi. Yayında kaldırılmalı. |
| Kart rakamları | GEÇER | Referans kalite. |
| "+%17 / 33 / 46" | ZAYIF | "%NN" kabartma altın, "+" düz beyaz. Aynı hata ₺'deki gibi. |
| HUD "999.999", "20 Mn", "96" | GEÇER | Kabartmalı. Karartma altında sönük, bu beklenen. |
| HUD "KUZEYHAN", "Güç 3.360" | ZAYIF | Düz bej, plakaya gömülü değil. |

### 14 ile 15 farkı (teklif şeridi)
- 14: metin "1.500 elmas + 1.000 / hazine." diye kötü kırılıyor, tek kelime alta düşmüş.
- 15: satır kırılımı düzelmiş, altın geçiş gelmiş. Ancak gövde artık başlıkla aynı malzeme ve renkte, hiyerarşi zayıfladı. Gövde krem-mürekkep, başlık altın kalmalı.
- 15: "+ 1.000 hazine" satırının "+" işareti sandık sanatındaki mücevherli halkaya biniyor. 14'te de metin süsün dibinde. Metin sütunu 30-40 px sağa alınmalı veya sanat soldurulmalı.

## 14/b: zafer

### Malzeme
| Öğe | Karar | Not |
|---|---|---|
| Arma, kılıçlar, defne, kurdele | GEÇER | Çok iyi. |
| Pencere çerçevesi | GEÇER | Zemin yine düz lacivert. |
| Kazanılan yıldızlar (3) | GEÇER | Fasetli metal. |
| Boş yıldızlar (2) | ZAYIF | Oyuk iyi, içteki soluk ikonlar hayalet gibi, okunmuyor. |
| Ödül kartı ve sandık | GEÇER | |
| Komutan madalyonu | KALDI | Portre daireyi doldurmuyor. Sağda düz gri-kahve dolgu alanı görünüyor, açık hata. |
| XP çubuğu | KALDI | Çerçeve güzel. Dolgu keskin köşeli, çizgili düz dikdörtgen. Boş yuva siyah düz blok. Yuvarlak uç, cam parlaması, iç gölge gerekli. |
| "Tekrar", "Harita" | KALDI | Yüz düz koyu lacivert, devre dışı gibi. |
| "Hediye x3" | ZAYIF | Düz mavi yüz. Oynat üçgeni küçük ve ince, ikon olarak okunmuyor. Harita ile kenarları birbirine değiyor/biniyor. |
| "SONRAKİ" | GEÇER | Kırmızı mine, metal, kılıçlar. Diğer üçü bu seviyeye gelmeli (daha sade olabilir). |

### Yazı
| Rol | Karar | Not |
|---|---|---|
| "ZAFER" | KALDI | Ekranın en büyük anı, küçük düz krem yazı ve koyu kontur. Kurdele kavisini izleyen, büyük, kabartma altın özel lettering olmalı. |
| "Kalan kale canı: %100" | ZAYIF | Düz bej, yıldızlara sıkışık. |
| "TEKRAR OYNAMA ÖDÜLÜ" | KALDI | Düz sarı. "T" sol altın çerçevenin üstüne taşıyor, pencereye sığmıyor. |
| "11" | GEÇER | |
| "Hazine" | ZAYIF | Düz krem, etiketsiz. |
| "Aldric" | ZAYIF | Düz sarı. |
| "+30 DENEYİM" | KALDI | Düz bebek mavisi, palete ve malzemeye yabancı. |
| "SEVİYE 2!" | KALDI | Düz sarı. Madalyon ile çubuk arasına sıkışmış, ikisine de değiyor. Seviye atlama kutlaması gibi durmuyor. |
| "Tekrar / Harita / Hediye x3" | KALDI | Aynı krem ve kalın koyu kontur kalıbı. |
| "SONRAKİ" | ZAYIF | Düz krem, kırmızı mineye işlenmemiş. |

## Kapsam dışı ama engelleyici
14/b şövalyesinde bel-bacak hizasında haç biçimli bulanık leke var (kılıç alt parçası silinmiş gibi). Görsel hatası, yayından önce düzeltilmeli.

## Öncelik
1. Ortak düğme yüzü: hacimli mine/cam (seçili, seçisiz, basılı halleri), sekme, fiyat ve zafer düğmelerinde.
2. Tek yazı sistemi: başlık kabartma altın, düğme üstten ışıklı krem ve ince malzeme renginde kenar, gövde konturuz krem.
3. ZAFER ve SEVİYE 2! için özel lettering.
4. XP dolgusu, madalyon portresi, düz çizgi çerçeveler.
5. HUD "+" ve "Güç" hapı.
