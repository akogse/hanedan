# Bölüm 24 (s12 dönüş, yeni4) d7 "kışla" teşhisi (N207)

## Sonuç
d7 kaybı **bot stratejisi hatası**, yuva/yol/resim sorunu DEĞİL. d7 stratejisi `fz=1` (füzyon açık): bot 3. seviye iki kuleyi birleştirirken ortak kuleyi yok ediyor ve bunu **fırtına** (hava savunması) üzerinde yaptı. Bölüm 24 hava ağırlıklı (dalga 4: 35 gargoyl; dalga 8: 120 karga; dalga 10: 58 gargoyl; dalga 11: 93 karga). Fırtına gidince hava savunması 2 okçu + 1 kartala indi; dalga 10'da (waves.index 10) 58 gargoyl sızdı, kale 30 -> 0 yaklaşık 14 sn'de (her sızan 2 can).

## Kanıt (telemetri: bot32 --teshis, dalga başı kule dökümü)
- d7 dalga 6'da: `5:fire -> rune`, `9:storm -> alchemist` (füzyonla yok olan ortaklar yerine bot yeni kule kurdu). Dalga 10'da AA: okçu(4), okçu(10), kartal(7). Hasar olayları: 14, hepsi 'gargoyle' kale önünde.
- Aynı strateji `--ov fz=0`: **30/30 geçti**, hasar olayı 0, dalga 10'da `9:storm4*` duruyor.
- `--ov bekle=0`: yine kaybetti (dalga 10/12), yani bekle/maden sebep değil.
- d3 (fz=0) ve d9 (fz=0) storm'u korudu, geçti. d1/d5 füzyon açık ama plan gereği fırtınayı yemedi.
- Yuva yönü kontrol: 11 yuvanın hepsi kışla menzili (230-250) içinde yola ulaşıyor; varsayılan toplanma noktası (`defaultRally`) hepsinde yolda (en uzak yuva yola 165 birim, menzil içi). Kışla bot tarafından yol kapsaması en yüksek yuvaya (8, sonra 2, 0) kuruluyor; toplanma noktaları (1366,522), (1364,524), (825,508) yolda. Sabit indeks bağımlılığı YOK: bot yuvaları `yakin()` kapsamasıyla sıralıyor, `buildSpots` uzunluğu 11 olunca otomatik uyuyor. Yuva 1 düşmesi (12->11) kışlayı etkilemedi.
- Hava ısı haritası (dalga boyunca uçan düşman örnekleri, `tsfz0_24_d7`): hava trafiğinin %34-41'i yuva 7 (928,622), %26-32 yuva 4, %23-28 yuva 1 çevresinde; doğu yuvaları 3, 5, 10 (x>=1498) hava örneklerinin yalnız %3-9'unu kapsıyor (yalnız kale yaklaşımı). Yer ısısı: yuva 1, 7, 0 en yoğun.

## Çözüm önerileri
a) **Bot düzeltmesi (UYGULANDI)**: hava dalgalı bölümde füzyon fırtına/kartal/okçu içeren çiftleri atlar (`st.fzhava !== 0`; `--ov fzhava=0` eski davranış). Gerekçe: füzyon ortağı yok eder, füzyon kuleleri çoğunlukla yalnız yer hedefli.
b) Yuva yeri/sayısı: değişiklik gerekmiyor. İsteğe bağlı gözlem: doğu yuvaları (3, 5, 10) hava için zayıf; hava savunması 4 yuvada (7, 4, 1, 0/9) toplanıyor. Margin ince: d4 (kahraman 3, fz=1; düzeltmeyle fırtına korunuyor) hâlâ kaybediyor (dalga 8'de 7 kale canı karga sızıntısı, dalga 10'da 36 gargoyl); d9 ravens dalga 11'de 10 can kaybediyor. Yani hava savunması ağırlıklı bölümde "tek doğru kule karışımı" gerekiyor; bu oyun tasarımı için bir not, bölüm 24 yuvalarının hatası olarak kanıtlanmadı. Öneri (uygulanmadı): hava ağırlığı dengeliyse karga/gargoyl sayısı ya da bölüm `zor` ince ayarı; kapsam artırmak için yuva 3 veya 5'in orta-batıya taşınması resimle zor.
c) Resimde plaka değişimi: gerekmiyor.

## Önce / sonra (bölüm 24, normal zorluk, kale canı sonu / 30, dalga 12/12; tek koşu, ±8 can oynak)
| deneme | önce | sonra |
|---|---|---|
| d1 dengeli | 30 geçti | 30 geçti |
| d3 zırh | 28 geçti (bu oturumda; N206: 30) | 22 geçti (fz=0, kod yolu aynı; fark koşu oynaklığı) |
| d5 alan | 30 geçti | 30 geçti |
| d7 kışla | **0 (dalga 10/12) KAYBETTİ** | **30 geçti** |
| d4 kışla (k3) | 0 (dalga 8/12) | 0 (dalga 10/12) hâlâ kaybediyor, açık |
| d9 kışla (nöbet) | 28 / 20 geçti | değişmedi |
Hata/pageerror 0. Önce: ts_run.log, son_once.log; sonra: son_sonra.log (scratchpad). Kalan: d4'ün nedeni (kahraman ve hava sızıntısı) ayrıca bakılmadı; diğer bölümlerde füzyon kuralı yeniden koşulmadı (yalnız hava dalgalı bölümleri etkiler).

## Araç değişikliği
`araclar/bot32.py`: `--teshis önek` (dalga başı kule/kışla/asker dökümü, yer/hava ısı haritası, kale hasar olayları), `--ov k=v,...` (strateji geçersiz kılma), `fzhava` kuralı. Oyun verisine ve TABLO'ya dokunulmadı.
