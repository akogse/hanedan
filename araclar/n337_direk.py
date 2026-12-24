# N337 (goz h12t Z1): koprunun SAG on diregi + sag korkulugu kale resminin icinde; kale birimlerin arkasinda cizildigi icin kopruden gecen birim diregin ustune biniyordu.
# Bu arac kale resminin KENDI piksellerinden (boyama yok) yalniz o parcayi keser: assets/kale_dik[_hava|_hasar_hafif|_hasar|_kis_hafif|_kis_hasar].webp. Kutu = oyun.js AVLUTAKIM.dik (kale tuvali 1200, x y w h).
# kis_hafif / kis_hasar: oyunun n325Kar karisimi (hafif hasar + %45 karli kale; agir hasar renk matrisi) ayni sayilarla. python -X utf8 -E araclar/n337_direk.py [onizleme.png]
import os, sys, numpy as np
from PIL import Image, ImageDraw
A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets'); X, Y, W, H = KUTU = (204, 948, 216, 204)
ALT = [(413, 990), (396, 1000), (381, 1076), (352, 1081), (330, 1074), (300, 1085), (277, 1108), (278, 1125), (262, 1137), (241, 1145), (209, 1131), (211, 1111)]
HAT = [(222, 1060), (217, 1057), (217, 1048), (246, 1024), (273, 1045), (303, 1026), (303, 1019), (294, 1015), (309, 1007), (324, 1012), (348, 999), (334, 1006), (332, 988), (328, 984), (328, 974), (352, 956), (378, 974), (379, 969), (396, 961), (403, 956), (413, 961)] + ALT
KAR = [(221, 1062), (216, 1056), (215, 1043), (226, 1027), (247, 1020), (268, 1029), (276, 1040), (288, 1026), (306, 1023), (302, 1020), (291, 1014), (296, 1003), (309, 1000), (326, 1008), (340, 998), (349, 1000), (335, 1004), (332, 994), (326, 988), (326, 975), (338, 959), (352, 954), (368, 960), (378, 974), (384, 964), (398, 955), (413, 957)] + ALT
# giyilmis Kizil Ay kalesi: ayni kopru, birkac piksel kaymis (on direk +2, arka direk +4/+4, taban +9)
KIZ = [(222, 1063), (217, 1060), (217, 1049), (248, 1026), (275, 1045), (304, 1027), (304, 1020), (296, 1016), (310, 1009), (326, 1013), (350, 1001), (337, 1008), (335, 991), (331, 987), (331, 976), (357, 960), (381, 976), (383, 971), (398, 963), (406, 957), (413, 959)] + [(413, 990), (396, 1000), (384, 1080), (356, 1088), (330, 1080), (300, 1091), (281, 1112), (281, 1131), (262, 1143), (243, 1152), (209, 1141), (212, 1113)]
def oku(a): return Image.open(os.path.join(A, 'kale_buyuk%s.webp' % a)).convert('RGBA')
def kes(I, hat):
    m = Image.new('L', (4800, 4800), 0); ImageDraw.Draw(m).polygon([(a * 4, b * 4) for a, b in hat], fill=255); m = np.asarray(m.resize((1200, 1200), Image.LANCZOS)).astype(float)
    d = np.asarray(I).copy(); al = d[..., 3].astype(float); al = np.where(al >= 200, al, 0) * m / 255; d[..., 3] = al.round(); return Image.fromarray(d).crop((X, Y, X + W, Y + H))   # yari saydam zemin golgesi ikinci kez binmesin
kis = oku('_kis'); hh = oku('_hasar_hafif'); ag = np.asarray(oku('_hasar')).astype(float); D = .45; L = np.array([.299, .587, .114]) * (1 - D); r = np.zeros(ag.shape); r[..., 3] = ag[..., 3]
for i, (kz, ot) in enumerate(((1.12, 6), (1.2, 10), (1.34, 18))): r[..., i] = sum(ag[..., j] * (L[j] + (D if i == j else 0)) * kz for j in range(3)) + ot
k = np.asarray(kis).astype(float); h = np.asarray(hh).astype(float); t = .45 * k[..., 3:] / 255; f = np.concatenate([k[..., :3] * t + h[..., :3] * (1 - t), np.maximum(k[..., 3:], h[..., 3:])], 2)
U = lambda a: Image.fromarray(np.clip(a, 0, 255).round().astype(np.uint8)); P = []
for ad, I, hat in (('', oku(''), HAT), ('_gece', oku('_gece'), HAT), ('_kis', kis, KAR), ('_firtina', oku('_firtina'), HAT), ('_hasar_hafif', hh, HAT), ('_hasar', oku('_hasar'), HAT), ('_kis_hafif', U(f), KAR), ('_kis_hasar', U(r), HAT), *[('_%s_%s' % (v, h), oku('_%s_%s' % (v, h)), KAR if (v, h) == ('hasar_hafif', 'kis') else HAT) for h in ('kis', 'gece', 'firtina') for v in ('hasar', 'hasar_hafif')], ('_kizilay', Image.open(os.path.join(A, 'kozmetik', 'kale_kizilay.webp')).convert('RGBA'), KIZ)):
    q = kes(I, hat); p = os.path.join(A, 'kale_dik%s.webp' % ad); q.save(p, 'WEBP', quality=92, method=6); print('kale_dik' + ad, q.size, os.path.getsize(p) // 1024, 'KB'); P.append(q)
if len(sys.argv) > 1:
    o = Image.new('RGB', (W * 5 * 2, H * 3 * 2), (255, 0, 255))
    for i, q in enumerate(P): b = Image.new('RGBA', q.size, (255, 0, 255, 255)); b.alpha_composite(q); o.paste(b.resize((W * 2, H * 2), 3).convert('RGB'), ((i % 5) * W * 2, (i // 5) * H * 2))
    o.save(sys.argv[1])
