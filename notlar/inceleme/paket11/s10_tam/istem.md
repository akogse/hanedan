# 10. harita (tam) - ressam istemi (N201 akan teslim; onaydan sonra ChatGPT'ye)
Yöntem (N190/N192): resmi kurala boğmuyoruz. Kroki YALNIZ yaklaşık güzergâh ve plaka yeri; ressam kompozisyonu serbestçe boyar, VERİ RESME UYAR (`harita_baglama.py --resimden`).

## Dosyalar (sırayla)
1. `kroki_1536_arazi.png` - TASARIM KILAVUZU (sahnede ÇİZİLMEZ): kahverengi şerit = yol(lar), gri elipsler = plakalar, renkli bölgeler = arazi planı, mavi kare = ODAK sahne, YARI SAYDAM KALE = oyunun kaleyi çizeceği yer ve ölçek.
2. `kale_referans.png` - kale sprite'ı tek başına (oyun bunu resmin ÜSTÜNE çizer).
3. `stil_plaka_yol_s8t.jpg` - plaka + yol STİL referansı.
4. `atmosfer_1536.jpg` - şimdiki sahne (yalnız ışık/renk/doku referansı; kompozisyonu KOPYALAMA).
5. (isteğe bağlı) yok (bu ilk ziyaret; dönüş haritası bu resmi referans alacak).

## PROMPT (English)
> BEFORE ANYTHING ELSE, THE STORY OF THIS MAP, which the picture must tell at a glance: The valley of the Stone Sentinels at autumn dusk, just before the statues wake: the temple's winged gargoyle sentinels still stand on their plinths among broken pillars and fallen leaves, every plinth marked with a small violet skull seal; the colossal head of a giant statue lies half-buried above the road, a last amber shaft of light on it. The fire imps' scorch marks blacken the old flagstones near the road; the battle will lift the statues into the sky.
>
> This castle is drawn by the game on top of the painting: do NOT paint any castle there; paint calm ground under its footprint; the road must arrive from the lower-left exactly at the foot of the castle's stone bridge, in the direction of the bridge.
>
> The castle that the game draws here IS this place's own stronghold (for this map: Stone Sentinels). Do not paint another castle or keep; paint what surrounds it: its outer walls, the ground before its gate, the foot of its stone bridge and the courtyard, so that the castle sits naturally inside the painting.
>
> I attached a design guide (image 1), the castle reference (image 2), a style reference for the stone-ringed tower plates and the road (image 3) and an atmosphere reference (image 4). The guide shows only the APPROXIMATE route of the road and the APPROXIMATE places of the gray plates: paint a natural, beautiful landscape in the spirit of the guide, you may shift things by a hand's width if the painting needs it; do NOT copy the guide's colours or shapes literally, do not draw its flat shapes, and do not draw the translucent castle. The road must be a continuous, clearly readable, medium-tone track with gentle curves: ONE road arm enters from outside the picture at the LEFT edge (middle height), sweeps in one wide soft S through the valley floor (down to the lower left, up to a ridge in the upper middle, down to the lower right) and rises to the courtyard on the upper right; no junctions, no forks, no crossings. It never goes under, behind or through anything: no tunnels, no arches, no tree crowns over the road.
>
> FOCAL SCENE (largest, brightest, readable at first glance): the COLOSSAL FALLEN GIANT HEAD half-buried in the earth in the upper right (above the castle road), mossy and cracked, with a ruined stone temple porch and a winged gargoyle on a plinth beside it, one amber shaft of dusk light on the face. It must be the brightest, largest readable thing in the picture. Everything else is a little darker so the eye lands here.
>
> SECONDARY (2-3 story elements, each large enough to read, no confetti): (i) THE STONE SENTINELS: two winged gargoyle statues on tall plinths among broken pillars (one by the first slope, one by the lower bend), each plinth bearing a small violet skull seal. (ii) FIRE IMP SCORCH MARKS: blackened flagstones and ember-red cracks beside the road, a few ashen leaves. (iii) FALLEN LEAVES AND BROKEN COLUMNS: drifts of autumn leaves over a cracked temple pavement with a faded compass-rose carving. Fences only where they mean something (a fence beside the road everywhere is forbidden).
>
> TERRAIN: an old stone-ruin valley of the forgotten giants and the temple of the Stone Sentinels: dark forest fills the top edge and the bottom edge; weathered winged gargoyle statues stand on tall plinths among broken pillars on the open valley floor; in the upper right, above the castle road, lies the colossal fallen head of a giant statue half-buried in the earth (calm ground around it, plates avoid it); in the low centre a huge footprint hollow. The road enters at the left edge at middle height and runs through the valley floor in one wide soft S: down to the low ground at the lower left, up the long slope to a ridge in the upper middle, down again to the low ground at the lower right and up the last rise to the castle courtyard: ONE continuous road, no junctions, no crossings; the open ground in the road's bends is calm ground where the tower plates go. Right third: the castle's rise and courtyard. autumn dusk, low amber light through trees
>
> LIGHT AND PERSPECTIVE: One low amber dusk light from the UPPER LEFT, long soft shadows falling to the lower right (the same as the castle sprite). 3/4 top-down view like the plates in image 3. Scale: a cart is about 1.3 times the length of a human, a banner pole about 1.5 times a human height; the goblin < human < cart order must hold. Objects on or beside the road must be low (no tall trees, poles or banners standing on the road or on the plates).
>
> READABILITY: the road must be a mid-tone with at least 3:1 contrast against the dark units that walk on it, and the plates at least 3:1 against the ground. No pure black or white blocks. Keep the top 8% and bottom 12% calmer (interface bars), nothing important there; keep important details (road, plates) out of the outer 8% strip at the left and right edges.
>
> FORBIDDEN: blood, corpses, wounded people, gore (13+); no red banners (the kingdom is BLUE and GOLD); no text, logos, extra roads, extra buildings; No people, animals or creatures anywhere near the road or plates, and nothing that could be mistaken for a game unit; tell the story with objects, traces, light, smoke, banners and silhouettes far in the background only. do not paint the gray plate ellipses literally, paint 12 stone-ringed tower plates in the style of image 3 near those places, each beside the road at junctions and bends, never on the road, exactly 12 of them.
>
> CASTLE TINT: the castle will be tinted by the game only if the scene needs it; do not paint it.
>
> CANVAS: the picture is a 21:9 field of view painted on a 3:2 canvas. Keep road and plates inside the central area; let the landscape continue to the left and right edges. The two diagonally hatched side strips of the guide (about 10% of the width at each side) mean: the landscape simply continues there (same ground, forest, water, rock as the neighbouring terrain), with NO road, NO plates, NO castle, NO focal scene and no text in them; do not paint the hatching. The road enters exactly at the left edge of the central area; the castle stands inside the central area.
>
> Output: one PNG, 3:2 (1536x1024 composition or larger 3:2), full bleed, uncompressed.

## İstem (Türkçe özet)
Taş Bekçiler: sonbahar alacakaranlığı, mabet kalıntısı. Odak: yarı gömülü dev heykel başı (üst sağ, kehribar ışık huzmesi) ve yanında tapınak sundurması. İkincil: kaidelerinde mor kafatası mührü olan kanatlı taş bekçiler, ateş iblisi izleri, yapraklı kırık kaldırım. Yol soldan üstten girer, vadi yamacından alta iner, ortada yükselir, kaleye iner. Kale = Taş Bekçiler mabedinin karakol kalesi (G10).

## Kabul (resim gelince)
- `harita_baglama.py --resimden` (yol ekseni + plakalar resimden), G8 + yapılabilirlik 8 madde + bot (bot32 <bölüm> --hepsi --sadece=1,3,5,7 --yol dosya --yuva dosya), oyun içi kareler.
- G8 tutmazsa YALNIZ o madde için kısa düzeltme istemi.
