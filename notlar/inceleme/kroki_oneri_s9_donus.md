# s9_donus (Lav Yarigi, bolum 19-20) kroki onerisi: bot kaniti tutmadi (ZIP URETILMEDI)

Spec: `araclar/harita_tasarim/s9.json` (yol onayli resim harita09_tam.png'den izlendi: x=1.5*px, y=1.5*py-240; ana yol uzunlugu 5424 = 2,8 W). Paket klasoru: `notlar/inceleme/paket11/s9_donus/` (G8 ihlalsiz, ZIP yok).

## Olcum (hepsi gecti)
G8e %35 (yeni ALT kol: alt kenardan, mezar sirasi arasindan kuzeybatiya, alt yuruyuste ana yola katilir), G8g 86 px, 9 yuva (gereksiz 0, okcu payi min %8,4), yaklasma sapmasi 1,3 derece. Esikler (gerekceli, onay gerekir): kavis_esik 65 (resimdeki sol alt kanca yaricapi ~74 birim).

## Neden ZIP yok: bot32 bolum 20 (Garrik, boss)
- bolum 19: `--sadece=1,3` gecti (dengeli 28/28, zirh 28/28).
- bolum 20: ayni komut dengeli 0/28 ve zirh 0/28 KAYBETTI (dalga 6/10 ve 9/10); `--hepsi` kosusunda dengeli 1/28 ve zirh 2/28 ile sinirda gecti (kisla 20/28). Yani yerlesim ucu ucuna, kosudan kosuya degisiyor.
- Karsilastirma: ayni bolum 20 oyunun mevcut yol/yuvasiyla `--sadece=1,3` dengeli 26/28, zirh 24/28 gecti: sorun bolum degil, bu yerlesim.
- Neden: yeni kol kisa (1972 birim) ve ilk menzile 684 birim; bolum 20'de zirhli haydut bu kolda 1,9 sn'de kaleye 70 birim yaklasti. Uzun ana yol (5424) yuva cv_min'i dusuruyor: 12 yuva icin cv_min 0,072'de 2 'gereksiz' yuva (G8c), 0,085'te 7 yuva; 0,078'de 9 yuvaya ancak ulasildi.

## Oneriler (inceleyen karari)
1. Yeni kolu UZAT: alt kenardan degil sag alt kosegeden girip alt yuruyusu uzun kat ettir (>=3000 birim) ya da kolu ana yolun ORTA bacagina katilacak sekilde (alt yuruyus yerine) yeniden ciz; ilk menzile >=900 birim.
2. veya yuva_min 9 + bolum 20 icin ek yuva (11-12) ve G8c 'gereksiz' esigini tek yuva icin gevset.
3. veya ikinci kolu yalniz bolum 19 icin kullan (bolum 20 ana yola dusur): sefer_bolumleri(9,'donus') = [19,20] oldugundan yol_19/yol_20 ayri verilebilir.
