# Video boyut tablosu (N228)
Ayrıntı: `paket11/video_s2t_sonuc.md` bölüm 2. Actions `.github/workflows/video_kodla.yml` (dal `video-tetik` push / workflow_dispatch; çıktı `video-kodlandi`). Yerel eşdeğer: `ffmpeg -framerate 30 -i kare/k_%04d.png -an -c:v libx264 -preset slow -crf 26 -profile:v high -pix_fmt yuv420p -movflags +faststart out.mp4` (kare dizisi: `video_birlestir.py ... --kare-dizini kare`).
| varyant | s2t MB | s1t MB |
|---|---|---|
| H.264 crf24/26/28 | 1,21/0,95/0,71 | 1,05/0,81/0,54 |
| H.265 crf26/28/30 | 1,04/0,80/0,61 | 0,63/0,50/0,39 |
| AV1 crf34/40 | 2,00/1,46 | 1,51/1,17 |
| araç H.264 (oyunda) | 1,27 | 1,16 |

## N232: 5 video (Actions run 51125231314, `video-tetik` -> `video-kodlandi`; yalniz H.264 crf26 / H.265 crf28 / AV1 crf34 + arac crf23)
| varyant (MB) | s3t | s4t | s10t | s12d (1916x1278) | s13t |
|---|---|---|---|---|---|
| araç H.264 crf23 (oyunda) | 0,82 | 1,56 | 0,95 | 2,38 | 1,16 |
| H.264 crf26 | 0,61 | 1,05 | 0,68 | 1,72 | 0,83 |
| H.265 crf28 | 0,51 | 1,00 | 0,45 | 1,07 | 0,52 |
| AV1 crf34 | 1,98 | 2,48 | 1,63 | 2,14 | 1,67 |
Hepsi <=3 MB. crf24/28/H.265 26-30 bu 5 videoda kosulmadi (zaman). s12d en buyuk (2,38 MB, tek biçimde mp4 H.264 korunursa bile sınır içi).


## N236: dönüş videoları (Actions run 51133931809; araç crf23 / H.264 crf26 / H.265 crf28 / AV1 crf34, MB)
| s1d | s2d | s3d | s10d | s13d |
|---|---|---|---|---|
| 0,41/0,33/0,23/1,05 | 1,66/1,07/0,60/1,48 | 0,61/0,45/0,35/1,47 | 1,21/0,80/0,45/1,61 | 0,63/0,51/0,40/1,83 |
Hepsi <=3 MB.
