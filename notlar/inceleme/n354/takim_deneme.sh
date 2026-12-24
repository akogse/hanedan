cd /home/claude/hanedan; python3 -m http.server 8891 --bind 127.0.0.1 >/dev/null 2>&1 & P=$!
sleep 1; cd /tmp/ipw
export TK='{"stage1_tam":{"acik":1,"x":1940,"y":668,"g":800,"ust":1,"eski":[],"kahraman":{"x":1870,"y":690}},"stage16_tam":{"acik":1,"x":2010,"y":720,"g":760,"ust":1,"eski":[],"kahraman":{"x":1940,"y":730}},"stage12_donus":{"acik":1,"x":1850,"y":745,"g":840,"ust":1,"eski":[],"kahraman":{"x":1780,"y":750}},"stage15_donus":{"acik":1,"x":2030,"y":560,"g":720,"ust":1,"eski":[],"kahraman":{"x":1960,"y":600}}}'
for k in stage1_tam stage16_tam stage12_donus stage15_donus; do EK=844x390 timeout 200 python3 tk.py /tmp/tk 8891 $k 2>&1 | grep -E "^stage|Error" | cut -c1-300; done
kill $P; echo BITTI
