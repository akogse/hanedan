# N335 kapi onu zikzagi: h15t ve h04d duzeldi, h11t KALDI
Neden: yol, boyali yolun kopru ayagina en yakin noktasinda (kapinin otesinde) kesiliyor, sonra gerideki avlu.yol noktasina donup kapiya geliyordu.
Cozum: yol kapiya donecegi yerde doner. Kisalan boy mesafe tablosuna yayilir: dusman son bolumde yumusakca yavaslar, en cok x0,75. Toplam yol uzunlugu ve kapiya varis suresi ayni. TABLO.zor, hiz kurallari, kayit ayni. ?yolduz=0 eski yol.
## Hiz
- Hesap (araclar/n335_yol_test.js): en yavas h15t 0,750, h04d 0,743 / 0,745; 30 birimde en buyuk degisim 0,015. Yavaslama h15t'de 4866'nin 3210'unda, h04d'de 3733'un 1830'unda ve 3362'nin 1440'inda basliyor: yolun son ucte biri ile yarisindan fazlasi.
- Oyunda (hareket.json, 0,5 sn pencere): goblin h15t 50 > 37 birim/sn, h04d 50 > 37; ucan (raven) 78 > 58. Mesafe hizi sabit (49,3 / 78,2). Ardisik pencerelerde en buyuk fark %7-17; bu kare zamanlamasi ve viraj kirisi, hesapta basamak yok.
- Art arda 3 kare (0,35 sn): h15t_seri1-3, h04d_seri1-3: dusman kapiya geri donmeden yuruyor, sur onu kesmiyor.
## Denge, 10 tohum (once > sonra; once = dbfc2622)
| harita | kip | tohum | gecti | yildiz | kale cani % | hasar yer | hasar ucan | dalga | yol |
|---|---|---|---|---|---|---|---|---|---|
| h15t | usta | 10 10 | 10 > 10 | 3.0 > 3.0 | 100.0 > 100.0 | 0.0 > 0.0 | 0.0 > 0.0 | 14.0 > 14.0 | [4866] [4866] 0 0
| h15t | orta | 10 10 | 1 > 3 | 1.0 > 1.0 | 8.8 > 11.2 | 14.1 > 13.3 | 10.6 > 10.2 | 12.4 > 12.9 | [4866] [4866] 0 0
| h04d | usta | 10 10 | 10 > 10 | 1.0 > 1.0 | 100.0 > 100.0 | 0.0 > 0.0 | 0.0 > 0.0 | 7.0 > 7.0 | [3733, 3362] [3733, 3362] 0 0
| h04d | orta | 10 10 | 10 > 10 | 1.0 > 1.0 | 98.1 > 100.0 | 0.4 > 0.0 | 0.0 > 0.0 | 7.0 > 7.0 | [3733, 3362] [3733, 3362] 0 0

h15t orta kipte gecis 1 > 3: eski deger zaten 1/10, kale cani farki +2,4 puan.
## h11t neden kaldi
Kisalan boy 694 / 697 birim (h15t 354, h04d 409 / 401). x0,75 siniri ve yumusak gecisle 2777 / 2787 birimlik yavaslama gerekir, duz yolun kendisi 2678 / 3016: sigmiyor. Boyu basa ekleme denendi (yol_bot_stage11_tam_bastan_uzatma.json): orta 10/10 > 8/10, kale cani %79,5 > %47,7. Eski yol kaldi.
## h10d (takim acik, zikzak yok), 10 tohum, takim kapali > acik
usta 10/10 > 10/10, kale cani %85 > %85, ucan hasar 4,2 > 4,2; orta 0/10 > 1/10, kale cani %0 > %1,5, ucan 13,4 > 5,3, yer 6,9 > 14,9.
