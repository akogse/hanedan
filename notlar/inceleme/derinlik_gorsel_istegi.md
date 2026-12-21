# Derinlik + sanat yönetimi: TEK görsel/animasyon/ses istek listesi (N154 + N155)

Hiçbir şey kodla çizilmeyecek; hepsi görsel olarak üretilir, inceleyen tek ZIP yapar. Karışım: N=normal alfa, ADD=ekleyici, MUL=çarpan (koyulaştıran), İÇ=yalnız maske olarak kullanılır. Kırpık adları `notlar/inceleme/derinlik/` altındadır. Işık: sol üst, sıcak; gölge sağ-alt.
Birim: piksel (3x ekran, tuval 932x430 birim) ve birim.

## A. Küçük tekrar kullanılır çekirdek set (önce bu 4 + 1; ≥35 ekranı kapsar)

| # | Dosya | Boyut | Yerleşim | Referans kırpık | Ekranlar | Karışım |
|---|---|---|---|---|---|---|
| F1 | `drn_cerceve_9dilim.png` | 192x192 px (köşe 48 px; dilim olarak gerilir; iç saydam) | resim yuvasının DIŞINA: dikdörtgen resimlerde 9-dilim çerçeve (ince altın+koyu iç pah, iç kenar yumuşak) | brifing_5__harita_onizleme, magaza__paket_resmi, magaza__hazinedar_portre | brifing, mağaza, etkinlik afişi, teklif | N |
| R1 | `drn_rodaj_maske.png` | 256x256 px, 9-dilim (kenar 64 px), ortası tam saydam, kenarlara doğru siyah→%0; ayrıca daire sürümü `drn_rodaj_daire.png` 256x256 | resmin ÜSTÜNE, çerçevenin içinde; kenar yumuşak geçiş (resim çerçeveye gömülür) | kahraman__kart_figur, brifing_5__kahraman_portre_sirasi, zafer__rozet_portre | tüm resim yuvaları (K3,K4) | MUL (siyah, alfa gradyanı) |
| G1 | `drn_panel_golge.png` | 256x256 px 9-dilim (kenar 96 px), yumuşak, sağ-alta kaymış (ofset ≈ 14 birim sağ, 20 birim alt), saydam kenar | pencere gövdesinin ALTINA | duraklat__panel_alt_kenar, kule_bilgi__panel_alt_kenar | tüm pencereler (`us()`) | N (siyah, alfa) |
| P1 | `drn_panel_ic_isik.png` | 512x256 px (gerilir), sol üstten sıcak ışık lekesi, köşeler koyu | `brf_zemin` üstüne, panel içi | duraklat, zafer, kule_bilgi | tüm paneller | ADD (düşük alfa) + köşe vinyeti MUL; iki ayrı katman gerekirse `drn_panel_ic_isik.png` ve `drn_panel_vinyet.png` |
| V1 | `drn_perde_vinyet.png` | 1024x512 px (ekrana gerilir), merkez saydam, kenarlar koyu | pencere arkası perde, `Tt()` yanına | duraklat__arka_plan | tüm pencereler | N/MUL |

Bulanık arka plan görsel istemez (render etkisi, kod tarafı).

## B. Zemin gölgeleri (figür/düğüm entegrasyonu)

| # | Dosya | Boyut | Yerleşim | Referans | Ekran | Karışım |
|---|---|---|---|---|---|---|
| G2 | `drn_figur_golge.png` | 512x128 px (elips, yumuşak, sol üst ışığa göre hafif sağa) | figürün ayağının altı, figürün genişliğine göre ölçeklenir | zafer__figur_aldric, kahraman__kart_figur | zafer, kahraman, konuşma, detay | N (siyah alfa) |
| G3 | `drn_dugum_golge.png` | 128x48 px | harita düğümü sancağının altı | harita | harita | N |
| G4 | `drn_kule_golge.png` | 192x64 px | bilgi panelinde kule resminin altı | kule_bilgi__kule_ikon | kule bilgi/dal/kışla | N |
| N1 | `drn_dugum_sancak.png` (+ `_kucuk`, `_kilitli`) | 160x220 px, 128x176, 160x220; toprağa saplı kazık+sancak, madalyon yerleştirme yuvası içinde, altın-safir dil korunur | harita bölüm düğümü; uzaktakiler `_kucuk` | harita | harita, taç ağacı | N |
| G7 | `drn_sikke_isik_gecisi.webp` | 8 kare 64x64 px (animasyon, 600 ms) | sikke/elmas simgelerinin üstünde ışık geçişi | magaza_hazine | mağaza, HUD, ödül kartı | ADD |

## C. Malzeme zeminleri (ilke 1; `brf_zemin` yerine bağlama göre)

| # | Dosya | Boyut | Kullanım | Ekran | Karışım |
|---|---|---|---|---|---|
| M1 | `drn_zemin_ahsap_parsomen.webp` | 1600x900 px | masa üstü parşömen + ahşap kenar + mum/pusula kabartma | brifing | N (panel iç zemini) |
| M2 | `drn_zemin_kadife.webp` | 1600x900 px | mavi kadife + altın dikiş, sandık kenarı | mağaza, teklif | N |
| M3 | `drn_zemin_deri.webp` | 1200x800 px | sade deri cilt | ayarlar, duraklat, çanta | N |
| M4 | `drn_zemin_tas_kemer.webp` | 1600x900 px | taş kemerli galeri duvarı | kahraman, detay | N |
| M5 | `drn_zemin_demir_levha.webp` | 1200x800 px | demir/taş levha | kule bilgi, dal/kışla | N |
Çerçeve (F1 ve mevcut `panel_kucuk`) aynı kalır; yalnız iç zemin değişir.

## D. Ambiyans animasyonları (ilke 6)

| # | Dosya | Boyut | Süre/döngü | Yerleşim | Ekran | Karışım |
|---|---|---|---|---|---|---|
| A1 | `drn_amb_zafer_huzme.webp` (animasyon) | 768x512 px, 12 kare | 4 sn, dikişsiz döngü | zafer armasının arkasından yelpaze; mevcut `isik_huzmesi` (1024x683) statik, bu hareketli tamamlar | zafer | ADD |
| A2 | `drn_amb_yenilgi_kul.webp` | 512x512 px, 12 kare; kül/kor zerresi yukarı süzülür | 6 sn döngü | yenilgi panelinin üstü | yenilgi | N/ADD (alt kor kısmı ADD) |
| A3 | `drn_amb_toz.webp` | 512x512 px, 10 kare; ışıkta süzülen toz | 8 sn döngü | genel panel üstü, kenar toz | kahraman, brifing, çanta, vakayiname | ADD (çok düşük alfa) |
| A4 | `drn_amb_mum.webp` | 128x192 px, 8 kare; titreyen alev + etrafında sıcak halo (halo ayrı `drn_amb_mum_halo.png` 256x256 ADD) | 1,2 sn döngü, rastgele faz | brifing masa köşesi, duraklat panelin köşesi | brifing, duraklat | N (alev), ADD (halo) |
| A5 | `drn_amb_mesale.webp` | 96x160 px, 8 kare | 0,9 sn döngü | haritada sıradaki bölüm düğümünün yanında | harita | N + ADD halo |
| A6 | `drn_amb_sancak.webp` | 160x220 px, 8 kare, dalgalanma | 2 sn döngü | düğüm sancağı, zafer sancağı | harita, zafer | N |
| A7 | `drn_amb_yildiz_parilti.webp` | 64x64 px, 8 kare | 0,8 sn | yıldızların üstünde | zafer, brifing, kahraman | ADD |
Geçiş görseli: T1 `drn_gecis_sancak_acilis.webp` 1280x720 px, 12 kare (zafer: sancak açılır), N; T2 `drn_gecis_parsomen_acilis.webp` 1280x720 px, 10 kare, N; T3 `drn_gecis_sandik_kapak.webp` 512x512 px, 8 kare, N; parıltı K6: `drn_acilis_parilti.png` 512x512 px, ADD.

## E. Mevcut görsellerden yeniden kullanılabilir olanlar (assets taraması)

| Mevcut dosya (boyut) | Kullanılabilir yer | Not |
|---|---|---|
| `isik_huzmesi.webp` (1024x683 RGBA) | A1 yerine statik zafer huzmesi | hareketsiz; A1 hareket ister |
| `efekt_isik_huzmesi.webp` (184x512) | zafer/yenilgi ışık çizgisi | ADD |
| `z_isik.webp` (512x512 RGB) | zaten ADD parıltı; K6 parıltısı, P1 ışık lekesi için kullanılabilir | RGB (alfa yok), ADD ile kullan |
| `efekt_kul_tanesi.webp` (64x56) | A2 (küçük zerre; yeterli değil, 12 karelik akış istenir) | parçacık olarak kullanılabilir |
| `ganimet_toz.webp` (256x256 RGBA) | A3 toz zerresi (parçacık) | kullanılabilir |
| `bulut_golgesi.webp` (1024x683) | harita ambiyansı (zaten) | var |
| `sis_seridi.webp` (1536x399), `efekt_sis_seridi.webp` (1024x183), `ana_sis.webp` | V1 yerine perde sisi | yumuşak vinyet olarak denenebilir |
| `dugum_simdiki_isik.webp` (256x256) | A5 halo | ADD |
| `kh_kart_isik.webp` (450x1000 RGB) | P1 ışık lekesi, kahraman kartı iç ışığı | RGB, ADD |
| `z_zafer_sancagi.webp`, `z_yenilgi_sancagi.webp` (315x420) | N1/A6 sancak resmi (statik) | tek kare; dalgalanma animasyonu eksik |
| `brf_brifing_harita_cercevesi.webp` (1400x858), `madalyon_cerceve.webp`, `kimlik_kart_cercevesi.webp`, `ganimet_cerceve_*`, `emanet_cerceve_*`, `vakayiname_cerceve.webp` | F1: mevcut çerçeveler 9-dilim değil, dekoratif tek parça; yalnız dikdörtgen yuvalarda F1 yeni gerekir | çerçeve görseli VAR ama iç gölge (R1) yok |
| `brf_zemin.webp` (1600x900) | M-serisi yerine geçici | tek zemin; bağlama göre değişmiyor |
| `panel_kucuk`, `panel_buyuk` | pencere çerçevesi (kalır) | G1 yeni |
| `kivilcim.webp` (16x16), `duman.webp` (64x64) | A4/A5 parçacık | küçük |
Yeniden kullanılabilir YOK (yeni gerekli): F1, R1, G1-G4, P1 vinyet, V1, N1, M1-M5, A1 (hareketli), A2, A4, A5 (animasyon), A6, A7, T1-T3.

## F. Ses istekleri (ElevenLabs; ÜRETİLMEZ, ödeme `onay_bekleyen`'de bekliyor)
Numaralı, `notlar/muzik_ve_ses_promptlari.txt` [144]-[151] altına eklendi: parşömen açılışı [144], sandık menteşe+sikke [145], sancak açılış [146], mum çıtırtısı [147], demir levha tık [148], deri hışırtı [149], ahşap kazık [150], taş adım [151].

## G. Takım için kod listesi
`sanat_envanteri.md` sonundaki "Takım için kod listesi" (9 madde) tek kaynaktır; bu dosyaya kopyalanmadı.
