# N249 rapor: sık yuvada kule görünümü ve dokunma (gerçek oyun, headless Chrome)

Düzen: h14d v1 resmi (12 plaka, 21:9 tuvale göre ölçüldü: dünya=(px*2.2326-288, py*2.1918-432)) ve kroki spec yuvaları (11, yuva dikey aralığı 132-144). Oyun: bölüm 28 (h14 dönüş), TABLO yuvaları bellekte değiştirildi, arka plan ESKİ resim. Her yuvaya seviye 3 kule (en uzun sprite: fırtına/simyacı 372 birim; rün 280 ama geniş), 844x390 ve 667x375, gerçek fare tıklaması.
Metrikler: görünen = kulenin opak pikselinin ön kuleler tarafından örtülmeyen oranı; piksel doğru = görünen piksele dokunulunca hitTower o kuleyi döndürüyor; plaka/tepe/gövde = gerçek tıklama sonucu ("tepe" yalnız HUD bandı dışındaki geçerli tıklamalar; "gövde" ve "tepe" sayımı: seçilen = o pikselde GÖRÜNEN kule).

## Kök neden
`hitTower` sabit kutu (±80 x, y-172..y+70) ve `findIndex` (ilk dizin kazanır). 372 birimlik kulenin üst yarısı hiç dokunulmaz (~%30 görünen piksel boşa), komşu kutular çakışınca düşük dizinli (üstteki) kule alttakinin dokunuşunu çalar (görünen piksellerin %20-25'i yanlış kuleye gider). Dikey aralık 126-160 iken alt kule üsttekinin %45-53'ünü örter (en kötü %33).
Düzeltme (kaynak/oyun.js hitTower): bölge resim boyuna göre (yarı en 0,46*genişlik, en çok 105; tepeden %6 aşağıdan plaka altına +70), adaylar arasından EN ÖNDEKİ (en büyük y) seçilir = ekranda üstte çizilen. Çizim derinliği zaten y-sıralı; kule öne alma gerekmedi.
Bilinen ödünleşim: plaka merkezine dokunuş, o noktada başka kulenin gövdesi görünüyorsa ÖNDEKİ kuleyi seçer (görünen=seçilen 12/12, "yuvanın kulesi" 7/12). Sıkı sütunda üst kulenin tabanı zaten alt kulenin başının arkasında kalır.

## Ölçü tablosu (ÖNCE = eski hitTower, SONRA = yeni)
| düzen | önce/sonra | görünen ort/min | piksel doğru/yanlış/yok | yuva (plaka) | tepe (geçerli) görünen-doğru | gövde görünen-doğru |
|---|---|---|---|---|---|---|
| 667x375_kroki_alch | ÖNCE | 0.75/0.47 | 0.48/0.23/0.28 | 7/11 | 0/9 | 8/11 |
| 667x375_kroki_alch | SONRA | 0.75/0.47 | 0.88/0.10/0.03 | 4/11 | 8/9 | 10/11 |
| 667x375_kroki_mix | ÖNCE | 0.74/0.33 | 0.54/0.22/0.24 | 7/11 | 1/9 | 8/11 |
| 667x375_kroki_mix | SONRA | 0.74/0.33 | 0.88/0.09/0.03 | 4/11 | 8/9 | 10/11 |
| 667x375_v1_alch | ÖNCE | 0.85/0.53 | 0.50/0.20/0.30 | 12/12 | 0/7 | 7/12 |
| 667x375_v1_alch | SONRA | 0.85/0.53 | 0.92/0.06/0.02 | 7/12 | 6/7 | 11/12 |
| 667x375_v1_mix | ÖNCE | 0.89/0.52 | 0.58/0.13/0.29 | 12/12 | 1/7 | 9/12 |
| 667x375_v1_mix | SONRA | 0.89/0.52 | 0.91/0.06/0.03 | 7/12 | 6/7 | 10/12 |
| 844x390_kroki_alch | ÖNCE | 0.75/0.47 | 0.48/0.23/0.28 | 7/11 | 0/9 | 8/11 |
| 844x390_kroki_alch | SONRA | 0.75/0.47 | 0.88/0.10/0.03 | 4/11 | 8/9 | 10/11 |
| 844x390_kroki_mix | ÖNCE | 0.74/0.33 | 0.54/0.22/0.24 | 7/11 | 1/9 | 8/11 |
| 844x390_kroki_mix | SONRA | 0.74/0.33 | 0.88/0.09/0.03 | 4/11 | 8/9 | 10/11 |
| 844x390_kroki_rune | ÖNCE | 0.86/0.66 | 0.76/0.11/0.12 | 7/11 | 0/10 | 9/11 |
| 844x390_kroki_rune | SONRA | 0.86/0.66 | 0.81/0.15/0.05 | 6/11 | 10/10 | 9/11 |
| 844x390_kroki_storm | ÖNCE | 0.73/0.41 | 0.47/0.25/0.28 | 7/11 | 0/9 | 7/11 |
| 844x390_kroki_storm | SONRA | 0.73/0.41 | 0.90/0.06/0.03 | 4/11 | 8/9 | 11/11 |
| 844x390_v1_alch | ÖNCE | 0.85/0.53 | 0.50/0.20/0.30 | 12/12 | 0/7 | 7/12 |
| 844x390_v1_alch | SONRA | 0.85/0.53 | 0.92/0.06/0.02 | 7/12 | 6/7 | 11/12 |
| 844x390_v1_mix | ÖNCE | 0.89/0.52 | 0.58/0.13/0.29 | 12/12 | 1/7 | 9/12 |
| 844x390_v1_mix | SONRA | 0.89/0.52 | 0.91/0.06/0.03 | 7/12 | 6/7 | 10/12 |
| 844x390_v1_rune | ÖNCE | 0.93/0.74 | 0.81/0.08/0.11 | 12/12 | 0/8 | 11/12 |
| 844x390_v1_rune | SONRA | 0.93/0.74 | 0.86/0.09/0.04 | 8/12 | 8/8 | 11/12 |
| 844x390_v1_storm | ÖNCE | 0.83/0.50 | 0.49/0.19/0.31 | 12/12 | 0/7 | 7/12 |
| 844x390_v1_storm | SONRA | 0.83/0.50 | 0.93/0.04/0.04 | 7/12 | 7/7 | 11/12 |

Görünen ölçüsü kod değişikliğinden bağımsızdır (aynı düzen). Menü (seçim): 4 düğme, yarıçap ~333 birim; komşu kuleyle her seçimde 2-4 kule kesişir (menü derinliği 6000, üstte; düğme dışına dokunma menüyü kapatıp altındaki kuleyi seçer: tap()). Menzil halkası derinliği -500, harita resmi -1020: halka haritanın üstünde ama tüm kulelerin ALTINDA, komşu kuleyi örtmez. Kulede kalıcı seviye rozeti yok (yalnız menü pips ve seviye atlama efekti).
Ek bulgu: kule tepesi dünya üstüne taşıyor (yuva y < 294 birim): v1'de 3 kule, kroki #5; HUD bandı (üst ~60 px) altındaki tepeler tıklanamaz.

## Kural önerisi (dikey komşu)
Düzeltmeden SONRA üst kulenin görünen oranı / doğru dokunma (aynı x): dy=126: %44-49 / %68-75; 150: %49-52 / %77-81; 180: %58-60 / %82-84; 225: %66 / %85; dx=60'ta dy=126 yeter. SERT (assert): |dx|<60 ise |dy| >= 150-24*|dx|/60. UYARI (önerilen): |dx|<80 ise |dy| >= 180-54*|dx|/80. Oyundaki 34 onaylı TABLO SERT'ten geçer; kol-harita bekleyen tasarımlarının çoğu 132'de kalıyor (ihlal_listesi.md). Yama: yuva_kule_assert.patch (harita_paket.py, kol-harita e95fd0c1 üstüne temiz uygulanır).
