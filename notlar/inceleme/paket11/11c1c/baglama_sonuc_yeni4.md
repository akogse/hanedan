# 11c-1d RESİM BAĞLAMA SONUCU (N204): s12 dönüş, `tablo_stage12_donus_yeni4.png` (DENEME, canlıya DEĞİL)
Araç: `harita_baglama.py --resimden notlar/inceleme/paket11/11c1c/resimden_s12_yeni4.json` (yeni3 reçetesi + 2 taşınan plaka + yatay yol sonu). Plaka şablon eşleme: 10 plaka yeni3 ile aynı yerde (skor 1.0 / 0.7), taşınanlar: plaka 3 = (451,377) skor 0.60, plaka 8 = (596,797) skor 0.44 (gözle halka merkezi doğrulandı). Yol sonu: son noktalar (1215,688),(1255,680),(1285,675); ankraj (1285,675)/1536 = dünya (1928,772), castle (2009,708). Araç düzeltmesi: `harita_genislet.py` TABLO regex'i DENEME yorum/plakaBoyali/kaleTint satırlarına dayanıksız yapıldı (yoksa KeyError).
Bağlama: `kaynak/oyun.js` bölüm 24 (paths, spots, castle, ankraj, kaleTint 0xe6ebf2), `assets/tablo_stage12_donus.webp` (yeni4, 3072x2048, 776 KB), index.html/sw.js derlendi.

## G8 (harita_g8.olc)
| Madde | Ölçüm | Hedef | Sonuç |
|---|---|---|---|
| G8a giriş | üst 3,4 sn / sol 5,4 / alt 6,5 | >=3,8 | **İHLAL 1 (üst: 304 birim, gereken 346; sebep plaka 3'ün yeni yeri (451,377))**. Sol ve alt ihlalden çıktı. |
| G8c yuva <%8 | 1: yuva 1 (765,180) = plaka (510,296), okçu1 %2,3 | 0 | **İHLAL 1** (yeni3'teki aynı; resimde yoldan uzak) |
| uzunluk | 1,2 W | >=1,4 | İHLAL (resmin kendisi) |
| kavis | 89 birim | >=120 | İHLAL (resmin kendisi) |
| kesişme | 1 (B kavuşması, KAVUŞMA; yeni3'te de araç saymıştı) | 0 | araç artefaktı |
| alan / avlu | %87 / %4,4 (G=440) | >=85 / <=6 | tamam |
Toplam araç 5 (kesişme dahil). Plaka 3 (430,380)'a çekilse giriş üst 3,0'a düşer (kötüleşir); (451,377) en iyisi: üst kolu 0,4 sn kısa. Çare: plaka 3'ü yoldan ~60 birim uzağa/sağa-yukarı almak (resim istemi) ya da giriş eşiğine kabul.

## Kale oturması (G=440)
- Yol ucu köprü ayağına: ankraj = yol ucu (0 birim, <=12 tamam). Yol artık barikatın altından YATAY gelip kale ayağına değiyor (savaş karesinde ayak yol ucuna oturuyor; sapma ~10-15 derece, yeni3'ün 20-25'inden iyi).
- Odak aslan sancağı kale tarafından örtülmüyor (kale sancağın sağ-altında, mesafe >200 birim). Barikat örtülmüyor: kale barikata yanaşıyor, üst üste binmiyor (kare: kale_yakin).
- Kale artık "gediğin içinde": dev kuleler gitti, alçak yıkık dış sur kalenin arkasında ve sağında dönüyor; kale sağ kenar sur taşlarının önüne biniyor, ikinci kale hissi yok. Küçük kusur: kale_zemin (parlak elips) sağ-alt kenarda kesik elips olarak görünüyor.
## kaleTint (oran = kale/çevre luminansı)
A: 1.10 -> `0xe6ebf2` (kale 1,20'den 1,10'a); B: 1.20 -> `0xf3f8ff` (neredeyse tintsiz, 1,16). Kare: `ekran/yeni4_kale_tint_A_B_yan_yana.jpg` (1024x768, sol A sağ B). **Öneri A (0xe6ebf2)**: kale kar zeminden fazla fırlamıyor, buz renkleri korunuyor; B kareden belirgin parlak/beyaz. TABLO'da A yazılı.
## Kareler (ekran/)
`yeni4_savas_dalga3_844x390.jpg` (19,5:9, dalga 3 gerçekten oynandı: idx 2, 21 düşman canlı, 12 kule kurulu [okçu/balista/ayaz], kahraman sahada, dünya altın cheat'li), `yeni4_savas_dalga3_1024x768.jpg` (4:3 sınıf; ekran 16:9 oranında çıkıyor, bkz. önceki not), `yeni4_kale_yakin_844x390.jpg` (kale ve çevresi ~2x dpr kesit), `kale_tint_yeni4_a|b_*`. Sürücü: `araclar/yeni4_kare.py`.
## Avlu boşluğu (göz ölçümü, 844x390 karesi)
Sur içi avlu (sancak-sur-kale arası düz kar) ~ avlunun %40-45'i boş kar (yaklaşık ekranın %7-8'i); kale + sancak + barikat dolgusu sonrası "geniş boş kar" hissi YOK, ama kale sağ-altta, sol-üst yarım boş: sancak çevresi ışık huzmesiyle dolu görünüyor, kabul edilebilir. Kesin yüzde ölçülmedi (poligon elle).
## Bot (bölüm 24, normal zorluk, d1/d3/d5/d7, yeni yol+yuva+kale)
d1 dengeli GEÇTİ 30/30; d3 zırh GEÇTİ 20/30 (yeni3: 30/30, düştü); d5 alan GEÇTİ 30/30; d7 kışla **KAYBETTİ** 0/30, dalga 10/12 (yeni3: 22/30 geçmişti). 4 koşuda 3 geçti; kışla stratejisi yeni düzende zayıf (yol ucu/yuva kayması). zorK akşam yapılmadı. Log: scratch `bot24_yeni4.log`.
## HATA paneli / pageerror
Bot: hata 0 (4 koşu), pageerror 0. Kare koşuları (2 sınıf): pageerror 0, HATA paneli boş.
## Video
YAZILMADI: G8a giriş ihlali (üst kol 3,4/3,8) ve yuva 1 (<%8) açık, bot d7 kaybediyor; "resim tutuyor" koşulu sağlanmıyor. İnceleyen yuva 1 + giriş eşiğini kabul ederse istem yazılır (araç: `git show kol-harita:araclar/harita_paket.py`).
## Dürüst sınırlar
Plaka 8 skoru 0.44 (gözle doğrulandı); yol ekseni yalnız son 3 noktada yeniden izlendi, yeni3 kolları resimde değişmedi (fark haritası yalnız plakalar+sağ üst+barikat); kale_tint 'sonra' ölçümü kale_buyuk_kis dokusu üzerinden.

## N206 kararı (yuva 1 + giriş + video)
İnceleyen kararı: üst kol giriş 3,4 sn KABUL (G8a ihlali kabul edilmiş sayılır). Yuva 1 = (765,180) (resimde plaka (510,296)): menzil kapsaması `yuva_yarar.yol_kapsama` (elips, dy*1,15, benzersiz yol hücresi), oyun.js menzilleri:
| Kule | hedef | menzil sev.1 / yükseltili (sev.3) | yol kapsama sev.1 / sev.3 |
|---|---|---|---|
| okçu | yer | 300 / 345 | %2,3 / %8,6 |
| balista | yer | 330 / 365 | %7,2 / %11,7 |
| kartal | YALNIZ HAVA | 380 / 410 | %14,4 / %18,0 |
Eşik %15: balista sev.1 ve yükseltili de altında; kartal yükseltilide %18 ama yalnız hava hedefli (yer yürüyüşünü vurmaz) ve sev.1 %14,4 < %15. **KARAR: yuva 1 veriden DÜŞTÜ** (spots 12 -> 11; `kaynak/oyun.js` bölüm 24, index.html/sw.js derlendi). Boyalı plaka `plakaBoyali` ile resimde dekor kalır (yuvasız dekor: yuva işareti yok, sprite zaten çizilmiyor). G8 yuva ihlali 1 -> 0 (harita_g8 satırı: giriş 3,4 sn kabul, kalan araç ihlali yalnız resim kaynaklı uzunluk/kavis/kesişme artefaktı). Kartal yalnız-hava olduğu için yer yolunda kapsama sayılmadı; bölüm 24'te hava düşmanı varsa kartal sev.3 ile yuva dönüşü tartışılabilir (açık nokta, ölçülmedi).
Bot (normal zorluk, 11 yuva, `bot32 24 --hepsi --sadece=3,7 --yuva` ile dünya koordinatlı 11 yuva): d3 zırh **GEÇTİ 30/30** (önce 20/30; 11/11 kule, dalga 12/12), d7 kışla **KAYBETTİ 0/30**, dalga 10/12 (önceki koşuyla aynı; kışla stratejisi sorunu yuva 1'den bağımsız, yol ucu/yuva düzeninden). d1/d5 bu turda yeniden koşulmadı. Hata/pageerror 0. Log: scratch `bot24_n206.log`.
Video: `video_istem.md` + `video_maske.png` (+ `video_maske_kaplama.jpg`) yazıldı (başlangıç karesi resim 1536x1024; 4K sürüm elimizde yok).
