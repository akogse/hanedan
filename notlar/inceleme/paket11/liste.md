# PAKET 11 — ANA LİSTE (yayına kadar gereken HER görsel; tek liste, teslim parça parça)

**Toplam ChatGPT isteği: 32** (11a 6 VERİLDİ + 11b 12 + 11c 4 + 11d 7 + 11e 3; 11b'nin ilk üçü: amb_kul, amb_toz yeniden (N167-2) ve açık zemin için koyu amb_koyu_toz_kul (N169)) → yeni üretilecek 26; +2 isteğe bağlı (Kızıl Ay gözcü/balista). ~100 parça/hücre. Paket 10 (`../paket10/liste.md`; düğmeler dg_k_*, oklar, boss/düşman animasyonları, zafer animasyonları, logo) ayrı ve bu listeye GİRMEZ (tekrar yok). Animasyon: ChatGPT video üretiyor (N169); 11b ambiyansları video, 11c ambiyansları sprite ya da video olarak yeniden değerlendirilir.
Kaynaklar: ANAYASA §1 A2, §14b; GOREVLER N151/N154/N155/N156/N158/N161/N162/N163; derinlik_gorsel_istegi.md, derinlik_envanteri.md, sanat_envanteri.md, buyuk_plaka_istegi.md, onay_bekleyen.md "Görsel istekleri", kalite_envanteri.md, malzemeler.json, susleme_seviyeleri.json, yazi_rolleri.json, kizilay_yeniden.md (k156).

## Öncelik yöntemi
Puan = GÖRÜNME (1-5) x KUSUR AĞIRLIĞI (1-5). Görünme: her oyuncu her oturumda gördüğü ekran 5 (savaş HUD, üst çubuk, harita, brifing), her seansta 1-2 kez 4 (zafer/yenilgi, kule kartı, duraklat), günlük/seyrek 3 (mağaza, kahraman, ayarlar), nadir 2 (vakayiname, ferman, etkinlik), yalnız satın alana/kozmetikle 1. Kusur: derinlik_envanteri/kullanıcı bildirimi doğrudan "düz baskı/yapıştırma" ya da taşma = 5; kodla çizilmiş ya da taşıran plaka = 4; zayıf kimlik/uyumsuz = 3; eksik süs = 2; ek tat = 1. Parça sırası puan sırasıdır, bir parça yalnız karar kesinse verilir (N162).

## Parça planı
| parça | içerik | istek | karar kesin | durum |
|---|---|---|---|---|
| 11a | kule_firtina_1_kizilay, amb_altin_huzme, amb_kul, amb_mum_isigi, amb_toz, panel_golge | 6 | evet | **VERİLDİ (N163)**; amb_kul ve amb_toz çok seyrek çıktı → 11b A/B ile yeniden |
| 11b | ÖNCE amb_kul + amb_toz yeniden (yoğunluk x4) + amb_koyu_toz_kul (açık zemin), sonra plakalar, malzeme çerçeveleri, rödaj/gölge/vinyet, düğüm sancakları, karşı kart, rozet/ikon, Kızıl Ay kışla/fırtına2-3/ayaz, menzil | 9 | evet | **HAZIR** → `11b/istem.md` |
| 11c | malzeme zeminleri (döşenebilir), ambiyans kareleri | 4 | kısmen (ölçü A3 sonrası) | bekliyor |
| 11d | vakayiname gravürleri, çağ sonu, ferman mühürleri/vitrin, kitap masası | 7 | kısmen (N140 soruları) | bekliyor |
| 11e | mağaza ekran görüntüsü arka planları, simge | 3 | hayır (A3 kilidi sonrası) | bekliyor |

## Ana liste (sıra = öncelik; "İst" = istek no / hücre)
Karışım: N normal, ADD ekleyici, MUL çarpan. "Mevcut" = assets'ten yeniden kullanım denetimi.

| # | Dosya | Boyut | Yer | Neden (kusur/kural) | Referans kırpık | Karışım | Puan | Karar kesin | Parça-İst | Mevcut kullanılır mı |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | plaka_kaynak_buyuk.png | 1200x400 px (3 parça) | üst çubuk, savaş HUD | N151: rakam yuvadan büyük/taşıyor; yuva ≥%50 | 11b/ref/ref_hud_kaynak_plakasi.jpg, ref_ekran_savas_hud.jpg | N | 5x5=25 | evet (kural) | 11b-1/H1 | hayır (şimdiki 1024x290, yuva %35) |
| 2 | plaka_fiyat_uzun.png | 800x200 | brifing takviye, kart, düğme altı | N151: ikon+rakam sıkışık | ref_fiyat_plakasi.jpg, ref_ekran_brifing.jpg | N | 5x4=20 | evet | 11b-1/H2 | hayır (260x87) |
| 3 | plaka_hap.png | 800x200 | "11 DALGA", "NORMAL", hız 1x hapı | N151c: hap kenara değiyor | ref_ekran_brifing.jpg | N | 5x4=20 | evet | 11b-1/H3 | hayır |
| 4 | dugum_sancak.png (+_kilitli, _boss) | 160x220 (x2) | harita düğümü | N154/N155: aynı boy çıkartma, toprağa dikili olmalı | ref_ekran_harita.jpg, ref_dugum_kilitli.jpg | N | 5x5=25 | evet (tablo_harita) | 11b-4/H1-3 | kısmen: dugum_kilitli.webp (256x278) kalır olabilir, boss/açık yok |
| 5 | giris_sancagi.png | 256x384 | yol girişi | tur 3: kodla üçgen bayrak kaldırıldı | ref_ekran_harita.jpg | N | 4x2=8 | evet | 11b-4/H4 | hayır |
| 6 | cerceve9_altin_demir / _ahsap_pirinc / _tas_altin / _kadife_altin.png | 384x384, köşe 96, 9 dilim | tüm resim yuvaları (brifing harita, afiş, kahraman kartı, portre, mağaza) | N154 K4: resim çıplak dikdörtgen; malzemeye göre çerçeve | ref_derinlik_brifing_5__harita_onizleme.jpg, ..._magaza__paket_resmi.jpg, ..._kahraman__kart_figur.jpg | N | 5x5=25 | evet (malzemeler.json) | 11b-2/H1-4 | kısmen: brf_brifing_harita_cercevesi, madalyon_cerceve tek parça dekoratif, 9 dilim DEĞİL; iç gölge yok |
| 7 | rodaj_dikdortgen / rodaj_daire / rodaj_kemer.png | 384 (9 dilim) / 256 / 256x384 | resmin üstüne, çerçevenin içinde | N154 K3: rödaj yok, resim çerçeveye sert oturuyor | ref_derinlik_zafer__rozet_portre.jpg, ..._kahraman__kart_figur.jpg | MUL | 5x5=25 | evet | 11b-3/H1-3 | hayır |
| 8 | golge_elips.png | 512x128 | figür/kule/düğüm ayak altı | N154 K7: ayak gölgesi yok | ref_derinlik_kule_bilgi__panel_alt_kenar.jpg | N (siyah alfa) | 4x5=20 | evet | 11b-3/H4 | hayır |
| 9 | vinyet_perde.png, vinyet_panel_ic.png | 1024x512, 512x256 | pencere arkası perde, panel içi | N154 K1/K2: düz karartma | ref_derinlik_duraklat__panel_alt_kenar.jpg | N / MUL | 5x3=15 | evet | 11b-3/H5-6 | kısmen: sis_seridi/ana_sis yumuşak vinyet olarak denenebilir; denenip yetmezse istek hücreleri zaten bu pakette |
| 10 | panel_golge.png | 256x256 9 dilim | tüm pencerelerin altı | N154 K2 | — | N | 5x5=25 | evet | 11a | **verildi (11a)** |
| 11 | rozet_daire_buyuk.png, rozet_etiket_kizil.png | 256x256, 320x160 | rozet, +%17 etiketi, bildirim | N151 yuva: daire rozet büyük görsel ister | ref_rozet_*.jpg | N | 4x4=16 | evet | 11b-6/H1-2 | hayır (brf_seviye_rozeti, rozet_zemin_kirmizi, bildirim_muhru küçük) |
| 12 | ikon_kapat_x.png | 256x256 | tüm kapat düğmeleri | tur 3: çapraz kılıç "savaş" okunuyor; N151d köşeye biniyor | ref_dugme_kapat.jpg | N | 5x3=15 | evet | 11b-6/H3 | hayır (dugme_kapat.webp) |
| 13 | anahtar_dolgu_acik / _kapali.png | 256x128 | ayarlar, duraklat | bulgu 34: kodla düz yeşil/kömür | ref_ekran_savas_hud.jpg | N | 3x3=9 | evet | 11b-6/H4-5 | hayır |
| 14 | geri_sayim_halkasi.png | 512x512 | dalga borusu, ikinci şans | tur 2 bulgu 33: kod çizgisi | ref_z_insa_halkasi.jpg | N | 4x3=12 | evet | 11b-6/H6 | hayır |
| 15 | karsi_saldiri_karti.png | 576x768 (tercih 1152x1536) | karşı saldırı seçimi | buyuk_plaka_istegi #2: pencere kılıçları kesiyor | ref_karsi_saldiri_karti.jpg | N | 3x5=15 | evet | 11b-5 | hayır |
| 16 | z_zafer_sancagi.png, z_yenilgi_sancagi.png (yeni) | 630x840 | zafer/yenilgi ekranı | bulgu 63: kenarda mor hale | ref_zafer_sancagi.jpg, ref_yenilgi_sancagi.jpg | N | 4x3=12 | evet | 11b-4/H5-6 | mevcut 315x420 mor haleli |
| 17 | menzil_halkasi.png | 1024x1024 | kule bilgi/kurma menzil | N148-5: kodla elips dolgu | ref_menzil_*.jpg | N | 4x3=12 | evet | 11b-8/H3 | hayır: kule_menzil_halkasi 1024x255 (zaten yassı, oran uymaz), sv_menzil turuncu 895x900 |
| 18 | kule_kisla_1-3_kizilay.png | 548x548 | Kızıl Ay seti | kizilay_yeniden: siluet %70-74 | 11b/ref/ref_kule_kisla_* | N | 1x4=4 | evet | 11b-7 | mevcut bozuk |
| 19 | kule_firtina_2-3_kizilay.png | 548x548 | Kızıl Ay | siluet %75-78 | ref_kule_firtina_* | N | 1x4=4 | evet | 11b-8/H1-2 | mevcut bozuk; firtina_1 verildi (11a) |
| 20 | kule_ayaz_1-3_kizilay.png | 548x548 | Kızıl Ay | buz hissi az | ref_kule_ayaz_* | N | 1x3=3 | evet | 11b-9 | mevcut var, zayıf |
| 21 | zemin_cadir_masasi.png, zemin_kadife.png, zemin_deri.png, zemin_demir_levha.png, zemin_tas_galeri.png, zemin_tas_kale.png | 1024x1024 DÖŞENEBİLİR (dikişsiz), ekranda 2x | brifing; mağaza/teklif; ayarlar/duraklat; kule kartı + HUD; kahraman/taç; açılış | A1 malzeme tablosu; N155 ilke 1: tek lacivert zemin = "kutu şablonu" | ref_ekran_brifing.jpg (11b), brf_zemin.webp | N | 4x4=16 | kısmen (malzeme kesin; A3 kompozisyon notu ölçü/odak) | 11c-1 (3x2) | brf_zemin.webp (1600x900) geçici yedek; tek zemin |
| 22 | zemin_kul_tas.png, zemin_zafer_parsomen.png, zemin_harita_kenar.png, zemin_vakayiname_sayfa.png | 1024x1024 döşenebilir | yenilgi; zafer paneli; savaş haritası yan şeritleri; vakayiname sayfası | A1 malzeme (kul_yanik_tas, sancak_gunisigi, eski_kitap); bulgu 24-25 geniş ekranda aynalı şerit | — | N | 3x4=12 | kısmen | 11c-2 (2x2) | hayır; harita kenarı: aynalanmış kopya şimdiki yöntem |
| 23 | amb_alev_1-3.png, amb_parilti_1-3.png | 3 kare x 256x384 / 3 x 128x128 | mum/meşale (brifing, duraklat, harita sıradaki), yıldız/sikke parıltısı | N155 ilke 6: canlı ayrıntı | — | ADD (siyah zemin) | 4x2=8 | evet | 11c-3 (3x2) | kısmen: kivilcim/duman 16-64 px çok küçük; dugum_simdiki_isik halo olarak KULLANILIR |
| 24 | amb_sancak_dalga_1-3.png, kus_suru_1-3.png | 3 kare x 160x220 / 3 x 256x192 | düğüm/zafer sancağı dalgası; harita kuş sürüsü | tur 3: kuş sürüsü mor kenarlı bulanık | — | N | 3x2=6 | evet | 11c-4 (3x2) | hayır |
| 25 | gravur_<boss>.png x10 (goblinChief, alphaWolf, banditCaptain, garrik, iskar, kemikKral, kizilHaberci, varholKomutani, buzTroluReisi, kemikDevAta) | 512x512 mürekkep, beyaz zemin→MUL | vakayiname boss sayfası | N140-4 | — | MUL | 2x2=4 | kısmen (N140 soru 4: 8 mi 10 mu) | 11d-1,2 | hayır (vaka_01..16 ve vaka_donus başka: sayfa resimleri) |
| 26 | cag_sonu_1-8.png | 768x512 | vakayiname çağ sonu | N140-5 | — | N | 2x2=4 | kısmen (soru 5: 8 mi 2 mi) | 11d-3,4 | hayır |
| 27 | ferman_muhru_1-6.png | 256x256 | fermanlar, mühür | destan_tasarimi §4/§57 | — | N | 2x2=4 | kısmen (ferman listesi ve soru 8 ad karışıklığı) | 11d-5 | kısmen: muhur_bos, alindi_muhru, efx_muhur_basma var; ferman başına ayrı yok |
| 28 | ferman_karti_9dilim.png, vakayiname_ayrac.png | 384x384, 512x64 | ferman vitrini kartı, vakayiname | ferman vitrini | — | N | 2x2=4 | kısmen | 11d-6 | kısmen: vakayiname_cerceve.webp, ayrac.webp |
| 29 | zemin_vakayiname_masa.png | 1536x1024 → 2796x1290 | vakayiname arka | tur 3: iki yanda siyah şerit | — | N | 2x2=4 | evet | 11d-7 | hayır |
| 30 | magaza_arka_1/2/3.png | 1536x1024 → 2796x1290 / 2732x2048 kırpma | mağaza ekran görüntüsü çevresi (ekran görüntüsü gerçek oyun, yalnız çevre sanatı) | ANAYASA §9 | — | N | 3x3=9 | hayır (A3 kilidi, tanitim_senaryo) | 11e-1,2 | kısmen: magaza/one_cikan_1024x500.png (Play öne çıkan) var |
| 31 | simge_1024.png son hâli | 1024x1024 | uygulama simgesi | ANAYASA §9 | — | N | 5x1=5 | hayır (kullanıcı kararı) | 11e-3 | mevcut: taç + iskelet el; son hâl mi, belirsiz |
| 32 | kule_gozcu_1-3 / kule_balista_1-3 _kizilay.png | 548x548 | Kızıl Ay | siluet %84-90 (oyunda sorun çıkarırsa) | — | N | 1x2=2 | koşullu | opsiyonel (2 istek) | mevcut var |

## Çıkarılanlar (neden gerekmedi)
- P1 panel iç ışık lekesi: mevcut z_isik / kh_kart_isik (ADD) yeterli; denenip yetmezse 11c'ye eklenir.
- A1/A2/A3/A4 ambiyans (huzme, kül, toz, mum): 11a'da VERİLDİ.
- A5 meşale: A4 alevi ile birleşti (amb_alev). Halo: dugum_simdiki_isik.webp mevcut.
- A6 sancak dalgası ve N1 `_kucuk` sürümü: kodda ölçek; dalga kareleri #24.
- T1-T3 geçişler (sancak açılışı, parşömen açılışı, sandık kapağı) ve K6 açılış parıltısı: mevcut z_zafer_sancagi/brf_parsomen_tomari/z_isik ile kod tween; ek görsel yok.
- G7 sikke ışık geçişi: #23 parıltı hücreleriyle birleşti. G3/G4 düğüm ve kule gölgesi: #8 tek gölge.
- Büyük plaka #3 (z_fiyat) ve düğme yüzleri (z_dugme_*), Yeniden Başla yüzü, ors, hız hapı: düğmeler Paket 10 #3 (dg_k_*); hız hapı #3 plaka_hap.
- Hanedan rütbe nişanları, buz_tahti/altin_cag kozmetik setleri (N142-8, N143): oyuncuya KAPALI, yayın sonrası güncelleme; yayına kadar gerekmez (karar bekler).
- Zafer animasyonları lekesiz yeniden (Aldric, Velmora, 4 kahraman): Paket 10 #1, #37-39.
- Takvim 7. gün kartı, Günün Savaşı rozeti, başlangıç paketi afişi şeridi, kh_kart_isik kemeri, duraklat Yeniden Başla yüzü: bu pakette yer almadı → belirsiz bölümüne (11b dolu; 11c'ye alınır).
- Harita tablolarının yana genişletilmiş hâli (her tablo 2800x1536): yaklaşık 20+ tablo, istek sayısı patlar; yerine #22 harita kenar dokusu denenir.
- Başka görsel için yeniden kullanım: kullanılan mevcut varlıklar "Mevcut" sütununda.

## Belirsiz / ek bilgi gereken
10. KARAR (inceleyen N169) — kapandı: kül/toz açık zeminde ADD ile görünmez (kontrast 0,14); parşömen/açık zemin ekranları için ayrı NORMAL karışımlı koyu toz+kül videosu, 11b İSTEK C (kabul: açık zeminde kontrast ≥0,35, kaplama %1-1,5, ilk-son kare farkı 0). A/B koyu ekranlarda kalır.
1. 11b'nin 9 isteği tek günlük kotaya sığar mı: ChatGPT günlük görsel sınırı kullanıcı planına bağlı, bilinmiyor. Gerekirse 11b iki güne: (gün 1) i1-i4+i6, (gün 2) i5, i7-i9. Sorulur: günlük kaç üretim?
2. Takvim 7. gün kartı, rozet_gunluk, başlangıç paketi afişi şeridi (1200x210), kemerli kart ışığı (kh_kart_isik), duraklat Yeniden Başla/Al pasif yüzü: önceki listelerde var ama bu pakette istek yok. Öneri: 11c'ye ek istek (2x2 kart ailesi), karar: kullanıcı ve ekran gruplarından sonra.
3. KARAR (inceleyen N169): ChatGPT video üretiyor; ambiyanslar (#23, #24 kuş sürüsü/sancak dalgası) 3 karelik sprite yerine VİDEO istenebilir, Kızıl Ay isabet videosu ve zafer animasyonları yeniden üretilebilir. 11c'de ambiyans istekleri video olarak yeniden değerlendirilecek; temizlik/alfa dönüşümü inceleyende.
4. Gravür sayısı 8/10 (N140 soru 4), çağ sonu 8/2 (soru 5), ferman ödülü/ad karışıklığı (soru 6-8): 11d kullanıcı yanıtına bağlı.
5. Uygulama simgesi: şimdiki (taç+iskelet el, kızıl bulut) son hâl mi? Karar bekliyor.
6. Mağaza arka planı: A3 kilidi sonrası, ekran görüntüleri çekildikten sonra; Apple 6,7" 2796x1290 (yatay) + iPad 4:3 + Play 1920x1080 hangi set zorunlu — mağaza metin klasöründen doğrulanacak.
7. ChatGPT'nin düz macenta zemin ve dikişsiz doku (döşenebilir) üretme güvenilirliği: denenir; dikişsiz çıkmazsa inceleyen kenar karışımıyla dikiş giderir.
8. Ölçü: hedefler (1200x400 vb.) ChatGPT hücre çıktısından (≈512 px) büyük; yükseltme inceleyende, bulanıksa o hücre 1024x1024 tek istek olarak yeniden istenir.
9. Kızıl Ay isabet videosu ilk karesi: yeniden üretim için video aracı gerekir (karar yok).
