# G_sabit tablosu (N299): kale boyu HARITA BASINA SABIT tek G = en dar dikey gorunumde (21:9, 1050x450) G_hedef

G_sabit = notlar/inceleme/n277/g_hedef.json 1050x450 degeri (tepe o ekranda bile ust HUD altinda +8 px; kenar/alt HUD icinde; digerlerinde sigar; 4:3 iPad'de buyumez). 1050x450 olmayan haritada G_hedef.
G_max_mevcut = bugunku avlu siniri (ayak izi >= %97 kurali, N289/g_hedef). oran = G_max/G_sabit; < 0,9 -> AVLU GENISLETME ISTEMI (yeni gorsel).

| harita | G_sabit | kaynak/sinirlayici | G_max (mevcut) | oran | avlu istemi | TABLO bagli | mevcut kaleMax |
|---|---|---|---|---|---|---|---|
| stage10_tam | **815** | 1050x450 / ust | 500 | 0.61 | EVET | hayir | - |
| stage11_tam | **1030** | 1050x450 / ust | 840 | 0.82 | EVET | hayir | - |
| stage15_tam | **960** | 1050x450 / ust | 800 | 0.83 | EVET | hayir | - |
| stage10_donus | **940** | 1050x450 / ust | 680 | 0.72 | EVET | evet | 842 |
| stage13_tam | YOK | YOK: G=300 bile sigmiyor (F ust cubuga/yasak alana cok yakin; avlu harita ustunde) | - | - | EVET (konum/avlu yeniden) | - | - |
| stage13_donus | YOK | YOK: G=300 bile sigmiyor (F ust cubuga/yasak alana cok yakin; avlu harita ustunde) | - | - | EVET (konum/avlu yeniden) | - | - |
| kizilay_tam | **470** | 1050x450 / ust | 1000 | 2.13 | hayir | hayir | - |
| stage12_donus | **935** | 1050x450 / ust | 1000 | 1.07 | hayir | hayir | - |
| stage14_tam | **640** | G_hedef (1050x450 yok) / sag | 900 | 1.41 | hayir | hayir | - |
| stage15_donus | **300** | 1050x450 / sag | 440 | 1.47 | hayir | hayir | - |
| stage16_tam | **985** | 1050x450 / sag | 1000 | 1.02 | hayir | hayir | - |
| stage1_donus | **980** | 1050x450 / ust | 1000 | 1.02 | hayir | hayir | - |
| stage1_tam | **960** | 1050x450 / ust | 1000 | 1.04 | hayir | hayir | - |
| stage2_donus | **415** | 1050x450 / ust | 700 | 1.69 | hayir | hayir | - |
| stage2_tam | **685** | 1050x450 / ust | 500 | 0.73 | EVET | evet | 666 |
| stage3_donus | **765** | 1050x450 / sag | 1000 | 1.31 | hayir | hayir | - |
| stage3_tam | **860** | 1050x450 / ust | 760 | 0.88 | EVET | evet | 645 |
| stage4_donus | **600** | 1050x450 / sag | 640 | 1.07 | hayir | evet | 615 |
| stage4_tam | **760** | 1050x450 / ust | 700 | 0.92 | hayir | evet | 665 |
| stage5_tam | **1195** | 1050x450 / ust | 680 | 0.57 | EVET | hayir | - |
| stage6_donus | **985** | 1050x450 / ust | 380 | 0.39 | EVET | hayir | - |
| stage6_tam | **930** | 1050x450 / ust | 480 | 0.52 | EVET | hayir | - |
| stage7_donus | **500** | 1050x450 / ust | 660 | 1.32 | hayir | hayir | - |
| stage7_tam | **500** | 1050x450 / ust | 660 | 1.32 | hayir | hayir | - |
| stage99_tam | **340** | G_hedef (1050x450 yok) / ust | 1000 | 2.94 | hayir | hayir | - |
| stage9_tam | **885** | 1050x450 / alt | 1000 | 1.13 | hayir | hayir | - |
