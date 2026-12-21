// Haftalık lig: 30 kişilik gruplar, ilk 5 yükselir, son 5 düşer (destan_tasarimi.md §13). Saf mantık.
const KADEMELER = ["bronz", "gumus", "altin", "taht"];
const GRUP = 30, DEGISEN = 5;
// Küçük (dolmamış) grupta sayı oranlanır: 30 kişide 5, 12 kişide 2, 6'dan az kişide 0.
const degisenSayisi = (n) => Math.floor((Math.min(n, GRUP) * DEGISEN) / GRUP);

// uyeler: [{uid, puan, t (puana ulaşma anı)}] -> sıralı [{uid, sira, puan, sonuc, yeniKademe}]
function kapat(uyeler, kademe) {
  const s = [...uyeler].sort((a, b) => b.puan - a.puan || a.t - b.t || (a.uid < b.uid ? -1 : 1));
  const d = degisenSayisi(s.length);
  return s.map((u, i) => {
    let yeni = kademe;
    if (i < d && u.puan > 0 && kademe < KADEMELER.length - 1) yeni = kademe + 1;
    else if (i >= s.length - d && kademe > 0) yeni = kademe - 1;
    const sonuc = yeni > kademe ? "yukseldi" : yeni < kademe ? "dustu" : "kaldi";
    return { uid: u.uid, sira: i + 1, puan: u.puan, sonuc, yeniKademe: yeni };
  });
}
// Lig sandığı (yalnız elmas + kozmetik; güç satılmaz/verilmez).
const sandik = (kademe, sira) => (sira <= 5 ? { elmas: 100 * (kademe + 1), sancak: "lig_" + KADEMELER[kademe] } : { elmas: 25 * (kademe + 1) });
module.exports = { KADEMELER, GRUP, DEGISEN, degisenSayisi, kapat, sandik };
