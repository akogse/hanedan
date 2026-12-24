# N118 görsel tarama bulguları (kol3, 21 Ara)

Kaynak: `repo/notlar/inceleme/gecit/tr_932x430/` (50 görüntü, 10:51–11:18; sonraki commit'lerde düzelmiş olabilecekler aşağıda ayrıca işaretli) ve `kaynak/oyun.js`. Tarayıcı koşulmadı, hiçbir kod değiştirilmedi.
Yeni görsel gerektirenler `paket10/liste.md` içinde; burada yalnız kodla çözülecekler ve belirsizler var.

## A. Kodla düzeltilecek: yerleşim ve görüntü (T1/T2)
| ekran | bulgu |
|---|---|
| yeni_dusman | "YENİ DÜŞMAN" yazısı kartın üst çerçevesine biniyor; açıklamanın son satırı alt çerçeveden taşıyor |
| ikinci_sans | "Reklamla · yarı can" ve "Tam can" düğme altı yazıları alt çerçeveye biniyor |
| secim | "Öteki düşer..." satırı alt çerçeveye biniyor; başlığın arkasında ikinci kurdele görünüyor |
| brifing_32 | "Kemik Dev Ata" ile "Kemik Kral" adları bitişik okunuyor |
| run | Sağ sütunun üçüncü rün yuvaları pencere çerçevesinin altında kalıyor |
| basarim | "1/4" sayfa göstergesi alt çerçevenin üstünde |
| duraklat | "Efekt ve Konuşma" sağ çerçeveye yapışık |
| harita | "Günün Savaşı / Devler Yürüyor" yazısı Sonsuz madalyonunun üstüne biniyor |
| kule_menu, kur_secili | "Seviye 1 · Gözcü Kulesi" etiketi kahraman portresi ve büyü düğmelerinin arkasında/üstünde |
| kur_menu | Halkanın solundan ortaya uzanan ince sarı çizgi (nedeni bulunamadı) |
| reklam | Geri sayım karesinde bütün ekran, pencere dahil, çok karanlık (geçiş anı olabilir) |

## B. Kodla çizili öğeler (P1): mevcut görselle değiştirilecek
| yer (oyun.js) | çizim | kullanılacak mevcut görsel |
|---|---|---|
| `buildHeroPanel` seviye rozeti | 4 daire | `brf_seviye_rozeti` |
| `refreshPreview` dalga önizleme | daire + halka | `brf_madalyon_dusman` |
| `heroPanel` "+puan" rozeti | daire | `brf_seviye_rozeti` |
| `sanSalonu` emanet "+" boş yuva | daire + "+" yazısı | `run_yuvasi` |
| `cantaPanel` boş kuşam yuvası, kart zemini | yuvarlak köşeli kutu | `ganimet_cerceve_0` / `kare_yuva` |
| `cantaPanel` adet/seviye etiketi; `stagePanel` "NORMAL" ve "N DALGA" hapları | koyu hap | `z_fiyat_plakasi` |
| `magaza`, `etkinlikler`, `sanSalonu`, `cantaPanel` iç kart çerçeveleri | ince altın yuvarlak köşeli çizgi | `panel_kucuk` (9 parça) |
| `etkinlikler` sekme altı çizgisi | 6 px altın dikdörtgen | kaldır (seçili sekme zaten belli) |
| `gucPanel` seçili unvan satırı | yuvarlak köşeli kutu | `z_xp_cerceve` |
| `tacAgaci` düğüm halkası ve alt bilgi çubuğu | daire, kutu | `madalyon_cerceve`, `bilgi_balonu` |
| `vakayiname` ayraç çizgileri ve baklava | çizgi | `ayrac` |
| `stepName` / `stepIdentity` simge arkası daireleri | daire | `madalyon_cerceve` |
| `kahramanIz` sürükleme izi | noktalar | `ogretici_iz` |
| `fogEra` kilitli çağ kutusu ve ilerleme çubuğu | kutu, çubuk | `panel_kucuk`, `bar_cerceve_dost` |

Atmosfer geçişleri (perde kartı ve brifing alt/üst kararması, kahraman kartı alt gölgesi, sis) envanter C#32 kararıyla görsel istenmeden bırakıldı.

## C. Görüntü eski olabilir (yeniden çekilince bakılmalı)
- magaza_hazine: "1.000 / hazine." bölünmesi ve "Demo: örnek fiyatlar" (GOREVLER N119; nabız "mağaza kusurları düzeltildi").
- emanet_toreni: tüyün altındaki sert kenarlı elips (kodda artık `z_isik`).
- Cam kaplama bu görüntülerde yok (N119–N122).

## D. P10 (bozuk sanat)
- zafer: Aldric'in kalçasında bulanık leke (liste #1).
- Kenarda kesik animasyonlar: `T28_animasyon.md`; 60 px altındakiler tek tek bakıldı, gözle görülen dördü listeye eklendi.
- İstenmeyen, sınırda kalanlar (24–53 px, küçültülmüş karede seçilmiyor ya da hafif): boss_goblin_sefi_yetenek, boss_haydut_yuzbasi_olum, boss_iskar_olum, boss_kemik_krali_olum, boss_ulu_kurt_yetenek, ates_iblisi_olum, bataklik_balcigi_olum, goblin_saman_yuru, iskelet_olum, iskelet_yuru, kemik_dev_saldiri, olu_buyucu_yuru, varhol_sovalyesi_saldiri, aldric_kalk, firtina_1_saldiri, kartal_3_bekle, kartal_dal_suru_bekle.

## E. kapsam.md: görsel sütunlarda boş hücreler
| sütun | boş | satırlar | neden |
|---|---|---|---|
| T1, T2 | 25 | akış satırları: acilis, acilis_bilgi, kimlik, kralik_adi, kahraman_secimi, kahraman_secili, ilk_konusma(_2), ilk_savas_rehber, savas_dalga_1(_2,_3), savas_dalga_5(_2,_3), savas_boss_16(_2,_3), savas_sonsuz(_2,_3), harita_bosta/surukle/uzaklas/pinch | bu satırlar yalnız `akis_perf.py` verisinden geliyor; tabloda akış satırlarında yalnız T3/T8 sayılıyor, `kalite_gecidi.py` bu durumları çekmiyor |
| T13, T23 | 25 | aynı 25 satır | aynı: geçit ihlal/çizim kaydı yok |
| T24 | 27 | aynı 25 + brifing_1, brifing_16 | T24 `ek_denetim.py` (EK=1) sonucundan geliyor; bu iki brifingde kayıt yok |
| T3 | 1 | brifing_16 | kare izci listesinde (`POP_K`) yalnız brifing_1 var, perf ölçümü de yok |
| T28 | sütun yok | tabloda | `kapsam.py` T1–T24 üretiyor; T28 `T28_animasyon.md` (305 sayfa) ile denetlendi, alttaki "T11–T30 durumu" satırı hâlâ "denetlenmedi" diyor (eski) |

- Açılış, giriş ve ilk konuşma için eski kesitler `onay/giris_*.jpg`'de var ama kapsam tablosuna bağlı değil; bu taramada bakılmadı.
- Geçit görüntüsü hiç olmayan ekranlar (görsel olarak bu taramada görülmedi): ad ekranı, kimlik, kahraman seçimi, açılış, son sahne, haberci/mektup, ganimet habercisi, satın alma onayı, boss tanıtımı, mabet seçimi.
