import sys,time; from tools_a import *; from scene import *
reset(); t=time.time(); n=sys.argv[1]; R=pistol(n,n); print('built',time.time()-t)
s=setup(800,800,20); studio(); lo,hi=bounds(R); m=(lo+hi)/2
import math
for i,(az,el) in enumerate([(-50,18),(0,0),(-90,5),(180-40,25)]):
    a=math.radians(az); e=math.radians(el); d=14; cam((m.x+d*-math.sin(-a)*math.cos(e),m.y-d*math.cos(a)*math.cos(e),m.z+d*math.sin(e)),m,130); t=time.time(); shot(f'/tmp/t_{n}_{i}.png'); print(i,time.time()-t)
