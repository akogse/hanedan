# E paketi OZET (B+ zoom 0,8: yan serit ASLA gorunmesin; N264)

DUZELTME (e_hesap.md N261): oradaki "1050 resim px = 240" YANLIS. Resim px = dunya birimi x resim_genisligi / G.w (resim G.w kadar gerilir). 1536 px genisligindeki boyali resimlerde 12,5 % = 192 px; ex/genis resimlerde (stage1_tam_genis 1918 px) 240 px. Asagida her haritanin kendi px degeri var.

Olcu: B+ acilis zoom = zc*0,8 (zc = max(W/G.w, H/G.h)); gorunen dunya genisligi V = W/zoom; ekranlar 844x390, 667x375, 1050x450, 21:9 (1000x430), en genis 2,33:1. Yan genisleme = max(gerekli*1,10; (Vmax+40-G.w)/2). Kod kapisi: yeni G.w >= Vmax+40.

| harita | video | yan dunya | yan px | yeni tuval px | 844x390 gerekli yan | 667x375 | 1050x450 | 21:9 | Vmax | yeni G.w | kapi | orta fark | yol/yapi kenara dayanir (gozle) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| kizilay_tam | - | 317 | 212 | 1960x1024 | 288.0 | 288.0 | 288.0 | 288.0 | 2880.0 | 2940.0 | OK | 0 | GOZLE: iki kenarda yol/yapi kenara degmiyor (yol ic tarafta): orman ve kirmizi zemin dogal devam. |
| stage10_donus | var | 397 | 212 | 1960x819 | 360.0 | 267.5 | 360.0 | 360.0 | 3600.0 | 3675.0 | OK | 0 | GOZLE: sol kenarda iki yol (y~%20 ve %37) kenara dayaniyor: dis kenara kadar surmeli. Sag kenarda tas halka/du |
| stage10_tam | var | 397 | 212 | 1960x1024 | 360.0 | 360.0 | 360.0 | 360.0 | 3600.0 | 3675.0 | OK | 0 | GOZLE: sol kenarda yol (y~%40) kenara dayaniyor: dis kenara kadar surmeli. Sag kenara yakin duvar/sutun halkas |
| stage11_donus | - | 317 | 212 | 1960x1024 | 288.0 | 288.0 | 288.0 | 288.0 | 2880.0 | 2940.0 | OK | 0 | GOZLE: sol kenarda kisa yol (y~%52) kenara dayaniyor: dis kenara kadar surmeli. Sag kenarda yapi yok (duz zemi |
| stage11_tam | - | 397 | 212 | 1960x1024 | 360.0 | 360.0 | 360.0 | 360.0 | 3600.0 | 3675.0 | OK | 0 | GOZLE: sol kenarda iki yol (y~%22 ve %72) kenara dayaniyor: dis kenara kadar surmeli. Sag kenara yakin tas mey |
| stage12_donus | var | 396 | 264 | 2444x1277 | 359.2 | 359.2 | 359.2 | 359.2 | 3592.5 | 3666.0 | OK | 0 | GOZLE: iki kenarda yol/yapi kenara degmiyor (patika ve duvar parcasi ic tarafta): kar ve orman dogal devam. |
| stage12_tam | - | 317 | 212 | 1960x1024 | 288.0 | 288.0 | 288.0 | 288.0 | 2880.0 | 2940.0 | OK | 0 | GOZLE: sol kenarda iki yol (y~%35 ve %80) kenara dayaniyor: dis kenara kadar surmeli. Sag kenarda yol yok. |
| stage13_donus | var | 397 | 212 | 1960x819 | 360.0 | 267.5 | 360.0 | 360.0 | 3600.0 | 3675.0 | OK | 0 | GOZLE: sol kenarda ust yol (y~%17) kenara dayaniyor: dis kenara kadar surmeli. Sag kenarda yapi yok (kayalik;  |
| stage13_tam | var | 397 | 212 | 1960x1024 | 360.0 | 360.0 | 360.0 | 360.0 | 3600.0 | 3675.0 | OK | 0 | GOZLE: sol kenarda yol (y~%25) kenara dayaniyor: dis kenara kadar surmeli. Sag kenara yakin kisa duvar parcasi |
| stage14_donus | - | 317 | 212 | 1960x1024 | 288.0 | 288.0 | 288.0 | 288.0 | 2880.0 | 2940.0 | OK | 0 | GOZLE: sol ve sag kenarda yol kenara degmiyor (soluk patika ic tarafta). Kenar serit referansinda 4 renkli kri |
| stage14_tam | var | 397 | 212 | 1960x1024 | 360.0 | 360.0 | 360.0 | 360.0 | 3600.0 | 3675.0 | OK | 0 | GOZLE: sol kenar buz/deniz (yol yok; kayalik yolun yaninda ic tarafta). Sag kenarda kale duvari/meydan kenara  |
| stage15_donus | - | 397 | 212 | 1960x1024 | 360.0 | 360.0 | 360.0 | 360.0 | 3600.0 | 3675.0 | OK | 0 | GOZLE: sol kenarda ust yol (y~%17) kenara dayaniyor: dis kenara kadar surmeli. Sag kenarda yapi yok (orman). |
| stage15_tam | var | 397 | 212 | 1960x1024 | 360.0 | 360.0 | 360.0 | 360.0 | 3600.0 | 3675.0 | OK | 0 | GOZLE: sol kenarda yatay yol (y~%29) kenara dayaniyor: dis kenara kadar surmeli. Sag kenarda duvar/meydan kena |
| stage16_donus | - | 317 | 212 | 1960x1024 | 288.0 | 288.0 | 288.0 | 288.0 | 2880.0 | 2940.0 | OK | 0 | GOZLE: sol kenarda iki yol (y~%37 ve %82) kenara dayaniyor, sag kenarda da soluk yol (y~%38) kenara dayaniyor: |
| stage16_tam | var | 397 | 212 | 1960x1024 | 360.0 | 360.0 | 360.0 | 360.0 | 3600.0 | 3675.0 | OK | 0 | GOZLE: sol alt kosede yol (y~%85) kenara dayaniyor: dis kenara kadar surmeli. Sag kenarda yol yok (kemik yapil |
| stage1_donus | var | 397 | 212 | 1960x819 | 360.0 | 267.5 | 360.0 | 360.0 | 3600.0 | 3675.0 | OK | 0 | GOZLE: sol kenarda iki yol (y~%24 ve %70) kenara dayaniyor: dis kenara kadar surmeli. Sag kenarda yapi yok (or |
| stage1_tam | var | 396 | 264 | 2446x1278 | 359.6 | 359.6 | 359.6 | 359.6 | 3596.2 | 3669.0 | OK | 0 | GOZLE: sol kenarda alt yol (y~%69) kenara dayaniyor: dis kenara kadar surmeli. Sag kenarda kale duvari/kapi ke |
| stage2_donus | var | 397 | 212 | 1960x819 | 360.0 | 267.5 | 360.0 | 360.0 | 3600.0 | 3675.0 | OK | 0 | GOZLE: sol kenarda iki yol (y~%72 ve %83) kenara dayaniyor: dis kenara kadar surmeli. Sag kenarda kale duvari  |
| stage2_tam | var | 397 | 212 | 1960x1024 | 360.0 | 360.0 | 360.0 | 360.0 | 3600.0 | 3675.0 | OK | 0 | GOZLE: sol kenarda yatay yol (y~%70) kenara dayaniyor: dis kenara kadar surmeli. Sag kenarda kale duvari/kapi  |
| stage3_donus | - | 317 | 212 | 1960x1024 | 288.0 | 288.0 | 288.0 | 288.0 | 2880.0 | 2940.0 | OK | 0 | GOZLE: sol kenarda soluk kar yolu (y~%55) kenara dayaniyor: dis kenara kadar surmeli. Sag kenarda selale/kar,  |
| stage3_tam | var | 397 | 212 | 1960x1024 | 360.0 | 360.0 | 360.0 | 360.0 | 3600.0 | 3675.0 | OK | 0 | GOZLE: sol kenarda yol (y~%26) kenara dayaniyor: dis kenara kadar surmeli. Sag kenarda kale kenara degiyor: do |
| stage4_donus | var | 397 | 212 | 1960x1024 | 360.0 | 360.0 | 360.0 | 360.0 | 3600.0 | 3675.0 | OK | 0 | GOZLE: sol kenarda yol (y~%38) kenara dayaniyor: dis kenara kadar surmeli. Sag kenarda kale duvari/meydan kena |
| stage4_tam | var | 397 | 212 | 1960x1024 | 360.0 | 360.0 | 360.0 | 360.0 | 3600.0 | 3675.0 | OK | 0 | GOZLE: sol kenarda yol yok (orman, dere ic tarafta). Sag kenarda kale duvari/meydan kenara degiyor: dogal deva |
| stage5_donus | - | 317 | 212 | 1960x1024 | 288.0 | 288.0 | 288.0 | 288.0 | 2880.0 | 2940.0 | OK | 0 | GOZLE: sol kenarda yol yok. Sag kenarda soluk patika (y~%35) kenara degiyor: dis kenara kadar surmeli. |
| stage5_tam | var | 397 | 212 | 1960x1024 | 360.0 | 360.0 | 360.0 | 360.0 | 3600.0 | 3675.0 | OK | 0 | GOZLE: sol kenarda yol alt kosede (y~%90) kenara dayaniyor: dis kenara kadar surmeli. Sag kenarda yol yok. |
| stage6_donus | - | 397 | 212 | 1960x1024 | 360.0 | 360.0 | 360.0 | 360.0 | 3600.0 | 3675.0 | OK | 0 | GOZLE: sol kenarda iki ahsap iskele (y~%22 ve alt kose %95) kenara dayaniyor: dis kenara kadar surmeli. Sag ke |
| stage6_tam | var | 397 | 212 | 1960x1024 | 360.0 | 360.0 | 360.0 | 360.0 | 3600.0 | 3675.0 | OK | 0 | GOZLE: sol kenarda ahsap iskele/koprü (y~%27) kenara dayaniyor: dis kenara kadar surmeli. Sag kenarda tas meyd |
| stage7_donus | - | 397 | 212 | 1960x1024 | 360.0 | 360.0 | 360.0 | 360.0 | 3600.0 | 3675.0 | OK | 0 | GOZLE: sol kenarda alt yol (y~%77) kenara dayaniyor: dis kenara kadar surmeli. Sag kenarda yol ic tarafta, ken |
| stage7_tam | var | 397 | 212 | 1960x1024 | 360.0 | 360.0 | 360.0 | 360.0 | 3600.0 | 3675.0 | OK | 0 | GOZLE: sol kenarda alt yol (y~%78) kenara dayaniyor: dis kenara kadar surmeli. Sag kenarda yol ic tarafta (ken |
| stage8_donus | - | 317 | 212 | 1960x1024 | 288.0 | 288.0 | 288.0 | 288.0 | 2880.0 | 2940.0 | OK | 0 | GOZLE: sol kenarda yol (y~%30) kenara dayaniyor: dis kenara kadar surmeli. Sag kenarda alt kosede iskele/deniz |
| stage8_tam | var | 317 | 212 | 1960x1024 | 288.0 | 288.0 | 288.0 | 288.0 | 2880.0 | 2940.0 | OK | 0 | GOZLE: sol kenarda iki yol (y~%44 ve %75) kenara dayaniyor: dis kenara kadar surmeli. Sag kenarda genis meydan |
| stage99_tam | - | 317 | 212 | 1960x1024 | 288.0 | 288.0 | 288.0 | 288.0 | 2880.0 | 2940.0 | OK | 0 | GOZLE: sol kenarda iki yol (y~%40 ve %77) kenara dayaniyor: dis kenara kadar surmeli. DIKKAT: sag serit refera |
| stage9_donus | - | 317 | 212 | 1960x1024 | 288.0 | 288.0 | 288.0 | 288.0 | 2880.0 | 2940.0 | OK | 0 | GOZLE: sol kenarda gri yol (y~%48) kenara dayaniyor: dis kenara kadar surmeli. Sag kenarda yapi yok (duz zemin |
| stage9_tam | var | 397 | 212 | 1960x1024 | 360.0 | 360.0 | 360.0 | 360.0 | 3600.0 | 3675.0 | OK | 0 | GOZLE: sol kenarda ust yol (y~%17) kenara dayaniyor: dis kenara kadar surmeli. Sag kenarda yol ic tarafta, yap |

Toplam 34 harita. Hicbir haritada genisleme gereksiz degil (en dar: ex=0 haritalar 317 dunya birimi, digerleri ~397).

## Video / maske
Videolu haritalarda canli katman orta alanda kalir; video YENIDEN YAPILMAZ. Ama kod (ex/ey/vOy'li haritalarda tabloVideo: vx=G.x, vw=G.w) videoyu tum G'ye gerer: genisleyince bozulur. Kural: video ve maske `vx = G.x + pad_dunya`, `vw = eski G.w` (pad_dunya: her haritanin genislesme.json > video_maske.video_x_kayma_dunya). ex/ey/vOy'siz haritalarda video zaten yalniz orta alana oturur (etkilenmez). Kod degisikligini oyun-testi kolu yapacak.

## Dikey pay
Genisleme yalniz yatay: tuval yuksekligi onayli resimle ayni. 1050x450 / 0,8'de dikey pay en cok 3 dunya birimi (stage1_donus, stage2_donus, stage10_donus, stage13_donus), kabul.

## Donus kontrolu
`araclar/e_orta_kontrol.py <gelen.png> <onayli.png> <yan_px>`: kayma <= 0,5 px, orta ort. fark <= 2, yanlar bos/duz renk degil, seffaf degil.
