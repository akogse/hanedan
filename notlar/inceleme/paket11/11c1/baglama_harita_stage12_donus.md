# Bağlama raporu: harita_stage12_donus

Gelen: tablo_stage12_donus_yeni.png, kaynak [1536, 1024], kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0 (kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok)

- Yol ekseni sapması (dünya birimi): {'medyan': 9.38, 'p90': 17.93, 'azami': 27.38, 'n': 87} (tolerans p90 <= 16) -> DIŞINDA
- Plaka merkezi: medyan 7.41, azami 92.99 (tolerans 12); aşan yuvalar [7, 9, 12]; zayıf eşleşme (elle bak) [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20] -> DIŞINDA

## TABLO girdisi

spots: [b(126, 586), b(210, 430), b(258, 178), b(318, 742), b(366, 562), b(606, 130), b(654, 814), b(666, 310), b(786, 502), b(930, 742), b(954, 346), b(1074, 502), b(1074, 886), b(1194, 742), b(1314, 418), b(1434, 742), b(1530, 898), b(1566, 298), b(1590, 466), b(1770, 922)],

yol kontrol noktaları: yalnız örnek sapması > 16 olan yollar yeniden çizilir (elle kontrol; bkz. yol_ornek).

1) TABLO girdisinde spots/paths bu çıktıyla değiştirilir (dönüşe ayrı veri; tam haritanın verisi DEĞİŞMEZ).
2) Yuva/yol oyunlaşma etkisi: python -E araclar/tablo_yerlesim.py --yalniz harita_stage12_donus (aralık/menzil kuralları) ve python -E araclar/n179_ankraj.py --yaz (kale ankrajı).
3) Bot denge koşusu: bu dönüşü kullanan bölümlerde python -u araclar/bot32.py <bölümler> (ilk zaferde durur; önceki sonuçla kıyas) + --orta; yuva ±12 birimden fazla kaydıysa menzil/kapsama değişir.
4) python -E araclar/gerileme.py --sec t_kapi_yol,harita_denetim sonra harita_denetim.py --mandal (sayı düşer).

## Hedef dosyalar (KIRP/KTX tablosu)

- webp: assets/tablo_stage12_donus.webp
- boyut: [3072, 2048]
- ktxt: tabloda KTXT kaydı yok (webp doğrudan yüklenir)
- kirp: gerekmez (KIRP yalnız animasyon sayfaları içindir)
- kucuk: assets/harita_stage12_donus_kucuk.webp 640x360 (yeni görselden 16:9 merkez kırpık; menü/brifing önizlemesi)
