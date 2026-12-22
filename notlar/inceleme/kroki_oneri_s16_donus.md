# s16_donus (Kemik Ormani, bolum 32) kroki onerisi: 10 deneyde yuva alt siniri (9) tutmadi

Spec: `araclar/harita_tasarim/s16.json` (yol onayli resim harita16_tam.png'den yeniden izlendi; ZIP URETILMEDI).

## Ne yapildi
- Ana yol resimden izlendi (halka, ankraj (1809,604)); yeni kol = ALT kenardan (x~1335 dunya) kaburga kemerleri arasindan kuzeydoguya yukselip son yuruyuste ana yola katilir. Olcum: G8e %69, G8g 87 px, kavis esigi 100 (gerekceli), yaklasma sapmasi 1.3 derece. Ust kenardan (sag kemer kapisi) deneme: kale kutusuna 59 px (G8g) ve katilim yaricapi 56 -> vazgecildi.
- Yuva: en iyi 8 (deney: marj 0, odak kucultme, taht govdesi/platform/kemer engelleri azaltma, yuva_cv_min 0.07/0.078/0.085, 800-1200 deneme x 12-24 tohum). 9 alt sinirina ulasmiyor; cv_min 0.07 'gereksiz yuva' uretiyor.

## Neden
Yol halkasi (x 540..1450) ve tahtin ortada olmasi: plaka alani (x 523..1781) icinde halka-ici bolge taht+odakla dolu, halka-disi bolge dar; ikinci kol yol hucre sayisini ~%40 artirip her plakanin gorecegi hucre payini dusuruyor (cv_min).

## Alternatifler (inceleyen karari)
1. yuva_min 8: N227 alt siniri 9'u 8'e indirmek (bot kanitiyla); veya
2. Yeni kolu halkanin ICINDEN (tahta yakin) kisa tutmak (tam_disi oran >=%25 yeter): ikinci kol sol yamactan degil, halkanin ic bosluguna girip ana yola katilir -> hucre sayisi az artar; veya
3. donus resmi yeniden cizilirken plaka marji/odak (taht) kucultulur (taht odagi 140x180 birim).
