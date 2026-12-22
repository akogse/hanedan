# ANAYASA G9b önerisi: boyalı figür yok (N212)

**Kural (G9b):** Harita resminde yol ve plakaların yakınında insan, hayvan ya da yaratık bulunmaz; oyun birimi sanılabilecek hiçbir şey çizilmez. Hikâye nesne, iz, ışık, duman, sancak ve yalnızca uzak arka plandaki siluetlerle anlatılır.
Sabit istem cümlesi: "No people, animals or creatures anywhere near the road or plates, and nothing that could be mistaken for a game unit; tell the story with objects, traces, light, smoke, banners and silhouettes far in the background only."

**Gerekçe:** h02 (yolda yürüyen köylüler, tarlada kurtlar, ormanda meşaleli goblinler) ve h03 (yol başında haydut sırası, balista başında adamlar) resimlerinde oyuncu hareket etmeyen boyalı figürleri düşman/birim sanıyor; oyun hissi ve okunurluk bozuluyor.

**Araç kontrolü:** `araclar/harita_paket.py` istem üretiminde FORBIDDEN bölümüne cümleyi sabit yazar (`G9B`); `--zip` istemde cümle yoksa durur (assert); ön-ölüm `on_olum.i_g9b_cumle` notu. Spec metinleri (`ikincil_en`, `hikaye_en`, `odak_en`) ve `hikaye_dolgu.json` g9 öğeleri figür yerine nesne/iz/ışık/sancak/uzak siluet kullanır (s2-s5, s10, s13 tarandı). Ressam çıktısında figür kontrolü: kabulde (resim gelince) yol/plaka çevresi 1:1 bakılır.

## G9c giriş kenara (N214)
**Kural (G9c):** Her giriş yolu resmin kenarına değer (tuval kenarı: x=0 / x=1536 ya da y=0 / y=1024; 21:9 tuvalde yan şerit dahil); yol tarlanın ortasında başlamaz (19,5:9 / 21:9 görüşte yolun başı ekranda görünür, canavar boşluktan doğar).
Sabit istem cümlesi: "Each road enters from the very edge of the picture (it must touch the image border); it does not start in the middle of a field."
**Araç:** `harita_paket.py`: kılavuzda yol kenara dek uzar (`uzat()`, yan şeritte de çizilir; yol dosyalarına ve G8a/G8e ölçümüne uzamış yol girer, yuva yerleştirme uzamamış yolla yapılır: plaka düzeni bozulmaz); ön-ölüm `on_olum.j_giris_kenar_px/_tamam` (uç kenara <= 8 px, değilse ihlal); `--zip` istemde cümle yoksa ya da j tutmuyorsa durur (assert).
**Verilmiş ZIP'ler (dokunulmadı):** s2, s3, s10, s13 tam: kılavuzda yol orta bandın kenarında bitiyordu = tuval kenarından ~155 px (x=%10) kısa; ham spec yol başı (x=-100) de kenardan ~100 px kısa.
