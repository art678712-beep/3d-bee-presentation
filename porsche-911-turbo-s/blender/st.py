import bpy,math,os,sys,time
from mathutils import Vector,Matrix
W0=os.path.dirname(os.path.abspath(__file__))
def E(k,d):
    v=os.environ.get(k); return d if v is None else type(d)(v)
bpy.ops.wm.open_mainfile(filepath=W0+'/car0.blend'); D=bpy.data; S=bpy.context.scene
CAR=[o for o in D.objects if o.type=='MESH']
hx,hy=S['hinge']
def mk(name,c,me=0.,ro=.5,**k):
    m=D.materials[name]; m.use_nodes=True; T=m.node_tree; T.nodes.clear(); b=T.nodes.new('ShaderNodeBsdfPrincipled'); o=T.nodes.new('ShaderNodeOutputMaterial'); T.links.new(b.outputs[0],o.inputs[0])
    b.inputs['Base Color'].default_value=(*c,1); b.inputs['Metallic'].default_value=me; b.inputs['Roughness'].default_value=ro
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=(*v,1) if isinstance(v,tuple) else v
    return b,T
MT=dict(tires=((.0075,.0075,.008),0,.62),belts=((.03,.03,.032),0,.7),black_metal=((.0176,)*3,.83,.42),invisible_all=((.0034,)*3,0,.7),carbon_int=((.02,.02,.022),.2,.3),chrom_int=((.45,)*3,1,.22),Discs=((.30,.30,.31),1,.32),dynamics=((.012,)*3,.3,.5),bl_pl__GL_int_ext=((.0034,)*3,0,.09),headlights_plastic_ring=((.0133,)*3,0,.14),hedlights_grid=((.025,)*3,0,.5),headlights_pattern=((.30,)*3,.8,.12),rim_chrome=((.62,.63,.65),1,.18),monitor=((.0207,)*3,0,.07),Mirror=((.6,)*3,1,.02),pipes_chrom=((.42,.42,.43),1,.18),bl_pl_M_int=((.0055,)*3,0,.6),interior_grid=((.015,)*3,0,.13),bl_pl_M_ext=((.0125,)*3,0,.45),reflectors=((.35,.02,.02),.4,.3),reisin=((.0139,)*3,0,.7),rug_interior=((.014,)*3,0,.95),upholstery=((.03,.03,.033),0,.9),windows_dots=((.004,)*3,0,.6),windows_edge=((.004,.004,.004),0,.5))
for n,(c,me,ro) in MT.items(): mk(n,c,me,ro)
# краска: металлик под лаком; vals = цвет, металличность, шероховатость
PAINTS=dict(silver=((.44,.455,.475),.82,.33),black=((.0045,.0045,.0055),.35,.25),white=((.74,.745,.74),0.,.32),red=((.40,.008,.010),.15,.30),blue=((.010,.060,.26),.72,.27),grey=((.125,.132,.142),.80,.30),green=((.014,.070,.043),.68,.28))
def paint(k):
    c,me,ro=PAINTS[k]; b,T=mk('body_main',c,me,ro,Coat_Weight=1.,Coat_Roughness=.012,Coat_IOR=1.5); N=T.nodes
    v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=1500; tc=N.new('ShaderNodeTexCoord'); T.links.new(tc.outputs['Object'],v.inputs['Vector'])
    s=N.new('ShaderNodeVectorMath'); s.operation='SUBTRACT'; s.inputs[1].default_value=(.5,.5,.5); T.links.new(v.outputs['Color'],s.inputs[0]); sc=N.new('ShaderNodeVectorMath'); sc.operation='SCALE'; sc.inputs['Scale'].default_value=E('FLK',.02) if me>.1 else 0; T.links.new(s.outputs[0],sc.inputs[0]); g=N.new('ShaderNodeNewGeometry'); a=N.new('ShaderNodeVectorMath'); T.links.new(g.outputs['Normal'],a.inputs[0]); T.links.new(sc.outputs[0],a.inputs[1]); nn=N.new('ShaderNodeVectorMath'); nn.operation='NORMALIZE'; T.links.new(a.outputs[0],nn.inputs[0]); T.links.new(nn.outputs[0],b.inputs['Normal'])
RIMS=dict(black=((.012,.0125,.014),.85,.24),silver=((.50,.51,.53),.95,.24),satin=((.16,.145,.125),.95,.34))
CALS=dict(yellow=((.78,.50,.0),0.,.28),black=((.008,)*3,0.,.22),red=((.52,.006,.008),0.,.28))
LEA=dict(bordeaux=((.062,.0035,.0065),(.034,.0028,.005),(.42,.40,.38)),black=((.014,.014,.015),(.012,.012,.013),(.34,.34,.36)),cognac=((.074,.030,.0145),(.054,.0225,.0115),(.46,.42,.36)),chalk=((.42,.40,.365),(.34,.325,.30),(.10,.10,.10)))
def rims(k): mk('rim_black',*RIMS[k])
def cal(k): c,m,r=CALS[k]; mk('brakes',c,m,r,Coat_Weight=.6)
def leather(k):
    a,b,s=LEA[k]
    for n,c in(('leather_int',a),('leather_perforated',b),('pl_leather_int',(.016,.016,.017))):
        q,T=mk(n,c,0,.46); z=T.nodes.new('ShaderNodeTexVoronoi'); z.inputs['Scale'].default_value=520; tc=T.nodes.new('ShaderNodeTexCoord'); T.links.new(tc.outputs['Object'],z.inputs['Vector']); bp=T.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.25; bp.inputs['Distance'].default_value=.0006; T.links.new(z.outputs['Distance'],bp.inputs['Height']); T.links.new(bp.outputs[0],q.inputs['Normal'])
    mk('leather_seam',s,0,.6)
paint(E('PAINT','silver')); rims(E('RIM','black')); cal(E('CAL','yellow')); leather(E('LEA','bordeaux'))
def glass(name,tint):
    m=D.materials[name]; m.use_nodes=True; T=m.node_tree; T.nodes.clear(); o=T.nodes.new('ShaderNodeOutputMaterial'); tr=T.nodes.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(*tint,1); gl=T.nodes.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=0.; f=T.nodes.new('ShaderNodeFresnel'); f.inputs[0].default_value=1.45; mx=T.nodes.new('ShaderNodeMixShader'); ge=T.nodes.new('ShaderNodeNewGeometry'); bf=T.nodes.new('ShaderNodeMath'); bf.operation='SUBTRACT'; bf.inputs[0].default_value=1; T.links.new(ge.outputs['Backfacing'],bf.inputs[1]); mu=T.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.use_clamp=True; T.links.new(f.outputs[0],mu.inputs[0]); T.links.new(bf.outputs[0],mu.inputs[1]); T.links.new(mu.outputs[0],mx.inputs[0]); T.links.new(tr.outputs[0],mx.inputs[1]); T.links.new(gl.outputs[0],mx.inputs[2]); T.links.new(mx.outputs[0],o.inputs[0])
glass('windows',(.80,.84,.84)); glass('lights',(.95,.96,.98))
def emit(name,c,s):
    m=D.materials[name]; m.use_nodes=True; T=m.node_tree; T.nodes.clear(); o=T.nodes.new('ShaderNodeOutputMaterial'); e=T.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*c,1); e.inputs[1].default_value=s; T.links.new(e.outputs[0],o.inputs[0]); return e
LED=emit('led',(.84,.92,1.),E('LED',16.)); REAR=emit('red_light_main',(1.,.010,.006),E('REAR',5.))
def scr(st=1.5):
    m=D.materials['scrC']; m.use_nodes=True; T=m.node_tree; T.nodes.clear(); o=T.nodes.new('ShaderNodeOutputMaterial'); e=T.nodes.new('ShaderNodeEmission'); t=T.nodes.new('ShaderNodeTexImage'); t.image=D.images.load(W0+'/'+os.environ.get('EKR','ekran')+'.png'); T.links.new(t.outputs[0],e.inputs[0]); e.inputs[1].default_value=st; T.links.new(e.outputs[0],o.inputs[0])
    ob=next(o for o in CAR if o.name.startswith('scrC')); me=ob.data; u=me.uv_layers.new(); ys=[v.co.y for v in me.vertices]; zs=[v.co.z for v in me.vertices]
    for l in me.loops: v=me.vertices[l.vertex_index].co; u.data[l.index].uv=(1-(v.y-min(ys))/(max(ys)-min(ys)),(v.z-min(zs))/(max(zs)-min(zs)))
scr()
W=D.worlds.new('w'); S.world=W; W.use_nodes=True; BG=W.node_tree.nodes['Background']; BG.inputs[0].default_value=(.10,.20,.42,1); BG.inputs[1].default_value=E('AMB',.012)
COL=D.collections.new('car_only'); S.collection.children.link(COL); [COL.objects.link(o) for o in CAR]
def soft(l,px=.3,py=.9):
    l.use_nodes=True; T=l.node_tree; em=next(n for n in T.nodes if n.type=='EMISSION'); g=T.nodes.new('ShaderNodeNewGeometry'); sp=T.nodes.new('ShaderNodeSeparateXYZ'); T.links.new(g.outputs['Parametric'],sp.inputs[0]); out=[]
    for ax,pw in(('X',px),('Y',py)):
        a=T.nodes.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=2; a.inputs[2].default_value=-1; T.links.new(sp.outputs[ax],a.inputs[0]); b=T.nodes.new('ShaderNodeMath'); b.operation='ABSOLUTE'; T.links.new(a.outputs[0],b.inputs[0]); c=T.nodes.new('ShaderNodeMapRange'); c.interpolation_type='SMOOTHERSTEP'; c.inputs['From Min'].default_value=1; c.inputs['From Max'].default_value=1-pw; T.links.new(b.outputs[0],c.inputs[0]); out.append(c.outputs[0])
    m=T.nodes.new('ShaderNodeMath'); m.operation='MULTIPLY'; T.links.new(out[0],m.inputs[0]); T.links.new(out[1],m.inputs[1]); T.links.new(m.outputs[0],em.inputs['Strength'])
def area(name,loc,to,sx,sy,pw,c=(1,1,1),px=.3,py=.9,only=True):
    l=D.lights.new(name,'AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.energy=pw; l.color=c; soft(l,px,py); o=D.objects.new(name,l); S.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False
    if only: o.light_linking.receiver_collection=COL
    return o
def spot(name,loc,to,pw,ang,bl,c,r=.6):
    s=D.lights.new(name,'SPOT'); s.energy=pw; s.spot_size=math.radians(ang); s.spot_blend=bl; s.shadow_soft_size=r; s.color=c; o=D.objects.new(name,s); S.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; return o
def cabin(pw=30):
    c=D.lights.new('cab','AREA'); c.size=.55; c.energy=pw; c.color=(1.,.90,.78); o=D.objects.new('cab',c); S.collection.objects.link(o); o.location=(-.15,0,1.17); o.visible_camera=False; o.visible_glossy=False; return o
def studio():
    ice=(.55,.78,1.); cool=(.80,.90,1.)
    area('key',(1.9,3.0,3.9),(.6,.2,.45),6.4,1.7,E('KEY',1900),ice,.45,.45)      # большой свет слева спереди, чёткий край
    area('roof',(-.6,.2,4.6),(-.4,0,1.),4.6,.9,E('ROOF',260),ice,.5,.5)
    area('strip',(-.3,-4.6,2.0),(-.2,0,.62),8.,.30,E('STR',170),cool,.25,.5)     # тонкая линия по тёмному борту
    area('low',(.2,5.2,.55),(0,0,.5),7.,.22,E('LOW',30),cool,.25,.5)
    area('tail',(-5.6,1.4,2.7),(-1.5,0,.7),3.2,.5,E('TAIL',150),cool,.3,.5)
    area('nose',(6.2,-1.2,1.5),(1.6,0,.5),3.6,.35,E('NOSE',90),cool,.3,.5)
    spot('pool',(1.0,1.5,8.5),(.10,.15,0),E('POOL',9500),46,.75,(.17,.46,1.),.9)
    cabin(E('CAB',15))
    bpy.ops.mesh.primitive_plane_add(size=80); f=bpy.context.object; m=D.materials.new('floor'); m.use_nodes=True; n=m.node_tree.nodes['Principled BSDF']; T=m.node_tree; n.inputs['Base Color'].default_value=(.075,.095,.125,1); n.inputs['Specular IOR Level'].default_value=.4
    z=T.nodes.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=1.6; z.inputs['Detail'].default_value=9; r=T.nodes.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value=.26; r.inputs['To Max'].default_value=.44; T.links.new(z.outputs[0],r.inputs[0]); T.links.new(r.outputs[0],n.inputs['Roughness']); f.data.materials.append(m); f.name='floor'; return f
cam=D.cameras.new('c'); co=D.objects.new('c',cam); S.collection.objects.link(co); S.camera=co; cam.sensor_width=36; cam.clip_start=.02
def look(p,to,lens,roll=0): co.location=p; q=(Vector(to)-Vector(p)).to_track_quat('-Z','Y'); co.rotation_euler=(q@Matrix.Rotation(roll,4,'Z').to_quaternion()).to_euler(); cam.lens=lens
def orbit(az,dist,h,lens,to=(0,0,.5)): a=math.radians(az); look((to[0]+dist*math.cos(a),to[1]+dist*math.sin(a),h),to,lens)
r=S.render; r.engine='CYCLES'; Y=S.cycles; Y.samples=E('SPP',24); Y.use_adaptive_sampling=True; Y.adaptive_threshold=.04; Y.use_denoising=True; Y.denoiser='OPENIMAGEDENOISE'; Y.max_bounces=8; Y.glossy_bounces=4; Y.diffuse_bounces=2; Y.transparent_max_bounces=16; Y.transmission_bounces=3; Y.caustics_reflective=Y.caustics_refractive=False; Y.sample_clamp_indirect=5; r.use_persistent_data=True
if 'THR' in os.environ: r.threads_mode='FIXED'; r.threads=E('THR',4)
r.resolution_x=E('W',1600); r.resolution_y=E('H',900); r.image_settings.file_format='PNG'; r.image_settings.compression=30; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=E('EXP',.0)
def go(p):
    t=time.time(); r.filepath=p; bpy.ops.render.render(write_still=True); print('КАДР',os.path.basename(p),round(time.time()-t,1),flush=True)
def door(k):          # k 0..1
    M=Matrix.Translation((hx,hy,0))@Matrix.Rotation(-math.radians(58)*k,4,'Z')@Matrix.Translation((-hx,-hy,0))
    for o in CAR:
        if o['door']: o.matrix_world=M
