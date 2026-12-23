# Duzeltme paketi 2 OZET (B+ 0,8 + E genisletme ile yeniden hesap)

Model: `araclar/bplus_model.py` (n260 model.js + n260-secenek oyun.js setupCamera B+ dali; tarayicisiz). Kural: kafa T=316, plaka +53, MENU_UST 110 / MENU_ALT 150, B+ zoom = min(z0, max(0,8*max(W/(G.w-2gx), H/G.h), min(zc, zr))); gx = E genisletme (397 dunya birimi; G.w 3675). Ekranlar 844x390, 667x375, 1050x450. Madde 1: plaka alt HUD / ust HUD / kafa ust HUD / ekran disi / yatay tasma; madde 3: kale alt kenari alt HUD arkasi (design px).

KRITIK BULGU: E genisletmesi (G.w 2880 -> 3675) B+ zoomunu daha dusuk yapar, bant yuksekligi buyur: n260 olcumundeki sorunlu yuvalarin cogu E ile kendiliginden gecer. Asagida E sonrasi KALANLAR.

## Sekiz duzeltme bekleyen harita

| harita | karar | mevcut yuvalarla B+ (kalan yuva) | oneri | G8h bos aday (mevcut -> oneri) |
|---|---|---|---|---|
| h09 | DUZELTME + E (birlesik ZIP `h09_e_duzeltme.zip`) | 844x390: yuva [1, 2] | yuva 1: [480, 239] -> [480, 257]; yuva 2: [1226, 233] -> [1226, 259] | 0 -> 0 |
| s7 | DUZELTME + E (birlesik ZIP `s7_e_duzeltme.zip`) | 844x390: yuva [1, 2] | yuva 1: [842, 194] -> KALDIR; yuva 2: [993, 193] -> KALDIR | 5 -> 5 |
| h11 | DUZELTME GEREKMEZ: standart E ZIP (`h11_e.zip`) | yok (madde 1+3 gecer, 3 ekran) | - | - |
| s6d | DUZELTME GEREKMEZ: standart E ZIP (`s6d_e.zip`) | yok (madde 1+3 gecer, 3 ekran) | - | - |
| s16t | DUZELTME GEREKMEZ: standart E ZIP (`s16t_e.zip`) | yok (madde 1+3 gecer, 3 ekran) | - | - |
| h14d_v2 | DUZELTME GEREKMEZ: standart E ZIP (`h14d_v2_e.zip`) | yok (madde 1+3 gecer, 3 ekran) | - | - |
| h12t_v1 | DUZELTME GEREKMEZ: standart E ZIP (`h12t_v1_e.zip`) | yok (madde 1+3 gecer, 3 ekran) | - | - |
| h08t_v1 | DUZELTME GEREKMEZ: standart E ZIP (`h08t_v1_e.zip`) | yok (madde 1+3 gecer, 3 ekran) | - | - |

Not: Duzeltme paketi 1 onerileri (T=200/pay 40 bant, 21:9 zoom 0,875 kabulu) B+ ile AZ GEREKLI: h11, s6d, s16t, h14d_v2, h12t_v1, h08t_v1 icin B+ + E ile yuva yerleri ESKI yerlerinde yeterli. `duzeltme_paketi_1/<harita>/` onerileri yedek kalir (statik bant assert yeniden kalibre edilirse kullanilir).

B+ ile model sonucu (E sonrasi, mevcut yuvalar) ayrintisi `notlar/inceleme/duzeltme_paketi_2_hesap.json`.

## B+ ile hala kalan yuvalar (34 harita, E sonrasi, MEVCUT TABLO yuvalariyla)

| harita | 844x390 | 667x375 | 1050x450 | kale alt HUD (m3) | durum |
|---|---|---|---|---|---|
| stage5_tam | - | - | - | 844x390:55.3, 667x375:1.5, 1050x450:91.7 | DUZELTME ONERISI GEREKIR (bu turda yapilmadi: resimden plaka/yol verisi ve yeni yerler cikarilmali) |
| stage7_tam | [1, 2] | - | - |  | s7: yukarida duzeltildi (yuva 1,2 kaldir) |
| stage8_tam | [3, 6, 10, 17] | - | [3, 6, 10, 17] |  | h08t_v1 yeni resim BAGLANINCA yok olur (yeni resimde 9 yuva, gecer) |
| stage3_donus | - | - | [2, 12] |  | DUZELTME ONERISI GEREKIR (bu turda yapilmadi: resimden plaka/yol verisi ve yeni yerler cikarilmali) |
| stage7_donus | [2, 3] | - | - |  | DUZELTME ONERISI GEREKIR (bu turda yapilmadi: resimden plaka/yol verisi ve yeni yerler cikarilmali) |
| stage9_tam | [1, 2] | - | - |  | h09: yukarida duzeltildi (yuva 1,2 asagi) |
| stage14_tam | - | - | - | 844x390:45.2, 1050x450:80.8 | DUZELTME ONERISI GEREKIR (bu turda yapilmadi: resimden plaka/yol verisi ve yeni yerler cikarilmali) |
| stage9_donus | - | - | [14] |  | DUZELTME ONERISI GEREKIR (bu turda yapilmadi: resimden plaka/yol verisi ve yeni yerler cikarilmali) |
| stage11_donus | - | - | [3, 8] |  | DUZELTME ONERISI GEREKIR (bu turda yapilmadi: resimden plaka/yol verisi ve yeni yerler cikarilmali) |
| stage16_donus | [4, 8, 10, 14, 18] | [6] | [4, 8, 10, 14, 18] |  | DUZELTME ONERISI GEREKIR (bu turda yapilmadi: resimden plaka/yol verisi ve yeni yerler cikarilmali) |
| stage99_tam | [2, 6, 10, 14, 19, 22] | - | [2, 6, 10, 14, 19, 22] |  | DUZELTME ONERISI GEREKIR (bu turda yapilmadi: resimden plaka/yol verisi ve yeni yerler cikarilmali) |
| stage8_donus | [5, 7, 9, 18] | - | [5, 7, 9, 18] |  | DUZELTME ONERISI GEREKIR (bu turda yapilmadi: resimden plaka/yol verisi ve yeni yerler cikarilmali) |
| stage12_tam | [5] | - | [5, 9] |  | h12t_v1 yeni resim baglaninca yok olur |
| stage14_donus | [1, 10, 14, 17] | - | [10, 14, 17] |  | h14d_v2 yeni resim baglaninca yok olur |

Duzeltme gerektiren, bu turda kapsam disi kalanlar: stage5_tam (kale alt HUD 55-92 px), stage14_tam (kale alt HUD 45-81 px), stage3_donus, stage7_donus (s7d), stage9_donus, stage11_donus, stage16_donus, stage99_tam, stage8_donus. Bunlar icin plaka/yol verisi TABLO den alinip ayni arac ile (duzeltme2_min.py genellestirilerek) uretilebilir; emir gelirse yapilir.

## Video notu
h09 (stage9_tam) ve s7 (stage7_tam) videolu: plaka tasinir/kaldirilirsa canli videonun plaka bolgesi eski plaka yerini gosterir. Duzeltilmis resim geldikten sonra video+maske plaka bolgelerinden yeniden kontrol/uretilmeli (AVLU maskesi plaka alani disinda mi): ayri is.

## Birlesik ZIP icerigi
`h09_e_duzeltme.zip`, `s7_e_duzeltme.zip`: 1 onayli resim, 2 sablon (orta duzeltilmemis), 2b isaretli sablon, 3 yan kirpma referansi, 5_duzeltme_isaretli.png (kirmizi X, yesil halka), 4_istem.txt (ustte TEK duzeltme kurali, altta genisletme istemi). Donus kontrolu: `e_orta_kontrol.py` plaka tasinan bolgelerde fark verir; esigi o yerler icin elle degerlendirin.
