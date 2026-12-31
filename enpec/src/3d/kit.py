"""parts of the boxes + a foam tray cut to the outline of whatever lies in it. Tray plane = XZ, camera looks along +Y"""
from tools_b import *
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter
def charger():
    R=empty('charger'); g=Grid((-76,76),(-34,40),(-62,62),.7)
    b=smax(g.poly(ch([(-70,-54),(70,-54),(70,40),(56,54),(-56,54),(-70,40)],2)),np.maximum(-26-g.Y,g.Y-34),7); b=smax(b,-smax(g.box((0,-26,8),(54,9,30),4),0*g.X-99,1),1.5); b=np.minimum(b,g.box((0,-20,8),(34,3,24),2))
    for i in range(6): b=smax(b,-g.box((-44+i*8,-27,-40),(1.6,4,8),1.2),.8)
    b=smax(b,-np.maximum(np.abs(g.Y-6)-.7,-(b+1.2)),.5); smesh(g,b,'ch',printed('dark',[('Enpec',34,-40,11,900)],(-70,-60,70,60),'chg'),R)
    for y,x in((-21,-24),(-21,24)): plate([(x-3,-14),(x+3,-14),(x+3,26),(x-3,26)],-26,-20,'ct',M('steel'),R,'xz',.5)
    for i,m in enumerate(('green','mid')): plate(circ(2.4,24,(56-i*9,-24.5+0)),-27,-25.4,'cl',M(m),R,'xz',.2)
    cu=bpy.data.curves.new('cable','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.034; cu.bevel_resolution=6; sp=cu.splines.new('NURBS'); pts=[(-40,10,-50),(-40,10,-62),(-20,10,-70),(20,10,-70),(62,10,-70),(66,10,-62)]; sp.points.add(5); sp.use_endpoint_u=True; sp.order_u=4
    for p,q in zip(sp.points,pts): p.co=(*[v*S for v in q],1)
    cu.materials.append(M('rubber')); link(bpy.data.objects.new('cable',cu),R); return R
def packb(ah,tall):
    R=empty('spare'); battery(R,-63,tall/2,ah,tall); return R
def bitbox(items,name='bits',w=150,h=62):
    """flat holder with bits lying in it"""
    R=empty(name); plate(ch([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],1),2,14,'bb',M('dark'),R,'xz',2)
    for z in(-h*.27,h*.22): plate([(-w/2+5,z-4),(w/2-5,z-4),(w/2-5,z+4),(-w/2+5,z+4)],-5,3,'br',M('blue'),R,'xz',1.4)
    n=len(items)
    for i,f in enumerate(items):
        x=-w/2+14+(w-28)*i/(n-1); B=empty('b'); B.parent=R; f(B); B.location=(x*S,-3*S,0); B.rotation_euler=(0,math.radians(-90),0)
    return R
def drills(): 
    f=lambda r,L,m,t:(lambda B:drillbit(B,-L/2,r,L,m,tip=t)); return [f(1.5,46,'steel',None),f(2,52,'steel',None),f(2.5,56,'steel',None),f(3,60,'steel',None),f(2.5,56,'black',1),f(3,62,'black',1),f(4,68,'black',1),f(5,74,'black',1)]
def drivers(n=8): return [(lambda B,i=i:hexbit(B,-25,50,m='steel' if i%3 else 'black')) for i in range(n)]
def holder():
    R=empty('holder'); lathe([(-30,3),(-30,3.67),(-8,3.67),(-7,3)],'h',M('steel'),R,'x',seg=6); lathe([(-9,4),(-8,6.4),(26,6.4),(27.5,5.6),(27.5,3.4)],'h2',M('black'),R); lathe([(4,6.6),(5,7),(12,7),(13,6.6)],'h3',M('blue'),R); hexbit(R,18,34); return R
def clip():
    R=empty('clip'); plate(ch([(-9,-34),(9,-34),(9,34),(-9,34)],1),-2,0,'c',M('black'),R,'xz',.4,[circ(2.4,20,(0,24))[::-1]]); plate(ch([(-9,-34),(9,-34),(9,-22),(-9,-22)],1),-9,0,'c2',M('black'),R,'xz',.4); return R
def side(): 
    R=empty('side'); sidehandle(R,(0,0,0),'z',-1); lathe([(-9,28),(-9,33),(9,33),(9,28)],'rg',M('dark'),R,'y',(0,0,30),72); lathe([(-8.8,28.2),(8.8,28.2)],'rgi',M('hole'),R,'y',(0,0,30),72); return R
def rod(L=150):
    R=empty('rod'); lathe([(-L/2,2.6),(-L/2,3),(L/2,3),(L/2,2.6)],'r',M('steel'),R,'x',seg=6); return R
def blade48():
    R=empty('blade2'); sawblade(R,82.5,48,name='b48',label='165 mm  48T'); lathe([(-.9,9.9),(.9,9.9)],'hole',M('hole'),R,'y'); return R
def fence():
    R=empty('fence'); plate([(-90,14),(70,14),(70,22),(-90,22)],-2,1,'f1',M('steel'),R,'xz',.4); plate([(62,-46),(72,-46),(72,82),(62,82)],-3,14,'f2',M('steel'),R,'xz',.5); return R
def hexkey():
    R=empty('hex'); cu=bpy.data.curves.new('hk','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.03; cu.bevel_resolution=1; sp=cu.splines.new('BEZIER'); sp.bezier_points.add(2)
    for p,(a,l,r) in zip(sp.bezier_points,(((-52,0,0),(-60,0,0),(-20,0,0)),((26,0,0),(10,0,0),(34,0,0)),((34,0,-26),(34,0,-10),(34,0,-30)))): p.co,p.handle_left,p.handle_right=[tuple(v*S for v in q) for q in(a,l,r)]
    cu.materials.append(M('black')); link(bpy.data.objects.new('hk',cu),R); return R
def nozzle():
    R=empty('nozzle'); lathe([(-30,13),(-30,17),(-6,17),(2,20),(30,20),(30,17),(29,17)],'n',M('rubber'),R); lathe([(29.4,16.8),(30.1,16.8)],'nh',M('hole'),R); return R
# ---- layout: (key, maker, x, z, rot about Y deg)
SIZE={'drill':(504,372),'driver':(500,360),'saw':(552,424)}
def layout(t):
    if t=='drill': return [('tool',None,-78,26,0),('battery',lambda:packb('4.0Ah',54),156,116,0),('charger',charger,156,14,0),('side',side,42,6,0),('rod',rod,-120,-142,0),('bits',lambda:bitbox(drills()),150,-112,0)]
    if t=='driver': return [('tool',None,-112,10,0),('battery',lambda:packb('2.0Ah',40),152,116,0),('charger',charger,152,18,0),('holder',holder,34,-104,90),('clip',clip,34,24,0),('bits',lambda:bitbox(drivers()),152,-108,0)]
    return [('tool',None,-88,96,0),('battery',lambda:packb('4.0Ah',46),-182,-50,0),('charger',charger,176,-114,0),('blade',blade48,8,-108,0),('fence',fence,176,84,0),('hexkey',hexkey,-186,-104,0),('nozzle',nozzle,-196,-156,0)]
def descend(o): return [c for c in o.children_recursive if c.type in('MESH','CURVE','FONT')]
def mask(o,W,Hh,px):
    from PIL import Image,ImageDraw
    im=Image.new('L',(int(W*px),int(Hh*px)),0); d=ImageDraw.Draw(im); dg=bpy.context.evaluated_depsgraph_get()
    for c in descend(o):
        e=c.evaluated_get(dg); me=e.to_mesh(); 
        if not len(me.vertices): continue
        co=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); m=np.array(c.matrix_world); co=co@m[:3,:3].T+m[:3,3]; x=(co[:,0]/S+W/2)*px; z=(Hh/2-co[:,2]/S)*px
        me.calc_loop_triangles(); T=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',T); T=T.reshape(-1,3)
        if len(T)>60000:
            ix=np.clip(x.astype(int),0,im.width-1); iz=np.clip(z.astype(int),0,im.height-1); a=np.array(im); a[iz,ix]=255; im=Image.fromarray(a); d=ImageDraw.Draw(im)
        else:
            for t in T: d.polygon([(x[i],z[i]) for i in t],fill=255)
        e.to_mesh_clear()
    return np.array(im)>0
def tray(items,CW,CH):
    """foam with pockets + case shell. foam top at y=0"""
    R=empty('tray'); px=1; h=1.0; W,Hh=CW-24,CH-24; m=np.zeros((Hh,W),bool)
    for o in items: m|=mask(o,W,Hh,px)[:Hh,:W]
    from scipy.ndimage import binary_closing,binary_fill_holes
    m=binary_closing(m,iterations=9,border_value=0); m=binary_fill_holes(m) if 0 else m
    d=np.where(m,-edt(m),edt(~m)); d=gaussian_filter(d,2.2)-4.0                             # pocket outline grown by 4 mm
    g=Grid((-W/2,W/2-1),(-3,46),(-Hh/2,Hh/2-1),h); D=d[::-1].T[:,None,:].astype(np.float32); D=D[:g.shape[0],:,:g.shape[2]]
    f=smax(np.maximum(-g.Y,g.Y-44),-smax(D,g.Y-42,3),3); f=smax(f,g.box((0,20,0),(W/2-1.5,60,Hh/2-1.5),12),2)
    smesh(g,f,'foam',mat('foam','#6b737b',.92,bump=.9,scale=34),R)
    plate([(-W/2,-Hh/2),(W/2,-Hh/2),(W/2,Hh/2),(-W/2,Hh/2)],40,45,'floor',mat('floor','#1842b4',.8),R,'xz',.5)
    g=Grid((-CW/2-8,CW/2+8),(-34,66),(-CH/2-8,CH/2+8),2.0); o=smax(g.poly(ch([(-CW/2,-CH/2),(CW/2,-CH/2),(CW/2,CH/2),(-CW/2,CH/2)],3)[:],'xz') if 0 else g.box((0,20,0),(CW/2,48,CH/2),22),-28-g.Y,3); i=g.box((0,10,0),(CW/2-12,60,CH/2-12),14); s=smax(o,-smax(i,g.Y-47,2),3); lip=smax(np.abs(o+4)-1.2,np.abs(g.Y+28)-1.6,.5); s=smax(s,-lip,.8); smesh(g,s,'shell',M('dark'),R)
    for x in(-150,150): plate(ch([(x-22,-CH/2-9),(x+22,-CH/2-9),(x+22,-CH/2+9),(x-22,-CH/2+9)],1),-31,10,'latch',M('blue'),R,'xz',2.5)
    hd=Grid((-90,90),(-14,26),(-CH/2-44,-CH/2+6),1.0); q=smin(smin(hd.cap((-66,6,-CH/2),(-60,6,-CH/2-30),9,9),hd.cap((66,6,-CH/2),(60,6,-CH/2-30),9,9),6),hd.cap((-58,6,-CH/2-31),(58,6,-CH/2-31),10,10),8); smesh(hd,q,'hand',M('rubber'),R)
    return R
def build(t):
    bpy.ops.wm.open_mainfile(filepath=f'{HERE}/{t}.blend'); T=bpy.data.objects[t]; lo,hi=(None,None); from scene import bounds; lo,hi=bounds(T); c=(lo+hi)/2; P=empty('tool'); T.parent=P; T.location=-c; its=[]
    for k,f,x,z,r in layout(t):
        o=P if f is None else f()
        if f: E_=empty('it_'+k); o.parent=E_; o=E_
        else: o.name='it_tool'
        o.location=(x*S,(14 if k in('tool','battery','charger') else 6)*S,z*S); o.rotation_euler=(0,math.radians(r),0); its.append(o)
    bpy.context.view_layer.update(); tray(its,*SIZE[t]); bpy.ops.wm.save_as_mainfile(filepath=f'{HERE}/kit_{t}.blend')
def spade():
    R=empty('spade')
    for i,w in enumerate((8,11,15)):
        x=(i-1)*42; plate([(x-1.6,60),(x+1.6,60),(x+1.6,-20),(x+w,-24),(x+w,-54),(x+w-3,-52),(x+3,-54),(x,-64),(x-3,-54),(x-w+3,-52),(x-w,-54),(x-w,-24),(x-1.6,-20)][::-1],-1.2,1.2,'sp',M('steel'),R,'xz',.4); lathe([(-22,3),(56,3),(58,2.4)],'ss',M('steel'),R,'z',(x,0,0),24); lathe([(40,3.7),(62,3.7)],'hx',M('steel'),R,'z',(x,0,0),6)
    return R
def holesaw():
    R=empty('hs'); n=26; lathe([(-24,30),(-24,32),(20,32),(22,30.5),(22,8)],'h',M('blue'),R,'x',seg=208,fn=lambda a,t,r:r); V=[]
    for i in range(n):
        a=2*math.pi*i/n; pmesh(*prism([(-23,30.2),(-23,32),(-30,32),(-24.5,30.2)],3.2,a),'t',M('steel'),R)
    lathe([(-24.2,29.8),(18,29.8),(18,4)],'hi',M('dark'),R); lathe([(20,10),(20,15),(30,15),(31,14)],'nut',M('steel'),R,seg=6); lathe([(28,5),(58,5),(59,4)],'sh',M('steel'),R,seg=6); drillbit(R,-20,3.2,-24 if 0 else 24,'steel',c=(-24,0,0)) if 0 else lathe([(-38,.5),(-34,3.2),(0,3.2)],'pd',M('steel'),R); return R
def nuts():
    R=empty('nuts')
    for i,r in enumerate((6.6,8,10)):
        c=(0,0,(i-1)*-30); lathe([(-34,r-.6),(-33.4,r),(-10,r),(-8,r-1),(-8,4)],'n',M('black'),R,'x',c); lathe([(-34.2,r-2),(-33.8,r-2)],'nh',M('hole'),R,'x',c,6); lathe([(-9,3.67),(28,3.67),(29,3)],'nx',M('steel'),R,'x',c,6); lathe([(-20,r+.2),(-19.4,r+.5),(-15,r+.5),(-14.4,r+.2)],'nr',M('blue'),R,'x',c)
    return R
def blade30():
    R=empty('b30'); sawblade(R,82.5,40,name='b30',label='Metal  40T',tcol='carb'); lathe([(-.9,9.9),(.9,9.9)],'hole',M('hole'),R,'y'); return R
def blade24():
    R=empty('b24'); sawblade(R,82.5,24,name='b24',label='165 mm  24T'); lathe([(-.9,9.9),(.9,9.9)],'hole',M('hole'),R,'y'); return R
def rail():
    R=empty('rail'); plate([(-150,-46),(150,-46),(150,46),(-150,46)],0,4,'r',M('alu'),R,'xz',.6)
    for z,w in((-12,5),(24,3),(38,2)): plate([(-150,z-w),(150,z-w),(150,z+w),(-150,z+w)],-8,1,'rr',M('alu'),R,'xz',.8)
    plate([(-150,-54),(150,-54),(150,-44),(-150,-44)],1,3,'rs',M('rubber'),R,'xz',.3); return R
def torx(): R=bitbox(drivers(10),'torx',178,58); return R
ITEMS=dict(battery2=lambda:packb('2.0Ah',40),battery4=lambda:packb('4.0Ah',54),battery5=lambda:packb('5.0Ah',62),charger=charger,side=side,rod=rod,bits=lambda:bitbox(drills()),pbits=lambda:bitbox(drivers()),holder=holder,clip=clip,blade24=blade24,blade48=blade48,fence=fence,hexkey=hexkey,nozzle=nozzle,spade=spade,holesaw=holesaw,nuts=nuts,torx=torx,bladem=blade30,rail=rail)
if __name__=='__main__':
    import sys; from scene import *
    for t in sys.argv[1:]:
        build(t); setup(900,900,14); studio(); cam((0,-20,-.15),(0,0,-.15),85,6.2); s=bpy.context.scene; shot(f'/tmp/kit_{t}.png'); print('KIT',t,flush=True)
