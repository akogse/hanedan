# Bekleyen işler (7 Aralık 2026, 03:00) — kota sonrası buradan devam

Yol haritası (Whiteboard): https://claude.ai/artifact/VhP2DuSAih3WNgiZGAkK5m
Her iş `araclar/TESLIM_KONTROLU.md` ile teslim edilir. Kullanıcı "asla durma, bitene kadar" dedi.

## Aşama 1 · Oyun dengesi (şimdi)
1. [sürüyor] Test oyuncusu: /tmp/tst (kayboldu ise yeniden yaz) — tarayıcıda Battle başlat, g.loop durdur,
   g.scene.render/renderer pre/postRender boşa, g.step(t,50) ile hızlı ilerlet; b.ikinciSans=true; duraklamayı aç.
   Kule kurma: b.build(spot,tür), yükseltme: b.gold-=oe[t].levels[lv].cost; tower.upgrade(); dal: takeBranch.
   Büyü: b.castSpell(i,x,y), b.spellUnlocked(i), b.hero.spellCd. Stratejiler: tek tür / dengeli / karşıtlık bilen.
   Çıktı: bölüm × strateji × kahraman → kazandı mı, kale %, takıldığı dalga, sızan düşman türleri.
2. Yıldız: 3 sefer (zafer, %60 kale, kusursuz) + Kahramanca + Demir = 5; Taç Puanı; 2. çağ kapısı 40→30.
   Şu an ba() kale canına göre 1–5 veriyor; bestStars ve göçü (eski kayıtlar) dikkat.
3. Dalgalar düşman karşıtlığına göre + duvar bölümleri 8·16·24·32 (ilk deneme ~%30–40).
4. Yenilgi raporu (istatistik + tüyo) + kayıpta kısmi ödül.
5. Kahraman–kule uyumları, brifingde tehdit rozetleri.
6. Öğretim akışı: tanıt → ipucusuz sına → birleştir → duvar.
## Aşama 2 · Tutundurma: günlük görevler, Saatli Akın, Haftalık Sefer, mini oyunlar, bildirimler.
## Aşama 3 · Mağaza: Capacitor, bulut derleme, satın alma, reklam+izin, ölçüm, gizlilik, performans.
## Aşama 4 · Test ve yayın.
## Eski: ahenk turu 2 (Rünler, Hazinedar, öğretici kartları, bildirimler); ganimet dengesi; zafer kartı görsel testi.
## Kullanıcıdan: hesaplar (Apple/Google), 12 test kişisi, whiteboard'daki kararlar; telefonda kule boyu, katılım penceresi, ortam sesi.
