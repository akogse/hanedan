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

# N266 GUNCELLEME: kalan yuvalar icin duzeltme onerisi (B+ 0,8 + E)

Arac: `araclar/duzeltme2_genel.py <anahtar> [--yasak "x0,y0,x1,y1;..."] [--maske canli/..._maske.png]` (TABLO spots/paths/castle; en kucuk tasima; kurallar: B+ madde 1 (3 ekran) + madde 3 (kale alt HUD), yakin_mi (SERT N249 dikey + elips), yola >=72 px, kale kutusu/yasak/video maskesi disinda, yuva >= 9, G8h olcumu). Her harita `duzeltme_paketi_2/<harita>/oneri.json` (+ isaretli resim).

| harita | asama | karar | yuva (mevcut -> yeni) | madde 1 sonra (844/667/1050) | madde 3 sonra | G8h bos aday (mevcut -> yeni) | kapsama (mevcut -> yeni) |
|---|---|---|---|---|---|---|---|
| stage7_donus | ONAYLI resim (s7d, gelen/harita07_donus.png), videosuz | DUZELTME + E (birlesik ZIP) | 10 -> 10 | - / - / - | 0.0 | 15 -> 4 | 0.389 -> 0.366 |
| stage14_tam | ONAYLI resim (h14t, tablo_stage14_tam_boyali), VIDEOLU | DUZELTME + E (birlesik ZIP) | 12 -> 11 | - / - / - | 0.0 | 33 -> 0 | 0.701 -> 0.641 |
| stage5_tam | ONAYLI resim (h05t, boyali), VIDEOLU | YUVA TASIMAYLA COZULMEZ | 9 -> 9 | - / - / - | 0.0 | 3 -> 236 | 0.415 -> 0.322 |
| stage3_donus | KROKI (plakaBoyali degil; kroki spec) | KROKI KOLU SPEC DEGISIKLIGI (ZIP degil) | 13 -> 13 | - / - / - | 0.0 | 0 -> 0 | 0.704 -> 0.701 |
| stage9_donus | KROKI (plakaBoyali degil; kroki spec) | KROKI KOLU SPEC DEGISIKLIGI (ZIP degil) | 17 -> 16 | - / - / - | 0.0 | 0 -> 0 | 0.686 -> 0.597 |
| stage11_donus | KROKI (plakaBoyali degil; kroki spec) | KROKI KOLU SPEC DEGISIKLIGI (ZIP degil) | 19 -> 17 | - / - / - | 0.0 | 0 -> 0 | 0.809 -> 0.792 |
| stage16_donus | KROKI (plakaBoyali degil; kroki spec) | KROKI KOLU SPEC DEGISIKLIGI (ZIP degil) | 21 -> 19 | - / - / - | 0.0 | 0 -> 0 | 0.697 -> 0.821 |
| stage99_tam | KROKI (plakaBoyali degil; kroki spec) | KROKI KOLU SPEC DEGISIKLIGI (ZIP degil) | 24 -> 21 | - / - / - | 0.0 | 0 -> 0 | 0.724 -> 0.743 |
| stage8_donus | KROKI (plakaBoyali degil; kroki spec) | KROKI KOLU SPEC DEGISIKLIGI (ZIP degil) | 19 -> 18 | - / - / - | 0.0 | 0 -> 0 | 0.738 -> 0.695 |

Not (stage5_tam): tablo yalniz bilgi icin; hareket listesi UYGULANMAMALI (karar: yuva tasimayla cozulmez).

## Boyali (ONAYLI) haritalar: birlesik ZIP
- `stage7_donus_e_duzeltme.zip` (s7d, videosuz): yuva 2 (1304,-88)->(1304,152), yuva 3 (1576,-94)->(1576,166): iki yesil havuzun ustu; ressama "havuzlar kaldirilsin, duz zemin, plaka cizilsin". G8h bos aday 15 -> 4, kapsama 0,389 -> 0,366.
- `stage14_tam_e_duzeltme.zip` (h14t, VIDEOLU): yuva 1 (186,-42)->(246,578), yuva 2 (931,15)->(631,695), yuva 3 (604,108) KALDIR -> 11 yuva. Yeni yerler video maskesiyle ortusmez.
- `h09_e_duzeltme.zip`, `s7_e_duzeltme.zip`: onceki rapor.
- `stage5_tam`: duzeltme ZIP YOK (cozum yuva tasima degil); standart E ZIP kullanilabilir ama madde 3 acik: karar bekliyor.

## Kroki asamasindaki haritalar: kroki kolu SPEC DEGISIKLIGI listesi (ZIP degil)
Bu haritalar `plakaBoyali` degil (kroki yuva spec`i). Degisiklik dunya koordinatinda (1536 px degil), eski -> yeni. Yuva sayisi 13-24 (N227 12 sinirinin ustu: kroki asamasi, spec yeniden tasarlanirken gozetilmeli).
- **stage3_donus** (13 -> 13; B+ sonrasi kalan yuva yok): yuva 2: [186, 464] -> [246, 864]; yuva 12: [1566, 440] -> [1366, 980]
- **stage9_donus** (17 -> 16; B+ sonrasi kalan yuva yok): yuva 14: [1446, 297] -> KALDIR
- **stage11_donus** (19 -> 17; B+ sonrasi kalan yuva yok): yuva 3: [318, 446] -> KALDIR; yuva 7: [786, 470] -> KALDIR
- **stage16_donus** (21 -> 19; B+ sonrasi kalan yuva yok): yuva 4: [330, 300] -> KALDIR; yuva 5: [702, 1104] -> [582, 1084]; yuva 7: [762, 360] -> [562, 440]; yuva 9: [990, 300] -> [790, 780]; yuva 13: [1218, 348] -> KALDIR; yuva 16: [1506, 324] -> [1706, 424]
- **stage99_tam** (24 -> 21; B+ sonrasi kalan yuva yok): yuva 2: [246, 275] -> KALDIR; yuva 5: [534, 299] -> [734, 699]; yuva 9: [834, 323] -> KALDIR; yuva 12: [1206, 347] -> KALDIR; yuva 16: [1578, 359] -> [1778, 419]; yuva 19: [1758, 251] -> [2058, 451]
- **stage8_donus** (19 -> 18; B+ sonrasi kalan yuva yok): yuva 5: [342, 188] -> KALDIR; yuva 6: [558, 260] -> [858, 940]; yuva 8: [798, 248] -> [1098, 888]; yuva 17: [1650, 320] -> [1590, 360]

s9d ([14] @1050) ve s11d ([3,8] @1050) onerileri yukarida: kroki koluna aktarilacak (s9d: yuva 14 kaldir; s11d: yuva 3 ve 7 kaldir, kapsama 0,81 -> 0,79).

## Yeni resimler baglaninca kapananlar (h08t, h12t, h14d_v2)
stage8_tam / stage12_tam / stage14_donus eski yuvalari yerine bekleyen v1/v2 resimleri baglaninca B+ + E ile mevcut (duzeltmesiz) plaka setiyle ve duzeltme_paketi_1 setiyle madde 1 ve 3 TEMIZ (3 ekran): teyit edildi (yukaridaki ilk tablo). Duzeltme gerekmez, standart E ZIP.

## Video / maske kontrolu (plaka bolgesi videoyla cakisir mi)
Yontem: `canli/tablo_<img>_maske.png` alfa kanali (>128 = canli katman gorunur), harita dunyasina (G) oturtulur, plaka elipsi (135x70 birim) icinde canli alan orani. Maske statiktir (video kareleri degisir ama maske degismez): cakisma varsa TUM karelerde plaka bolgesinde video gorunur.

| harita (videolu) | maske canli alan | MEVCUT plaka elipslerinde canli oran | duzeltme sonrasi yeni yerlerde | sonuc |
|---|---|---|---|---|
| stage9_tam (h09) | %14 | 0 (11 yuvanin hepsi) | 0, 0 | SORUN YOK: plaka bolgeleri maske disinda; video yeniden yapilmaz |
| stage7_tam (s7) | %9 | 0 (11 yuvanin hepsi) | yeni yer yok (yuva 1,2 kaldirilir) | SORUN YOK |
| stage14_tam (h14t) | %18 | 0 (12 yuvanin hepsi) | 0,0 (yeni yerler 246,578 ve 631,695); ilk aday (724,828) %64 cakisiyordu: araca maske kapisi eklendi, elendi | SORUN YOK (yalniz maskeli aday secimi) |
| stage5_tam (h05t) | %11 | 0 (9 yuvanin hepsi) | duzeltme yok | SORUN YOK |

Sonuc: videolu 4 haritada (h09, s7, h14t, h05t) plaka bolgeleri video maskesinin DISINDA; plaka tasima/kaldirma videoyu yeniden yapmayi gerektirmez. (stage7_tam eski kayit `stage7_tam` degil `stage7_tam_boyali` maskesi kullanildi.)

