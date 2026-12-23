# notlar/inceleme/e_paketi/OZET.md: tum <harita>/genislesme.json'dan tablo
import os, json, glob
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(K, 'notlar', 'inceleme', 'e_paketi')
L = ['# E paketi OZET (B+ zoom 0,8: yan serit ASLA gorunmesin; N264)', '',
 'DUZELTME (e_hesap.md N261): oradaki "1050 resim px = 240" YANLIS. Resim px = dunya birimi x resim_genisligi / G.w (resim G.w kadar gerilir). 1536 px genisligindeki boyali resimlerde 12,5 % = 192 px; ex/genis resimlerde (stage1_tam_genis 1918 px) 240 px. Asagida her haritanin kendi px degeri var.', '',
 'Olcu: B+ acilis zoom = zc*0,8 (zc = max(W/G.w, H/G.h)); gorunen dunya genisligi V = W/zoom; ekranlar 844x390, 667x375, 1050x450, 21:9 (1000x430), en genis 2,33:1. Yan genisleme = max(gerekli*1,10; (Vmax+40-G.w)/2). Kod kapisi: yeni G.w >= Vmax+40.', '',
 '| harita | video | yan dunya | yan px | yeni tuval px | 844x390 gerekli yan | 667x375 | 1050x450 | 21:9 | Vmax | yeni G.w | kapi | orta fark | yol/yapi kenara dayanir (gozle) |', '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
n = 0
for f in sorted(glob.glob(os.path.join(D, '*', 'genislesme.json'))):
    j = json.load(open(f, encoding='utf-8')); e = j['ekranlar']; n += 1
    L.append(f"| {j['harita']} | {'var' if j['video_var'] else '-'} | {j['yan_dunya_birimi']} | {j['yan_px']} | {j['yeni_tuval_px'][0]}x{j['yeni_tuval_px'][1]} | {e['844x390']['gerekli_yan']} | {e['667x375']['gerekli_yan']} | {e['1050x450']['gerekli_yan']} | {e['21x9_1000x430']['gerekli_yan']} | {j['gorunen_dunya_Vmax']} | {j['yeni_G_w_dunya']} | {'OK' if j['kapi_kontrol']['tuval_g_w_ge_Vmax_plus_40'] else 'YETMEZ'} | {j['orta_alan_max_piksel_farki']} | {(j.get('kenar_gozle') or '-')[:110]} |")
L += ['', f'Toplam {n} harita. Hicbir haritada genisleme gereksiz degil (en dar: ex=0 haritalar 317 dunya birimi, digerleri ~397).', '',
 '## Video / maske', 'Videolu haritalarda canli katman orta alanda kalir; video YENIDEN YAPILMAZ. Ama kod (ex/ey/vOy\'li haritalarda tabloVideo: vx=G.x, vw=G.w) videoyu tum G\'ye gerer: genisleyince bozulur. Kural: video ve maske `vx = G.x + pad_dunya`, `vw = eski G.w` (pad_dunya: her haritanin genislesme.json > video_maske.video_x_kayma_dunya). ex/ey/vOy\'siz haritalarda video zaten yalniz orta alana oturur (etkilenmez). Kod degisikligini oyun-testi kolu yapacak.', '',
 '## Dikey pay', 'Genisleme yalniz yatay: tuval yuksekligi onayli resimle ayni. 1050x450 / 0,8\'de dikey pay en cok 3 dunya birimi (stage1_donus, stage2_donus, stage10_donus, stage13_donus), kabul.', '',
 '## Donus kontrolu', '`araclar/e_orta_kontrol.py <gelen.png> <onayli.png> <yan_px>`: kayma <= 0,5 px, orta ort. fark <= 2, yanlar bos/duz renk degil, seffaf degil.']
open(os.path.join(D, 'OZET.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print(n)
