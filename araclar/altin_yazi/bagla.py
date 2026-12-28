# 28 Ara: altin harf cizimi ve cam katmani koda bir kez baglanir (tekrar kosulmaz); HARF tablosu yenilemesi: python bagla.py tablo
import json, re, sys, os
K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); P = K + '/kaynak/oyun.js'; Q = K + '/kaynak/arayuz.js'
s = open(P, 'rb').read().decode(); a = open(Q, 'rb').read().decode(); T = 'const HARF = ' + json.dumps(json.load(open(K + '/araclar/altin_yazi/harf_olcu.json')), ensure_ascii=False) + ';'
if 'const HARF = ' in s: s = re.sub(r'const HARF = \{.*?\};', lambda m: T, s); open(P, 'wb').write(s.encode()); print('tablo'); sys.exit()
def d(o, n, kac=1):
    global s; assert s.count(o) == kac, (s.count(o), o[:80]); s = s.replace(o, n)
def e(o, n, kac=1):
    global a; assert a.count(o) == kac, (a.count(o), o[:80]); a = a.replace(o, n)
d('''    im.src = "assets/rakamlar_altin.webp";
  });
}
''', '''    im.src = "assets/rakamlar_altin.webp";
  });
}
// 28 Ara: dökme altın harfler (araclar/altin_yazi). Kısa altın yazılar (düğme, başlık, levha) rakamlarla aynı elden çizilmiş
// harflerle kurulur; uzun metin, parşömen ve renkli bilgi yazıları yazı tipinde kalır.
// girdi: [x, y, en, boy] atlas; en ve boy / büyük harf boyu; altın taban çizgisinden sarkması / büyük harf boyu
''' + T + '''
const HARF_BOY = 0.665, // büyük harf yüksekliği / yazı boyu (rakamla aynı göz boyu)
  HARF_COK = 44, // bundan uzun yazı cümledir
  HARF_KENAR = "#1a0d04";
var harfImg = null,
  harfSil = null,
  harfEn = {};
function harfYukle() {
  return new Promise((ok) => {
    let im = new Image();
    im.onload = () => {
      harfImg = im;
      harfSil = document.createElement("canvas");
      ((harfSil.width = im.width), (harfSil.height = im.height));
      let x = harfSil.getContext("2d");
      (x.drawImage(im, 0, 0), (x.globalCompositeOperation = "source-in"), (x.fillStyle = HARF_KENAR), x.fillRect(0, 0, im.width, im.height));
      ok();
    };
    im.onerror = () => ok();
    im.src = "assets/harfler_altin.webp";
  });
}
function harfMi(t) {
  if (!harfImg || !rakamImg || t.__harf === !1) return !1;
  let s = Array.isArray(t._text) ? t._text.join("\\n") : String(t._text ?? "");
  if (s.length > HARF_COK || !/\\p{L}/u.test(s) || /italic/.test(t.style.fontStyle)) return !1;
  if (!(t.__harf || t.__rol === "altin" || (!t.__rol && t._rakamRenk && rolBul(t._rakamRenk) === "altin"))) return !1;
  if (s.split("\\n").length > 2) return !1;
  for (let c of s) if (!/\\s/.test(c) && !HARF[c] && !RAKAM[c]) return !1;
  return !0;
}
function harfDiz(ctx, str, olc) {
  let fs = parseFloat((/(\\d+(?:\\.\\d+)?)px/.exec(ctx.font) || [0, 30])[1]),
    cap = fs * HARF_BOY,
    en = (x) => {
      let k = ctx.font + x,
        v = harfEn[k];
      if (!v) {
        let q = olc(x);
        v = harfEn[k] = [q.width, ((q.actualBoundingBoxRight ?? q.width) - (q.actualBoundingBoxLeft ?? 0)) / 2];
      }
      return v;
    },
    l = [...str],
    out = [],
    x = 0;
  l.forEach((c, i) => {
    let son = l[i + 1],
      g = son ? en(c + son)[0] - en(son)[0] : en(c)[0];
    if (HARF[c]) {
      let m = HARF[c],
        pay = fs * 0.028,
        gw = m[4] * cap;
      out.push({ h: !0, m, x: x + pay / 2 + en(c)[1] - gw / 2, alt: m[6] * cap, gw, gh: m[5] * cap });
      x += g + pay;
    } else if (RAKAM[c]) {
      let o = rakamOlcu(ctx, c);
      out.push({ m: o.m, x: x + (o.adv - o.gw) / 2, alt: o.alt * o.hD, gw: o.gw, gh: o.gh });
      x += o.adv;
    } else x += g;
  });
  out.en = x;
  return out;
}
function harfSatiri(ctx, str) {
  return ctx._harf && (!ctx._harfBas || str.trim() === ctx._harfBas);
}
''')
d('''  ctx.measureText = (str) => {
''', '''  ctx.imageSmoothingQuality = "high";
  ctx.measureText = (str) => {
    if (harfSatiri(ctx, str)) return { width: harfDiz(ctx, str, olc).en };
''')
d('''  let ciz = (str, x, y, kontur) => {
''', '''  let ciz = (str, x, y, kontur) => {
    if (harfSatiri(ctx, str)) {
      ctx.imageSmoothingQuality = "high";
      let r = Math.max(1, ctx.lineWidth * 0.3),
        rs = kontur ? rakamSiluet(HARF_KENAR) : null;
      if (kontur && !(ctx.lineWidth > 0)) return;
      for (let g of harfDiz(ctx, str, olc)) {
        let gx = x + g.x,
          gy = y + g.alt - g.gh,
          im = kontur ? (g.h ? harfSil : rs) : g.h ? harfImg : rakamImg;
        if (kontur) for (let a = 0; a < 8; a++) ctx.drawImage(im, g.m[0], g.m[1], g.m[2], g.m[3], gx + Math.cos((a * Math.PI) / 4) * r, gy + Math.sin((a * Math.PI) / 4) * r, g.gw, g.gh);
        else ctx.drawImage(im, g.m[0], g.m[1], g.m[2], g.m[3], gx, gy, g.gw, g.gh);
      }
      return;
    }
''')
d('''cumleMi(this._text))); // parşömende sayı da mürekkeptir
''', '''cumleMi(this._text))); // parşömende sayı da mürekkeptir
    let harfli = this.context?._rakam ? harfMi(this) : !1;
    if (this.context) ((this.context._harf = harfli), (this.context._harfBas = harfli && this.__harfBas ? String(this._text).split("\\n")[0].trim() : null));
    // kapalı düğme: harf değişmez, altın soluklaşır
    if (harfli && this.__harf && this.__rol && this.__rol !== "altin") (this.setTint(0x9a9ca2), (this.__harfGri = !0));
    else if (this.__harfGri) ((this.__harfGri = !1), this.__rol !== "altin" && this.clearTint());
''')
d('let sayi = this.context && !this.context._cumle && rakamVar(', 'let sayi = harfli || (this.context && !this.context._cumle && rakamVar(')
d('''this._text.join("") : String(this._text)),
        // çok''', '''this._text.join("") : String(this._text))),
        // çok''')
d('  let rk = rakamYukle();', '  let rk = Promise.all([rakamYukle(), harfYukle()]);')
d('  t.__konturRenk = DUGME_KONTUR[renk];\n', '  t.__konturRenk = DUGME_KONTUR[renk];\n  t.__harf = !0;\n')
# cam dokulari
L = [l for l in ('dg_ana dg_ikincil dg_tehlike dg_pasif dg_k_ana dg_k_ikincil dg_k_tehlike dg_k_pasif dugme_ana dugme_ikincil dugme_tehlike brf_dugme_savas z_fiyat_plakasi'.split())]
d('    dg_ana: "assets/dg_ana.webp",\n', '    dg_ana: "assets/dg_ana.webp",\n' + ''.join(f'    cam_{l}: "assets/cam_{l}.webp",\n' for l in L) + ''.join(f'    cam_{k}: "assets/cam_{k}_kisa.webp",\n' for k in ('hud_kaynak_plakasi', 'isim_cerceve_hami', 'isim_cerceve_naip')))
d('"dg_k_pasif", "kivilcim"]', '"dg_k_pasif", ' + ', '.join(f'"cam_{l}"' for l in L if l not in ('brf_dugme_savas', 'z_fiyat_plakasi', 'dugme_ikincil', 'dugme_tehlike')) + ', "kivilcim"]')
# cam yardimcisi
e('''// içerik kadar görsel kutu:''', '''// 28 Ara: levhanın camı yazının ÜSTÜNDE durur. Cam görseli levhayla aynı ölçüde hazırlandığı için aynı yer, boy ve dilimle
// konur (araclar/altin_yazi/uret.py). Yazı eklendikten sonra çağrılır; kap verilirse kaba, yoksa sahneye aynı derinlikte.
function Cam(sc, levha, kap) {
  let k = "cam_" + levha.texture.key;
  if (!M(k) || !sc.textures.exists(k)) return null;
  let c =
    levha.type === "NineSlice"
      ? sc.add.nineslice(0, 0, k, void 0, levha.width, levha.height, levha.leftWidth, levha.rightWidth, levha.is3Slice ? 0 : levha.topHeight, levha.is3Slice ? 0 : levha.bottomHeight)
      : sc.add.image(0, 0, k);
  c.levha = levha;
  c.uy = () => {
    let k1 = "cam_" + levha.texture.key;
    if (c.texture.key !== k1 && sc.textures.exists(k1)) c.setTexture(k1);
    if (levha.type === "NineSlice") c.setSize(levha.width, levha.height);
    c.setPosition(levha.x, levha.y).setScale(levha.scaleX, levha.scaleY).setOrigin(levha.originX, levha.originY).setVisible(levha.visible);
    return c;
  };
  (c.uy(), c.setDepth(levha.depth));
  (kap ?? levha.parentContainer)?.add(c);
  return c;
}
// içerik kadar görsel kutu:''')
e('''  if (M(gorsel)) c.add(C(sc, 0, 0, gorsel, 1).setDisplaySize(W, H));
''', '''  let lv = M(gorsel) ? C(sc, 0, 0, gorsel, 1).setDisplaySize(W, H) : null;
  if (lv) c.add(lv);
''')
e('''  c.add(t);
  c.yazi = t;
''', '''  c.add(t);
  if (lv) Cam(sc, lv, c);
  c.yazi = t;
''')
e('return (c.add([im, t, z0]), c);', 'return (c.add([im, t]), Cam(e, im, c), c.add(z0), c);')
e('return (c.add([g, t, z0]), c);', 'return (c.add([g, t]), Cam(e, g, c), c.add(z0), c);')
e('''bas ? g.setTint(0xbdbdbd) : g.clearTint());
    };
  (v(!1), d.add(g));''', '''bas ? g.setTint(0xbdbdbd) : g.clearTint());
      cam?.uy();
    },
    cam = null;
  (v(!1), d.add(g));''')
e('  (d.add(N),\n    (d.zone = N),', '  if (!yuv) cam = Cam(e, g, d);\n  (d.add(N),\n    (d.zone = N),')
d('sb.add([bim, yz, bz]);', '(sb.add([bim, yz]), Cam(this, bim, sb), sb.add(bz));')
d('''    (a.add([i, r, n]),
      a.setSize''', '''    (a.add([i, r, n]),
      r.type === "Image" && Cam(this, r, a),
      a.setSize''')
open(P, 'wb').write(s.encode()); open(Q, 'wb').write(a.encode()); print('bagli')
