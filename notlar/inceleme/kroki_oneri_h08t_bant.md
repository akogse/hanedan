# h08t_v1 bant ihlali: kroki duzeltme onerisi (N255/N256)

Kaynak: `gelen/bekleyen/harita08_tam_v1.png`, plaka_resimden (zayif tespit: min skor ~11-14, kilavuz sapma medyan 122 px; yuva sayisi 9 gorunur). Donusum: dunya = 86 + (resim_y - 276) * 1,875 (1536 px genislik -> 2880 birim).

## Olcum
- Dunya y araligi 86..987 (resim y 276..757). 21:9'da +40 px payla izin verilen aralik 892,6 birim, kule T=120 dusunce plaka span <= 772 -> en alt plaka y <= 858 dunya (resim y <= ~688).
- Bant asimi: 73,4 px (21:9), 9,6 px (19,5:9) payasiz; paysiz hesap. Payla 21:9 icin ~113 px asim.

## Duzeltme: 4 plaka yukari (3 degil: 933 de payla asiyor)
| yuva | resim (x,y) | dunya y | hedef resim y | hedef dunya y |
|---|---|---|---|---|
| 1 | 1093, 728 | 933 | 680 | 849 |
| 9 | 928, 754 | 982 | 680 | 849 |
| 2 | 744, 757 | 987 | 680 | 849 |
| 6 | 543, 757 | 987 | 680 | 849 |

x degismez. Plaka elips araligi (250x126 dunya) kontrol: komsu yatay uzakliklar 165-185 resim px (>=309 dunya) -> tutuyor; 1093'teki plaka ile 561'deki (1075) dikey 119 resim px = 223 dunya -> tutuyor.
Alternatif: en ust plakayi (yuva 5, y 276) asagi cekmek bandi acmaz, span degismez; sadece alt plakalar yukari.
Not: yukari kayan plakalar yolun kilavuzdan uzaklasmasini azaltir (kilavuz y 620-640 -> hedef 680 daha yakin). G8c/G8h yeniden olculmeli (yol resimden tekrar cikarilinca).
Komut: `python -X utf8 -E araclar/harita_paket.py --bant-resim h08t <yuva.json>` (yuva.json = dunya birimli [x,y] listesi, plaka merkezi - 24).
