# N318: 9 resim-bekleyen harita, uretim hazirlik durumu (kol A; SADECE PLAN, uretim istenmez)
Kural: kullaniciya ZIP ancak kol C `n303_kontrol.py` 8/8 YESIL (veya inceleyen gerekceli istisna) iken; ZIP'te yalniz ChatGPT girdileri (png/jpg + istem.txt). Ayni resim iki kez uretilmez: her harita TEK birlesik istem (duzelt + 3:2 genislet + avlu).
Sira (taslak): h16d h08d h08t h12t h09d h14d h11d h05d h99.

## Ortak durum (9 harita ayni)
- HICBIRINDE `plakaBoyali` yok; `TABLO.img = tablo_stageN_<tur>` (boyali olmayan resim); `*_boyali` asset YOK, `genis_resim` YOK. N303 boru hatti (n286/n288 istem + n294 zip + n303_tek) boyali resmi temel alir, bu yuzden once "isaretli resim" icin temel resim kararinin verilmesi gerekir (mevcut `tablo_stageN_*` uzerine mi isaretlenecek).
- N270/N280 analizi YOK: `notlar/inceleme/n270/<harita>/avlu.json`, `n280/yesil_tasima.json` kaydi, `n306/<h>_yuva_son.json`, `n299/hayalet/<harita>.json`, `g_sabit.json G_sabit` (yalniz h99 = 340) bu haritalarda yok. Yani yuva (kirmizi X / yesil), kale G, hayalet kilidi ve avlu karari HENUZ YOK.
- `teslim/tek/<h>/` klasoru ve kontrol_raporu YOK; tek hazir E girdisi `notlar/inceleme/e_paketi/<harita>/istem.txt` (yalniz kenar genisletme, duzeltme icermez: tek basina verilemez, N284).
- Elimdeki hazir araclar: n306_coz.py (yerlestirme cozucu; TABLO spots varsa), n298_kopru.py (F kutusu + hayalet), n303_tek/doldur/norm/son (paketleme), n312_birlestir/yuva_olc/yama (baglama), n315_zemin.py (avlu zemin olcumu). Hepsi harita basina TABLO + avlu.json bekliyor.
- N315 dersi (avlu haritalari icin ZORUNLU on kosul): hayalet ayak izi BOYALI avlu zeminine sigmali; h10t/h10d/h11t/h15t'te ayak izi zeminin %37-62'sinde kaldi (kale zemine degil duvara/cimene biniyor). Istemde avlu zemini ayak izinden (G_sabit) YETERI KADAR BUYUK ve kapi esigi ayak izi kopru ucuyla ayni noktada verilmeli.
- N313/N316: HUD kumesi ve dalga dugmesi karari (kullanici) yerlesimi etkiler; karar once kapanmazsa 2. hak yanar.

## Harita bazinda (F ols: `kopru_ayagi/<h>.json`)
| harita | F olcumu | neye HAZIR | neyi BEKLIYOR |
|---|---|---|---|
| h16d | (1090,558) guven DUSUK | E-only istem (e_paketi/stage16_donus); F kutusu | yuva (N280), G_max (N277, kol C), avlu var mi (avlu.json), F yeniden olc (dusuk), brifing 32 alan bandi, HUD karari (final: en gorunur harita) |
| h08d | YOK | E-only istem | F olc, yuva, G_max, avlu karari; brifing 16 yerlesimi (N112b) |
| h08t | (1215,742) DUSUK | E-only istem (e_paketi/h08t_v1, stage8_tam) | F yeniden olc, yuva, G_max, h08d ile ayni isik/cag dili (ardisik) |
| h12t | (1205,683) orta | E-only istem (h12t_v1, stage12_tam) | yuva, G_max, avlu karari, F dogrulama |
| h09d | YOK | E-only istem | N316(b) kale ust cubuk altinda kesik: F/avlu konumu ONCE kod/kamera cozumu (H5 ile birlikte), bant/HUD, G8h, yuva |
| h14d | YOK | E-only istem | N310 dalga dugmesi sabit konum karari (h14t'deki cakisma), yuva, G_max, F olc |
| h11d | YOK | E-only istem | yuva, G_max, avlu karari, F olc |
| h05d | (1105,345) DUSUK | E-only istem (stage5_donus) | F yeniden olc (dusuk), yuva, G_max |
| h99 | YOK | E-only istem (kullanici/18_harita99_tam) + G_sabit 340 + n270 avlu.json + e_paketi_v2 klasoru VAR | N280 yuva sonucu, F olc, hayalet (avlu_istemi False), Sonsuz mod yerlesimi |

## Ben (kol A) ne yapabilirim, sirayla (kilit gerektirmeyen statik isler)
1. Her harita icin F olcumu (3x kirpma) ve `kopru_ayagi/<h>.json`: h16d h08t h05d yeniden, h08d h09d h14d h11d h99 ilk kez (yalniz resim ve TABLO yolu gerekir).
2. TABLO spots + path ile `n306_coz.py` kosusu: bant/HUD (B+ modeli), G8h bos, yigilma 250 birim, yuva yararliligi; kirmizi X / yesil liste. Gereken: haritanin `n270`/`harita_denetim` verisi (kol C: avlu.json ve G_sabit uretimi).
3. Avlu karari (kol C N277/N299) kapaninca: n298 hayalet + isaretli resim, n315_zemin ile ayak izi/zemin sigma kontrolu OLCUMU ISTEMDEN ONCE (hayalet avlu icin tek sansa yaslanir).
4. n303 hattiyla tek birlesik istem + ZIP (yalniz 8/8 yesilde), kontrol_raporu.

Sonuc: 9 haritanin hicbiri hazir degil; ortak engel = N270/N280 analizi + G_max + avlu karari (kol C/inceleyen) + HUD karari (kullanici). F olcumleri (madde 4) benim alanimda ve beklemeden yapilabilir.
