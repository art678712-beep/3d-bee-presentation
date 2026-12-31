from tools_a import *
def sawblade(par,r=82.5,n=24,y=0,c=(0,0),name='blade',label='165 mm  24T',tcol='brass'):
    P=[]
    for i in range(n):
        a=-2*math.pi*i/n; g=2*math.pi/n
        for da,rr in((0,r-.6),(-.10*g,r-6.5),(-.28*g,r-8),(-.45*g,r-6.5),(-.72*g,r-2.2),(-.93*g,r-.9)): P.append((c[0]+rr*math.cos(a+da),c[1]+rr*math.sin(a+da)))
    H=[circ(10,40,c)[::-1]]
    for k in range(4):
        a=math.radians(38+90*k); x,z=c[0]+(r-19)*math.cos(a),c[1]+(r-19)*math.sin(a); H.append(circ(2.2,16,(x,z))[::-1])
        q=[]; 
        for t,w in((0,.35),(1,.35)): q.append((c[0]+(r-17-14*0+0*t)*math.cos(a),0))
    m=printed('steel',[('Enpec',c[0],c[1]+r*.42,r*.13,900),(label,c[0],c[1]-r*.44,r*.085,700)],(c[0]-r,c[1]-r,c[0]+r,c[1]+r),name,'#15171a',6)
    plate(P[::-1],y-.8,y+.8,name,m,par,'xz',.12,H)
    for i in range(n):
        a=-2*math.pi*i/n; t=Vector((math.cos(a),math.sin(a))); u=Vector((math.sin(a),-math.cos(a))); o=Vector(c)+t*(r-.2)
        q=[o+t*.8+u*-.6,o+t*.3-u*-2.2,o-t*5+u*2.0,o-t*5.4+u*-.5]; plate([(v.x,v.y) for v in q],y-1.35,y+1.35,'tooth',M(tcol),par,'xz',.15)
def saw(name='saw'):
    R=empty(name); g=Grid((-215,112),(-20,124),(-62,128),.7); Y0=48
    # handle loop
    Yh=g.Y-Y0; 
    h1=g.cap((40,Y0,62),(-22,Y0,94),23,18.5); h2=g.cap((-22,Y0,94),(-98,Y0,86),18.5,17.5); h3=g.cap((-98,Y0,86),(-152,Y0,44),17.5,20); low=g.cap((-20,Y0,22),(-120,Y0,38),17,14)
    grip=smin(smin(h1,h2,10),h3,12); loop=smin(grip,low,14); loop=smax(loop,np.abs(Yh)-17.5,8)
    foot=smax(g.poly(ch([(-206,24),(-72,24),(-74,36),(-108,46),(-160,58),(-196,48)],2)),np.abs(Yh)-37,6)
    motor=smin(g.cyl('y',(4,0,8),41,18,112,9),g.cyl('y',(4,0,8),43.5,30,58,4),5)
    gear=smax(g.poly(ch([(-52,-20),(56,-20),(62,20),(50,66),(10,80),(-40,58),(-58,20)],3)),np.maximum(16-g.Y,g.Y-62),6)
    b=smin(smin(smin(motor,gear,8),loop,16),foot,14)
    for i in range(9):
        a=math.radians(i*20-80); x,z=4+27*math.cos(a+math.pi/2+.2),8+27*math.sin(a+math.pi/2+.2)
    vents=9.
    for i in range(5): z=8-20+i*7; vents=np.minimum(vents,g.box((28,109,z),(9,12,1.5),1.2))
    b=smax(b,-vents,.8); tr=g.box((-40,Y0,72),(14,8.6,10),2); b=smax(b,-tr,1.2); seam=np.maximum(np.abs(g.Y-Y0)-.6,-(b+1.1)); b=smax(b,-seam,.5)
    rz=smin(g.poly(ch([(-6,140),(-18,96),(-24,79),(-60,78),(-98,64),(-128,40),(-160,66),(-108,130)],3)),np.maximum(94-g.Y,-(g.X-4)*0-99),1)
    ribs=.4*np.maximum(0,np.sin((g.X*.96+g.Z*.2)*2*math.pi/5.6))*np.clip((-26-g.X)/8,0,1)*np.clip((g.X+112)/8,0,1)
    blue=smax(b,-(rz-.7),.7); m=printed('blue',[('Enpec',-6,8,17,900)],(-60,-60,60,60),name); smesh(g,blue,'body',m,R); smesh(g,smax(b-1-ribs,rz,1.6),'grip',M('rubber'),R)
    smesh(g,smax(g.poly(ch([(-27,82),(-56,82),(-54,66),(-44,64),(-30,69)],2)),np.abs(Yh)-7.6,3),'trig',M('mid'),R); smesh(g,g.box((-16,Y0,86),(5,23,4),2),'lock',M('mid'),R)
    # front pommel
    k=smin(g.cap((40,Y0,46),(70,Y0,60),13,12),g.cap((76,Y0,62),(80,Y0,70),17,16),10); smesh(g,smax(k,-(b-.3),.5),'knob',M('rubber'),R)
    # upper guard in cast magnesium
    up=smax(g.cyl('y',(0,0,0),93,-15,17,5),-16-g.Z-g.X*.05,3); port=g.cap((-70,1,46),(-112,1,30),15,14.5); up=smin(up,port,8); up=smax(up,-g.cap((-100,1,35),(-140,1,18),11.5,11.5),1)
    up=smax(up,-g.cyl('y',(0,0,0),86.5,-8,30,3),1); win=smax(g.cyl('y',(0,0,0),30,-30,-5,2),0*g.X-9,1); up=smax(up,-win,2); rib=np.maximum(np.abs(np.sqrt(g.X**2+g.Z**2)-70)-1.1,np.abs(g.Y+15)-1.2); up=np.minimum(up,smax(rib,-10-g.Z,1))
    smesh(g,up,'guard',printed('cast',[('Enpec',0,51,16,900),('165 mm',-46,14,6.5,700),('5 000 rpm',47,14,6.5,700)],(-95,-20,95,95),'guard'),R)
    gg=Grid((-96,96),(-12,16),(-96,30),.6); an=smax(smax(gg.cyl('y',(0,0,0),88.4,-9,11,2.5),-gg.cyl('y',(0,0,0),84.6,-6,8,1),.8),58-np.sqrt(gg.X**2+gg.Z**2),1.5); ang=np.arctan2(gg.Z,gg.X); an=np.maximum(an,np.maximum(np.sqrt(gg.X**2+gg.Z**2)*np.sin(np.clip(ang+math.radians(24),-1.5,1.5)),-30+0*gg.X)); smesh(gg,smax(an,gg.Z-4,1),'lower',M('alu'),R)
    lathe([(-12,4),(-12,3)],'x',M('steel'),R,'y',(0,0,0),12)
    sawblade(R); lathe([(-9,5),(-9,14),(-8,15.5),(-2,17),(2,17)],'flange',M('steel'),R,'y'); lathe([(-14,7.4),(-13.4,8.1),(-9,8.1)],'bolt',M('black'),R,'y',seg=6); lathe([(-14.4,3.4),(-13.6,3.4)],'bolth',M('hole'),R,'y',seg=6)
    # base plate with blade slot
    out=ch([(-140,-44),(128,-44),(140,-30),(140,82),(128,96),(-140,96)],1); slot=[(-98,-7),(-98,11),(98,11),(98,-7)]
    plate(out,-28.5,-25.5,'base',M('alu'),R,'xy',.8,[slot]); 
    for y in(-44,96): plate([(-138,-28),(126,-28),(126,-20),(-138,-20)],y-1.4,y+1.4,'lip',M('alu'),R,'xz',.8)
    arc=[(120+0,y*1.) for y in()]
    q=[(46*math.cos(a)+40,46*math.sin(a)-26) for a in np.linspace(0,math.pi*.62,30)]; q2=[(34*math.cos(a)+40,34*math.sin(a)-26) for a in np.linspace(math.pi*.62,0,30)]; plate(q+q2,104,107.5,'bevel',M('cast'),R,'yz',.5)
    for i in range(6): a=math.radians(8+i*18); text(str(i*10),5,M('white'),R,(107.7,40+40*math.cos(a),-26+40*math.sin(a)),(math.pi/2,0,math.pi/2),.08)
    lathe([(107,5),(107,9),(120,9),(121,8)],'bk',M('rubber'),R,'x',(0,44,17),48,lambda a,t,r:r-.8*max(0,math.cos(t*8)),40,4)
    plate([(-44,-24),(-34,-24),(-30,60),(-40,62)],88-68,92-68,'depth',M('steel'),R,'xz',.5)
    battery(R,-204,24,'4.0Ah',46); 
    for o in R.children:
        if o.name.startswith(('bat','latch','rail','led')) and not o.name.startswith('leds'): o.location.y=Y0*S
    return R
def sidehandle(par,c=(0,0,0),axis='y',sgn=1,L=118):
    lathe([(sgn*a,r) for a,r in[(0,6),(0,17),(3,19.5),(7,19.5),(11,15),(22,14.2),(55,16.8),(85,15.5),(99,17.5),(106,16),(111,10)]],'sh',M('rubber'),par,axis,c,96,lambda a,t,r:r-(.7*max(0,math.sin(abs(a)*2*math.pi/5)) if 22<abs(a)<98 else 0),40,24)
def grinder():
    R=empty('grinder'); g=Grid((-205,62),(-42,42),(-52,52),.7)
    barrel=smin(g.cap((-150,0,2),(-60,0,0),24.5,25),g.cyl('x',(0,0,0),31.5,-70,8,8),16); foot=smax(g.poly(ch([(-196,-34),(-196,30),(-178,36),(-150,30),(-138,-20),(-150,-34)],2)),g.wide(37),7); foot=smax(foot,0*g.X-99,1)
    b=smin(barrel,foot,16); 
    for i in range(5): b=smax(b,-smax(g.poly([(-180+i*7,18),(-177+i*7,18),(-181+i*7,-14),(-184+i*7,-14)])*1.,-(np.abs(g.Y)-20),.5),.8)
    b=smax(b,-np.maximum(np.abs(g.Y)-.6,-(b+1.1)),.5); rz=smin(g.poly(ch([(-150,60),(-148,8),(-120,-2),(-92,6),(-76,60)],3)),g.poly(ch([(-150,-60),(-140,-14),(-110,-12),(-84,-18),(-74,-60)],3)),1)
    ribs=.4*np.maximum(0,np.sin(g.X*2*math.pi/5.4)); smesh(g,smax(b,-(rz-.7),.7),'body',printed('blue',[('Enpec',-30,1,14,900)],(-90,-30,20,30),'gr'),R); smesh(g,smax(b-1-ribs,rz,1.6),'grip',M('rubber'),R)
    smesh(g,smax(g.poly(ch([(-128,24),(-84,24),(-84,32),(-120,33)],2)),g.wide(9),3),'sw',M('mid'),R)
    hd=smin(g.cyl('x',(0,0,0),30.5,6,24,4),g.cyl('z',(34,0,0),27,-26,24,9),16); smesh(g,hd,'head',M('cast'),R); lathe([(-26,24),(-31,21),(-34,21)],'gn',M('steel'),R,'z',(34,0,0))
    disc=[(-37.5,6),(-37.5,62.5),(-39.4,62.5),(-39.6,6)]; lathe(disc,'disc',M('rubber'),R,'z',(34,0,0),128); lathe([(-39.5,6),(-39.5,26),(-39.8,26),(-39.8,6)],'dl',M('blue'),R,'z',(34,0,0)); lathe([(-39.6,8),(-40,17),(-45,17),(-45.5,15),(-45.5,6)],'nut',M('steel'),R,'z',(34,0,0),64)
    gg=Grid((-40,110),(-72,72),(-46,-24),.6); X=gg.X-34; rr=np.sqrt(X**2+gg.Y**2); gd=smax(smax(gg.cyl('z',(34,0,0),69,-45,-29,2.5),-gg.cyl('z',(34,0,0),66.6,-60,-31.5,1.5),.6),X-8,1); smesh(gg,gd,'gd',M('alu'),R)
    sidehandle(R,(34,-26,0),'y',-1); 
    B=empty('gb'); B.parent=R; battery(B,-96,-162,'4.0Ah',54); B.rotation_euler=(0,math.radians(90),0); B.location=((-196+162)*S,0,(-33)*S)
    return R
def hammer():
    R=empty('hammer'); g=Grid((-128,120),(-44,44),(-172,48),.7)
    bar=smin(g.cyl('x',(0,0,0),36,-88,50,12),smin(g.cap((40,0,0),(92,0,0),28,21),g.cyl('x',(0,0,0),20,60,108,3),8),14); mot=g.cap((18,0,-10),(12,0,-88),35,32); 
    gr=smax(g.poly(ch([(-78,26),(-70,-6),(-76,-60),(-80,-110),(-78,-140),(-122,-140),(-122,-100),(-114,-50),(-116,-10),(-108,26)],3)),g.wide(16.5),14); foot=smax(g.poly(ch([(-124,-161),(44,-161),(48,-140),(40,-108),(-6,-112),(-40,-134),(-78,-130),(-124,-130)],2)),g.wide(36),7)
    b=smin(smin(smin(bar,mot,14),gr,16),foot,16); 
    for i in range(4): b=smax(b,-smax(g.poly([(-2+i*8,-58),(1+i*8,-58),(1+i*8,-88),(-2+i*8,-88)]),-(np.abs(g.Y)-20),.5),.8)
    b=smax(b,-smax(g.poly([(-84,-30),(-60,-30),(-60,-66),(-84,-66)]),g.wide(8.6),1),1); b=smax(b,-np.maximum(np.abs(g.Y)-.6,-(b+1.1)),.5)
    rz=smin(g.poly(ch([(-130,50),(-96,40),(-98,0),(-92,-50),(-96,-128),(-130,-128)],3)),g.poly([(66,60),(130,60),(130,-60),(72,-60)]),1); ribs=.4*np.maximum(0,np.sin(g.Z*2*math.pi/5.4))*np.clip((-60-g.X)/8,0,1)
    smesh(g,smax(b,-(rz-.7),.7),'body',printed('blue',[('Enpec',-14,6,17,900),('SDS-plus',-14,-14,6,700)],(-90,-40,60,40),'ham'),R); smesh(g,smax(b-1-ribs,rz,1.6),'grip',M('rubber'),R); smesh(g,smax(smax(g.poly(ch([(-82,-31),(-66,-31),(-68,-50),(-66,-65),(-82,-65)],2)),g.wide(7.8),4),0*g.X-99,1),'trig',M('mid'),R)
    lathe([(106,16),(106,18.5),(112,20),(126,20),(130,17),(136,14),(137,8)],'sds',M('rubber'),R,sub=2); lathe([(100,20),(100.5,21.4),(105,21.4),(106,20)],'sr',M('blue'),R); drillbit(R,136,5,140,'steel',tip=1,shank=.14,pitch=30)
    lathe([(66,21),(66,27),(82,27),(82,21)],'cl',M('dark'),R); sidehandle(R,(74,-24,-4),'y',-1); lathe([(26,3),(170,3)],'dr',M('steel'),R,'x',(0,-19,20),6)
    for y in(-1,1): lathe([(y*33,14),(y*38,14),(y*39,12.5)],'md',M('mid'),R,'y',(28,0,-30),48); 
    battery(R,-124,-162,'5.0Ah',54); return R
def jigsaw():
    R=empty('jigsaw'); g=Grid((-140,100),(-44,44),(-86,86),.7)
    bd=smax(g.poly(ch([(-60,-30),(76,-34),(84,-6),(80,26),(60,40),(-50,34),(-84,20),(-84,-16)],3)),g.wide(32),16); h=smin(smin(g.cap((56,0,28),(20,0,66),20,17),g.cap((20,0,66),(-60,0,60),17,16),8),g.cap((-60,0,60),(-92,0,14),16,20),12); h=smax(h,g.wide(17.5),8); nose=smax(g.poly(ch([(44,10),(84,10),(84,-46),(76,-52),(50,-52),(44,-40)],2)),g.wide(21),8); foot=smax(g.poly(ch([(-128,-36),(-128,30),(-112,38),(-84,30),(-80,-36)],2)),g.wide(37),7)
    b=smin(smin(smin(bd,h,14),nose,10),foot,14); b=smax(b,-smax(g.poly([(14,56),(-24,56),(-24,40),(14,40)]),g.wide(8.6),1),1)
    for i in range(5): b=smax(b,-smax(g.poly([(-66+i*7,10),(-63+i*7,10),(-67+i*7,-16),(-70+i*7,-16)]),-(np.abs(g.Y)-20),.5),.8)
    b=smax(b,-np.maximum(np.abs(g.Y)-.6,-(b+1.1)),.5); rz=g.poly(ch([(44,100),(40,60),(20,50),(-50,47),(-84,30),(-110,60),(-60,110)],3)); ribs=.4*np.maximum(0,np.sin(g.X*2*math.pi/5.4))
    smesh(g,smax(b,-(rz-.7),.7),'body',printed('blue',[('Enpec',4,4,17,900)],(-90,-40,90,40),'jig'),R); smesh(g,smax(b-1-ribs,rz,1.6),'grip',M('rubber'),R); smesh(g,smax(g.poly(ch([(10,58),(-20,58),(-18,43),(-6,41),(8,45)],2)),g.wide(7.6),3),'trig',M('mid'),R)
    pl=ch([(-86,-36),(96,-36),(104,-26),(104,26),(96,36),(-86,36)],1); plate(pl,-82,-78,'shoe',M('alu'),R,'xy',.9,[[(56,-5),(56,5),(110,5),(110,-5)]] and []); plate([(-50,-79),(60,-79),(52,-40),(-40,-24)],-14,14,'leg',M('cast'),R,'xz',2)
    lathe([(-66,5),(-44,5)],'pl',M('steel'),R,'z',(66,0,0),32); T=[(70,-54)]+[(70 if i%2 else 66.6,-60-i*1.7) for i in range(58)]+[(64,-160),(62,-54)]; plate(T,-.7,.7,'jb',M('steel'),R,'xz',.1); lathe([(-88,3),(-72,3)],'rol',M('steel'),R,'z',(59,0,0),24)
    for y in(-1,1): lathe([(y*30,11),(y*35,11),(y*36,9.5)],'ob',M('mid'),R,'y',(50,0,-14),40)
    B=empty('jbat'); B.parent=R; battery(B,-96,-162,'2.0Ah',42); B.rotation_euler=(0,math.radians(90),0); B.location=((-128+162)*S,0,(-36)*S); return R
def sander():
    R=empty('sander'); g=Grid((-150,70),(-62,62),(-8,120),.7); r=np.sqrt(g.X**2+g.Y**2)
    b=smin(smin(g.cyl('z',(0,0,0),50,14,46,9),g.cap((0,0,40),(0,0,84),34,33),22),g.cap((0,0,82),(10,0,88),36,33),12); neck=smax(g.poly(ch([(-20,96),(-20,52),(-70,46),(-100,50),(-100,98),(-60,100)],2)),g.wide(35),9); b=smin(b,neck,14); b=smax(b,g.Z-112,9)
    for i in range(5): b=smax(b,-smax(g.poly([(-16+i*8,40),(-13+i*8,40),(-13+i*8,24),(-16+i*8,24)]),-(np.abs(g.Y)-20),.5),.8)
    b=smax(b,-np.maximum(np.abs(g.Y)-.6,-(b+1.1)),.5); rz=g.poly(ch([(60,74),(20,82),(-20,92),(-46,130),(70,130)],3)); smesh(g,smax(b,-(rz-.7),.7),'body',printed('blue',[('Enpec',2,60,14,900)],(-90,0,60,100),'sand'),R); smesh(g,smax(b-1,rz,1.6),'grip',M('rubber'),R)
    lathe([(-2,30),(-2,60),(0,62.5),(9,62.5),(12,58),(14,48),(14,20)],'pad',M('rubber'),R,'z'); lathe([(-4,30),(-4,62.3),(-2,62.4),(-2,30)],'grit',M('wood'),R,'z'); 
    lathe([(66,7),(66,9),(80,9),(81,8)],'dial',M('mid'),R,'y',(0,-112,0),40) if 0 else None
    B=empty('sbat'); B.parent=R; battery(B,-96,-162,'2.0Ah',42); B.rotation_euler=(0,math.radians(90),0); B.location=((-100+162)*S,0,(42)*S)
    bag=smax(g.box((-84,0,26),(48,30,17),12),0*g.X-99,1); smesh(g,smin(bag,g.cap((-50,0,26),(-20,0,26),13,13),8),'bag',M('dark'),R); return R
def chainsaw():
    R=empty('chainsaw'); g=Grid((-255,110),(-80,80),(-75,110),1.0)
    eng=smax(g.poly(ch([(-96,-62),(70,-62),(84,-40),(80,20),(50,58),(-40,66),(-92,44)],2)),g.wide(66),14); top=smax(g.poly(ch([(-88,30),(40,30),(34,70),(-10,84),(-70,76)],2)),g.wide(46),12); rh=smin(smin(g.cap((-80,0,34),(-150,0,30),19,16.5),g.cap((-150,0,30),(-222,0,-4),16.5,18),10),g.cap((-222,0,-6),(-226,0,-46),17,15),8); low=smax(g.poly(ch([(-90,-62),(-90,-44),(-150,-50),(-226,-44),(-244,-52),(-236,-62)],2)),g.wide(24),7); b=smin(smin(eng,top,10),smin(rh,low,12),12)
    b=smax(b,-smax(g.poly([(-118,24),(-160,24),(-160,-2),(-118,-2)]),g.wide(8),1),1)
    for i in range(8): b=smax(b,-smax(g.poly([(-52+i*11,18),(-47+i*11,18),(-47+i*11,-34),(-52+i*11,-34)]),-(-g.Y-0*1.-62.5)+0*g.X,.5) if 0 else b,.1) if 0 else b
    b=smax(b,-np.maximum(np.abs(g.Z-24)-.8,-(b+1.4)),.6); rz=smin(g.poly(ch([(-98,80),(-104,30),(-160,16),(-214,-14),(-214,-54),(-262,-54),(-262,60)],3)),1e3+0*g.X,1); smesh(g,smax(b,-(rz-.9),.8),'body',printed('blue',[('Enpec',-42,40,17,900)],(-100,-70,90,90),'chain'),R); smesh(g,smax(b-1-.5*np.maximum(0,np.sin(g.X*2*math.pi/7)),rz,1.6),'grip',M('rubber'),R)
    smesh(g,smax(g.poly(ch([(-122,20),(-150,20),(-148,2),(-138,0),(-124,6)],2)),g.wide(7),3),'trig',M('mid'),R)
    cov=smax(g.poly(ch([(-50,-58),(80,-52),(96,-20),(90,16),(-30,16),(-58,-10)],3)),np.abs(g.Y+66)-9,5); smesh(g,cov,'cover',printed('dark',[('45 cc',10,-20,14,800)],(-60,-60,100,30),'cov'),R)
    for x in(48,72): lathe([(-79,5),(-79,8),(-75,8)],'n',M('steel'),R,'y',(x,0,-14),6)
    # bar + chain
    bar=[(60,-40),(60,6)]+[(430+23*math.cos(a),-17+20*math.sin(a)) for a in np.linspace(math.pi/2,-math.pi/2,22)]; plate(bar[::-1],-68,-64,'bar',printed('alu',[('Enpec',250,-17,17,900)],(60,-45,460,12),'bar','#1a49c4',5),R,'xz',.5)
    path=[(x,8.5) for x in np.arange(70,430,9)]+[(430+27*math.cos(a),-17+25*math.sin(a)) for a in np.linspace(math.pi/2,-math.pi/2,11)[1:-1]]+[(x,-42.5) for x in np.arange(428,70,-9)]
    for i,(p,q) in enumerate(zip(path,path[1:])):
        d=Vector((q[0]-p[0],q[1]-p[1])).normalized(); n=Vector((-d.y,d.x)); m=Vector(p); L=8.2; h=7 if i%3==0 else 4.2; plate([tuple(m+n*-3),tuple(m+d*L+n*-3),tuple(m+d*L+n*(h-2)),tuple(m+d*L*.6+n*(h-1.6)),tuple(m+d*L*.2+n*h),tuple(m+n*(h-1.5))],-69.2 if i%3==0 else -68.4,-63.4,'lk',M('steel') if i%3==0 else M('black'),R,'xz',.4)
    # front handle tube and hand guard
    cu=bpy.data.curves.new('tube','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.125; cu.bevel_resolution=8; sp=cu.splines.new('NURBS'); pts=[(34,72,-50),(34,84,-10),(20,82,70),(12,60,112),(10,0,116),(12,-50,112),(22,-64,60),(24,-62,20)]; sp.points.add(len(pts)-1); sp.use_endpoint_u=True; sp.order_u=4
    for p,q in zip(sp.points,pts): p.co=(*[v*S for v in q],1)
    cu.materials.append(M('rubber')); link(bpy.data.objects.new('tube',cu),R)
    gd=Grid((40,110),(-72,72),(20,150),1.0); hg=smax(smax(np.abs(gd.X-62-np.maximum(gd.Z-60,0)*.22)-2.4,gd.poly(ch([(-66,24),(66,24),(62,120),(44,140),(-44,140),(-62,120)],2),'yz'),2),-gd.poly(ch([(-44,60),(44,60),(38,112),(-38,112)],2),'yz'),2); smesh(gd,hg,'hg',M('dark'),R)
    for c,k in(((-60,0,72),'mid'),): pass
    for x in(-66,-6): lathe([(66,14),(66,19),(75,19),(76,17)],'cap',M('dark'),R,'y',(x,0,-38),64,lambda a,t,r:r-(1.4*max(0,math.cos(t*9)) if a>67 else 0),40,5)
    lathe([(60,46),(66,46),(70,42),(71,20)],'st',M('dark'),R,'y',(-6,0,8),72,lambda a,t,r:r,40,3)
    return R
def vacuum():
    R=empty('vacuum'); g=Grid((-215,215),(-165,165),(0,330),2.2)
    tub=smax(g.poly(ch([(-190,30),(190,30),(200,60),(194,170),(-194,170),(-200,60)],2)),g.poly(ch([(-200,-150),(200,-150),(200,150),(-200,150)],3),'xy')*1.0,16); lid=smax(g.poly(ch([(-196,176),(196,176),(188,262),(150,280),(-150,280),(-188,262)],2)),g.poly(ch([(-200,-150),(200,-150),(200,150),(-200,150)],3),'xy')+2,16)
    lid=smax(lid,-smax(g.poly(ch([(-110,300),(-110,262),(110,262),(110,300)],1)),g.wide(60),6),5); hd=smax(smax(g.poly(ch([(-140,262),(-120,318),(120,318),(140,262),(108,262),(98,296),(-98,296),(-108,262)],2)),g.wide(17),8),0*g.X-99,1)
    smesh(g,tub,'tub',M('dark'),R); smesh(g,lid,'lid',printed('blue',[('Enpec',-40,226,40,900)],(-200,170,200,290),'vac',px=4),R); smesh(g,hd,'hd',M('rubber'),R)
    gg=Grid((-205,205),(-160,160),(166,182),2); smesh(gg,smax(gg.poly(ch([(-192,-143),(192,-143),(192,143),(-192,143)],3),'xy'),np.abs(gg.Z-173.5)-5,1),'gap',M('rubber'),R)
    for y in(-1,1):
        lathe([(y*146,30),(y*146,58),(y*152,63),(y*172,63),(y*176,58),(y*176,20)],'wh',M('rubber'),R,'y',(-135,0,63),96); lathe([(y*174,36),(y*179,36),(y*180,30)],'hub',M('mid'),R,'y',(-135,0,63),64); lathe([(y*100,12),(y*100,24),(y*122,24),(y*122,12)],'ca',M('rubber'),R,'y',(150,0,24),48)
        plate([(52,154),(88,154),(88,204),(52,204)],y*147,y*157,'lt',M('mid'),R,'xz',2)
    lathe([(190,34),(206,34),(207,30),(222,28),(222,20)],'port',M('mid'),R,'x',(0,0,110),64); 
    P=[]
    for i in range(140):
        t=i/139; a=t*1.0; P.append(((222+150*math.sin(t*math.pi*.92)*1.0+20*t),-(t*250),110+90*math.sin(t*math.pi)*1.0-86*t**2))
    V=[];F=[];n=len(P)*4; pts=[Vector(P[0]).lerp(Vector(P[0]),0)]; import itertools
    C=[]
    for i in range(n): u=i/(n-1)*(len(P)-1); k=min(int(u),len(P)-2); C.append(Vector(P[k]).lerp(Vector(P[k+1]),u-k))
    for i,c in enumerate(C):
        d=(C[min(i+1,n-1)]-C[max(i-1,0)]).normalized(); a=d.cross(Vector((0,0,1))).normalized(); b=a.cross(d); r=20+2.0*math.sin(i*2*math.pi/8)
        for k in range(32): t=2*math.pi*k/32; V.append(tuple(c+(a*math.cos(t)+b*math.sin(t))*r))
    for i in range(n-1):
        for k in range(32): F.append((i*32+k,i*32+(k+1)%32,(i+1)*32+(k+1)%32,(i+1)*32+k))
    pmesh(V,F,'hose',M('rubber'),R,ang=180); return R
ALL=dict(drill=lambda:pistol('drill','drill'),driver=lambda:pistol('driver','driver'),wrench=lambda:pistol('wrench','wrench'),saw=saw,grinder=grinder,hammer=hammer,jigsaw=jigsaw,sander=sander,chainsaw=chainsaw,vacuum=vacuum)
