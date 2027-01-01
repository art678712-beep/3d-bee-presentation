import sys; from scene import *
n=sys.argv[1]; W=int(sys.argv[2]); bpy.ops.wm.open_mainfile(filepath=f'{HERE}/{n}.blend'); R=bpy.data.objects[n]; lo,hi=bounds(R); m=(lo+hi)/2; k=(hi-lo).length/2.9; s=setup(W,W,12); studio()
for o in bpy.data.objects:
    if o.type=='LIGHT': o.location*=1
# scale the tool, not the light
R.scale=(1/k,)*3; m=m/k
for i,(az,el) in enumerate([(-35,16),(0,2),(35,20),(180-40,25)]):
    a=math.radians(az); e=math.radians(el); d=14; cam((m.x+d*math.sin(a)*math.cos(e),m.y-d*math.cos(a)*math.cos(e),m.z+d*math.sin(e)),m,150); shot(f'/tmp/t_{n}_{i}.png')
