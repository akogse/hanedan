# N205 RESİM BAĞLAMA SONUCU: HARİTA 1 (s1 tam), `harita01_tam.png` (DENEME, canlıya DEĞİL)
Dosyalar: `notlar/inceleme/paket11/s1t/` (resim, `resimden_s1.json` reçetesi, `ekran/s1t_*` kareler). Bağlama: `kaynak/oyun.js` TABLO.harita_stage1_tam (paths, spots, ankraj/castle, kale 440, plakaBoyali, kaleTint 0xe5edd9; eski `canli` ve TABLO_VIDEO.stage1_tam [eski resmin videosu] kapatıldı), `assets/tablo_stage1_tam.webp` (3072x2048, 570 KB), index.html/sw.js derlendi. Araç: `harita_baglama.py --resimden` (anahtar harita_stage1_tam; kale 440 ile G8: veri kale 540'tı, 540'ta avlu %6,6 çıkıyor).
Yöntem: yol = HSV kahverengi maske + dik kesit orta noktası izleme (6 px, gauss), ankraj = yolun avluya girdiği (1305,582) px; plakalar = plaka 5 şablonuyla eşleme 12/12 (skor 0,67-1,0; kaplama karesi `s1t_plaka_tespit.png`). Yuva sırası öğretici için: spots[1] girişe en yakın plaka (aşağıda).
## G8 (G=440)
| Madde | Ölçüm | Hedef | Sonuç |
|---|---|---|---|
| giriş | 6,7 sn (gereken 5,1) | >=3,8 | tamam |
| uzunluk | 1,6 W | >=1,4 | tamam |
| kavis | 134 birim | >=120 | tamam |
| kesişme / düğüm | 0 / 0 | 0 | tamam |
| alan / avlu | %89 / %4,4 | >=85 / <=6 | tamam |
| yuva <%8 | 0 (12/12 yuva yarar) | 0 | tamam |
**İhlal 0.** Tek tür: tek yol, 12 plaka.
## Kroki (s1_tam) - resim farkı
Topoloji aynı (tek S yol, 12 plaka, sol-alttan giriş, sağda avlu). Plaka (optimal eşleme, birim): ort 82, maks 103 kayma, hepsi sağa-yukarı (~+70, -40): resim plakaları krokiya göre sağ-yukarı kaymış; en az 46 (üst-sol plaka), en çok 103 (alt-orta/dış-sağ). Yol ekseni: kroki-resim en yakın mesafe medyan 30, p90 65, maks 153 (ucu: kroki ankrajı (1251,668) px, resim (1305,582): resim yol avluya daha yukarıdan giriyor). Yol genişliği ~47 px (~70 birim). Resim krokiyi TUTTU (G8 ihlal 0); kroki ölçümü ilk giriş 5,9 sn, resim 6,7.
## Kale (kale_buyuk, ankraj = köprü ayağı, G=440)
Yol ucu = ankraj = köprü ayağı: 0 birim (<=12). Sapma (gözle) ~15-20 derece: yol sağa-yukarı kıvrılıp avluya, köprü sol-alta iniyor. Avlu kalenin altında: kare `s1t_kale_tint_a_1024x768.jpg` (kale ortalı; piksel ölçüm YAPILMADI, göz): kaleden dışarı taşan düz toprak yok; sur-kale arasında sağ-üstte küçük toprak parçası ve kalenin sağ kenarı resim kenarına dayanıyor (kale sağ kenarda ekrana yarım yarım sığıyor, avlu da resimde kenara dayalıydı). Çit/sandık/sancak kale tarafından örtülmüyor; sağdaki sur kale arkasında devam ediyor (doğal).
## kaleTint (kale/çevre luminans oranı; araç `kale_tint.py --sid=1`)
A 1.10: `0xe5edd9` (oran 1,20 -> 1,10); B 1.20: `0xf6ffe9` (1,18, neredeyse tintsiz). Kare: `ekran/s1t_kale_tint_A_B_yan_yana_1024x768.jpg` (+844x390). Öneri A: kale sabah ışığında çevreden fırlamıyor, B kare belirgin parlak. TABLO'da A yazılı.
## Kareler (notlar/inceleme/paket11/s1t/ekran/)
`s1t_savas_dalga3_844x390.jpg` (dalga idx 2, 11 düşman canlı, 12 kule kurulu, kahraman sahada), `s1t_savas_dalga3_1024x768.jpg`, `s1t_kale_yakin_844x390.jpg`, `s1t_ogretici_adim1_844x390.png`, `s1t_ogretici_ilk_dalga_844x390.png`, `s1t_kale_tint_*`. Sürücüler: `araclar/yeni4_kare.py s1t 1 <klasör>`, `araclar/s1t_ogretici.py`.
## Öğretici (tutorial açık)
oyun.js öğretici ilk yuva = `buildSpots[1]`, ikinci = ilk boş yuva (index>=2); iki kuru adım öncesi 2 sayfa Aldric diyaloğu. Ölçüm: öğretici vurgusu (966,828) = buildSpots[1] = resimde plaka (644,728) (alt-sol, girişe en yakın plaka); rehber el karede o plakanın üstünde (`s1t_ogretici_adim1`). Çıkarım sırası orijinalde rastgele (üstten aşağı) olduğundan yuva sırasını girişe yakınlığa göre yeniden kurdum (spots[1] = plaka 11, spots[2] = plaka 8).
## Üst orman (5): meşale/goblin gözleri, düşman yalnız soldan
Kare `s1t_ogretici_ilk_dalga_844x390.png` + `s1t_savas_dalga3`: dalga yola SOLDAN-ALTTAN çıkıyor; üst ormanda meşale+göz+duman var, alt-sol ormanda da (yolun başında, yıkık çit-enkaz ile) daha büyük bir meşale/göz kümesi var. Karar: **ilk ziyarette KABUL**: (a) yolun açıldığı yerde (sol) en belirgin tehdit kümesi + enkaz, (b) diyalog "karakoldan duman yükseliyor" üstteki dumanı açıklıyor, (c) yol üstten girmiyor, düşman gözle görülür sol-alttan yürüyor. Risk: oyuncu üstten de gelecek sanıp ilk kuleyi yukarı dikebilir; öğretici ilk kuleyi girişe yakın plakaya (spots[1]) koyuyor, bu riski azaltır. Dönüşte üst kol buradan inebilir: hikâye bağı tutarlı.
## Sinyal kulesi (6)
Boyalı kule sol üstte yamaçta, taş-gri gövde + mavi sancak, kırmızı külahlı oyuncu okçu kulesinden (ve kışla) renk/çatı ile ayrışıyor; ölçek yakın (boyalı ~110 px, oyuncu kulesi ~125 px, 844 karesinde). Aynı karede ikisi var (`s1t_savas_dalga3_844x390.jpg`: boyalı (460,160), oyuncu kuleleri (570,330) civarı); ayrı yan yana kırpma ÜRETİLMEDİ. Bulgu: karışma riski düşük-orta (yalnız boyalı kule yuva plakası üstünde değil, yamaçta durduğu için).
## Bot (bölüm 1, normal zorluk, d1/d3/d5/d7)
4/4 GEÇTİ, kale 20/20, dalga 3/3, kule 5/12, 63-76 sn, ilk düşman ~10 sn. NOT: bot öğreticiyi oynamaz (tutorialDone); öğretici ayrı koşuda ölçüldü (yukarıda). Bölüm 1 üç dalga: denge ölçümü zayıf bilgilendirici. zorK akşam YAPILMADI.
## HATA paneli / pageerror
Bot hata 0 (4 koşu); kare koşuları 844x390 ve 1024x768: pageerror 0, HATA paneli boş; öğretici koşusu: pageerror 0, panel boş.
## Video
Bu turda YAZILMADI (bağlam sınırı): G8 ihlal 0, kale oturuyor, bot geçiyor: koşullar sağlanıyor; sıradaki iş (kroki paketindeki video_istem.md + maskeyi resim konumlarına göre güncelle).
## Dürüst sınırlar
Avlu örtüşmesi göz ölçümü; yol ucu sapması gözle; sinyal kulesi yan yana ayrı kare yok; plaka skoru en düşük 0,67 (gözle doğrulandı); yol ekseni otomatik izlenmiş (elle düzeltme yok, gauss ile yumuşak); canlı video eski resme aitti, kapatıldı.
