"""frames for the scroll scene: python seq.py drill W SPP start stop step"""
import sys; from kit import *; from scene import *; from mathutils import Quaternion
t,W,SPP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); a,b,st=[int(i) for i in sys.argv[4:7]]
bpy.ops.wm.open_mainfile(filepath=f'{HERE}/kit_{t}.blend'); s=setup(W,W,SPP); studio(); s.cycles.max_bounces=3; s.cycles.adaptive_threshold=.05; s.cycles.denoising_prefilter='FAST'
O=bpy.data.objects; tool=O['it_tool']; tr=O['tray']; its=[o for o in O if o.name.startswith('it_') and o is not tool]
pl=pmesh([(-4000,68,-4000),(4000,68,-4000),(4000,68,4000),(-4000,68,4000)],[(0,1,2,3)],'pl',M('white')); pl.is_shadow_catcher=True
home={o.name:o.location.copy() for o in [tool,*its]}
def R(ax,d): return Quaternion({'x':(1,0,0),'y':(0,1,0),'z':(0,0,1)}[ax],math.radians(d))
Q=[R('x',16)@R('z',-34),R('x',7)@R('z',-90),R('x',0)@R('z',0),R('x',90)@R('z',0),R('x',7)@R('z',90),R('x',0)]
if t=='saw': Q[0]=R('x',18)@R('z',-34)
ease=lambda x:x*x*x*(x*(6*x-15)+10); eo=lambda x:1-(1-min(1,max(0,x)))**3
FW={'drill':3.75,'driver':3.35,'saw':4.1}[t]; KW={'drill':6.0,'driver':6.0,'saw':6.4}[t]; LENS=110
# how wide the camera sees at every stop: the tool fills the frame from each side
def wide(q):
    tool.rotation_mode='QUATERNION'; tool.rotation_quaternion=q; tool.location=(0,0,0); lo,hi=bounds(tool); return max(hi.x-lo.x,hi.z-lo.z)
WS=[min(FW,max(FW*.66,wide(q)/fill)) for q,fill in zip(Q[:5],(.88,.82,.86,.86,.82))]; print('WS',FW,WS,flush=True)
c=cam((0,-12,0),(0,0,0),LENS); os.makedirs(f'/tmp/seq/{t}',exist_ok=True)
for f in range(a,b,st):
    p=f'/tmp/seq/{t}/{f:02d}.png'
    if os.path.exists(p): continue
    if f<=36: i=min(3,f//9); u=ease((f-i*9)/9); q=Q[i].slerp(Q[i+1],u); W0=WS[i]+(WS[i+1]-WS[i])*u; k=0; loc=Vector((0,-1.25,0))
    else: v=(f-36)/24; W0=WS[4]+(FW-WS[4])*ease(min(1,v/.3)); q=Q[4].slerp(Q[5],ease(min(1,v/.42))); k=ease(min(1,max(0,(v-.12)/.5))); loc=Vector((0,-1.25-.9*math.sin(math.pi*k),0)).lerp(home['it_tool'],k)
    tool.rotation_mode='QUATERNION'; tool.rotation_quaternion=q; tool.location=loc
    tr.location=(0,0,-7.2*(1-k)); W0=max(W0,wide(q)/.9) if k<.02 else W0; tool.location=loc; w=W0+(KW-W0)*k; D=w*LENS/36; c.location=(0,-D-1.25*(1-k),-.12*k); c.rotation_euler=(math.pi/2,0,0)
    for j,o in enumerate(its):
        h=home[o.name]; e=0 if f<=36 else eo((v-.5-j*.055)/.24); d=Vector((h.x,0,h.z)); d=(d.normalized() if d.length>.1 else Vector((0,0,-1)))*5.2; o.location=h+(d+Vector((0,-1.6,0)))*(1-e); o.hide_render=e<=0
        for ch_ in o.children_recursive: ch_.hide_render=e<=0
    tr_h=k<=0.001
    for ch_ in tr.children_recursive: ch_.hide_render=tr_h
    shot(p); print('F',f,flush=True)
if a==0 and b>60:
    pass
