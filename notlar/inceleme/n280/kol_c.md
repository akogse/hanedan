# N280 kol C: oyun ici gozle okuma (844x390 B+, oyun_kare/<harita>.jpg; resim kolu sayfasi: ref/<harita>.jpg + hesap.json)

Plaka numaralari OYUN karesindeki (TABLO yuva sirasi) numaralardir; resim kolunun 'kirmizi' listesi kendi indeksidir, esleme asagida yaziyor.

## stage3_donus (h03d) — SORUNLU
SAHNE OKUMASI: ONAYLI buzul resmi artik oyunda (genis-baglama2 birlestirildi). Oyuncu soldan iki yolun girdigini, ortada S kivrimi yapip sag-altta surlu avluya indigini gorur; kar alani genis ve guzel. Garip olan: (a) UST SIRADAKI 12 ve 10 numarali plakalar ust HUD cubuguna giriyor: 12'nin yarisi hiz/duraklat dugmelerinin arkasinda, 10 cubugun altina deyiyor (1:1 kirpma dogruladi); (b) giris sol-ustte ve dalga borusu/portre kisminda; (c) kale kucuk buz kalesi avlu disinda, surun onunde duruyor (stage3_donus avlu bagli degil); (d) alt sol yol parcasinda plaka yok.
Hesap (resim kolu): yol>=1 kule %60, >=2 kule %13; kirmizi (korumasiz/israf) 6 plaka: kapi yanindaki 0-5% plakalar (1,3,5,7,9,12 kendi indeksi); yesil: (216,864) +16, (576,936) +15, (960,960) +15 (alt yol).
HUKUM: SORUNLU. Kod (TABLO yuva): 12 ve 10 asagi (HUD'dan >= 8 px) ve yesil alt yola; kapi yanindaki 0-5% plakalar alt yola. Resim: alt yolun alt kenari zemini (plaka cizilemeyecek yer) -> resim kolunun 'duzeltme GEREKIR' hukmune katiliyorum.

## stage99_tam (h99 Sonsuz Kusatma) — SORUNLU
SAHNE OKUMASI: mor sisli savas alani, iki yol soldan girip sagda kaleye birlesiyor, 24 plaka sahnenin neredeyse tamamina yayili; oyuncu ilk bakista 'cok plaka var, yoldan uzak olanlar var' der. Garip: (a) SOL VE SAG YAN SERIT: 844x390'da resim ekrani doldurmuyor, sol ~85 px ve sag ~85 px duz koyu serit (G11 IHLALI, bu harita B+/genis_resim ile baglanmamis); (b) 22 numarali plaka kalenin kutusunun icinde (kalenin onunde yari gizli); (c) alt-sag plakalar (20, 23, 16, 8) yola 300 birim menzilin disinda, yol ustundeki 14-19 ise yigilmis; (d) iki giris borusu sol kenarda, ustte plaka 2/3 girisin hemen onunde.
Hesap: yol>=1 kule %98, >=2 kule %82 (cok iyi); kirmizi 5 plaka (resim kolunda kirmizi [8,16,20,22,23]; oyundaki 8,16,20,22,23 ile ayni siralama), yesil yok.
HUKUM: SORUNLU: kod ile cozulur (resim hakki gitmez): 8, 16, 20, 23 yolun orta-alt kivrimina cekilsin; 22 kale kutusundan cikarilsin (kalenin sagi/arkasi bos). Yan serit icin resim kolunun E genisletmesi (stage99_tam_birlesik) bagli degil: genis_resim baglanmadikca G11 acik.

## kizilay_tam (199) — SORUNLU (kod)
SAHNE OKUMASI: kizil geceli ova, yol sol-ustten girip genis yay ile kaleye iniyor; plakalar yolun iki yaninda duzenli. Garip: (a) 7, 8 ve 10 numarali plakalar YOLUN USTUNDE/uzerine biniyor (10 kalenin kapi onunde, kahramanin durdugu noktada); (b) sol-ust girise plaka yok (yesil (144,312) +%15); (c) SOL VE SAG YAN SERIT: ~85 px koyu serit iki yanda (G11 IHLALI; kizilay genis_resim ile bagli degil); (d) kale gece sprite'i kirmizi isikta koyu siluet (isik eslesmesi zayif).
Hesap: yol>=1 kule %91, >=2 kule %81; kirmizi [7,8,9] (resim kolu indeksi; oyunda 7,8,10 bindirenler); yesil 1.
HUKUM: SORUNLU ama 'resim duzeltmesi GEREKMEZ': yuva koordinatlari kodla (7,8,10 yoldan 40+ birim uzaklastir; birini sol-ust girise); yan serit icin genis_resim/E gerekir (resim hakki degil, genisletme).

## Birlesen E baglari (oyun ici kare = oyun_kare/<harita>.jpg; hukum resim kolunun ozet.md hesabi + kendi gozle okumam)

### stage10_donus (h10d) — SORUNLU
SAHNE OKUMASI: karli antik kalinti, iki yol soldan girip ortada birlesiyor, dev heykel basi ve gargoyl sahneyi kuruyor; 12 plaka ortadaki kar alaninda kumelenmis. Garip: iki giris borusu sol kenarda ust uste; giris kollarinin SOL yarisinda yalniz 2 plaka (5, 10), ilk 300 birimde menzil bos; kale avlusu sagda sur icinde fakat kale kucuk.
Hukum: SORUNLU (resim kolu: kirmizi [2,3,4,9,11,12], giris kollarina 3-4 plaka; avlu genislet G_max 680). Kod tasimaz mi? Plakalar oyunda cizilir mi plakaBoyali mi bilinmiyor: resim kolu 'EVET (resim)' dedi.
### stage11_tam (h11t) — TEMIZ
SAHNE OKUMASI: gece mezarligi, yol soldan girip kriptayi dolasarak mavi kaleye iniyor; 11 plaka yolun iki yaninda dengeli. Garip bir sey yok; sol-alt giris ve krip ustu kucuk bosluk. Resim kolu hesabi: duzeltme yok, avlu 840 sigar. Hukum: TEMIZ.
### stage12_donus (h12d) — SORUNLU
SAHNE OKUMASI: karli arazi, uc giris kolu sol kenarda; plakalar ust-orta siper yaninda kumelenmis, alt iki kolda (kuzey cam ormani) neredeyse yok. Garip: oyunda 11 plaka sayiyorum, resim kolu 12. plakayi 'etiketsiz' bulmustu (TABLO uyumsuz); kale sag-ustte surda kucuk.
Hukum: SORUNLU: resim kolu kirmizi [3,4,9,10] -> sol kollara tasi; 11/12 yuva uyumsuzlugu duzeltilmeli.
### stage15_tam (h15t) — TEMIZ (kucuk not)
SAHNE OKUMASI: gunbatimi bahce-labirent sahnesi, yol soldan girip genis S ile kaleye iniyor; 12 plaka yolun iki yaninda sirali. Garip: sag sirada 2 plaka yoldan biraz uzak, labirent tarafi bos ama plaka konacak yer degil. Hukum: TEMIZ (resim kolu 'KUCUK': sag sira 2 plaka yola yaklassin; avlu 800).
### stage16_tam (h16t) — SORUNLU
SAHNE OKUMASI: mor kemik-tahtlik sahnesi; yol alttan girip tahtin etrafinda yay cizerek sagdaki mavi kaleye gidiyor; plakalarin yarisi ust-sagda yol disindaki duz alanda. Garip: giris borusu alt-solda, plaka 10-12 girise yakin; ust-sag plakalar (3,4,5,6,7) yola uzak gorunuyor.
Hukum: SORUNLU (resim kolu kirmizi [5,11]; benim gozle okumam ust-sag kumeyi de supheli sayiyor, sayisal dogrulama resim kolunda).
