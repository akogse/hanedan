# Harita G8 yol ölçü tablosu (statik)

`python -E araclar/harita_g8.py --yaz`. ANAYASA G8 (a giriş koşusu, b alan/yol/kavis, c yuva; d önce düzen). Birim: dünya birimi, W=1920. Baseline: araclar/harita_g8_mandal.json (gerileme.py `harita_g8`: ihlal artamaz).

Kapsam: **dönüş/Sonsuz/Kızıl Ay** haritalar yeniden çizilebilir, G8 tamamı geçerli. **tam** haritalarda resim önce boyanmıştır: G8a/G8b **sınırlı** (yol uzatmak resmi yeniden boyamak demektir), G8c yuva verisi her zaman değiştirilebilir. Ölçü kısıtı: eğrilik 48 birim adımlı üç noktadan, kesişme enine >25 derece (ortak gövde/kavuşma sayılmaz), alan% = yol+yuva x genişliği / dünya genişliği, avlu% = kale kutusu / dünya alanı.

Toplam ihlal: **341**; G8 ile uyumlu 0/34: -

| harita | tur | kol | uzun/W | min yarıçap | giriş sn (ölçülen/gereken) | kesişme | düğüm | alan% | avlu% | yuva ihlal/yuva | ihlal | öneri |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| harita_stage12_tam | tam | 3 | 1.16 | 46 | 0.0/3.6 2.0/3.7 0.0/3.4 | 6 | 0 | 81 | 6.6 | 6/20 | **19** | tam: G8a/G8b sınırlı (resim sabit; yuva kaydırma/kaldırma + gerekirse yeniden boyama); tam: alan/avlu sınırlı; yuva_oner.py (6 yuva) |
| harita_stage12_donus | donus | 3 | 1.1 | 52 | 0.0/3.4 1.9/3.5 0.0/3.2 | 4 | 0 | 81 | 6.6 | 6/20 | **17** | yol uzatma/yeniden çizim; yeniden tasarım (alan/avlu); yuva_oner.py (6 yuva) |
| harita_stage14_tam | tam | 3 | 1.07 | 38 | 0.0/3.4 0.0/3.0 0.0/3.0 | 2 | 0 | 83 | 6.6 | 6/20 | **15** | tam: G8a/G8b sınırlı (resim sabit; yuva kaydırma/kaldırma + gerekirse yeniden boyama); tam: alan/avlu sınırlı; yuva_oner.py (6 yuva) |
| harita_stage15_donus | donus | 2 | 1.18 | 30 | 0.0/3.6 0.6/3.8 | 2 | 0 | 83 | 6.6 | 7/20 | **15** | yol uzatma/yeniden çizim; yeniden tasarım (alan/avlu); yuva_oner.py (7 yuva) |
| harita_stage16_donus | donus | 2 | 1.09 | 49 | 0.4/3.4 0.2/3.5 | 0 | 0 | 86 | 6.6 | 10/21 | **15** | yol uzatma/yeniden çizim; yeniden tasarım (alan/avlu); yuva_oner.py (10 yuva) |
| harita_stage10_donus | donus | 2 | 1.24 | 27 | 0.0/3.6 1.7/4.0 | 1 | 0 | 83 | 6.6 | 7/18 | **14** | yol uzatma/yeniden çizim; yeniden tasarım (alan/avlu); yuva_oner.py (7 yuva) |
| harita_stage8_tam | tam | 2 | 1.16 | 52 | 0.6/3.6 0.0/3.7 | 1 | 0 | 83 | 6.6 | 6/19 | **13** | tam: G8a/G8b sınırlı (resim sabit; yuva kaydırma/kaldırma + gerekirse yeniden boyama); tam: alan/avlu sınırlı; yuva_oner.py (6 yuva) |
| harita_stage13_donus | donus | 1 | 1.13 | 46 | 0.7/3.6 | 0 | 0 | 88 | 6.6 | 8/19 | **12** | yol uzatma/yeniden çizim; yeniden tasarım (alan/avlu); yuva_oner.py (8 yuva) |
| harita_stage16_tam | tam | 2 | 1.24 | 58 | 0.0/3.6 0.7/4.0 | 0 | 0 | 81 | 6.6 | 6/21 | **12** | tam: G8a/G8b sınırlı (resim sabit; yuva kaydırma/kaldırma + gerekirse yeniden boyama); tam: alan/avlu sınırlı; yuva_oner.py (6 yuva) |
| harita_stage6_tam | tam | 2 | 1.13 | 40 | 0.0/3.6 0.0/3.0 | 2 | 0 | 83 | 6.6 | 4/17 | **12** | tam: G8a/G8b sınırlı (resim sabit; yuva kaydırma/kaldırma + gerekirse yeniden boyama); tam: alan/avlu sınırlı; yuva_oner.py (4 yuva) |
| harita_stage14_donus | donus | 3 | 1.03 | 36 | 0.0/3.3 0.0/3.0 0.4/3.0 | 3 | 0 | 81 | 6.6 | 1/20 | **11** | yol uzatma/yeniden çizim; yeniden tasarım (alan/avlu); yuva_oner.py (1 yuva) |
| harita_stage5_donus | donus | 1 | 1.14 | 50 | 0.7/3.7 | 0 | 0 | 92 | 4.4 | 8/17 | **11** | yol uzatma/yeniden çizim; yuva_oner.py (8 yuva) |
| harita_stage7_tam | tam | 2 | 1.13 | 68 | 0.0/3.6 0.0/3.6 | 0 | 0 | 83 | 6.6 | 5/19 | **11** | tam: G8a/G8b sınırlı (resim sabit; yuva kaydırma/kaldırma + gerekirse yeniden boyama); tam: alan/avlu sınırlı; yuva_oner.py (5 yuva) |
| harita_stage8_donus | donus | 2 | 1.25 | 41 | 0.5/4.0 0.0/3.8 | 2 | 0 | 82 | 6.6 | 3/19 | **11** | yol uzatma/yeniden çizim; yeniden tasarım (alan/avlu); yuva_oner.py (3 yuva) |
| harita_stage15_tam | tam | 2 | 1.1 | 54 | 0.0/3.5 0.6/3.5 | 0 | 0 | 88 | 6.6 | 5/20 | **10** | tam: G8a/G8b sınırlı (resim sabit; yuva kaydırma/kaldırma + gerekirse yeniden boyama); tam: alan/avlu sınırlı; yuva_oner.py (5 yuva) |
| harita_stage4_donus | donus | 2 | 1.05 | 58 | 0.0/3.3 0.8/3.4 | 0 | 0 | 85 | 6.6 | 4/15 | **10** | yol uzatma/yeniden çizim; yeniden tasarım (alan/avlu); yuva_oner.py (4 yuva) |
| harita_stage6_donus | donus | 2 | 1.04 | 49 | 0.0/3.3 0.0/3.0 | 0 | 0 | 81 | 5.0 | 5/17 | **10** | yol uzatma/yeniden çizim; yeniden tasarım (alan/avlu); yuva_oner.py (5 yuva) |
| harita_stage10_tam | tam | 2 | 1.2 | 43 | 0.0/3.6 1.0/3.8 | 0 | 0 | 81 | 6.6 | 3/15 | **9** | tam: G8a/G8b sınırlı (resim sabit; yuva kaydırma/kaldırma + gerekirse yeniden boyama); tam: alan/avlu sınırlı; yuva_oner.py (3 yuva) |
| harita_stage13_tam | tam | 1 | 1.2 | 25 | 0.0/3.8 | 0 | 0 | 90 | 4.4 | 6/19 | **9** | tam: G8a/G8b sınırlı (resim sabit; yuva kaydırma/kaldırma + gerekirse yeniden boyama); yuva_oner.py (6 yuva) |
| harita_stage2_tam | tam | 1 | 1.17 | 42 | 0.0/3.8 | 0 | 0 | 78 | 6.6 | 4/11 | **9** | tam: G8a/G8b sınırlı (resim sabit; yuva kaydırma/kaldırma + gerekirse yeniden boyama); tam: alan/avlu sınırlı; yuva_oner.py (4 yuva) |
| harita_stage5_tam | tam | 1 | 1.09 | 24 | 0.1/3.5 | 0 | 0 | 91 | 5.7 | 6/17 | **9** | tam: G8a/G8b sınırlı (resim sabit; yuva kaydırma/kaldırma + gerekirse yeniden boyama); yuva_oner.py (6 yuva) |
| harita_stage7_donus | donus | 2 | 1.16 | 36 | 0.0/3.7 0.0/3.7 | 1 | 0 | 95 | 5.0 | 4/19 | **9** | yol uzatma/yeniden çizim; yuva_oner.py (4 yuva) |
| harita_stage99_tam | tam | 2 | 1.16 | 37 | 0.0/3.7 0.0/3.7 | 1 | 0 | 94 | 4.4 | 4/22 | **9** | tam: G8a/G8b sınırlı (resim sabit; yuva kaydırma/kaldırma + gerekirse yeniden boyama); yuva_oner.py (4 yuva) |
| harita_stage9_donus | donus | 1 | 1.2 | 28 | 0.0/3.8 | 0 | 0 | 84 | 6.6 | 4/17 | **9** | yol uzatma/yeniden çizim; yeniden tasarım (alan/avlu); yuva_oner.py (4 yuva) |
| harita_stage11_donus | donus | 1 | 1.12 | 28 | 0.4/3.6 | 0 | 0 | 84 | 5.0 | 4/19 | **8** | yol uzatma/yeniden çizim; yeniden tasarım (alan/avlu); yuva_oner.py (4 yuva) |
| harita_stage4_tam | tam | 2 | 1.22 | 33 | 0.0/3.8 0.7/3.9 | 1 | 0 | 89 | 5.0 | 3/15 | **8** | tam: G8a/G8b sınırlı (resim sabit; yuva kaydırma/kaldırma + gerekirse yeniden boyama); yuva_oner.py (3 yuva) |
| harita_stage9_tam | tam | 1 | 1.12 | 48 | 0.4/3.6 | 0 | 0 | 81 | 6.6 | 3/17 | **8** | tam: G8a/G8b sınırlı (resim sabit; yuva kaydırma/kaldırma + gerekirse yeniden boyama); tam: alan/avlu sınırlı; yuva_oner.py (3 yuva) |
| harita_stage1_tam | tam | 1 | 1.29 | 54 | 1.2/4.1 | 0 | 0 | 82 | 6.6 | 1/12 | **6** | tam: G8a/G8b sınırlı (resim sabit; yuva kaydırma/kaldırma + gerekirse yeniden boyama); tam: alan/avlu sınırlı; yuva_oner.py (1 yuva) |
| harita_stage2_donus | donus | 1 | 1.09 | 39 | 0.2/3.5 | 0 | 0 | 82 | 6.6 | 1/11 | **6** | yol uzatma/yeniden çizim; yeniden tasarım (alan/avlu); yuva_oner.py (1 yuva) |
| harita_stage3_donus | donus | 2 | 1.3 | 42 | 0.0/3.6 0.0/4.2 | 1 | 0 | 89 | 5.7 | 1/13 | **6** | yol uzatma/yeniden çizim; yuva_oner.py (1 yuva) |
| harita_stage3_tam | tam | 2 | 1.22 | 45 | 0.0/3.9 0.0/3.9 | 1 | 0 | 92 | 4.4 | 1/13 | **6** | tam: G8a/G8b sınırlı (resim sabit; yuva kaydırma/kaldırma + gerekirse yeniden boyama); yuva_oner.py (1 yuva) |
| harita_kizilay_tam | tam | 1 | 1.15 | 44 | 1.2/3.7 | 0 | 0 | 82 | 6.6 | 0/12 | **5** | tam: G8a/G8b sınırlı (resim sabit; yuva kaydırma/kaldırma + gerekirse yeniden boyama); tam: alan/avlu sınırlı |
| harita_stage11_tam | tam | 1 | 1.47 | 27 | 0.0/4.7 | 0 | 0 | 92 | 4.4 | 3/19 | **5** | tam: G8a/G8b sınırlı (resim sabit; yuva kaydırma/kaldırma + gerekirse yeniden boyama); yuva_oner.py (3 yuva) |
| harita_stage1_donus | donus | 1 | 1.65 | 78 | 0.5/5.3 | 0 | 0 | 99 | 4.4 | 0/12 | **2** | yol uzatma/yeniden çizim |

## Kategori toplamı

| kategori | ihlal |
|---|---|
| G8a giriş koşusu | 59 |
| G8b yol <1,4W | 32 |
| G8b kavis <120 | 34 |
| G8b kollar kesişir | 28 |
| G8b kendi üstüne düğüm | 0 |
| G8b alan <%85 | 21 |
| G8b avlu >%6 | 22 |
| G8c yuva <%8 | 145 |
