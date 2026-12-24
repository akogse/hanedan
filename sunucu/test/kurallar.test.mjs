// Firestore güvenlik kuralı testleri (emülatör; Java 25 ister).
// cd sunucu && npm install && npm run kurallar
import test from "node:test";
import fs from "node:fs";
import { initializeTestEnvironment, assertFails, assertSucceeds } from "@firebase/rules-unit-testing";
import { doc, getDoc, getDocs, setDoc, updateDoc, deleteDoc, collection, query, where } from "firebase/firestore";

const ortam = await initializeTestEnvironment({
  projectId: "demo-hanedan",
  firestore: { rules: fs.readFileSync(new URL("../firestore.rules", import.meta.url), "utf8") },
});
await ortam.withSecurityRulesDisabled(async (c) => {
  const db = c.firestore();
  await setDoc(doc(db, "kullanicilar/a"), { ad: "A", lig: 0 });
  await setDoc(doc(db, "yedek/a"), { rev: 1, veri: "{}" });
  await setDoc(doc(db, "siralama/g-1/oyuncular/a"), { uid: "a", puan: 10 });
  await setDoc(doc(db, "ittifaklar/i"), { ad: "I" });
  await setDoc(doc(db, "ittifaklar/i/uyeler/a"), { uid: "a", rol: "uye" });
  await setDoc(doc(db, "ittifaklar/i/mesajlar/m"), { uid: "a", metin: "selam", gizli: false, t: 1 });
  await setDoc(doc(db, "ittifaklar/i/mesajlar/g"), { uid: "a", metin: "x", gizli: true, t: 2 });
  await setDoc(doc(db, "cihaz/a"), { token: "t", izin: true, gonderilen: { hazine: "x" } });
});
const a = ortam.authenticatedContext("a").firestore();
const b = ortam.authenticatedContext("b").firestore();
const mod = ortam.authenticatedContext("m", { moderator: true }).firestore();
const anon = ortam.unauthenticatedContext().firestore();
test.after(() => ortam.cleanup());

test("N139 özet / önbellek belgeleri (lig_ozetleri, siralama_ozetleri, golge_havuzu) istemciye tamamen kapalı", async () => {
  for (const yol of ["lig_ozetleri/g", "siralama_ozetleri/g-2026-12-21", "golge_havuzu/1_0"]) {
    await assertFails(getDoc(doc(a, yol)));
    await assertFails(setDoc(doc(a, yol), { satirlar: {} }));
    await assertFails(getDoc(doc(anon, yol)));
  }
});

test("başkasının verisi okunamaz / yazılamaz", async () => {
  await assertSucceeds(getDoc(doc(a, "kullanicilar/a")));
  await assertFails(getDoc(doc(b, "kullanicilar/a")));
  await assertFails(getDoc(doc(b, "yedek/a")));
  await assertFails(setDoc(doc(b, "kullanicilar/a"), { ad: "x" }));
  await assertFails(setDoc(doc(b, "cihaz/a"), { token: "x", izin: true }));
});
test("puan, lig, ittifak, boss, ödül istemciden yazılamaz", async () => {
  for (const yol of ["siralama/g-1/oyuncular/a", "kullanicilar/a", "yedek/a", "lig_gruplari/g/lig_uyeleri/a", "ittifaklar/i", "ittifaklar/i/uyeler/b", "ittifaklar/i/boss/1", "ittifaklar/i/mesajlar/n", "kullanicilar/a/oduller/o", "denemeler/d", "davet_kodlari/K", "yayinci_kodlari/K", "raporlar/r"])
    await assertFails(setDoc(doc(a, yol), { puan: 999999, lig: 3 }));
  await assertFails(updateDoc(doc(a, "kullanicilar/a"), { lig: 3 }));
  await assertFails(deleteDoc(doc(a, "ittifaklar/i/mesajlar/m")));
});
test("sohbet yalnız üyeye; gizli mesaj görünmez", async () => {
  await assertSucceeds(getDocs(query(collection(a, "ittifaklar/i/mesajlar"), where("gizli", "==", false))));
  await assertFails(getDocs(collection(a, "ittifaklar/i/mesajlar")));
  await assertFails(getDoc(doc(a, "ittifaklar/i/mesajlar/g")));
  await assertFails(getDoc(doc(b, "ittifaklar/i/mesajlar/m")));
});
test("engel listesi ve cihaz kaydı: yalnız sahibi, sınırlı alan", async () => {
  await assertSucceeds(setDoc(doc(a, "kullanicilar/a/engelli/b"), { t: 1 }));
  await assertFails(setDoc(doc(a, "kullanicilar/a/engelli/a"), { t: 1 }));
  await assertFails(setDoc(doc(a, "kullanicilar/a/engelli/c"), { t: 1, x: 1 }));
  await assertSucceeds(updateDoc(doc(a, "cihaz/a"), { dil: "en" }));
  await assertFails(updateDoc(doc(a, "cihaz/a"), { gonderilen: {} }));
  await assertFails(updateDoc(doc(a, "cihaz/a"), { fazla: 1 }));
});
test("girişsiz erişim yok; raporlar yalnız moderatöre", async () => {
  await assertFails(getDoc(doc(anon, "siralama/g-1/oyuncular/a")));
  await assertSucceeds(getDoc(doc(b, "siralama/g-1/oyuncular/a")));
  await assertFails(getDocs(collection(a, "raporlar")));
  await assertSucceeds(getDocs(collection(mod, "raporlar")));
});
