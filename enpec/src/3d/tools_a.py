from lib3d import *
def battery(par,x0=-96,z1=-160,ah='5.0Ah',tall=54,dx=0):
    """slide pack: x0..x0+126, top at z1"""
    g=Grid((x0-6,x0+134),(-46,46),(z1-tall-6,z1+16)); cx=x0+63; cz=z1-tall/2
    side=g.poly(ch([(x0,z1),(x0+126,z1),(x0+126,z1-tall*.55),(x0+118,z1-tall),(x0+6,z1-tall),(x0,z1-tall*.6)],2)); top=g.poly(ch([(x0,-38),(x0+118,-38),(x0+126,-26),(x0+126,26),(x0+118,38),(x0,38)],2),'xy')
    b=smax(side,top,5)
    for i in range(4): b=smax(b,-g.box((cx-26+i*17-6,0,z1-tall+8),(5,60,1.4),1.2),1) if tall>40 else b
    b=smax(b,-(np.maximum(np.abs(g.Z-(z1-9))-.7,-(b+1.1))),.6)                       # seam all round
    b=smax(b,-g.box((x0+127,0,z1-24),(7,21,9),3),1.5)                                   # latch pocket
    m=printed('dark',[(ah,cx+26,z1-26,9,800),('18V',cx-30,z1-26,9,800)],(x0,z1-tall,x0+126,z1),f'bat{ah}{int(x0)}'); P=[smesh(g,b,'bat',m,par)]
    lt=smax(g.box((x0+122,0,z1-22),(4.2,18,7),2.5),-g.box((x0+127,0,z1-20),(2,14,1),.8),.8); P.append(smesh(g,lt,'latch',M('blue'),par))
    rail=smax(g.box((cx-4,0,z1+5),(52,25,6),2),-g.box((cx+6,0,z1+8),(44,30,2.2),.6),.8); P.append(smesh(g,smin(rail,g.box((cx-4,0,z1+8),(50,18,3.5),1.5),.6),'rail',M('rubber'),par))
    for i in range(4): P.append(plate([(p[0]*2.2+i*8-12,p[1]*2.2+z1-38) for p in circ(.8,20)],x0+120,x0+123.6,'led',M('green' if i<3 else 'mid'),par,'yz',.2) if tall>=50 else None)
    return [p for p in P if p]
def handle(g,p):
    """pistol grip + foot field and the rubber region. p: dict"""
    grip=g.poly(ch(p['grip'],3)); w=p.get('w',16.5); r=smax(grip,g.wide(w+2.2*np.exp(-((g.Z+75)/34)**2)),17)
    foot=smax(g.poly(ch(p['foot'],2)),g.poly(ch([(-94,-36),(30,-36),(40,-24),(40,24),(30,36),(-94,36)],2),'xy'),7); return r,foot
def pistol(name,kind):
    R=empty(name); drill=kind=='drill'; wr=kind=='wrench'; g=Grid((-112,64),(-44,44),(-172,46))
    grip=[(-6,-6),(-9,-34),(-17,-60),(-27,-100),(-33,-138),(-84,-138),(-80,-104),(-71,-66),(-70,-30),(-78,-6)]; foot=[(-98,-161),(38,-161),(38,-150),(18,-141),(-26,-128),(-80,-126),(-98,-146)]
    r,ft=handle(g,dict(grip=grip,foot=foot)); rear=-92 if drill else -74; front=26 if drill else 22; rad=32.5 if drill else 31.5
    mot=g.cyl('x',(0,0,0),rad,rear,front,9); mot=smin(mot,g.cyl('x',(0,0,0),rad+1.8,-16,front-4,4),6)
    flat=smax(mot,np.abs(g.Y)-(rad-1.2),7)                                             # slightly flattened cheeks for the print
    b=smin(smin(flat,r,16),ft,20)
    led=smax(g.box((26,0,-140),(9,10,9),1.5),b+.2,.6); b=smax(b,-(g.box((26,0,-140),(9.8,10.8,9.8),1.8)),.6); b=smin(b,smax(g.box((26,0,-140),(11,11.6,11),1.5),led*0+g.Z+146,.5),.3)
    tr=[(-14,-31),(6,-30),(4,-44),(-1,-56),(-3,-69),(-24,-69)]; b=smax(b,-(smax(g.poly([(-30,-29),(20,-29),(20,-71),(-30,-71)]),g.wide(9),1)),1)
    # vents in the motor cheeks
    for i in range(4 if drill else 3):
        x=rear+(17 if drill else 15)+i*6; s=smax(g.poly([(x-1.4,20),(x+1.4,20),(x+5.4,-8),(x+2.6,-8)]),-(np.abs(g.Y)-20),.5); b=smax(b,-s,.8)
    seam=np.maximum(np.abs(g.Y)-.55,-(b+1.0)); b=smax(b,-seam,.5)
    rz=smin(g.poly(ch([(rear-8,40),(rear+13,40),(rear+9,10),(rear+13,-14),(-60,-34),(-50,-66),(-54,-100),(-56,-133),(-100,-133),(-100,-60),(rear-8,-20)],3)),g.poly(ch([(12,-73),(-22,-71),(-28,-100),(-36,-135),(-10,-140),(10,-100)],3)),1)
    base=b; blue=smax(base,-(rz-.7),.7); 
    ribs=.35*np.maximum(0,np.sin((g.Z+g.X*.28)*2*math.pi/5.2))*np.clip((-28-g.Z)/8,0,1)*np.clip((g.Z+128)/8,0,1)
    rub=smax(base-1.0-ribs,rz,1.6)
    lx=-17 if drill else -13; lab=[('Enpec',lx,2,13 if drill else 12,900)]
    smesh(g,blue,'body',printed('blue',lab,(-100,-40,30,40),name),R); smesh(g,rub,'grip',M('rubber'),R)
    smesh(g,smax(smax(g.poly(ch(tr,2)),g.wide(7.8),4),-(smax(g.poly(ch([(8,-36),(16,-36),(16,-64),(4,-64),(1,-50)],2)),g.wide(20),1)),2),'trig',M('mid'),R)
    smesh(g,smax(g.poly(ch([(-29,-19),(-15,-19),(-13,-26),(-30,-26)],1)),g.wide(21),1.5),'dir',M('mid'),R)
    smesh(g,led,'led',M('led'),R)
    smesh(g,smax(smax(ft-.9,g.poly([(-110,-156),(50,-156),(50,-175),(-110,-175)]),1),g.Z*-1-162,1),'shoe',M('dark'),R)
    for y in(-1,1):
        q=17.6
        for x,z in((-41,-24),(-68,-124)): screw(R,x,y*(q+1.3),z)
        screw(R,16,y*36.0-y*.9,-152)
    plate([(-14,-148),(8,-148),(8,-143.2),(-14,-143.2)],36.3,38.2,'clip',M('steel'),R,'xz',.5)
    battery(R,-96,-162,'4.0Ah' if drill or wr else '2.0Ah',54 if drill or wr else 40)
    # back of the motor: a ring, a name and the charge of the pack, so the rear view says something
    lathe([(rear-.6,23.4),(rear-2.0,23.0),(rear-2.0,21.2),(rear-.6,20.8)],'rring',M('blue'),R); text('Enpec',9.5,M('white'),R,(rear-1.55,0,.2),(math.pi/2,0,-math.pi/2),.12)
    for a in(45,135,225,315): lathe([(rear-.8,2.6),(rear-1.9,2.6),(rear-2.0,2.2)],'rs',M('steel'),R,'x',(0,26.3*math.cos(math.radians(a)),26.3*math.sin(math.radians(a))),24)
    text('18V',11,M('white'),R,(-96.3,0,-184),(math.pi/2,0,-math.pi/2),.12)
    if drill:
        lathe([(24,20),(24,31),(26,33.6),(47,33),(49,31)],'coll',M('rubber'),R,fn=lambda a,t,r:r-(1.3*max(0,math.cos(t*30))**2 if 27<a<47 else 0),seg=360,sub=6)
        lathe([(48.5,20),(48.5,30),(50,31),(62,29.5),(63.5,28)],'ring',M('dark'),R)
        for i in range(21):
            a=math.radians(90+i*17.1); o=text(str(i+1) if i<20 else 'DRILL',4.0 if i<20 else 0.1,M('white'),R,(56,30.4*math.cos(a),30.4*math.sin(a)),(0,0,0)); n=Vector((.12,math.cos(a),math.sin(a))).normalized(); up=Vector((1,0,0)); up=(up-n*up.dot(n)).normalized(); rt=up.cross(n); o.rotation_euler=Matrix((rt,up,n)).transposed().to_euler()
        lathe([(63.5,18),(63.5,24),(65,25.4),(69,25.4),(70,24)],'neck',M('steel'),R)
        lathe([(70,14),(70,22.4),(71.5,23.6),(100,23.2),(102,22),(114,16.5),(117,13.5),(117,6)],'chuck',M('black'),R,fn=lambda a,t,r:r-(1.0*max(0,math.cos(t*18))**3 if 74<a<98 else 0),seg=288,sub=4)
        lathe([(101,22.7),(101.8,23),(103.6,22.2),(104,21.3)],'cring',M('blue'),R)
        for k in range(3):
            a=2*math.pi*k/3+.5; pmesh(*prism([(112,3.0),(112,10),(124,5.2),(124,3.0)],2.4,a),'jaw',M('steel'),R)
        drillbit(R,118,3.2,78,'steel')
    elif wr:
        lathe([(18,20),(18,33),(20,35.5),(30,35),(32,33)],'bump',M('rubber'),R,sub=2)
        lathe([(30,18),(30,33.6),(36,34.4),(58,33.5),(76,27),(86,21),(92,19),(92,8)],'case',M('cast'),R,sub=3)
        lathe([(80,10),(84,25),(90,25),(95,21),(96,18),(96,8)],'nose',M('rubber'),R,sub=2)
        lathe([(94,8),(94,12.5),(104,12.5),(104,8)],'anv',M('steel'),R)
        lathe([(101,14),(102,16.5),(122,16.5),(125,15),(139,15),(140,14.2),(140,10.6)],'sock',M('black'),R)
        lathe([(139.6,10.9),(140.2,10.9)],'sockh',M('hole'),R,seg=6)
        lathe([(105,16.6),(106,17),(108,17),(109,16.6)],'sockr',M('blue'),R)
    else:
        lathe([(18,20),(18,30),(20,32),(27,31.6),(28.5,30)],'bump',M('rubber'),R,sub=2)
        lathe([(27,18),(27,29.2),(28,29.9)]+[(28+38*i/40,15.5+14.4*(.5+.5*math.cos(math.pi*(i/40)**1.25))) for i in range(1,41)]+[(68,14),(68,8)],'case',M('cast'),R,sub=1,seg=256)
        lathe([(60,10),(64,19.5),(67,19.3),(70,16),(71,14.2),(71,8)],'nose',M('rubber'),R,sub=2)
        lathe([(70,8),(70,10),(71,10.8),(83,10.8),(84,10),(84,5)],'colt',M('steel'),R,fn=lambda a,t,r:r-(.5*max(0,math.cos(t*20))**2 if 72.5<a<81.5 else 0),seg=240,sub=6)
        hexbit(R,82,46)
    return R
def prism(p,w,a):
    V=[];F=[]
    for s in(-1,1):
        for x,r in p: V.append((x,r*math.cos(a)-s*w*math.sin(a),r*math.sin(a)+s*w*math.cos(a)))
    n=len(p); F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]; return V,F
def drillbit(par,x,r,L,m='steel',c=(0,0,0),tip=None,pitch=None,shank=.3,axis='x'):
    pitch=pitch or r*7.5
    def f(a,t,q):
        if a<x+L*shank or q<r*.6: return q
        u=(t-2*math.pi*a/pitch)%math.pi; d=abs(u-math.pi/2)/(math.pi/2); e=min(1,(a-x-L*shank)/(r*1.5)); return q*(1-e*(.48*max(0,1-(d/.72)**2)**.6))
    P=[(x,r*.92),(x+L*shank,r*.92)]+[(x+L*(shank+(1-shank)*i/150*.97),r) for i in range(1,151)]+[(x+L+r*.2,.25)]
    o=lathe(P,'bit',M(m),par,axis,c,64,f,60)
    if tip: lathe([(x+L*.955,r*.9),(x+L*.97,r*1.12),(x+L+r*.1,r*.7),(x+L+r*.45,.3)],'tip',M('carb'),par,axis,c,4,None,10)
    return o
def hexbit(par,x,L,c=(0,0,0),m='steel',ph=True,axis='x'):
    r=3.67; lathe([(x,r*.85),(x+.8,r),(x+L*.35,r),(x+L*.36,r*.8),(x+L*.42,r*.8),(x+L*.43,r),(x+L*.62,r),(x+L*.66,2.9)],'hx',M(m),par,axis,c,6,None,20)
    lathe([(x+L*.62,2.9),(x+L*.86,2.9),(x+L-1.2,1.6),(x+L,.8)],'ph',M(m),par,axis,c,64,(lambda a,t,q:q*(1-.42*abs(math.sin(2*t))**1.2) if a>x+L*.80 else q),40,8)
