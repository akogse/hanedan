# Video boyut tablosu (N228)
Ayrıntı: `paket11/video_s2t_sonuc.md` bölüm 2. Actions `.github/workflows/video_kodla.yml` (dal `video-tetik` push / workflow_dispatch; çıktı `video-kodlandi`). Yerel eşdeğer: `ffmpeg -framerate 30 -i kare/k_%04d.png -an -c:v libx264 -preset slow -crf 26 -profile:v high -pix_fmt yuv420p -movflags +faststart out.mp4` (kare dizisi: `video_birlestir.py ... --kare-dizini kare`).
| varyant | s2t MB | s1t MB |
|---|---|---|
| H.264 crf24/26/28 | 1,21/0,95/0,71 | 1,05/0,81/0,54 |
| H.265 crf26/28/30 | 1,04/0,80/0,61 | 0,63/0,50/0,39 |
| AV1 crf34/40 | 2,00/1,46 | 1,51/1,17 |
| araç H.264 (oyunda) | 1,27 | 1,16 |
