# ANAYASA G9b önerisi: boyalı figür yok (N212)

**Kural (G9b):** Harita resminde yol ve plakaların yakınında insan, hayvan ya da yaratık bulunmaz; oyun birimi sanılabilecek hiçbir şey çizilmez. Hikâye nesne, iz, ışık, duman, sancak ve yalnızca uzak arka plandaki siluetlerle anlatılır.
Sabit istem cümlesi: "No people, animals or creatures anywhere near the road or plates, and nothing that could be mistaken for a game unit; tell the story with objects, traces, light, smoke, banners and silhouettes far in the background only."

**Gerekçe:** h02 (yolda yürüyen köylüler, tarlada kurtlar, ormanda meşaleli goblinler) ve h03 (yol başında haydut sırası, balista başında adamlar) resimlerinde oyuncu hareket etmeyen boyalı figürleri düşman/birim sanıyor; oyun hissi ve okunurluk bozuluyor.

**Araç kontrolü:** `araclar/harita_paket.py` istem üretiminde FORBIDDEN bölümüne cümleyi sabit yazar (`G9B`); `--zip` istemde cümle yoksa durur (assert); ön-ölüm `on_olum.i_g9b_cumle` notu. Spec metinleri (`ikincil_en`, `hikaye_en`, `odak_en`) ve `hikaye_dolgu.json` g9 öğeleri figür yerine nesne/iz/ışık/sancak/uzak siluet kullanır (s2-s5, s10, s13 tarandı). Ressam çıktısında figür kontrolü: kabulde (resim gelince) yol/plaka çevresi 1:1 bakılır.
