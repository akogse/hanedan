# Yuva yarar önerisi: haritalar GEREKSİZ yuva sayısına göre (çoktan aza) (N189)

`python -E araclar/yuva_oner.py --yaz`: veri ÖNERİSİ (uygulanmadı). TAM haritalar (resim boyalı, plakalar kod sprite'ı): İHTİYATLI mod = yalnız GEREKSİZ yuvaları kaldır + çakışanı 10-20 birim kaydır, yeni yer arama YOK (`yuva_yarar/ihtiyatli/`). DÖNÜŞ (yeniden boyanacak): serbest yeni yer, en az taşıma (ceza 0.02/birim), taşıma >400 birim = DİKKAT (görsel zemin; kılavuzda ayrı renk, yeni plaka yeri olarak ChatGPT'ye verilir) (`yuva_yarar/`).

| sıra | harita | mod | GEREKSİZ önce | çakışan önce | yuva eski -> yeni | kaldırılan | kaydırılan (birim) / taşınan | taşıma ort (birim) | dikkat (>400) | sonra: gereksiz/çakışan | çakışma KALAN | maden |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | harita_stage16_donus | serbest | 10 | 6 | 21 -> 11 | 8, 10, 11, 12, 14, 15, 18, 19, 20, 21 | 6 taşınan | 581 | 2, 3, 4, 5, 6 | 0/0 | - | - |
| 2 | harita_stage13_donus | serbest | 8 | 10 | 19 -> 11 | 8, 9, 10, 12, 15, 16, 18, 19 | 5 taşınan | 507 | 4, 5, 7 | 0/0 | - | - |
| 3 | harita_stage5_donus | serbest | 8 | 4 | 17 -> 12 | 12, 14, 15, 16, 17 | 7 taşınan | 577 | 2, 3, 4, 6, 9, 11 | 0/0 | - | - |
| 4 | harita_stage10_donus | serbest | 7 | 4 | 18 -> 11 | 9, 10, 12, 13, 16, 17, 18 | 4 taşınan | 548 | 1, 3, 6 | 0/0 | - | - |
| 5 | harita_stage15_donus | serbest | 7 | 4 | 20 -> 10 | 5, 7, 10, 11, 12, 15, 17, 18, 19, 20 | 4 taşınan | 978 | 2, 3, 4 | 0/0 | - | - |
| 6 | harita_stage14_tam | ihtiyatli | 6 | 6 | 20 -> 14 | 5, 14, 17, 18, 19, 20 | 1:14, 2:14 | - | - | 0/0 | - | - |
| 7 | harita_stage12_donus | serbest | 6 | 6 | 20 -> 9 | 5, 6, 8, 9, 11, 13, 14, 17, 18, 19, 20 | 4 taşınan | 810 | 2, 3, 4 | 0/0 | - | - |
| 8 | harita_stage12_tam | ihtiyatli | 6 | 6 | 20 -> 13 | 1, 7, 9, 11, 14, 15, 20 | 12:14 | - | - | 0/2 | [(6, 10)] | - |
| 9 | harita_stage13_tam | ihtiyatli | 6 | 6 | 19 -> 13 | 2, 4, 11, 14, 18, 19 | 1:10, 16:10 | - | - | 0/0 | - | - |
| 10 | harita_stage8_tam | ihtiyatli | 6 | 2 | 19 -> 13 | 5, 10, 11, 16, 17, 19 | 6:10 | - | - | 0/0 | - | - |
| 11 | harita_stage16_tam | ihtiyatli | 6 | 2 | 21 -> 15 | 1, 9, 11, 13, 18, 21 | - | - | - | 0/0 | - | - |
| 12 | harita_stage5_tam | ihtiyatli | 6 | 0 | 17 -> 11 | 2, 4, 9, 12, 15, 17 | - | - | - | 0/0 | - | - |
| 13 | harita_stage6_donus | serbest | 5 | 6 | 17 -> 6 | 6, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17 | 5 taşınan | 889 | 1, 2, 4, 5 | 0/0 | - | - |
| 14 | harita_stage7_tam | ihtiyatli | 5 | 4 | 19 -> 14 | 2, 14, 15, 18, 19 | 1:10, 8:10 | - | - | 0/0 | - | - |
| 15 | harita_stage15_tam | ihtiyatli | 5 | 0 | 20 -> 14 | 9, 10, 13, 15, 18, 20 | - | - | - | 0/0 | - | - |
| 16 | harita_stage99_tam | ihtiyatli | 4 | 7 | 24 -> 20 | 8, 16, 23, 24 | 7:10, 15:10, 17:10 | - | - | 2/0 | - | [19, 21] |
| 17 | harita_stage6_tam | ihtiyatli | 4 | 6 | 17 -> 13 | 2, 3, 6, 15 | 11:10 | - | - | 0/0 | - | - |
| 18 | harita_stage7_donus | serbest | 4 | 5 | 19 -> 15 | 12, 17, 18, 19 | 7 taşınan | 690 | 1, 2, 3, 4, 6, 8, 10 | 0/0 | - | - |
| 19 | harita_stage9_donus | serbest | 4 | 4 | 17 -> 13 | 12, 15, 16, 17 | 7 taşınan | 554 | 1, 3, 5, 6, 10 | 0/0 | - | - |
| 20 | harita_stage11_donus | serbest | 4 | 3 | 19 -> 11 | 5, 6, 8, 11, 12, 14, 15, 18 | 3 taşınan | 906 | 1, 2, 3 | 0/0 | - | - |
| 21 | harita_stage4_donus | serbest | 4 | 2 | 17 -> 13 | 14, 15, 16, 17 | 7 taşınan | 487 | 1, 3, 4, 5, 11 | 2/0 | - | [5, 11] |
| 22 | harita_stage2_tam | ihtiyatli | 4 | 0 | 11 -> 7 | 3, 6, 8, 11 | - | - | - | 0/0 | - | - |
| 23 | harita_stage9_tam | ihtiyatli | 3 | 7 | 17 -> 14 | 1, 6, 16 | 2:10, 8:10 | - | - | 0/2 | [(3, 5)] | - |
| 24 | harita_stage11_tam | ihtiyatli | 3 | 4 | 19 -> 16 | 5, 7, 18 | 9:10 | - | - | 0/0 | - | - |
| 25 | harita_stage4_tam | ihtiyatli | 3 | 2 | 17 -> 14 | 13, 16, 17 | 5:10 | - | - | 2/0 | - | [8, 11] |
| 26 | harita_stage10_tam | ihtiyatli | 3 | 2 | 15 -> 12 | 1, 3, 15 | 11:10 | - | - | 0/0 | - | - |
| 27 | harita_stage8_donus | serbest | 3 | 2 | 19 -> 15 | 13, 14, 17, 18 | 9 taşınan | 716 | 2, 4, 5, 6, 7, 9, 12 | 0/0 | - | - |
| 28 | harita_stage14_donus | serbest | 1 | 9 | 20 -> 6 | 4, 5, 7, 8, 9, 10, 11, 12, 14, 15, 16, 18, 19, 20 | 3 taşınan | 1105 | 1, 2, 3 | 0/0 | - | - |
| 29 | harita_stage1_tam | ihtiyatli | 1 | 0 | 12 -> 11 | 10 | - | - | - | 0/0 | - | - |
| 30 | harita_stage3_tam | ihtiyatli | 1 | 0 | 13 -> 12 | 13 | - | - | - | 0/0 | - | - |
| 31 | harita_stage2_donus | serbest | 1 | 0 | 11 -> 10 | 11 | 3 taşınan | 566 | 4 | 0/0 | - | - |
| 32 | harita_stage3_donus | serbest | 1 | 0 | 13 -> 13 | - | 6 taşınan | 401 | 1, 2, 4, 6 | 0/0 | - | - |
| 33 | harita_kizilay_tam | ihtiyatli | 0 | 5 | 12 -> 12 | - | 6:10 | - | - | 0/3 | [(5, 7), (7, 8)] | - |
| 34 | harita_stage1_donus | serbest | 0 | 0 | 12 -> 12 | - | 7 taşınan | 262 | 3, 12 | 0/0 | - | - |

## N193: G8c yerleştirici (yuva_oner.py)
Dönüş (serbest) modu artık G8c uygular: yola 120-320 (180 üstü ceza), önü kesen yuva yok (|dx|<0,9 plaka ve |dy|<1,3 plaka), giriş koşusu (her kolun ilk 380 birimi/%15) hiçbir yuvanın 345 menzilinde değil; bu kuralları bozan MEVCUT yuvalar da serbest bırakılır. Tam haritalar ihtiyatlı mod: yalnız kaldır/kaydır, G8c ihlalleri yalnız RAPORLANIR (`g8c_once`/`g8c_sonra`). Bulgu: mevcut dönüş haritalarında yollar kısa (giriş koşusu + 345 menzil) olduğundan G8a'yı sağlayan yuva sayısı çok düşer (örn. s14 dönüş 6): G8 uyumu için yol uzatma (yeni düzen, KROKI 2 yöntemi) gerekir; yuva sayısı tek başına çözmez. Ayrıntı: `yuva_yarar/yuva_yarar_<harita>.json` alanları g8c_once/g8c_sonra.
