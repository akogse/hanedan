# Canlı video bağlama notu (N207) — kod DEĞİŞTİRİLMEDİ, yalnız yol haritası

## 1. Videoyu hazırlama (video geldiğinde)
```
python -X utf8 -E araclar/video_birlestir.py video_s12_donus.mp4 \
   notlar/inceleme/paket11/11c1c/gelen/tablo_stage12_donus_yeni4.png notlar/inceleme/paket11/11c1c/video_maske.png \
   canli/tablo_stage12_donus.mp4 --sure 8 --oyun-maske canli/tablo_stage12_donus_maske.png

python -X utf8 -E araclar/video_birlestir.py video_harita01_tam.mp4 \
   notlar/inceleme/paket11/s1t/harita01_tam.png notlar/inceleme/paket11/s1t/video_maske_1536.png \
   canli/tablo_stage1_tam.mp4 --sure 8 --oyun-maske canli/tablo_stage1_tam_maske.png
```
- Çıkış kodu 0 = TAMAM, 3 = UYARI (kamera kaymış / zoom belirtisi / dikiş kapanmadı). `<çıktı>.rapor.json` kare kare ölçüm içerir; **bunu inceleyip kaymış videoyu kullanma** (kayma ≤1,5 px @1536). Kayma yalnız öteleme ise `--stabil`; zoom/paralaks stabilizasyonla düzelmez, videoyu yeniden iste.
- H.264 için **ffmpeg + libx264** gerekir. Bu makinede yalnız Playwright'ın VP9-only ffmpeg'i var (araç onu bulur ama .webm yazar, N167'ye uymaz). Çözüm: libx264'lü ffmpeg olan makinede / Actions'ta (amb_uret.yml deseni: `apt-get install ffmpeg`) aynı komutu çalıştır, ya da `--kare-dizini DIR` ile PNG dizisi al + raporda yazan ffmpeg komutu. Ağ/indirme için kullanıcı izni gerekir.
- Oyunun maske biçimi: RGBA, RGB beyaz, ALFA = hareket (1024 genişlik). `--oyun-maske` bunu üretir (siyah/beyaz maskeden, kenar yumuşatılmış). Dosya adı kuralı: `canli/tablo_<ad>_maske.png`.
- Not: video yalnız resmin ORİJİNAL alanına (1536x1024) oturur; araç çıktıyı resim boyutunda üretir (oyun `setDisplaySize(re, G.h)` ile yerleştirir). En-boy farkı olursa merkez kırpar ve raporlar.

## 2. kaynak/oyun.js'de değişecek satırlar (ana map: `var TABLO_VIDEO`, ~satır 14221)
Anahtar = `TABLO.<img>` değerinden `tablo_` önekinin atılmış hâli; `tabloVideo(TB)` bunu arar (~14232). Yüklemeyi `tabloVideo(...)` + `videoHazirla` + `tv.key` (maske dokusu) halleder; başka kod değişmez.
| Harita | Eklenecek satır | Not |
|---|---|---|
| Bölüm 24 `TABLO.harita_stage12_donus` (img `tablo_stage12_donus`) | `stage12_donus: ["canli/tablo_stage12_donus.mp4", "canli/tablo_stage12_donus_maske.png"],` | Şu an giriş YOK: bu harita kodla canlandırılıyor (`tabloCanlandir`: `TB.canli` ışık/vadi/zemin efektleri). Video gelince `tabloCanlandir` bu harita için çalışmaz (video hata verirse yedek olarak yine devreye girer). |
| `TABLO.harita_stage1_tam` (img `tablo_stage1_tam`) | satır ~14224'teki yorumu (`// N205 DENEME: stage1_tam videosu eski resme aitti, yeni resimle kapalı`) kaldır, yerine `stage1_tam: ["canli/tablo_stage1_tam.mp4", "canli/tablo_stage1_tam_maske.png"],` | Dosya adları aynı kalır: eski (eski resme ait) `canli/tablo_stage1_tam.mp4` (616 KB) ve `_maske.png` (80 KB) YENİ dosyayla ÜZERİNE yazılır; `araclar/kural_envanteri.json` (satır 1519-1520) bu adları zaten bekler, `envanter_eksilmez` kırmızısı kapanır. |
Sonra: `node --check kaynak/oyun.js`, `python3 kaynak/derle.py` (index.html + sw.js), `python3 -m http.server 8765` + Playwright 932x430, HATA panelini de say (pageerror yetmez), bölüm 24 ve 1 videolu ekran görüntüsü, `araclar/gerileme.py --statik`.
- Yeni dosya adı (`tablo_stage12_donus*`) için `araclar/kural_envanteri.json` kilidine ekleme gerekebilir (doğrulanmadı: gerileme çıktısına bak, bilerek ise `--kilitle`).
- Aynı harita için eski `webm` yok; N167: yalnız mp4 listelenir (TABLO_VIDEO tek adres tutar).

## 3. N167 biçimi (ölçülen, canli/*.mp4: 33 dosya, ambiyans hariç 29)
H.264 High profil seviye 4.0, yuv420p, ses yok, faststart (moov önde), 24 fps (tablo/dünya videoları; harita_stage4_canli 30 fps), çözünürlük = resim (tablo_*_tam: 1536x1024), süre 6–9 sn (tablo_*_tam: 7 sn = 168 kare), bit hızı ~0,4–1,0 Mbps (tablo_*_tam), boyut ortanca ≈ 0,6 MB, en büyük 4,1 MB (harita_stage1_canli, tablo_stage4_tam). Araç ham çıktıyı bu biçimde üretir; hedef ≤1,5 MB (`--hedef-kb`), mutlak tavan = mevcut en büyük.

## 4. Bütçe etkisi
- Disk/paket (N174: AAB ≤150 MB hedefi; video başına ~0,5–1,5 MB beklenir): **s12 dönüş: +1 video + 1 maske ≈ +0,6…1,6 MB** (yeni dosya, eskisi yok). **s1 tam: eski 616 KB mp4 + 80 KB maske yerine yenisi → net ≈ −0,1…+0,9 MB**.
- Eski canli kaldırılırsa: bu iki haritanın bağlı eski `harita_stageN_canli` (Rt tablosu) videosu zaten TABLO haritalarında KULLANILMIYOR (`r = ... !TB` koşulu). Kaldırılabilecek ölü ağırlık, bağlama sonrası ayrı kararla: `harita_stage12_canli.mp4/.webm` (300 KB + webm) ve `harita_stage1_canli.mp4` (4,1 MB!) + `.webm`; eski tablo 1'in eski videosu yukarıda üzerine yazılır. Mevcut toplam canli/ (mp4+png) ≈ 27,9 MB, canli/*.webm ≈ 25,3 MB (N167-3: iOS'ta kullanılmaz; paketten çıkarma kararı N174 boyut planına bağlı).
- Çalışma belleği (yalnız o bölüm açıkken; `VIDEO_YAMA` çıkışta dokuyu bırakır): video dokusu 1536x1024x4 ≈ 6,3 MB + maske dokusu 1024x683x4 ≈ 2,8 MB ≈ **9 MB** (tek video nesnesi); `kuyrukla` ile maske bölüm girişinde yüklenir (savaş öncesi `siradakiIndir` önbelleğe alır).
