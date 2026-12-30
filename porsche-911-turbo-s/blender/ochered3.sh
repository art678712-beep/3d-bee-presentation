cd /tmp/claude-0/s/494463264374/scratchpad/b; L=../ochered.log
until grep -q '^КОНЕЦ2$' $L; do sleep 10; done
echo "== cognac" >>$L; mkdir -p ../f/mech3 ../f/old
W=1600 H=900 SPP=32 EXP=.35 MOOD=morning EKR=ekran2 CL=cognac OUT=../f/mech3 ../bvenv/bin/python ruk.py 2>&1 | grep -E "КАДР|Error:" >>$L
cp ../f/mech3/mech/ruk*-cognac.png ../f/mech/
mv ../f/cvet/front-c-cognac.png ../f/cvet/rear-c-cognac.png ../f/old/
W=1600 H=900 SPP=28 ../bvenv/bin/python nastr.py 2>&1 | grep -E "КАДР|Error:" >>$L
echo КОНЕЦ3 >>$L
