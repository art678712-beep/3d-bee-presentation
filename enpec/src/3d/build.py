import sys,time; from tools_b import *
for n in sys.argv[1:]:
    reset(); t=time.time(); ALL[n](); bpy.ops.wm.save_as_mainfile(filepath=f'{HERE}/{n}.blend',compress=False); print('BUILT',n,round(time.time()-t,1),sum(len(o.data.polygons) for o in bpy.data.objects if o.type=='MESH'),flush=True)
