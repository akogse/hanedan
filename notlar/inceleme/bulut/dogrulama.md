# Bulut dogrulamasi: n336-birlestirme 2b70eea (main oncesi oyun ici son kontrol)

## SONUC
34 savas sahnesinde (1-32, Sonsuz, Kizil Ay) sayfa hatasi, konsol hatasi, HATA paneli, eksik dosya, bos/siyah resim GORULMEDI.
3 bulgu (asagida). Hicbir sey duzeltilmedi, dal degistirilmedi.

## Bulgular
1. h05d firtina kalesinde yagmur perdesi parcalari duruyor (ana kulenin saginda, sol kulelerin arkasinda). kareler/h05d_perde_kirpma.jpg.
   Duzeltme n323-kold'da var (098160f, 628cfdc) ama bu birlesim dalindan SONRA atildi: main'e girmeden once dala alinmali.
2. 932x430'da bolum 16, 19, 23, 28, 32 yan bosluklari duz/acik serit gorunuyor; main'de ayni yerler koyu gecisle kararmis.
   kareler/yan_serit_main_n336.jpg (sol main f156877, sag n336). b32 H4 raporunda biliniyordu (N316). Nedeni arastirilmadi; Bu besi 34 sahnenin kucultulmus karelerinde goze carpanlar; bolum bolum olculmedi.
3. Sol alt portre/buyu dugmeleri dusman girisini kapatiyor (h05d, h12t 667x375 karelerinde). Bilinen is (N340 kol B).

Kucuk gozlem (kusur mu bilinmiyor): h05d/h08t/h12t'de otomatik kurulan kisla askerleri bina ustunde duruyor (varsayilan toplanma noktasi);
bolum 28 tapinak penceresinde ikon altindaki altin seritler bos.

## Yapilanlar
- Derleme: kaynak/derle.py (n336 agaci ayri worktree), headless Chrome 159, yazilim GPU (swiftshader).
- Acilis, BASLA (yeni oyuncu: hikaye penceresi; kayitli oyuncu: ana harita): temiz.
- 34 sahne 932x430 DSF1: yuklenme, tum yuvalara kule, dalga baslatma, ~27 sn; kareler/bolum_*.jpg.
- h10t h10d h12t h99t h08t h05d: 844x390 ve 667x375, DSF3 cekim (depoya kucultulmus: DSF2), dalga sirasinda.

## Yapilamayanlar / sinirlar
- Oyun burada 3-5 kare/sn: kasma/kare hizi OLCULMEDI, dalgalar ilerleyemedi; zafer/yenilgi ekrani ve denge GORULMEDI (bot kosulmadi).
- Ses, Ingilizce, dokunmayla kule kurma, ana harita disindaki menuler denenmedi. Gercek telefon yok.
- Sahne taramasinda acilir pencereler betikle kapatildi (yalniz bolum 28 tapinak penceresi ayrica bakildi: aciliyor).
- __eksikDoku listesinde yalniz rastgele kimlikli (uuid) kayitlar var; dosya adi olan eksik yok.

## Ortam (denenen)
- cekirdek 4, RAM 15 GB (swap yok), node 22.24.0, python 3.13.18, numpy 2.5.3, PIL 13.0.0; cv2 sistemde yok (venv'e kurulabildi)
- git push calisiyor
