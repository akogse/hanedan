# Bekleyen işler (7 Aralık 2026, 03:00) — kota sonrası buradan devam

Yol haritası (Whiteboard): https://claude.ai/artifact/VhP2DuSAih3WNgiZGAkK5m
Her iş `araclar/TESLIM_KONTROLU.md` ile teslim edilir. Kullanıcı "asla durma, bitene kadar" dedi.

## Durum (7 Aralık sabah) — kaynakta hazır, YAYINLANMADI (kalibrasyon bitince hepsi birden)
- Okçu %25, Ejder Ocağı %20 + alan daraldı; dalga üreteci v2 (rol/kalıp, 2. çağda ölü 1. çağ düşmanları, can çarpanı ≤2.4, fazla bütçe ağır birliğe, k ile altın artmaz: grup 'altin')
- Yıldız 3+Kahramanca+Demir, Demir yasakları, Kahramanca ganimet; kahraman uzmanlıkları (KAHRAMAN_UZMAN, heroKule, kuleBedel)
- Brifing: bolumTehdit + önerilen kahraman halkası/satırı; yenilgi raporu; teselli hazinesi
- Kamera tam harita + kenar karartma; kale darbe efekti; Simyacı 1 kayma; konuşma yalnız ilk deneme
- Öğretici metinleri kısaldı; harita rehberi her zafer 1 sistem (z1..z7)
- gizlilik.html (ILETISIM_EPOSTASI kullanıcıdan)
- Kalibrasyon: /tmp/tst/kal.py (STRAT=dengeli), sonuç kal7_*.json → araclar/denge_k.json yaz, sefer_dalga.py çalıştır, uzmanla tüm bölümleri doğrula
- Sonra: UI kalite turu (KALITE_STANDARDI) ekran ekran: Kahraman kartları (yazı kutuda küçülüyor), Geliştir, Şan Salonu 4 sekme, Çanta, Hazinedar, Karşı Saldırı, Brifing, sonuç ekranı, kule bilgi kartı

## Aşama 1 · Oyun dengesi (şimdi)
1. [sürüyor] Test oyuncusu: /tmp/tst (kayboldu ise yeniden yaz) — tarayıcıda Battle başlat, g.loop durdur,
   g.scene.render/renderer pre/postRender boşa, g.step(t,50) ile hızlı ilerlet; b.ikinciSans=true; duraklamayı aç.
   Kule kurma: b.build(spot,tür), yükseltme: b.gold-=oe[t].levels[lv].cost; tower.upgrade(); dal: takeBranch.
   Büyü: b.castSpell(i,x,y), b.spellUnlocked(i), b.hero.spellCd. Stratejiler: tek tür / dengeli / karşıtlık bilen.
   Çıktı: bölüm × strateji × kahraman → kazandı mı, kale %, takıldığı dalga, sızan düşman türleri.
2. Yıldız: 3 sefer (zafer, %60 kale, kusursuz) + Kahramanca + Demir = 5; Taç Puanı; 2. çağ kapısı 40→30.
   Şu an ba() kale canına göre 1–5 veriyor; bestStars ve göçü (eski kayıtlar) dikkat.
3. Dalgalar düşman karşıtlığına göre + duvar bölümleri 8·16·24·32 (ilk deneme ~%30–40).
4. Yenilgi raporu (istatistik + tüyo) + kayıpta kısmi ödül.
5. Kahraman–kule uyumları, brifingde tehdit rozetleri.
6. Öğretim akışı: tanıt → ipucusuz sına → birleştir → duvar.
## Aşama 2 · Tutundurma: günlük görevler, Saatli Akın, Haftalık Sefer, mini oyunlar, bildirimler.
## Aşama 3 · Mağaza: Capacitor, bulut derleme, satın alma, reklam+izin, ölçüm, gizlilik, performans.
- Hazır: package.json, capacitor.config.json, araclar/www_hazirla.js, .github/workflows/android.yml (elle başlatılan hata ayıklama APK). npm bu ortamda kapalı: kurulum GitHub Actions'ta.
- BOYUT: assets 277 MB + ses/canli/acilis ~41 MB = ~320 MB. Google Play taban modülü 200 MB sınırı → ya Play Asset Delivery ya da çekirdek paket + geri kalanı ilk açılışta CDN'den (GitHub Pages CORS açık) indirip önbelleğe alma. WebP kalitesini 88→78 düşürmek ~%30 kazandırır; önce ölç.
- İmzalama anahtarı ve App Store Connect API anahtarı GitHub secrets'a kullanıcı ekler (gh oturumu yok).
- Etkinlikler (Demirci Örsü, Okçu Talimi, Hazine Mahzeni) kodda hazır; mini_ors_arka görseli gelene kadar alt çubukta gizli. Haftalık Sefer ve Akın: görseller gelince (rozet_haftalik, rozet_akin) — gunluk kural altyapısı this.kural olarak ayrılmalı.
## Aşama 4 · Test ve yayın.
## Eski: ahenk turu 2 (Rünler, Hazinedar, öğretici kartları, bildirimler); ganimet dengesi; zafer kartı görsel testi.
## Kullanıcıdan: hesaplar (Apple/Google), 12 test kişisi, whiteboard'daki kararlar; telefonda kule boyu, katılım penceresi, ortam sesi.

## 7 Aralık – denge bulguları
- BÜYÜK HATA bulundu ve düzeltildi: 10, 12, 14, 15, 16. haritalarda yan yollar haritanın ortasında bitiyordu; o yoldan gelen düşman yolun ortasında "kaleye ulaştı" sayılıyordu (2. çağdaki açıklanamayan zorluk ve 0.1–0.3 k değerleri bundandı). yolBirlestir() yan yolu katıldığı yerden ana yola bağlar.
- Üretici: destek tavanı (ölü büyücü 5, şaman 8), 2. çağda ateş iblisi 45 / kurt 60 tavanı (fazlası ağır birliğe), 2. çağ hızlılara seçkin yok, 'tek' dalgada 1. çağ ve tavanlı türler yok, ilk dalgalar 2. çağda yumuşak rampa, k dalga ilerledikçe devreye girer.
- Kalibrasyon artık önerilen kahramanla ('oner') yapılıyor; 2. çağ baştan kalibre ediliyor (/tmp/tst/kalH_*.log).

## 7 Aralık (öğleden sonra) – görsel bekleyenler
- İLK PAKET (üretimde): 49 kalesiz harita şeridi (kirpik/*_sag.jpg, sağ %30) + kale_buyuk_gece/kis/firtina/hasar.
  Gelince: her şeridi asıl haritanın sağ %30'una, yalnız kale bölgesinden (x>~%84) yumuşak geçişle dik; yuvalar asıldan kalsın.
  Sonra savaşta kale_buyuk sprite: kapı yolun ucuna (origin ~0.30,0.78), havaya göre sürüm, can <%66 hasar_hafif, <%33 hasar; kaleYangin odakları sprite kulelerine; castleInBg=false.
- İKİNCİ PAKET: kale_buyuk_hasar_hafif, ikon_etkinlik (kod hazır), magaza_kapak, ana_sahne/ana_on/ana_sis/ana_kuzgun/ikon_dil/ana_kurdele/logo_seffaf (ana ekran kodu hazır, eksikte yükleme resmine düşer).
- Ana ekran yapıldı (Opening.anaSahne/anaBilgi). Yeni görseller zt'ye eklenmeli (assets/*.webp).
- YAPILDI (yayında 007fde6): kalesiz haritalar birleştirildi (yedekler /tmp/harita_yedek), kale_buyuk + gece/kis/firtina/hasar; canlı harita maskelerinde kale bölgesi kapatıldı; 8 yeni başarım (simgeler gelince otomatik), başarım sayfalama.
- Bekleyen görseller: Ikinci_Paket_Birlesik (22 görsel). Gelince: assets'e webp, zt'ye ekle (kale_buyuk_hasar_hafif, ikon_etkinlik, ana_*, ikon_dil, logo_seffaf, basarim_*, elmas_paket_1..4 → mağaza paket kartına bağla).
- Kızıl Ay haritası (harita_kizilay_tam) hâlâ boyalı kaleli; kod orada eski kaleyi kullanıyor.
- YAPILDI: Videolar_Dosya2 işlendi — 7 canlı harita (12,13,14,15,16,99,kızılay; maske hareketten otomatik), 16 kule animasyonu, Kızıl Ay Habercisi (görsel, portre, 4 animasyon). Bekleyen: Videolar_Dosya1 (8 harita, asker/şövalye 8, kartal 8, kışla berserk 1). Asker animasyonu için Mt sınıfına sayfa desteği eklenecek.

## ÖNCELİK SIRASI (7 Aralık 15:45 güncel)
1. Arayüz kalite turu (ŞİMDİ): /tmp/tst/ui_etk.py ile ekranları çek, KALITE_STANDARDI'na göre düzelt (Geliştir, Şan Salonu, Çanta, Hazinedar, Tac Ağacı, Ayarlar, kule bilgi kartı, brifing, Karşı Saldırı).
2. Uzman taraması devam (ELESTIRI.md).
3. Son_Paket gelince: 21 kahraman animasyonu (sarya/velmora/thorgar × bekle,yuru,yuru_arka,saldiri,yetenek,olum,kalk → video_sprite.py, kahraman_<h>_<a> et girdileri, Aldric'inkiyle aynı biçim) + 9 kule atışı (mermi_ok/buz görsel, mermi_*_dongu ve vurus_* → efekt_siyah.py, Me sınıfına bağla).
4. Mağaza kabuğu, satın alma/reklam, mağaza sayfası.

## 7 Aralık akşam – test eleştirileri (16 madde) kod tarafı bitti
Bekleyen görsel paketi: /tmp/Test_Elestirileri_Paketi.zip (21 görsel + 48 video). Gelince bağlanacaklar:
- kale_zemin(_kis) → kalenin altına (kaleSprite kurulumunda, F noktası), kule_zemin(_kis) → Ss.zeminKur zaten okur
- bar_* → drawBars (şu an grafikle çiziliyor)
- yol_iz_parlak/sonuk, dugum_kilitli, dugum_simdiki_isik → Map.ilerlemeYolu / stageNode
- ikon_onur → alt menü Şeref Salonu
- dusman_*_yuru_arka/_on → video_sprite.py ile sayfa; Ws.update dikYon kodu hazır (Q kontrolü)
- asker_milis / asker_agir_piyade / asker_berserker (+_bekle/_yuru/_saldiri/_olum) → askerDuzen hazır; xt boyut girdisi ekle
- efx_kale_darbe, efx_insa_dokunma, efx_insa_secili, efx_kule_yangin, efx_harita_sonraki → efekt_siyah.py; efx_kule_duman → video_sprite.py

## Derinlikli harita (deneme 1–4) – /tmp/Derin_Haritalar_Deneme.zip gönderildi
Şablon: 1536x1024, çekirdek 900x506 @ (318,330). Gelince:
- genis görseli yükselt; çekirdeğin yerine orijinal harita_stageN_tam'ı 40px yumuşak kenarla yapıştır (bozulma olmasın)
- dünya: çekirdek 2304 geniş → genişlik 2304*1536/900, yükseklik 1296*1024/506; çekirdek ofseti (318/900*2304, 330/506*1296)
  → bütün yol/yuva/kale koordinatlarına ofset ekle YA DA görseli negatif ofsetle çiz (tercih: görsel -ofset'te, koordinat aynı)
- kamera: oyun alanı üst menü (~110px) ile alt menü (~190px) arasına sığacak min zoom; sınırlar genişletilmiş dünyaya
- ayna bantları kaldır; canlı video genis.mp4 (3:2) → maske yeniden üret
- ön plan: on_orman_sol/sag/ust/alt kamera kaymasının 1.25 katı paralaks, sallanma (shader yok, hafif açı/ölçek tween)
- bulut_golgesi kayan karo (MULTIPLY), sis_seridi 2 kat farklı hızda, isik_huzmesi ADD nabız
