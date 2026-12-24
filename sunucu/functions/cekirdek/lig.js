// Haftalık lig: en çok 30 kişilik gruplar; 30'da ilk 5 yükselir, son 5 düşer (destan_tasarimi.md §13). Saf mantık.
// N144: grup boyu oyuncu sayısına göre esner; gercek:false (gölge) satırlar sıralamada yer alır ama ödül / kademe almaz.
const KADEMELER = ["bronz", "gumus", "altin", "taht"];
const GRUP = 30, DEGISEN = 5;
// Küçük (dolmamış) grupta sayı oranlanır: 30 kişide 5, 12 kişide 2, 6'dan az kişide 0.
const degisenSayisi = (n) => Math.floor((Math.min(n, GRUP) * DEGISEN) / GRUP);

// beklenen: geçen hafta bu kademede oynayan gerçek oyuncu sayısı.
const grupBoyu = (beklenen) => (beklenen >= 60 ? GRUP : beklenen >= 30 ? 20 : 10);

// uyeler: [{uid, puan, t (puana ulaşma anı), gercek?}] -> yalnız gerçek üyeler, sıralı [{uid, sira, puan, sonuc, yeniKademe}]
// sira tablodaki (gölgeler dahil) yerdir. Düşme yalnız gerçek üyeler arasından seçilir: gölge kimseyi düşürmez.
function kapat(uyeler, kademe) {
  const s = [...uyeler].sort((a, b) => b.puan - a.puan || a.t - b.t || (a.uid < b.uid ? -1 : 1));
  const d = degisenSayisi(s.length), gercekler = s.filter((u) => u.gercek !== false);
  const dd = degisenSayisi(gercekler.length), dusen = new Set(gercekler.slice(gercekler.length - dd));
  return s.map((u, i) => {
    let yeni = kademe;
    if (i < d && u.puan > 0 && kademe < KADEMELER.length - 1) yeni = kademe + 1;
    else if (dusen.has(u) && kademe > 0) yeni = kademe - 1;
    const sonuc = yeni > kademe ? "yukseldi" : yeni < kademe ? "dustu" : "kaldi";
    return u.gercek === false ? null : { uid: u.uid, sira: i + 1, puan: u.puan, sonuc, yeniKademe: yeni };
  }).filter(Boolean);
}
// Lig sandığı (yalnız elmas + kozmetik; güç satılmaz/verilmez).
const sandik = (kademe, sira) => (sira <= 5 ? { elmas: 100 * (kademe + 1), sancak: "lig_" + KADEMELER[kademe] } : { elmas: 25 * (kademe + 1) });
module.exports = { KADEMELER, GRUP, DEGISEN, degisenSayisi, grupBoyu, kapat, sandik };
