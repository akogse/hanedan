# ANAYASA G8g önerisi: yol kale ayak izinden uzak (N241)

**Kural (G8g):** Yol, kale ayak izinin (kale sprite sınır kutusu: ankraj + (-0,115G, -0,915G) .. (+0,885G, +0,085G)) HER YERİNDEN en az 60 px uzak durur (tuval ölçeği 0,5333 px/birim: 60 px = 112,5 birim; araç 113 birimi eşik alır). Yol yalnız kapı köprüsünde kaleye birleşir (araç: ankrajın 220 birimlik yarıçapı köprü bölgesi sayılır, orada serbest).

**Gerekçe:** s12_tam'da yolun üst bacağı kale tepesinin ~30 px üstünden geçiyordu: birimler kalenin üstünde/arkasında yürüyor gibi görünür (kale sprite'ı üst kenarı yolu örter).

**Araç kontrolü:** `araclar/harita_paket.py` `g8g_olc` + `olc()` ihlal satırı ("G8g: yol kale kutusuna .. px < 60"); sonuç `olcum.json` içinde `g8g`. Denetim: `harita_paket.py <ad> --olc`.

**Durum (N241 denetimi):** ihlal eden: s9 (39,7 px) ve s12 (49,6 px; ikisi de onaylı resmi olmayan haritalar). s12 düzeltildi (üst bacak 24 birim yukarı, kale/ankraj 50 birim sola: 71 px). s9 düzeltilmedi (kalan). Onaylı resmi olan haritaların hepsi uygun (s1-s7, s10, s13, s15; en düşük s5 62,2 px). Diğer: s14 87, s16 87 px uygun.
