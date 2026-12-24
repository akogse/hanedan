# N325(3) harita tablosu (ON SONUC: sablon halkasiyla; avlu_normal gercek olculeriyle yeniden hesap sirada)
Yontem: araclar/n325_tablo.py: kale takimi halkasi = notlar/inceleme/n325/sablon.py geometrisi (kanvas 1200 birimi, kale F/KF/G ile dunyaya). Kosullar: eski boyali avlu (N270 poligonu, git gecmisinden) halka altinda tamamen kalir; plaka merkezleri halkanin 70 br disinda; yol noktasi halka icinde degil (giris acikligi haric); halka+duvar yuksekligi harita resmi (E, X -687..2991, Y -722..1730) ve 3 ekranda (844x390, 667x375, 1050x450; B+ acilis kamerasi) ekran kenari/HUD (ust bar, portre+buyu, dalga dugmesi) disinda. F adaylari eski avlu merkezi +-240 br (20 adim), G 1100..300 (ust sinir 1100).
| harita | takim en buyuk G | F | eski avlu halka altinda mi | not |
|---|---|---|---|---|
| stage10_tam (h10t) | 1100 (ust sinir) | (1938,466) | evet %100 | HUD/plaka/ekran temiz |
| stage4_donus (h04d) | 940 | (2072,521) | evet %100 | |
| stage10_donus (h10d) | YOK | - | hayir: halka eski avluyu kapsamiyor (25000/25000 aday) | eski avlu poligonu sablon halkasindan genis/farkli sekilli |
| stage11_tam (h11t) | YOK | - | hayir | idem |
| stage15_tam (h15t) | YOK | - | hayir | idem |
| stage2_tam, stage3_tam, stage4_tam | YOK | - | hayir | idem (eski N270 avlulari) |
Avlusuz onceki surum: assets'te tablo_<k>.webp (duz), tablo_<k>_boyali.webp (boyali, eski kucuk avlu ICINDE), tablo_<k>_e.webp (E; h10t/h10d/h11t/h15t/h04d'de N311/N312 yamasi ile YENI buyuk avlu gomulu). Eski E asset yamadan once git gecmisinde: h10t/h10d c5dbffa8~1, h11t/h15t a025586c~1, h04d 24f40d6b~1. Boyali eski surumlerde kucuk avlu zaten boyali; "avlu gelmeden onceki" surum yalniz duz (tablo_<k>.webp) olabilir: olup olmadigi her harita icin ayrica gozle bakilmali (yapilmadi).
SINIR: halka sablonu elle cizilmis ince bir halka; avlu_normal gercek olculeriyle (kale genisligi 395 px ~ G946, kopru ucu = yol ucu) yeniden hesap bekliyor (N326 emri 3).
