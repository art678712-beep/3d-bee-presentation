cd /tmp/claude-0/s/494463264374/scratchpad/b; P=../bvenv/bin/python; L=../ochered.log
while pgrep -f "bvenv/bin/python krug.py" >/dev/null; do sleep 5; done
run(){ echo "== $* $(date +%T)" >>$L; env "${@:1:$#-1}" $P "${@: -1}" 2>&1 | grep -E "КАДР|ГОТОВО|Error|line " >>$L; }
run W=1600 H=900 SPP=16 krug.py
run W=1600 H=900 SPP=28 nastr.py
run W=1280 H=720 SPP=12 kino_a.py
run W=1280 H=720 SPP=16 kino_m.py
run W=1600 H=900 SPP=16 srez_run.py
run W=1600 H=900 SPP=18 dver.py
run W=1760 H=990 SPP=40 NAMES=fara,koleso,vozduh,krylo,korma,salon,siden,shov,pdk stills.py
run W=1600 H=900 SPP=24 SC=garage mech.py
run W=1600 H=900 SPP=24 SC=city mech.py
run W=1600 H=900 SPP=24 SC=gora mech.py
run W=1600 H=900 SPP=32 EXP=.35 MOOD=morning EKR=ekran2 ruk.py
run W=1280 H=720 SPP=12 CHTO=d ruk.py
run W=900 H=1600 SPP=14 dver.py
echo КОНЕЦ >>$L
