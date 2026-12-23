# Isik teshisi (yuksek skor = yapistirilmis kale)
SAHNE OKUMASI: kale parlak, doygun, sicak-gun isikli sprite; sahne bu haritalarda gece/kar/kizil; oyuncu ilk bakista kaleyi 'ustune konmus' gorur.
- kizilay_tam (40): kirmizi gece, kor/mesale; kale sprite gri-mavi ve gunduz. Varyant: kale_buyuk_gece + kirmizi-turuncu tint (kaleTint ~0xffa080), doygunluk +, ates yonunden sicak yuz.
- stage7_donus (35): ay isigi, soluk kor; HAVA=gece ama gece sprite mavi, sahne yesil-gri/sicak: kale_buyuk_gece + kaleTint 0xcfd8c0, isik yukari-sol, golge asagi-sag.
- stage15_donus (35): koyu gece, turkuaz mesale; kale cok parlak: gece sprite + kaleTint ~0x90a0a0 (karart), L farki buyuk.
- stage12_donus (31): kar platosu, aydinlik; HAVA=kis, kale_buyuk_kis fakat sprite fazla sicak/koyu: kaleTint 0xf5faff, doygunluk -, ayak golgesi mavi-gri yumusak.
- stage1_donus (30): mavi gece + yanan palisad; gece sprite + sicak yuz (sol palisad yonune), tint ~0xb0b8c8.
- stage3_donus (25): kar firtinasi, beyaz-mavi; kis/firtina sprite + acik tint 0xcaf3ff, doygunluk dusur.
- stage99_tam (24): altin gun batimi; gun sprite + sicak altin tint 0xffd06a, golge uzun, asagi-sag.
Not: skor sinif varyantiyla da dusmuyor (sonra 17-30): tint tek basina yetmez, parlaklik/doygunluk ve ayak golgesi gerekir. Ayrintilar isik.json oneri alanlarinda.
