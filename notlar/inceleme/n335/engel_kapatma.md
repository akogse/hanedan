# N335: kale takiminin zemini engelleri kapatir mi? (kol D)
**Kisa cevap:** avlu_arka zemini halkanin icini tamamen opak kapliyor. 9 haritanin 6'sinda (e) engel silme isi kodla duser, h11d sinirda, h08d ve h09d'de dusmez.

## Alfa olcumu
| doku | dis hat ici, alfa >=250 | 14 px iceride | delik (alfa <40) |
|---|---|---|---|
| avlu_arka, _gece, _kis, _firtina (dordu ayni) | %97,0 | %100 | %0 |

%3'luk fark yalniz dis kenardaki yumusak gecis. Takim, istemlerdeki mavi "KEEP BARE" halkasinin %78'ini (kaleyle %81'ini) kapliyor; acikta kalan ~%19 agirlikla halkanin SAG ucu.

## Harita harita (sol: ham resim, sag: takim ustunde)
Kareler: engel_kapatma_A.jpg (h05d h08d h08t), _B (h09d h11d h14d), _C (h16d h99t h12t). Bunlar resim ustune bindirme, OYUN KARESI DEGIL: isik/tint yok, G = kol A'nin degeri (946; h05d 916).
| harita | gorulen | (e) |
|---|---|---|
| h05d | halka ici cayir/su birikintisi kapaniyor; dikili taslar arkada dogal duruyor; ondeki kuru agacin dal uclari surun altinda kaliyor (kucuk kusur) | DUSER; eski yol kolu (c) kalir |
| h08d | arkadaki iskele/gemi buyuk olcude kapaniyor; ONDEKI direk ve flamalarin ustu surun altinda kesiliyor (onde olmasi gereken nesne arkada) | KALIR (on direk, fener, flama) |
| h08t | yanik agac ve kutukler kapaniyor; sagda kalan agac/kaya arka plan gibi duruyor | DUSER; kopru ayagindaki flama/cit bakilmali |
| h09d | lav yarigi surun ALTINDAN one akiyor, kale yarigin ustunde duruyor; eski tas kopru yari ortuk | KALIR |
| h11d | kemerlerin sag yarisi kapaniyor, sol yarisi sura dayanip kesiliyor | SINIRDA (goz karari) |
| h14d | halka ici zaten duz | DUSER |
| h16d | halka icindeki kemikler kapaniyor, kalan yaylar arkada | DUSER |
| h99t | kilic, mesale, yol catali kapaniyor; ust yol kolu sura cikiyor | DUSER; ust yol kolu (c) kalir |
| h12t | cayir; sagdaki kaya/agac takimin disinda | DUSER |

## Kural
Kapanir: halka icindeki yer seviyesi nesneler ve kalenin arkasinda kalanlar. Kapanmaz: takimin ON kenarini kesen nesneler (surun onunden yukselen direk, alttan devam eden yarik).

## Sinirlar
- Uretim SAYISI degismez: 9 haritanin hepsi (b) kenar genisletme icin zaten uretilecek. Kazanc istemin sadelesmesi.
- Oyun dar ekranda takimi kucultebilir; o zaman ortulen alan da kuculur. "DUSER" kararlari oyun karesinde dogrulanmadi; ilk dogrulama h12t karesiyle gelecek.
- Istemden silinirse sagdaki ~%19 acik bolge icin "duz zemin" cumlesi KALMALI.
