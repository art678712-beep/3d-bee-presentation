"""Горная дорога. MOOD=night|dusk|morning. Дорога вдоль x, машина стоит, едет мир."""
import numpy as np, random, bmesh
MOOD=E('MOOD','night'); rng=np.random.default_rng(7); random.seed(7)
FOG=dict(night=((.014,.040,.098),190.,.95),dusk=((.125,.130,.225),340.,.9),morning=((.66,.66,.72),1500.,.85))[MOOD]
def nodes(m): m.use_nodes=True; return m.node_tree
def fog(m):         # дымка по расстоянию: дальнее тонет в воздухе
    T=nodes(m); o=next(n for n in T.nodes if n.type=='OUTPUT_MATERIAL'); src=o.inputs[0].links[0].from_socket; N=T.nodes.new
    c=N('ShaderNodeCameraData'); a=N('ShaderNodeMath'); a.operation='DIVIDE'; a.inputs[1].default_value=-FOG[1]; T.links.new(c.outputs['View Distance'],a.inputs[0]); e=N('ShaderNodeMath'); e.operation='EXPONENT'; T.links.new(a.outputs[0],e.inputs[0]); f=N('ShaderNodeMath'); f.operation='MULTIPLY_ADD'; f.inputs[1].default_value=-FOG[2]; f.inputs[2].default_value=FOG[2]; T.links.new(e.outputs[0],f.inputs[0])
    em=N('ShaderNodeEmission'); em.inputs[0].default_value=(*FOG[0],1); mx=N('ShaderNodeMixShader'); T.links.new(f.outputs[0],mx.inputs[0]); T.links.new(src,mx.inputs[1]); T.links.new(em.outputs[0],mx.inputs[2]); T.links.new(mx.outputs[0],o.inputs[0]); m.cycles.emission_sampling='NONE'
def pm(n,c,ro=.8,me=0,em=0,fg=True):
    m=D.materials.new(n); b=nodes(m).nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=ro; b.inputs['Metallic'].default_value=me
    if em: b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=em
    if fg: fog(m)
    return m
def vnoise(x,y,seed):
    r=np.random.default_rng(seed).random((256,256)); xi=np.floor(x).astype(int); yi=np.floor(y).astype(int); u=x-xi; v=y-yi; u=u*u*(3-2*u); v=v*v*(3-2*v); g=lambda a,b:r[a%256,b%256]
    return (g(xi,yi)*(1-u)+g(xi+1,yi)*u)*(1-v)+(g(xi,yi+1)*(1-u)+g(xi+1,yi+1)*u)*v
def ridged(x,y,s,o=7):
    h=0; a=1; f=1; w=1
    for k in range(o): n=1-np.abs(2*vnoise(x*f+17*k,y*f+5*k,s+k)-1); n=n*n*w; h=h+a*n; w=np.clip(n*1.8,0,1); a*=.5; f*=2.03
    return h
def terrain():
    n=420; u=np.linspace(-1,1,n); X,Y=np.meshgrid(np.sign(u)*np.abs(u)**1.5*1100,np.sign(u)*np.abs(u)**1.7*900,indexing='ij'); d=np.abs(Y)
    side=np.where(Y>0,.16 if MOOD=='morning' else 1.,.9 if MOOD=='morning' else .72); foot=np.clip((d-16)/190,0,1); far=np.clip((d-60)/420,0,1); valley=np.clip(np.abs(X)/1000,0,1)
    H=foot**1.5*26*side*(.5+vnoise(X/60,Y/60,3))+far**1.2*330*side*(.12+.62*ridged(X/520+3.1,Y/520+1.7,11))+np.clip((np.abs(X)-520)/420,0,1)**1.3*250*ridged(X/480+9.3,Y/480+4.2,31); H=H-.06-np.clip((d-6.4)/3,0,1)*.35+np.clip((d-10)/30,0,1)*1.1*vnoise(X/5,Y/5,9)
    me=D.meshes.new('ter'); vs=np.stack([X,Y,H],-1).reshape(-1,3); i=np.arange(n*n).reshape(n,n); q=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4); me.from_pydata(vs.tolist(),[],q.tolist()); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=D.objects.new('ter',me); S.collection.objects.link(o)
    m=D.materials.new('ter'); T=nodes(m); b=T.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.95; N=T.nodes.new; g=N('ShaderNodeNewGeometry'); s=N('ShaderNodeSeparateXYZ'); T.links.new(g.outputs['Normal'],s.inputs[0]); z=N('ShaderNodeSeparateXYZ'); T.links.new(g.outputs['Position'],z.inputs[0])
    ns=N('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=.05; ns.inputs['Detail'].default_value=10; T.links.new(g.outputs['Position'],ns.inputs['Vector'])
    r=N('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[0].color=(.030,.045,.018,1); r.color_ramp.elements[1].position=.66; r.color_ramp.elements[1].color=(.085,.088,.045,1); T.links.new(ns.outputs[0],r.inputs[0])
    rk=N('ShaderNodeMixRGB'); rk.inputs[2].default_value=(.085,.080,.078,1); st=N('ShaderNodeMapRange'); st.inputs['From Min'].default_value=.86; st.inputs['From Max'].default_value=.68; T.links.new(s.outputs['Z'],st.inputs[0]); T.links.new(st.outputs[0],rk.inputs[0]); T.links.new(r.outputs[0],rk.inputs[1])
    sn=N('ShaderNodeMixRGB'); sn.inputs[2].default_value=(.72,.76,.82,1); hh=N('ShaderNodeMath'); hh.operation='MULTIPLY_ADD'; T.links.new(ns.outputs[0],hh.inputs[0]); hh.inputs[1].default_value=120; T.links.new(z.outputs['Z'],hh.inputs[2]); mr=N('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=235; mr.inputs['From Max'].default_value=275; T.links.new(hh.outputs[0],mr.inputs[0]); fl=N('ShaderNodeMapRange'); fl.inputs['From Min'].default_value=.55; fl.inputs['From Max'].default_value=.78; T.links.new(s.outputs['Z'],fl.inputs[0]); mm=N('ShaderNodeMath'); mm.operation='MULTIPLY'; T.links.new(mr.outputs[0],mm.inputs[0]); T.links.new(fl.outputs[0],mm.inputs[1]); T.links.new(mm.outputs[0],sn.inputs[0]); T.links.new(rk.outputs[0],sn.inputs[1]); T.links.new(sn.outputs[0],b.inputs['Base Color'])
    bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.6; bp.inputs['Distance'].default_value=2; T.links.new(ns.outputs[0],bp.inputs['Height']); T.links.new(bp.outputs[0],b.inputs['Normal']); fog(m); me.materials.append(m); return X[:,0],Y[0],H
def tree(seed):          # ель: ветки по спирали без этажей, каждая из трёх лап
    r=random.Random(seed); bm=bmesh.new(); H=r.uniform(8.5,12); lean=r.uniform(-.025,.025); fat=r.uniform(.8,1.25)
    q=[bm.verts.new((.12*math.cos(6.283*i/5),.12*math.sin(6.283*i/5),0)) for i in range(5)]; t=bm.verts.new((lean*H,0,H)); [bm.faces.new((q[i],q[(i+1)%5],t)) for i in range(5)]
    n=520; side=[r.uniform(.72,1.15) for _ in range(9)]
    for i in range(n):
        u=(i/n)**.86; z=.6+(H-.75)*u+r.uniform(-.12,.12); a=i*2.39996+r.uniform(-.35,.35); R=fat*(1.55*(1-u)**.82+.07)*side[int(u*8)]*(1.12 if math.sin(a*2+seed)>0 else .9); l=R*r.uniform(.45,1.18); dr=.18+.34*(1-u)+r.uniform(-.1,.16); x0=lean*z
        for da,k in((0,1.),(.38,.68),(-.38,.68)):
            aa=a+da; ca,sa=math.cos(aa),math.sin(aa); L=l*k; w=.045+.11*L; bx=x0+math.cos(a)*l*.25*(da!=0); by=math.sin(a)*l*.25*(da!=0); lift=.10*L
            v=[bm.verts.new(p) for p in((bx,by,z+lift-(da!=0)*dr*l*.25),(bx+ca*L*.5-sa*w,by+sa*L*.5+ca*w,z-dr*L*.5-.07),(bx+ca*L,by+sa*L,z-dr*L+.04),(bx+ca*L*.5+sa*w,by+sa*L*.5-ca*w,z-dr*L*.5-.07))]; bm.faces.new(v)
    me=D.meshes.new('tree'); bm.to_mesh(me); bm.free(); me.materials.append(TREE); return me
MOVE=D.objects.new('move',None); S.collection.objects.link(MOVE)
def put(o,mv=True):
    S.collection.objects.link(o)
    if mv: o.parent=MOVE
    return o
def slab(x,y,z,a,b,c,m,mv=True):
    me=D.meshes.get('cube1')
    if not me: bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); me=D.meshes.new('cube1'); bm.to_mesh(me); bm.free()
    k='c'+m.name; q=D.meshes.get(k)
    if not q: q=me.copy(); q.name=k; q.materials.append(m)
    o=D.objects.new('s',q); o.location=(x,y,z); o.scale=(a,b,c); return put(o,mv)
def world(trees=2600):
    global TREE
    dark=MOOD=='night'; as_=D.materials.new('asph'); T=nodes(as_); b=T.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.026,.027,.030,1); N=T.nodes.new
    tc=N('ShaderNodeTexCoord'); z=N('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=60; z.inputs['Detail'].default_value=8; T.links.new(tc.outputs['Object'],z.inputs['Vector']); z2=N('ShaderNodeTexNoise'); z2.inputs['Scale'].default_value=.9; z2.inputs['Detail'].default_value=5; T.links.new(tc.outputs['Object'],z2.inputs['Vector']); mr=N('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=.22 if dark else .5; mr.inputs['To Max'].default_value=.55 if dark else .85; mr.inputs['From Min'].default_value=.35; mr.inputs['From Max'].default_value=.65; T.links.new(z2.outputs[0],mr.inputs[0]); T.links.new(mr.outputs[0],b.inputs['Roughness']); bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.004; T.links.new(z.outputs[0],bp.inputs['Height']); T.links.new(bp.outputs[0],b.inputs['Normal']); fog(as_)
    me=D.meshes.new('road'); me.from_pydata([(-240,-3.1,0),(480,-3.1,0),(480,6.3,0),(-240,6.3,0)],[],[(0,1,2,3)]); me.materials.append(as_); put(D.objects.new('road',me))
    wh=pm('mark',(.62,.62,.58),.6); st=pm('post',(.33,.34,.35),.5,.6); rf=pm('refl',(1.,.30,.04),.4,0,.9); TREE=pm('tree',(.030,.046,.022) if MOOD=='morning' else (.012,.020,.012),.95)
    for k in range(-24,48): slab(k*8.,1.62,.004,3.2,.12,.004,wh)
    slab(120,-1.75,.004,720,.13,.004,wh); slab(120,5.0,.004,720,.13,.004,wh)
    for k in range(-40,90): slab(k*4.,-2.75,.36,.08,.12,.78,st); slab(k*4.+.05,-2.66,.60,.012,.05,.10,rf)
    slab(120,-2.68,.62,720,.035,.13,st); slab(120,-2.66,.62,720,.05,.02,st)
    xs,ys,H=terrain(); T_=[tree(k) for k in range(6)]
    def hz(x,y): i=np.clip(np.searchsorted(xs,x),1,len(xs)-1); j=np.clip(np.searchsorted(ys,y),1,len(ys)-1); return min(H[i,j],H[i-1,j-1])
    near=[(random.uniform(0,24),s*(9.+random.random()**1.5*13),random.uniform(.55,1.25)) for s in((-1,) if MOOD=='morning' else (1,-1)) for _ in range(8)]       # ближний лес повторяется каждые 24 м: петля без стыка
    for x,y,k in near:
        for p in range(-6,14):
            o=D.objects.new('t',T_[int(abs(y)*7)%6]); o.location=(x+24*p,y,-.45); o.scale=(k,k,k*1.15); o.rotation_euler.z=x*3; put(o)
    for _ in range(trees):
        s=1 if random.random()<.55 else -1; x=random.uniform(-260,620); y=s*(24+random.random()**1.4*170); k=random.uniform(.7,1.5)
        if MOOD=='morning' and s>0 and x>-60 and x<200 and y<90: continue
        if vnoise(np.array(x/40.),np.array(y/40.),5)<.42: continue
        o=D.objects.new('t',T_[random.randrange(6)]); o.location=(x,y,hz(x,y)-.5); o.scale=(k,k,k*1.2); o.rotation_euler.z=x; put(o,False)
def sky(stops,st,sunaz=None):
    T=W.node_tree; tc=T.nodes.new('ShaderNodeTexCoord'); sp=T.nodes.new('ShaderNodeSeparateXYZ'); T.links.new(tc.outputs['Generated'],sp.inputs[0]); rp=T.nodes.new('ShaderNodeValToRGB'); el=rp.color_ramp.elements
    el[0].position,el[0].color=stops[0][0],(*stops[0][1],1); el[1].position,el[1].color=stops[-1][0],(*stops[-1][1],1)
    for p,c in stops[1:-1]: q=el.new(p); q.color=(*c,1)
    T.links.new(sp.outputs['Z'],rp.inputs[0]); src=rp.outputs[0]
    # лёгкие облака
    mp=T.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.3,1.3,7); T.links.new(tc.outputs['Generated'],mp.inputs[0]); ns=T.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=2.2; ns.inputs['Detail'].default_value=9; T.links.new(mp.outputs[0],ns.inputs['Vector']); mr=T.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.50; mr.inputs['From Max'].default_value=.78; mr.inputs['To Max'].default_value=.55; T.links.new(ns.outputs[0],mr.inputs[0]); mx=T.nodes.new('ShaderNodeMixRGB'); mx.inputs[2].default_value=(*CLD,1); T.links.new(mr.outputs[0],mx.inputs[0]); T.links.new(src,mx.inputs[1]); T.links.new(mx.outputs[0],BG.inputs[0]); BG.inputs[1].default_value=st
WH=[]
def wheels():
    for o in [o for o in CAR if o.name.startswith(('tires','rim_black','rim_chrome','Discs'))]:
        for sx in(1,-1):
            for sy in(1,-1):
                c=o.copy(); c.data=o.data.copy(); S.collection.objects.link(c); COL.objects.link(c); bm=bmesh.new(); bm.from_mesh(c.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if (lambda q:q.x*sx<0 or q.y*sy<0)(f.calc_center_median())],context='FACES'); bm.to_mesh(c.data); bm.free()
                P=[c.data.vertices[i].co for p in c.data.polygons for i in p.vertices]; cx,cz=1.215*sx,.355
                if o.name.startswith('tires'): cx=(min(v.x for v in P)+max(v.x for v in P))/2; cz=(min(v.z for v in P)+max(v.z for v in P))/2; WC[(sx,sy)]=(cx,cz)
                cx,cz=WC.get((sx,sy),(cx,cz)); piv=D.objects.new('piv',None); S.collection.objects.link(piv); piv.location=(cx,0,cz); c.parent=piv; c.matrix_parent_inverse=Matrix.Translation((-cx,0,-cz)); WH.append(piv)
        o.hide_render=True
WC={}
def drive(ms,n,start=0.,loop=None):      # ключи: дорога едет назад, колёса крутятся
    for o,path,v0,v1 in [(MOVE,('location',0),-start,-start-ms*n/24)]+[(p,('rotation_euler',1),0,(2*math.pi*loop*n/36 if loop else ms*n/24/.355)) for p in WH]:
        for f,v in((0,v0),(n,v1)):
            getattr(o,path[0])[path[1]]=v; o.keyframe_insert(path[0],index=path[1],frame=f)
        ac=o.animation_data.action
        for fc in (ac.fcurves if hasattr(ac,'fcurves') else ac.layers[0].strips[0].channelbag(o.animation_data.action_slot).fcurves):
            for k in fc.keyframe_points: k.interpolation='LINEAR'
    r.use_motion_blur=True; r.motion_blur_shutter=.5; r.motion_blur_position='CENTER'
def heads(pw=900,ang=64):
    for s in(-1,1):
        o=spot('fr',(2.16,s*.68,.62),(12,s*1.0,-.3),pw,ang,.85,(.84,.92,1.),.05)
CLD=dict(night=(.03,.07,.16),dusk=(.40,.30,.36),morning=(1.,.80,.66))[MOOD]
