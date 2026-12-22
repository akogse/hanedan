# Harita şablon tablosu (G8f; `python -X utf8 -E araclar/harita_sablon.py --yaz` üretir)

Giriş = yol başlangıcı (sol / sol-üst köşe / sol-alt köşe); dönüşte ek kol girişleri dahil. Saf üst/alt kenar girişi N202 HUD denetimiyle çelişir (yol HUD bandının altından görünür olur), köşe girişleri kullanılır.

| harita | bölüm | şablon | kale konumu | giriş(ler) |
|---|---|---|---|---|
| s1_tam | 1 | A kemer | sag orta | sol-alt |
| s2_tam | 2 | H sokaklar/tarla sınırları | sag ust | sol-alt |
| s1_donus | 3 | A kemer | sag orta | sol-alt, sol-üst |
| s2_donus | 3 | H sokaklar/tarla sınırları | sag ust | sol, sol-alt |
| s3_tam | 5 | D serpantin | sag orta | sol-üst |
| s4_tam | 6 | B nehir boyu + köprü darboğazı | sag ust | sol |
| s3_donus | 7 | D serpantin | sag orta | sol-üst |
| s4_donus | 7 | B nehir boyu + köprü darboğazı | sag ust | sol, sol-üst |
| s5_tam | 9 | -  | - | sol |
| s6_tam | 10 | -  | - |  |
| s5_donus | 11 | -  | - | sol, sol-üst |
| s6_donus | 11 | -  | - |  |
| s7_tam | 13 | -  | - |  |
| s8_tam | 14 | -  | - |  |
| s7_donus | 15 | -  | - |  |
| s8_donus | 16 | -  | - |  |
| s9_tam | 17 | -  | - |  |
| s10_tam | 18 | -  | - | sol-üst |
| s9_donus | 19 | -  | - |  |
| s10_donus | 19 | -  | - | sol-alt, sol-üst |
| s11_tam | 21 | -  | - |  |
| s12_tam | 22 | -  | - |  |
| s11_donus | 23 | -  | - |  |
| s12_donus | 23 | -  | - |  |
| s13_tam | 25 | -  | - | sol-alt |
| s14_tam | 26 | -  | - |  |
| s13_donus | 27 | -  | - | sol-alt, sol-üst |
| s14_donus | 27 | -  | - |  |
| s15_tam | 29 | -  | - | sol |
| s16_tam | 30 | -  | - | sol-alt |
| s15_donus | 31 | -  | - | sol, sol-üst |
| s16_donus | 32 | -  | - | sol-alt, sol-üst |

Şablon sayıları: A=2, B=2, D=2, H=2, -=24

Denetim: sablon/kale_konum eksik: s10, s11, s12, s13, s14, s15, s16, s5, s6, s7, s8, s9; kale konumu 2 farklı (<4): ['sag orta', 'sag ust']
