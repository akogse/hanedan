# N228/N230/N231/N232 video bağlama sonucu — kol-video

## Durum (dürüst)
- **s2t (Yanık Değirmen):** video+maske+boyut+oyun içi ölçüm TAMAM, oyuna BAĞLANMADI: oyundaki `tablo_stage2_tam` resmi hâlâ ESKİ (başlangıç karesiyle fark ort. 49) ve yeni resmin yol/yuva/kale geometrisi yok; eski resme yeni video koymak yanlış olurdu. `canli/tablo_stage2_tam.mp4` DEĞİŞMEDİ; çıktılar `s2t_video/cikti/`. Oyun içi ölçüm yeni resim+video+maske tarayıcıda route ile yönlendirilerek yapıldı (yuva daireleri eski geometri: plakalarla örtüşmez, ayrı bağlama işi).
- **s1t (Sınır Karakolu, geniş):** oyuna BAĞLANDI (DENEME): `canli/tablo_stage1_tam_genis.mp4` + `_maske.png`, `TABLO_VIDEO.stage1_tam_genis`; oyun.js'te ex/ey'li geniş tabloda video+maske tüm genişletilmiş alanı kaplar (eskiden yalnız orta alana sığdırılırdı).
- **KALAN (N232, bağlam sınırı): h03 (s3t), h04 (s4t), h10 (s10t), h13 (s13t), h12d (s12d)** için: Actions kodlama (workflow'a ekle), `canli/` + `TABLO_VIDEO` girişi (kol-metin TABLO anahtarlarıyla), oyun içi 844x390 ölçüm (`vs1t_oyun.py` benzeri betik), bükme sonuçlarının göz kontrolü; h03 kuzgun-birim ölçek karşılaştırması (G9b) YAPILMADI. Yalnız bükme ölçümü bu 5 videoda yapıldı (bölüm 5). Videolar ve başlangıç kareleri: `paket11c1-gelen` dalı + `teslim/video_<ad>.zip`.

## 1) Birleştirme (video_birlestir.py, --fps 30 --yumusat 40)
| | s2t | s1t |
|---|---|---|
| kaynak | 1536x1024 30fps 8sn | 1918x1278 30fps 8sn |
| maske | beyaz %72,4 hareketli / %27,6 durağan | %44,4 / %55,7 |
| kayma | 0,0 px (240 karede aşan yok) | 0,0 px |
| durağan piksel farkı video-resim | 0 | 0 |
| zoom/paralaks | yok | yok |
| döngü | ilk=son kare; çıktı 239 kare; dikiş p99 1,96 (tipik 10,2) | dikiş p99 1,12 (tipik 1,14) |
Kaynakta maskenin siyah yeri birebir sabit (zamansal std 0). Yumuşak kenar 40 px (@1536), hareketli tarafa yatar.

## 2) Boyut (Actions `video_kodla.yml`, ubuntu apt ffmpeg; çıktı dalı `video-kodlandi`; tetik `video-tetik` push; `gh` yok)
| varyant | s2t MB | s1t MB |
|---|---|---|
| H.264 crf24 / **26** / 28 | 1,21 / **0,95** / 0,71 | 1,05 / **0,81** / 0,54 |
| araç H.264 (oyunda; crf23, maxrate 2,5M) | 1,27 | 1,16 |
| H.265 crf26 / 28 / 30 | 1,04 / 0,80 / 0,61 | 0,63 / 0,50 / 0,39 |
| AV1 crf34 / 40 | 2,00 / 1,46 | 1,51 / 1,17 |
Hepsi ≤3 MB. Yerel VP9 webm s2t 2,87 MB (yedek). H.265/AV1 kazancı %15–30 ama cihaz desteği değişken; N167 (tek biçim mp4 H.264) korunabilir.

## 3) Oyun içi 844x390 @2x (Chrome, savaş: dalga başlatıldı, düşman yolda)
| ölçü | s2t (route) | s1t (bağlı) |
|---|---|---|
| video oynuyor | evet | evet, geniş alanı kaplıyor |
| pageerror / HATA paneli | 0 / boş | 0 / boş (844x390 ve 1000x430) |
| kare süresi açık/kapalı/açık (ort ms, 300 kare) | 13,32/13,30/13,29 | 13,29/13,31/13,32 |
| durağan bölge (alfa=0) video açık-kapalı farkı (dondurulmuş) | maks 1/255, 2 px / 700 bin | maks 1/255, 32 px / >800 bin |
| döngü dikişi son→ilk kare (ort/p99) | 0,22 / 5 (ardışık 0,03–0,12 / 1–2) | 0,45 / 5 (ardışık 0,04 / 1–2) |
Göz testi 1:1 (kareler `*/ekran/`): yumuşak kenarda çizgi/blok görülmedi. Sınırlar: (a) başsız Chrome vsync-sınırlı (~75 Hz): telefonda aynı olacağı kanıtlanmadı; bellek ≈ s1t video 1918x1278x4 ≈ 9,8 MB + maske 2,8 MB; (b) H.264 döngü başında anahtar kare: dikiş farkı kaynağa göre 2–10 kat ama ort <0,5/255; (c) s2t eski yuva geometrisiyle ölçüldü.

## 4) s1t yan şerit sis (N230)
Kaynakta dış %13 sol/sağ ve üst-alt %10'da hareket enerjisi 0 (merkeze oran sol 0,0004, sağ 0,0002; oyun içi 0,002/0,006/üst 0,0). Hareket soldan %13→%18'de (~96 px) yumuşak başlar, sağda %87'ye söner, üstte y≈%14–18 (~25 px, daha dik). Sert çizgi görülmedi; ama 21:9'da orta sis akarken kenarlar donuk: fark EDİLEBİLİR. **Yan şeritlerde de çok yavaş sürüklenme için yeniden üretim gerekir** (kendi maskemizle yapılmadı).

## 5) Bükme kontrolü (`araclar/video_bukme.py`)
Yöntem: başlangıç karesi ↔ her 8. kare Farneback akışı, yalnız kenar-yoğun 48 px hücrelerde akış p90 zaman-maksimumu ≥0,9 px ve ≥2 bitişik hücre → İHLAL kutusu + kırmızı kaplama (`bukme/*.jpg`). Alev/köz otomatik serbest; sancak/meşale/duman/kuş/şelale `--kutu x,y,w,h` ile serbest işaretlenir.
| video | sonuç |
|---|---|
| s2t | serbestsiz: değirmen alevi, meşale/köz, sancak işaretlendi (izinli); alev otomatik + 3 meşale kutusuyla GEÇTİ (maks 1,39 px). Kaya/ağaç/yol/plaka ihlali yok |
| s1t | duman sütunu kutusuyla GEÇTİ (maks 1,27 px) |
| sentetik pozitif | s2t'ye sağ-alt kaya bölgesinde 3 px sinüs bükme → tam o bölge (1152,672,384x192) yakalandı |
| s3t (h03 v3) | kutu 1: (720,0,288x144) 21,3 px = KUZGUN uçuş alanı; kutu 2: (1200,192,144x192) 1,8 px = ŞELALE. Göz kontrolü (kaplama): ikisi de izinli hareket; kaya/dağ yamacında ihlal kutusu YOK → v3 geçer. (Reddedilen eski sürüm ölçülemedi: depoda yok; "kontrol eski h03'ü yakalamalı" kabul testi yapılamadı, yalnız sentetik) |
| s4t | 1 kutu (96,624,96x96) 1,7 px: göz kontrolü YAPILMADI (muhtemelen meşale/su) |
| s10t | GEÇTİ (maks 1,52 px) |
| s12d | ihlal %16,8: en büyük kutu (432,48,1056x336) 6,6 px = büyük olasılıkla alev/duman, + 5 küçük kutu ≤1,8 px: göz kontrolü YAPILMADI; kutular `bukme/bukme_s12d.json` |
| s13t | 4 küçük kutu ≤1,9 px (meşale/sancak olası): göz kontrolü YAPILMADI |
Uyarı: eşik 0,9 px elle seçildi; sis kaya yüzeyini örtüp kenar kaydırmazsa akış küçük kalabilir.
