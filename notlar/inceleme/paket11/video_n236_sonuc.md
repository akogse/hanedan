# N236 — 5 dönüş videosu (h01d h02d h03d h10d h13d) sonucu — kol-video
Ham: `paket11c1-gelen:.../gelen/video/harita0X_donus.mp4` (1536x1024, 30 fps, 240 kare). Başlangıç karesi+maske: `kol-donus:teslim/video_<ad>.zip` (video 0. kare = zip karesi, fark 0,0). Birleştirme+kodlama Actions run 51133931809. `kol-donus` dalı kol-video'ya MERGE edildi (ea69456e; sw.js çakışması HEAD'le çözüldü, index.html yeniden derlendi) — dönüş TABLO girdileri için.

| | s1d (bölüm 3) | s2d (bölüm 4) | s3d (bölüm 7) | s10d (bölüm 20) | s13d (bölüm 27) |
|---|---|---|---|---|---|
| kayma maks px / aşan kare | 0,0 / 0 | 0,001 / 0 | 0,001 / 0 | 0,001 / 0 | 0,0 / 0 |
| hareketli maske | %28,0 | %30,3 | %18,3 | %29,4 | %26,1 |
| dikiş p99 (kaynak) / tipik ardışık | 0,0 / 0,14 | 0,04 / 3,63 | 0,10 / 2,31 | 0,06 / 2,58 | 0,0 / 0,81 |
| bükme (video_bukme, serbest alansız) | GEÇTİ, ihlal %0, maks 0,36 px | GEÇTİ, %0, 0,79 | GEÇTİ, %0, 0,40 | GEÇTİ, %0, 0,34 | GEÇTİ, %0, 0,10 |
| boyut oyun crf23 / H.264 crf26 / H.265 crf28 / AV1 crf34 (MB) | 0,41/0,33/0,23/1,05 | 1,66/1,07/0,60/1,48 | 0,61/0,45/0,35/1,47 | 1,21/0,80/0,45/1,61 | 0,63/0,51/0,40/1,83 |
| oyun içi kare süresi açık/kapalı/açık (ms, 844x390) | 13,32/13,28/13,30 | 13,28/13,30/13,32 | 13,32/13,29/13,32 | 13,31/13,29/13,29 | 13,36/13,35/13,35 |
| pageerror / HATA paneli | 0 / boş | 0 / boş | 0 / boş | 0 / boş | 0 / boş |
| durağan (alfa<3) video açık-kapalı | 1 px >1/255 (maks 2) | 1 px (2) | 0 px (1) | 0 px (1) | 0 px (1) |
| dikiş oyun içi son→ilk (ort/p99) / ardışık | 0,08/2 / 0,0 | 0,68/6 / 0,002 | 0,15/3 / 0,001 | 0,86/7 / 0,002 | 0,37/4 / 0,001 |
| durum | **bekliyor: resim bağlanmadı** | **bekliyor: resim bağlanmadı** | **bekliyor: s3d resmi bağlı değil** | **bekliyor: resim bağlanmadı** | **bekliyor: resim bağlanmadı** |

## Neden bağlanmadı
kol-donus'taki `tablo_stage{1,2,10,13}_donus_yeni.webp` (DENEME) videonun başlangıç karesinden (onaylı resim) FARKLI görüntü: ortalama fark 26,0 / 33,6 / 56,5 / 47,3 (görselde farklı üretim; ay/ışık/kompozisyon farklı). Eski resme yeni video koymak yanlış olur → `TABLO_VIDEO`/`canli/` DEĞİŞMEDİ. s3d resmi zaten bağlı değil (kol-donus notu). Ölçümler onaylı başlangıç karesi + video + maske route ile verilerek yapıldı (TABLO_VIDEO anahtarı çalışma anında eklendi); yuva/yol geometrisi oyundaki eski resme göre, yalnız video/kare süresi/dikiş/hata sayıldı.
## Notlar
- s2d: `yagmurYok:true` oyunda var (kod yağmuru kapalı); resimde boyalı yağmur videoda hareketlenir — çift yağmur kontrolü kareyle gözlenmedi, yalnız bayrak doğrulandı.
- Bükme: serbest alan işaretlemeye gerek kalmadı (ihlal hücresi yok); eşik 0,9 px elle seçili, sis kayayı örtüp kenarı kaydırmazsa küçük kalabilir.
- Dikiş: H.264 anahtar kare sıçraması en çok s10d (ort 0,86, p99 7) / s2d.
- Kare süresi başsız Chrome ~75 Hz'de; telefonda kanıtlanmadı. 1:1 göz testi yapılmadı (sayısal ölçü); kareler `*/ekran/*.jpg`.
