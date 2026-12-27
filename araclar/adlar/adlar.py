# Oyun geneli görkemli adlar (27 Ara, kullanıcı isteği). anahtar: (TR, EN). Bir kez uygulanır; TABLO aynı zamanda kayıttır.
import re,sys
T={
'mg.hami':('Tacın Muhafızı','Guardian of the Crown'),'mg.naip':('Güneş Hükümdarı','Sun Sovereign'),'mg.muhur':('Hanedan Yemini','Dynasty Oath'),
'mg.baslangic':('Fatihin İlk Hazinesi','Conqueror’s First Hoard'),'mg.sekHami':('Taht Hazinesi','Throne Hoards'),
'ay.kale':('Ebedi Güneş Kalesi, unvan','Citadel of the Eternal Sun, title'),'ay.zirh':('Ebedi Güneş Zırhı (Aldric)','Eternal Sun Armour (Aldric)'),
'ay.tas1':('Her gün 1 Ejder Taşı','1 Dragon Stone every day'),'ay.tas2':('Her gün 1 Hükümdar Taşı','1 Sovereign Stone every day'),
'ay.hazine':('Günde 3 Hükümdar Hazinesi','3 Sovereign Hoards a day'),
'sans.naip':('Güneş Hükümdarı hakkı','Sun Sovereign right'),
'pz.cirak':('Kıvılcım Taşı','Spark Stone'),'pz.usta':('Ejder Taşı','Dragon Stone'),'pz.kral':('Hükümdar Taşı','Sovereign Stone'),
'pz.sandik':('Ejder Örsü Sandığı','Dragon Anvil Chest'),'pz.hazine':('Hükümdar Hazinesi','Sovereign’s Hoard'),'ors.hediye':('Hediye: 1 Kıvılcım Taşı','A gift: 1 Spark Stone'),
'spell.royalGuard':('Ölümsüz Muhafızlar','Deathless Guard'),'spell.shieldWall':('Aşılmaz Kalkan Suru','Unbreakable Shield Wall'),
'spell.ravenSwarm':('Kuzgun Kıyameti','Raven Doom'),'spell.huntersMark':('Ölüm Mührü','Mark of Death'),
'spell.meteor':('Göğün Gazabı','Wrath of Heaven'),'spell.elementStorm':('Element Kıyameti','Elemental Cataclysm'),
'spell.anvilStrike':('Dağın Yumruğu','Fist of the Mountain'),'spell.forgeFire':('Ataların Ateşi','Fire of the Ancestors'),
'tower.archer':('Şahin Gözü Kulesi','Hawkeye Tower'),'tower.barracks':('Yeminliler Kışlası','Oathsworn Barracks'),'tower.frost':('Ebedi Ayaz Kulesi','Everfrost Tower'),
'tower.ballista':('Titan Balistası','Titan Ballista'),'tower.mine':('Hanedan Madeni','Dynasty Mine'),'tower.storm':('Gazap Fırtınası Kulesi','Stormwrath Tower'),
'tower.eagle':('Gök Kartalı Yuvası','Sky Eagle Aerie'),'tower.alchemist':('Kara Simya Kulesi','Dark Alchemy Tower'),'tower.rune':('Kadim Rün Taşı','Ancient Rune Stone'),
'branch.sniper':('Ecel Nişancısı','Deadeye'),'branch.arrowRain':('Bin Ok Yağmuru','Rain of a Thousand Arrows'),'branch.guards':('Yeminli Muhafızlar','Oathsworn Guardians'),
'branch.berserkers':('Kan Yeminli Berserkler','Bloodsworn Berserkers'),'branch.flameBreath':('Ejder Nefesi','Dragon’s Breath'),'branch.iceSeal':('Buzul Mührü','Glacier Seal'),
'branch.blizzard':('Kuzeyin Tipisi','Northern Blizzard'),'branch.piercingSpear':('Ejder Delen Mızrak','Dragonpiercer Spear'),'branch.hook':('Dev Avcısı Kancası','Giantslayer Hook'),
'branch.mint':('Kraliyet Darphanesi','Royal Mint'),'branch.thunder':('Gök Tokmağı','Hammer of Thunder'),'branch.griffinRiders':('Grifon Şövalyeleri','Griffin Knights'),
'branch.plague':('Kara Veba','Black Plague'),'branch.acid':('Ejder Asidi','Dragon Acid'),
'usta.bronz':('Tunç Ustalık','Bronze Mastery'),'usta.efsane':('Ölümsüz Ustalık','Immortal Mastery'),'usta.yuva4':('Ölümsüz ustalıkta','At Immortal mastery'),
'gan.t.muhafizKilici':('Şafakbiçen Kılıç','Dawnreaver'),'gan.t.kalkanKiran':('Surkıran Balta','Wallbreaker Axe'),'gan.t.sabahYildizi':('Gazap Yıldızı','Star of Wrath'),
'gan.t.plakaZirh':('Sarsılmaz Kale Zırhı','Bastion Plate'),'gan.t.yeminZirhi':('Kutsal Yemin Zırhı','Plate of the Sacred Oath'),'gan.t.dikenliZirh':('Bin Diken Zırhı','Mail of a Thousand Thorns'),
'gan.t.aslanMuhru':('Altın Aslan Mührü','Seal of the Golden Lion'),'gan.t.yeminYuzugu':('Bozulmaz Yemin Yüzüğü','Ring of the Unbroken Oath'),'gan.t.kartalBrosu':('Gök Kartalı Broşu','Sky Eagle Brooch'),
'gan.t.avciYayi':('Ay Avcısı Yayı','Moonhunter Bow'),'gan.t.kuzgunYayi':('Gece Kuzgunu Yayı','Nightraven Bow'),'gan.t.uzunYay':('Ufuk Delen Yay','Horizonpiercer'),
'gan.t.deriZirh':('Kara Kurt Zırhı','Blackwolf Hide'),'gan.t.golgePelerini':('Gece Yarısı Pelerini','Midnight Cloak'),'gan.t.izciYelegi':('Hayalet İzci Yeleği','Ghost Ranger’s Vest'),
'gan.t.kuzgunTuyu':('Kuzgun Ana Tüyü','Ravenmother Plume'),'gan.t.kemikOkUcu':('Lanetli Kemik Ucu','Cursed Bonepoint'),'gan.t.agirOkKesesi':('Bin Ok Sadağı','Quiver of a Thousand Arrows'),
'gan.t.atesAsasi':('Cehennem Alevi Asası','Hellflame Staff'),'gan.t.buzAsasi':('Ebedi Kış Asası','Staff of Eternal Winter'),'gan.t.yildizAsasi':('Düşen Yıldız Asası','Fallen Star Staff'),
'gan.t.buyucuCuppesi':('Başbüyücü Cüppesi','Archmage’s Robe'),'gan.t.runCuppe':('Kadim Rün Cüppesi','Robe of Ancient Runes'),'gan.t.sisPelerini':('Ruhlar Sisi Pelerini','Spiritmist Mantle'),
'gan.t.kahinKristali':('Kader Gören Kristal','Fateseer Crystal'),'gan.t.yildizKuresi':('Takımyıldız Küresi','Constellation Orb'),'gan.t.ejderGozu':('Kadim Ejder Gözü','Eye of the Elder Dragon'),
'gan.t.dagCekici':('Dağ Deviren Çekiç','Mountainfeller'),'gan.t.orsKiran':('Ulu Örs Kıran','Great Anvilbreaker'),'gan.t.sarsintiTokmagi':('Yer Titreten Tokmak','Earthshaker Maul'),
'gan.t.demirciOnlugu':('Ata Demirci Önlüğü','Forgefather’s Apron'),'gan.t.dagZirhi':('Dağın Kalbi Zırhı','Mail of the Mountain’s Heart'),'gan.t.runluZirh':('Kadim Rün Zırhı','Elder Rune Mail'),
'gan.t.orsTilsimi':('Ata Örsü Tılsımı','Charm of the First Anvil'),'gan.t.korTasi':('Sönmeyen Kor','Undying Ember'),'gan.t.sakalHalkasi':('Klan Beyi Halkası','Clanlord’s Ring'),
'relic.kuzgun_tuyu':('Fırtına Kuzgununun Tüyü','Stormraven Feather'),'relic.haydut_muhru':('Yüzbaşının Kanlı Mührü','Captain’s Bloody Signet'),
'tac.okcu':('Şahin Gözler','Hawk Eyes'),'tac.kisla':('Demir Disiplin','Iron Discipline'),'tac.simya':('Kara Simya','Dark Alchemy'),'tac.kahraman':('Destan Kanı','Blood of Legends'),
'tac.kale':('Yıkılmaz Surlar','Undying Walls'),'tac.buyu':('Kadim Bilgelik','Elder Wisdom'),'tac.balista':('Titan Mühendisleri','Titan Engineers'),'tac.kartal':('Gök Kartalları','Sky Eagles'),'tac.run':('Kadim Rünler','Ancient Runes'),
'stage.2':('Küllerin Değirmeni','Mill of Ashes'),'stage.13':('Kırılmaz Kalkanlar','Unbroken Shields'),
'donus.1':('Unutulmuş Gözcü Tepesi','Forgotten Watch Hill'),'donus.2':('Boğulanlar Çayırı','Meadow of the Drowned'),'donus.3':('Ebedi Buz Geçidi','Everice Pass'),'donus.4':('Kadim Su Kemeri','Ancient Aqueduct'),
'donus.5':('Gök Gazabı Sırtı','Skywrath Ridge'),'donus.6':('Donmuş Ruhlar Sazlığı','Reeds of Frozen Souls'),'donus.7':('Kayıp Kervanlar Mezarı','Tomb of Lost Caravans'),'donus.9':('Cehennem Yarığı','Hellfire Rift'),
'donus.10':('Uyuyan Devler Vadisi','Valley of Sleeping Giants'),'donus.11':('Lanetli Çanlar Manastırı','Abbey of Cursed Bells'),'donus.12':('Bin Ölü Hendeği','Trench of a Thousand Dead'),
'donus.13':('Bin Örs Şehri','City of a Thousand Anvils'),'donus.14':('Kehanet Uçurumları','Cliffs of Prophecy'),'donus.15':('Yitik Kraliyet Bahçeleri','Lost Royal Gardens'),
'etk.ors':('Ataların Örsü','Anvil of the Ancestors'),'etk.okcu':('Kuzgun Nişanı','Raven’s Mark'),'etk.mahzen':('Lanetli Hazine Mahzeni','Cursed Treasure Vault'),
'sandik.ad':('Kraliyet Habercisi Sandığı','Royal Herald’s Chest'),
}
# başka cümlelerde geçen eski adlar (ek uyumu aynı kalan sözcükler)
S_TR=[('Gözcü Kulesi','Şahin Gözü Kulesi'),('Kuşatma Balistası','Titan Balistası'),('Krallık Madeni','Hanedan Madeni'),('Simyacı Kulesi','Kara Simya Kulesi'),('Hanedan Üyeliği','Hanedan Yemini üyeliği'),
('Çırak Taşı','Kıvılcım Taşı'),('Usta Taşı','Ejder Taşı'),('Kral Taşı','Hükümdar Taşı'),('Kral Hazinesi','Hükümdar Hazinesi'),('Efsane ustalık','Ölümsüz ustalık'),('Dağ Çekici','Dağ Deviren Çekiç'),('Yanık Değirmen','Küllerin Değirmeni'),('Koç ve Kalkan','Kırılmaz Kalkanlar')]
S_EN=[('Watch Tower','Hawkeye Tower'),('Siege Ballista','Titan Ballista'),('Royal Mine','Dynasty Mine'),('Alchemist Tower','Dark Alchemy Tower'),('Dynasty Membership','Dynasty Oath membership'),
('Apprentice Stone','Spark Stone'),('Master Stone','Dragon Stone'),('King’s Stone','Sovereign Stone'),('Royal Hoard','Sovereign Hoard'),('Legend mastery','Immortal mastery'),('Burnt Mill','Mill of Ashes'),('Ram and Shield','Unbroken Shields')]
p='kaynak/oyun.js'; L=open(p,encoding='utf-8').read().split('\n'); r=re.compile(r'^(\s*"([^"]+)":\s*")((?:[^"\\]|\\.)*)(".*)$'); say={}
sinir=next(i for i,l in enumerate(L) if '"game.title"' in l and 'Dynasty' in l)
for i in range(4000,7560):
    m=r.match(L[i])
    if not m: continue
    d=1 if i>=sinir else 0; k=m[2]; v=m[3]; y=v
    if k in T: y=T[k][d]; say[(k,d)]=1
    else:
        for a,b in (S_EN if d else S_TR): y=y.replace(a,b)
        if y!=v: print(('EN ' if d else 'TR ')+k,'|',y)
    if y!=v: L[i]=m[1]+y+m[4]
print('eksik',[(k,d) for k in T for d in(0,1) if (k,d) not in say])
if '--yaz' in sys.argv: open(p,'w',encoding='utf-8').write('\n'.join(L))
