# Paket 11c göz bulguları (N179: kale kapısı ve yol)
Ölçü ve kareler: `notlar/inceleme/kale_yol.md`, `kullanici_gorsel/n179_*.jpg`.

## Harita görseli istekleri (konum kaydırmakla kapanmayanlar; öncelik sırası)
1. **harita_stage5_tam** (bölüm 9, `tablo_stage5_tam`): üstteki belirgin boyalı yol kalenin sol kulesinde, köprü ayağından ~115 birim yukarıda bitiyor; düşmanın yürüdüğü çizgi ise alt soldaki soluk yoldan geliyor. İstek: tek yol; ya üst yol kaldırılıp alt yol belirginleştirilsin ya da yürüme çizgisi boyalı üst yola göre yeniden çizilecekse harita ona göre (kule yuvaları değişir). `n179_9_sonra_yolcizgisi.jpg`.
2. **harita_stage1_donus** (bölüm 3): yol bitişi (bit) sağ kenara çok yakın (x=2129 / 2304); kale ayağı bitten 380 birim önce duruyor, yolun kalan parçası kalenin altında. İstek: kale alanı (düzlük) ve yol sonu sola ~250 birim alınsın.
3. **harita_stage11_tam** (21), **harita_stage13_tam** (25), **harita_stage5_donus** (11), **harita_stage99_tam** (Sonsuz): kale alanı tablonun üst/yan kenarına yakın; ayak bitten 33-67 birim önce. İstek: yol sonu/düzlük tablonun içine ~60 birim alınsın (öncelik düşük, yol kaleye zaten varıyor).
Hepsinde yeni görsel gelince `python -E araclar/n179_ankraj.py --yaz` ve `gerileme.py --sec t_kapi_yol`.

## N182: geri_sayim_halkasi yeniden istek (yatak ve dolgu AYRI)
Gelen `geri_sayim_halkasi.png` tek parça: boş yatak + dolgulu ark (~%75) birlikte pişmiş; oyundaki geri sayım (ikinci şans, dalga borusu) kodla ilerleyen ark ister, sabit ark yanlış değer gösterir. Kodla çözülemez (ark çizmek çizim sayılır); iki görsel gerekir.
ISTEM (ChatGPT, ortak stil notu + macenta zemin; 2 hücre yan yana 1536x768, hücre 768x768, her hücre tam daire, ortada macenta boş yuva):
 H1 BOŞ YATAK: süslü altın halka, safir köşe elmasları, halka içinde BOŞ koyu mor-lacivert oluk (ark YOK, dolgu YOK), ortası düz macenta.
 H2 DOLU ARK DOLGUSU: AYNI halka, ayni boyut/kamera; oluğun TAMAMI parlak altın dolgu (tam daire), süs ve elmaslar H1 ile birebir aynı konumda.
Dosyalar: `geri_sayim_yatak.png`, `geri_sayim_dolgu.png` (512x512, saydam). Kod: yatak her zaman; dolgu GeometryMask (daire dilimi) ile açıya göre gösterilir (hl.arc kodu 25756/27522 yerine). Hücreler birbirine göre hizalı olmalı (süs konumu piksel piksel aynı).
