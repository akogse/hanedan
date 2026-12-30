"""N143/N148 denge: kozmetiksiz bot sefer bölümlerini ücretsiz oyuncunun elindeki her şeyle oynar.
Kale canı gerçek; son direniş, reklam, elmaslı canlanma ve kozmetik YOK.
Kullanır: iki kahraman büyüsü, kahramanı yönlendirme (pasif yetenek kendiliğinden), taç ağacı, yetenek ağacı, kahraman yıldızı,
rün, emanet, ganimet, kule ustalığı, yer bonusu, kazanılan hazine/elmasla takviye, kışla, maden, kartal, dal, füzyon, erken dalga.
İlerleme varsayımı: önceki her bölüm bir kez 3 yıldızla geçilmiş (başarım, meydan, rozet, etkinlik ödülü sayılmaz).
Bölüm başına STRATEJILER sırayla denenir, ilk zaferde durur; her deneme raporlanır.
Kullanım: python -u araclar/bot32.py [1,2,...] [--hepsi] [--json dosya]   (çıkış 0 = hepsi geçildi)
N152-8 ORTA OYUNCU: `--orta` (varsayılan bölümler 1-8): ilk kez oynayan, sistemleri geç keşfeden oyuncu. Rastgele kule türü ve yeri, rün/emanet/taç ağacı/
yetenek ağacı/kahraman yıldızı/takviye/füzyon/maden/bomba YOK, ganimet yalnız giyilir (geliştirilmez), büyü ancak kale tehlikedeyse ve geç,
dal yalnız 6. bölümden sonra, kahramanı yönlendirmez. Bölüm başına 3 deneme (farklı rastgele tohum); ilk denemede geçme oranı ayrıca yazılır.
Çıkış 0 = ilk 8 bölümün hepsi (en çok 3 denemede) geçildi.
--deneme=N deneme sayısı; --zorK=0.9 YALNIZ ÖLÇÜM için bölümün düşman canını geçici çarpar (oyun verisi değişmez)."""
import functools, http.server, json, os, socketserver, sys, threading
try:
    import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)  # BELOW_NORMAL (N181)
except Exception: pass
from playwright.sync_api import sync_playwright
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding='utf-8')

# kahraman: None = bu bölümde açık olanlardan sırayla (0 = ilk seçilen). plan: kule karışımı. dal: hangi dal.
ORTA_DENEME = [dict(orta=1, plan='rastgele', k=0, dal=0, maden=0, fz=0), dict(orta=1, plan='rastgele', k=0, dal=0, maden=0, fz=0), dict(orta=1, plan='rastgele', k=0, dal=0, maden=0, fz=0)]
STRATEJILER = [
    dict(k=0, plan='dengeli', dal=0, maden=1, fz=1),
    dict(k=1, plan='alan', dal=1, maden=1, fz=1),
    dict(k=2, plan='zirh', dal=0, maden=0, fz=0),
    dict(k=3, plan='kisla', dal=1, maden=1, fz=1),
    dict(k=0, plan='alan', dal=0, maden=0, fz=1, derin=1),
    dict(k=1, plan='dengeli', dal=1, maden=1, fz=0, derin=1),
    dict(k=2, plan='kisla', dal=0, maden=1, fz=1, bekle=1),
    dict(k=3, plan='zirh', dal=1, maden=1, fz=1, derin=1),
    dict(k=0, plan='kisla', dal=0, maden=1, fz=0, derin=1, nobet=1),
    dict(k=1, plan='zirh', dal=0, maden=1, fz=1, bekle=1, nobet=1),
]

JS = """async ([sid, st]) => {
  const g = window.__game, O = !!st.orta;
  // N388: orta oyuncu da ILERLER: kalici guclendirmelerin (tac, yetenek, yildiz, run, emanet, ganimet) bir payini kullanir
  const ILR = Math.min(sid, 33);   // Kizil Ay (199): oyuncu 32 bolumu bitirmis sayilir
  const GP = !O ? 1 : st.gp != null ? st.gp : sid <= 4 ? 0 : sid <= 8 ? .3 : sid <= 16 ? .5 : .65;
  g.loop.wake(); g.scene.getScenes(true).forEach(x => x.scene.key !== 'Arka' && g.scene.stop(x.scene.key));
  await new Promise(r => setTimeout(r, 300));
  const B = g.scene.getScene('Battle'), P0 = Object.getPrototypeOf(B);
  localStorage.clear(); it('tr'); const s = P();
  window.__taban ??= JSON.stringify(s); for (const k of Object.keys(s)) delete s[k]; Object.assign(s, JSON.parse(window.__taban));
  Object.assign(s, { lang: 'tr', identity: 'commander', kingdom: 'Test', sefer: 2, hero: 'velmora', ilkKahraman: 'velmora', mapSeen: 40 });
  s.bestStars = {}; if (sid === 199) s.mektup = [...MEKTUP_BOLUM];
  s.secim = Object.assign({ 3: 1, 7: 3, 11: 5, 19: 9, 23: 11, 27: 13 }, window.__OLC_SECIM || {});   // N209: resim_olc_hepsi dönüş haritası seçimi
  s.rehber = { ilk: 1, z1: 1, z2: 1, z3: 1, z8: 1, hz: 1, el: 1 }; s.seenTowers = Object.keys(oe); s.seenEnemies = Object.keys(Te);
  s.tutorialDone = { basics: 1, hero: 1, spell: 1, rally: 1, branch: 1, combo: 1, burn: 1, mine: 1, flying: 1, fusion: 1 };
  s.perdeGor = { 1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1, 8: 1 };
  let t = 12345 + (st.no || 0) * 7919; Math.random = () => ((t = (t * 1664525 + 1013904223) >>> 0) / 4294967296);
  j(); seferKur();

  // ---- ilerleme: önceki bölümlerin ücretsiz kazanımları ----
  let hazine = 0, elmas = 0, olum = 0; const xpB = [0], runler = [];
  Object.assign(s, { canta: [], giyili: {}, runler: [], runTak: {}, emanetler: [], emanetTakili: [], emanetKademe: {}, tac: {}, agac: {}, heroYildiz: {}, heroXp: {}, ustalik: {} });
  for (let i = 1; i < ILR; i++) {
    const st_ = ce[i - 1], boss = !!st_.bossName;
    let x = 30; for (const w of st_.waves) for (const q of w.groups) { x += (Te[q.enemy]?.xp || 0) * q.count; olum += q.count; }
    xpB[i] = x;
    for (const f of za(i, 0, 3).rewards) { hazine += f.treasure || 0; elmas += f.diamonds || 0; }
    if (boss) elmas += ELMAS.bossIlk;
    ganimetDus(st_, 3, 'normal', null);
    // rün: boss ilk zaferi 2. seviye, diğerlerinde %40 (beşte iki) 1. seviye
    if ((!O || GP >= .5) && (boss || i % 5 === 1 || i % 5 === 3)) runler.push({ t: ['ates', 'simsek', 'kalkan', 'ayaz', 'zehir', 'altin'][runler.length % 6], s: boss ? 2 : 1 });
    s.bestStars[i] = 3;
  }
  const acik = vt.filter(h => kahramanAcik(h)).sort((a, b) => kahramanKatilim(a) - kahramanKatilim(b));
  const h = acik[st.k % acik.length]; s.hero = h;
  for (const q of acik) s.heroXp[q] = 0;
  for (let i = kahramanKatilim(h); i < ILR; i++) s.heroXp[h] += xpB[i];
  const flying = bolumBul(sid).waves.some(w => w.groups.some(q => Te[q.enemy]?.flying));
  // taç ağacı: seviye n bedeli n yıldız
  let puan = Math.floor(tacPuan() * GP);
  const onc = ['kale', 'ekonomi', 'okcu', 'ates', 'buyu', 'kahraman', 'firtina', 'balista', 'buz', 'simya', 'kartal', 'run', 'kisla'];
  // N388: orta oyuncu yildizini 13 dala birer birer dagitmaz (oyle dagitinca hicbir dal 3. seviyeye varmiyor, tekrardan gelen hazine harcanamiyordu):
  // kullandigi kuleleri sirayla 3'e cikarir, sonra digerlerine gecer
  if (O) for (const k of ['okcu', 'ates', 'kale', 'buz', 'kahraman', 'firtina', 'ekonomi', 'balista', 'simya', 'kisla', 'buyu', 'run', 'kartal']) for (let lv = 1; lv <= 3 && puan >= lv; lv++) { s.tac[k] = lv; puan -= lv; }
  else for (let lv = 1; lv <= 3; lv++) for (const k of onc) if (puan >= lv) { s.tac[k] = lv; puan -= lv; }
  // yetenek ağacı
  let ap = Math.floor(agacPuan(h) * GP); const ag = { saldiri: 0, savunma: 0, buyu: 0 };
  for (let n = 0; n < 12 && ap > 0; n++) { const d = ['buyu', 'saldiri', 'savunma'][n % 3]; if (ag[d] < 4) { ag[d]++; ap--; } }
  s.agac[h] = ag;
  // emanet (yuva sayısı kadar)
  s.emanetler = GP < .5 ? [] : Object.keys(EMANET).filter(k => EMANET[k] < sid);
  const eo = ['kemik_tac', flying ? 'kuzgun_tuyu' : 'iskar_asasi', 'garrik_baltasi', 'iskar_asasi', 'haydut_muhru', 'ejder_kalbi', 'buz_taci', 'kurt_disi', 'kuzgun_tuyu'];
  s.emanetTakili = [...new Set(eo)].filter(k => s.emanetler.includes(k)).slice(0, emanetYuva());
  // hazine: takviye parası ayrılır, sonra kahraman yıldızı, emanet bronzu, ganimet geliştirme
  s.treasure = hazine; s.diamonds = elmas;
  const tk = [];
  if (sid > 1 && !O) for (const k of ['sandik', 'sur', 'bomba']) { const bd = TAKVIYE[k].bedel; if (s.treasure >= (bd.treasure || 0) && s.diamonds >= (bd.diamonds || 0)) { s.treasure -= bd.treasure || 0; s.diamonds -= bd.diamonds || 0; tk.push(k); } }
  s.heroYildiz[h] = 1; if (O) (s.treasure = Math.floor(s.treasure * GP), s.diamonds = Math.floor(s.diamonds * GP));
  while (s.heroYildiz[h] < 5 && s.diamonds >= YILDIZ_BEDEL[s.heroYildiz[h]]) { s.diamonds -= YILDIZ_BEDEL[s.heroYildiz[h]]; s.heroYildiz[h]++; } // oyunda yildiz ELMASLA alinir
  for (const k of s.emanetTakili) if (s.treasure >= KADEME_BEDEL[0].treasure) { s.treasure -= KADEME_BEDEL[0].treasure; s.emanetKademe[k] = 1; }
  // N388: hazineyle guclenme. farm = takilinca son bolumlere kac kez donup oynadigi
  if (st.farm) { s.treasure += Math.floor(st.farm) * gi(Math.max(1, ILR - 1)).treasure; s.heroXp[h] += Math.floor(st.farm) * (xpB[ILR - 1] || 0); }   // tekrar kahramana deneyim de verir
  if (GP > 0) for (let n = 0; n < 400; n++) {
    const a = ['okcu', 'ates', 'firtina', 'balista', 'buz', 'simya', 'kahraman', 'kisla'].filter(k => tac(k) >= TAC_YILDIZ && tac(k) < TAC[k].son).map(k => [k, tacBedel(k, tac(k))]).sort((x, y) => x[1] - y[1])[0];
    if (!a || s.treasure * .7 < a[1]) break;      // bir kisim ganimet/egitime kalir
    s.treasure -= a[1]; s.tac[a[0]] = tac(a[0]) + 1;
  }
  for (const y of GANIMET_YUVA) {
    const en = s.canta.filter(q => q.h === h && q.y === y).sort((a, b) => b.q - a.q)[0];
    if (en) giyili(h)[y] = en.id;
  }
  for (let n = 0; n < Math.floor(30 * (O ? GP * .5 : 1)); n++) { let oldu = false; for (const y of GANIMET_YUVA) { const q = giyili(h)[y] && ganimetBul(giyili(h)[y]); if (q && ganimetGelistir(q)) oldu = true; } if (!oldu) break; }
  // rün birleştir (üç aynı -> bir üst) ve tak
  for (let oldu = true; oldu;) { oldu = false; for (const r of runler) { const es = runler.filter(q => q.t === r.t && q.s === r.s); if (es.length >= 3 && r.s < 4) { for (const q of es.slice(0, 3)) runler.splice(runler.indexOf(q), 1); runler.push({ t: r.t, s: r.s + 1 }); oldu = true; break; } } }
  // kule ustalığı: önceki bölümlerin ölümleri türlere dağılmış
  for (const [k, o] of Object.entries({ archer: .3, fire: .2, ballista: .15, frost: .1, storm: .15, alchemist: .1 })) s.ustalik[k] = Math.round(olum * o);
  runler.sort((a, b) => b.s - a.s);
  const tak = (hedef, turler) => { const n = runYuvaSay(hedef), a = []; for (const tr of turler) { if (a.length >= n) break; const i = runler.findIndex(q => q.t === tr); if (i >= 0) a.push(runler.splice(i, 1)[0]); } if (a.length) s.runTak[hedef] = a; };
  tak('h:' + h, ['ates', 'simsek', 'kalkan']);
  for (const k of ['archer', 'fire', 'storm', 'ballista', 'alchemist', 'frost']) tak(k, ['ates', 'ayaz', 'zehir', 'simsek', 'altin']);
  j();

  const durum = { tac: { ...s.tac }, kahSv: Ne(s.heroXp[h]), esya: GANIMET_YUVA.map(y => { const q = giyili(h)[y] && ganimetBul(giyili(h)[y]); return q ? q.q + ':' + q.lv : '-'; }).join(' '), hazine: s.treasure, zafer: gi(Math.max(1, ILR - 1)).treasure };   // olcum raporu: guclenme gercekten uygulandi mi
  // ---- savaş ----
  Object.getPrototypeOf(g.scene.getScene('Hud')).modal = () => Promise.resolve();
  const create = P0.create; let hazir = false;
  P0.create = function (...a) { create.apply(this, a); g.loop.sleep(); hazir = true; };
  g.scene.start('Battle', { stageId: sid, takviye: tk });
  for (let i = 0; i < 900 && !hazir; i++) await new Promise(r => setTimeout(r, 100));
  P0.create = create;
  if (!hazir) return { hata: 'savaş açılmadı' };
  const sc = g.scene.getScene('Battle'); sc.ikinciSans = true;
  // N188 (yalnız ölçüm): st.yuva = [[x,y],...] verilirse bölümün yuvaları geçici bununla değiştirilir (oyun verisi değişmez; yeni yuva düzeni denge ölçümü)
  if (st.yuva) sc.stage.buildSpots = st.yuva.map(q => ({ x: q[0], y: q[1] }));
  // N190 (yalnız ölçüm): st.yol = [[[x,y],...],...] verilirse bölümün yolları geçici bununla değiştirilir (düzen tasarımı denge/ilk vuruş ölçümü; oyun verisi değişmez)
  if (st.yol) sc.paths = st.yol.map(p => new ks(p.map(q => ({ x: q[0], y: q[1] }))));
  const ILK = {}, DOGUM = new WeakMap();
  // deneysel (yalnız ölçüm): --zorK ile bölümün düşman can katsayısı geçici olarak çarpılır; her denemede aslına döner
  { const tb = sc.stage.tablo; if (tb) { window.__zor0 ??= {}; window.__zor0[tb.img] ??= tb.zor ?? 1; tb.zor = window.__zor0[tb.img] * (st.zorK || 1); } }
  // açılıştaki süs zamanlayıcıları atılır; savaş içindekiler (füzyon, büyünün ikinci vuruşu) saatle birlikte işler
  sc.time.preUpdate(1e7, 0); sc.time.removeAllEvents(); sc.time.preUpdate(1e7, 0);
  const yakin = (s, r) => { let n = 0; for (const P of sc.paths) for (let k = 0; k < P.pts.length; k += 3) { const q = P.pts[k]; if ((q.x - s.x) ** 2 + ((q.y - s.y) * 1.15) ** 2 < r * r) n++; } return n; };
  const kap = sc.stage.buildSpots.map((s, i) => ({ i, n: yakin(s, 300) })).sort((a, b) => b.n - a.n);
  const maden = new Set(O ? [] : sc.stage.mineSpots), sira = kap.filter(k => !maden.has(k.i)).map(k => k.i);
  // takilip geri donen oyuncu (farm) ogrenmistir: yola yakin yuvayi yeg tutar, guclendirdigi kuleyi daha cok kurar. Ilk gelen oyuncu gelisiguzel oynar.
  if (O && st.farm) { const e_ = Object.fromEntries(kap.map((k, n) => [k.i, n + Math.random() * kap.length * .6])); sira.sort((a, b) => e_[a] - e_[b]); }
  else if (O) sira.sort(() => Math.random() - 0.5); // yeri gelişigüzel seçer
  const PLAN = {
    dengeli: ['archer', 'fire', 'barracks', 'frost', 'ballista', 'storm', 'alchemist', 'archer', 'eagle', 'fire', 'rune'],
    alan: ['fire', 'archer', 'storm', 'fire', 'alchemist', 'barracks', 'frost', 'storm', 'rune', 'fire', 'eagle'],
    zirh: ['ballista', 'alchemist', 'barracks', 'ballista', 'archer', 'frost', 'storm', 'ballista', 'rune', 'fire'],
    kisla: ['barracks', 'archer', 'fire', 'barracks', 'storm', 'frost', 'archer', 'ballista', 'barracks', 'fire', 'rune', 'alchemist'],
  };
  let tur = O ? [] : PLAN[st.plan].filter(x => sc.availableTowers().includes(x));
  if (O) { const av = sc.availableTowers().filter(x => x !== 'mine'); const guclu = av.filter(x => Object.entries(TAC).some(([k, d]) => d.kule === x && tac(k) > TAC_YILDIZ)); for (let q = 0; q < 40; q++) { const h_ = st.farm && guclu.length && Math.random() < .6 ? guclu : av; tur.push(h_[Math.floor(Math.random() * h_.length)]); } }
  else if (flying) { const u = ['eagle', 'storm', 'archer'].find(x => sc.availableTowers().includes(x)); tur.splice(2, 0, u); }
  else if (!O) tur = tur.filter(x => x !== 'eagle');
  let ti = 0, step = 0;
  const kurulu = () => sc.towers.filter(Boolean);
  const kur = (i, x) => { const c = oe[x].levels[0].cost; if (sc.gold < c) return false; sc.gold -= c; sc.placeTower(i, x, 1, undefined, true); return true; };
  const hamle = () => {
    // maden: birkaç kule kurulduktan sonra, savaşın başında
    if (!O && st.maden && sc.availableTowers().includes('mine') && kurulu().length >= 3 && sc.waves.index < sc.waves.total * 0.6) {
      for (const i of maden) { const m_ = sc.towers[i]; if (!m_) { kur(i, 'mine'); return; } if (m_.def.id === 'mine' && m_.level < 3 && !(m_.insaT > 0)) { const c = m_.def.levels[m_.level].cost; if (sc.gold >= c) { sc.gold -= c; m_.upgrade(); return; } } }
    }
    const bos = sira.filter(i => !sc.towers[i]);
    const dolu = sira.length - bos.length;
    if (bos.length && (dolu < Math.ceil(sira.length * (st.derin ? 0.35 : 0.55)) || Math.random() < (st.derin ? 0.2 : 0.45))) {
      const x = tur[ti % tur.length];
      let i = bos[0];
      if (x === 'rune') i = bos.map(q => ({ q, n: kurulu().filter(t_ => Math.hypot(t_.x - sc.stage.buildSpots[q].x, t_.y - sc.stage.buildSpots[q].y) < 260).length })).sort((a, b) => b.n - a.n)[0].q;
      if (kur(i, x)) ti++;
      return;
    }
    let en = null;
    for (const i of sira) { const t_ = sc.towers[i]; if (t_ && t_.level < 3 && !t_.branch && !(t_.insaT > 0) && (!en || t_.level < en.level)) en = t_; }
    if (en) { const c = en.def.levels[en.level].cost; if (sc.gold >= c) { sc.gold -= c; en.upgrade(); } return; }
    const uc = kurulu().filter(t_ => t_.level === 3 && !t_.branch && !(t_.insaT > 0) && !t_.birlesiyor && t_.def.id !== 'mine');
    if (!O && st.fz && sc.stage.id >= 17) for (const a of uc) for (const b of uc) {
      if (a === b) continue; const f = fuzyonTuru(a.def.id, b.def.id); if (!f || Math.hypot(b.x - a.x, (b.y - a.y) * 1.15) > 340) continue;
      // N207: hava dalgalı bölümde füzyon hava savunmasını (fırtına/kartal/okçu) kurban etmez: ortak kule yok olur, füzyon kuleleri çoğunlukla yalnız yer (b24 d7: fırtına yenip 58 gargoyl sızdı)
      if (flying && st.fzhava !== 0 && ['storm', 'eagle', 'archer'].some(x => a.def.id === x || b.def.id === x)) continue;
      const d = DAL['fz_' + f]; if (sc.gold >= d.cost) { sc.gold -= d.cost; sc.fuzyonYap(a.spot, b.spot, 'fz_' + f); return; }
    }
    for (const t_ of kurulu()) if (t_.branch?.startsWith('fz_') && !t_.branch.endsWith('2') && !(t_.insaT > 0)) { const d = DAL[t_.branch + '2']; if (d && sc.gold >= d.cost) { sc.gold -= d.cost; t_.takeBranch(t_.branch + '2'); return; } }
    if (sc.stage.id >= (O ? 6 : ka)) for (const t_ of uc) { const br = t_.def.branches, d = br?.[st.dal % br.length], c = d && DAL[d.id]?.cost; if (c && sc.gold >= c) { sc.gold -= c; t_.takeBranch(d.id); return; } }
    for (const i of maden) { const m_ = sc.towers[i]; if (sc.stage.id >= ka && st.maden && m_ && m_.level === 3 && !m_.branch && !(m_.insaT > 0)) { const d = m_.def.branches[0], c = DAL[d.id]?.cost; if (c && sc.gold >= c + 300) { sc.gold -= c; m_.takeBranch(d.id); return; } } }
  };
  const canli = () => sc.enemies.filter(e => e.alive);
  const kalan = e => e.path.length - e.dist;
  const kume = (es, r) => es.map(e => ({ e, v: es.filter(q => Math.hypot(q.x - e.x, q.y - e.y) < r).reduce((a, q) => a + q.hp, 0), n: es.filter(q => Math.hypot(q.x - e.x, q.y - e.y) < r).length })).sort((a, b) => b.v - a.v)[0];
  let buyuSay = 0, bombaSay = 0;
  const buyu = () => {
    const hr = sc.hero, es = canli();
    if (!hr.alive || !es.length) return;
    // orta oyuncu: büyüyü geç keşfeder; yalnız kale yarıdan azsa ve nadiren basar
    if (O && !(sc.castleHp < sc.castleMax * 0.5 && Math.random() < 0.15)) return;
    for (let i = 0; i < 2; i++) {
      if (!sc.spellUnlocked(i) || hr.spellCd[i] > 0) continue;
      const d = hr.def.spells[i], r = d.radius || 160, tehlike = es.some(e => e.boss || kalan(e) < 500);
      let q = null;
      if (d.id === 'royalGuard' || d.id === 'shieldWall') {
        const yer = es.filter(e => !e.flying && !e.def.unblockable).sort((a, b) => kalan(a) - kalan(b))[0];
        if (yer && (es.length >= 4 || tehlike)) { const p = yer.path.at(Math.min(yer.path.length - 40, yer.dist + 70)); q = { x: p.x, y: p.y }; }
      } else if (d.id === 'huntersMark') {
        const b = es.slice().sort((a, b) => b.hp - a.hp)[0]; if (b.hp > 150 || b.boss) q = b;
      } else if (d.id === 'forgeFire') {
        const ks = kurulu().map(t_ => ({ t_, n: kurulu().filter(u => Math.hypot(u.x - t_.x, u.y - t_.y) <= r && es.some(e => Math.hypot(e.x - u.x, e.y - u.y) < (u.range || 280))).length })).sort((a, b) => b.n - a.n)[0];
        if (ks && ks.n >= 2) q = ks.t_;
      } else {
        const uygun = d.id === 'anvilStrike' ? es.filter(e => !e.flying) : es;
        const k = uygun.length && kume(uygun, r); if (k && (k.n >= 3 || k.e.boss || tehlike)) q = k.e;
      }
      if (q) { sc.castSpell(i, q.x, q.y); buyuSay++; }
    }
  };
  const bomba = () => {
    if (O || !sc.bomba) return;
    const es = canli(), yak = es.filter(e => kalan(e) < 450);
    if (!(yak.length >= 5 || yak.some(e => e.boss) || (yak.length && sc.castleHp <= sc.castleMax * 0.35))) return;
    sc.bomba = 0; bombaSay++;
    for (const q of es) if (q.alive) sc.combat.hit(q, q.maxHp * (q.def.boss ? 0.15 : 0.6) + 40, { kind: 'magic', element: 'none', ignoreShieldAura: true });
  };
  const kahraman = () => {
    const hr = sc.hero; if (!hr.alive || O) return;
    const es = canli().filter(e => !e.flying || hr.def.ranged);
    let p = null;
    if (es.length && !st.nobet) {
      // kaleye en yakın düşmanın yolunda, biraz önünde durur
      const e = es.slice().sort((a, b) => kalan(a) - kalan(b))[0];
      p = e.path.at(Math.min(e.path.length - 60, e.dist + (hr.def.ranged ? 160 : 50)));
    } else { const P = sc.paths[0]; p = P.at(P.length - 480); }
    if (hr.hp < hr.maxHp * 0.25) { const P = sc.paths[0]; p = P.at(P.length - 200); }
    if (Math.hypot(hr.guardX - p.x, hr.guardY - p.y) > 110) hr.moveTo(p.x, p.y);
  };
  const bitti = () => sc.waves.index + 1 >= sc.waves.total && !sc.waves.spawning && !sc.enemies.length && step > 200;
  let bosluk = 0;
  // N207 (yalniz olcum): st.teshis=1 -> dalga basina kule/kisla/asker dokumu, dusman isi haritasi, kale hasar olaylari, dalga basina dusman turleri
  const TS = st.teshis ? { waves: sc.stage.waves.map(w => w.groups.map(g => g.enemy + 'x' + g.count + (g.delay ? '@' + g.delay : '') + (g.boss ? '!' : ''))), dalga: [], isi: {}, hasar: [], oldu: {}, uzak: {} } : null; let tsW = -1, tsHp = sc.castleHp;
  const tsKaydet = () => { const bar = kurulu().filter(t_ => t_.def.id === 'barracks').map(t_ => ({ spot: t_.spot, lv: t_.level, rally: t_.rally && [Math.round(t_.rally.x), Math.round(t_.rally.y)], canli: t_.soldiers.filter(a => a.alive).length + '/' + t_.soldiers.length }));
    TS.dalga.push({ w: sc.waves.index + 1, sn: Math.round(step / 20), hp: Math.round(sc.castleHp), altin: Math.round(sc.gold), kule: kurulu().map(t_ => t_.spot + ':' + t_.def.id + t_.level + (t_.branch ? '*' : '')), kisla: bar,
      dusman: (() => { const o = {}; for (const e of canli()) o[e.def.id] = (o[e.def.id] || 0) + 1; return o; })() }); };
  try {
    while (step < 120000 && !sc.ended && sc.castleHp > 0 && !bitti()) {
      if (step % 10 === 0) { hamle(); buyu(); bomba(); }
      if (step % 20 === 0) kahraman();
      if (TS) {
        if (sc.waves.index !== tsW) { tsW = sc.waves.index; tsKaydet(); }
        if (step % 10 === 0) for (const e of canli()) { const k = Math.round(e.x / 80) + ',' + Math.round(e.y / 80), H = e.flying ? 'hava' : 'isi'; (TS[H] ??= {})[k] = (TS[H][k] || 0) + 1; }
        if (sc.castleHp < tsHp - 0.5) { const yak = canli().filter(e => kalan(e) < 200).map(e => e.def.id); TS.hasar.push({ w: sc.waves.index + 1, sn: Math.round(step / 20), hp: Math.round(sc.castleHp), yak }); tsHp = sc.castleHp; }
      }
      if (!sc.waves.spawning && !sc.enemies.length && sc.waves.index + 1 < sc.waves.total) {
        // erken çağrı altın verir; "bekle" stratejisi büyü dolsun diye 12 sn bekler
        if (!st.bekle || ++bosluk > 240) { sc.startNextWave(); bosluk = 0; }
      }
      for (const e of sc.enemies) { if (!DOGUM.has(e)) DOGUM.set(e, step); if (e.alive && !e.flying && e.hp < e.maxHp && !(e.pathIndex in ILK)) ILK[e.pathIndex] = { sn: +((step - DOGUM.get(e)) * 0.05).toFixed(1), dist: Math.round(e.dist), uz: Math.round(e.path.length), tur: e.def?.id || '' }; }
      const now = 1e7 + step * 50; sc.paused = false; sc.speed = 1 / (window.OYUN_TEMPO || 1);
      sc.time.preUpdate(now, 50); sc.time.update(now, 50); sc.update(now, 50); step++;
    }
  } catch (e) { return { hata: e.message + ' ' + (e.stack || '').split('\\n').slice(1, 4).join(' ') }; }
  return { durum, gecti: sc.castleHp > 0 && (sc.victory === true || bitti() || (sc.ended && sc.waves.index + 1 >= sc.waves.total)), kale: Math.max(0, Math.round(sc.castleHp)) + '/' + sc.castleMax, dalga: (sc.waves.index + 1) + '/' + sc.waves.total, sure: Math.round(step / 20), kule: kurulu().length + '/' + sc.stage.buildSpots.length,
    ilk: ILK, yolUz: sc.paths.map(p => Math.round(p.length)), kahraman: h, sv: Ne(s.heroXp[h]), yildiz: s.heroYildiz[h], guc: { pay: GP, tac: Object.values(s.tac).reduce((a, b) => a + b, 0), yetenek: Object.values(s.agac[h] || {}).reduce((a, b) => a + b, 0), emanet: s.emanetTakili.length, run: Object.keys(s.runTak).length }, buyu: buyuSay, bomba: bombaSay, teshis: TS && (tsKaydet(), TS) };
}"""

class Sessiz(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class Srv(socketserver.ThreadingMixIn, socketserver.TCPServer):
    daemon_threads = True
    def handle_error(self, *a): pass

TESHIS = None
def main():
    args = sys.argv[1:]
    hepsi = '--hepsi' in args
    cikti = args[args.index('--json') + 1] if '--json' in args else None
    orta = '--orta' in args
    sadece = {int(x) for x in next((a.split('=')[1] for a in args if a.startswith('--sadece=')), '').split(',') if x}  # yalnız bu deneme numaraları (ölçüm; örn. --sadece=2,6,10)
    yuva = json.load(open(args[args.index('--yuva') + 1], encoding='utf-8')) if '--yuva' in args else {}
    yol = json.load(open(args[args.index('--yol') + 1], encoding='utf-8')) if '--yol' in args else {}
    global TESHIS
    TESHIS = args[args.index('--teshis') + 1] if '--teshis' in args else None  # N207: telemetri dosya öneki
    ov = dict(q.split('=') for q in args[args.index('--ov') + 1].split(',')) if '--ov' in args else {}  # N207 (yalnız ölçüm): strateji anahtarlarını geçersiz kıl, örn. --ov fz=0,maden=0
    zk = next((float(a.split('=')[1]) for a in args if a.startswith('--zorK=')), 1.0)
    nden = next((int(a.split('=')[1]) for a in args if a.startswith('--deneme=')), 3)
    ids = [int(x) for x in args[0].split(',')] if args and args[0][0].isdigit() else list(range(1, 9) if orta else range(1, 33))
    srv = Srv(('127.0.0.1', 0), functools.partial(Sessiz, directory=KOK))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    kayit = json.load(open(os.path.join(KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
    kalan, hata, sonuc = [], [], {}
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--enable-gpu-rasterization'])

        def ac():
            cx = br.new_context(viewport={'width': 932, 'height': 430}, service_workers='block')
            pg = cx.new_page()
            pg.on('pageerror', lambda e: hata.append('pageerror ' + str(e.stack or e)[:400]))
            pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(kayit)))
            if os.environ.get('OLC_SECIM'): pg.add_init_script('window.__OLC_SECIM=' + os.environ['OLC_SECIM'])   # N220: derlenmiş bağlı oyunda dönüş seçimi
            pg.goto((os.environ.get('OLC_URL') or f'http://127.0.0.1:{srv.server_address[1]}') + '/index.html')   # N209: OLC_URL = resim_olc_hepsi kaplama sunucusu
            pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
            pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
            return cx, pg
        cx, pg = ac()
        for n_, sid in enumerate(ids):
            if n_ and n_ % 4 == 0:  # bellek: sayfa tazelenir
                cx.close(); cx, pg = ac()
            den = []
            for no, st in enumerate([dict(ORTA_DENEME[0], zorK=zk, **({'gp': float(os.environ['BOT_GP'])} if os.environ.get('BOT_GP') else {}), **({'farm': int(os.environ['BOT_FARM'])} if os.environ.get('BOT_FARM') else {}))] * nden if orta else [dict(q, zorK=zk, yuva=yuva.get(str(sid)), yol=yol.get(str(sid))) for q in STRATEJILER]):
                st = {**st, **{k_: (int(v_) if v_.lstrip('-').isdigit() else v_) for k_, v_ in ov.items()}}
                if sadece and (no + 1) not in sadece: continue
                r = pg.evaluate(JS, [sid, {**st, 'no': no, 'teshis': TESHIS}])
                if r.get('teshis'): json.dump(r.pop('teshis'), open(f'{TESHIS}_{sid}_d{no + 1}.json', 'w', encoding='utf-8'), ensure_ascii=False)
                # HATA paneli: oku, say, kaldır (bir sonraki denemenin sayımı temiz başlasın)
                panel = pg.evaluate("()=>{const d=document.getElementById('hataKutu'), t=d?.textContent||''; d?.remove(); return t}")
                den.append(r)
                print(sid, f'd{no + 1}', st['plan'], json.dumps(r, ensure_ascii=False), panel.replace(chr(10), ' | '), flush=True)
                if panel: hata.append(f'{sid}/d{no + 1} ' + panel.replace(chr(10), ' | ')[:400])
                if r.get('gecti') and not hepsi: break
            sonuc[sid] = den
            if not any(r.get('gecti') for r in den): kalan.append(sid)
            if cikti: json.dump(sonuc, open(cikti, 'w', encoding='utf-8'), ensure_ascii=False)
        br.close()
    srv.shutdown()
    if orta:
        ilk = [sid for sid in ids if sonuc[sid][0].get('gecti')]
        print(f'ORTA: ilk denemede geçilen {len(ilk)}/{len(ids)} {ilk}')
    print(f'geçilen {len(ids) - len(kalan)}/{len(ids)}; kalan {kalan}; hata {len(hata)} {sorted(set(hata))[:8]}')
    sys.exit(1 if kalan or hata else 0)

if __name__ == '__main__':
    main()
