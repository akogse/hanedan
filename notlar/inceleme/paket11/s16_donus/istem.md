# 16. harita (donus) - ressam istemi (N201 akan teslim; onaydan sonra ChatGPT'ye)
Yöntem (N190/N192): resmi kurala boğmuyoruz. Kroki YALNIZ yaklaşık güzergâh ve plaka yeri; ressam kompozisyonu serbestçe boyar, VERİ RESME UYAR (`harita_baglama.py --resimden`).

## Dosyalar (sırayla)
1. `kroki_1536_arazi.png` - TASARIM KILAVUZU (sahnede ÇİZİLMEZ): kahverengi şerit = yol(lar), gri elipsler = plakalar, renkli bölgeler = arazi planı, mavi kare = ODAK sahne, YARI SAYDAM KALE = oyunun kaleyi çizeceği yer ve ölçek.
2. `kale_referans.png` - kale sprite'ı tek başına (oyun bunu resmin ÜSTÜNE çizer).
3. `stil_plaka_yol_s8t.jpg` - plaka + yol STİL referansı.
4. `atmosfer_1536.jpg` - şimdiki sahne (yalnız ışık/renk/doku referansı; kompozisyonu KOPYALAMA).
5. (isteğe bağlı) aynı yerin ONAYLI ilk ziyaret resmi: aynı arazi, yalnız mevsim/zaman/olay değişir.

## PROMPT (English)
> BEFORE ANYTHING ELSE, THE STORY OF THIS MAP, which the picture must tell at a glance: The same plateau in the final battle: the Bone Forest under a violent storm. The Bone King sits on the Bone Throne at last, a tall crowned skeleton lit by purple lightning, and the Bone Giant Elder, a mountain of bone, rises behind the throne; the gate giants have crumbled and the ribcage forest crackles with violet fire. Skeletons spill out as the Elder is wounded. This time the dead do not only march up the ash road: a second column pours out of the dense bone forest at the upper left and winds along the ridge to join the road at the top of the plateau.
>
> This castle is drawn by the game on top of the painting: do NOT paint any castle there; paint calm ground under its footprint; the road must arrive from the lower-left exactly at the foot of the castle's stone bridge, in the direction of the bridge.
>
> The castle that the game draws here IS this place's own stronghold (for this map: Bone Forest). Do not paint another castle or keep; paint what surrounds it: its outer walls, the ground before its gate, the foot of its stone bridge and the courtyard, so that the castle sits naturally inside the painting.
>
> I attached a design guide (image 1), the castle reference (image 2), a style reference for the stone-ringed tower plates and the road (image 3) and an atmosphere reference (image 4). The guide shows only the APPROXIMATE route of the road and the APPROXIMATE places of the gray plates: paint a natural, beautiful landscape in the spirit of the guide, you may shift things by a hand's width if the painting needs it; do NOT copy the guide's colours or shapes literally, do not draw its flat shapes, and do not draw the translucent castle. The road must be a continuous, clearly readable, medium-tone track with gentle curves: ONE road arm enters from outside the picture at the LEFT edge (middle height), runs east and climbs in a long soft arc up the left slope to the upper middle, runs east along the top of the plateau, comes down the right-centre in a long soft curve and runs east along the bottom to the courtyard on the right; no junctions, no forks, no crossings. It never goes under, behind or through anything: no tunnels, no arches, no tree crowns over the road.
>
> FOCAL SCENE (largest, brightest, readable at first glance): the BONE KING SEATED on the Bone Throne (upper right) with the looming Bone Giant Elder behind it, a purple lightning bolt striking the throne's crown, violet fire roaring in the braziers. It must be the brightest, largest readable thing in the picture. Everything else is a little darker so the eye lands here.
>
> SECONDARY (2-3 story elements, each large enough to read, no confetti): (i) THE CRUMBLED GATE GIANTS: two huge collapsed bone-giant ruins at the lower left, skeletons still climbing out of their ribs. (ii) THE SECOND DEAD COLUMN pouring out of the dense bone forest at the upper left and along the ridge: a thin winding line of skeletons with violet torches (the new road arm). (iii) THE STORM: purple lightning forking over the bone ribs and thorn arches, ash whipping sideways, ghost wisps; the old grey banners torn in the wind. Fences only where they mean something (a fence beside the road everywhere is forbidden).
>
> TERRAIN: a bleak violet wasteland plateau before the Bone Throne: a dense forest of giant bone ribs and twisted black thorns fills the top edge and the bottom edge; the open ground is dark ash-soil with scattered bones. In the upper right, above the castle road, at the foot of a stair of fused bone, stands the great Bone Throne (calm ground around it, plates avoid it); a few huge ribcages arch over the ground in the lower left and between the lines of the road. The road enters at the left edge at middle height, runs east then climbs in a long soft arc up the left slope to the upper middle, runs east along the top of the plateau, comes down the right-centre in a long soft curve and runs east along the bottom to the castle courtyard on the right: ONE continuous road, no junctions, no crossings; the open ground under the arch is calm ground where the tower plates go. Right third: the castle's rise and courtyard. violent storm, purple lightning, the final battle
>
> LIGHT AND PERSPECTIVE: One violent cold purple light from the UPPER LEFT with lightning flashes, short hard shadows falling to the lower right (the same as the castle sprite). 3/4 top-down view like the plates in image 3. Scale: a cart is about 1.3 times the length of a human, a banner pole about 1.5 times a human height; the goblin < human < cart order must hold. Objects on or beside the road must be low (no tall trees, poles or banners standing on the road or on the plates).
>
> READABILITY: the road must be a mid-tone with at least 3:1 contrast against the dark units that walk on it, and the plates at least 3:1 against the ground. No pure black or white blocks. Keep the top 8% and bottom 12% calmer (interface bars), nothing important there; keep important details (road, plates) out of the outer 8% strip at the left and right edges.
>
> FORBIDDEN: blood, corpses, wounded people, gore (13+); no red banners (the kingdom is BLUE and GOLD); no text, logos, extra roads, extra buildings, people or monsters beyond what the story names; do not paint the gray plate ellipses literally, paint 12 stone-ringed tower plates in the style of image 3 near those places, each beside the road at junctions and bends, never on the road, exactly 12 of them.
>
> Output: one PNG, 3:2 (1536x1024 composition or larger 3:2), full bleed, uncompressed.

## İstem (Türkçe özet)
Kemik Ormanı: aynı plato, son savaş, fırtına. Odak: tahttaki Kemik Kral ve arkasında Kemik Dev Ata (taca düşen yıldırım). İkincil: yıkılmış kapı devleri, kemik ormanından inen ikinci ölü hattı (yeni yol kolu), fırtına. YENİ KOL (G8e): ikinci kol sol üstten girer, platonun tepesinde ana yola katılır. Arazi ilk ziyaretle AYNI. Kale = gece/fırtına sprite'ı.

## Kabul (resim gelince)
- `harita_baglama.py --resimden` (yol ekseni + plakalar resimden), G8 + yapılabilirlik 8 madde + bot (bot32 <bölüm> --hepsi --sadece=1,3,5,7 --yol dosya --yuva dosya), oyun içi kareler.
- G8 tutmazsa YALNIZ o madde için kısa düzeltme istemi.
