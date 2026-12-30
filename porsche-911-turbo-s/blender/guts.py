"""Механика 911 Turbo S для среза. Упрощена, но узлы стоят на своих местах: мотор за задней осью, привод на обе оси.
x вперёд, y влево, z вверх. Оси колёс x=±1.215"""
import random
random.seed(4); H=math.pi/2; GUTS=[]; KN=[]
def mt(n,c,ro,me,em=None):
    m=D.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=ro; b.inputs['Metallic'].default_value=me
    if n.startswith('cast'):    # литьё: мелкая рябь
        t=m.node_tree; z=t.nodes.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=190; z.inputs['Detail'].default_value=3; tc=t.nodes.new('ShaderNodeTexCoord'); t.links.new(tc.outputs['Object'],z.inputs['Vector']); bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.22; bp.inputs['Distance'].default_value=.002; t.links.new(z.outputs[0],bp.inputs['Height']); t.links.new(bp.outputs[0],b.inputs['Normal'])
    return m
CAST=mt('cast',(.46,.48,.51),.42,1); MACH=mt('mach',(.72,.74,.77),.20,1); DK=mt('dkcast',(.055,.058,.065),.45,.85); PLB=mt('plb',(.012,.012,.014),.42,0); STEEL=mt('steel',(.33,.30,.28),.26,1); HOT=mt('hot',(.36,.21,.13),.28,1); RUB=mt('rub',(.008,.008,.009),.6,0); YEL=mt('yel',(.72,.46,0),.35,0); FRAME=mt('castframe',(.105,.115,.13),.50,.85); COPP=mt('copp',(.55,.27,.12),.3,1); FOIL=mt('foil',(.62,.63,.65),.33,1)
def reg(o,m,bev=0,sm=True,seg=3):
    if m: o.data.materials.append(m)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; b.limit_method='ANGLE'
    if sm and o.type=='MESH':
        for p in o.data.polygons: p.use_smooth=True
        w=o.modifiers.new('w','WEIGHTED_NORMAL')
    GUTS.append(o); return o
def box(x,y,z,a,b,c,m,bev=.012,rot=(0,0,0)): bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=rot); o=bpy.context.object; o.scale=(a,b,c); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return reg(o,m,min(bev,a*.45,b*.45,c*.45))
def cyl(x,y,z,r_,d,m,rot=(0,0,0),bev=.004,v=40): bpy.ops.mesh.primitive_cylinder_add(radius=r_,depth=d,location=(x,y,z),rotation=rot,vertices=v); return reg(bpy.context.object,m,min(bev,r_*.4,d*.4))
AX=(0,H,0); AY=(H,0,0)          # вдоль машины / поперёк
def tor(x,y,z,R,r_,m,rot=(0,0,0)): bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r_,location=(x,y,z),rotation=rot,major_segments=48,minor_segments=12); return reg(bpy.context.object,m)
def tube(pts,r_,m,res=10):
    c=D.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r_; c.bevel_resolution=4; c.resolution_u=res; s=c.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1)
    for b,p in zip(s.bezier_points,pts): b.co=p; b.handle_left_type=b.handle_right_type='AUTO'
    o=D.objects.new('t',c); S.collection.objects.link(o); c.materials.append(m); c.use_fill_caps=True; GUTS.append(o); return o
def spring(x,y,z0,z1,R,r_,m,n=7,tilt=0):
    k=n*16; tube([(x+R*math.cos(2*math.pi*n*i/k),y+tilt*(i/k)+R*math.sin(2*math.pi*n*i/k),z0+(z1-z0)*i/k) for i in range(k+1)],r_,m,2)
def bolt(x,y,z,r_=.006,rot=(0,0,0),m=None): cyl(x,y,z,r_,.008,m or MACH,rot,.001,6)
# ---- мотор
ex,ez=-1.66,.40
box(ex,0,ez,.60,.30,.30,CAST,.03); box(ex,0,ez-.18,.56,.46,.09,DK,.02); 
for i in range(9): box(ex-.26+i*.065,0,ez-.232,.012,.42,.02,CAST,.003)
for i in range(5):
    for s in(-1,1): bolt(ex-.24+i*.12,s*.215,ez-.13,.007)
for s in(-1,1):
    for i in range(3):
        x=ex+(i-1)*.185+s*.016
        cyl(x,s*.205,ez,.072,.13,CAST,AY)
        for k in range(5): cyl(x,s*(.160+k*.024),ez,.084,.008,MACH,AY,.002,48)
        cyl(x,s*.462,ez+.028,.020,.055,PLB,AY); tube([(x,s*.49,ez+.028),(x+.02,s*.505,ez+.10),(x+.07,s*.40,ez+.20),(ex+.33,s*.16,ez+.25)],.005,RUB)     # катушки и провода
        tube([(x,s*.33,ez+.07),(x,s*.34,ez+.17),(x+.01,s*.25,ez+.245),(x+.01,s*.15,ez+.25)],.030,CAST)                # впуск
        cyl(x,s*.335,ez+.085,.040,.02,MACH,(0,0,0),.003)
        tube([(x,s*.36,ez-.075),(x-.01,s*.40,ez-.14),(ex+.12,s*.47,ez-.155),(ex+.24,s*.50,ez-.13)],.021,HOT)            # выпуск к турбине
        cyl(x,s*.36,ez-.075,.034,.014,STEEL)
        for q in(-1,1): bolt(x+q*.055,s*.447,ez-.06,.006,AY); bolt(x+q*.055,s*.447,ez+.075,.006,AY)
    box(ex+s*.016,s*.345,ez,.56,.12,.17,CAST,.02); box(ex+s*.016,s*.425,ez+.005,.54,.035,.145,DK,.012)                       # головки, крышки
    for k in range(8): box(ex-.23+k*.066+s*.016,s*.445,ez+.005,.010,.008,.12,DK,.002)
    # турбина с изменяемой геометрией: горячая и холодная улитки
    tx,ty,tz=ex+.33,s*.505,ez-.115
    tor(tx,ty,tz,.066,.036,HOT,AY); cyl(tx,ty,tz,.070,.06,HOT,AY); cyl(tx,ty-s*.065,tz,.045,.09,CAST,AY); tor(tx,ty-s*.125,tz,.070,.034,CAST,AY); cyl(tx,ty-s*.125,tz,.074,.05,CAST,AY); cyl(tx,ty-s*.165,tz,.040,.05,MACH,AY); cyl(tx,ty-s*.192,tz,.012,.01,MACH,AY,.003,6)
    for k in range(9): a=2*math.pi*k/9; box(tx+.022*math.cos(a),ty-s*.186,tz+.022*math.sin(a),.030,.006,.004,MACH,.001,(0,-a,.0))
    cyl(tx+.02,ty+s*.01,tz+.105,.030,.05,MACH); tube([(tx+.02,ty+s*.01,tz+.08),(tx+.05,ty+s*.02,tz+.03)],.005,MACH)                # привод лопаток
    tube([(tx-.05,ty-s*.125,tz+.07),(tx-.02,ty-s*.10,tz+.20),(ex+.12,s*.44,ez+.27),(ex-.10,s*.40,ez+.315)],.030,PLB)                 # наддув вверх
    # охладитель наддува под крышкой
    box(ex-.14,s*.33,ez+.325,.30,.26,.085,FOIL,.012)
    for k in range(15): box(ex-.275+k*.0193,s*.33,ez+.372,.004,.235,.012,FOIL,.001)
    tube([(ex-.14,s*.20,ez+.32),(ex-.10,s*.13,ez+.32),(ex-.02,s*.07,ez+.30)],.030,PLB)
    # выхлоп
    tube([(tx,ty+s*.02,tz),(tx-.12,ty+s*.075,tz-.03),(ex-.10,s*.55,ez-.15),(ex-.30,s*.50,ez-.14)],.032,HOT); 
    cyl(ex-.40,s*.40,ez-.13,.088,.44,STEEL,AY,.03); [tor(ex-.40,s*(.24+k*.107),ez-.13,.088,.005,STEEL,AY) for k in range(4)]
    for k in(-1,1): tube([(ex-.44,s*(.46+k*.045),ez-.12),(ex-.52,s*(.46+k*.045),ez-.115),(ex-.60,s*(.46+k*.045),ez-.11)],.026,MACH)
cyl(ex+.0,0,ez+.265,.066,.52,CAST,AX,.02); cyl(ex-.31,0,ez+.265,.050,.12,MACH,AX); tor(ex-.255,0,ez+.265,.066,.008,MACH,AX)                 # общий впуск, дроссель
for y,z,r_ in((0,-.05,.088),(.155,.10,.052),(-.155,.105,.058),(.02,.165,.040),(-.13,-.13,.045),(.15,-.10,.050)):                    # шкивы сзади
    cyl(ex-.335,y,ez+z,r_,.036,DK,AX,.004,56); cyl(ex-.356,y,ez+z,r_*.62,.014,MACH,AX); [tor(ex-.327-k*.008,y,ez+z,r_+.001,.0022,DK,AX) for k in range(3)]; bolt(ex-.366,y,ez+z,.010,AX)
tube([(ex-.336,.09,ez-.05),(ex-.336,.207,ez+.10),(ex-.336,.15,ez+.152),(ex-.336,.02,ez+.205),(ex-.336,-.15,ez+.163),(ex-.336,-.213,ez+.10),(ex-.336,-.175,ez-.13),(ex-.336,-.02,ez-.138),(ex-.336,.09,ez-.05)],.008,RUB)
cyl(ex+.14,.10,ez+.20,.042,.11,DK); tor(ex+.14,.10,ez+.25,.042,.004,MACH)                                                                      # масляный фильтр
# ---- коробка PDK, привод
cyl(-1.315,0,.385,.205,.085,CAST,AX,.012,64); [bolt(-1.268,.185*math.cos(a),.385+.185*math.sin(a),.008,AX) for a in[2*math.pi*k/14 for k in range(14)]]
box(-1.02,0,.375,.52,.33,.31,CAST,.05); box(-.66,0,.365,.26,.25,.24,CAST,.045); box(-1.0,0,.205,.46,.27,.05,DK,.015); box(-1.04,.02,.545,.30,.20,.05,PLB,.015)
for k in range(8): box(-1.24+k*.062,0,.375,.012,.345,.325,CAST,.004)
for s in(-1,1): [bolt(-1.2+k*.08,s*.13,.182,.006) for k in range(6)]
cyl(-1.215,0,.355,.115,.44,CAST,AY,.02)
cyl(-.50,0,.345,.060,.10,DK,AX); cyl(.30,0,.295,.030,1.58,MACH,AX,.004); [cyl(x,0,.295+.0,.052,.05,DK,AX) for x in(-.42,.30,1.02)]; [tor(x,0,.295,.045,.010,RUB,AX) for x in(-.46,.34,1.06)]
box(1.20,0,.300,.24,.21,.19,CAST,.04); [box(1.12+k*.035,0,.300,.008,.22,.20,CAST,.003) for k in range(5)]
for x in(1.215,-1.215):
    z0=.345
    for s in(-1,1):
        cyl(x,s*.42,z0,.015,.50,MACH,AY); [cyl(x,s*(.20+k*.013),z0,.050-k*.004,.009,RUB,AY,.003) for k in range(5)]; [cyl(x,s*(.66-k*.013),z0,.052-k*.004,.009,RUB,AY,.003) for k in range(5)]      # полуоси и пыльники
        # рычаги
        tube([(x+.17,s*.30,.215),(x+.05,s*.50,.205),(x-.01,s*.70,.215)],.018,MACH); tube([(x-.18,s*.30,.215),(x-.08,s*.50,.205),(x-.01,s*.70,.215)],.018,MACH)
        tube([(x+.10,s*.36,.52),(x+.02,s*.66,.50)],.013,MACH); tube([(x-.12,s*.36,.50),(x-.02,s*.66,.49)],.013,MACH)
        [cyl(x+q,s*.30,.215,.028,.035,RUB,AX) for q in(.17,-.18)]; cyl(x,s*.70,.215,.024,.05,DK)
        # стойка: пружина и амортизатор
        cyl(x+.06,s*.565,.42,.034,.34,MACH); cyl(x+.06,s*.555,.62,.016,.22,MACH); spring(x+.06,s*.565,.40,.70,.062,.0085,YEL,6,-s*.012); cyl(x+.06,s*.565,.395,.072,.014,DK); cyl(x+.06,s*.553,.712,.074,.020,DK); tor(x+.06,s*.553,.725,.050,.010,RUB)
        KN.append((s,cyl(x,s*.700,.345,.085,.05,CAST,AY,.012,48))); KN.append((s,box(x+.02,s*.700,.47,.05,.035,.16,CAST,.014)))                                                                                                   # кулак
    tube([(x+.22,-.60,.24),(x+.25,-.42,.23),(x+.26,0,.225),(x+.25,.42,.23),(x+.22,.60,.24)],.013,DK)                                             # стабилизатор
    box(x+.0,0,.185,.42,.52,.030,FRAME,.012); [cyl(x+q*.17,s*.25,.195,.030,.06,FRAME) for q in(-1,1) for s in(-1,1)]
cyl(1.36,0,.285,.030,.78,CAST,AY); [tube([(1.36,s*.39,.285),(1.34,s*.55,.285),(1.30,s*.69,.285)],.010,MACH) for s in(-1,1)]; cyl(1.36,-.16,.31,.05,.14,DK,AY); tube([(1.36,.34,.31),(1.18,.35,.42),(.95,.36,.55),(.72,.36,.67)],.012,MACH)       # рулевая рейка и вал
# ---- перед: радиаторы, бак, батарея
for s in(-1,1):
    box(1.80,s*.57,.315,.045,.27,.22,FOIL,.006,(0,0,-s*.62)); [box(1.822,s*.583,.215+k*.0125,.010,.255,.0035,DK,.001,(0,0,-s*.62)) for k in range(17)]
    tube([(1.90,s*.46,.42),(1.75,s*.40,.36),(1.45,s*.41,.20),(.6,s*.36,.165),(-.6,s*.36,.165),(-1.25,s*.30,.18),(ex+.28,s*.20,ez-.02)],.019,RUB)     # охлаждение мотора вдоль днища
box(1.93,0,.285,.040,.54,.17,FOIL,.006); [box(1.952,0,.21+k*.0125,.010,.52,.0035,DK,.001) for k in range(13)]
box(.93,0,.45,.34,.92,.26,PLB,.07); box(.93,0,.615,.20,.30,.02,DK,.008); cyl(.93,.30,.62,.055,.03,DK); tube([(.93,.30,.63),(1.0,.55,.68),(1.05,.72,.75)],.022,RUB)
box(1.62,-.17,.46,.18,.27,.18,PLB,.012); [cyl(1.62,-.25+k*.16,.56,.012,.02,MACH) for k in(0,1)]; tube([(1.62,-.25,.56),(1.35,-.30,.58),(.7,-.50,.30),(-.5,-.50,.20),(-1.2,-.40,.30),(ex+.2,-.28,ez-.02)],.009,COPP)
tube([(1.62,-.09,.56),(1.45,.05,.60),(1.30,.20,.60)],.009,COPP); cyl(1.42,.24,.47,.055,.16,DK); cyl(1.42,.24,.56,.03,.03,YEL)
# ---- силовой каркас
for s in(-1,1):
    box(-.02,s*.735,.205,2.05,.10,.15,FRAME,.02); box(-.02,s*.735,.292,1.95,.050,.030,FRAME,.010); box(-.02,s*.788,.205,1.95,.010,.060,FRAME,.004)                     # пороги
    box(1.42,s*.36,.42,1.08,.065,.085,FRAME,.015); box(-1.55,s*.56,.50,1.05,.07,.09,FRAME,.015)                                                 # лонжероны
    [ (cyl(x,s*.553,.735,.098,.030,FRAME,(0,0,0),.008,48),cyl(x,s*.553,.755,.060,.020,MACH,(0,0,0),.004,40),[bolt(x+.076*math.cos(k*2.094),s*.553+.076*math.sin(k*2.094),.753,.008) for k in range(3)],box(x,s*.44,.66,.17,.018,.17,FRAME,.008),box(x-.085,s*.50,.66,.014,.13,.16,FRAME,.006),box(x+.085,s*.50,.66,.014,.13,.16,FRAME,.006)) for x in(1.275,-1.155)]                                                     # чашки стоек
    tube([(.98,s*.68,.30),(.90,s*.70,.60),(.70,s*.68,.80),(.38,s*.60,1.02),(.10,s*.545,1.115)],.017,FRAME); tube([(.10,s*.545,1.115),(-.35,s*.53,1.135),(-.75,s*.52,1.08),(-1.15,s*.50,.92),(-1.55,s*.52,.66)],.017,FRAME); tube([(-.52,s*.70,.28),(-.56,s*.69,.70),(-.50,s*.60,.98),(-.42,s*.535,1.125)],.019,FRAME)      # стойки кузова
box(2.00,0,.42,.05,.96,.09,FRAME,.015); box(-2.16,0,.47,.05,1.10,.10,FRAME,.015); box(.68,0,.36,.025,1.30,.30,FRAME,.01); [box(.695,-.55+k*.22,.36,.02,.028,.27,FRAME,.006) for k in range(6)]; box(.70,-.30,.56,.05,.42,.10,PLB,.02); cyl(.73,.36,.52,.10,.06,DK,AX,.02); box(-.80,0,.42,.03,1.28,.40,FRAME,.01); [box(-.78,-.55+k*.22,.42,.02,.03,.36,FRAME,.006) for k in range(6)]
box(-.06,0,.135,1.62,1.36,.022,FRAME,.006); [box(-.70+k*.23,0,.152,.05,1.34,.022,FRAME,.006) for k in range(7)]; box(-.05,0,.21,1.50,.22,.14,FRAME,.03)
tube([(.10,-.545,1.115),(.10,0,1.135),(.10,.545,1.115)],.015,FRAME); tube([(-.42,-.535,1.125),(-.42,0,1.15),(-.42,.535,1.125)],.015,FRAME)
for o in GUTS: COL.objects.link(o)
