# Durum matrisi (ANAYASA §0b-1 / §0b-2) — OTOMATİK ÜRETİLDİ, elle düzenlenmez

**MATRİS: toplam hücre 3313 / boş hücre 1004**  (kapsanan 2309, bunun 13 tanesi yalnız göz/cihaz etiketi = zayıf; uygulanamaz 226, ham 3539)

**Ayrı mandal (N117):** eski küme (araclar/matris_eski_kume.json, 3305 ham hücre) boş 909; sonradan eklenen 234 ham hücre boş 89. Toplam tavan gevşetilmez: üç sayı ayrı ayrı yalnız düşer (matris_mandal.json bos_hucre_eski / bos_hucre_yeni / bos_hucre_ek). Yeni küme dondu (matris_yeni_kume.json, 234 ham); sonradan eklenen 21 ham hücre (etkinlik_kilit, F54 ekranı) boş 6.
Yeni hücrelerin kaynağı (n117 birleşik durum, eski küme = kol-matris b36c3f0): ogretici_1..6 ve harita_ilk/ilk2/bas/dar/devam ekranları (A hâl ×11, B oran ×6, H düğme ×4 = 231 ham hücre; N174 geçit sürücüsü + F30, kol-takim hattı) ve G|ambiyans|amb_koyu_toz_kul (3 hücre; kol-p11b N182). Boş yeni hücre: A ×66, B ×22 ekran hücreleri ve 1 ambiyans döngü dikişi = 89; kapsanan 123, uygulanamaz 22.

Üretici: `python -E araclar/durum_matrisi.py --yaz` (deterministik). Ölçüm kanıtı: `araclar/matris_olc.py` -> `matris_olc.json`. Tavan: `araclar/matris_mandal.json` (boş hücre sayısı artamaz; gerileme `matris_bos_hucre_tavani`).

Kural: hücre ancak GEÇERLİ bir kontrole bağlıysa kapsanır; kontrol adı yoksa/dosya yoksa/ölçüm kaydı yoksa hücre BOŞ. `k:` kaynak imzası (kod duruyor mu), `k:t_` tarayıcı ölçümü, `g:` kalite geçidi, `a:` elle koşulan araç (geçide bağlı değil), `m:` matris_olc kanıtı, `z:` göz sorusu, `c:` cihaz.

## Eksenler (ANAYASA'dan okundu)
- hâl: bos, dolu, kisa_tr, uzun_tr, kisa_en, uzun_en, kucuk_sayi, buyuk_sayi, kilitli, acik, anim_orta
- eylem: dokunma, surukleme, pinch_yakin_uc, pinch_uzak_uc, kaydirma_siniri, cift_dokunma, uzun_basma, geri_tusu, arka_plan, on_plan, bildirim, ekran_cevirme
- cihaz: centik_sol, centik_sag, hz30, hz60, hz120, dusuk_bellek, cevrimdisi
- ekran oranı (§2): 932x430, 844x390, 667x375, 1024x768

## Koddan çıkarılanlar
- sahneler (7): Arka, Battle, Boot, Hud, Intro, Map, Opening
- ekran/pencere satırı: 90 (geçitte 69, geçitte karşılığı olmayan kod ekranı 21); düğme çağrısı sayılan satır: 56, toplam düğme çağrısı 223
- girdi işleyicileri (sahne: sayı): drag={'Map': 26, 'Battle': 25, '(sahne dışı)': 1}; geri_tusu={'Boot': 1}; gorunurluk={'Hud': 2, '(sahne dışı)': 5}; pinch={'Battle': 7}; pointerdown={'Opening': 2, 'Boot': 2, 'Map': 7, 'Battle': 1, 'Hud': 3, '(sahne dışı)': 2}; pointermove={'Map': 3, 'Battle': 1, 'Hud': 2}; pointerup={'Opening': 7, 'Boot': 5, 'Intro': 2, 'Map': 30, 'Battle': 2, 'Hud': 11}; wheel={'Map': 1, 'Battle': 1}; yeniden_boyut={'Intro': 2, '(sahne dışı)': 1}; zoom={'Map': 2, 'Battle': 21, '(sahne dışı)': 2}
- haritalar: bölüm 34 (+Kızıl Ay: True), tablo görseli 34 (harita_kizilay_tam, 10_donus, 10_tam, 11_donus, 11_tam, 12_donus…), kale hava görünümü ['kale_buyuk_firtina', 'kale_buyuk_gece', 'kale_buyuk_kis']
- varlık: kule 10, düşman 25, kahraman 4, ganimet görseli 121, ambiyans 5, video 39, ses 226, animasyon sayfası 27
- geçit: diller ['tr', 'en'], boylar ['932x430', '844x390'] (ANAYASA §2 dört oran ister: ['932x430', '844x390', '667x375', '1024x768'])

## Aile özeti
| aile | toplam | kapsanan | boş | uygulanamaz | zayıf (yalnız göz/cihaz) | ölç/imza/araç |
|---|---|---|---|---|---|---|
| E kamera ucu | 272 | 272 | 0 | 0 | 0 | 272/0/0 |
| F harita | 140 | 68 | 72 | 0 | 0 | 68/0/0 |
| D bağlam×eylem | 72 | 51 | 21 | 24 | 0 | 4/38/9 |
| I yaşam döngüsü | 18 | 16 | 2 | 0 | 1 | 0/12/3 |
| B ekran×oran | 540 | 326 | 214 | 0 | 0 | 146/180/0 |
| A ekran×hâl | 788 | 357 | 431 | 202 | 0 | 307/7/43 |
| C sahne×cihaz | 30 | 27 | 3 | 0 | 12 | 0/2/13 |
| H düğme | 316 | 286 | 30 | 0 | 0 | 69/69/148 |
| G varlık | 1137 | 906 | 231 | 0 | 0 | 268/539/99 |

## Öncelik 0: oyuncunun İLK 10 DAKİKADA gördüğü hücreler (`notlar/tasarim/ilk10dk.md` + `acilisHedef()` akışından: acilis_ana, acilis_bilgi, acilis_video, brifing_1, harita, harita_rehber, intro_ad, intro_kahraman, intro_kimlik, konusma, kule_menu, kur_menu, perde_karti, savas, savas_boru, savas_dalga_dugmesi, savas_dalga_uyarisi, savas_kahraman_paneli, savas_kule_karti, savas_ogretici, savas_toast, savas_ust_cubuk, yeni_dusman, zafer; kamera/harita: bölüm 1-2; varlık: ilk kule/düşman)

Öncelik-0 toplam 616, kapsanan 378, **boş 238**.

### Öncelik-0 boş hücreler (satır başına eksik eksen değerleri)
- [F harita] harita_stage1_donus: kapi_yol, iki_kale_gorunumu
- [F harita] harita_stage1_tam: kapi_yol, iki_kale_gorunumu
- [F harita] harita_stage2_donus: kapi_yol, iki_kale_gorunumu
- [F harita] harita_stage2_tam: kapi_yol, iki_kale_gorunumu
- [D bağlam×eylem] harita_dunya: kaydirma_siniri, cift_dokunma, uzun_basma
- [D bağlam×eylem] harita_pencere: surukleme, kaydirma_siniri, cift_dokunma, uzun_basma
- [D bağlam×eylem] hud_pencere: cift_dokunma, uzun_basma
- [D bağlam×eylem] hud_serit: cift_dokunma, uzun_basma
- [D bağlam×eylem] intro: cift_dokunma, uzun_basma, geri_tusu
- [D bağlam×eylem] opening: cift_dokunma, uzun_basma, geri_tusu
- [D bağlam×eylem] savas_menu: cift_dokunma, uzun_basma
- [D bağlam×eylem] savas_saha: cift_dokunma, uzun_basma
- [I yaşam döngüsü] video_ve_ambiyans: arka_plan
- [B ekran×oran] acilis_ana: 932x430, 844x390, 667x375, 1024x768
- [B ekran×oran] acilis_bilgi: 932x430, 844x390, 667x375, 1024x768
- [B ekran×oran] acilis_video: 932x430, 844x390, 667x375, 1024x768
- [B ekran×oran] brifing_1: 667x375, 1024x768
- [B ekran×oran] harita_rehber: 932x430, 844x390, 667x375, 1024x768
- [B ekran×oran] intro_ad: 932x430, 844x390, 667x375, 1024x768
- [B ekran×oran] intro_kahraman: 932x430, 844x390, 667x375, 1024x768
- [B ekran×oran] intro_kimlik: 932x430, 844x390, 667x375, 1024x768
- [B ekran×oran] konusma: 667x375, 1024x768
- [B ekran×oran] kule_menu: 667x375, 1024x768
- [B ekran×oran] kur_menu: 667x375, 1024x768
- [B ekran×oran] perde_karti: 667x375, 1024x768
- [B ekran×oran] savas_boru: 667x375, 1024x768
- [B ekran×oran] savas_dalga_dugmesi: 667x375, 1024x768
- [B ekran×oran] savas_dalga_uyarisi: 932x430, 844x390, 667x375, 1024x768
- [B ekran×oran] savas_kahraman_paneli: 667x375, 1024x768
- [B ekran×oran] savas_kule_karti: 932x430, 844x390, 667x375, 1024x768
- [B ekran×oran] savas_ogretici: 932x430, 844x390, 667x375, 1024x768
- [B ekran×oran] savas_toast: 932x430, 844x390, 667x375, 1024x768
- [B ekran×oran] savas_ust_cubuk: 667x375, 1024x768
- [B ekran×oran] yeni_dusman: 667x375, 1024x768
- [B ekran×oran] zafer: 667x375, 1024x768
- [A ekran×hâl] acilis_ana: dolu, uzun_tr, kisa_en, uzun_en
- [A ekran×hâl] acilis_bilgi: dolu, uzun_tr, kisa_en, uzun_en
- [A ekran×hâl] acilis_video: dolu, uzun_tr, kisa_en, uzun_en
- [A ekran×hâl] brifing_1: uzun_tr, uzun_en, kucuk_sayi, buyuk_sayi
- [A ekran×hâl] harita: uzun_tr, uzun_en
- [A ekran×hâl] harita_rehber: dolu, kisa_tr, uzun_tr, kisa_en, uzun_en, anim_orta
- [A ekran×hâl] intro_ad: dolu, uzun_tr, kisa_en, uzun_en
- [A ekran×hâl] intro_kahraman: dolu, uzun_tr, kisa_en, uzun_en, kilitli, acik
- [A ekran×hâl] intro_kimlik: dolu, uzun_tr, kisa_en, uzun_en
- [A ekran×hâl] konusma: uzun_tr, uzun_en
- [A ekran×hâl] kule_menu: uzun_tr, uzun_en, kucuk_sayi, buyuk_sayi, kilitli
- [A ekran×hâl] kur_menu: uzun_tr, uzun_en, kucuk_sayi, buyuk_sayi, kilitli
- [A ekran×hâl] perde_karti: uzun_tr, uzun_en
- [A ekran×hâl] savas: uzun_tr, uzun_en
- [A ekran×hâl] savas_boru: bos, uzun_tr, uzun_en, kucuk_sayi, buyuk_sayi
- [A ekran×hâl] savas_dalga_dugmesi: bos, uzun_tr, uzun_en, buyuk_sayi
- [A ekran×hâl] savas_dalga_uyarisi: dolu, kisa_tr, uzun_tr, kisa_en, uzun_en, kucuk_sayi, buyuk_sayi, anim_orta
- [A ekran×hâl] savas_kahraman_paneli: bos, uzun_tr, uzun_en, kucuk_sayi, buyuk_sayi
- [A ekran×hâl] savas_kule_karti: dolu, kisa_tr, uzun_tr, kisa_en, uzun_en, buyuk_sayi, kilitli, acik, anim_orta
- [A ekran×hâl] savas_ogretici: dolu, kisa_tr, uzun_tr, kisa_en, uzun_en, kucuk_sayi, buyuk_sayi, anim_orta
- [A ekran×hâl] savas_toast: dolu, kisa_tr, uzun_tr, kisa_en, uzun_en, anim_orta
- [A ekran×hâl] savas_ust_cubuk: uzun_tr, uzun_en, buyuk_sayi
- [A ekran×hâl] yeni_dusman: uzun_tr, uzun_en
- [A ekran×hâl] zafer: uzun_tr, uzun_en, kucuk_sayi
- [C sahne×cihaz] Boot: dusuk_bellek
- [C sahne×cihaz] Intro: dusuk_bellek, cevrimdisi
- [H düğme] acilis_bilgi: basis_ses_geri_bildirim, cift_tetik_ve_basili_takilma, plaka_yazi_oturma
- [H düğme] acilis_video: basis_ses_geri_bildirim, cift_tetik_ve_basili_takilma, plaka_yazi_oturma
- [H düğme] intro_kahraman: basis_ses_geri_bildirim, cift_tetik_ve_basili_takilma, plaka_yazi_oturma
- [H düğme] intro_kimlik: basis_ses_geri_bildirim, cift_tetik_ve_basili_takilma, plaka_yazi_oturma
- [H düğme] savas_kule_karti: basis_ses_geri_bildirim, cift_tetik_ve_basili_takilma, plaka_yazi_oturma
- [G varlık] dusman_goblin: siluet, kapi_noktasi, vurus_ses_uyumu
- [G varlık] dusman_wolf: siluet, kapi_noktasi, vurus_ses_uyumu
- [G varlık] kahraman_aldric: siluet
- [G varlık] kahraman_sarya: siluet
- [G varlık] kule_archer: ayak_noktasi, kenar_dolgusu, dongu_dikisi
- [G varlık] kule_barracks: ayak_noktasi, kenar_dolgusu, dongu_dikisi
- [G varlık] kule_fire: ayak_noktasi, kenar_dolgusu, dongu_dikisi

## Öncelik 1: diğer boş hücreler (aile × satır, değer sayısı; tam liste JSON'da)
- F harita: 64 boş hücre, 31 satır
- I yaşam döngüsü: 1 boş hücre, 1 satır
- B ekran×oran: 148 boş hücre, 64 satır
- A ekran×hâl: 324 boş hücre, 66 satır
- H düğme: 15 boş hücre, 5 satır
- G varlık: 214 boş hücre, 154 satır

### En çok boş hücresi olan satırlar (öncelik 1; ilk 25)
- [A ekran×hâl] savas_mabet_secimi: 10
- [A ekran×hâl] harita_faz2_penceresi: 9
- [A ekran×hâl] map_katilimKontrol_yeni: 9
- [A ekran×hâl] map_miniBitir_yeni: 9
- [A ekran×hâl] savas_bomba_dugmesi: 8
- [A ekran×hâl] savas_boss_seridi: 8
- [A ekran×hâl] savas_dal_seridi: 8
- [A ekran×hâl] harita_bas: 6
- [A ekran×hâl] harita_dar: 6
- [A ekran×hâl] harita_devam: 6
- [A ekran×hâl] harita_ilk: 6
- [A ekran×hâl] harita_ilk2: 6
- [A ekran×hâl] harita_toast: 6
- [A ekran×hâl] harita_vaka_tomari: 6
- [A ekran×hâl] ogretici_1: 6
- [A ekran×hâl] ogretici_2: 6
- [A ekran×hâl] ogretici_3: 6
- [A ekran×hâl] ogretici_4: 6
- [A ekran×hâl] ogretici_5: 6
- [A ekran×hâl] ogretici_6: 6
- [A ekran×hâl] savas_duyuru: 6
- [A ekran×hâl] secim: 6
- [A ekran×hâl] vakayiname: 6
- [A ekran×hâl] basarim: 5
- [A ekran×hâl] brifing_16: 5

## Zayıf kapsam (yalnız göz/cihaz etiketi; otomatik ölçüm yok)
C sahne×cihaz: 12, I yaşam döngüsü: 1

## Uygulanamaz hücrelerin nedenleri (denetlenebilir; yeni neden = elle gözden geçir)
- 114× kilit kavramı yok
- 40× ekranda sayı yok
- 39× tek durumlu (boş durum yok)
- 9× tek durumlu (liste/boş durum yok)
- 6× menü/şerit üstünde sahne hareketi yok (dokunma arkadaki sahneye geçmemeli: dokunma hücresinde)
- 4× Hud sahnesinde iki parmak işleyicisi yok
- 4× Map sahnesinde iki parmak işleyicisi yok
- 2× Hud sahnesinde kaydırma yok
- 2× Intro sahnesinde iki parmak işleyicisi yok
- 2× Opening sahnesinde iki parmak işleyicisi yok
- 1× Intro sahnesinde kaydırma yok
- 1× Intro sahnesinde sürükleme işleyicisi yok
- 1× Opening sahnesinde kaydırma yok
- 1× Opening sahnesinde sürükleme işleyicisi yok

## Geçersiz kontrol bağlantıları (adı/dosyası yok; hücre BOŞ sayıldı)
yok
