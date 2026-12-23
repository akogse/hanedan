# N311: yeni avlu resmi icin SPEC (goz/kutu, px = 1536 mantiksal) + n270_avlu (kol A araci) calistirir. python -X utf8 -E araclar/n311_olc.py stage10_tam
import sys,os,runpy; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import n270_spec_a as S
def _c(P): return [tuple(q) for q in P]
_YENI={
 'stage10_tam': dict(avlu_var=True, kirp=(1000,300,1460,640),
   avlu=[(1100,395),(1120,382),(1200,375),(1290,382),(1300,415),(1375,490),(1380,505),(1310,535),(1200,540),(1125,545),(1095,510),(1080,490),(1100,450)], ic_gen=300, kesik='',
   kapi=dict(c=(1082,540), w=70, yon='sol-asagi (tas gecit)', dis=(1020,575)),
   sur_cizgi=[[(1045,505),(1075,478),(1100,455)],[(1125,548),(1200,543),(1310,537),(1380,508)]],
   on_sur=[[(1040,500),(1050,480),(1075,470),(1100,445),(1105,470),(1095,500),(1075,530),(1055,550),(1040,540)],
           [(1100,505),(1130,505),(1130,545),(1200,545),(1310,537),(1385,505),(1395,530),(1385,560),(1330,590),(1300,600),(1200,603),(1120,590),(1108,570)]],
   ankraj=(1190,500), kopru='evet: sol-alta iner, kapi sol-alt (tas gecit)', oneri_not='N311 yeni genis avlu (ic ~300 px)'),
 'stage10_donus': dict(avlu_var=True, kirp=(1000,330,1460,650),
   avlu=[(1080,445),(1100,415),(1130,390),(1205,385),(1270,390),(1330,415),(1380,450),(1405,495),(1395,530),(1360,557),(1295,565),(1225,573),(1140,570),(1095,540),(1078,510)], ic_gen=320, kesik='',
   kapi=dict(c=(1072,545), w=70, yon='sol-asagi (tas gecit)', dis=(1010,568)),
   sur_cizgi=[[(1030,480),(1060,455),(1085,440)],[(1130,570),(1225,575),(1295,566),(1360,557),(1395,530)]],
   on_sur=[[(1025,480),(1040,470),(1075,455),(1090,430),(1105,445),(1100,490),(1085,520),(1060,540),(1030,545),(1022,520)],
           [(1100,525),(1130,525),(1135,570),(1225,577),(1295,567),(1360,557),(1400,525),(1425,545),(1420,575),(1380,610),(1310,630),(1225,635),(1140,625),(1105,600),(1098,560)]],
   ankraj=(1220,500), kopru='evet: sol-alta iner, kapi sol-alt (tas gecit)', oneri_not='N311 yeni genis avlu (ic ~320 px)'),
}
YENI={}
for k,v in _YENI.items():
    v=dict(v); v['kirp']=tuple(_c([(v['kirp'][0],v['kirp'][1]),(v['kirp'][2],v['kirp'][3])])[0]+_c([(v['kirp'][0],v['kirp'][1]),(v['kirp'][2],v['kirp'][3])])[1])
    v['avlu']=_c(v['avlu']); v['kapi']=dict(v['kapi'],c=_c([v['kapi']['c']])[0],dis=_c([v['kapi']['dis']])[0],w=v['kapi']['w']); v['sur_cizgi']=[_c(a) for a in v['sur_cizgi']]; v['on_sur']=[_c(a) for a in v['on_sur']]; v['ankraj']=_c([v['ankraj']])[0]; v['ic_gen']=v['ic_gen']
    YENI[k]=v; S.SPEC[k]=v
import runpy as _r
JSO={'stage10_tam':dict(img='tablo_stage10_tam_e',donusum=(-687.4,-722.0,3678.75/1536,2452.5/1024)),'stage10_donus':dict(img='tablo_stage10_donus_e',donusum=(-687.4,-722.0,3678.75/1536,2452.5/1024))}
sys.argv=['n270_avlu_a.py']+sys.argv[1:]
import n270_avlu_a as A
A.JSO.update(JSO)
T=A.E.tablo()
for k in sys.argv[1:]: A.uret(T,k)
