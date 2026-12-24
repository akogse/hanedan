# Kale atıf tutarlılığı taraması (N199/3, salt okuma)

Ölçüt: ANAYASA G10 (görev metninden): oyundaki kale her bölümde O BÖLÜMDE TUTULAN YERİN kalesidir; bölüm, diyalog, olay, vakayiname, ipucu metinleri kaleye ve yere yaptıkları atıfta çelişmemeli. Yer adları H2'ye uymalı. Bu belge metne DOKUNMAZ; düzeltmeyi inceleyen onaylar.

Not: `ANAYASA.md` bu dalda G9/G10 maddesini içermiyor (yalnız H1-H7 var); ölçüt görev tanımındaki G10 cümlesidir.

## 0. Tarama kapsamı ve sınırlar
- Tarandı: `araclar/hikaye32.py` (kaynak; bu depoda `kaynak/` altında DEĞİL `araclar/` altında) H, OLAY, VAKA; `kaynak/oyun.js` TR (4000-5900) ve EN (5900-7300) sözlüklerinin hy.*, olay.*, vaka.*, stage.*, donus.*, sefer.*, kizilay.*, mektup.*, rh.*, kat.*, tut.*, taktik.* anahtarları; `SEFER`/`seferBolum`/`seferHarita` (oyun.js ~14565-14670) yer çözümlemesi; `kaynak/vakayiname.js` şablonları.
- `kaynak/oyun.js` içindeki hy.* metinleri `hikaye32.py` ile karşılaştırıldı: yalnız hy.1.pre.0-3 ayrışıyor (oyun.js'te kısaltılmış, hy.1.pre.2 ve .3 yok); `araclar/hikaye_uygula.py` yeniden çalıştırılırsa kısaltma geri alınır. Diğer 100+ satır birebir aynı; vaka.* ve olay.* aynı.
- TARANAMADI: seslendirme (ses/) transkriptleri; magaza/ ve gizlilik metinleri; `kaynak/arayuz.js` ve diğer .js dosyalarındaki gömülü metinler (yalnız `{yer}` araması yapıldı); canlı oyunda çalışan ekran (bölüm başına gerçekten hangi dönüş yerinin çıktığı kod okumasıyla çıkarıldı, oyunda gözle doğrulanmadı); `assets/` görsellerinin içindeki yazılar.

## 1. Yer çözümlemesi (kod okumasından)
32 bölüm = 16 harita x 2. Bölüm no -> oynanan harita ve ekranda yazan yer adı (`seferBolum`: ilk ziyaret = `stage.h`, her dönüş = `donus.h`):

| Bölüm | Tür | Harita | Ekranda yer adı (TR / EN) |
|---|---|---|---|
| 1, 2 | ilk ziyaret | 1, 2 | Sınır Karakolu / Border Outpost; Yanık Değirmen / Burnt Mill |
| 3 | seçim (1 veya 2) | seçilen | Gözcü Tepesi Harabesi / Watch Hill Ruins veya Taşkın Çayırı / Flooded Meadow |
| 4 | düşen (öbürü) | kalan | aynı iki ad, tersi |
| 5, 6 | ilk ziyaret | 3, 4 | Kuzgun Geçidi; Taş Köprü |
| 7 / 8 | seçim / düşen | 3 veya 4 | Donmuş Geçit / Frozen Pass; Yıkık Su Kemeri / Broken Aqueduct |
| 9, 10 | ilk | 5, 6 | Fırtına Tepesi; Sisli Bataklık |
| 11 / 12 | seçim / düşen | 5 veya 6 | Şimşek Sırtı / Thunder Ridge; Buzlu Sazlık / Frozen Reeds |
| 13, 14 | ilk | 7, 8 | Yağmacı Kampı; Kızıl Pençe Kalesi / Redclaw Keep |
| 15, 16 | dönüş (sabit) | 7, 8 | Kervan Mezarlığı / Caravan Graveyard; Kızıl Pençe Limanı / Redclaw Harbor |
| 17, 18 | ilk | 9, 10 | Kül Yağmuru; Taş Bekçiler |
| 19 / 20 | seçim / düşen | 9 veya 10 | Lav Yarığı / Lava Rift; Devlerin Vadisi / Valley of Giants |
| 21, 22 | ilk | 11, 12 | Fısıltılar Mezarlığı; Kuzey Kalesi'nin Düşüşü |
| 23 / 24 | seçim / düşen | 11 veya 12 | Çanlı Manastır / Bell Monastery; Kuşatma Hendekleri / Siege Trenches |
| 25, 26 | ilk | 13, 14 | Koç ve Kalkan; Element Mabedi |
| 27 / 28 | seçim / düşen | 13 veya 14 | Demirciler Kasabası / Smiths' Town; Kristal Uçurumlar / Crystal Cliffs |
| 29, 30 | ilk | 15, 16 | Kuzey Kalesi'ni Geri Al; Kemik Taht |
| 31, 32 | dönüş (sabit) | 15, 16 | Kraliyet Bahçeleri / Royal Gardens; Kemik Ormanı / Bone Forest |
| 199 (Kızıl Ay) | özel | harita 1 geometrisi, özel görsel | "Kızıl Ay" (yer adı yok) |

## 2. Sistemik bulgu (S1): {yer} hep İLK ZİYARET adını verir, ekran dönüşte DÖNÜŞ adını gösterir
`oyun.js:14659` (`eventP`) ve `:15754` (diyalog) `{yer}` = `m("stage."+harita)`. Dönüş bölümlerinde ekran başlığı/plaka ise `donus.<harita>`. Sonuç: oyuncu "Gözcü Tepesi Harabesi"nde savaşırken diyalog "Sınır Karakolu bizim" der. Kodun kendi yorumu (satır ~14670) "dönüş ziyareti ... yakınındaki yeni bir yer" diyor; yani metin ile harita aynı yeri kastetmiyor. G10'a göre kale dönüşte DÖNÜŞ yerinin kalesidir. Etkilenen `{yer}` satırları (TR+EN çift sayılır): hy.3.pre.1, hy.3.post.0, hy.4.pre.0, hy.4.post.2, hy.7.pre.1, hy.8.pre.0, hy.11.pre.1, hy.12.pre.0, hy.19.pre.1, hy.23.pre.2, hy.27.pre.2 (11 anahtar); sefer.secim/dusen/savunma/gerial.event (4 anahtar, 16 dönüş bölümünde görünür); bonus.kapali (1). Toplam 16 anahtar.
Öneri (tek kod/metin kararı, iki seçenek): (a) dönüş bölümlerinde `{yer}` = `donus.<h>` adı (kod 1 satır) ve diyalog bu adlara göre okunur; veya (b) donus adları "aynı yerin ikinci anı" olarak yeniden tanımlanır (G9 taslağı bu yönde yazıldı: dönüş = ilk ziyaret yerinin yakınındaki, onun kalesine bağlı yer) ve `{yer}` iki adı da taşır ("Sınır Karakolu"nun Gözcü Tepesi Harabesi). Hangisi seçilirse aşağıdaki satır satır bulgular buna göre kapanır.

## 3. Satır satır bulgular
Önem: Y yüksek (oyuncu ekranda doğrudan çelişki görür), O orta (belirsiz), D düşük (üslup/terim).

| Bölüm | Yer (ekranda) | Metin anahtarı | Satır (TR / EN) | Sorun | Öneri | Ö |
|---|---|---|---|---|---|---|
| 2 | Yanık Değirmen | stage.2.event, hy.2.post.0, vaka.2.metin | "köylüler kaleye sığınıyor" / "Villagers flee to the castle" ; "Hepimiz kaleye vardık" / "We all made it to the castle" ; "köylüler kaleye koştu" / "ran for the castle" | Tutulan yer değirmen/köy; hangi kale? Kuzey Kalesi (başka yer) gibi okunur; yerin kalesi adsız | Yerin kalesine ad ver (dünya kitabına "Değirmen Kalesi" ya da "köy kalesi") veya "kaleye" yerine "ambara/surlu çiftliğe" | O |
| 3 | Gözcü Tepesi Harabesi veya Taşkın Çayırı | hy.3.pre.0 | "İki duman birden yükseliyor: karakoldan ve değirmenden" / "the outpost and the mill" | Oynanan yer adı dönüş (harabe/çayır); metin ilk ziyaret yerlerini sayar. S1 | S1 kararına göre | O |
| 3 | aynı | hy.3.pre.1, hy.3.post.0 | "{yer} bizim" / "{yer} still stands" | S1: {yer}=Sınır Karakolu/Yanık Değirmen, ekran dönüş adı | S1 | Y |
| 3 | aynı | sefer.secim.event | "{yer} senin" | S1 | S1 | Y |
| 4 | dönüş (öbür yer) | hy.4.pre.0, hy.4.post.2 | "{yer} artık goblin şefinin elinde" / "{yer} yeniden bizim" | S1; ayrıca "yeniden bizim" sonrası dönüş yeri değil ilk ziyaret yeri geri alınmış gibi | S1 | Y |
| 4 | aynı | sefer.dusen.event | "{yer} düştü. Komutanı içeride" | S1 | S1 | Y |
| 7 | Donmuş Geçit veya Yıkık Su Kemeri | hy.7.pre.0 | "Geçit de köprü de aynı gece kuşatıldı" / "The pass and the bridge" | Ekranda "Kemer" (su kemeri), metin "köprü" der; "Donmuş Geçit" ile "Kuzgun Geçidi" karışır | S1; ya "köprü" yerine "su kemeri" ya "ilk ziyaret yerleri" açıkça | O |
| 7 | aynı | hy.7.pre.1 | "{yer} bizim" | S1 | S1 | Y |
| 8 | Yıkık Su Kemeri veya Donmuş Geçit | hy.8.pre.0 | "{yer} üzerinde bayrak dikti" / "raised his banner over {yer}" | S1 (hikaye_dolgu.json "8" metni Yıkık Su Kemeri'ni adıyla kullanıyor; hy ise Taş Köprü der: iki kaynak birbiriyle de çelişir) | Dolgu ve hy aynı adı kullansın | Y |
| 11 | Şimşek Sırtı veya Buzlu Sazlık | hy.11.pre.0 | "Tepe de bataklık da yanıyor" / "The hill and the swamp are both burning" | Ekran adı "Buzlu Sazlık" (donmuş) iken "bataklık yanıyor"; "Şimşek Sırtı" ≠ "tepe"; yangın/donma çelişir | S1; "yanıyor" yerine "kuşatıldı" | O |
| 11 | aynı | hy.11.pre.1 | "{yer} bizim" | S1 | S1 | Y |
| 12 | dönüş (öbür yer) | hy.12.pre.0 | "{yer} üzerinde bayrak dikti" | S1 | S1 | Y |
| 14 | Kızıl Pençe Kalesi | hy.14.pre.1, hy.14.pre.2 | "Surlarda yalnız adamları var" ; "Duvarları tek tek alın" / "Take the walls one by one" | Oyuncu saldıran gibi konuşulur; oyunda kale oyuncunun savunduğu yer (G10: tutulan yerin kalesi). Kale Garrik'in kalesi olduğu için "bizim kale" okunmaz | Tek cümle ekle: "kale artık bizim hattımız" veya savunma dili ("kalenin kapısını tutun") | O |
| 14 | aynı | hy.14.pre.0/hy.13.post/hy.16 (EN) | "Welcome to my castle" ; "his castle" ; "my castle" (yer adı EN "Redclaw Keep") | Terim: aynı yer EN'de castle/keep karışık (H3) | EN'de yer adı "Redclaw Keep", genel sözcük "keep" | D |
| 15 | Kervan Mezarlığı (dönüş 7) | hy.15.pre.0 | "Kampı tuttuk sanıyorduk. Gece iki yoldan birden sardılar" / "the camp" | Ekranda "Kervan Mezarlığı" (donus.7), metin "kamp" der (Yağmacı Kampı ilk ziyaret adı) | S1 | Y |
| 15 | aynı | hy.15.pre.1 | "Burayı tutarsak kalesine giden yol temizlenir" | "Burası" = Kervan Mezarlığı; ok | Sorun yok (kale = Garrik'in kalesi, başka yer) | - |
| 15 | aynı | sefer.savunma.event | "{yer} yeniden kuşatıldı" | S1 | S1 | Y |
| 16 | Kızıl Pençe Limanı (dönüş 8) | hy.16.pre.0 | "Aldric! Kalemi bana geri vermeye mi geldin?" / "give me back my castle" | Ekranda "Liman"; Garrik "kalem" der. Hem hy.15.post "Kızıl Pençe Kalesi'nin üstünde fırtına" hem hy.16 "kalem" ile sahne Liman'da geçiyor; G10'a göre kale = limanın kalesi, Garrik'in Kalesi 14. bölümde "bizim" olmuştu | "Kalemi" yerine "limanımı"/"Redclaw Harbor'ı"; veya dönüş yerini "Kızıl Pençe Kalesi'nin limanı" diye bağla | Y |
| 16 | aynı | sefer.gerial.event | "{yer} son kez kana bulanacak" / "{yer} bleeds one last time" | S1 ({yer}=Kızıl Pençe Kalesi ≠ ekran Liman); ayrıca "kana bulanacak" H7 (kan yok) | "{yer} son kez sarsılacak"; S1 | Y |
| 19 | Lav Yarığı veya Devlerin Vadisi | hy.19.pre.1 | "{yer} bizim" | S1 | S1 | Y |
| 19 | aynı | hy.19.post.0 | "Surlarda bir adam gördüm" / "on the walls" | Öbür yer Kül Yağmuru/Taş Bekçiler alanı; surlu yer değil; "surlar" hangi yerin? | "öbür yerin hattında" | D |
| 20 | Devlerin Vadisi veya Lav Yarığı | sefer.dusen.event | "{yer} düştü. Komutanı içeride" | S1 | S1 | Y |
| 20 | Devlerin Vadisi | (dolgu "20", EN) | "Valley of the Giants", "Red Claw cloak" | H2: oyun.js EN "Valley of Giants", "Redclaw" (tek sözcük) | Dolgu EN'i oyun.js'e hizala | D |
| 22 | Kuzey Kalesi'nin Düşüşü | hy.22.pre.0 vs pre.1 | "Kaleniz düştü bile" / "has already fallen" ; "Kale düşüyor!" / "The keep is falling!" | Aynı perdede kale hem düşmüş hem düşüyor; ayrıca bölüm "kale canı > 0" ile kazanılıyor (UI "Kalan kale canı") ama anlatı kalenin düştüğünü söylüyor: G10 ile gerilim | pre.0'ı "Kaleniz düşmek üzere / düşüyor" yap; ya da kale canı yerine bu bölümde "yol/tahliye" sayacı anlatısı | O |
| 23 | Çanlı Manastır veya Kuşatma Hendekleri | hy.23.pre.0 | "Mezarlık ve kalenin enkazı" / "The graveyard and the ruins of the keep" | Seçim iki ilk ziyaret yerini (Mezarlık, Kuzey Kalesi) anar; ekran adı "Çanlı Manastır"/"Kuşatma Hendekleri". S1 | S1 | O |
| 23 | aynı | hy.23.pre.2, sefer.secim.event | "{yer}. Bu sefer geri adım yok." | S1 | S1 | Y |
| 24 | Kuşatma Hendekleri veya Çanlı Manastır | sefer.dusen.event; dolgu "24" | "{yer} düştü" ; dolgu: "Kuzey Kalesi ... enkazını Varhol Komutanı ve Iskar tutuyor" | Dolgu yalnız tek dal (Mezarlık savunuldu, Kuzey Kalesi düştü) için yazılmış; öbür dalda ekran Çanlı Manastır ve komutan Mezarlık'ta | İkinci dal için dolgu notu ("Çanlı Manastır" sürümü) | O |
| 26 | Element Mabedi | hy.26.pre.0 | "Dört tapınak" / "Four shrines" | H3: yer adı "Mabet", metin "tapınak"; hy.18 "mabet" (Taş Bekçiler) ile de karışır | "Dört mabet" ya da "dört kutsal yer" | D |
| 27 | Demirciler Kasabası veya Kristal Uçurumlar | hy.27.pre.0, .1 | "Ocak da mabet de kuşatıldı" / "The forge and the temple" ; "Mabedi kaybedersek..." | İlk ziyaret yerleri (ocak/mabet) anılır; ekran adı kasaba/uçurum; "mabet" Kristal Uçurumlar'da yok | S1 | O |
| 27 | aynı | hy.27.pre.2, sefer.secim.event | "{yer}" | S1 | S1 | Y |
| 28 | Kristal Uçurumlar veya Demirciler Kasabası | sefer.dusen.event; dolgu "28" | "{yer} düştü" | S1; dolgu tek dal | S1 | Y |
| 31 | Kraliyet Bahçeleri (dönüş 15) | hy.31.pre.0, hy.31.pre.1 | "Kuzey Kalesi gece yarısı iki yoldan kuşatıldı" ; "Bu duvarları bir kez kaybettim" / "I lost these walls once" | Ekran "Kraliyet Bahçeleri"; metin Kuzey Kalesi ve duvarlarından söz eder: kale kimin? G10 doğrudan çelişki | "Kraliyet Bahçeleri, Kuzey Kalesi'nin bahçe surları" gibi yer bağı veya S1 | Y |
| 31 | aynı | sefer.savunma.event | "{yer} yeniden kuşatıldı" | S1 ({yer}=Kuzey Kalesi'ni Geri Al) | S1 | Y |
| 32 | Kemik Ormanı (dönüş 16) | hy.32.pre.0, hy.32.post.1, sefer.gerial.event | "Yüzyıllardır uyuyordum... borç ödenecek" ; "tahtın arkasında bir kapı" ; "{yer} son kez..." | Ekran "Kemik Ormanı"; hy.28 ve hy.30 "Kemik Taht" der, 32'de tahta atıf var ama harita ormanda; kale (G10) = orman? Belirsiz | Dönüşü "Kemik Taht'ın ormanı/dış avlusu" diye bağla; post.1 "tahtın arkasında" -> "ormanın ucunda" | O |
| 199 | Kızıl Ay (yer adı yok; harita 1 geometrisi) | hy.199.pre.0, pre.2, mektup.10, kizilay.olay | "kalenin en eski kulesi" ; "bu kale dedemin" / "this castle is my grandfather's" ; "kalenin en eski kulesine çık" | Kale Kuzey Kalesi (dedenin) olmalı ama bölümde yer adı yok, harita 1 (Sınır Karakolu) geometrisi kullanılıyor | `kizilay.ad`/olay'a yer adı ekle ("Kuzey Kalesi'nde Kızıl Ay") veya görseli Kuzey Kalesi ile eşle | O |
| Tüm kronik | (genel) | vakayiname.js şablonları boss/kacti/kusursuz/yikildi | "surlarımızın önünde yenildi", "Düşman surlara elini bile süremedi", "{boss} fled ... our walls held" | Yer-agnostik "surlar": saldırı bölümlerinde (7, 8, 13, 14, 30) ve surun olmadığı yerlerde (9 Kül Yağmuru, 17, 21 Mezarlık, 32 Orman) yanlış; "bizim sur" kaleyi yerin kalesi saymaz | Şablona `{kale}` (yerin kale adı) eklenmesi veya yalnız sur-uyumlu bölümlerde kullanım | O |
| 1 | Sınır Karakolu | hy.1.pre.* (oyun.js ile araclar farkı) | oyun.js "karakoldan duman yükseliyor"; kaynak "sınır karakolundan" ; pre.2/.3 (Thorgar/Velmora) oyun.js'te yok | Tutarlılık sorunu değil, kaynak/üretici ayrışması: hikaye_uygula.py yeniden çalışırsa metin geri döner; hy.1.pre.3 "karakolu kurtaralım" (yer atfı) yeniden gelir | Hangisi kaynak? Karar verilsin | D |
| 1 | Sınır Karakolu | rh.z1.0 | "Karakol ayakta! ... kale ne kadar az yara alırsa" | Uyumlu (karakol = kale) | Sorun yok; model satır (diğer bölümler bu kalıba uysun) | - |

## 4. Özet sayılar
- Sistemik S1: 16 metin anahtarı (11 hy.* + 4 sefer.*.event + bonus.kapali; her biri TR+EN çift); 16 dönüş bölümünün (3,4,7,8,11,12,15,16,19,20,23,24,27,28,31,32) hepsinde görünür.
- S1 DIŞINDA ek bulgu: 22 satır. Bölümlere göre: b1: 1 (D, kaynak ayrışması); b2: 1 (O, 3 anahtar); b3: 1 (O); b7: 1 (O); b8: 1 (Y, dolgu "8" Yıkık Su Kemeri ile hy.8 "Taş Köprü"/{yer} adı farklı); b11: 1 (O); b14: 2 (O + D); b15: 1 (Y); b16: 2 (Y, Y: "kalemi", "kana bulanacak"); b19: 1 (D); b20: 1 (D, dolgu EN adı); b22: 1 (O); b23: 1 (O); b24: 1 (O, dolgu tek dal); b26: 1 (D); b27: 1 (O); b31: 1 (Y); b32: 1 (O); b199: 1 (O); vakayiname.js şablonları: 1 (O).
- Y (yüksek) önem: S1'in tamamı + b8, b15, b16 (iki satır), b31. Kale ile doğrudan çelişen en açık üç yer: b16 (Garrik "kalemi" der, ekran Liman), b31 (Kuzey Kalesi duvarları, ekran Kraliyet Bahçeleri), b15 (kamp, ekran Kervan Mezarlığı).
- Kale ile çelişmeyen, model alınabilecek: b1 (rh.z1.0 karakol = kale), b22/b29 (Kuzey Kalesi ilk ziyaret: b22 ve b29 metinleri yerle uyumlu; yalnız b22 içi tutarsızlık).

## 5. H2 ad politikası kontrolü (taranan yer adları)
- TR/EN çiftleri tutarlı: stage.* ve donus.* adları H2'ye uyuyor (Kızıl Pençe Kalesi/Redclaw Keep; Kızıl Pençe Limanı/Redclaw Harbor; "Redclaw" TR sözlükte kalmamış, taranan anahtarlarda İngilizce lakap sızıntısı bulunamadı).
- Sapmalar: dolgu "20" EN "Valley of the Giants" (oyun.js: "Valley of Giants") ve "Red Claw cloak" (oyun.js: "Redclaw"). EN `stage.7.event` "Redclaw’s camp" iyelikli (dünya kitabı 6.3 buna izin veriyor).
- Dünya kitabı 4. bölümde dönüş yer adları "Kızıl Pençe Limanı (8)", "Demirciler Kasabası (13)" gibi numaralı yazılmış; tabloda her dönüş yerinin hangi ilk ziyaret yerine bağlı olduğu yok (G10 için gerekli): öneri, dünya kitabına "yer -> kale adı -> dönüş yeri" üç sütunlu tablo eklenmesi.
