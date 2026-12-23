# N301 min kule tablosu (bot alt siniri)

Yontem: bot alt siniri, insan degil. Strateji "dengeli", 3 tohum, gecti = 3/3. Yuva alt kumesi yol kapsamasina gore greedy secildi (en az katkili yuva once atilir; maden yuvalari hep kalir); daha iyi kume denenmedi. k = yuva sayisinin %100/80/60/45 taramasi, kolay bolumde k=2,1; zorluk icin ikili arama. zorK1.5 yalniz alt sinir civarinda dogrulandi. Zirhli sutunu: dengeli min k icin k-1 ve k-2 zirhli (strateji 3) 3 tohum.

| bolum | yuva (havuz) | min k normal | min k zor | pay | denenen k (gecen/3) | zirhli k-1, k-2 |
|---|---|---|---|---|---|---|
| 1 | 12 (12) | 1 | 1 | 11  | 12:3/3 10:3/3 7:3/3 5:3/3 2:3/3 1:3/3 | - |
| 2 | 12 (12) | 1 | 1 | 11  | 12:3/3 10:3/3 7:3/3 5:3/3 2:3/3 1:3/3 | - |
| 3 | 12 (12) | 1 | 1 | 11  | 12:3/3 10:3/3 7:3/3 5:3/3 2:3/3 1:3/3 | - |
| 4 | 12 (12) | 2 | 2 | 10  | 12:3/3 10:3/3 7:3/3 5:3/3 2:3/3 1:0/3 | 1:2/3 |
| 5 | 12 (12) | 1 | 1 | 11  | 5:1/1 2:1/1 1:1/1 | - |
| 6 | 12 (12) | 1 | >1 | 11  | 5:1/1 2:1/1 1:1/1 | - |
| 7 | 13 (13) | 2 | >2 | 11  | 6:1/1 2:1/1 1:0/1 | 1:0/1 |
| 8 | 12 (12) | 2 | 2 | 10  | 5:1/1 2:1/1 1:0/1 | 1:0/1 |
| 9 | 9 (9) | 2 | None | None  | 4:1/1 2:1/1 1:0/1 | 1:0/1 |
