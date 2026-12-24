# N246 Alt yuva bandi: secenek tablosu ve resim duzeltme listesi (N250, DENEME dallari)

Olcu: ust_guvenli_olc.py 'ALT ihlal(MENU_ALT 150)': ihlal = kule gorselinin alt kenari alt menu cubugunun (150 mantiksal px) icinde kalan px; 21:9 (1050x450, zoom 0,875) ve 19,5:9 (844x390, zoom 0,811) acilis kamerasi. 16:9 ve 4:3'te yalniz s6d (-29), h09/h11/s7... yok (yuva bandi sigiyor). Yukari cekme (px, 1536 resim olcegi) = ihlal / zoom x 0,5333. Plaka koordinati = ((x+288)x0,5333, (y+432)x0,5333).

## 1. Secenekler (olculdu/kanitlandi)

| secenek | sonuc | kanit |
|---|---|---|
| eyAlt (kamera alt siniri acmak, aynali serit) | ISE YARAMAZ | Acilis kamerasi ust hizali (cy = y0 + (H/2-MENU_UST)/z0) ve alt sinira DAYANMIYOR; alt sinir yalniz oyuncu asagi kaydirirken devreye girer. Acilis gorunumu degismez. |
| alan[1] (bant alt degeri) | ISE YARAMAZ | h09 alan [-294,1040] -> [-294,700] deneyi: 21:9 alt ihlal AYNI (-90..-254), 19,5:9 biraz kotu (-31..-182, ust marj +10). 21:9'da z0 = W/G.w (0,875) kilitli, alan[1] yalniz sigZ'yi etkiler ve sigZ < W/G.w. |
| zoom kucultmek | YASAK (yan serit) | Bandi sigdirmak icin h09 z ~ 0,615 gerekir; W/z = 4098 birim > resim genisligi 2880: her yanda ~600 birim bos serit. |
| acilis kamerasini bant ortasina almak | ISE YARAMAZ | ust yuvalar ust cubuga girer (eyUst'ten once olan hata); toplam tasma ayni (zoom sabit), yalniz hangi uc tasar degisir. |
| yuva/kule konum ofseti (kod) | UYGULANAMAZ | plaka resimde BOYALI; kuleyi plakadan yukari kaydirmak kuleyi plakanin disina cikarir (gorsel bozulur), yuva menzil/yol uzakligi da degisir. |
| MENU_ALT/UST kucultmek | KAPSAM DISI | HUD yerlesimi (tum haritalari etkiler). |
| RESIM DUZELTME (plakalari yukari cekmek / bandi kisaltmak) | TEK COZUM | asagidaki liste; karar inceleyende. |

## 2. Resim duzeltme listesi (plaka merkezi 1536 olcegi; yukari cek px: 21:9 / 19,5:9)

| harita | yuva | plaka (x, y px) | 21:9 ihlal -> yukari cek | 19,5:9 ihlal -> yukari cek |
|---|---|---|---|---|
| h09 (s9_tam, sid 17) | 5 | (1210, 628) | -90 -> 55 px | -24 -> 16 px |
| h09 (s9_tam, sid 17) | 6 | (225, 706) | -218 -> 133 px | -142 -> 93 px |
| h09 (s9_tam, sid 17) | 7 | (481, 728) | -254 -> 155 px | -176 -> 116 px |
| h09 (s9_tam, sid 17) | 8 | (616, 706) | -218 -> 133 px | -142 -> 93 px |
| h09 (s9_tam, sid 17) | 9 | (919, 721) | -242 -> 147 px | -165 -> 109 px |
| h09 (s9_tam, sid 17) | 10 | (1062, 714) | -231 -> 141 px | -155 -> 102 px |
| h11 (s11_tam, sid 21) | 8 | (441, 627) | -120 -> 73 px | -52 -> 34 px |
| h11 (s11_tam, sid 21) | 9 | (952, 627) | -120 -> 73 px | -52 -> 34 px |
| h11 (s11_tam, sid 21) | 10 | (1087, 675) | -198 -> 121 px | -125 -> 82 px |
| s6d (sid 12) | 7 | (689, 549) | -31 -> 19 px | yok |
| s6d (sid 12) | 8 | (988, 562) | -52 -> 32 px | yok |
| s6d (sid 12) | 9 | (1104, 709) | -294 -> 179 px | -213 -> 140 px |
| s7 (s7_tam, sid 13) | 8 | (580, 640) | -175 -> 107 px | -103 -> 68 px |
| s7 (s7_tam, sid 13) | 9 | (743, 696) | -267 -> 163 px | -188 -> 124 px |
| s7 (s7_tam, sid 13) | 10 | (966, 700) | -274 -> 167 px | -194 -> 128 px |
| s16 (s16_tam) | 9 | (441, 624) | -137 -> 83 px | -68 -> 45 px |
| s16 (s16_tam) | 10 | (663, 623) | -135 -> 82 px | -66 -> 43 px |
| s16 (s16_tam) | 11 | (881, 601) | -100 -> 61 px | -33 -> 22 px |
| s6 (s6_tam) | 7 | (420, 587) | -65 -> 40 px | -1 -> 1 px |
| s6 (s6_tam) | 8 | (707, 554) | -11 -> 7 px | yok |
| s6 (s6_tam) | 9 | (1005, 575) | -45 -> 27 px | yok |
| s14 (s14_tam) | 11 | (704, 583) | -37 -> 23 px | yok |
| s15 (s15_tam) | 9 | (669, 593) | -32 -> 20 px | yok |
| s15 (s15_tam) | 10 | (847, 595) | -36 -> 22 px | yok |
| s15 (s15_tam) | 11 | (1015, 596) | -37 -> 23 px | yok |

## 3. Notlar
- Yukari cekme tek basina yetmez: plakanin yukari tasindigi yerde yol/baska plaka cakismasin; h09'da alt sira plakalar yolun hemen altinda, yukari cekmek yola degiyor: bant kisaltma icin ust sira da asagi inmeli ya da yuva yerlesimi yeniden kurulmali.
- s14/s15/s6 kucuk (23-40 px) ve yalniz 21:9: 'kabul' secenegi de inceleyende (16:9/4:3 temiz).
- s7 ve h09 en agir (21:9'da 150-170 px): bu ikisi icin resim duzeltme onerilir.
- s7d ve s15d'de bu olcum yok (oyun ici sid yok); h11/s6d degerleri yeni bagli deneme verisi.
