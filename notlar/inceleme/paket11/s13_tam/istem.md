# 13. harita (tam) - ressam istemi (N201 akan teslim; onaydan sonra ChatGPT'ye)
Yöntem (N190/N192): resmi kurala boğmuyoruz. Kroki YALNIZ yaklaşık güzergâh ve plaka yeri; ressam kompozisyonu serbestçe boyar, VERİ RESME UYAR (`harita_baglama.py --resimden`).

## Dosyalar (sırayla)
1. `kroki_1536_arazi.png` - TASARIM KILAVUZU (sahnede ÇİZİLMEZ): kahverengi şerit = yol(lar), gri elipsler = plakalar, renkli bölgeler = arazi planı, mavi kare = ODAK sahne, YARI SAYDAM KALE = oyunun kaleyi çizeceği yer ve ölçek.
2. `kale_referans.png` - kale sprite'ı tek başına (oyun bunu resmin ÜSTÜNE çizer).
3. `stil_plaka_yol_s8t.jpg` - plaka + yol STİL referansı.
4. `atmosfer_1536.jpg` - şimdiki sahne (yalnız ışık/renk/doku referansı; kompozisyonu KOPYALAMA).
5. (isteğe bağlı) yok (bu ilk ziyaret; dönüş haritası bu resmi referans alacak).

## PROMPT (English)
> BEFORE ANYTHING ELSE, THE STORY OF THIS MAP, which the picture must tell at a glance: Thorgar's forge in the mountain valley at dusk, the day the shields are being made: the open-air forge square is the brightest place in the valley, a roaring furnace, the dwarf's great anvil with sparks flying, new round shields stacked in rows and a ram-headed battering ram on its cart waiting beside them. Beyond the forge the valley is cold and blue; a cold pale mist and a few faint violet lights hang far at the dark edge of the valley, a faint fear in the gathering dark (no figures).
>
> This castle is drawn by the game on top of the painting: do NOT paint any castle there; paint calm ground under its footprint; the road must arrive from the lower-left exactly at the foot of the castle's stone bridge, in the direction of the bridge.
>
> The castle that the game draws here IS this place's own stronghold (for this map: Ram and Shield). Do not paint another castle or keep; paint what surrounds it: its outer walls, the ground before its gate, the foot of its stone bridge and the courtyard, so that the castle sits naturally inside the painting.
>
> I attached a design guide (image 1), the castle reference (image 2), a style reference for the stone-ringed tower plates and the road (image 3) and an atmosphere reference (image 4). The guide shows only the APPROXIMATE route of the road and the APPROXIMATE places of the gray plates: paint a natural, beautiful landscape in the spirit of the guide, you may shift things by a hand's width if the painting needs it; do NOT copy the guide's colours or shapes literally, do not draw its flat shapes, and do not draw the translucent castle. The road must be a continuous, clearly readable, medium-tone track with gentle curves: ONE road arm enters from outside the picture at the UPPER-LEFT corner, runs east along a high terrace, turns south down a field boundary, runs east along the middle terrace, turns south again, runs east along the bottom meadow, turns north and climbs to the courtyard on the upper right; every turn is a rounded right angle; no junctions, no forks, no crossings. It never goes under, behind or through anything: no tunnels, no arches, no tree crowns over the road.
>
> FOCAL SCENE (largest, brightest, readable at first glance): THORGAR'S OPEN-AIR FORGE SQUARE in the upper middle (above the road): a roaring orange furnace and a great anvil with flying sparks, rows of newly forged round shields stacked beside it and a ram-headed battering ram on a cart, the warmest, brightest thing in the picture. It must be the brightest, largest readable thing in the picture. Everything else is a little darker so the eye lands here.
>
> SECONDARY (2-3 story elements, each large enough to read, no confetti): (i) THE SMITH HUTS in the left: two small timber huts with glowing windows, a quench barrel and tools, smoke from a chimney. (ii) PALE MIST AND FAINT VIOLET LIGHTS far at the dark edge of the valley (light and mist only, no figures, no robes). (iii) THE MOUNTAIN WATERFALL AND STREAM in the far upper-left corner feeding the forge, with a stone-lined millrace. Fences only where they mean something (a fence beside the road everywhere is forbidden).
>
> TERRAIN: a mountain valley where the dwarf-smith Thorgar has set up his forge: dark pine forest and rock fill the top edge and the bottom edge, a thin waterfall and stream in the far upper-left corner; in the upper middle, above the road, stands the forge square (a stone-walled yard with a roaring furnace, an anvil, stacked round shields and a ram-headed battering ram on a cart), and in the left a few timber smith huts; the road enters at the UPPER-LEFT corner high in the valley, runs east along a terrace, turns south down a field boundary, runs east along the middle terrace, turns south again and runs east along the lower meadow, then turns north and climbs to the castle courtyard on the upper right: right-angled terrace and field-edge turns, all rounded, ONE continuous road, no junctions, no crossings; the open meadow inside the turns and beside the road is calm ground where the tower plates go. Upper right: the castle's rise and courtyard; the road arrives at it from the lower left. dusk with the forge glowing orange, cool blue mountain shadows
>
> LIGHT AND PERSPECTIVE: Warm orange forge light mixed with a low cool dusk light from the UPPER LEFT, short soft shadows falling to the lower right (the same as the castle sprite). 3/4 top-down view like the plates in image 3. Scale: a cart is about 1.3 times the length of a human, a banner pole about 1.5 times a human height; the goblin < human < cart order must hold. Objects on or beside the road must be low (no tall trees, poles or banners standing on the road or on the plates).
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
Koç ve Kalkan: akşam, vadide Thorgar'ın ocağı. Odak: açık hava ocak meydanı (gürleyen ocak, örs, kalkan istifi, koçbaşı arabası; üst orta). İkincil: ışıklı demirci kulübeleri, yol kenarında hayalet ve büyücü cüppeleri, şelale. Yol sol üst köşeden girer, vadinin teraslarında yuvarlak dik dönüşlerle basamak basamak iner, alt çayırdan sağ alttaki kaleye sol alttan varır. Kale = vadi ocağının karakol kalesi (G10).

## Kabul (resim gelince)
- `harita_baglama.py --resimden` (yol ekseni + plakalar resimden), G8 + yapılabilirlik 8 madde + bot (bot32 <bölüm> --hepsi --sadece=1,3,5,7 --yol dosya --yuva dosya), oyun içi kareler.
- G8 tutmazsa YALNIZ o madde için kısa düzeltme istemi.
