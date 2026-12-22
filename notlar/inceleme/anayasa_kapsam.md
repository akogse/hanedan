# ANAYASA kapsam tablosu (A0)

Kaynak: `ANAYASA.md` (22 Ara 2026). Kural (ANAYASA §0.3): her madde için ya otomatik kontrol, ya bağımsız göz sorusu, ya cihaz kontrolü olmalı; hiçbiri yoksa madde "yok" sayılır. Bu tablo `araclar/gerileme.py` içindeki `anayasa_kapsam_dolu` kontrolüyle makineyle doğrulanır: her madde satırı var, kontrol sütunu boş değil, sütunda adı geçen kontrol ya da dosya gerçekten var.

Okuma:
- **kontrol**: `ad` = `araclar/gerileme.py` kontrol adı; `gecit.sinif` = `araclar/kalite_gecidi.py` bulgu sınıfı (A0'dan sonra her sınıf çıkış kodu 1 verir, mandalla); dosya yolu = betik/test dosyası. `bekleyen:Ax` = kontrol YAZILDI ama madde bugün gerçekten karşılanmıyor; kontrol `gerileme.py` içindeki `BEKLEYEN` listesinde, ANAYASA aşaması Ax'te kapanır (artamaz, hedef 0; karşılanınca kayıt silinmezse kırmızı yanar). `mandal` = tavan bugünkü sayı, artamaz, hedef 0.
- **göz**: bağımsız göz sorusu; profil madde numarası (`notlar/kullanici_goz_profili.md` P/O/T).
- **cihaz/insan**: depodan doğrulanamaz; gerçek cihaz, mağaza konsolu, hukuk ya da kullanıcı kararı. Otomatik test YAZILAMAZ.
- `—`: o türde kontrol yok (diğer ikisinden en az biri dolu).

## Madde tablosu

| madde | kontrol | göz (profil) | cihaz / insan | not |
|---|---|---|---|---|
| S1 Tek simge dili | `emoji_yok`, `emoji_kodda_yok`, `kod_cizimi_zemin`, `menu_dugme_gorsel` | T23, P1: aynı çizim ailesi, sol üst ışık, aynı kontur | — | "gerçekçi sandık yanında düz glif" hükmü yalnız gözle; ölçülebilir kısım (emoji, kod çizimi) otomatik |
| S2 Tipografi hiyerarşisi | `yazi_rol_sistemi`, `a1_yazi_rolleri`, `a1_rol_ailesi`, `s2_buyuk_harf`, `gecit.rol_boyutu` | P5: rol ağırlık/renk/malzemeyle ayrılıyor mu | — | rol tablosu A1'de (`bekleyen:A1`); büyük harf çağrısı mandal |
| S3 Hareket dili | `a1_hareket`, `pencere_tek_hareket`, `anim_tanim_kilidi`, `araclar/hz_denetimi.py` | P6, T3, T28 | 120/30 Hz: cihaz (T12) | süre tablosu A1'de (`bekleyen:A1`); `hz_denetimi.py` geçide bağlı değil |
| S4 Ses dili | `s4_ses_en_cok_3`, `ses_cagri_dosyali`, `ses_lisansli`, `ses_kahraman` | T27 (malzemeye uygun ses) | kulak: cihaz | **bugün ihlal:** `V()` varsayılanı en çok 5 örnek (`bekleyen:A4`) |
| S5 Renk anlamı sabit | `t2_soluk_yazi`, `a1_malzemeler` | P9, T23, O8: kızıl/safir/altın/gri anlamları | — | anlam hükmü gözle; malzeme tablosu A1 |
| S6 Boş ve yükleme durumları | `kodla_cizilen_yedek`, `zorunlu_gorsel_denetimi`, `yakinda_yok` | P11, P13: yer tutucu kutu yok | — | sanatla çizilmiş olması göz |
| G1 İlk 10 dakika | `a1_ilk10dk`, `ogretici_doku_bekler` | O1, O2: ilk dokunuş ≤10 sn, okuma duvarı yok | ilk dokunuş süresi: cihaz | senaryo belgesi A1'de (`bekleyen:A1`) |
| G2 Zorluk iki botla | `denge_zor_kilidi`, `a4_yeni_baslayan_bot`, `araclar/bot32.py` | O6: duvar bölümleri | — | ikinci bot yok (`bekleyen:A4`) |
| G3 Ekonomi tablosu | `a1_ekonomi_tablosu`, `araclar/ekonomi_denetimi.py`, `araclar/ekonomi_testi.js` | T22, O7 | — | tablo A1'de (`bekleyen:A1`); `ekonomi_denetimi.py` geçide bağlı değil |
| G4 Ödül ritmi | `giris_odulu_kart_boyu`, `gunluk_odul_saat` | O7, O12: oturumda hissedilen kazanç | oturum ritmi: kapalı test (A6) | ritim hükmü oyuncu algısı |
| G5 Sayı ve vaat kodla aynı | `metin_mantik`, `metin_kod_tutarli`, `araclar/metin_mantik.py` | T26 | — | kısmi: tablo/sabit iddiaları; yeni metin için iddia eklenir |
| G6 Kayıpla cezalandırma yok | `g6_yenilgide_ilerleme`, `kd_son_sans` | O7, O12 | — | teselli hazinesi + kahraman deneyimi kodda |
| G7 Hile ve zaman | `gunluk_odul_saat`, `kayit_onar`, `g7_yerel_kayit_imzasi` | — | sunucu saati: cihaz saati ileri alma denemesi (cihaz) | **bugün ihlal:** yerel kayıtta imza yok (`bekleyen:A5`) |
| H1 Dünya kitabı | `a1_dunya_kitabi` | O8: karakter sesi/adı tutarlı | — | belge var (`notlar/tasarim/dunya_kitabi.md`), bekleyenden çıktı |
| H2 Ad politikası | `h2_ad_politikasi` (tavan 0), `ad_tutarliligi`, `ceviri_esit` | O8, T7 | seslendirilmiş satırlarda ad: elle (`yeniden_seslendirme.md`: bugün 0 satır) | karşılanıyor: onaylı ad tablosu (dünya kitabı §6) oyun.js + hikaye32.py + vakayiname.js + sunucu dunya.js'te uygulandı |
| H3 Terim sözlüğü | `a1_terimler` | O8, T7: eş anlamlı kaçak | — | sözlük A1'de (`bekleyen:A1`); eş anlamlı taraması sözlük gelince yazılır |
| H4 Doğal Türkçe/İngilizce | `cumle_ici_sayi`, `en_tekil`, `sayi_cihaz_yereli`, `sayi_binlik` | O8, T7, T21 | — | doğallık hükmü gözle |
| H5 Sözlü + yazılı | `ses_kahraman`, `ceviri_esit` | T27, O8: altyazı ≤2 satır, ≤17 karakter/sn | ses/yazı eşleşmesi: kulak | **YAZILAMADI:** okuma hızı için ses süresi ölçümü gerekir; A4 ses geçişinde (ffprobe) yazılır |
| H6 Hikâye isteğe bağlı | `rehber_vaka_tek`, `vaka_tomari` | O5, O12: 2 dokunuşla geçiş, süreklilik | — | süreklilik hükmü gözle |
| H7 Ton | `h7_ton` | O12 | yaş derecesi: mağaza anketi | yasak sözcük listesi mandal; ton hükmü göz |
| B4.1 Plaka yazıya göre büyür | `gecit.tasma`, `gecit.yuva`, `gecit.kesik`, `yazi_en_kucuk_boy` | P2, T2 | — | |
| B4.2 Tek odak, göz yolu, başparmak | göz (otomatik yok) | P12, O2, T2 | — | göz hükmü; ölçülemez |
| B4.3 Düğme çerçeveden ≥24 birim içeride | `gecit.dugme_cerceve`, `gecit.kenar` | P3, T2 | — | düğme kutusu / ebeveyn panel iç dikdörtgeni kesişimi (A0) |
| B4.4 Plakasız sayı yok; aynı rol aynı ölçü | `gecit.plakasiz_sayi`, `gecit.rol_boyutu`, `rakam_tek_cizim` | P5 | — | fark ≤%5 |
| B4.5 Güvenli alan | `b4_guvenli_alan` | T13 | çentik/Dinamik Ada, Android 15 kenardan kenara: cihaz (T11, T13) | statik kısım: viewport-fit ve safe-area |
| B7.1 Güç satın alınmaz, kozmetik ≤%8 | `kozmetik_kurallari`, `gelir_kurallari`, `sahte_profil_yasagi` | O7, O11 | — | |
| B7.2 Zorunlu reklam yok | `gecis_reklami_yok`, `habercisiz_testleri`, `giris_odulu_reklamsiz` | O7, O11 | reklam yüklenmemesi: cihaz | |
| B7.3 Şans kutusu yok | `b7_sans_kutusu_yok` | O7, O11 | — | |
| B7.4 Sahte kıtlık yok | `kd_sahte_sayim`, `gelir_kurallari` | O7 | — | |
| B7.5 Fiyat mağazadan | `b7_sabit_fiyat_yok`, `t_magaza_demo` | O11 | gerçek mağaza fiyatı: cihaz | sabit fiyat yazısı mandal |
| B7.6 Abonelik ekranı ve koşullar | `magaza_sartlari`, `a5_kullanim_kosullari` | O11 | Apple 3.1.2 incelemesi: insan | **bugün eksik:** Kullanım Koşulları sayfası yok (`bekleyen:A5`) |
| B7.7 Çocuk hedeflenmez | insan | O11 | yaş derecesi anketi, Aileler programı: insan | hukuk/mağaza kararı; yazılamaz |
| B8.1 Çevrimdışı önce | `araclar/cevrimdisi_denetimi.py`, `habercisiz_testleri` | O10, T18 | uçak modu: cihaz | `cevrimdisi_denetimi.py` geçide bağlı değil |
| B8.2 Sunucu otoritesi | `b8_kurallar_istemci_yazamaz`, `b8_kural_test_dosyalari`, `sahte_profil_yasagi` | — | emülatör koşusu `npm run kurallar`: sunucu | |
| B8.3 Sohbet (Apple 1.2, Play UGC) | `b8_sohbet_sunucu`, `a5_sohbet_istemci` | O11 | 24 saat içinde işlem: operasyon/insan | **bugün eksik:** istemcide şikâyet/engelle arayüzü yok (`bekleyen:A5`) |
| B8.4 Hesap ve veri silme | `b8_sohbet_sunucu`, `a5_hesap_silme_istemci` | O11 | web formu bağlantısı: insan | **bugün eksik:** oyun içinde silme düğmesi yok (`bekleyen:A5`) |
| B8.5 KVKK/GDPR, ATT, gizlilik | `ios_privacy`, `reklam_izin_sirasi`, `gizlilik_destek`, `rapor_anonim` | O11, T29 | veri envanteri hukuk onayı: insan | |
| B8.6 Sır yok | `sir_yok`, `dsn_kodda_yok` | — | — | |
| B8.7 Depo herkese açık | insan | — | KULLANICI KARARI (ANAYASA §15.1) | otomatik test yazılamaz |
| B9.1 Apple uyumu | `ios_privacy`, `ios_sifreleme`, `ios_hedef`, `ios_uiscene`, `demo_uygulamada_yok`, `a5_uyum_listesi` | O11 | App Store Connect: insan | |
| B9.2 Google Play uyumu | `reklam_izin_sirasi`, `magaza_sartlari`, `a5_uyum_listesi` | O11 | hedef API, Billing, 16 KB, IARC, kapalı test 12+/14 gün: derleme çıktısı ve konsol (cihaz/insan) | |
| B9.3 Mağaza metin ve ekran görüntüsü | `ceviri_esit`, `t_magaza_demo` | O11 | gerçek oyundan çekim: A3 sonrası, insan | |
| B10.1 Bellek, kare hızı, ısınma | `araclar/akis_perf.py`, `araclar/kare_izci.py` | T8, T19 | en zayıf hedef cihaz: cihaz | geçide bağlı değil |
| B10.2 Kayıt sürümü ve göç | `kayit_anahtari`, `kayit_onar`, `kayit_aynasi`, `araclar/kayit_denetimi.py` | T17 | iCloud/Google yedeği: cihaz | |
| B10.3 Kesinti, ağ, satın alma yarıda | `araclar/kesinti_denetimi.py`, `dongu_bekcisi`, `ses_resume_reddi` | T9, T14, T18 | gerçek arama/bildirim: cihaz | geçide bağlı değil |
| B10.4 Uzaktan kapatma | `b10_uzak_anahtar_sablonu`, `a5_uzaktan_kapatma_istemci` | — | Firebase konsolu: insan | **bugün eksik:** istemci uzak ayarı çekmiyor (`bekleyen:A5`) |
| B11.1 Özgünlük | `yazilmis_rakip`, `kd_sezon_adi` | O11 | hukuk | |
| B11.2 Marka araması | `a5_marka` | — | mağaza/marka veritabanı araması: insan | sonuç belgesi A5'te |
| B11.3 Lisanslar | `lisans_font`, `lisans_phaser`, `lisans_dagitimda`, `ses_lisansli`, `a5_lisanslar` | T29 | ticari koşullar: insan | |
| B11.4 Kullanım Koşulları + Gizlilik | `gizlilik_destek`, `a5_kullanim_kosullari` | O11 | yayımlanması: insan | |
| B12.1 Sürüm numarası kuralı | `a5_surum_tutarli`, `b12_derleme_no` | — | — | **bugün ihlal:** package 0.9.0, mağaza 1.0, ayarlar sözlüğü 0.2 (`bekleyen:A5`) |
| B12.2 Aşamalı yayın, çökme eşiği | insan | — | Play/Apple konsolu: insan | otomatik test yazılamaz |
| B12.3 Yorum nöbeti, destek yanıtı | `yorum_nobeti`, `gizlilik_destek` | — | 48 saat yanıt: insan | |
| B12.4 Önceki sürüm kaydıyla açılış | `kayit_onar`, `araclar/kayit_denetimi.py` | T17 | — | |
| B13.1 Ses kapalıyken oynanır, titreşim kapatılır, dokunma ≥44 pt | `b13_titresim_ayari`, `dugme_tepkisi` | O9, T4 | dokunma alanı ölçümü: gerçek cihaz (O9) | **bugün eksik:** titreşim ayarı yok (`bekleyen:A3`); renk körlüğü gözle |
| B13.2 TR/EN eksiksiz, dil ayrı seçilir | `ceviri_esit`, `b13_dil_ayri`, `en_tekil` | T7, T21 | — | |
| B14.1 Süreç: iki hesap, bitti tanımı | `bagimsiz_goz_sarti`, `gerileme_listesi_tam`, `anayasa_kapsam_dolu` | — | oturum davranışı: süreç | |
| B14.2 Görsel kodla çözülmez, yedek yok | `kod_cizimi_zemin`, `kodla_cizilen_yedek`, `tekrar_dene_yok` | P1, P8 | — | |

## Geçit (A0) bulgu sınıfları

`araclar/kalite_gecidi.py` her sınıfta çıkış kodu 1 verir; her `dil_boy` için sınıf başına tavan `araclar/gecit_mandal.json` içindedir (artamaz; azalınca geçit tavanı kendisi indirir; kayıtsız `dil_boy` tavanı 0).
Sınıflar: `tasma`, `binisme`, `kenar`, `yuva`, `eksik_doku`, `simge`, `kesik`, `kucuk` (küçük yazı), `kontrast`, `dugme_cerceve`, `plakasiz_sayi`, `rol_boyutu`.

Başlangıç sayıları (A0'ın ilk koşusu, tr/en 932x430; eski geçit bu hâliyle "yeşil" ve çıkış kodu 0 veriyordu):

| sınıf | tr | en | not |
|---|---|---|---|
| `tasma`, `binisme`, `kenar`, `yuva`, `eksik_doku`, `simge`, `kesik` | 0 | 0 | eski ölçümler zaten kırmızı yapıyordu; tavan 0 |
| `kucuk` (küçük yazı, <39 px) | 5 | 6 | Ayarlar ekranı (e-posta 37, "Açık", "Efekt ve Konuşma", "Müzik", "Sürüm 0.9.0" 38) |
| `kontrast` (<4,25; 4,25–4,5 arası ölçüm gürültüsü bandı yalnız `yazi_dokumu.md`'de) | 0 (ilk koşuda 1) | 0 (ilk koşuda 0, ikincide 2) | brifingte "1" rakamı #e9b552 üstünde 4,39–4,48: sınırda |
| `dugme_cerceve` | 24 | 24 | kart/pencere düğmeleri panelin iç dikdörtgeninden 5–58 px taşıyor (mağaza ayrıcalık, zafer teklifi, etkinlik, kahraman detayı, reklam, zafer, yenilgi, sonsuz son) |
| `plakasiz_sayi` | 14 | 14 | hepsi "Güç" (taç ağacı güç sayfası) rakamları |
| `rol_boyutu` (ihlalli rol sayısı) | 4 | 4 | ölçülen 4 kaba rolün hepsinde %5'ten fazla sapan kararlı boy var; yazı sayısı ayrıntısı geçit çıktısında (`_rol_ayrinti`). `yazi_rolleri.json` gelince rol hedefi tablodan okunur |

## Boş hücre listesi (A0 başlangıcı) ve çözümleri

Başlangıçta kontrol sütunu boş olan (yalnız göz ya da cihaz bırakılmış) satırlar ve ne yapıldı:

| madde | başlangıçta | çözüm |
|---|---|---|
| S2 büyük harf yalnız başlıkta | boş | `s2_buyuk_harf` (mandal) |
| S4 aynı sesten ≤3 | boş | `s4_ses_en_cok_3` (bekleyen:A4; bugün 5) |
| G1, G3, H1, H3 belgeleri | boş | `a1_ilk10dk`, `a1_ekonomi_tablosu`, `a1_dunya_kitabi`, `a1_terimler` (bekleyen:A1) |
| G2 ikinci bot | boş | `a4_yeni_baslayan_bot` (bekleyen:A4) |
| G6 yenilgide ilerleme | boş | `g6_yenilgide_ilerleme` |
| G7 yerel kayıt imzalı | boş | `g7_yerel_kayit_imzasi` (bekleyen:A5) |
| H2 ad politikası | boş | `h2_ad_politikasi` (mandal) |
| H7 ton | boş | `h7_ton` (mandal) |
| B4.5 güvenli alan | boş | `b4_guvenli_alan` |
| B7.3 şans kutusu, B7.5 sabit fiyat | boş | `b7_sans_kutusu_yok`, `b7_sabit_fiyat_yok` |
| B7.6 Kullanım Koşulları | boş | `a5_kullanim_kosullari` (bekleyen:A5) |
| B8.2 sunucu otoritesi | boş | `b8_kurallar_istemci_yazamaz`, `b8_kural_test_dosyalari` |
| B8.3, B8.4 sohbet ve hesap silme | boş | `b8_sohbet_sunucu`, `a5_sohbet_istemci`, `a5_hesap_silme_istemci` |
| B8.6 sır yok | boş | `sir_yok` |
| B10.4 uzaktan kapatma | boş | `b10_uzak_anahtar_sablonu`, `a5_uzaktan_kapatma_istemci` |
| B11.2, B11.3 marka ve lisans belgeleri | boş | `a5_marka`, `a5_lisanslar`, `a5_uyum_listesi` |
| B12.1 sürüm kuralı | boş | `a5_surum_tutarli`, `b12_derleme_no` |
| B13.1 titreşim, B13.2 dil | boş | `b13_titresim_ayari`, `b13_dil_ayri` |
| B4.3, B4.4 düğme-çerçeve, plakasız sayı, rol ölçüsü | yalnız yazdırılıyordu | geçit sınıfları (A0) |

## Yazılamayanlar (kalıcı: cihaz / insan)

- B7.7 çocuk hedeflenmez, B8.7 depo görünürlüğü (kullanıcı kararı), B12.2 aşamalı yayın eşiği, B9.2 Play konsol maddeleri, B11.2 marka araması, B11.3 ticari koşullar: depodan doğrulanamaz.
- H5 altyazı okuma hızı: ses süresi ölçümü ister, A4 ses geçişinde yazılacak (bugün YAZILMADI).
- B13.1 dokunma hedefi ≥44 pt ölçümü: oyun içi etkileşimli nesne alanları çalışma anında ölçülür; gerçek cihaz ölçeğiyle doğrulanır (bugün otomatik YAZILMADI; `bekleyen` listesinde değil, aday: tarayıcı kontrolü).
- Geçide bağlı olmayan betikler (`hz_denetimi.py`, `cevrimdisi_denetimi.py`, `kesinti_denetimi.py`, `kayit_denetimi.py`, `ekonomi_denetimi.py`, `cokdokunus_denetimi.py`, `akis_perf.py`): var ve çalışır, ama geçit/gerileme çalışırken çalışmaz; sonraki aşamada geçide bağlanır.

## Birleşik baz çizgisi (n117-yazi ile birleşme sonrası, tr/en 932x430)

A0 ilk sayılarından farklar (tavan yükseltme değil; birleşen kolların getirdiği/giderdiği gerçek farklar): `dugme_cerceve` 24 → 9 (düzelten kollar), `kucuk` tr 5 → 6, en 6 → 8 (yeni: Emanet "Bölümü/Win" 34–35 px, Haber "HERALD ... 3 left" 38–39 px), yeni sınıf `zemin_yok` (N166, brifing_5/16/32 her dilde 3). `zemin_yok` tavanı 0 bırakıldı: bu 3 ekran yanlış kırmızı olabilir (arayüz kolu inceliyor), tavan olarak YAZILMADI; gerçek hâl belli olana dek geçit tam koşuda bu 3 bulguyla kırmızıdır. Bekleyen listeden `a1_*` tabloları ve `a2_paket11_listesi` çıktı (birleşen kollar yazdı), bekleyen 22 → 15.

## Ekran oranında okunurluk (N171 kararı: 844x390)

Okunurluk eşiği ekrana göre ölçülür: `kucuk` ve `kural dışı satır` eşiği = 39 × min(w/932, h/430), en çok 1. 932x430'da eşik değişmez (39); 844x390'da 35,3. Gerekçe: dünya birimi 0,905 küçülünce 39 birim 36-38 pt ölçülür, bu ihlal değil kabul. 844x390 için ayrı mandal anahtarı (tr_844x390, en_844x390) vardır; ilk kurulumda gerçek bulgular tavan yapıldı, artamaz.
- Neyi bozabilir: ölçek yalnız küçülen ekranda eşiği düşürür; yazı kodda 39'un altına gerçekten indirilirse 844'te 35,3 üstünde kalan sapma gözden kaçabilir. Karşı ölçü: statik `yazi_en_kucuk_boy` (kaynakta 39 altı fontSize yasak) ve 932x430 geçidi ayrı çalışır.

## N173/N174 göz bulguları: geçide yazılabilenler ve 'göz/cihaz' olanlar

Geçide yazıldı: yuva kapsamı (yuvasız yazı taşıyıcı = kırmızı, `yuvasi_yok`), kesik '…' metin (`kesik`, zaten vardı; giriş ekranları geçit listesinde yok), düğme çerçeve içi (`dugme_cerceve`), rol boyutu (`gecit_sinifi` tablosu), okunurluk ölçekli eşik.
Göz/cihaz (otomatik YAZILMADI): düz/pasif düğme algısı (S5 gri=pasif renk anlamı), 'odak/ana eylem hangisi' (F10, F12), simge dili tutarlılığı (F35), kompozisyon dengesi/boş yarım ekran (F32, F37, F39), animasyon ortası kare (F55), dokunma hedefi: görsel düğme yüksekliği 97-109 görünür ama `Dugme` etkileşim alanı en az 120 birimdir (Math.max(i+14,120)); gerçek parmakla ölçüm cihazda doğrulanır. Giriş ekranlarını (kimlik/kahraman/isim) geçit listesine eklemek için Intro sahnesi sürücüsü gerekir (bekliyor).
## Tarayıcı hissi (N177; ANAYASA T4/T9'a ek) — durum
| madde | durum | kontrol |
|---|---|---|
| dokunuşta hafif titreşim | VAR: `We()` Capacitor Haptics, yoksa `navigator.vibrate`; ayarlardan KAPATMA ANAHTARI YOK (B13.1 açık; ölçülmeden bekleyen) | statik `b13_titresim_ayari` (BEKLEYEN); cihaz: iOS Haptics doğrulaması. ÖNERİ: ayarlara 'Titreşim' anahtarı, `We()` başında kapalıysa çık |
| lastik gibi kayma (overscroll/rubber band) | DÜZELTİLDİ: `html, body { overscroll-behavior: none }` | statik `tarayici_hissi_css`; davranış `t_tarayici_hissi`; iOS WebView gerçek jest: göz/cihaz |
| çift dokunuşla yakınlaşma | VAR: `touch-action: none` + viewport `user-scalable=no, maximum-scale=1`; iOS 10+ viewport'u yok sayar: `gesturestart/change/end` preventDefault EKLENDİ | `tarayici_hissi_css`, `t_tarayici_hissi`; iOS Safari gerçek çift dokunuş: göz/cihaz |
| uzun basışta yazı seçme | VAR: `user-select: none` | statik + computed style |
| görsel sürükleme | EKLENDİ: `img, canvas, video { -webkit-user-drag: none }` | statik; Chrome computed `-webkit-user-drag` |
| kopyala/yapıştır menüsü | EKLENDİ: `-webkit-touch-callout: none` (body ve medya) + `contextmenu` preventDefault | statik; contextmenu olayı headless; touch-callout yalnız WebKit (Chrome ölçmez): iOS göz/cihaz |
| mavi dokunma vurgusu | VAR: `-webkit-tap-highlight-color: transparent` | statik + computed style |
| kaydırma/geçişler 60 fps | ölçülmedi (headless GPU yok); `fps_olc.py` yerel | cihaz (göz/cihaz işareti) |
