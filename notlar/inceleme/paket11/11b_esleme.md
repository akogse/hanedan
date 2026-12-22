# Paket 11b eşleme (N182) — dosya → oyun kaynağı → bağlama durumu
Ham: origin/paket11b-gelen `paket11b_gelen/` (saydam png). Üretim: `araclar/paket11b_isle.py` (assets/ui/*.webp), Kızıl Ay: `araclar/kizilay/hizala.py`. Göz testi: `araclar/p11b_goruntu.py`, `notlar/inceleme/kullanici_gorsel/p11b_*.jpg`.

| dosya | yuva / kullanım | durum |
|---|---|---|
| dugum_sancak / _kilitli / _boss | harita düğümü (stageNode, madalyon yerine; yuva çapı SANCAK_YUVA=46) | BAĞLI, gözle onaylı (kilitli/boss/sıradaki/tamam) |
| giris_sancagi | savaş, her yol girişi (yol başından 150 ileri, kenarda) | BAĞLI (savaş ekranı çekimi 18:00 sonrası) |
| z_zafer_sancagi, z_yenilgi_sancagi | zafer/yenilgi yan sancak (630x840, aynı ad) | BAĞLI (ölçek yükseklikten); eski ktx2 silindi, yenisi Actions |
| karsi_saldiri_karti | secimPanel kartı (864x1152; pencere x .120-.879, y .199-.758) | BAĞLI, göz onaylı |
| ikon_kapat_x | ds()/yd() kapat düğmesi | BAĞLI; halka tonu rozet ailesine eşlendi |
| anahtar_dolgu_acik/kapali | sesAnahtari | BAĞLI, göz onaylı |
| menzil_halkasi | showRange, fuzyonIsaret (ton 40 altın) | BAĞLI, göz onaylı |
| kule_{kisla,firtina_2-3,ayaz}_kizilay | assets/kozmetik (eskilerin yerine) | BAĞLI (ACIK=false) |
| amb_kul, amb_toz, amb_koyu_toz_kul | canli/*.mp4 (H.264 High, 1280x720) | BAĞLI; koyu = MULTIPLY, vakayiname |
| plaka_kaynak_buyuk | HUD: harita üst çubuğu (kahraman/kaynak plakaları), savaş üst çubuğu, boss çubuğu (KPL(): oran 400/1200, rakam yuvası x .362-.835 y .355-.70, ikon yuvası x .233; ofsetler eskiyle aynı) | BAĞLI, 1:1 göz onaylı (p11b_harita_plaka, p11b_menzil_plaka); yuvalar.json yazıldı |
| plaka_fiyat_uzun, plaka_hap | z_fiyat_plakasi (10+ nineslice yeri) ve hap (dalga/zorluk/hız) | KAYITLI + yuvalar.json yuvaları; BAĞLANMADI: 4:1 süslü uçlar nineslice(40,40,28,28) ile bozulur; üç parçalı (sol uç/orta/sağ uç, ölçek = yükseklik/200) yardımcı ve her yerin ölçüsü ayrı iş |
| cerceve9_ahsap_pirinc | brifing harita önizleme çerçevesi (Cerceve9, k 0,5, köşe 96) | BAĞLI, göz onaylı |
| cerceve9_kadife_altin | mağaza başlangıç paketi afişi (k 0,32) | BAĞLI (kod yolu; 1:1 çekim yok) |
| cerceve9_altin_demir, cerceve9_tas_altin | genel/HUD, kahraman galerisi/kule kartı | KAYITLI, bağlanmadı (yuvalar ayrı ekran işi) |
| rodaj_dikdortgen | brifing harita resmi üstü MUL | BAĞLI, göz onaylı |
| rodaj_daire | üst çubuk kahraman portresi MUL | BAĞLI |
| rodaj_kemer | kahraman kart figürü | KAYITLI, bağlanmadı |
| vinyet_perde | Tt() pencere perdesi (düz karartma %70'e düştü + vinyet) | BAĞLI |
| vinyet_panel_ic | us() panel iç MUL | BAĞLI |
| golge_elips | kilitli düğüm kazık dibi, haritadaki kahraman ayağı | BAĞLI (iki yer); kule/figür ayak gölgeleri kalan |
| rozet_etiket_kizil | mağaza +% etiketi, sonsuz sonuç etiketi (2:1) | BAĞLI (kod yolu, 1:1 çekim yok) |
| rozet_daire_buyuk | sayı rozeti | KAYITLI, bağlanmadı (yer yok: brf_seviye_rozeti kalkan biçimli) |
| geri_sayim_halkasi | geri sayım | BAĞLANMADI: yatak/dolgu ayrı yeniden istek metni 11c_goz_bulgulari.md'de |

# KALAN (18:00 sonrası)
KTX2 üretimi (z_*, yeni ui dosyaları) Actions; amb_uret.yml eşdeğer doğrulama; GPU/perf ve 4 ekranlı geçit; savaş ekranında giriş sancağı çekimi; plaka/çerçeve/rödaj bağlama.

# N182 kalan (kol-baglama)
- plaka_hap: BAGLI (z3Dilim/Plaka3, kaynak/arayuz.js): brifing "N DALGA" ve zorluk adi hapi, savasta hiz "1x" rozeti. plaka_fiyat_uzun: BAGLI brifing hazine/elmas plakalari (simge sol yuvarlak yuvada). z_fiyat_plakasi kullanimlarina dokunulmadi. Kareler: p11b_brifing_bg2(.jpg, _844.jpg), p11b_menzil_bg2_kirpik2 (1x).
- rodaj_kemer: BAGLI, MULTIPLY yerine siyah-alfa NORMAL bindirme (RodajNormal, canvas'ta bir kez); kare p11b_kahraman_kem.jpg, siyah dikdortgen yok. KTX2'ye cevrilirse kaynak cizilemez -> rodajsiz devam (null).
- cerceve9_altin_demir, cerceve9_tas_altin, rozet_daire_buyuk: yer yok / ekran isi (kule karti ve kahraman galerisi kh_kart kullaniyor, rozet icin kalkan rozeti var): BAGLANMADI.
- Ambiyans (Chrome H.264 cozumu, 8 kare, 320x180): kul %1,53 (hedef 1,5-2), toz %0,60 (0,6-1), koyu toz-kul %1,30 (1-1,5): hedefte; savas karesinde ust uste gorunurluk olcusu YAPILMADI.
