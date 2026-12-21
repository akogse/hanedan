# Sanat yönetimi — "basılı kâğıt değil, yaşayan dünya" (inceleyen, 22 Ara 00:50)

Kullanıcının iki gözleminden (A4 baskı hissi; resimler yapıştırılmış gibi) çıkan kök: arayüz DÜNYAYA AİT DEĞİL, dünyanın üstüne yapıştırılmış. Aşağıdakiler inceleyenin bunun üzerine kurduğu ilkeler; her biri N155 ile uygulanır, görseller GÖRSEL olarak istenir (kodla çizim yok).

1. **Malzeme bağlama göre değişir (tek mavi-altın kutu şablonu biter).** Brifing: savaş çadırında ahşap masa üstünde parşömen harita, mum, pusula. Zafer: savaş alanının üstünde açılan sancaklar ve gün ışığı. Mağaza/Hazine: kadife ve sandık. Kahraman: taş kemerli portre galerisi. Ayarlar/duraklat: sade deri cilt. Ortak dil (altın kabartma, safir) aksanda kalır, zemin malzemesi değişir.
2. **Tek ışık, her yerde.** Sol üstten sıcak ışık; panel içleri düz lacivert dolgu değil, ışığın vurduğu yer açık, köşeler koyu (ışıklı doku görseli). Figürlerin üstünde aynı yönden kenar ışığı.
3. **Yapıştırılmış figür yok.** Zafer ekranındaki Aldric boşlukta duruyor: ayağının altında zemin/gölge yok, sahnenin ışığını almıyor. Her figür bir zemine basar (gölge görseli), kenar ışığı sahneyle uyumlu, resim kenarları çerçeveye gömülür (rödaj).
4. **Harita düğümleri dünyaya oturur.** Bölüm madalyonları tablonun üstüne yapışmış çıkartma gibi: hepsi aynı boy, gölgesiz. Toprağa dikilmiş sancak/kazık üstünde, altında gölge, uzaktakiler hafif küçük; sıradaki bölümde canlı meşale.
5. **Süs hiyerarşisi.** Her şey aynı ağırlıkta süslü olunca hiçbir şey öne çıkmıyor. Birincil öğe (ana düğme, başlık) en süslü; ikincil sade çerçeve; bilgi satırları süssüz. Üç seviye, tablo `araclar/yazi_rolleri.json` yanında `susleme_seviyeleri.json`.
6. **Durağan ekran yok.** Her ekranda en az bir küçük canlı ayrıntı: dalgalanan sancak, titreyen mum, süzülen toz, yıldızlarda parıltı, sikkelerde ışık geçişi. Abartısız; gözü yormaz, ekranın "nefes aldığını" hissettirir.
7. **Geçişler hikâye anlatır.** Savaştan zafere düz kesme değil: kamera kaleye yaklaşır, sancak açılır, ekran onun içinden kurulur. Haritadan brifinge: düğüme yakınlaşma, parşömen açılır.
8. **Ses malzemeyle uyumlu.** Parşömen açılınca kâğıt, mağaza sandığında menteşe ve sikke, ayarlarda deri. (ElevenLabs akışı.)

Ölçüt (bağımsız göz profiline eklenecek): "Bu ekran oyunun dünyasının içinde mi, yoksa dünyanın üstüne konmuş bir form mu?" — ikincisiyse KIRMIZI.

9. **Çapa değil, kompozisyon (kullanıcı, 22 Ara 00:54).** "Bunu sağa sabitledim, şunu sola, bunu bunun içine" mantığı A4 baskıyı üretir. Her öğe kendi içinde ayrı değerlendirilir: o öğenin İÇİNE gelen ve YANINA gelen her şeyle ilişkisi tek tek düşünülür — boşluk, hiza, görsel ağırlık, hangisi önde, hangisi ona eşlik ediyor, aralarında nefes var mı. Bileşen sistemi parçaların dilini verir (plaka, yazı rolü, süs seviyesi); yerleşimi ise her öğe grubu için ayrı ayrı kurulan kompozisyon belirler. Örnek: kahraman kartı = portre + ad + unvan + yıldız + düğme; bu beşlinin kendi içindeki dengesi ayrı, kartın pencere içindeki yeri ayrı, kartlar arası ilişki ayrı değerlendirilir. Ölçüt: her öğe grubunun 1:1 kırpığına bakan göz "bu grup kendi başına bir bütün mü, parçalar birbirine ait mi?" sorusunu cevaplar.

10. **İlke 9'un eksikleri (inceleyen tamamlaması).** Öğeleri tek tek kusursuz yapmak tek başına yetmez; dört şey eklenir:
   a. **Önce bütün, sonra parça, sonra yine bütün.** Her ekranın TEK odak noktası ve bir göz yolu vardır (göz önce nereye düşer, sonra nereye akar, en son neyi görür). Gruplar bu yola göre dizilir; bütün gruplar tek tek güzel ama ekranda odak yoksa ekran başarısızdır. Kontrol: ekranı bulanıklaştırınca (gözü kısınca) hâlâ ana öğe ve göz yolu okunuyor mu.
   b. **Oyuncunun amacı ve başparmak.** Ekran oyuncunun orada vereceği karar için vardır. Ana eylem en görünür ve başparmağın yattığı yerde olur (yatay telefonda alt köşeler); tehlikeli eylem (ilerlemeyi sıfırla, satın al) kazara basılamayacak yerde.
   c. **Her durumda kompozisyon.** Bir grup tek bir anda değil bütün hâllerinde denge kurmalı: boş/dolu, 1 öğe/10 öğe, kısa TR / uzun EN metin, 9 ile 9.999.999 arası sayılar, kilitli/açık, açılış animasyonunun ortası. Yalnız tek bir ekran görüntüsünde güzel olan kompozisyon A4 baskının hareketli hâlidir.
   d. **Her ekran oranında.** iPhone 19,5:9 (çentik, güvenli alan) ile 16:9 Android aynı kompozisyonu farklı genişlikte taşır; boşluk esner, öğe ilişkisi bozulmaz.
