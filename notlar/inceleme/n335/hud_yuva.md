# N335 HUD/yuva testi (kol A): her yuva x 3 ekran; HUD kutulari gercek Hud sahnesinden (n335_hud_test.py), degerlendirme n335_hud_eval.py
Kural: kule siluetinin (200x300 dunya br) HUD kutusuyla >=%10 ya da plaka elipsinin %2 ortusmesi, alt/ust/yan kenar tasmasi, kule-plaka ortusmesi (|dx|<80, 20<dy<200).
Dinamik erken-dalga dugmeleri (parcacik) haric.

| harita | 844x390 | 667x375 | 1050x450 |
|---|---|---|---|
| h05d | G5: HUD hud_kaynak_plakasi kutu 0% kule 24%; G9: HUD hud_kaynak_plakasi kutu 0% kule 30% | G5: HUD hud_kaynak_plakasi kutu 0% kule 12%; G9: HUD hud_kaynak_plakasi kutu 0% kule 12% | G5: HUD hud_kaynak_plakasi kutu 0% kule 30%; G9: HUD hud_kaynak_plakasi kutu 0% kule 19%/HUD container kutu 0% kule 13% |
| h08d | temiz | temiz | temiz |
| h08t | temiz | G10: HUD hud_kaynak_plakasi kutu 0% kule 12% | G9: HUD container kutu 0% kule 24%; G10: HUD hud_kaynak_plakasi kutu 0% kule 30% |
| h09d | temiz | temiz | temiz |
| h11d | G8: HUD hud_kaynak_plakasi kutu 0% kule 40% | temiz | G8: HUD hud_kaynak_plakasi kutu 0% kule 26%/HUD hud_kaynak_plakasi kutu 0% kule 11% |
| h11t_e | temiz | temiz | temiz |
| h12t | temiz | temiz | temiz |
| h14d | temiz | temiz | temiz |
| h16d | G7: kule G7 plaka G6 ustunu orter | G7: kule G7 plaka G6 ustunu orter | G7: kule G7 plaka G6 ustunu orter |
| h99t | temiz | temiz | temiz |
