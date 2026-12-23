# N260/N261/N262 karar tablosu (gerçek oyun kareleri)

B+ = `?bplus=0.8`, C1 = `?c1=1` (kuru ölçekleme, yeni asset yok), E = ayna önizlemesi (yalnız görünüm, gerçek outpaint değil; sayıları B+C1 ile aynı). 5 harita (h09t yalnız 844x390; h07t, h11t, h12t, h14d 3 ekran), h14d = n250 bağlamadaki yuvalarla (v2 plakaları ayrı koşulmadı). Kareler `kareler/<harita>_<ekran>_<seçenek>_{a_acilis,b_dolu,c_okunur,d_dalga0/2/4,e_hud_ust,e_hud_alt}.jpg`.

Madde 1 = açılışta sorunlu yuva sayısı (plaka alt bantta, ekran dışı, kafa üst HUD, düğme altı; karma L3 kule). Madde 2 = yol girişi açılışta bant içinde görünür. Madde 3 = kale alt HUD girdisi px. Boyutlar cihaz px.

| harita | ekran | seçenek | madde 1 | madde 2 | madde 3 px | zoom | kule px | düşman px | boss px | kahraman px | en küçük dokunma alanı px |
|---|---|---|---|---|---|---|---|---|---|---|---|
| h07t | 1050x450 | bplus | 4 | YOK | 0 | 0.7 | 101 | 29 | 52 | 87 | 45 |
| h07t | 1050x450 | bplusc1 | 2 | YOK | 0 | 0.7 | 101 | 29 | 52 | 87 | 37 |
| h07t | 1050x450 | bplusc1e | 2 | YOK | 0 | 0.7 | 101 | 29 | 52 | 87 | 37 |
| h07t | 1050x450 | mevcut | 7 | YOK | 0 | 0.875 | 127 | 36 | 65 | 108 | 45 |
| h07t | 667x375 | bplus | 2 | YOK | 0 | 0.607 | 73 | 21 | 38 | 61 | 38 |
| h07t | 667x375 | bplusc1 | 0 | YOK | 0 | 0.667 | 81 | 23 | 42 | 67 | 31 |
| h07t | 667x375 | bplusc1e | 0 | YOK | 0 | 0.667 | 81 | 23 | 42 | 67 | 31 |
| h07t | 667x375 | mevcut | 4 | YOK | 0 | 0.667 | 81 | 23 | 42 | 67 | 38 |
| h07t | 844x390 | bplus | 4 | YOK | 0 | 0.649 | 81 | 23 | 42 | 69 | 40 |
| h07t | 844x390 | bplusc1 | 0 | YOK | 0 | 0.674 | 85 | 24 | 44 | 72 | 32 |
| h07t | 844x390 | bplusc1e | 0 | YOK | 0 | 0.674 | 85 | 24 | 44 | 72 | 32 |
| h07t | 844x390 | mevcut | 5 | YOK | 0 | 0.811 | 102 | 29 | 53 | 86 | 40 |
| h09t | 844x390 | bplus | 3 | görünür | 0 | 0.649 | 81 | 23 | 42 | 69 | 39 |
| h09t | 844x390 | bplusc1 | 0 | görünür | 0 | 0.682 | 86 | 24 | 44 | 72 | 32 |
| h09t | 844x390 | bplusc1e | 0 | görünür | 0 | 0.682 | 86 | 24 | 44 | 72 | 32 |
| h09t | 844x390 | mevcut | 8 | görünür | 28.5 | 0.811 | 102 | 29 | 53 | 87 | 40 |
| h11t | 1050x450 | bplus | 3 | görünür | 0 | 0.7 | 101 | 29 | 52 | 89 | 45 |
| h11t | 1050x450 | bplusc1 | 0 | görünür | 0 | 0.72 | 104 | 30 | 54 | 91 | 37 |
| h11t | 1050x450 | bplusc1e | 0 | görünür | 0 | 0.72 | 104 | 30 | 54 | 91 | 37 |
| h11t | 1050x450 | mevcut | 5 | görünür | 66.9 | 0.875 | 127 | 36 | 65 | 109 | 45 |
| h11t | 667x375 | bplus | 1 | görünür | 0 | 0.652 | 79 | 22 | 41 | 67 | 38 |
| h11t | 667x375 | bplusc1 | 0 | görünür | 0 | 0.667 | 81 | 23 | 42 | 68 | 31 |
| h11t | 667x375 | bplusc1e | 0 | görünür | 0 | 0.667 | 81 | 23 | 42 | 68 | 31 |
| h11t | 667x375 | mevcut | 2 | görünür | 0 | 0.667 | 81 | 23 | 42 | 68 | 38 |
| h11t | 844x390 | bplus | 0 | görünür | 0 | 0.649 | 81 | 23 | 42 | 69 | 40 |
| h11t | 844x390 | bplusc1 | 0 | görünür | 0 | 0.72 | 90 | 26 | 47 | 76 | 32 |
| h11t | 844x390 | bplusc1e | 0 | görünür | 0 | 0.72 | 90 | 26 | 47 | 77 | 32 |
| h11t | 844x390 | mevcut | 4 | görünür | 32.3 | 0.811 | 102 | 29 | 53 | 86 | 40 |
| h12t | 1050x450 | bplus | 3 | görünür | 0 | 0.875 | 126 | 36 | 65 | 111 | 45 |
| h12t | 1050x450 | bplusc1 | 2 | görünür | 0 | 0.875 | 126 | 36 | 65 | 111 | 37 |
| h12t | 1050x450 | bplusc1e | 2 | görünür | 0 | 0.875 | 126 | 36 | 65 | 110 | 37 |
| h12t | 1050x450 | mevcut | 5 | görünür | 0 | 0.875 | 126 | 36 | 65 | 110 | 45 |
| h12t | 667x375 | bplus | 3 | görünür | 0 | 0.721 | 86 | 25 | 45 | 74 | 38 |
| h12t | 667x375 | bplusc1 | 2 | YOK | 0 | 0.8 | 96 | 28 | 50 | 82 | 31 |
| h12t | 667x375 | bplusc1e | 2 | YOK | 0 | 0.8 | 96 | 28 | 50 | 83 | 31 |
| h12t | 667x375 | mevcut | 3 | YOK | 0 | 0.834 | 100 | 29 | 52 | 86 | 38 |
| h12t | 844x390 | bplus | 2 | görünür | 0 | 0.811 | 101 | 29 | 53 | 87 | 40 |
| h12t | 844x390 | bplusc1 | 3 | görünür | 0 | 0.811 | 101 | 29 | 53 | 87 | 32 |
| h12t | 844x390 | bplusc1e | 3 | görünür | 0 | 0.811 | 101 | 29 | 53 | 88 | 32 |
| h12t | 844x390 | mevcut | 3 | görünür | 0 | 0.854 | 106 | 31 | 55 | 92 | 40 |
| h14d | 1050x450 | bplus | 11 | görünür | 0 | 0.875 | 126 | 36 | 65 | 116 | 46 |
| h14d | 1050x450 | bplusc1 | 5 | görünür | 0 | 0.875 | 126 | 36 | 65 | 111 | 37 |
| h14d | 1050x450 | bplusc1e | 5 | görünür | 0 | 0.875 | 126 | 36 | 65 | 113 | 37 |
| h14d | 1050x450 | mevcut | 6 | görünür | 0 | 0.875 | 126 | 36 | 65 | 110 | 46 |
| h14d | 667x375 | bplus | 5 | görünür | 0 | 0.721 | 86 | 25 | 45 | 74 | 38 |
| h14d | 667x375 | bplusc1 | 5 | YOK | 0 | 0.8 | 96 | 28 | 50 | 83 | 31 |
| h14d | 667x375 | bplusc1e | 5 | YOK | 0 | 0.8 | 96 | 28 | 50 | 82 | 31 |
| h14d | 667x375 | mevcut | 7 | YOK | 0 | 0.781 | 94 | 27 | 49 | 81 | 38 |
| h14d | 844x390 | bplus | 6 | görünür | 0 | 0.811 | 101 | 29 | 53 | 88 | 39 |
| h14d | 844x390 | bplusc1 | 5 | görünür | 0 | 0.811 | 101 | 29 | 53 | 88 | 32 |
| h14d | 844x390 | bplusc1e | 5 | görünür | 0 | 0.811 | 101 | 29 | 53 | 89 | 32 |
| h14d | 844x390 | mevcut | 6 | görünür | 0 | 0.811 | 101 | 29 | 53 | 90 | 39 |

## Özet: madde 1 sorunlu yuva, 5 haritanın ortalaması

| ekran | mevcut | B+ | B+C1 | B+C1+E |
|---|---|---|---|---|
| 844x390 | 5.2 | 3.0 | 1.6 | 1.6 |
| 667x375 | 4.0 | 2.8 | 1.8 | 1.8 |
| 1050x450 | 5.8 | 5.2 | 2.2 | 2.2 |

## Okunurluk (ölçüldü)

- Zoom 0,8 tabanında (B+) kule ort. 73-101 px (mevcut 81-127), düşman 21-29 px (mevcut 23-36), boss 38-53, kahraman 61-87 px. En küçük durumda (667x375 B+) düşman 21 px, boss 38 px: oynanabilir ama can barları ve küçük düşmanlar 1:1 kırpmada incelenmedi (kare `c_okunur`).
- C1 kuru ölçekleme KÖTÜ: üst plakalar küçülür ama rakam metinleri ölçeklenmez, plaka dışına taşar (`e_hud_ust` kareleri); en küçük dokunma alanı 31-37 px (<44). Yeni ince HUD asset'i gerekli.
- Dalga başı kamera: ilk dalgada tur çalışıyor (h09t karesi: kale tarafına süzülme görüldü); ölçüm (kale/giriş piksel) tur sırasında sabit göründü, bu yüzden madde 2/3 için tur ölçümü KESİN değil, kareler `d_dalga*` ile bakılmalı.
- h07t giriş: tüm seçeneklerde açılışta bant içinde görünmüyor (yol girişi uzak). Dalga turu ile görünür kılınması gerek (kare doğrulaması bekliyor).

## Öneri (ölçülen)

1) B+ (zoom tabanı 0,8 + bant ortası/alt hizalı kamera + dalga turu): madde 1 sorunlu yuva sayısını büyük ölçüde düşürüyor (844x390 h09t 8 -> 3, kale girdisi 28,5 -> 0 px; 1050x450 h11t kale 66,9 -> 0), hiç asset istemez. Kalan: kafa/üst çubuk (10-27 px) ve h07t giriş.
2) C1 için kuru ölçekleme bırakılmalı; ince HUD çizilmiş asset'le (üst 70, alt 100, rakam okunur, dokunma alanı ≥44) yeniden yazılmalı. Asset olmadan B+ tek başına en temiz.
3) E: B+ zoom'u yan şerit açıyor (h09t 844x390 sol/sağ ~70 px düz koyu). Ayna önizlemesi şeridi dolduruyor ama dokuları gri/yinelenen; gerçek outpaint (360 dünya birimi/her yan) daha temiz olur, N225 kuralı ile uyumlu.
4) A elendi.

Sınırlar: kare incelemesi yüzeysel (h09t 3 kareye tam bakıldı), diğer hücreler yalnız sayısal ölçüm; madde 4 (menü taşma), 5/9 yapılmadı; boss örtülme ölçülmedi; tek browser/hücre, RAM %49-50 civarı kaldı.