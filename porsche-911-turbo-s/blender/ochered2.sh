cd /tmp/claude-0/s/494463264374/scratchpad/b; L=../ochered.log
until grep -q КОНЕЦ $L; do sleep 5; done
echo "== kino_a портрет" >>$L; W=720 H=1280 SPP=12 ../bvenv/bin/python kino_a.py 2>&1 | grep -E "КАДР|ГОТОВО|Error|line " >>$L
echo "== in" >>$L
for l in bordeaux black cognac chalk; do W=1600 H=900 SPP=40 LEA=$l NAMES=salon OUT=../f/in_$l ../bvenv/bin/python stills.py 2>&1 | grep -E "КАДР|Error|line " >>$L; cp ../f/in_$l/salon.png ../f/cvet/in-$l.png; done
mkdir -p ../f/mech2; echo "== city2" >>$L; SC=city OUT=../f/mech2 W=1600 H=900 SPP=24 ../bvenv/bin/python mech.py 2>&1 | grep -E "КАДР|Error|line " >>$L; cp ../f/mech2/*.png ../f/mech/
echo КОНЕЦ2 >>$L
