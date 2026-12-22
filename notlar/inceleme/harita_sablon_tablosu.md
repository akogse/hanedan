# Harita şablon tablosu (G8f; `python -X utf8 -E araclar/harita_sablon.py --yaz` üretir)

Giriş = yol başlangıcı (sol / sol-üst köşe / sol-alt köşe); dönüşte ek kol girişleri dahil. Saf üst/alt kenar girişi N202 HUD denetimiyle çelişir (yol HUD bandının altından görünür olur), köşe girişleri kullanılır.

| harita | bölüm | şablon | kale konumu | giriş(ler) |
|---|---|---|---|---|
| s1_tam | 1 | A kemer | sag orta | sol-alt |
| s2_tam | 2 | H sokaklar/tarla sınırları | sag ust | sol-alt |
| s1_donus | 3 | A kemer | sag orta | sol-alt, sol-üst |
| s2_donus | 3 | H sokaklar/tarla sınırları | sag ust | sol, sol-alt |
| s3_tam | 5 | D serpantin | sag orta | sol-üst |
| s4_tam | 6 | B nehir boyu + köprü darboğazı | sag ust | sol-alt |
| s3_donus | 7 | D serpantin | sag orta | sol-üst |
| s4_donus | 7 | B nehir boyu + köprü darboğazı | sag ust | sol-alt, sol-üst |
| s5_tam | 9 | L dikey zikzak (kolonlar) | sag orta | sol-alt |
| s6_tam | 10 | J bataklık adaları (plan) | ust orta (plan) | - |
| s5_donus | 11 | L dikey zikzak (kolonlar) | sag orta | sol-alt, sol-üst |
| s6_donus | 11 | J bataklık adaları (plan) | ust orta (plan) | - |
| s7_tam | 13 | G halka (plan) | sag orta (plan) | - |
| s8_tam | 14 | F kıyı/uçurum kenarı (plan) | ust orta (plan) | - |
| s7_donus | 15 | G halka (plan) | sag orta (plan) | - |
| s8_donus | 16 | F kıyı/uçurum kenarı (plan) | ust orta (plan) | - |
| s9_tam | 17 | I labirent bahçe/mezar sıraları (plan) | sag orta (plan) | - |
| s10_tam | 18 | K vadi tabanı geniş S + yan kol (plan) | sag ust (plan) | - |
| s9_donus | 19 | I labirent bahçe/mezar sıraları (plan) | sag orta (plan) | - |
| s10_donus | 19 | K vadi tabanı geniş S + yan kol (plan) | sag ust (plan) | - |
| s11_tam | 21 | E iki giriş Y birleşme (plan) | sag ust (plan) | - |
| s12_tam | 22 | D serpantin (plan) | sag orta (plan) | - |
| s11_donus | 23 | E iki giriş Y birleşme (plan) | sag ust (plan) | - |
| s12_donus | 23 | D serpantin (plan) | sag orta (plan) | - |
| s13_tam | 25 | H sokaklar/tarla sınırları | sag ust | sol-üst |
| s14_tam | 26 | F kıyı/uçurum kenarı (plan) | merkez tepe (plan) | - |
| s13_donus | 27 | H sokaklar/tarla sınırları | sag ust | sol-alt, sol-üst |
| s14_donus | 27 | F kıyı/uçurum kenarı (plan) | merkez tepe (plan) | - |
| s15_tam | 29 | I labirent bahçe/mezar sıraları (plan) | ust orta (plan) | - |
| s16_tam | 30 | G halka (plan) | merkez tepe (plan) | - |
| s15_donus | 31 | I labirent bahçe/mezar sıraları (plan) | ust orta (plan) | - |
| s16_donus | 32 | G halka (plan) | merkez tepe (plan) | - |

Şablon sayıları: A=2, B=2, D=4, E=2, F=4, G=4, H=4, I=4, J=2, K=2, L=2

Denetim: ihlal yok
