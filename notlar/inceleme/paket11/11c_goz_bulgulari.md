# Paket 11c göz bulguları (N179: kale kapısı ve yol)
Ölçü ve kareler: `notlar/inceleme/kale_yol.md`, `kullanici_gorsel/n179_*.jpg`.

## Harita görseli istekleri (konum kaydırmakla kapanmayanlar; öncelik sırası)
1. **harita_stage5_tam** (bölüm 9, `tablo_stage5_tam`): üstteki belirgin boyalı yol kalenin sol kulesinde, köprü ayağından ~115 birim yukarıda bitiyor; düşmanın yürüdüğü çizgi ise alt soldaki soluk yoldan geliyor. İstek: tek yol; ya üst yol kaldırılıp alt yol belirginleştirilsin ya da yürüme çizgisi boyalı üst yola göre yeniden çizilecekse harita ona göre (kule yuvaları değişir). `n179_9_sonra_yolcizgisi.jpg`.
2. **harita_stage1_donus** (bölüm 3): yol bitişi (bit) sağ kenara çok yakın (x=2129 / 2304); kale ayağı bitten 380 birim önce duruyor, yolun kalan parçası kalenin altında. İstek: kale alanı (düzlük) ve yol sonu sola ~250 birim alınsın.
3. **harita_stage11_tam** (21), **harita_stage13_tam** (25), **harita_stage5_donus** (11), **harita_stage99_tam** (Sonsuz): kale alanı tablonun üst/yan kenarına yakın; ayak bitten 33-67 birim önce. İstek: yol sonu/düzlük tablonun içine ~60 birim alınsın (öncelik düşük, yol kaleye zaten varıyor).
Hepsinde yeni görsel gelince `python -E araclar/n179_ankraj.py --yaz` ve `gerileme.py --sec t_kapi_yol`.
