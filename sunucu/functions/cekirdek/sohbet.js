// Sohbet ve ad süzgeci (TR/EN), hız sınırı, şikâyet eşiği. Apple 1.2: süzgeç, şikâyet, engelle, rapor kuyruğu.
// Süzgeç kesin değildir; asıl güvence şikâyet + engel + insan incelemesidir. Liste sunucudadır, güncellenebilir.
const UZUNLUK = 200, PENCERE_MS = 30e3, PENCERE_ADET = 5, GIZLEME_ESIGI = 3;

// kök: sözcük bununla BAŞLARSA yakalanır (Türkçe ekler için). tam: yalnız sözcüğün kendisi (yanlış yakalama olmasın).
const KOK = [
  // TR
  "amcik", "amina", "aminakoy", "orospu", "orosbu", "siktir", "sikeyim", "sikerim", "sikik", "yarrak", "yarak", "pezevenk", "gavat", "kahpe", "ibne", "surtuk", "kaltak", "got veren", "gotveren", "yavsak", "serefsiz", "gerizekal",
  // EN
  "fuck", "motherfuck", "shit", "bitch", "asshole", "bastard", "cunt", "whore", "slut", "nigger", "nigga", "faggot", "retard", "dickhead",
];
const TAM = ["amk", "aq", "mk", "oc", "pic", "sik", "got", "mal", "salak", "aptal", "dick", "cock", "pussy", "ass", "fag", "kys"];

const HARF = { ç: "c", ğ: "g", ı: "i", ö: "o", ş: "s", ü: "u", â: "a", î: "i", û: "u" };
const RAKAM = { 0: "o", 1: "i", 3: "e", 4: "a", 5: "s", 7: "t", "@": "a", $: "s", "!": "i" };
function duzle(s) {
  return s
    .replace(/İ/g, "i")
    .replace(/I/g, "i")
    .toLowerCase()
    .normalize("NFKC")
    .replace(/[\u200b-\u200f\u2060\ufeff\u00ad]/g, "")
    .replace(/[çğıöşüâîû]/g, (c) => HARF[c]);
}
// Sözcük adayları: olduğu gibi, rakam/işaret harfe çevrilmiş, uzatılmış harfler kısaltılmış,
// tek tek aralanmış harfler birleştirilmiş ("s i k t i r").
function adaylar(metin) {
  const d = duzle(metin);
  const parca = d.split(/\s+/).filter(Boolean);
  const sozcukler = [];
  let tek = "";
  const bitir = () => { if (tek.length > 1) sozcukler.push(tek); tek = ""; };
  for (const p of parca) {
    const h = p.replace(/[^a-z0-9@$!]/g, "");
    if (h.length === 1) { tek += RAKAM[h] || h; continue; }
    bitir();
    const sade = p.replace(/[^a-z]/g, "");
    const leet = /[a-z]/.test(p) ? p.replace(/[013457@$!](?=[a-z0-9@$])|(?<=[a-z])[013457@$]/g, (c) => RAKAM[c]).replace(/[^a-z]/g, "") : "";
    for (const x of [sade, leet]) if (x) sozcukler.push(x, x.replace(/(.)\1{2,}/g, "$1"), x.replace(/(.)\1+/g, "$1"));
    sozcukler.push(...p.split(/[^a-z]+/).filter(Boolean));
  }
  bitir();
  return sozcukler;
}
const kufurVar = (metin) => adaylar(metin).some((s) => TAM.includes(s) || KOK.some((k) => s.startsWith(k.replace(/ /g, ""))));
const baglantiVar = (metin) => /(https?:\/\/|www\.|\b[a-z0-9-]+\.(com|net|org|io|gg|me|ly|tr|app|link)\b|@[a-z0-9_]{3,}|(\d[\s.-]?){9,})/i.test(metin);

// -> {metin} | {neden}
function mesajDenetle(ham) {
  if (typeof ham !== "string") return { neden: "bos" };
  const metin = ham.replace(/[\u0000-\u001f\u007f\u202a-\u202e\u2066-\u2069]/g, " ").replace(/\s+/g, " ").trim();
  if (!metin) return { neden: "bos" };
  if ([...metin].length > UZUNLUK) return { neden: "uzun" };
  if (baglantiVar(metin)) return { neden: "baglanti" };
  if (kufurVar(metin)) return { neden: "uygunsuz" };
  return { metin };
}
function adDenetle(ham) {
  if (typeof ham !== "string") return { neden: "ad" };
  const ad = ham.replace(/\s+/g, " ").trim();
  if (!/^[\p{L}\p{N} _'-]{3,20}$/u.test(ad)) return { neden: "ad" };
  if (kufurVar(ad) || baglantiVar(ad) || /admin|moderat|destek|support|dynasty siege/i.test(duzle(ad))) return { neden: "uygunsuz" };
  return { ad };
}
// gecmis: son gönderim anları. -> yeni liste | null (sınır aşıldı)
function hizSinifi(gecmis, simdi) {
  const son = (gecmis || []).filter((t) => simdi - t < PENCERE_MS);
  return son.length >= PENCERE_ADET ? null : [...son, simdi];
}
const gorunur = (mesajlar, engelli) => mesajlar.filter((m) => !m.gizli && !engelli.includes(m.uid));
module.exports = { UZUNLUK, PENCERE_MS, PENCERE_ADET, GIZLEME_ESIGI, duzle, adaylar, kufurVar, baglantiVar, mesajDenetle, adDenetle, hizSinifi, gorunur };
