P=../bvenv/bin/python
$P hero.py 1920 1080 28 /tmp/hero-w.png w; $P hero.py 1080 2000 28 /tmp/hero-p.png p
for t in driver saw drill; do $P seq.py $t 860 8 0 61 1; done
W=900 SPP=14 $P stills.py close driver saw drill; W=700 SPP=12 $P stills.py cards grinder hammer jigsaw chainsaw wrench sander vacuum; W=420 SPP=12 $P stills.py items battery2 battery4 battery5 charger side rod bits pbits holder clip blade24 blade48 fence hexkey nozzle spade holesaw nuts torx bladem rail
echo DONE > /tmp/queue.done
