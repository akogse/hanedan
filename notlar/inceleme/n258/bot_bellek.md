# Bot bellek olcumu (N258, kullanici istegi)

Yontem: k5/bellek.py: tek bot32 kosusu (s9d bolum 19, dengeli, tohum 0, normal), yalniz kendi PID agaci (WorkingSetSize toplami, Win32_Process), her ~2 sn; sistem kullanimi Win32_OperatingSystem. Sistem %65 ustu cikarsa kosu kendi PID agaciyla durdurulur.

Sonuc:
- Deneme 1 (PowerShell izleyici hatali: sonuc yazmadi, kosu bitti): s9d bolum 19 dengeli, tohum 0: GECTI (kale 28/28, dalga 10/10, ~3 dk). Bellek ornegi YOK (izleyici bozuktu).
- Deneme 2 (python izleyici): kosu basinda sistem kullanimi %70,3 (>%65) -> kural geregi baslar baslamaz durduruldu. Tepe ölcumu: bu denemede anlamsiz (1 ornek, 96 MB, 2 surec).
- Sebep: sistem kullanimi olcum sirasinda %59'dan %70'e cikti (baska surecler); bot olcumu icin once bellek %65 altina inmeli.
Karar: bot kuyrugu (sira_bot.sh) BASLATILMADI. Bellek %65 altina inince `python -X utf8 -E k5/bellek.py` tekrar kosulur (tepe/ortalama json: k5/bellek_sonuc.json), sonuc buraya eklenir.

## Deneme 3 (sistem %61'de basladi)
Kosu 4 sn icinde kendi PID agaci 11 surec, calisma kumesi tepe >= 827 MB (ort 566 MB, 3 ornek), sistem %62,1 -> %65,0: kural (%65) geregi KENDI PID agaci durduruldu. Yani tek bot kosusu en az ~0,8 GB, hala buyuyordu (tarayici + oyun yuklenirken); kosu basinda %61 icin yer yetmiyor. Gercek tepe bilinmiyor (kesildi); tahmin 1-1,5 GB. Karar: %65 siniriyla bot calistirilamaz; sira_bot.sh baslatilmadi. Seceneker: sinir gevsetilir (orn. %75) ya da baska bellek tuketicileri kapatilir, sonra bellek.py tam kosuyla tepe olculur.

## Deneme 4 (N262/N263: sinir %85, tam olcum)
s9d bolum 19 dengeli tohum 0: kendi PID agaci 11 surec, tepe 2314 MB, ortalama 1349 MB, sure 32 sn (20 ornek); sistem %59,5 -> %70,9 (tepe). Durdurulmadi. Yani bot kosusu ~2,3 GB tepe: %65 sinirinda (~%14 bos) sigmaz, %85'te sigar. Kuyruk basladi (k5/sira_bot.sh, sinir %85).
