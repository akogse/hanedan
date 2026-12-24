# H1 regresyon turu (n323-kold @ 499d5fbb, yerel derleme)

## SAHNE OKUMASI
Taramada oyun kodunda hata yok: 34 savas sahnesinin (1-32, Sonsuz 99, Kizil Ay 199) hicbirinde pageerror, konsol hatasi ya da oyunun HATA paneli (hataKutu) cikmadi. Kare suresi her yerde 13.3 ms tavaninda (headless, 75 Hz); en uzun kare 40 ms (bolum 14 ve 28), 100 ms ustu kare yok. Tek "kirmizi" bulgu iki arac sorunu ve bir denge notu; oyun regresyonu degil.

## Yontem
- Agac: origin/n323-kold 499d5fbb, `python kaynak/derle.py` ile ayri worktree'de derlendi (kold_wt'ye dokunulmadi, oyun koduna commit yok).
- (A) Hizli bot: `araclar/bot32.py 1..32 --sadece=1` (dengeli, sanal zaman; pageerror + HATA paneli sayilir). Bot kilidi ile, 8'erli bloklar, RAM<%75.
- (B) Gercek zamanli duman + kare: headless Chrome 932x430 @2x, her bolum 8 sn yuklenme, ~20 kule, 4 dalga, 1x ve 2x hiz, 10 sn rAF olcumu; pageerror, console error/warning, hataKutu. Betik: scratchpad/k5/h1/duman.py (bu depoda degil). Sonuc: scratchpad/k5/h1/duman_*.json.

## Sonuclar
| Tarama | Sonuc |
|---|---|
| (A) bot 1-32 | 30/32 gecti, hata 0, pageerror 0. Gecmeyenler 27 ve 31 (asagida) |
| (B) 1-32 + 99 + 199 | pageerror 0, konsol hatasi 0 (yalniz Playwright'in SW engeli uyarisi), HATA paneli bos |
| Kare | ort. 13.3-13.4 ms (1x ve 2x); p99 <= 13.8 ms; max 40 ms (b14, b28); >100 ms kare: 0 |

## Bulgular
1. **Bolum 27 (bot32 yerel tohumuyla kaybetti, 0/32): regresyon DEGIL.** Ayni agacta kol-telemetri botu tohum 0 ile 32/32 geciyor; n270-avlu agacinda 29/32. N301'de bolum 27 min 11/12 kule: marj ince, tohuma duyarli. Denge notu: 27 ve 30 (min 11 ve 9 / yuva 12) bota gore en siki bolumler.
2. **Bolum 31 dengeli botla geciyor degil (0/37):** bilinen (N301); zirhli/kisla/alan stratejileri geciyor. Denge sorusu, hata degil.
3. **Arac siniri (oyun hatasi degil):** `bot32.py` bolum 99 ve 199'u oynayamiyor (`ce[sid-1]` tanimsiz, araclar/bot32.py ilerleme dongusu ve waves okumasi, ~satir 55-60 ve 35. satir `waves`). Sonsuz ve Kizil Ay yalniz (B) duman taramasinda kosuldu, bot zaferi olculmedi.
4. **Bir kez "Target crashed":** (B)'de 99'dan hemen sonra 199'u ayni tarayicida acarken renderer coktu; 199 tek basina iki kez temiz kosuldu. RAM %76-85 donemindeydi; bellek baskisi sanisi (kok neden kanitlanmadi). Kizil Ay sahnesi canli video + ktx dokulari yukluyor; dusuk bellekli cihazda izlenmeli (H2 konusu).
5. `sw.js` derlemede degisiyor (surum damgasi) – commit edilmedi.

## Sinirlar
Headless Chrome vsync-limitli oldugundan mutlak fps dusuk cihazi temsil etmez; yalniz ani donma (uzun kare) yakalar. Ayrinti icin H2 (cihaz matrisi). Dengeli strateji disindaki bot stratejileri bu turda kosulmadi.
