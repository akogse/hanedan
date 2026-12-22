# Agir bot olcumu (22 Aralik, N219): zorK 1,5 ve 2,0

Yalniz olcum; oyun verisi, TABLO.zor ve kayit bicimi DEGISMEDI. Arac: `araclar/bot32.py` (kol-metin 0758223; `--yol/--yuva` olcum secenekleri), kozmetiksiz bot, gercek kale cani. Strateji numaralari bot32 STRATEJILER sirasidir (d1 dengeli, d3 zirh, d4 kisla k3, d5 alan, d7 kisla, d9 kisla derin/nobet). `--hepsi --sadece=...`: secilen denemelerin hepsi kosulur.
Yuva/yol kaynagi: `paket11c1-n184` (32b40c5) `notlar/inceleme/paket11/<s*_tam|s*_donus>/yol_N.json, yuva_N.json`. "s1t" = s1_tam. Bolum 24: kol-metin oyun.js icindeki 11 yuvali yeni4 duzeni (--yuva/--yol verilmedi).
Z = zafer (kale cani), Y = yenilgi (kale 0, w = ulasilan dalga). Sure = duvar saati (sn).

## Sonuc tablosu

| bolum / yerlesim | zorK | denemeler (Z=zafer kale; Y=yenilgi kale, w=ulasilan dalga) | zafer | en dusuk zafer kalesi | sure |
|---|---|---|---|---|---|
| 24 (s12d yeni4, 11 yuva) | 1.0 | d1:Z 30/30 d3:Z 22/30 d4:Y 0/30 w10 d5:Z 30/30 d7:Z 30/30 d9:Z 29/30 | 5/6 | 22/30 | 212 sn |
| 24 (s12d yeni4, 11 yuva) | 1.5 | d1:Z 24/30 d3:Y 0/30 w10 d4:Y 0/30 w5 d5:Z 30/30 d7:Y 0/30 w10 d9:Y 0/30 w11 | 2/6 | 24/30 | 263 sn |
| 24 (s12d yeni4, 11 yuva) | 2.0 | d1:Y 0/30 w10 d3:Y 0/30 w5 d4:Y 0/30 w4 d5:Z 4/30 d7:Y 0/30 w8 d9:Y 0/30 w7 | 1/6 | 4/30 | 233 sn |
| s1_tam (bolum 1) | 1.0 | d1:Z 20/20 d3:Z 20/20 d5:Z 20/20 d7:Z 20/20 | 4/4 | 20/20 | 22 sn |
| s1_tam (bolum 1) | 1.5 | d1:Z 20/20 d3:Z 20/20 d5:Z 20/20 d7:Z 20/20 | 4/4 | 20/20 | 21 sn |
| s1_tam (bolum 1) | 2.0 | d1:Z 20/20 d3:Z 20/20 d5:Z 20/20 d7:Z 20/20 | 4/4 | 20/20 | 21 sn |
| s10_donus (bolum 19) | 1.0 | d1:Z 28/28 d3:Z 28/28 d5:Z 28/28 d7:Z 28/28 | 4/4 | 28/28 | 109 sn |
| s10_donus (bolum 19) | 1.5 | d1:Z 28/28 d3:Z 28/28 d5:Z 28/28 d7:Z 28/28 | 4/4 | 28/28 | 120 sn |
| s10_donus (bolum 20) | 1.0 | d1:Z 24/28 d3:Z 26/28 d5:Z 26/28 d7:Z 24/28 | 4/4 | 24/28 | 118 sn |
| s10_donus (bolum 20) | 1.5 | d1:Z 24/28 d3:Z 19/28 d5:Z 22/28 d7:Z 20/28 | 4/4 | 19/28 | 149 sn |
| s10_tam (bolum 18) | 1.0 | d1:Z 20/28 d3:Z 24/28 d5:Z 26/28 d7:Z 22/28 | 4/4 | 20/28 | 63 sn |
| s10_tam (bolum 18) | 1.5 | d1:Z 22/28 d3:Z 20/28 d5:Z 22/28 d7:Z 24/28 | 4/4 | 20/28 | 76 sn |
| s13_donus (bolum 27) | 1.0 | d1:Z 32/32 d3:Z 32/32 d5:Z 32/32 d7:Z 32/32 | 4/4 | 32/32 | 285 sn |
| s13_donus (bolum 27) | 1.5 | d1:Y 0/32 w13 d3:Y 0/32 w13 d5:Z 20/32 d7:Z 32/32 | 2/4 | 20/32 | 388 sn |
| s13_donus (bolum 28) | 1.0 | d1:Z 32/32 d3:Z 32/32 d5:Z 30/32 d7:Z 32/32 | 4/4 | 30/32 | 211 sn |
| s13_donus (bolum 28) | 1.5 | d1:Z 26/32 d3:Z 24/32 d5:Y 0/32 w14 d7:Z 32/32 | 3/4 | 24/32 | 252 sn |
| s13_tam (bolum 25) | 1.0 | d1:Z 32/32 d3:Z 32/32 d5:Z 32/32 d7:Z 32/32 | 4/4 | 32/32 | 105 sn |
| s13_tam (bolum 25) | 1.5 | d1:Z 32/32 d3:Z 32/32 d5:Z 32/32 d7:Z 32/32 | 4/4 | 32/32 | 121 sn |
| s15_donus (bolum 31) | 1.0 | d1:Z 37/37 d3:Z 37/37 d5:Z 37/37 d7:Z 37/37 | 4/4 | 37/37 | 93 sn |
| s15_donus (bolum 31) | 1.5 | d1:Z 37/37 d3:Z 37/37 d5:Z 37/37 d7:Z 37/37 | 4/4 | 37/37 | 113 sn |
| s15_tam (bolum 29) | 1.0 | d1:Z 34/34 d3:Z 34/34 d5:Z 34/34 d7:Z 34/34 | 4/4 | 34/34 | 188 sn |
| s15_tam (bolum 29) | 1.5 | d1:Z 34/34 d3:Z 34/34 d5:Z 34/34 d7:Z 25/34 | 4/4 | 25/34 | 243 sn |
| s16_donus (bolum 32) | 1.0 | d1:Y 0/37 w16 d3:Y 0/37 w15 d5:Z 37/37 d7:Y 0/37 w13 | 1/4 | 37/37 | 344 sn |
| s16_donus (bolum 32) | 1.5 | d1:Y 0/37 w13 d3:Y 0/37 w10 d5:Y 0/37 w15 d7:Y 0/37 w12 | 0/4 | - | 282 sn |
| s16_tam (bolum 30) | 1.0 | d1:Z 34/34 d3:Z 34/34 d5:Z 34/34 d7:Z 34/34 | 4/4 | 34/34 | 375 sn |
| s16_tam (bolum 30) | 1.5 | d1:Z 21/34 d3:Z 34/34 d5:Z 31/34 d7:Y 0/34 w9 | 3/4 | 21/34 | 394 sn |
| s1_donus (bolum 3) | 1.0 | d1:Z 22/22 d3:Z 22/22 d5:Z 22/22 d7:Z 22/22 | 4/4 | 22/22 | 24 sn |
| s1_donus (bolum 3) | 1.5 | d1:Z 22/22 d3:Z 22/22 d5:Z 22/22 d7:Z 22/22 | 4/4 | 22/22 | 23 sn |
| s1_donus (bolum 4) | 1.0 | d1:Z 22/22 d3:Z 22/22 d5:Z 22/22 d7:Z 22/22 | 4/4 | 22/22 | 29 sn |
| s1_donus (bolum 4) | 1.5 | d1:Z 22/22 d3:Z 22/22 d5:Z 22/22 d7:Z 22/22 | 4/4 | 22/22 | 31 sn |
| s2_donus (bolum 3) | 1.0 | d1:Z 22/22 d3:Z 22/22 d5:Z 22/22 d7:Z 22/22 | 4/4 | 22/22 | 24 sn |
| s2_donus (bolum 3) | 1.5 | d1:Z 22/22 d3:Z 22/22 d5:Z 22/22 d7:Z 22/22 | 4/4 | 22/22 | 24 sn |
| s2_donus (bolum 4) | 1.0 | d1:Z 22/22 d3:Z 22/22 d5:Z 22/22 d7:Z 22/22 | 4/4 | 22/22 | 28 sn |
| s2_donus (bolum 4) | 1.5 | d1:Z 22/22 d3:Z 22/22 d5:Z 22/22 d7:Z 22/22 | 4/4 | 22/22 | 32 sn |
| s2_tam (bolum 2) | 1.0 | d1:Z 22/22 d3:Z 22/22 d5:Z 22/22 d7:Z 22/22 | 4/4 | 22/22 | 23 sn |
| s2_tam (bolum 2) | 1.5 | d1:Z 22/22 d3:Z 22/22 d5:Z 22/22 d7:Z 22/22 | 4/4 | 22/22 | 22 sn |
| s3_donus (bolum 7) | 1.0 | d1:Z 28/28 d3:Z 28/28 d5:Z 28/28 d7:Z 28/28 | 4/4 | 28/28 | 64 sn |
| s3_donus (bolum 7) | 1.5 | d1:Z 4/28 d3:Y 0/28 w6 d5:Z 28/28 d7:Z 28/28 | 3/4 | 4/28 | 70 sn |
| s3_donus (bolum 8) | 1.0 | d1:Z 28/28 d3:Z 27/28 d5:Z 28/28 d7:Z 28/28 | 4/4 | 27/28 | 58 sn |
| s3_donus (bolum 8) | 1.5 | d1:Z 28/28 d3:Z 5/28 d5:Z 28/28 d7:Z 28/28 | 4/4 | 5/28 | 63 sn |
| s3_tam (bolum 5) | 1.0 | d1:Z 27/27 d3:Z 27/27 d5:Z 27/27 d7:Z 27/27 | 4/4 | 27/27 | 27 sn |
| s3_tam (bolum 5) | 1.5 | d1:Z 27/27 d3:Z 27/27 d5:Z 27/27 d7:Z 27/27 | 4/4 | 27/27 | 27 sn |

## Yorum (yalniz rapor; denge ve kayit bicimi degismedi)

### Bolum 24 (s12d yeni4, 11 yuva) - hava savunmasi marji
- Normal: 5/6 zafer; kale marji en dusuk 22/30 (d3). d4 (kisla, thorgar) normalde bile dalga 10'da dusuyor.
- zorK 1,5: 2/6 (d1 24/30, d5 30/30). zorK 2,0: 1/6 (d5 yalniz 4/30 canla; INCE). Yenilgi dalgalari: d4 w5 (229 sn), d3 w5 (227 sn), d7 w8 (610 sn), d9 w7 (501 sn). 155-229 sn'deki erken coku su (w4 = 35 gargoyl, w8 = 120 karga) hava dalgalariyla ortusuyor (N207 notu: `onay_bekleyen.md` fuzyon/hava savunmasi onerisi). Kisla/zirh planli botlar (hava hedefleyen kule az) erken dusuyor, dengeli ve alan planlari hayatta; yani marj plana bagli: hava hedefli kule (okcu/firtina/kartal) sayisi <=2 ise zorK 1,5'te bile dusme riski. Bu bir HIPOTEZ: d4/d9 icin `--teshis` kaydi bu turda alinmadi.
- zorK 1,5 d9'da tek HATA paneli: `Cannot read properties of null (reading 'glTexture')` (Phaser batchSprite/renderWebGL; yok edilmis doku cizimi). Normal ve 2,0 kosularinda gorulmedi; bir kez oldu, kok neden belirlenmedi.
- Onceki 20/17 yuva olcumuyle (yuva_yarar_s12d.md) ayni egilim: zorK 1,5'te 2-4 zafer/6-10.

### Bolum 32 dönüş yerlesimi (s16_donus, 12 yuva, 2 yol 2719+2448)
- Normal 1/4 (d5 alan 37/37; d1 w16, d3 w15, d7 w13 yenildi), zorK 1,5: 0/4 (w10-w15). s16_tam (30, 1 yol, 12 yuva) normalde 4/4, 1,5'te 3/4.
- Ayni d1 (dengeli) tekrar kosuldugunda (`--teshis`, ayni yerlesim) bu kez 16/37 canla ZAFER oldu: bot sonucu kosu yukune/zamanlamaya bagli oynuyor; dönüs yerlesimi YENILGI SINIRINDA, deterministik degil.
- Telemetri (ts/don_32_d1): kale canini yiyen tum olaylar dalga 15-16'da: slimeling (swampSlime bolunmesi) x11 olay, gargoyle (HAVA) x9, 1 varholKnight; hasar 37->16 (w16 basinda 28). d5 (alan) 0 hasar olayi. Dalga 15'te gargoyle x23 iki kez (215 ve 245 sn), dalga 16'da goblinx40 uc grup + kemikKral! + varholKnight x29.
- Karsilastirma: ayni bolum 32 oyunun kendi verisiyle (21 kule yuvasi, tek yerlesim, yol/yuva override yok) d1 37/37, hasar olayi 0 (ts/taban_32_d1). Yani fark yuva sayisi (12 vs 21) + iki yola bolunme: iki kolun toplam savunma yogunlugu dusuyor, kale onu son dalgalarda hava (gargoyle) ve bolunen sümüklerle acik veriyor.
- Neden (kanitla uyumlu, kesin degil): 12 yuvada tam 12 kule/seviye 4 yeterli degil; yol 1 (2719) ilk vurus 14,7 sn mesafe 676, yol 2 ilk vurus 7,8 sn mesafe 359: ikinci kol kaleye cok yakin. Oneri: (a) dönüs yerlesiminde yol 2'nin giris mesafesini uzat (mesafe 359 -> >=600) ya da yuva sayisini 12'den arttir (yuva kurali 12 tabanini bozmadan, kale yani hava savunmasi icin 1-2 yuva); (b) s16_tam yerlesimi (tek yol) bölüm 32 icin daha guvenli: 4/4 normal, 3/4 zorK 1,5.
- Diger ince marjlar (zorK 1,5): s3_donus b7 d1 4/28 ve b8 d3 5/28 (dar), s16_tam d1 21/34, s15_tam d7 25/34. Bölüm 1-2 (s1/s2 tam, dönüs) zorK 2,0'da bile kayipsiz; zorK bu bolumlerde baglayici degil.

### Dürüst sinirlar
- Her hucre tek kosu (stratejiye gore bir deneme); bot yukle/zamanlamaya duyarli (bolum 32 d1 iki kosuda farkli sonuc). Makinede baska ajanlarin tarayicilari da aciktı.
- `--sadece=1,3,5,7` (bolum 24'te +4,9). zorK 2,0 yalniz bolum 24 ve s1_tam icin.
- Bolum 24 d4/d9 icin `--teshis` kaydi alinmadi (hava savunmasi nedeni hipotez).

## N117 tam gecit durumu (22 Aralik, KALAN)
- gerileme.py exit 0 (318 kontrol), kozmetik 12/12, habercisiz 6/6. kalite_gecidi (tr 932x430 ve 844x390) KIRMIZI, f224870 dahil onceden var: brifing_1/5/16/32 `tasma` 1 ("14. bolum" etiketi sag kenara tasiyor), `secim` yuva 2, ogretici_2-6 + yeni_dusman yuva 2 (her biri), harita_ilk binisme 4 (tr 932: tasma 4, binisme 4, yuva 14). 667x375 ve 1024x768 kosulmadi.
- Duzeltilenler: z_fiyat_plakasi acilis setinde (62 eksik doku -> 0), kalite_gecidi'nde rehber karti sizintisi (binisme 143 -> 4), kalkan_duvari_testi negatif kontrol sizintisi.
- hata-duzeltme'ye PUSH EDILMEDI (geçit exit 0 degil).
