# ANAYASA G8h onerisi: yol bacaklari arasindaki serit bos kalmaz (N248)

ANAYASA main'dedir; bu dosya yan dalda ONERIDIR (main'e push yok).

**Kural (G8h):** Iki yol kolu (ya da ayni kolun iki bacagi, ornegin bir U donusunun ic seridi) arasinda plaka sigacak genislikte (>=1 plaka capi: yola >=125 birim, plaka elipsi 250x126 bos) serit kaliyorsa ve o seritteki yuva iki bacagi birden okcu menzilinde goruyorsa (her bacaktan en az 6 yol hucresi = 144 birim) orada yuva OLMALI. Yalniz arazi engeli kroki uzerinde gerekceyle isaretliyse bos kalabilir (spec `g8h_engel`: gerekce + kroki isareti).

**Gerekce:** kullanici reddi (h14d v1): ilk U'nun ici bos serit; iki bacagi birden vuran en degerli yer bos birakilmis.

**Arac:** `harita_paket.py` `g8h_olc` (olcum.json `g8h`; `olc()` ihlal satiri 'G8h'; `zip_yap` assert'i); tum spec taramasi: `python -X utf8 -E araclar/harita_paket.py --g8h`. Olcum, G8c/engel/giris-kosusu/cv_min suzgecinden gecen aday yerleri kullanir; mevcut spacing (250x126) ile cakismayan aday varsa IHLAL.

## Degisiklik kaydi satiri
| 23.12 | G8h | Yol bacaklari/kollari arasinda plaka sigan serit iki bacagi menzile aliyorsa yuva zorunlu (muafiyet: g8h_engel) | N248 kullanici reddi h14d v1: ilk U'nun ici bos serit | Yuva sayisi artabilir -> bot32 normal+zorK1.5; sabit plaka arazi engeli -> g8h_engel | harita_paket.py --g8h, g8h_olc |

## Tarama sonucu (23 Ara, mevcut yuva dosyalariyla)
- IHLAL: **s15_tam** (U ic seridi, ana kol iki bacak, ~(1291,651) cevresi 22 aday; TESLIM EDILMIS ZIP), **s10_donus** (aday (711,191): ana+yan kol, 1 aday).
- Temiz: s1-s5, s8, s9, s11 (tam+donus), s12, s13, s14 (donus 11 yuva guncel spec), s16, s6_donus, s7_donus, s15_donus; s6_tam/s7_tam yuva dosyasi yok.
- Bekleyen ZIP listesi (s8_tam, s11_tam, s12_tam, s6_donus, s7_donus, s15_donus, s14_donus guncel): G8h temiz. s14_donus v1 spec'i artik 11 yuva (G8h temiz); v1 vakasi icin ayrica 12 yuva+bot (27/28) YAPILMADI.
