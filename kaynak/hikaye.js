// Hikâye 2 (notlar/tasarim/hikaye_2.md): açılış, üç kader, kahraman hatıraları, kamp ateşi.
// Burada yalnız metin ve açılma kuralı var; ekranlar oyun.js'de. Savaş hiçbir zaman bunu beklemez, ödülü yoktur: isteyen kitaptan okur.
// Düşmanın adı, gücü ya da dönüşü buradan türetilmez (destan_tasarimi.md §3 hukuki not).
var Hikaye = (() => {
  const KADER_BOLUM = [0, 14, 20, 24, 32], // 0: kimlik seçilince
    HATIRA_SEV = [5, 10, 20],
    KARAR_BOLUM = [14, 20, 24, 28, 32]; // sonuncusu üç sondan biri
  const M = {
    tr: {
      acilis: [
        "Yüz yıl önce atan, Kemik Kral’ı dize getirdi. Ama onu öldürmenin bir yolu yoktu.",
        "Onu diri diri bir mezara kapattı. Mezarın mührünü de başında taşıdı.",
        "Bu gece taç yere düştü. Ve mezarda biri gözlerini açtı.",
        "Kuzeyde ateşler birer birer yanıyor. Geliyorlar. Önlerinde yalnız sen varsın.",
      ],
      kader: {
        commander: [
          ["Mühürlü Sandık", "Gece yarısı bir atlı geldi. Tek kelime etmeden önüne demir kuşaklı bir sandık bıraktı.\n\nÜstündeki mektup kraldandı: “Sakın açma. Canın pahasına koru.”\n\nAtlının ardından avluya koştun. Kar bembeyazdı. Ne gelen bir iz vardı, ne giden."],
          ["Hiç Gecikmeyen Mektuplar", "Geçit üç gündür kar altındaydı, kuş bile uçmuyordu. Ama kralın mektubu şafakta yine masandaydı.\n\nSarya kâğıdı muma tuttu, eli havada kaldı. “Kuzgunlarım o yolda haftalardır tek atlı görmedi.”\n\nBu kez tek satır vardı: “Sandık hâlâ kapalı mı?” O an anladın. Bunu soran kral değildi."],
          ["Ölü Bir Elin Yazısı", "Velmora mektupların üstüne tek bir rün çizdi. Mürekkep mora döndü, kıvrıldı ve kâğıttan aktı.\n\n“Iskar” diye fısıldadı. “Hepsini o yazmış.” Kral ilk akının gecesi ölmüştü. Aylardır düşmanının emirlerine uyuyordun.\n\nBaltayı aldın, sandığın kilidini kırdın. Kadifenin üstünde taç duruyordu. Ve hâlâ ılıktı."],
          ["Son Gerçek Mektup", "Sandığın dibine vurdun, boş bir ses geldi. Tahtayı söktün. Altında, titrek bir elle yazılmış tek sayfa vardı.\n\n“Bunu okuyorsan ben öldüm. Evladım yok, saraydakiler korkak. Ama kuzeyde bir kapıyı tek başına tutan biri varmış. Adını sordum, askerler gülümsedi.”\n\nSon satırın mürekkebi gözyaşıyla dağılmıştı: “Tacı ona verin. Uyumayan birine.”"],
          ["Kan Değil, Yemin", "Kemik Taht’ın dibinde, tozun altında bir ad vardı. Thorgar eliyle sildi, okudu ve sesi kısıldı: “Hanedanın ilk kralı. Kapıyı tutan asker.”\n\nO da kral doğmamıştı. Bir gece nöbeti devralmış, bir daha hiç bırakmamıştı.\n\nAldric önünde diz çöktü. “Yüz yıldır seni bekliyorduk” dedi. “Nöbet senin.”"],
        ],
        youngRuler: [
          ["Babamın Son Gecesi", "Babanın odasına koştuğunda yatak boştu. Pencere ardına kadar açıktı, perdeler karın içinde savruluyordu.\n\nTaç yerdeydi. Düşmüş gibi değil. Var gücüyle fırlatılmış gibi.\n\nHekimler “zehir” dedi, lordlar birbirine baktı. Ve sabah olmadan o tacı senin başına koydular."],
          ["Temiz Kadeh", "Herkes katilin Garrik olduğunu söylüyordu. Kalesini aldın, odasını altüst ettin. Zehir bulamadın. Hekimin kayıp defterini buldun.\n\n“Kadeh temiz. Bedende yara yok. Kral korkudan öldü. Susmam emredildi.”\n\nSayfa, konsey odanda yakılan tütsü gibi kokuyordu. Hekimi susturan düşmanın değildi. Kendi evindeydi."],
          ["Odadaki Üçüncü Kişi", "Defteri Velmora’nın önüne attın. Yüzünün rengi çekildi.\n\n“O gece beni çağırdı” dedi. “Ellerime yapıştı. ‘Taç benimle konuşuyor’ dedi. Yorgunsun dedim. Uyu dedim.”\n\nMor gözleri ilk kez senden kaçtı. “Sonra kapıyı üstüne kapattım. Oysa fısıltıyı ben de duymuştum.”"],
          ["Fısıltı", "Iskar düştü, asasından yüzlerce ses boşaldı. Birini tanıdın ve dizlerinin bağı çözüldü. Babandı.\n\n“Tacı takarsam mezar kapalı kalır. Ama o da aklıma giriyor. Her gece bana evladımın adını soruyor.”\n\nBaban tacı korkudan fırlatmamıştı. Adını vermemek için fırlatmıştı."],
          ["Yine de Takıyorum", "Kemik Taht devrildi, salon sustu. O zaman duydun: tacın içinden, çok eski, çok sabırlı bir nefes.\n\n“Seni tanıyorum” dedi. “Babandan.”\n\nTacı çıkardın. Herkes dondu kaldı. Alnının terini sildin ve onu yeniden başına geçirdin.\n\n“O hâlde iyi dinle” dedin. “Babam seni susturamadı. Ben susturacağım.”"],
        ],
        exiledHeir: [
          ["Kapıyı Açan Adam", "Sen beşikteyken biri seni saraydan kaçırdı. Yağmurun altında bir çobanın kapısını çaldı. Kucağında sen, beze sarılı bir taç ve bir yüzük vardı.\n\n“Kim olduğunu kimse bilmeyecek” dedi ve karanlığa karıştı.\n\nYirmi yıl sonra o yüzüğü Aldric’e gösterdin. Yüzü kireç gibi oldu. “Tanımıyorum” dedi. Yalan söylüyordu."],
          ["Yarım Kalan Mektup", "Garrik’in odası boştu ama mumu hâlâ yanıyordu. Masada yarım bir mektup duruyordu, mürekkebi ıslaktı.\n\n“Yüzüğü taşıyan çocuğa. Bir gün kapıma dayanırsan bil ki…” Gerisi yoktu.\n\nO gece Aldric çadırına geldi. “O yüzüğü üç kişi taşırdık” dedi. “Biri benim. Biri öldü.” Üçüncünün adını söylemedi."],
          ["Yağmurlu Gece", "Aldric sonunda konuştu. Amcan o gece muhafızlara tek bir emir vermişti: Beşikteki çocuk sabaha çıkmayacak.\n\nYalnız biri dinlemedi. Seni pelerinine sardı, gizli kapıyı açtı ve her şeyini kaybetti. Rütbesini, yurdunu, adını.\n\n“Son sözünü duydun” dedi Aldric. “‘Ben sadece kapıyı açtım.’” Garrik’ti. Kılıç çektiğin adam, hayatını kurtaran adamdı."],
          ["Amcanın Korkusu", "Amcandan bir kutu geldi. İçindeki taç hafifti, taşları boyalı camdı.\n\n“Yirmi yıl bu yalanın altında oturdum. Gerçek taç o gece seninle gitti. Kimseye söyleyemedim. Ve tahtımın arkasındaki çatlak her gece biraz daha büyüyor.”\n\nVelmora mektubu elinden düşürdü. “Yirmi yıl o tacı kimse takmadı” dedi. “Mührü Iskar inceltmedi. Amcanın korkusu inceltti.”"],
          ["Kapıyı Kapatan", "Kemik Taht’ın arkasında bir kapı vardı. Aralıktı. İçeriden yüz yıllık bir soğuk ve ağır ağır yaklaşan bir ayak sesi geliyordu.\n\nYüzüğü çıkardın, kapının halkasına taktın ve bütün gücünle yüklendin.\n\nBir adam seni kurtarmak için bir kapı açmıştı. Bir başkası korkusundan bir kapıyı açık bırakmıştı. Bu kapıyı sen kapattın. Sürgün bitti. Eve hoş geldin."],
        ],
      },
      hatira: {
        aldric: ["Köprü", ["“Garrik’i sorarsan sana haydut derim. Doğrudur. Ama ben onu haydut olmadan önce tanıdım.”", "“Kuzey geçidinde köprü altımda çöktü. Zırhım beni aşağı çekiyordu. Herkes geri kaçtı. Bir kişi yere yattı ve bileğimi tuttu.”", "“‘Bırak’ dedim, ‘ikimiz de düşeceğiz.’ Güldü. ‘O zaman aşağıda da nöbet tutarız’ dedi. Şimdi kılıcımı ona kaldırırken bileğim sızlıyor.”"]],
        sarya: ["Kül ve Kuzgun", ["“Köyümün adı haritada yok. Artık yok. Ben hâlâ yolunu bilirim.”", "“Yangından sonra üç gün yolu gözledim. Birinin geleceğini söylemişlerdi. Üçüncü gün, külün içinde bir ses duydum. Bir yavru kuzgun.”", "“Omzumdakinin annesi o. Bana her sabah aynı şeyi hatırlatır: Yolda kimse yoksa, yola sen çıkarsın.”"]],
        velmora: ["Yırtılan Kitap", ["“Iskar en iyi öğrencimdi. İnsanlar bunu övgü sanır. Oysa bir suç itirafıdır.”", "“Yasak rünü bana getirdiğinde elleri titriyordu. Korkudan değil; sevinçten. ‘Bakın hocam, ölüler cevap veriyor’ dedi.”", "“Onu dinleyebilirdim. Kitabı yırttım ve kapıyı gösterdim. Sırtımı döndüm ki ağladığımı görmesin. O yalnızca sırtımı gördü.”"]],
        thorgar: ["Atalar Salonu", ["“Bizim ocakta her ustanın bir heykeli olur. Birinin yüzü yoktur. Çocukken sorardım, susarlardı.”", "“O salona bir gece fenerle indim. Yüzsüz ustanın elinde bir taç vardı. Altında da bir mezar. Çekicim elimden düştü.”", "“Atam bir kral için taç dövmedi. Bir kapı için kilit dövdü. Kilidi de bir insanın başına taktı. Yüzünü neden kazıdıklarını o gece anladım.”"]],
      },
      // [en az bölüm, gereken kahramanlar, [[konuşan, söz], ...]]
      // karar: [başlık, soru, [[seçenek, sonuç, sonrası], ...]]; sonuncusu oyunun sonu
      karar: [
        ["Avludaki Kırk Asker", "Kızıl Pençe Kalesi düşünce Garrik’in kırk askeri silahlarını avluya bıraktı. Çoğu açtı, birkaçı daha çocuktu.\n\nEn yaşlısı öne çıktı: “Bizi arkada bıraktı. Ne yapacaksan yap.”\n\nAldric sustu. Söz senindi.", [["Saflarına al", "Onlara mavi pelerin verdin. İlk gece kimse uyumadı; ne onlar, ne senin nöbetçilerin.\n\nÜçüncü gün yaşlı asker surda bir çatlak buldu ve kimseye sormadan onardı.", "Garrik’in eski askerleri artık kuzey surunun nöbetçisi."], ["Sürgüne yolla", "Silahlarını aldın, üç günlük ekmek verdin. Güneye yürüdüler, dönüp bakan olmadı.\n\nYalnız en küçükleri tepede durdu ve kaleye uzun uzun baktı. Sarya’nın kuzgunu onu ormana kadar izledi.", "Güneyde kırk yabancının kurduğu yeni bir köy var. Kapısında mavi bir bayrak asılı."]]],
        ["Boş Taş", "Garrik’i nereye gömeceklerini sordular. Avluda iki taş duruyordu: biri armalı, biri boş.\n\n“Kapıyı o açtı” dedi Thorgar. “Ondan önce yıllarca o tuttu” dedi Aldric.\n\nİkisi de sana baktı.", [["Adıyla göm", "Taşa adını ve armasını kazıdılar. Aldric altına tek satır ekletti: “Kapıyı o da tuttu.”\n\nErtesi sabah mezarın üstünde bir avuç buğday vardı. Kimin bıraktığını kimse söylemedi.", "Kuzeyin beyinin mezarında her mevsim taze buğday durur."], ["Taşı boş bırak", "Taş boş kaldı. Askerler önünden sessizce geçti.\n\nAldric o gece mezarın başında tek başına durdu. Sabah taşın arkasında, yalnız arayanın göreceği yerde küçük bir arma vardı.", "Boş taşın önünden geçen her şövalye, nedenini bilmeden başını eğer."]]],
        ["Fısıldayan Asa", "Iskar’ın asası hâlâ sıcaktı. İçinde bir şey, duvarın arkasından konuşur gibi fısıldıyordu.\n\n“Kırarsan susar” dedi Velmora. “Bana verirsen dinlerim. Hangisi daha tehlikeli, bilmiyorum.”", [["Asayı kır", "Thorgar çekici bir kez indirdi. Fısıltı kesildi, meşalelerin hepsi aynı anda söndü.\n\nVelmora kırıkları topladı. “Sorularım da burada kaldı” dedi. Sesi hafiflemişti.", "Velmora yeni bir öğrenci aldı. İlk ders, soru sormak."], ["Velmora’ya emanet et", "Velmora asayı kumaşa sardı, kulesinin en üst odasına kilitledi.\n\nO günden beri pencerede geceleri bir ışık yanıyor. Bazen iki ses duyuluyor. Biri soruyor, biri susuyor.", "Kulenin en üst odasında ışık hâlâ yanıyor."]]],
        ["Örsün Başında", "Thorgar tacı eline aldı, tarttı. “Yeniden dövebilirim” dedi. “Mühür kalınlaşır. Ama taşıyan da ağırlığını duyar. Her gün, her saat.”\n\n“Ya da olduğu gibi kalır. Hafif ve ince. Dayanır mı, bilmem.”", [["Yeniden döv", "Örs sabaha dek susmadı. Taç şafakta soğudu; taşları daha koyu yanıyordu.\n\nBaşına koyduğunda dizlerin büküldü. Kimse görmedi sandın. Dördü de gördü, hiçbiri söylemedi.", "Taç ağır. Ama kapıdan hiç ses gelmiyor."], ["Olduğu gibi taşı", "Thorgar çekici yerine astı. “Dedem de böyle yapmıştı” dedi. “Ustanın işine dokunmadı.”\n\nTaç başında hafifti. İnce yerini parmağınla buldun ve ezberledin.", "Taç hafif. Bazı geceler kapıdan bir tıkırtı gelir, sonra kesilir."]]],
        ["Taç Kimin?", "Kapı kapandı, buz sustu. Taç ellerinde hâlâ ılıktı.\n\nDört yol arkadaşın bekliyor. Bu kez senden emir değil, bir cevap istiyorlar: Mührü kim taşıyacak?", [["Tacı taşı, eve dön", "Tacı başına koydun ve eve döndün. Köprüler onarıldı, tarlalar sürüldü, çocuklar surlarda oynadı.\n\nTacı geceleri neden çıkarmadığını kimse sormadı. Dördü biliyordu. Uyuduğun odanın kapısında hep biri nöbetteydi."], ["Kapıda nöbetçi kal", "Herkes güneye indi, sen kaldın. Kapının önüne bir ateş yaktın, tacı başından çıkarmadın.\n\nHer kış ilk karla birlikte dört atlı gelir, ateşin başına oturur. Kimse kral olduğunu söylemez. Kimse unutmaz da."], ["Mührü dörde böl", "“Bir baş yorulur” dedin. “Dört el yorulmaz.” Thorgar tacın dört taşını söktü, dört yüzük dövdü.\n\nO günden sonra tahtın yanında dört sandalye durur. Mühür hiç bu kadar hafif, hiç bu kadar sağlam olmamıştı."]]],
      ],
      kamp: [
        [1, ["aldric"], [["aldric", "Ateşin başında kask çıkarılır, {hitap}. Eski bir kuraldır. Burada kimse kimsenin askeri değildir."]]],
        [2, ["aldric", "sarya"], [["sarya", "Değirmenci bugün bana ekmek getirdi. Yanık kokuyordu. Hepsini yedim."], ["aldric", "Yarın bir çuval un yollarız."], ["sarya", "Un değil. Bir nöbetçi yolla."]]],
        [6, ["aldric", "thorgar"], [["thorgar", "O köprüyü kim yaptıysa ustaymış. Üç savaştır duruyor."], ["aldric", "Köprüleri severim. Geçene kadar."]]],
        [9, ["velmora", "sarya"], [["velmora", "Kuzgunların bu gece sessiz."], ["sarya", "Dinliyorlar."], ["velmora", "Neyi?"], ["sarya", "Seni."]]],
        [12, ["thorgar", "sarya"], [["thorgar", "Oklarının ucunu ben dövüyorum, bir teşekkür duymadım."], ["sarya", "Dün gece on iki kez teşekkür ettim. Hepsi hedefteydi."]]],
        [17, ["aldric", "velmora"], [["aldric", "Ölülerin arasında tanıdık bir zırh gördüm."], ["velmora", "Yüzüne baktın mı?"], ["aldric", "Hayır."], ["velmora", "İyi etmişsin."]]],
        [22, ["aldric", "thorgar"], [["aldric", "Dedemin kalesiydi. Kapısında boyumu işaretlediği çentikler vardı."], ["thorgar", "Kapıyı geri alırız. Çentikleri ben yeniden açarım. Dur bakayım, boyun kaçtı?"]]],
        [29, ["sarya", "aldric"], [["sarya", "Gülümsüyorsun, şövalye."], ["aldric", "Ateşten. Göz kamaştırıyor."], ["sarya", "Tabii."]]],
        [25, ["velmora", "thorgar"], [["thorgar", "Taç mı ağır, çekiç mi?"], ["velmora", "Çekici yere bırakabilirsin."]]],
        [20, ["aldric", "sarya"], [["aldric", "Garrik düştüğünde gülmedi. Rahatladı."], ["sarya", "Bazıları yakalanmayı bekler."]]],
        [24, ["velmora", "sarya"], [["velmora", "Ona son bir ders veremedim."], ["sarya", "Verdin. Bu kez yüzünü dönmedin."]]],
        [28, ["thorgar", "aldric"], [["thorgar", "Bu iş bitince bir han açacağım. Adı da Kör Çekiç."], ["aldric", "Yemekler nasıl olacak?"], ["thorgar", "Sert."]]],
        [32, ["aldric", "sarya", "velmora", "thorgar"], [["thorgar", "Bitti mi şimdi?"], ["velmora", "Bir kapı kapandı."], ["sarya", "Kuzeyde bir tane daha var."], ["aldric", "O zaman bu gece uyuyalım. Nöbet bende."]]],
        [14, ["sarya", "aldric"], [["sarya", "Yeni gelenlerden biri ok yapmayı soruyor."], ["aldric", "Öğret."], ["sarya", "Öğrettim bile."]], [0, 0]],
        [14, ["aldric", "sarya"], [["aldric", "O çocuk nerede şimdi?"], ["sarya", "Ormanda. Kuzgunum ona ekmek düşürüyor."], ["aldric", "Kuzgunlar ekmek çalar sanırdım."], ["sarya", "Bu gece tersi."]], [0, 1]],
        [20, ["thorgar", "aldric"], [["thorgar", "Garrik’in adını taşa ben kazıdım. Bir harfi kaydı."], ["aldric", "Gördüm."], ["thorgar", "Söylemeseydin iyiydi."]], [1, 0]],
        [20, ["thorgar", "aldric"], [["thorgar", "Taşın arkasındaki armayı kim kazıdıysa keski tutmayı bilmiyor."], ["aldric", "Öyle mi?"], ["thorgar", "Bir daha kazıyacaksa beni uyandırsın."]], [1, 1]],
        [24, ["velmora", "sarya"], [["velmora", "Kule çok sessiz."], ["sarya", "Sessizlik iyidir."], ["velmora", "Alışıyorum."]], [2, 0]],
        [24, ["sarya", "velmora"], [["sarya", "Dün gece kulede biriyle konuşuyordun."], ["velmora", "Asa bir şey istiyor."], ["sarya", "Sen ne diyorsun?"], ["velmora", "Her gece aynı şeyi. Hayır."]], [2, 1]],
        [28, ["thorgar", "velmora"], [["thorgar", "Taç ağır mı diye sordum. Hayır, dedi."], ["velmora", "Yalan."], ["thorgar", "Biliyorum. O yüzden tahtın ayaklarını sağlamlaştırdım."]], [3, 0]],
        [28, ["thorgar", "aldric"], [["thorgar", "Tacı dövmedim ya, içim rahat değil."], ["aldric", "Neden?"], ["thorgar", "İçi rahat ustadan korkacaksın."]], [3, 1]],
      ],
    },
    en: {
      acilis: [
        "A hundred years ago your forebear brought the Bone King to his knees. But there was no way to kill him.",
        "He buried him alive, and wore the seal of that tomb upon his own head.",
        "Tonight the crown fell. And in the tomb, someone opened his eyes.",
        "In the north the fires are lit, one after another. They are coming. Only you stand in their way.",
      ],
      kader: {
        commander: [
          ["The Sealed Chest", "At midnight a rider came. Without a word he set a chest bound in iron at your feet.\n\nThe letter on it was from the king: “Never open it. Guard it with your life.”\n\nYou ran into the yard after him. The snow was pure white. No tracks coming. No tracks leaving."],
          ["Letters That Never Came Late", "For three days the pass had lain under snow; not even a bird could cross. At dawn the king’s letter lay on your table all the same.\n\nSarya held the paper to the candle, and her hand stopped. “My ravens have not seen one rider on that road for weeks.”\n\nThis time it was a single line: “Is the chest still closed?” And then you knew. It was not the king who asked."],
          ["Written by a Dead Hand", "Velmora drew a single rune over the letters. The ink turned violet, writhed, and ran off the page.\n\n“Iskar,” she whispered. “He wrote them all.” The king had died on the night of the first raid. For months you had been obeying your enemy.\n\nYou took an axe and broke the lock. On the velvet lay the crown. And it was still warm."],
          ["The Last True Letter", "You knocked on the bottom of the chest, and it rang hollow. You tore out the board. Beneath it lay one page in a trembling hand.\n\n“If you are reading this, I am dead. I have no child, and my court is full of cowards. But they say someone in the north holds a gate alone. I asked the name, and the soldiers smiled.”\n\nTears had blurred the last line: “Give that one the crown. The one who does not sleep.”"],
          ["Not Blood, but Oath", "At the foot of the Bone Throne, under the dust, there was a name. Thorgar wiped it clean, read it, and his voice failed: “The first king of the dynasty. The soldier who held the gate.”\n\nHe was not born a king either. One night he took over the watch, and never gave it back.\n\nAldric knelt before you. “We have waited a hundred years for you,” he said. “The watch is yours.”"],
        ],
        youngRuler: [
          ["My Father’s Last Night", "When you ran into your father’s room, the bed was empty. The window stood wide open, the curtains whipping in the snow.\n\nThe crown lay on the floor. Not as if it had fallen. As if it had been hurled with all his strength.\n\n“Poison,” said the physicians, and the lords looked at one another. Before morning they had set that crown upon your head."],
          ["The Clean Cup", "Everyone said Garrik was the murderer. You took his keep and turned his chamber upside down. You found no poison. You found the physician’s missing notebook.\n\n“The cup is clean. No wound on the body. The king died of fear. I was ordered to keep silent.”\n\nThe page smelled of the incense that burns in your council chamber. It was no enemy who had silenced him. It was someone in your own house."],
          ["The Third One in the Room", "You threw the notebook down before Velmora. The colour left her face.\n\n“He sent for me that night,” she said. “He clutched my hands. ‘The crown speaks to me,’ he said. I told him he was tired. I told him to sleep.”\n\nFor the first time her violet eyes fled from yours. “Then I shut the door on him. And I had heard the whisper too.”"],
          ["The Whisper", "Iskar fell, and hundreds of voices poured from his staff. One of them you knew, and your knees gave way. It was your father.\n\n“If I wear the crown, the tomb stays shut. But he creeps into my mind. Every night he asks me the name of my child.”\n\nYour father had not thrown the crown away in fear. He had thrown it away so that he would never give up your name."],
          ["And Still I Wear It", "The Bone Throne fell, and the hall went silent. Then you heard it: from inside the crown, a breath, very old and very patient.\n\n“I know you,” it said. “From your father.”\n\nYou took the crown off. Everyone froze. You wiped the sweat from your brow and put it back on.\n\n“Then listen well,” you said. “My father could not silence you. I will.”"],
        ],
        exiledHeir: [
          ["The Man Who Opened the Gate", "You were still in the cradle when someone stole you out of the palace. In the pouring rain he knocked at a shepherd’s door. In his arms were you, a crown wrapped in cloth, and a ring.\n\n“No one must know who this is,” he said, and was gone into the dark.\n\nTwenty years later you showed that ring to Aldric. His face turned white as chalk. “I do not know it,” he said. He was lying."],
          ["The Unfinished Letter", "Garrik’s chamber was empty, but his candle was still burning. On the table lay half a letter, its ink still wet.\n\n“To the child who wears the ring. If one day you stand at my gate, know that…” The rest was missing.\n\nThat night Aldric came to your tent. “Three of us wore that ring,” he said. “One is me. One is dead.” He did not name the third."],
          ["A Night of Rain", "At last Aldric spoke. That night your uncle had given the guards a single order: the child in the cradle will not see morning.\n\nOnly one did not obey. He wrapped you in his cloak, opened the secret gate, and lost everything. His rank, his home, his name.\n\n“You heard his last words,” said Aldric. “‘I only opened the gate.’” It was Garrik. The man you raised your sword against was the man who saved your life."],
          ["What Your Uncle Feared", "A box came from your uncle. The crown inside was light, its stones painted glass.\n\n“For twenty years I sat beneath this lie. The true crown left with you that night. I could tell no one. And every night the crack behind my throne grows a little wider.”\n\nThe letter slipped from Velmora’s hand. “For twenty years nobody wore the crown,” she said. “It was not Iskar who thinned the seal. It was your uncle’s fear.”"],
          ["The One Who Closed It", "Behind the Bone Throne there was a gate. It stood ajar. Out of it came a hundred years of cold, and the sound of slow footsteps drawing nearer.\n\nYou drew off the ring, hung it on the iron, and threw all your weight against the gate.\n\nOne man had opened a gate to save you. Another, out of fear, had left one open. This one you closed yourself. Your exile is over. Welcome home."],
        ],
      },
      hatira: {
        aldric: ["The Bridge", ["“Ask me about Garrik and I will call him an outlaw. It is true. But I knew him before he was one.”", "“In the northern pass the bridge gave way beneath me. My armour was dragging me down. Everyone ran back. One man lay flat and caught my wrist.”", "“‘Let go,’ I said, ‘we will both fall.’ He laughed. ‘Then we shall stand watch down there,’ he said. Now, when I raise my sword against him, my wrist aches.”"]],
        sarya: ["Ash and Raven", ["“My village is not on the map. Not any more. I still know the way.”", "“After the fire I watched the road for three days. They had told us someone would come. On the third day I heard a sound in the ash. A raven chick.”", "“The one on my shoulder is her child. Every morning she reminds me of the same thing: if there is no one on the road, you go and stand on it yourself.”"]],
        velmora: ["The Torn Book", ["“Iskar was my finest pupil. People take that for praise. It is a confession.”", "“When he brought me the forbidden rune his hands were shaking. Not from fear; from joy. ‘Look, master,’ he said, ‘the dead answer.’”", "“I could have listened. I tore the book and pointed at the door. I turned my back so he would not see me weep. All he saw was my back.”"]],
        thorgar: ["Hall of the Ancestors", ["“In our forge every master gets a statue. One of them has no face. As a boy I asked, and they went quiet.”", "“One night I took a lantern down to that hall. The faceless master held a crown. And under it, a tomb. My hammer slipped from my hand.”", "“My forefather did not forge a crown for a king. He forged a lock for a door, and set the lock on a man’s head. That night I understood why they had chiselled off his face.”"]],
      },
      // karar: [başlık, soru, [[seçenek, sonuç, sonrası], ...]]; sonuncusu oyunun sonu
      karar: [
        ["Forty Men in the Yard", "When Redclaw Keep fell, forty of Garrik’s soldiers laid their weapons in the yard. Most were starving. A few were still boys.\n\nThe oldest stepped forward. “He left us behind. Do what you will.”\n\nAldric said nothing. The word was yours.", [["Take them in", "You gave them blue cloaks. Nobody slept that first night; not them, not your sentries.\n\nOn the third day the old soldier found a crack in the wall and mended it without asking anyone.", "Garrik’s old soldiers now keep watch on the northern wall."], ["Send them away", "You took their weapons and gave them bread for three days. They walked south and did not look back.\n\nOnly the youngest stopped on the hill and gazed at the keep for a long time. Sarya’s raven followed him to the forest.", "In the south stands a new village built by forty strangers. A blue banner hangs at its gate."]]],
        ["The Blank Stone", "They asked where Garrik should lie. Two stones stood in the yard: one bore a crest, one was blank.\n\n“He opened the gate,” said Thorgar. “For years before that he held it,” said Aldric.\n\nThey both looked at you.", [["Give him his name", "They carved his name and his crest. Beneath it Aldric had them add one line: “He held the gate too.”\n\nNext morning a handful of wheat lay on the grave. Nobody would say who had left it.", "In every season there is fresh wheat on the grave of the northern lord."], ["Leave it blank", "The stone stayed blank. The soldiers passed it in silence.\n\nThat night Aldric stood alone at the grave. By morning there was a small crest on the back of the stone, where only someone looking would find it.", "Every knight who passes the blank stone bows his head without knowing why."]]],
        ["The Whispering Staff", "Iskar’s staff was still warm. Something inside it whispered, like a voice behind a wall.\n\n“Break it and it falls silent,” said Velmora. “Give it to me and I will listen. I do not know which is more dangerous.”", [["Break the staff", "Thorgar brought the hammer down once. The whisper stopped, and every torch went out together.\n\nVelmora gathered the pieces. “My questions stay here too,” she said. Her voice was lighter.", "Velmora has taken a new pupil. The first lesson is how to ask."], ["Entrust it to Velmora", "Velmora wrapped the staff in cloth and locked it in the highest room of her tower.\n\nSince then a light burns in that window at night. Sometimes two voices can be heard. One asks. One stays silent.", "In the highest room of the tower the light still burns."]]],
        ["At the Anvil", "Thorgar took the crown and weighed it in his hand. “I can forge it again,” he said. “The seal grows thicker. But whoever wears it will feel the weight. Every day, every hour.”\n\n“Or it stays as it is. Light and thin. Will it hold? I cannot say.”", [["Forge it again", "The anvil did not rest until morning. At dawn the crown cooled, its stones burning darker.\n\nWhen you put it on, your knees gave a little. You thought nobody saw. All four did, and none of them said so.", "The crown is heavy. But not a sound comes from the gate."], ["Wear it as it is", "Thorgar hung the hammer back in its place. “My grandfather did the same,” he said. “He left the master’s work alone.”\n\nThe crown sat light on your head. Your finger found the thin place and learned it by heart.", "The crown is light. Some nights there is a tapping at the gate, and then it stops."]]],
        ["Whose Crown?", "The gate closed and the ice fell silent. In your hands the crown was still warm.\n\nYour four companions are waiting. This time they do not want an order. They want an answer: who will carry the seal?", [["Wear it and go home", "You put on the crown and went home. Bridges were mended, fields were ploughed, children played on the walls.\n\nNobody asked why you never take it off at night. Four of them knew. There was always one on watch outside your door."], ["Stay and guard the gate", "Everyone went south, and you stayed. You lit a fire before the gate and never took off the crown.\n\nEvery winter, with the first snow, four riders come and sit by the fire. Nobody says you are a king. Nobody forgets it either."], ["Divide the seal in four", "“One head grows tired,” you said. “Four hands do not.” Thorgar took four stones from the crown and forged four rings.\n\nSince that day four chairs stand beside the throne. The seal had never been so light, nor so strong."]]],
      ],
      kamp: [
        [1, ["aldric"], [["aldric", "By the fire the helmet comes off, {hitap}. It is an old rule. Here nobody is anybody’s soldier."]]],
        [2, ["aldric", "sarya"], [["sarya", "The miller brought me bread today. It smelled of smoke. I ate all of it."], ["aldric", "Tomorrow we send him a sack of flour."], ["sarya", "Not flour. Send him a sentry."]]],
        [6, ["aldric", "thorgar"], [["thorgar", "Whoever built that bridge was a master. Three battles and still standing."], ["aldric", "I like bridges. Until I am on them."]]],
        [9, ["velmora", "sarya"], [["velmora", "Your ravens are quiet tonight."], ["sarya", "They are listening."], ["velmora", "To what?"], ["sarya", "To you."]]],
        [12, ["thorgar", "sarya"], [["thorgar", "I forge the heads of your arrows and never hear a thank you."], ["sarya", "Last night I said it twelve times. Every one hit the mark."]]],
        [17, ["aldric", "velmora"], [["aldric", "Among the dead I saw armour I knew."], ["velmora", "Did you look at the face?"], ["aldric", "No."], ["velmora", "That was wise."]]],
        [22, ["aldric", "thorgar"], [["aldric", "It was my grandfather’s keep. He cut notches in the door to mark my height."], ["thorgar", "We will take the door back. I will cut the notches again. Hold on, how tall were you?"]]],
        [29, ["sarya", "aldric"], [["sarya", "You are smiling, knight."], ["aldric", "It is the fire. It dazzles."], ["sarya", "Of course."]]],
        [25, ["velmora", "thorgar"], [["thorgar", "Which is heavier, the crown or the hammer?"], ["velmora", "You can put the hammer down."]]],
        [20, ["aldric", "sarya"], [["aldric", "When Garrik fell he did not laugh. He was relieved."], ["sarya", "Some men wait to be caught."]]],
        [24, ["velmora", "sarya"], [["velmora", "I could not give him one last lesson."], ["sarya", "You did. This time you did not turn your back."]]],
        [28, ["thorgar", "aldric"], [["thorgar", "When this is over I will open an inn. The Blunt Hammer."], ["aldric", "And the food?"], ["thorgar", "Tough."]]],
        [32, ["aldric", "sarya", "velmora", "thorgar"], [["thorgar", "So is it over?"], ["velmora", "One gate is closed."], ["sarya", "There is another one in the north."], ["aldric", "Then let us sleep tonight. I will take the watch."]]],
        [14, ["sarya", "aldric"], [["sarya", "One of the new men wants to learn how arrows are made."], ["aldric", "Teach him."], ["sarya", "I already have."]], [0, 0]],
        [14, ["aldric", "sarya"], [["aldric", "Where is that boy now?"], ["sarya", "In the forest. My raven drops him bread."], ["aldric", "I thought ravens stole bread."], ["sarya", "Not tonight."]], [0, 1]],
        [20, ["thorgar", "aldric"], [["thorgar", "I carved Garrik’s name myself. One letter slipped."], ["aldric", "I saw."], ["thorgar", "You could have kept that to yourself."]], [1, 0]],
        [20, ["thorgar", "aldric"], [["thorgar", "Whoever carved that crest on the back of the stone cannot hold a chisel."], ["aldric", "Is that so?"], ["thorgar", "Next time he should wake me."]], [1, 1]],
        [24, ["velmora", "sarya"], [["velmora", "The tower is very quiet."], ["sarya", "Quiet is good."], ["velmora", "I am getting used to it."]], [2, 0]],
        [24, ["sarya", "velmora"], [["sarya", "Last night you were talking to someone in the tower."], ["velmora", "The staff wants something."], ["sarya", "And what do you say?"], ["velmora", "The same thing every night. No."]], [2, 1]],
        [28, ["thorgar", "velmora"], [["thorgar", "I asked if the crown was heavy. The answer was no."], ["velmora", "A lie."], ["thorgar", "I know. That is why I braced the legs of the throne."]], [3, 0]],
        [28, ["thorgar", "aldric"], [["thorgar", "I left the crown unforged, and I am uneasy."], ["aldric", "Why?"], ["thorgar", "Beware the smith who feels at ease."]], [3, 1]],
      ],
    },
  };
  let dl = (d) => M[d] ?? M.en,
    kimlik = (p) => (M.tr.kader[p.identity] ? p.identity : "commander"),
    gecti = (p, b) => !b || (p.bestStars?.[b] ?? 0) > 0;
  return {
    KADER_BOLUM,
    HATIRA_SEV,
    KARAR_BOLUM,
    M,
    // oyuncunun kararı: süresi yok, savaşı bekletmez, iki yolun ödülü aynıdır. p.karar = { [no]: seçenek }
    karar: (p, d) => dl(d).karar.map(([bas, soru, sec], n) => ({ n, bolum: KARAR_BOLUM[n], acik: gecti(p, KARAR_BOLUM[n]), secim: p.karar?.[n] ?? null, bas, soru, sec: sec.map(([ad, sonuc, sonrasi]) => ({ ad, sonuc, sonrasi })) })),
    // kitabın son sayfası: verilen kararların yıllar sonrası
    sonrasi: (p, d) => dl(d).karar.map((k, n) => k[2][p.karar?.[n]]?.[2]).filter(Boolean),
    acilis: (d) => dl(d).acilis,
    // oyuncunun kendi hikâyesi: [{ n, bolum, acik, bas, metin }]
    kader: (p, d) => dl(d).kader[kimlik(p)].map(([bas, metin], n) => ({ n, bolum: KADER_BOLUM[n], acik: gecti(p, KADER_BOLUM[n]), bas, metin })),
    // kahraman hatırası: seviye ilerledikçe parça parça açılır, resim son parçayla
    hatira(h, sev, d) {
      let [bas, l] = dl(d).hatira[h],
        n = HATIRA_SEV.filter((q) => sev >= q).length;
      return { bas, parca: l.slice(0, n), kalan: HATIRA_SEV[n] ?? null, tam: n === l.length };
    },
    // kamp ateşi: saflarda olan kahramanların, geçilen bölümlere göre açılmış sohbetleri; sonuncusu en yenisi
    kamp(p, saf, d) {
      return dl(d)
        .kamp.map(([bolum, kim, soz, kosul], n) => ({ n, bolum, kim, soz, kosul }))
        .filter((q) => gecti(p, q.bolum) && q.kim.every((h) => saf.includes(h)) && (!q.kosul || p.karar?.[q.kosul[0]] === q.kosul[1]))
        .sort((a, b) => a.bolum - b.bolum);
    },
  };
})();
if (typeof module !== "undefined") module.exports = Hikaye;
