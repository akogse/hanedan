# N302 telemetri JSON semasi

Uretici: `araclar/bot32.py --tel <klasor> --etiket <ad>` (+ `araclar/n302_telemetri.js`, bot tarafi enjekte JS). Oyun kodu ve denge DEGISMEZ: yalniz okuma ve saran kancalar (`combat.apply`, `enemyKilled`, `enemyReachedCastle`, `spawnEnemy`, `startNextWave`, `placeTower`, `castSpell`, kule `fire/upgrade/takeBranch`, `addProjectile`, `time.delayedCall`); `--tel` verilmezse hicbir kanca kurulmaz.
Dosya adi: `<etiket>_b<bolum>_z<zorK>_t<tohum>_d<strateji no>.json`. Kosu basina bir dosya. Zaman "sn" = oyun saniyesi (adim 0,05 sn).

| alan | anlami |
|---|---|
| meta | sid, zorK, tohum, plan, yuvaSayisi, yuvalar [[x,y]], mineSpots, kaleMax, dalgaToplam, dalgaTanim (dalga basina "tur xN"), yolUz, kahraman |
| sonuc | sn, kale (kalan HP), kaleMax, dalga (ulasilan), altin (bitis), kuleSayisi, heroHasarToplam; gecti = kale>0 ve dalga>=dalgaToplam |
| kale | [sn, hp, dalga, altin] her saniye |
| kaleDarbe | kaleye sizan her dusman: {w, sn, tur, hasar, hp, yol} |
| dalga[] | {w, basSn, bitSn, sure, basHp, bitHp, basAltin, bitAltin, harcama, kaleKayip, sizan}; w=0 baslangic kurulumu |
| eko | {olaylar[{sn,w,harcama,n}], dalgaGelir{w:{kill}}, killGelir, digerGelir, harcama}; digerGelir kill disi altin (erken cagri, maden vb.) |
| kule{yuva no} | {spot,x,y,ilkSn,gecmis[{sn,w,tur,lv,yukselt/dal}], hasar, hasarTur{dusman:hasar}, oldurme, oldurmeTur, ates, aktifSn (menzilde dusman), bosSn (menzilde dusman yok), insaSn, fazla (overkill), altin (harcanan), satildi} |
| kaynak{anahtar} | {hasar, olum, fazla, vurus}; anahtar: `kule:<yuva>`, `kahraman`, `asker`, `buyu:<id>`, `etki` (yanma/zehir vb. donemsel), `diger` |
| dusman{tur} | {dogan, olum, kacak, kaleHasar, olumDalga{w}, kacakDalga{w}, yasamOrt sn, kapiOrt sn (sizanlar icin dogustan kaleye)} |
| isi | 40 birimlik dunya hucresi "cx,cy" (= round(x/40),round(y/40)): konum (adim 0,5 sn sayaci), hava, olum, korumasiz (yer dusmani, hicbir kule menzilinde degil, sn), yogun (hucredeki en cok dusman), kacakYol (sizan dusmanin gectigi hucreler), hasarKonum (hasar toplami) |
| buyu[] | {sn,w,id,x,y,dusman} her buyu atisi (hedef cevresi 200 icindeki canli dusman) |
| erken[] | startNextWave cagrilari {w,sn,altin0,altin1,kazanc,kalanGeriSayimSn,canliOnce,ilerledi}; oyun erken cagri bonusunu yalniz geri sayim >0 iken verir (bot dalga bitince cagirdigi icin cogunlukla 0: hata degil, olcum dogru) |
| nabiz[] | 5 sn'de bir {sn,w,hp,altin,kule,dusman} |
| hero | {id, hp, canli} |

Notlar: hasar `Math.min(hasar, kalan can)` olarak sayilir, asan kisim `fazla` (overkill). Kule hasari, merminin atildigi kuleye baglanir (mermi geri cagrisi baglami tasir); kule hasari `kule:<yuva>` ve `kule[yuva].hasar` ayni sayidir. `oldurme` oyunun `kulePayi` kuralidir (menzil+40 icindeki en yakin kule), hasar kaynagindaki `olum` ise son vurani sayar: ikisi ayni sey degildir. Rapor: `araclar/n302_rapor.py`.
