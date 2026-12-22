
## N182: geri_sayim_halkasi yeniden istek (yatak ve dolgu AYRI)
Gelen `geri_sayim_halkasi.png` tek parça: boş yatak + dolgulu ark (~%75) birlikte pişmiş; oyundaki geri sayım (ikinci şans, dalga borusu) kodla ilerleyen ark ister, sabit ark yanlış değer gösterir. Kodla çözülemez (ark çizmek çizim sayılır); iki görsel gerekir.
ISTEM (ChatGPT, ortak stil notu + macenta zemin; 2 hücre yan yana 1536x768, hücre 768x768, her hücre tam daire, ortada macenta boş yuva):
 H1 BOŞ YATAK: süslü altın halka, safir köşe elmasları, halka içinde BOŞ koyu mor-lacivert oluk (ark YOK, dolgu YOK), ortası düz macenta.
 H2 DOLU ARK DOLGUSU: AYNI halka, ayni boyut/kamera; oluğun TAMAMI parlak altın dolgu (tam daire), süs ve elmaslar H1 ile birebir aynı konumda.
Dosyalar: `geri_sayim_yatak.png`, `geri_sayim_dolgu.png` (512x512, saydam). Kod: yatak her zaman; dolgu GeometryMask (daire dilimi) ile açıya göre gösterilir (hl.arc kodu 25756/27522 yerine). Hücreler birbirine göre hizalı olmalı (süs konumu piksel piksel aynı).
