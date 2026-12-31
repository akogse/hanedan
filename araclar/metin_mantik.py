# -*- coding: utf-8 -*-
"""T26 metin-mantik denetimi: oyuncuya gosterilen sayisal/islevsel iddialar kodla tutuyor mu (TR ve EN).

Calistirma:  python araclar/metin_mantik.py          (cikis kodu 0 = hepsi tutuyor)
Yontem: kaynak/oyun.js icindeki tanim tablolari ve iki sozluk node ile degerlendirilir; her iddia icin metindeki
sayilar beklenen sayilarla (tablodan ya da koddaki sabitten okunur) karsilastirilir. Davranis iddialari icin ilgili
kod parcasinin varligi aranir. Tarayici gerekmez.
"""
import json, os, re, subprocess, sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
YOL = os.path.join(KOK, "kaynak", "oyun.js")
KAYNAK = open(YOL, encoding="utf-8").read().replace("\r\n", "\n")
# pencere dosyalari da oyunun kodudur: davranis iddialari orada da aranir
PENCERE = open(os.path.join(os.path.dirname(YOL), "pencereler.js"), encoding="utf-8").read()

# tablolari ayiklayan node betigi: "ad = {..}" / "ad = [..]" ifadesini parantez sayarak keser
NODE = r"""
const s=require('fs').readFileSync(process.argv[1],'utf8').replace(/\r\n/g,'\n');
function al(ad){const m=new RegExp('(^|\\n)(var |let |const |  )'+ad.replace('$','\\$')+' = ([\\[{])').exec(s);
  if(!m) throw new Error('tablo yok: '+ad);
  let i=m.index+m[0].length-1, d=0, q=null;
  for(let j=i;j<s.length;j++){const c=s[j];
    if(q){ if(c==='\\') j++; else if(c===q) q=null; continue; }
    if(c==='"'||c==="'"||c==='`') q=c;
    else if(c==='/'&&s[j+1]==='/'){ while(s[j]!=='\n') j++; }
    else if(c==='['||c==='{') d++; else if(c===']'||c==='}'){ if(--d===0) return s.slice(i,j+1); } }
}
const ct=(id,u,target)=>({id,unlockStage:u,target,levels:[],branches:[]});
const HZ=100; const hzOdul=(n)=>n*HZ;
const o={};
for(const ad of ['$t','Ls','DAL','oe','he','KAHRAMAN_UZMAN','Te','TAC','EMANET_DEGER','KADEME_KAT','TAKVIYE','ELMAS','REKLAM','MEYDAN','GANIMET_DEGER','USTA_ESIK','USTA_CARP','FUZYON'])
  o[ad]=eval('('+al(ad)+')');
Object.assign(o.DAL, eval('('+s.match(/Object\.assign\(DAL, (\{[\s\S]*?\n\})\);/)[1]+')'));
process.stdout.write(JSON.stringify(o));
"""
T = json.loads(subprocess.run(["node", "-e", NODE, YOL], capture_output=True, check=True, encoding="utf-8").stdout)
TR, EN = T["$t"], T["Ls"]
DAL, oe, he, UZ, Te = T["DAL"], T["oe"], T["he"], T["KAHRAMAN_UZMAN"], T["Te"]

sayac = {"sayi": 0, "davranis": 0, "sozluk": 0}
hatalar = []


def sayilar(metin):
    metin = metin.replace("{hitap}", "")
    metin = re.sub(r"(?<=\d)[.,](?=\d{3}\b)", "", metin)  # binlik ayirac
    metin = re.sub(r"(\d+(?:[.,]\d+)?)K\b", lambda x: str(int(round(float(x[1].replace(",", ".")) * 1000))), metin)  # N388: 15K = 15000
    return [float(x.replace(",", ".")) for x in re.findall(r"\d+(?:[.,]\d+)?", metin)]


def S(anahtar, *beklenen):
    """metindeki sayilar (sira onemsiz) beklenenleri icermeli"""
    for dil, d in (("TR", TR), ("EN", EN)):
        sayac["sayi"] += 1
        var = sayilar(d[anahtar])
        eksik = [b for b in beklenen if not any(abs(v - b) < 1e-6 for v in var)]
        if eksik:
            hatalar.append("%s %s: beklenen %s, metin: %s" % (dil, anahtar, eksik, d[anahtar]))


def D(iddia, kosul):
    sayac["davranis"] += 1
    if not kosul:
        hatalar.append("davranis: " + iddia)


def K(desen):
    return re.search(desen, KAYNAK) is not None


def sabit(desen):
    return float(re.search(desen, KAYNAK).group(1))


def yuzde(k):
    return round(k * 100)


# --- sozluk esligi: ayni anahtarlar, ayni yer tutucular ---
for k in set(TR) | set(EN):
    sayac["sozluk"] += 1
    if k not in TR or k not in EN:
        hatalar.append("sozluk: %s iki dilde yok" % k)
    elif set(re.findall(r"\{\w+\}", TR[k])) - {"{hitap}"} != set(re.findall(r"\{\w+\}", EN[k])) - {"{hitap}"}:
        hatalar.append("sozluk: %s yer tutucular farkli" % k)

# --- kule dallari ---
S("branch.sniper.desc", yuzde(DAL["sniper"]["critChance"]), DAL["sniper"]["critMult"])
S("branch.arrowRain.desc", DAL["arrowRain"]["arrows"])
asker = re.search(r"n = e\.n \?\? \(bz \? (\d+) : b \? (\d+)", KAYNAK)
S("branch.berserkers.desc", int(asker.group(1)))
S("branch.guards.desc", int(asker.group(2)), yuzde(DAL["guards"]["soldiers"]["armor"]))
S("branch.iceSeal.desc", DAL["iceSeal"]["sealHits"], DAL["iceSeal"]["freeze"])
S("branch.mint.desc", DAL["mint"]["interval"], DAL["mint"]["income"])
S("branch.treasureGuard.desc", DAL["treasureGuard"]["income"])
S("branch.chainLightning.desc", DAL["chainLightning"]["chains"])
S("branch.eagleFlock.desc", DAL["eagleFlock"]["shots"])
S("branch.acid.desc", DAL["acid"]["armorBreak"])
S("branch.warRune.desc", yuzde(DAL["warRune"]["buff"]))
S("branch.quakeRune.desc", yuzde(DAL["quakeRune"]["buff"]), DAL["quakeRune"]["rate"])
S("branch.fz_asit2.desc") ; D("asit2 6 sicrama", DAL["fz_asit2"]["chains"] == 6 and "altı" in TR["branch.fz_asit2.desc"])
D("kutup2/simsek2 sicrama sayisi", DAL["fz_kutup2"]["chains"] == 6 and DAL["fz_simsek2"]["chains"] == 7)
D("kutup her uc atista dondurur", K(r"this\.zSay % 3 === 0"))
D("grifon hem hava hem yer", DAL["griffinRiders"]["target"] == "both")
D("delici mizrak arkaya isler", K(r"y < -30 \|\| y > t\.line"))
D("kanca boss cekmez", K(r"!o\.boss && !o\.flying && !o\.blockedBy\) o\.dist"))
D("gok gurultusu yari hasar", K(r"n === e \? i : i \* 0\.5"))
D("asit zirhi yariya indirir", K(r"armorBrokenT > 0 \? this\.def\.armor \* 0\.5"))
D("fuzyon 6 esleme", len(T["FUZYON"]) == 6)

# --- kahramanlar ---
for dil, d in (("TR", TR), ("EN", EN)):
    for h, u in UZ.items():
        for ek in ("passive", "passiveS"):
            k = "hero.%s.%s" % (h, ek)
            var = sayilar(d[k])
            bek = [yuzde(u["asker"] - 1), u["kale"]] if h == "aldric" else [yuzde(u["menzil"] - 1), yuzde(u["kritik"])] if h == "sarya" \
                else [yuzde(u["hasar"] - 1)] if h == "velmora" else [yuzde(u["hasar"] - 1), yuzde(1 - u["bedel"])]
            sayac["sayi"] += 1
            if not all(b in var for b in bek):
                hatalar.append("%s %s: beklenen %s, metin %s" % (dil, k, bek, d[k]))
D("Sarya kritigi Kartal ve Ok Yagmuru'na uygulanir", K(r'this\.def\.id === "eagle" \|\| this\.branch === "arrowRain"\) && Math\.random\(\) < heroKule'))
D("Thorgar %20 Run Tasi'na uygulanir", K(r'tac\("run"\) \* 0\.1\) \* heroKule\("rune"') and K(r'this\.s\.damageBuff \* heroKule\("rune"'))
D("Thorgar metni yalniz kurma/yukseltme indirimi der", "yükseltme" in TR["hero.thorgar.passive"] and "upgrading" in EN["hero.thorgar.passive"])
D("kahraman buyulerinin her biri uygulanir", all(K(r'case "%s":' % s["id"]) for h in he.values() for s in h["spells"]))
D("Sarya 5 yildiz ustun buyusunun etkisi var", K(r"markT = ust \? \d+ : 10"))

# --- emanet, tac, takviye, run, ustalik, ganimet ---
D("emanet etkileri kodda", all(K(r'emanet(Guc|Deger)\("%s"' % k) or K(r'emanetGuc\("%s"\)' % k) for k in T["EMANET_DEGER"]))
for k, kat in (("kurt_disi", 0.2), ("haydut_muhru", 0.2), ("kuzgun_tuyu", 0.2), ("ejder_kalbi", 0.2), ("garrik_baltasi", 0.25), ("iskar_asasi", 0.2), ("buz_taci", 0.3)):
    D("emanet %s katsayisi metindeki degerle ayni" % k, abs(sabit(r'([\d.]+) \* emanetGuc\("%s"\)' % k) * 100 - T["EMANET_DEGER"][k]) < 1e-6)
D("kemik tac can", sabit(r'Math\.round\((\d+) \* emanetGuc\("kemik_tac"\)\)') == T["EMANET_DEGER"]["kemik_tac"])
for k, v in T["TAC"].items():
    if "kule" in v:
        D("tac %s kule hasarina uygulanir" % k, K(r"tacKule\(this\.def\.id\)"))
    elif k != "run":
        D("tac %s uygulanir" % k, K(r'tac\("%s"\)' % k))
D("tac.run adimi", T["TAC"]["run"]["adim"] == sabit(r'tac\("run"\) \* ([\d.]+)') * 100)
for k in ("kahraman", "buyu"):
    D("tac %s adimi" % k, K(r"tac\(\"%s\"\) \* TAC\.%s\.adim" % (k, k)))
D("tac ekonomi adimi", sabit(r'tac\("ekonomi"\) \* (\d+)') == T["TAC"]["ekonomi"]["adim"])
for k in ("tk.sandik.k", "tk.sandik.d"):
    S(k, T["TAKVIYE"]["sandik"]["altin"])
for k in ("tk.sur.k", "tk.sur.d"):
    S(k, T["TAKVIYE"]["sur"]["can"])
D("usta yuvalari Altin ve Efsane", K(r"u >= 3 \? 1 : 0\) \+ \(u >= 4"))
D("kisla ustaligi/ates runu asker hasarina uygulanir", len(re.findall(r'x \* d\.k \* kuleEk\("barracks"\)', KAYNAK)) == 2)
D("etkisiz run notu gosterilir", bool(re.search(r"runNotu\(sec, r\.t\)", PENCERE)))
D("run birlesimi uc tane", bool(re.search(r"g\.n >= 3", PENCERE)))
for dil, d in (("TR", TR), ("EN", EN)):
    for y, anahtar in ((1, "gel.dalD.saldiri"), (1, "gel.dalD.savunma"), (1, "gel.dalD.buyu")):
        kod = {"gel.dalD.saldiri": r"([\d.]+) \* dalDeger\(a\.saldiri\)", "gel.dalD.savunma": r"([\d.]+) \* dalDeger\(a\.savunma\)", "gel.dalD.buyu": r"([\d.]+) \* dalDeger\(a\.buyu\)"}[anahtar]
        sayac["sayi"] += 1
        if yuzde(sabit(kod)) not in sayilar(d[anahtar]):
            hatalar.append("%s %s" % (dil, anahtar))
S("gel.y3d", yuzde(sabit(r"buyuGuc: \(y >= 3 \? ([\d.]+)") - 1))
S("gan.takim", yuzde(sabit(r"gn\.takim \? ([\d.]+)") - 1))
S("gan.olasilikIc", 45, 65)
D("ganimet ek ozellik araligi %45-65", K(r"0\.45 \+ Math\.random\(\) \* 0\.2"))
D("ganimet ozellikleri uygulanir", all(K(r"\b(gn|carp)\??\.%s\b|\.%s / 100|g\.%s\b" % (k, k, k)) for k in T["GANIMET_DEGER"]))

# --- hava, mekanik, mod, gunluk kurallar ---
S("hava.gece.d", yuzde(1 - sabit(r"\) hv = (0\.\d+);")))
S("hava.kis.d", yuzde(1 - sabit(r'hava === "kis" \? (0\.\d+) : 1')), yuzde(1 - sabit(r'hv === "kis" \|\| hv === "firtina"\) \? (0\.\d+)')))
S("hava.firtina.d", yuzde(sabit(r'hv === "firtina" \? ([\d.]+) : 1') - 1), yuzde(1 - sabit(r'hv === "kis" \|\| hv === "firtina"\) \? (0\.\d+)')))
S("mech.anvil", sabit(r"a\.orsT = (\d+)"))
for k in ("mech.shrine", "mech.shrineEffect"):
    S(k, yuzde(sabit(r"\}\[this\.def\.id\] \? ([\d.]+) : 1\)") - 1))
zm = re.search(r"kahramanca: \[([\d.]+), ([\d.]+)\], demir: \[([\d.]+), ([\d.]+)\]", KAYNAK)
S("mode.kahramanca.d", yuzde(float(zm.group(1)) - 1), yuzde(float(zm.group(2)) - 1))
S("mode.demir.d", yuzde(float(zm.group(3)) - 1))
S("daily.k.kitlik.d", yuzde(1 - sabit(r'kural\("kitlik"\) \? ([\d.]+)')))
S("daily.k.akin.d", yuzde(sabit(r'kural\("akin"\) \? ([\d.]+)') - 1))
S("daily.k.cam.d", sabit(r'kural\("cam"\) \? (\d+)'))
S("daily.k.devler.d", yuzde(sabit(r'kural\("devler"\) \? ([\d.]+)') - 1))
D("elit: her bes dusmandan biri", K(r"% 5 === 0 \? fs\["))
S("akin.d"); D("akin alti dalga", sabit(r"AKIN_DALGA = (\d+)") == 6 and "Altı" in TR["akin.d"] and "Six" in EN["akin.d"])
for k, n, onek in (("weekly", 150, "haftalik"), ("akin", 30, "akin"), ("daily", 40, "gunluk")):
    # kart sayfasındaki ödül doğrudan hzOdul'dan yazılır: kartla verilen aynı mı
    D(k + " karttaki hazine", ("od(%d, ELMAS.%s)" % (n, onek)) in open("kaynak/ana_ekran.js", encoding="utf-8").read())
    if k + ".reward" in TR and k != "daily":
        D(k + ".reward {h}", "{h}" in TR[k + ".reward"] and "{h}" in EN[k + ".reward"])
    D("%s odulu kodda %d hazine" % (k, n), K(r'etk === "%s"[\s\S]{0,420}?t\.treasure \+= hzOdul\(%d\)\)' % (onek, n)))
S("yuk.ip.2", sabit(r"var ka = (\d+)"))
S("hud.branchLocked", sabit(r"var ka = (\d+)"))
S("yuk.ip.3", sabit(r"!s\.branch && this\.stage\.id >= (\d+)\) \{"))
S("weekly.locked", sabit(r"haftalikAcik\(\) \{\s*return \(P\(\)\.bestStars\[(\d+)\]"))
S("akin.locked", sabit(r"akinAcik\(\) \{\s*return \(P\(\)\.bestStars\[(\d+)\]"))
S("map.endlessLocked", sabit(r"cag1Bitti\(\) \{\s*return \(P\(\)\.bestStars\[(\d+)\]"))
S("glory.slot2", sabit(r"cag1Bitti\(\) \{\s*return \(P\(\)\.bestStars\[(\d+)\]"))
S("map.eraLocked") ; D("2. cag yildiz sarti parametreyle yazilir", "{n}" in TR["map.eraLocked"])
S("enemy.ram.desc", Te["ram"]["castleDamage"])
S("enemy.boneGiant.desc", Te["boneGiant"]["split"]["count"])
D("balcik ikiye bolunur", Te["swampSlime"]["split"]["count"] == 2)
D("ates iblisi atese bagisik", "fire" in Te["fireImp"]["immune"])
D("buz trolu buza bagisik, yaniyorsa iyilesmez", "ice" in Te["iceTroll"]["immune"] and K(r"this\.def\.regen && this\.hp < this\.maxHp && t\.burnT <= 0"))
D("hayalet ve koc askerle durdurulamaz", Te["ghost"].get("unblockable") and Te["ram"].get("unblockable"))
D("iskelet yanmiyorsa kalkar", K(r"!e\.reached && e\.status\.burnT <= 0"))
D("yanan dusmana buz = buhar", K(r't === "ice" && s\.burning\) i = "steam"'))
for k, u in (("feat.haftalik.d", 5), ("feat.akinci.d", 20), ("feat.seri.d", 7), ("feat.demir_irade.d", 10), ("feat.sonsuz.d", 30), ("feat.yuz_kule.d", 100),
             ("feat.bin_dusman.d", 1000), ("feat.kombo.d", 100), ("feat.dal_ustasi.d", 10), ("feat.zengin.d", 20000), ("feat.hayatta_kal.d", 2), ("feat.tam_yildiz.d", 8)):
    S(k, u)
S("glory.featCount", T["ELMAS"]["basarim"])
S("endless.r2", 5) ; S("endless.r3", 20)
D("sonsuz her 5 dalgada komutan, 20'de rozet", K(r"w % 5 === 0\) groups\.push\(\{ enemy: bosslar") and K(r"if \(dalga >= 20\)"))
S("rh.hz.0") ; D("egitim: 40 hazine olcegi = 50 deneyim", bool(re.search(r"EG = yuvarlak\(\(40 \* HZ \* EX\) / 50\)", PENCERE)))
S("etk.okcu.d", sabit(r"sure = (\d+),"))
D("seri odulu buyumez: metin buyur demiyor", "ödül büyür" not in TR["rh.z1.2"] and "reward grows" not in EN["rh.z1.2"])

toplam = sum(sayac.values()) - sayac["sozluk"]
print("iddia kontrolu: %d sayi (TR+EN), %d davranis; sozluk esligi: %d anahtar" % (sayac["sayi"], sayac["davranis"], sayac["sozluk"]))
for h in hatalar:
    print("TUTMUYOR:", h)
print("SONUC:", "%d tutmayan" % len(hatalar) if hatalar else "hepsi tutuyor")
sys.exit(1 if hatalar else 0)
