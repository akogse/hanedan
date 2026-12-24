# N232 — 5 video (h03/h04/h10/h12d/h13) sonucu — kol-video
Ham videolar: `origin/paket11c1-gelen:notlar/inceleme/paket11/gelen/video/` (ilk fetch'te dal eskiydi; `git fetch origin paket11c1-gelen` sonrası geldi). Başlangıç karesi + maske: `teslim/video_<ad>.zip` (başlangıç karesi = videonun 0. karesi, fark 0,0). Birleştirme+kodlama Actions'ta (yerelde ffmpeg yok): run 51125231314; çıktılar `<ad>_video/cikti/`.

## Harita başı tablo
| | s3t (h03, bölüm 5) | s4t (h04, bölüm 6) | s10t (h10, bölüm 18) | s12d (h12 dönüş, bölüm 24) | s13t (h13, bölüm 25) |
|---|---|---|---|---|---|
| birleştirme kayma (maks px) / zoom | 0,0 / yok | 0,0 / yok | 0,0 / yok | 0,003 / yok | 0,0 / yok |
| hareketli / durağan maske | %64,3 / %35,8 | %68,7 / %31,6 | %71,8 / %28,6 | %41,5 / %58,5 | %70,0 / %30,5 |
| durağan çıktı sapması (birleşik) | 0 | 0 | 0 | 0 | 0 |
| dikiş p99 (kaynak, sonra) / tipik ardışık | 0,39 / 2,57 | 0,55 / 5,34 | 0,74 / 0,76 | 1,16 / 4,31 | 0,70 / 2,31 |
| bükme (video_bukme, kutulu) | GEÇTİ (kuzgun+şelale serbest) | GEÇTİ (maks 0,92) | GEÇTİ | GEÇTİ (maks 1,61, tek hücre) | GEÇTİ (maks 1,52) |
| boyut crf23 oyun / crf26 / H.265 / AV1 (MB) | 0,82/0,61/0,51/1,98 | 1,56/1,05/1,00/2,48 | 0,95/0,68/0,45/1,63 | 2,38/1,72/1,07/2,14 | 1,16/0,83/0,52/1,67 |
| oyun içi 844x390 kare süresi açık/kapalı/açık (ms) | 13,29/13,28/13,28 | 13,32/13,30/13,29 | 13,29/13,32/13,32 | 13,29/13,30/13,32 | 13,32/13,29/13,31 |
| pageerror / HATA paneli | 0 / boş | 0 / boş | 0 / boş | 0 / boş | 0 / boş |
| durağan (alfa<3) piksel video açık-kapalı | 12 px >1/255, maks 2 | 21 px, maks 2 | 2 px, maks 2 | 2 px, maks 2 | 2 px, maks 2 |
| dikiş oyun içi son→ilk (ort/p99) vs ardışık | 0,91/6 vs 0,004/0 | 0,86/8 vs 0,016/0 | 0,56/6 vs 0,012/0 | 1,48/9 vs 0,059/2 | 0,43/6 vs 0,02/0 |
| durum | **bekliyor: resim bağlanmadı** | **bekliyor: resim bağlanmadı** | **bekliyor: resim bağlanmadı** | **BAĞLANDI (DENEME)** | **bekliyor: resim bağlanmadı** |

## Bağlama kararı (resim denetimi)
Oyundaki `tablo_stage3/4/10/13_tam.webp` ESKİ resimler (onaylı yeni resimle ortalama fark 51,7 / 61,3 / 49,3 / 43,2; görselde farklı kompozisyon, plakasız). kol-metin ucunda (0758223) yeni resim bağlanmamış → s3t/s4t/s10t/s13t için `canli/`+`TABLO_VIDEO` YAPILMADI (s3t/s4t'nin mevcut eski videolarına dokunulmadı). Ölçümler yeni resim+yeni video+maske tarayıcıda route ile verilerek yapıldı (s10t/s13t için TABLO_VIDEO anahtarı tarayıcıda çalışma anında eklendi); yuva/yol geometrisi eski olduğundan yalnız video/kare süresi/dikiş/hata sayıldı.
s12d: oyundaki `tablo_stage12_donus_genis.webp` ile videonun başlangıç karesi (zip, 1916x1277) ortalama fark 1,5, kayma 0 → bağlandı. Dikkat: `gelen/harita12_donus_genis.png` (1920x1280) ile oyun resmi ve video ~1 px kaymış (ortalama fark 6,8) — doğru taban zip karesidir. 1277 yüksekliği tek olduğundan yuv420p için taban+maske 1916x1278'e ölçeklendi (0,08%; video aynı çerçeveye uydurulur, kayma 0). `canli/tablo_stage12_donus_genis.mp4` + `_maske.png`, `TABLO_VIDEO.stage12_donus_genis`.

## Bükme gözle kontrol (önceki kolun bırakıp gittiği kutular)
Kaplamalar: `bukme/bukme_*.jpg` (+ `*_kutulu.jpg`). Her kutu için ek ölçü: kenar piksellerinde Farneback akışının MEDYANI (kayan kaya = medyan yüksek; geçici kar/duman = medyan ~0).
- s4t (96,624,96,96) 1,69 px: maden bacasının dumanı üstünde; kenar-medyan 0,06 → duman, kaya değil. GEÇTİ.
- s13t 4 kutu (1,05–1,92 px): kabin bacası dumanı, demirhane bacası dumanı/kıvılcım, sağ üst uzak sis, çalılık; kenar-medyan ≤0,15. GEÇTİ.
- s12d %16,8 ihlal: en büyük kutu (432,48,1056,336) 6,65 px = fırtına bulutları + kar tanesi + ufuk sisi (ufuk dağ tepelerinin konumu 4 karede sabit; dikdörtgen akış medyanı 0,06; ufuk kırpımında p90 0,6, maks 4,8 = kar). Kaya/ağaç değil. 15 küçük kutu ≤2,1 px: kenar-medyan ≤0,23 (kar tozu). Kutular serbest işaretlenip yeniden koşuldu: GEÇTİ (kalan 11 yalıtık hücre maks 1,61 px).
- s3t (önceki kol): kuzgun alanı 21,3 px ve şelale 1,8 px serbest; kenar-medyan 0,0 / 0,06.
Sınır: medyan ölçüsü yerel küçük bükmeyi (kutuda kenarın <%50'si) kaçırabilir; o durumda p90 değeri esas (s12d en yüksek 1,56 px, görsel olarak ufuk/kar).

## h03 KUZGUN-BİRİM (G9b) göz testi — yalnız 844x390
`s3t_video/ekran/kuzgun_karsilastirma.jpg` (1:1) ve `kuzgun_olcum.json`. Video: 2 uçan + 3-4 tünemiş (tünemişler resimde sabit) kuzgun, siyah, kanat açıklığı ≈50 px @1536 (=75 dünya birimi), hız ≈42 px/s (=63 birim/sn), kıvrımlı yavaş süzülüş, konum kayanın üst-sağı (dünya y ≈ -165…-75). Oyun KUZGUN düşmanı: sprite 140 birim (kenar sınırı 115x65), bronz-kahve, hız 92 birim/sn, yol boyunca düz akar, y≈230–600. Fark: boyut 1,5x, renk (siyah/bronz), hız 0,7x, konum (üst köşe/yolda). 844x390'da kamera üstü kırptığından videodaki kuzgunlar zaten küçük/silik görünüyor (çoğu HUD arkasında). Karışma: bu çözünürlükte DÜŞÜK; ama aynı siluet dili olduğundan uzun/dikey ekranlarda (üst bölge görünür) ve uçan-düşman dalgası olan bölümde gözle yeniden bakılmalı. Dalga: bölüm 5'te elle 5 kuzgun üretildi (gerçek dalga değil).

## Dürüst sınırlar
- Başsız Chrome ~75 Hz; telefonda aynı kare süresi kanıtlanmadı; H.264 döngü başı anahtar karesi: son→ilk fark ort 0,4–1,5/255 (ardışıktan 25–50x), doku/gürültü kalite sıçraması, yapısal çizgi yok (s12d fark haritası). Çözüm adayı: kısa GOP (-g 30) — denenmedi.
- s12d dikiş en yüksek (ort 1,48, p99 9).
- Kuzgun testi yalnız 844x390.
- s2t: oyundaki tablo_stage2_tam hâlâ eski (fark 49,1) → video bağlanmadı.
- N232 ilk fetch'te `gelen/video` yoktu (dal geç güncellendi); s12d ilk commit'e ekran PNG'leri (~30 MB) girmiş, sonraki commit JPG'ye indirdi (force-push yasak: geçmişte kalır).
