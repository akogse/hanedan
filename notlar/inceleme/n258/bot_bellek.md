# Bot bellek olcumu (N258, kullanici istegi)

Yontem: k5/bellek.py: tek bot32 kosusu (s9d bolum 19, dengeli, tohum 0, normal), yalniz kendi PID agaci (WorkingSetSize toplami, Win32_Process), her ~2 sn; sistem kullanimi Win32_OperatingSystem. Sistem %65 ustu cikarsa kosu kendi PID agaciyla durdurulur.

Sonuc:
- Deneme 1 (PowerShell izleyici hatali: sonuc yazmadi, kosu bitti): s9d bolum 19 dengeli, tohum 0: GECTI (kale 28/28, dalga 10/10, ~3 dk). Bellek ornegi YOK (izleyici bozuktu).
- Deneme 2 (python izleyici): kosu basinda sistem kullanimi %70,3 (>%65) -> kural geregi baslar baslamaz durduruldu. Tepe ölcumu: bu denemede anlamsiz (1 ornek, 96 MB, 2 surec).
- Sebep: sistem kullanimi olcum sirasinda %59'dan %70'e cikti (baska surecler); bot olcumu icin once bellek %65 altina inmeli.
Karar: bot kuyrugu (sira_bot.sh) BASLATILMADI. Bellek %65 altina inince `python -X utf8 -E k5/bellek.py` tekrar kosulur (tepe/ortalama json: k5/bellek_sonuc.json), sonuc buraya eklenir.
