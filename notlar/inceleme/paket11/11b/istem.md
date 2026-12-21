# PAKET 11b — ChatGPT istemleri (12 istek: önce A, B, C, sonra 1-9; 43 hücre/parça)

Kapsam: A1 tablolarına bağlı olanlar (büyük plakalar, malzemeye göre çerçeveler, rödaj maskeleri, harita düğüm sancakları) + 11a'da verilmeyen ve karar kesin olanlar (Kızıl Ay kışla/fırtına 2-3/ayaz yeniden üretimleri, menzil halkası, karşı saldırı kartı, rozet/ikon seti). 11a'da VERİLENLER (tekrar istenmez): kule_firtina_1_kizilay, amb_altin_huzme, amb_kul, amb_mum_isigi, amb_toz, panel_golge.
Referans kırpıkları: `ref/` (bu klasör). Her istekte hangi ref dosyalarının sohbete EKLENECEĞİ yazılı.

## ORTAK STİL NOTU (her isteğin başına yapıştır)
> Karanlık fantastik bir kule savunma oyunu için boyalı, gerçekçi (çizgi film DEĞİL) oyun varlığı. Işık sol üstten, sıcak; gölgeler sağ-altta. Altın kabartma + safir mavi + yalnız tehlike/geri alınamaz anlamında kızıl vurgu. YAZI, harf, rakam, logo YOK. Kenarlar net. Zemin: tek düz #FF00FF (macenta), zeminde gölge/degrade/doku YOK, nesnelerin içine ve kenarına macenta sızmasın, nesne rengi macenta/pembe içermesin. Her hücrede nesne hücrenin ortasında, hücre kenarlarından her yanda en az %8 boşluk. Hücreler arasında ince beyaz çizgi YOK, hücreler aynı boyda ve aynı kamera/ışıkla. Izgara sırası soldan sağa, yukarıdan aşağıya.

Gri maske/gölge istekleri (i3) için ortak not DEĞİŞİR: zemin saf beyaz #FFFFFF, maske/gölge siyah ve gri tonlu; renk yok (inceleyen siyah-beyazı saydamlığa çevirir).

## ÜRETİM BOYUTU NOTU
ChatGPT en çok 1536x1024 / 1024x1536 / 1024x1024 verir. Aşağıdaki "son ölçü" oyuna girecek boyuttur; ChatGPT çıktısı hücre başına 512 px civarıdır, inceleyen keser, ölçekler, renk eşler. Hücre tarifinde ölçü yazmak ChatGPT'ye gerekmez; oran yeter.

---
## SIRA: ÖNCE İSTEK A, B (N167-2: 11a ambiyanslarının yeniden üretimi) ve C (N169: açık zemin için koyu ambiyans), sonra 1-9

Dayanak: `../../p11a_yeniden.md` (ölçüm: `araclar/p11a_gorunurluk.py`, 932x430@3, ADD): kül kaplaması %0,46, toz %0,14; koyu zeminde nokta okunuyor ama telefonda kül 15-20, toz 5-8 nokta seçiliyor (seyrek). ADD'de alfa 1'in üstü yok, ölçek büyütmek parçacığı seyreltir: ÇARE yoğunluk ve çekirdek boyudur, ölçek değil.
Ortak kurallar (ikisi için): 1920x1080, SAF SİYAH zemin (ADD ile kullanılacak; zeminde vinyet/sis/degrade YOK), döngü: ilk ve son kare birbirinin aynısı (dikişsiz, fark 0), yazı yok, kamera sabit. KARAR (inceleyen N169): ChatGPT video üretiyor; A, B ve C ChatGPT'ye VİDEO olarak istenir (araç belirsizliği kalktı).

## İSTEK A — amb_kul (yenisi; yenilgi ekranı)
Ekle: 11a'da verilen şimdiki amb_kul (karşılaştırma için, "çok seyrek ve küçük").
Istem: "Siyah zeminde, kamera sabit, kusursuz döngülü (ilk kare = son kare) yükselen kül ve kor zerreleri animasyonu, 1920x1080. Önceki sürümden yaklaşık 4 KAT daha fazla parçacık; her parçacığın çekirdeği 4-6 piksel çapında YUMUŞAK parlak bir nokta (sert kenar yok, çekirdek tepe parlaklığı en az 200/255, çoğu 120 üstü), yavaş yükselen kor kırmızısı-turuncu ve gri-beyaz kül karışık, kimi büyük ve parlak, kimi küçük; hafif yana salınım, farklı hızlar. Ekranın %1,5-2'sini parçacıklar kaplasın (kalabalık değil, ama ekranın her yerinde birkaç düzine nokta görünsün). Zemin tamamen siyah kalsın, sis/duman/ışık huzmesi YOK."
Kabul (ölçüm): ADD kaplama %1,5-2 (hedef), tepe ≥200/255, ilk-son kare farkı 0; koyu zeminde (35) parçacık kontrastı ≥0,7; telefon kırpığında ≥50 nokta seçilir. Açık zemin notu: ADD açık zeminde fiziksel olarak görünmez (kontrast 0,14), bu yüzden çekirdekler olabildiğince parlak ve çok; parşömen ekranlarında ambiyans kapalı kalır, açık zeminde okunma için İSTEK C (koyu, normal karışım) ayrıca istenir.
| dosya | ölçü | karışım |
|---|---|---|
| `amb_kul.mp4` (+ 11a'daki adıyla aynı sprite/webp'e inceleyen çevirir) | 1920x1080, siyah zemin | ADD |

## İSTEK B — amb_toz (yenisi; mağaza, kahraman, vakayiname)
Ekle: 11a'da verilen şimdiki amb_toz.
Istem: "Siyah zeminde, kamera sabit, kusursuz döngülü (ilk kare = son kare) ışık huzmesinde süzülen toz zerreleri, 1920x1080. Önceki sürümden yaklaşık 4 KAT daha fazla parçacık; çekirdek 4-6 piksel yumuşak, sıcak altın-beyaz parlayan nokta (sert kenar yok, tepe parlaklık en az 200/255), çok yavaş ve düzensiz süzülme, farklı derinlikte (kimi büyük ve net, kimi küçük ve sönük). Ekranın %0,6-1'ini kaplasın. Zemin tamamen siyah, ışık huzmesinin kendisi ÇİZİLMEZ (yalnız zerreler)."
Kabul: ADD kaplama %0,6-1, tepe ≥200/255, ilk-son kare farkı 0; telefon kırpığında ≥25 nokta seçilir.
| dosya | ölçü | karışım |
|---|---|---|
| `amb_toz.mp4` | 1920x1080, siyah zemin | ADD |

Kesim sonrası: `python -E -P araclar/p11a_gorunurluk.py` yeniden çalışır; kaplama ve kontrast hedefin altındaysa yalnız o parça yeniden istenir.


## İSTEK C — amb_koyu_toz_kul (açık krem-parşömen zemin için; TEK video: koyu toz + koyu kül BİRLİKTE)
KARAR (inceleyen N169): ADD açık zeminde görünmediği için parşömen/açık zemin ekranlarında (brifing masa üstü, vakayiname, ayarlar vb.) NORMAL alfa karışımlı KOYU parçacıklı ambiyans kullanılır; A/B koyu ekranlarda kalır.
Ekle: ref/ref_ekran_brifing.jpg (parşömen zemin örneği), şimdiki amb_toz (hareket örneği).
Istem: "Saf BEYAZ zeminde, kamera sabit, kusursuz döngülü (ilk kare = son kare) 1920x1080 video: açık krem parşömen üzerinde süzülen KOYU zerreler. İki tür birlikte: (1) koyu kahve-siyah ince kül/is parçacıkları, hafif düşen ve yana savrulan; (2) sıcak koyu kahve-kehribar toz zerreleri, çok yavaş yükselen. Her parçacık 4-6 piksel yumuşak çekirdek, ortası koyu (parlaklık 60/255'in altı), kenarı yumuşak; farklı boy ve derinlik, yaklaşık A/B kadar sık. Ekranın %1-1,5'ini kaplasın. Zemin saf beyaz (#FFFFFF) kalsın, sis/degrade/gölge/desen YOK; parçacıklar dışında hiçbir şey çizilmesin."
Inceleyen dönüşümü: alfa = 1 − parlaklık (beyaz = saydam, koyu = opak), renk koyu kahveye sabitlenir, NORMAL alfa karışımıyla oynatılır.
Kabul (ölçüm, `araclar/p11a_gorunurluk.py` normal-karışım kipi ya da eşdeğer): krem-parşömen zemin (170-200 parlaklık) üstünde parçacık kontrastı ≥ 0,35 (koyu parçacık / zemin), kaplama %1-1,5, tepe alfa ≥ 0,8, ilk-son kare farkı 0; telefon kırpığında (932x430@3) ≥ 30 nokta seçilir; koyu zeminde (35) kullanılmaz (koyu ekranlar A/B).
| dosya | ölçü | karışım |
|---|---|---|
| `amb_koyu_toz_kul.mp4` (inceleyen alfa'lı webp'e çevirir) | 1920x1080, beyaz zemin → alfa | NORMAL (alfa) |

---
## İSTEK 1 — Plaka şeritleri (3 şerit, dikey 1024x1536; HEPSİ yatay 3 parçalı: sol uç süslü / orta düz tekrar edilebilir / sağ uç süslü)
Ekle: ref_hud_kaynak_plakasi.jpg, ref_fiyat_plakasi.jpg, ref_ekran_savas_hud.jpg, ref_ekran_brifing.jpg
Karar kesin: EVET — kural N151 (yazı rol boyunda kalır, plaka yazıya göre büyür; iç yuva yüksekliği plakanın ≥%50'si); yazı rolleri A1'de (yazi_rolleri.json).
Istem: [ORTAK NOTU yapıştır] "Üst üste 3 yatay şerit çiz, her biri 1024 px genişlikte, şeritler arasında yeterli macenta boşluk olsun. Üçü de eklediğim plakalarla AYNI süs dilinde (altın kabartma, safir, kanat/zambak uçlar). Ortası düz ve boş: yazı/rakam sonradan eklenecek.
 Hücre 1 (üst): KAYNAK PLAKASI — yüksekliği genişliğin yaklaşık 1/3'ü (oran 3:1). İçinde belirgin, geniş, koyu safir mavi iç yuva (yuva yüksekliği plakanın en az %55'i, yatayda plakanın %60'ı), sol uçta madeni sikke/elmas simgesi için boş bir yuvarlak yuva, dışta ince altın kabartma çerçeve ve kısa kanatlar.
 Hücre 2 (orta): FİYAT PLAKASI — oran 4:1, uzun; sol uçta küçük yuvarlak ikon yuvası, orta düz ve yazı için boş koyu iç yuva (yüksekliğin %65'i), sağ uç yalın. Süs HUD plakasından bir seviye sade (ince altın çerçeve, kanat yok).
 Hücre 3 (alt): HAP PLAKASI — oran 4:1, iki ucu yarım daire, ince altın kenar, içi koyu safir düz; en sade (köşe süsü yok)."
Hücre → dosya (ZIP'e koyulacak adlar):
| hücre | dosya | son ölçü (px) | karışım |
|---|---|---|---|
| 1 | `plaka_kaynak_buyuk.png` | 1200x400 | normal (şeffaf) |
| 2 | `plaka_fiyat_uzun.png` | 800x200 | normal |
| 3 | `plaka_hap.png` | 800x200 | normal |

## İSTEK 2 — Malzemeye göre resim çerçevesi (9 dilim; 2x2, 1024x1024)
Ekle: ref_cerceve_harita.jpg, ref_madalyon_cerceve.jpg, ref_derinlik_brifing_5__harita_onizleme.jpg, ref_derinlik_magaza__paket_resmi.jpg, ref_derinlik_kahraman__kart_figur.jpg
Karar kesin: EVET — malzeme tablosu A1'de (malzemeler.json: cadir_masasi, kadife_sandik, tas_galeri, tas_plaka_kart); çerçeve DIŞ kenarıdır, ortası dümdüz macenta olacak (resim sonradan konur).
Istem: [ORTAK NOTU yapıştır] "2x2 ızgara; her hücrede bir DİKDÖRTGEN RESİM ÇERÇEVESİ, ortası (çerçevenin %70'i) tamamen düz macenta (boş pencere), kenar genişliği hücrenin %12'si, köşeler süslü, kenar orta kısımları düz ve tekrar edilebilir (9 dilimli kesilecek), tam simetrik, kare görünüm.
 H1 (sol üst) ALTIN-DEMİR: koyu demir iç pah, dıştan ince altın kabartma, köşelerde küçük zambak (genel/HUD/mağaza afişi).
 H2 (sağ üst) AHŞAP-PİRİNÇ: eski ahşap çerçeve, köşelerde pirinç köşebent ve çivi (brifing çadır masası).
 H3 (sol alt) TAŞ-ALTIN: yontulmuş gri taş çerçeve, köşelerde altın tutturma (kahraman galerisi, kule kartı).
 H4 (sağ alt) KADİFE-ALTIN: koyu mavi kadife kenar, altın dikiş ve köşede altın püskül ucu (mağaza)."
| hücre | dosya | son ölçü | karışım |
|---|---|---|---|
| H1 | `cerceve9_altin_demir.png` | 192x192 (köşe 48) ya da 384x384 (köşe 96, tercih) | normal |
| H2 | `cerceve9_ahsap_pirinc.png` | aynı | normal |
| H3 | `cerceve9_tas_altin.png` | aynı | normal |
| H4 | `cerceve9_kadife_altin.png` | aynı | normal |

## İSTEK 3 — Rödaj maskeleri, zemin gölgesi, vinyetler (GRİ TON, beyaz zemin; 3x2, 1536x1024)
Ekle: ref_derinlik_brifing_5__harita_onizleme.jpg, ref_derinlik_zafer__rozet_portre.jpg, ref_derinlik_kahraman__kart_figur.jpg, ref_derinlik_kule_bilgi__panel_alt_kenar.jpg
Karar kesin: EVET (11a'da yalnız panel_golge verildi; bu maskeler resmin üstüne konur, MUL karışım).
Istem (ORTAK NOT YERİNE): "Beyaz zeminde 3x2 ızgara (3 sütun, 2 satır), hücreler 512x512. SADECE siyah ve gri tonlar, renk yok, yazı yok, doku/kâğıt dokusu yok; her şey yumuşak ve pürüzsüz degrade, bantlaşma (banding) olmasın, tam simetrik.
 H1: DİKDÖRTGEN RÖDAJ: hücrenin ortasında geniş saf BEYAZ dikdörtgen alan; kenarlara doğru (kenardan içeri %18'lik bantta) yumuşakça önce açık griye, sonra siyaha geçen vinyet; en dış kenar tam siyah.
 H2: DAİRE RÖDAJ: aynı fikir, merkez beyaz daire, dışa doğru yumuşak siyaha; hücre köşeleri siyah.
 H3: KEMERLİ RÖDAJ: sivri kemer (gotik) biçiminde beyaz merkez alan, kenarları yumuşak siyaha geçiş; üstü sivri, altı düz.
 H4: ZEMİN GÖLGESİ: beyaz zeminde ortada yatay ELİPS biçimli koyu yumuşak gölge (merkez koyu gri/siyah, kenarlara doğru tamamen beyaza erir), oran 4:1, elips hafifçe sağa kaymış.
 H5: PERDE VİNYETİ: ortası geniş beyaz oval, kenarlara doğru geniş (hücrenin %35'i) yumuşak geçişle siyaha; köşeler siyah.
 H6: PANEL İÇ VİNYETİ: hücre neredeyse tamamen beyaz; yalnız dört köşede ve kenarlarda (%12) hafif gri koyulaşma, sol üst köşe daha açık (ışık sol üstten)."
Inceleyen dönüşümü: H1-H3 parlaklık → "beyaz = resim görünür, siyah = kenar gömülü" (MUL maskesi), H4 → siyah alfa (parlaklık tersi).
| hücre | dosya | son ölçü | karışım |
|---|---|---|---|
| H1 | `rodaj_dikdortgen.png` | 384x384 (9 dilim, kenar 96) | MUL |
| H2 | `rodaj_daire.png` | 256x256 | MUL |
| H3 | `rodaj_kemer.png` | 256x384 | MUL |
| H4 | `golge_elips.png` | 512x128 | normal (siyah alfa) |
| H5 | `vinyet_perde.png` | 1024x512 (ekrana gerilir) | normal (siyah alfa) |
| H6 | `vinyet_panel_ic.png` | 512x256 (gerilir) | MUL |

## İSTEK 4 — Harita düğüm sancakları (3x2, 1536x1024; kazık+sancak, toprağa saplı)
Ekle: ref_ekran_harita.jpg, ref_dugum_kilitli.jpg, ref_zafer_sancagi.jpg, ref_yenilgi_sancagi.jpg
Karar kesin: EVET — malzeme tablo_harita (A1): "toprak/tablo üstüne dikilmiş sancak ve kazıklar, gölgeli"; birincil/ikincil/süssüz seviyeleri susleme_seviyeleri.json (sıradaki bölüm = seviye 2, kilitli = 0). Gölge ayrı (i3 H4); düğümün "sıradaki" hali = açık sancak + kod parıltısı (dugum_simdiki_isik, mevcut).
Istem: [ORTAK NOTU yapıştır] "3x2 ızgara, her hücre dikey (portre) bir harita düğümü: toprağa saplı tahta kazık, üstünde küçük kumaş sancak, sancağın ortasında madalyon yuvası (yuvarlak altın kabartma yuva, İÇİ DÜZ BOŞ — sonradan bölüm numarası konacak). Zeminde gölge YOK (ayrı yapılacak), toprak yalnız kazığın dibinde küçük yığın. Aynı kazık/boy/kamera, yalnız malzeme ve renk değişir.
 H1: AÇIK bölüm: safir mavi sancak, altın kenar, parlak.
 H2: KİLİTLİ bölüm: sönük gri-kahve, bağlı zincir/kilit izi, sancak solgun ve sarkık.
 H3: BOSS (tehlike) bölüm: kızıl sancak, siyah demir kazık, tepesinde küçük kemik/boynuz, altın kenar.
 H4: DÜŞMAN GİRİŞ SANCAĞI: yolun girişine dikilen yıpranmış kara-kızıl düşman sancağı, daha uzun kazık, madalyon yuvası YOK.
 H5: ZAFER SANCAĞI (büyük, panel tepesi): safir-altın, dalgalanmış ipek, iki yana açılan; kenar mor/pembe hale YOK, temiz kesim.
 H6: YENİLGİ SANCAĞI: aynı biçim, yırtık, sönük kül grisi-kızıl, hafif yanık kenar; kenar mor/pembe hale YOK."
| hücre | dosya | son ölçü | karışım |
|---|---|---|---|
| H1 | `dugum_sancak.png` | 160x220 (2x: 320x440) | normal |
| H2 | `dugum_sancak_kilitli.png` | 160x220 | normal |
| H3 | `dugum_sancak_boss.png` | 160x220 | normal |
| H4 | `giris_sancagi.png` | 256x384 | normal |
| H5 | `z_zafer_sancagi.png` (yenisi) | 630x840 | normal |
| H6 | `z_yenilgi_sancagi.png` (yenisi) | 630x840 | normal |

## İSTEK 5 — Karşı saldırı kartı (tek görsel, dikey 1024x1536)
Ekle: ref_karsi_saldiri_karti.jpg (pembe = şimdiki saydam pencere), ref_derinlik_brifing_5__harita_onizleme.jpg
Karar kesin: EVET — N151 buyuk_plaka_istegi #2 (pencere süssüz iç alanı açar; kılıçlar ve yan safirler çerçevenin parçası).
Istem: [ORTAK NOTU yapıştır] "Dikey (3:4) bir kart çerçevesi çiz, ekli karşı saldırı kartıyla AYNI süs dilinde (çapraz kılıçlar üstte, yanlarda safirler, altın kabartma). Fark: ortada tam düz macenta DİKDÖRTGEN bir pencere olsun (kartın genişliğinin %76'sı, yüksekliğinin %56'sı, kemerli üst kenar serbest), çapraz kılıçlar ve yan safirler pencerenin DIŞINDA, çerçeveye ait kalsın ve pencereyi kesmesin. Pencere altında ve üstünde yazı için boş koyu levha alanı bırak."
| dosya | son ölçü | karışım |
|---|---|---|
| `karsi_saldiri_karti.png` (yenisi) | 576x768 (tercih 1152x1536) | normal |
Pencere ölçüsü gelince inceleyen yuvalar.json'a yeni pencere dikdörtgenini yazar.

## İSTEK 6 — Rozet / ikon seti (3x2, 1536x1024)
Ekle: ref_rozet_kirmizi.jpg, ref_rozet_brf_seviye.jpg, ref_bildirim_muhru.jpg, ref_dugme_kapat.jpg, ref_z_insa_halkasi.jpg
Karar kesin: EVET — S1 tek simge dili, S5 renk anlamı (kızıl = tehlike/geri alınamaz), plaka türleri yazi_rolleri.json plaka_turleri (rozet daire büyük görsel ister).
Istem: [ORTAK NOTU yapıştır] "3x2 ızgara; hepsi aynı çizim ailesi, aynı kontur ve ışık:
 H1: DAİRE SAYI ROZETİ: altın kenarlı koyu safir dolu daire, ortası düz boş (sayı sonradan), daire çapının %70'i iç yuva.
 H2: KIZIL KÖŞE ETİKETİ: kumaş/mühür dokulu kızıl, yatay (2:1) kurdele-etiket, uçları kesik, ortası düz boş (indirim yazısı sonradan).
 H3: KAPAT (X) DÜĞMESİ: yuvarlak altın-demir düğme, ortasında süslü X (kılıç DEĞİL, çapraz kılıç gibi okunmasın), yalın.
 H4: SES ANAHTARI AÇIK DOLGUSU: yuvarlatılmış yatay (2:1) yuva içi dolgu, cam/mine dokulu yeşil-turkuaz, içi parlak.
 H5: SES ANAHTARI KAPALI DOLGUSU: aynı biçim, sönük kömür-gri cam/mine.
 H6: GERİ SAYIM HALKASI: süslü altın halka, boş yatak ve dolgulu ark, ortası düz boş (sayı sonradan), yuvarlak."
| hücre | dosya | son ölçü | karışım |
|---|---|---|---|
| H1 | `rozet_daire_buyuk.png` | 256x256 | normal |
| H2 | `rozet_etiket_kizil.png` | 320x160 | normal |
| H3 | `ikon_kapat_x.png` | 256x256 | normal |
| H4 | `anahtar_dolgu_acik.png` | 256x128 | normal |
| H5 | `anahtar_dolgu_kapali.png` | 256x128 | normal |
| H6 | `geri_sayim_halkasi.png` | 512x512 | normal |

## İSTEK 7 — Kızıl Ay KIŞLA seviye 1-2-3 (3 hücre yan yana, 1536x1024; hücre 512x1024 dikey)
Ekle (ZORUNLU, bu sırayla): ref_kule_kisla_oyun_1-2-3.jpg (SİLÜET REFERANSI), ref_kule_kisla_kizilay_mevcut_1-2-3.jpg (şimdiki, bozuk)
Karar kesin: EVET — kizilay_yeniden.md (k156): siluet örtüşmesi %73/%70/%74; istenen: yükseklik ≤ referans x1,1, taşma yok.
Istem: [ORTAK NOTU yapıştır] "Ekli ilk görsel oyundaki KIŞLA kulesinin 3 seviyesi. Aynı üç kuleyi KIZIL AY temasıyla yeniden çiz: AYNI siluet, AYNI yükseklik ve genişlik, AYNI taban dairesi ve kapı konumu, AYNI kamera açısı (üç-çeyrek, yukarıdan hafif). Değişen yalnız giydirme: kızıl sancak ve bayraklar kule gövdesine yapışık küçük, bordo ve koyu kızıl taş, altın hilal (ay) motifi, kızıl-altın şeritler. Çatının üstüne heykel asker, bayrak direği, yükselen eklenti KOYMA; hiçbir parça ilk görseldeki kulenin üst çizgisini aşmasın. İkinci görsel şimdiki (HATALI: çok uzun) sürüm; onun gibi uzun OLMASIN, yalnız renk/hilal dilini al. Üç hücre soldan sağa seviye 1, 2, 3; seviye arttıkça ilk görseldeki kadar daha süslü."
| hücre | dosya | son ölçü | karışım |
|---|---|---|---|
| 1 | `kule_kisla_1_kizilay.png` | 548x548 (kare tuval, ayak noktası referansla aynı) | normal |
| 2 | `kule_kisla_2_kizilay.png` | aynı | normal |
| 3 | `kule_kisla_3_kizilay.png` | aynı | normal |

## İSTEK 8 — Kızıl Ay FIRTINA seviye 2-3 + MENZİL HALKASI (3 hücre, 1536x1024; H1-H2 dikey 512x1024, H3 kare)
Ekle: ref_kule_firtina_oyun_1-2-3.jpg (SİLÜET), ref_kule_firtina_kizilay_mevcut_1-2-3.jpg, ref_menzil_sv_menzil.jpg, ref_menzil_kule_halka.jpg, ref_ekran_savas_hud.jpg
Karar kesin: EVET — fırtına_2/3 siluet %78/%75 (yan sancaklar gövdeyi genişletiyor, tepe küresi taşıyor); fırtına_1 11a'da VERİLDİ (yeniden istenmez, ama tutarlılık için ref_kule_firtina_kizilay_mevcut'taki 1. kule kalır). Menzil halkası: N148-5, kod yassıltır (1,15), şimdiki `sv_menzil` turuncu + kodla soluk elips dolgu.
Istem: [ORTAK NOTU yapıştır] "Hücre 1-2: ilk ekli görsel oyundaki FIRTINA kulesi (seviye 1-2-3); SEVİYE 2 ve 3'ü KIZIL AY temasıyla yeniden çiz: aynı siluet, yükseklik, genişlik, taban, kamera. Yan sancaklar kulenin gövde genişliğini AŞMASIN (kısa, gövdeye yapışık), tepe küresi ve yıldırımlar ilk görseldeki gibi aynı yükseklikte kalsın; küre çevresinde 3-4 kalın beyaz-mavi yıldırım ve beyaz halo (referanstaki kalınlık). Bordo/kızıl taş, altın hilal. Hücre 3 (kare): MENZİL HALKASI — yukarıdan bakılmış TAM DAİRE, ince ama net altın çizgi halka (çizgi kalınlığı çapın %1,5'i; elips olarak yassıltılınca da kaybolmayacak kadar kalın değil, belirgin), iç kenarda hafif altın parıltı, 12 yerde küçük çentik/rün işareti; iç kısım TAMAMEN macenta boş (dolgu yok), dış kenar yumuşak."
| hücre | dosya | son ölçü | karışım |
|---|---|---|---|
| 1 | `kule_firtina_2_kizilay.png` | 548x548 | normal |
| 2 | `kule_firtina_3_kizilay.png` | 548x548 | normal |
| 3 | `menzil_halkasi.png` | 1024x1024 (kod yassıltır) | normal (halka) |

## İSTEK 9 — Kızıl Ay AYAZ seviye 1-2-3 (3 hücre, 1536x1024; hücre 512x1024)
Ekle: ref_kule_ayaz_oyun_1-2-3.jpg (SİLÜET + BUZ DİLİ REFERANSI), ref_kule_ayaz_kizilay_mevcut_1-2-3.jpg
Karar kesin: EVET — kizilay_yeniden.md sanat notu: kızıl giydirme buz hissini azaltıyor.
Istem: [ORTAK NOTU yapıştır] "İlk ekli görsel oyundaki AYAZ kulesi (3 seviye): kristal buz parlaklığı, sarkıtlar, kırağı, mavi iç ışık. Aynı üç kuleyi KIZIL AY temasıyla yeniden çiz: AYNI siluet/yükseklik/taban/kamera; kızıl sancaklar ve altın şerit kalsın AMA taş yüzeyde kırağı, buz sarkıtları ve kristallerin mavi iç ışığı ilk görseldeki kadar (ya da daha) belirgin olsun; buz mavi-beyaz, hilal altın; kızıl yalnız kumaşta. İkinci görsel şimdiki sürüm: buz fazla az."
| hücre | dosya | son ölçü | karışım |
|---|---|---|---|
| 1 | `kule_ayaz_1_kizilay.png` | 548x548 | normal |
| 2 | `kule_ayaz_2_kizilay.png` | 548x548 | normal |
| 3 | `kule_ayaz_3_kizilay.png` | 548x548 | normal |

---
## KESİMDEN SONRA: REFERANSLA RENK/ÖLÇEK EŞLEME (ızgara stil tutarsızlığı karşı ölçüsü — ANAYASA 14b)
1. Macenta anahtarla (despill dahil: kenar piksellerde R-B farkı bastır) şeffaflaştır; gri maskeler parlaklıktan alfa/MUL olur.
2. Renk eşleme: her hücre, KENDİ AİLESİNDEKİ mevcut oyun varlığıyla (plaka: hud_kaynak_plakasi; çerçeve: brf_brifing_harita_cercevesi; sancak: z_zafer_sancagi; kule: oyundaki kule_*_N) Lab uzayında ortalama+std eşlenir (yalnız opak piksellerde); sapma ΔE ortalama ≤ 6 olana dek.
3. Ölçek: kule = taban dairesi genişliği ve ayak noktası referansla eşit (±0,5 birim), `python -E -P araclar/kule_siluet.py` tam siluet örtüşmesi ≥ %92; plaka/çerçeve = iç yuva oranı (≥%50) ölçülür.
4. EŞLEME TESTİ (karşı ölçü): aynı ızgaranın hücreleri birbirine göre — ortalama parlaklık farkı ≤ %8, doygunluk farkı ≤ %12, kontur kalınlığı farkı ≤ %15; aşılırsa o hücre yeniden istenir (ızgaranın hepsi değil).
5. Bağımsız göz: oyun içinde yan yana 1:1 kırpık (yeni + mevcut aynı ekranda); "yapıştırma/farklı el" izlenimi varsa hücre geri döner.
