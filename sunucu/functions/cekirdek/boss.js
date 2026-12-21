// İttifak boss'u: haftalık tek can barı. Saf mantık; kalıcılık servis/ittifak.js'te transaction ile.
const UYE_BASI_CAN = 60000, EN_AZ_UYE = 5;
const GUNLUK_HAK = 3;
const VURUS_SURE_TAVAN_SN = 180, SN_HASAR_TAVAN = 100;
const VURUS_TAVAN = 12000; // tek denemede en çok
const yeniBoss = (uyeSayisi) => {
  const can = UYE_BASI_CAN * Math.max(EN_AZ_UYE, uyeSayisi);
  return { can, kalan: can, katki: {}, hak: {}, bitti: false };
};
// İstemcinin bildirdiği hasar, sunucunun ölçtüğü gerçek süreyle sınırlanır.
const hasarTavani = (gecenMs) => Math.min(VURUS_TAVAN, Math.floor(Math.min(VURUS_SURE_TAVAN_SN, gecenMs / 1000) * SN_HASAR_TAVAN));
const kalanHak = (boss, uid, gun) => GUNLUK_HAK - (boss.hak[uid]?.gun === gun ? boss.hak[uid].n : 0);

// Yeni boss durumu döndürür (girdiyi değiştirmez). Can biterse fazla hasar sayılmaz, sonraki vuruş reddedilir.
function vur(boss, uid, hasar, gun) {
  if (boss.bitti) return { neden: "boss_oldu" };
  if (kalanHak(boss, uid, gun) <= 0) return { neden: "hak_bitti" };
  const h = Math.min(hasar, boss.kalan), kalan = boss.kalan - h;
  return {
    hasar: h,
    boss: {
      ...boss,
      kalan,
      bitti: kalan === 0,
      katki: { ...boss.katki, [uid]: (boss.katki[uid] || 0) + h },
      hak: { ...boss.hak, [uid]: { gun, n: GUNLUK_HAK - kalanHak(boss, uid, gun) + 1 } },
    },
  };
}
const odul = (boss, uid) => (boss.bitti && boss.katki[uid] > 0 ? { elmas: 150 } : null);
module.exports = { UYE_BASI_CAN, EN_AZ_UYE, GUNLUK_HAK, VURUS_TAVAN, yeniBoss, vur, hasarTavani, kalanHak, odul };
