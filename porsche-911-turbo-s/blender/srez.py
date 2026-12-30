"""Срез: плоскость уходит от левого борта к середине, край кузова светится, левые колёса отъезжают."""
exec(open('st.py').read()); studio(); exec(open('guts.py').read())
CUTV=[]; GLOW={'body_main':.0075,'windows':.004}; WH=('tires','rim_','Discs','brakes','black_metal','reisin_w')
def cutter(m,w0):
    T=m.node_tree; out=next(n for n in T.nodes if n.type=='OUTPUT_MATERIAL'); src=out.inputs[0].links[0].from_socket; N=T.nodes.new; L=T.links.new
    g=N('ShaderNodeNewGeometry'); s=N('ShaderNodeSeparateXYZ'); L(g.outputs['Position'],s.inputs[0]); v=N('ShaderNodeValue'); CUTV.append(v)
    def M(op,a,b=None):
        n=N('ShaderNodeMath'); n.operation=op
        for i,x in enumerate((a,b)):
            if x is None: continue
            if isinstance(x,(int,float)): n.inputs[i].default_value=x
            else: L(x,n.inputs[i])
        return n.outputs[0]
    gone=M('GREATER_THAN',s.outputs['Y'],v.outputs[0]); sh=src
    if w0:
        d=M('SUBTRACT',v.outputs[0],s.outputs['Y']); nz=N('ShaderNodeSeparateXYZ'); L(g.outputs['True Normal'],nz.inputs[0]); w=M('MULTIPLY',M('SQRT',M('SUBTRACT',1.02,M('MULTIPLY',nz.outputs['Y'],nz.outputs['Y']))),w0)
        em=N('ShaderNodeEmission'); em.inputs[0].default_value=(1.,.62,.05,1); em.inputs[1].default_value=9; m1=N('ShaderNodeMixShader'); L(M('LESS_THAN',d,w),m1.inputs[0]); L(src,m1.inputs[1]); L(em.outputs[0],m1.inputs[2]); sh=m1.outputs[0]
    tr=N('ShaderNodeBsdfTransparent'); m2=N('ShaderNodeMixShader'); L(gone,m2.inputs[0]); L(sh,m2.inputs[1]); L(tr.outputs[0],m2.inputs[2]); L(m2.outputs[0],out.inputs[0])
LEFT=[]; done={}
def split_wheels():         # левые колёса в отдельные предметы, чтобы отъезжали
    import bmesh
    for o in [o for o in CAR if o.name.startswith(('tires','rim_black','rim_chrome','Discs','brakes'))]:
        me=o.data; n=o.copy(); n.data=me.copy(); S.collection.objects.link(n); COL.objects.link(n); LEFT.append(n)
        for q,keep in((o,lambda c:c.y<.3),(n,lambda c:c.y>=.3)):
            bm=bmesh.new(); bm.from_mesh(q.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if not keep(f.calc_center_median())],context='FACES'); bm.to_mesh(q.data); bm.free()
split_wheels(); LEFT+=[o for s,o in KN if s>0]; BASE=None
for o in CAR:
    if o.name.startswith(('tires','rim_black','rim_chrome','Discs','brakes')): continue
    for i,m in enumerate(o.data.materials):
        if m.name not in done: c=m.copy(); done[m.name]=c; cutter(c,GLOW.get(m.name,0)); c.cycles.emission_sampling='NONE'
        o.data.materials[i]=done[m.name]
for q in GUTS:              # наружная часть механики тоже уходит за плоскость, кроме подвески
    pass
def cut(y,out=0.):
    for v in CUTV: v.outputs[0].default_value=y
    global BASE
    if BASE is None: BASE=[o.location.y for o in LEFT]
    for o,b in zip(LEFT,BASE): o.location.y=b+out
inn=area('inner',(-.2,3.4,1.9),(-.3,0,.45),4.6,.8,0,(.86,.93,1.),.3,.5); eng=area('eng',(-2.6,2.2,1.6),(-1.6,0,.4),1.4,.7,0,(.9,.95,1.),.3,.5)
SM=lambda x:(lambda t:t*t*(3-2*t))(max(0,min(1,x))); mx=lambda a,b,k:a+(b-a)*k; NF=70
def pose(i):
    a=SM(i/26); b=SM((i-30)/24); c=SM((i-56)/13); y=mx(mx(1.05,.02,a),1.05,c); az=mx(mx(38,44,a),140,b); d=mx(mx(mx(8.6,8.3,a),5.6,b),8.6,c); h=mx(mx(2.0,1.55,b),1.62,c); to=(mx(0,-1.05,b)*(1-c),mx(0,.12,a)*(1-c),mx(.42,.46,b))
    cut(y,.42*SM((i-6)/20)*(1-c)); inn.data.energy=260*a*(1-c); eng.data.energy=150*b*(1-c); BG.inputs[1].default_value=.012; orbit(az,d,h,60,to)
