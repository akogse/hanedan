# s1_tam - CANLI VIDEO istemi (N196 örüntüsü; resim ONAYLANDIKTAN sonra, ChatGPT video)
Girdi: başlangıç karesi = ONAYLI resim (4K/en büyük); maske = `video_maske_1536.png` (SİYAH = DURAĞAN: yol + plakalar + kale avlusu; BEYAZ = hareket edebilir). Resim bağlandıktan sonra maske yol/plaka verisinden (resimden) yeniden üretilir: `harita_paket.py --video s1_tam`.

## PROMPT (English, tek, vurgulu)
> Animate this exact painting as a seamless 8-second loop. FIXED CAMERA, no zoom, no pan. Do NOT add any new object, person, creature or text; do not change the layout. The road, the stone tower plates and the courtyard in front of the castle stay perfectly still (no sliding, no flicker, nothing moving on them). Only these gentle motions: the mist drifts slowly across the meadow; the banner on the watchtower and the pennants on the palisade flutter gently; the goblin torches at the forest edge flicker; the thin smoke plume rises and bends slowly; leaves and grass sway slightly in the wind. Everything else stays still. The first and last frame must match so the loop is seamless. Mood: a cool morning with drifting mist in a forest valley, tense and quiet before the first raid.

## TR özet
Sabit kamera; yeni nesne yok; yol/plaka/avlu durağan; yalnız: sis yavaşça akar / kule ve çit sancakları hafif dalgalanır / ormandaki meşaleler titrer / ince duman yükselir / çimen/yaprak hafif sallanır. 8 sn döngü, ilk=son kare. Bağlama: N167 (iOS mp4 H.264), döngü dikişi 0, bellek bütçesi.
