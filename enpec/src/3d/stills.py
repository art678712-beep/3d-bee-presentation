"""python stills.py cards|items|close NAME... : one tray for all"""
import sys; from kit import *; from scene import *
mode,*N=sys.argv[1:]; W=int(os.environ.get('W','800')); SPP=int(os.environ.get('SPP','32')); OUT=os.environ.get('OUT','/tmp/still'); os.makedirs(OUT,exist_ok=True)
CL={'drill':[('chuck',(75,0,2),70,-34,14),('grip',(-30,0,-62),92,-30,8),('battery',(0,0,-168),92,-52,16)],
 'driver':[('chuck',(60,0,0),62,-38,12),('grip',(-30,0,-62),92,-30,8),('light',(8,0,-150),86,-54,22)],
 'saw':[('blade',(30,0,0),110,-26,14),('bevel',(100,40,6),78,-66,16),('grip',(-70,48,62),105,-28,12)]}
for n in N:
    if mode=='items': reset(); T=ITEMS[n]()
    else: bpy.ops.wm.open_mainfile(filepath=f'{HERE}/{n}.blend'); T=bpy.data.objects[n]
    s=setup(W,W if mode!='close' else int(W*.75),SPP); studio()
    if mode=='close':
        for nm,c,span,az,el in CL[n]:
            a,e=math.radians(-az),math.radians(el); c=Vector(c)*S; D=span*S*2*100/36; cam(c+Vector((D*math.sin(a)*math.cos(e),-D*math.cos(a)*math.cos(e),D*math.sin(e))),c,100); bpy.context.scene.camera.data.dof.use_dof=True; bpy.context.scene.camera.data.dof.focus_distance=D-.25; bpy.context.scene.camera.data.dof.aperture_fstop=2.2; shot(f'{OUT}/close_{n}_{nm}.png'); print('OK',n,nm,flush=True)
        continue
    lo,hi=bounds(T); P=empty('piv'); T.parent=P; T.location=T.location-(lo+hi)/2
    P.rotation_euler=(math.radians(18),0,0) if mode=='cards' else (0,0,0); az=0
    Z=empty('z'); 
    TILT=n.startswith('batt') or n in('charger','nozzle','holesaw')
    if mode=='cards' or TILT: P.rotation_mode='QUATERNION'; from mathutils import Quaternion; P.rotation_quaternion=Quaternion((1,0,0),math.radians(18))@Quaternion((0,0,1),math.radians({'vacuum':-38,'chainsaw':-20,'grinder':-30}.get(n,-34)))
    bpy.context.view_layer.update(); lo,hi=bounds(P); w=max(hi.x-lo.x,(hi.z-lo.z)*1.0); k={'grinder':3.5,'hammer':3.5,'chainsaw':3.35,'jigsaw':2.85,'sander':2.8}.get(n,3.0)/w if mode=='cards' else 3.0/w; P.scale=(k,)*3; bpy.context.view_layer.update(); lo,hi=bounds(P); P.location=-(lo+hi)/2; P.location.y=0
    y=(hi.y-lo.y)/2+(.05 if mode=='items' else .18); pl=pmesh([(-4000,y*100,-4000),(4000,y*100,-4000),(4000,y*100,4000),(-4000,y*100,4000)],[(0,1,2,3)],'pl',M('white')); pl.is_shadow_catcher=True
    cam((0,-12.2,0),(0,0,0),110); shot(f'{OUT}/{mode}_{n}.png'); print('OK',n,flush=True)
