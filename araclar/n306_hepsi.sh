#!/bin/sh
# N306: tum tek-harita paketlerini bastan uret. Sira: gb2 (avlu-4 + n288 genis) -> ko10 (n286, n294_zip taslak->birlesik klasorler) -> n303_tek ko10 -> gb2 n303_tek -> doldur/engel/norm
SP=C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad; cd $SP/ko10
flip() { powershell -NoProfile -Command "\$sp='C:\\Users\\User\\AppData\\Local\\Temp\\claude\\s\\046920413632\\scratchpad'; foreach(\$d in 'kaynak','assets'){ (Get-Item \"\$sp\\yd\\\$d\").Delete(); New-Item -ItemType Junction -Path \"\$sp\\yd\\\$d\" -Target \"\$sp\\$1\\\$d\" | Out-Null }"; }
PYX="python -X utf8 -E"
$PYX araclar/n294_kontrol.py 2>/dev/null; cd $SP; $PYX ko10/araclar/n294_kontrol.py ko10 stage9_tam stage7_tam stage15_donus stage4_donus stage13_tam stage13_donus >/dev/null 2>&1; $PYX ko10/araclar/n294_kontrol.py gb2 stage3_donus stage7_donus stage14_tam >/dev/null 2>&1; cd $SP/ko10
flip gb2
$PYX araclar/n296_avlu_zip.py stage10_tam stage11_tam stage15_tam stage10_donus >/dev/null 2>&1
$PYX araclar/n298_kopru.py 2>&1 | grep -E "rror|Trace"
$PYX araclar/n303_avlu.py 2>&1 | tail -1
$PYX araclar/n288_istem.py genis stage3_donus stage7_donus stage14_tam 2>&1 | grep -E "rror|Trace"
flip ko10
$PYX araclar/n286_istem.py stage9_tam stage7_tam stage15_donus stage4_donus stage13_tam stage13_donus 2>&1 | grep -E "rror|Trace"
$PYX araclar/n294_zip.py 2>&1 | tail -1 | cut -c1-30
$PYX araclar/n303_tek.py ko10 stage9_tam stage7_tam stage15_donus stage4_donus stage13_tam stage13_donus 2>&1 | grep -E "rror|Trace"
flip gb2
$PYX araclar/n303_tek.py gb2 stage3_donus stage7_donus stage14_tam 2>&1 | grep -E "rror|Trace"
flip ko10
$PYX araclar/n303_doldur.py | tail -1
$PYX araclar/n306_engel.py
$PYX araclar/n306_norm.py --yaz | grep -v " ok \[\]"

# e_paketi_v2 ara uretim; eski paketler uzerine yazilmaz: taban 504ed507 durumuna geri al
cd $SP/ko10; git checkout 504ed507 -- teslim/e_paketi_v2 notlar/inceleme/e_paketi_v2 2>/dev/null
python -X utf8 -E -c "import zipfile,os;d='teslim/tek/h10t';z=zipfile.ZipFile('teslim/tek/h10t_v2.zip','w',zipfile.ZIP_DEFLATED);[z.write(d+'/'+f,'h10t/'+f) for f in sorted(os.listdir(d)) if f.lower().endswith(('.png','.jpg','.jpeg')) or f=='istem.txt']"
# teslim edilmis harita h10t: 2e992d48 surumunde sabit (kullaniciya verilen)
git checkout 2e992d48 -- teslim/tek/h10t teslim/tek/h10t.zip 2>/dev/null
