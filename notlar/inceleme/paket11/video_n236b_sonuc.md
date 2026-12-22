# N236b/N240 — video bağlama (tam boyalı + dönüş) — kol-video
kol-metin a1525ec2 ve kol-donus merge edildi. Hizalama (yeniden ölçüm):
- `tablo_stage{2,3,4,10,13,14,16}_tam_boyali.webp` (3072x2048 = 1920x1280 mantıksal): TÜM resim, videonun 1536x1024 karesinin 1,25x büyütülmüşü (orta kesit DEĞİL): resize farkı 1,8–2,4, ECC kayma/ölçek 1,0/0. Video+maske tüm G alanını kaplar (mevcut ex/ey yolu).
- Dönüş `tablo_stage{1,2,10,13}_donus_yeni.webp` (3072x1638 = 1920x1024): önceki 26–56 farkı YANLIŞ karşılaştırmaydı (tüm resim 1536x1024'e sıkıştırılmıştı). SIFT: kare→resim ölçek 1,25, ofset (0,-128) (1273-1500 inlier). Geçerli satırlarda fark 2,3 (s1d) / 3,2 (s2d) / 3,7 (s10d) / 4,6 (s13d), düşük frekans (renk) farkı ≤1,3 → aynı görüntü, ay/üst gökyüzü yakınlaşmayla kırpılmış (üst %10 ve alt %10 resimde yok). Bağlama: `TABLO.vOy=-128` (oyun.js: video boyutu vw/1,5, y = G.y+vOy*k), oyun maskesinin kırpılan satırları alfa=0.
- Yeni maskeler (kol-metin teslim zip) kullanıldı: s3t/s4t/s10t/s13t hareketli alan %64–72 → %20–31; Actions yeniden kodladı. s2t maskesi değişmemiş.
## Tablo (oyun içi 844x390, bağlı, route yok; kare süresi açık/kapalı/açık ms; durağan alfa<3 piksellerde açık-kapalı >1/255 sayısı; son→ilk kare ort farkı / ardışık)
| harita | video+maske | kare ms | durağan >1/255 (maks) | dikiş | pageerror/HATA | boyut oyun/crf26/H.265/AV1 MB |
|---|---|---|---|---|---|---|
| s2t | bağlandı | 13,32/13,30/13,32 | 3 (2) | 0,87/0,15 | 0/boş | 1,27/0,95/0,80/2,00 |
| s3t | bağlandı | 13,30/13,32/13,31 | 38 (3) | 0,33/0,005 | 0/boş | 0,76/0,57/0,48/1,93 |
| s4t | bağlandı | 13,31/13,29/13,32 | 1 (2) | 0,50/0,004 | 0/boş | 1,24/0,85/0,78/2,25 |
| s10t | bağlandı | 13,31/13,29/13,31 | 53 (3) | 0,32/0,004 | 0/boş | 0,71/0,55/0,39/1,63 |
| s13t | bağlandı | 13,30/13,30/13,32 | 1 (2) | 0,39/0,04 | 0/boş | 0,78/0,59/0,43/1,62 |
| s14t | bağlandı | 13,30/13,31/13,28 | 5 (2) | 0,40/0,0 | 0/boş | 0,68/0,51/0,36/1,70 |
| s16t | bağlandı | 13,31/13,29/13,28 | 1 (2) | 0,12/0,0 | 0/boş | 0,47/0,35/0,26/1,19 |
| s1d | bağlandı (vOy) | 13,31/13,32/13,28 | 3 (2) | 0,09/0,006 | 0/boş | 0,41/0,33/0,23/1,05 |
| s2d | bağlandı (vOy) | 13,31/13,31/13,32 | 5 (3) | 0,74/0,002 | 0/boş | 1,66/1,07/0,60/1,48 |
| s10d | bağlandı (vOy) | 13,31/13,29/13,31 | 4 (2) | 0,90/0,002 | 0/boş | 1,21/0,80/0,45/1,61 |
| s13d | bağlandı (vOy) | 13,29/13,29/13,29 | 6 (2) | 0,37/0,006 | 0/boş | 0,63/0,51/0,40/1,83 |
| s3d | bekliyor: s3d resmi bağlı değil | | | | | |
| s12d, s1t | önceki raporda | | | | | |
Bükme: s14t GEÇMEDİ-sınırda: 1 kutu (432,864,96,48) 1,18 px = buz kütleleri/dalga (kenar-medyan 0,51); s16t 2 kutu (1056,144,96,96) 1,29 px ve (1200,144,48,96) 1,0 px kemik kemer üstündeki mor sis (kenar-medyan 0,21 / 0,67): kemer kenarı 0,67 px kayıyor olabilir, gözle karar gerek (kaplama `bukme/bukme_s14t.jpg`, `bukme_s16t.jpg`). Dönüşler 5/5 GEÇTİ (ihlal 0).
## Sınırlar
- s16 sancak dalgası: video varken tabloCanlandir (kod efektleri) çağrılmaz (oyun.js: video 'created' → efektler kapalı yolu); çift efekt kareyle ayrıca doğrulanmadı. Karelerde plakalar çevresinde küçük siyah kuş benzeri işaretler var (s10d, s12d, s16t): kaynak (video/kod) doğrulanmadı.
- Başsız Chrome ~75 Hz; telefon ölçümü yok. Dikiş son→ilk fark H.264 anahtar kare sıçraması; ort ≤0,9/255.
- s14t/s16t bükme eşiği 0,9 px elle; 1:1 göz testi yapılmadı.
- Dönüşlerde üst/alt %10 video karesi görünmez (resimde yok); maske o satırlarda sıfırlandı.
- Aynı anda iki Actions koşusu (fa7422a5 ve cae87037) `video-kodlandi`yi birbirinin üstüne yazabilir; çıktılar zaten repoda.
