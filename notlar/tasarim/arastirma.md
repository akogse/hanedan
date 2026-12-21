# Destan tasarımı — araştırma eki (N137-1, 21 Ara)

`destan_tasarimi.md`deki her sistem için "neden işe yarar / nerede batar". Metin kendi cümlelerimizle özettir.
Dayanak düzeyi: [okundu] = sayfa açılıp okundu; [özet] = yalnız arama sonucu özeti görüldü (karar vermeden önce aslına bakılmalı);
[yorum] = kaynağı olmayan kendi değerlendirmemiz.

## Genel: oyuncu neden bırakıyor
- Mobil oyunlarda elde tutma çok düşük: 2025 verisinde ortanca 1. gün yaklaşık %22, 7. gün %4, 30. gün %1'in altında; kayıp en çok ilk 5–15 dakikada [özet]
  ([GameAnalytics 2026 raporu](https://gameindustrylibrary.com/documents/gameanalytics-mobile-retention-benchmarks-2026/read)).
  Sonuç [yorum]: destan sistemlerinin çoğu (fermanlar, kamp ateşi, yeminli düşman) ilerlemiş oyuncuya seslenir. İlk 15 dakikada görünen parçalar vakayiname ve armadır; önce onlar parlamalı.
- Bırakma nedenleri arasında teknik hatalar ve "parayla kazanılıyor" algısı üst sıralarda [özet]
  ([Statista anketi](https://statista.com/statistics/1483353/us-canada-reasons-to-stop-playing-a-mobile-game)). Sonuç [yorum]: yeni sistem, kusur temizliğinin önüne geçmemeli.

## 1. İki yol (Destan / Savaş)
- İşe yarar: zorluğun ve yoğunluğun sonradan değiştirilebilmesi erişilebilirlik rehberlerinde önerilir [özet]
  ([Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/intermediate/)).
- Batar [yorum]: oyunu görmeden sorulan soruya verilen cevap bilgisizdir. İki metin uzunluğu her yeni cümlenin yazım, çeviri ve ses işini ikiye katlar.
  Öneri: soru sorma; her sahnede "geç" + Ayarlar'da anahtar.

## 2. Vakayiname
- İşe yarar: Hades o anki duruma (ör. canın azalması) göre hazır olaylardan birini seçer; amaç oyuncunun oyunun kendisini izlediğini hissetmesi [okundu]
  ([Game Developer](https://www.gamedeveloper.com/design/how-supergiant-weaves-narrative-rewards-into-i-hades-i-cycle-of-perpetual-death)). Kıl payı / kusursuz / ilk sefer cümlelerimiz aynı ilke.
- İşe yarar: Darkest Dungeon'da anlatıcı oyunun kimliğinin parçası sayılıyor [özet]
  ([söyleşi](https://gamedeveloper.com/business/-i-darkest-dungeon-i-designing-for-despair-and-kicking-you-when-you-re-down)).
- Batar [yorum]: şablon cümle birkaç tekrarda şablon olduğunu belli eder; Koster'e göre örüntü çözülünce ilgi biter [özet]
  ([Koster](https://www.raphkoster.com/gaming/atof/theoryoffun.pdf)). Şu an tür başına 1–2 cümle var; yayından önce en az 4–5 olmalı.
  4–5 sn'lik yazılış sahnesi "bir bölüm daha" akışını keser: ilk dokunuşta geçilmeli, tekrar oynayışta oynamamalı.

## 3. Yemin Eden Düşman
- KARAR (N140-1): yerine yazılmış sabit rakip; "ezeli düşman" ve geçmişe bağlı "kin" direnci koddan kaldırıldı. Aşağısı karar öncesi araştırmadır.
- İşe yarar: düşmanın seni hatırlayıp davranış değiştirmesi yeni karar doğurur; Meier'in "ilginç seçim" ölçütünde duruma bağlı ödünleşim esastır [özet]
  ([GDC 2012 özeti](https://gamedeveloper.com/design/gdc-2012-sid-meier-on-how-to-see-games-as-sets-of-interesting-decisions)).
- HUKUKİ RİSK: [US10926179B2](https://patents.google.com/patent/US10926179B2/en) yürürlükte görünüyor, öngörülen bitiş 2036-08-11. 1. istem [okundu, araç özeti üzerinden] dar değil:
  oyuncu karakteri ile birinci düşman arasındaki etkileşim algılanır, buna göre ikinci bir düşmanın kayıtlı özellikleri değiştirilir ve değişiklik gösterilir. İstemde hiyerarşi şartı görünmüyor;
  belgedeki "hiyerarşi kurmuyoruz" savunması tek başına yetmeyebilir. Hukukçu görüşü şart; hukukçu değiliz.
- Not: oyunda bunun akrabası iki mekanik ZATEN var ("ezeli düşman" ve boss "kin" direnci). Soru mevcut kod için de sorulmalı.
- Batar [yorum]: direnç en sevilen kuleyi cezalandırırsa intikam değil haksızlık hissi verir. Kısmi olmalı, önceden haber verilmeli, karşı yol açık olmalı.

## 4. Fermanlar
- İşe yarar: kule savunmasının bilinen zayıflığı her seferinde aynı stratejiye dönülmesi [özet]
  ([Stardock tasarım günlüğü](https://forums.deadmansdrawgame.com/495008/siege-of-centauri-dev-journal-what-makes-a-good-tower-defense-game)); kural değiştirmek bunu kırar, yeni harita gerektirmez.
- Batar: Kingdom Rush incelemesine göre yıldız yükseltmelerini kapatan zorlu modlar oyuncuyu o yükseltmelere daha bağımlı kılıyor ve tasarımı zayıflatıyor [okundu]
  ([Game Developer](https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design)).
- Batar [yorum]: "Yarı Menzil" ve "Tek Kule" bazı haritalarda imkânsız olabilir; her ferman × bölüm benzetimle sınanmadan açılmamalı. Yalnız sayı büyüten ferman "ilginç seçim" üretmez.

## 5. Şafağa Kadar Dayan
- İşe yarar [yorum]: zirve ve son anları en çok hatırlanır; ışığın ve müziğin birlikte açılması güçlü bir zirve.
- Batar [yorum]: uzun dayanmanın sonunda yenilmek tüm süreyi boşa götürür; mobilde oturum kesilir. Ara kayıt ve 6–8 dakikayı aşmayan süre gerekir.

## 6. Kamp Ateşi
- İşe yarar: Hades'te sırası oyuncudan oyuncuya değişen, duruma tepkili karşılaşmalar tekrarı ödüllendirir [okundu] (yukarıdaki yazı).
- Batar [yorum]: Hades'in gücü çok büyük replik havuzu; 2–3 replikle ateş birkaç ziyarette tükenir. Ayrı ekran yerine zafer ekranında tek balonla başlamak daha güvenli.

## 9. Sözlü + yazılı
- İşe yarar: tüm konuşmalar için konuşanı belirten altyazı platform erişilebilirlik rehberinin beklentisi [özet]
  ([Xbox Accessibility Guideline 104](https://devdocs.xbox.com/gaming/accessibility/xbox-accessibility-guidelines/104)).
- Batar [yorum]: her yeni satır iki dilde ses dosyası demek; indirme boyutu ve güncelleme yükü büyür. Vakayiname şablonlarını seslendirmeyin.

## 10a. Hanedan arması
- İşe yarar: görünüm özelleştirmesi, yetenek özelleştirmesine göre tutumu ve harcama isteğini daha çok artırmış [özet]
  ([Rogers & Dunlow](https://sigdoc.acm.org/cdq/testing-the-difference-between-appearance-and-ability-customization/)); özelleştirme yeniden oynama isteğini beslemiş [özet]
  ([Turkay & Adinolf](https://cyberpsychology.eu/article/view/4340)). Araştırmalar avatar üzerine; armaya uyarlamak çıkarımdır.
- Batar [yorum]: arma sancakta, kapıda, mühürde, paylaşımda görünmezse seçim boşa gider. Kalkan × hayvan × renk birleşimi sanat ve deneme yükünü çarpar; 3×4×4 ile sınırlayın.

## 10b. Yaşayan kale
- İşe yarar: ilerlemeyi gösteren görsel değişim duygusal bağı derinleştiriyor ama davranışı nadiren değiştiriyor [özet]
  ([DiGRA, Baldur's Gate 3 incelemesi](https://dl.digra.org/index.php/dl/article/download/2809/2793/2852)).
- Batar [yorum]: tek başına geri dönme sebebi beklemeyin; telefonda küçük farklar görülmez; aşama görselleri indirmeyi büyütür.

## 10c. Günün Kuşatması
- İşe yarar: herkese aynı koşul + tek puanlı deneme, az içerikle günlük sebep üretir [özet]
  ([Slay the Spire Daily Climb](https://saschb2b.github.io/game-mechanics/games/slay-the-spire/daily-climb), [Spelunky wiki](https://spelunky.fandom.com/wiki/Daily_Challenge_Mode_(HD))). Ölçülmüş elde tutma etkisi bulamadık.
- Batar: istemci tarafı deneme sayacı kolay aşılır (sayfayı yenileyerek sınırsız deneme örneği [özet], [itch.io](https://itch.io/post/7637342)); sıralama tablosu hile ve haksız işaretleme şikâyeti doğurur [özet].
- Not: oyunda günlük savaş ve seri zaten var; yeni olan yalnız tek deneme + sıralama.

## 11. Gelir modeli
İlke ("para zaman kazandırır, sıralama satın almaz"):
- İşe yarar: "parayla kazanılıyor" algısı bırakma nedenlerinin başında [özet] (yukarıdaki Statista anketi).
- Batar [yorum]: "zaman" tek oyunculu ilerlemede güçtür; sıralama savaşlarında eşitleme yalnız seviyeyi değil rün, emanet, ganimet, takviye ve ikinci şansı da kapsamalı, yoksa ilke sözde kalır.

Sefer Sancağı (sezon kartı):
- İşe yarar: inceleme yorumlarında dolu içerikli, yaklaşık 10 dolarlık kart adil bulunuyor; 20 doların üstü pahalı deniyor [özet]
  ([AppFollow](https://appfollow.io/blog/what-mobile-game-players-want-monetization-insights-from-app-store-reviews), satıcı kaynağı).
- Batar: süreli kart "zorlanıyorum" şikâyeti çekiyor; oyuncular geçmiş sezonu bitirebilmeyi övüyor [özet] (aynı kaynak).
  Batar [yorum]: 30 günde bir yeni zirve görseli + 30 kademe ikonu küçük ekip için sürekli üretim borcu; kaçırılan sezon "ana gelir motorunu" boşta bırakır. 32 bölümü biten oyuncunun puan kazanacağı tekrar içeriği (fermanlar) önce hazır olmalı.

Hanedan Üyeliği (abonelik):
- İşe yarar [yorum]: düzenli gelir. Batar [yorum]: günlük verecek şeyi az oyunda iptal hızlı olur; sezon kartıyla aynı ay yan yana iki düzenli ödeme istemek ikisini de zayıflatır. Mağaza kuralları (fiyat/süre açıklığı, geri yükleme) güncel metinden kontrol edilmeli; araştırmada doğrulayamadık.

Başlangıç Paketi:
- İşe yarar [yorum]: düşük eşikli ilk ödeme. Belgedeki "5–10 kat" oranı için kaynak bulamadık; hedef değil, ölçülecek varsayım olmalı.
- Batar [yorum]: oyuncu değeri anlamadan (ilk dakikalar) gösterilirse baskı hissi verir.

Ödüllü reklam, zorla reklam yok:
- İşe yarar: inceleme yorumlarında en büyük para şikâyeti zorla reklam; isteğe bağlı olan kabul görüyor [özet] ([AppFollow](https://appfollow.io/blog/mobile-game-monetization)).
- Batar: oyunda bölüm arası reklam kodu ve "Reklamsız Krallık" ürünü ZATEN var; belgeyle çelişiyor (onay_bekleyen.md). Kaldırılırsa o ürünün vaadi boşalır. **Güncel (N141, 21 Ara):** bölüm arası reklam kaldırıldı; ürün "Habercisiz Krallık".
- Kural: Google Play aile politikası kapsamında ödüllü reklam da 5 saniyede kapatılabilir olmalı [özet] ([Play politikası](https://support.google.com/googleplay/android-developer/answer/9893335?hl=en)); hedef yaş beyanı buna göre seçilmeli.

Ligler ve sıralama:
- İşe yarar [yorum]: küçük grup (30 kişi) yetişilebilir hedef verir.
- Batar: istemci puanı güvenilmez (bkz. §10c); az oyunculu dönemde 30 kişilik lig dolmaz. Sunucu + doğrulama + gizlilik beyanı ister.

Kozmetik ve şans kutusu:
- Kural: satın alınan rastgele içerikte olasılık açıklanmalı [özet] ([Apple kuralı haberi, 2017](https://www.pcgamer.com/apple-now-requires-app-store-games-to-disclose-loot-box-odds/)). Belgenin "şans kutusu yok" tercihi en temizi.

§12 (büyüme planı):
- İşe yarar [yorum]: reklamı LTV/CPI ölçümüne bağlamak doğru sıra. Batar [yorum]: kapalı testin küçük örneklemi 30 günlük LTV'yi güvenilir vermez; %4 civarı 7. gün ortancasıyla karar için binlerce kurulum gerekir.
  "Başkasının görünümünü görüp isteme" etkisi, oyuncular birbirini görmüyorsa (sunucu yok) çalışmaz. Altın Yol'un "açılmayı bekleyen ödüller" sayacı kayıptan kaçınmaya dayanır; karanlık desen sınırında, sade tutulmalı.

## Öncelik üzerine [yorum]
Belgedeki sıra makul. İki düzeltme: arma Kamp Ateşi'nden öne alınabilir; Yemin Eden Düşman hukukçu görüşü gelene kadar beklemeli.
