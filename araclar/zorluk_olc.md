# Zorluk olcum duzeni (N378 / N380 / N386)

Betik: `araclar/zorluk_olc.py` (bot: `araclar/bot32.py`). Gerekenler: Python, playwright, kurulu Chrome. Yalniz headless.

## Kosma

    python kaynak/derle.py      # once: index.html kaynakla ayni olsun
    python araclar/zorluk_olc.py 9,16,32 --cikti <klasor>
    python araclar/zorluk_olc.py 32 --ek "{\"aralik\":1.5}" --cikti <klasor>

Ortak makinede: `--kilit <bot_kilit.txt> --sahip <ad> --mola 25` (bolum sinirinda kilidi birakir, sonra sirasini bekler).
Ayni `--cikti` klasoruyle yeniden calistirinca biten kosular atlanir; dosya adinda `index.html`in son islem numarasi vardir.

## Kurallar

- `TABLO.altin` CARPANDIR: baslangic altini = (bolumun `SEFER_DALGA` taban altini + tac/emanet payi) x carpan. Mutlak altin yazilmaz.
- Orta bot: rastgele kule ve yer, 20 tohum. Usta bot: ilk 3 strateji.
- Bant (20 tohumda gecen): bolum 1-6 18-20, 7-10 14-18, 11-20 10-16, 21-32 6-12.
- Aranan: bugunku carpandan baslayip 10 taban altinlik adimlarla bandi tutan EN KUCUK artis. 10 tohumda acikca bant alti olan deger 20'ye cikarilmaz.
  Arama ikiye bolmedir; bot sonucu gurultulu oldugu icin komsu adimlar ters siralanabilir.
- Bant ustundeyse betik yalniz `BANDIN USTUNDE` yazar, altini dusurmez.
- Betik oyun verisini degistirmez. Oneri tablosunu uygulamadan once inceleyen bakar.
- Yuva yeri ya da yol degisen haritanin olcumu gecersizdir, yeniden olculur.
- `can` 0,85 altina inilmez (N378); `aralik` 1,25-1,5 yalniz N378'de adi gecen haritalarda denenir.
