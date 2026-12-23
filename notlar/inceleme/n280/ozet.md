# N280 ozet: kule yerleri taramasi

SAHNE OKUMASI (toplu): oyuncu bu haritalarin cogunda kuleleri yolun ic cebine/virajlara koyar ve plakalar oraya konmus; ama girislerde (sol kenardaki yol baslangiclari, ozellikle iki kollu haritalar) uzun korumasiz yol, bunun yaninda S cebinde 4-8 plakanin birbirinin ustune yigildigi haritalar (stage10, stage4 maden, stage1/2d) var. 0% plaka ("yola bakmayan") 8 haritada. Bos zemin cogu haritada var, ama bazilarinda (stage4, stage3d) yeni plaka yeri resimde yok.

Yontem: B+ 844x390 gorunum (onayli resim), okcu menzili 300 birim, kapsama = yol noktalarinin menzilde olma orani. Her sayfa notlar/inceleme/n280/<harita>.jpg; sayisal veri <harita>.hesap.json; kroki kolu verisi veri/ (cross-check). Kirmizi: kapsama <%6 ya da yuvanin kapsadigi noktalarin >%80'i zaten >=4 kuleyle kapli; yesil: korumasiz (<=1 kule) yolu en cok kazandiran duz zemin (yola 70-130 br). Yuva TABLO koordinatlari; plaka resimle uyumu goz kontroluyle (stage12_donus uyumsuz).

| harita | sorunlu yuva (kirmizi) | eksik yer | duzeltme gerekir mi? | oneri | avlu genislet (G_max<815) | video 4 durumu |
|---|---|---|---|---|---|---|
| kizilay_tam | [7, 8, 9] | sol-ust giris | HAYIR (kod) | yuva listesi duzelt, resim degismez | - | - |
| stage10_donus | [2, 3, 4, 9, 11, 12] | iki giris kolu | EVET | 3-4 plaka giris kollarina; avlu genislet | EVET (G_max 680) | - |
| stage10_tam | [1, 4, 7, 8, 9, 10, 11, 12] | sol giris yolu | EVET | S yigininden 3-4 plaka sol girise; avlu genislet | EVET (G_max 500) | - |
| stage11_donus | - | - | yeni resim bekleniyor (eski TABLO verisi gecersiz) | resim gelince tekrar | - | - |
| stage11_tam | - | sol-alt giris, kripta ustu (kucuk) | HAYIR | - | hayir (840) | h11t: duzeltme yok -> GIDEBILIR (avlu 840 sigar) |
| stage12_donus | [3, 4, 9, 10] | sol-ust kol, sol-alt kol | EVET | siper yanindaki fazla plakalar sol kollara; etiketsiz 12. plaka (TABLO uyumsuz) | - | - |
| stage12_tam | - | - | yeni resim bekleniyor (eski TABLO verisi gecersiz) | resim gelince tekrar | - | - |
| stage13_donus | - | sol-ust giris, alt kavsak | AVLU | yalniz avlu genisletme | EVET (G_max 500) | - |
| stage13_tam | - | sol-ust giris | AVLU | yuva tamam; yalniz avlu genisletme | EVET (G_max 500) | - |
| stage14_donus | - | - | yeni resim bekleniyor (eski TABLO verisi gecersiz) | resim gelince tekrar | - | - |
| stage14_tam | [5, 10] | sol-alt kose | KUCUK | kapi yani 0% + 11% plaka tasi | hayir (900) | - |
| stage15_donus | [5, 6] | sol giris, kapi onu sapak | EVET | 2 plaka (9 alt sinir) + avlu genislet | EVET (G_max 440) | h15d: duzeltme GEREKIR + avlu genislet -> BEKLER |
| stage15_tam | - | sol-ust giris, alt viraj | KUCUK | sag sira 2 plaka yola yaklas; avlu 800 | EVET (G_max 800) | - |
| stage16_donus | - | - | yeni resim bekleniyor (eski TABLO verisi gecersiz) | resim gelince tekrar | - | - |
| stage16_tam | [5, 11] | sol-alt giris, kale onu viraj | EVET | 2 plaka (0%) tasi | - | - |
| stage1_donus | [5, 8, 9] | iki giris kolu | EVET | S cebi 3 kirmizi plakadan 2 giris kollarina | - | - |
| stage2_donus | [10, 12] | iki giris kolu, kapi onu son parca | EVET | 2 plaka sol girise | EVET (G_max 700) | - |
| stage2_tam | [3, 7, 12] | sol duz yol (tarla), +%20 x3 | EVET | 3 kirmizi plaka sol tarla kenarina tasi | EVET (G_max 500) | - |
| stage3_donus | - | yok (kapsam %100) | EVET (resim) | buz ustu/orman plakalari duz zemine; plaka zemini + yol sonu duzelt | - | - |
| stage3_tam | [8] | sol-ust giris, sol viraj dis | EVET | sag-ust 0% plaka + 1 plaka sol viraja | EVET (G_max 760) | - |
| stage4_donus | [2, 3, 4, 5, 6, 9] | iki giris yolu + kopru oncesi | EVET | sag-ust maden 5-6 plaka sol girise, zemin ciz | EVET (G_max 640) | - |
| stage4_tam | [5, 8, 9, 11, 12] | nehir kiyisi (zemin yok) | EVET | nehir kiyisi plaka zemini ciz, ust sira 3 plaka kaldir | EVET (G_max 700) | - |
| stage5_donus | - | - | yeni resim bekleniyor (eski TABLO verisi gecersiz) | resim gelince tekrar | - | - |
| stage5_tam | [9] | sol dikey kol, sag U, kapi onu | EVET | 2% plaka sol kola, 6% plaka sag U; 9 alt sinir | EVET (G_max 680) | - |
| stage6_donus | [2, 3, 7] | sol giris, kavsak, alt yol | EVET | 3 kirmizi plaka alt yola/kavsaga (kapi onu dar) | EVET (G_max 380) | h06d: duzeltme GEREKIR -> BEKLER |
| stage6_tam | [2, 3, 7] | baslangic, alt duz yol | EVET | 3 kirmizi plaka alt yola/basa | EVET (G_max 480) | - |
| stage7_donus | [6, 10] | sol-alt cep, dogu yayi | EVET (h07d listede) | 2 plaka sol-alt cebe; avlu genislet | EVET (G_max 660) | h07d: duzeltme GEREKIR (listede) -> BEKLER |
| stage7_tam | - | dogu yayi, alt yol, sol-alt cep | EVET | ust sira 3 plaka dogu yayina; avlu genislet | EVET (G_max 660) | - |
| stage8_donus | - | - | yeni resim bekleniyor (eski TABLO verisi gecersiz) | resim gelince tekrar | - | - |
| stage8_tam | - | - | yeni resim bekleniyor (eski TABLO verisi gecersiz) | resim gelince tekrar | - | - |
| stage99_tam | - | - | yeni resim bekleniyor (eski TABLO verisi gecersiz) | resim gelince tekrar | - | - |
| stage9_donus | - | - | yeni resim bekleniyor (eski TABLO verisi gecersiz) | resim gelince tekrar | - | - |
| stage9_tam | [3] | ust yatay yol | EVET | krater 0% plaka ust yola; avlu genislet | EVET (G_max 640) | - |

Kural: duzeltme gereken haritalar N276 kale boyu sonrasi TEK pakette (yuva + avlu genisletme tek istem). Video 4 (h11t gider; h06d, h07d, h15d bekler). Sayfalar 1:1 gozle bakildi (stage2-16 ve kizilay); 9 harita (stage5/8/9/11/16_donus, stage8/12/14_tam eski plaka, stage99) yeni resim bekliyor: sayfalari eski veriyle uretildi, yorumsuz.
