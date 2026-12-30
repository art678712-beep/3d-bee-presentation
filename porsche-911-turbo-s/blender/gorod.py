"""Сцены мечты: SC=city|garage. Отдельно от гор."""
import random; random.seed(11); import numpy as np
SC=E('SC','city')
def nodes(m): m.use_nodes=True; return m.node_tree
def box(x,y,z,a,b,c,m):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z)); o=bpy.context.object; o.scale=(a,b,c); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(m); return o
def pm(n,c,ro=.7,me=0,bump=0,sc=6):
    m=D.materials.new(n); T=nodes(m); b=T.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=ro; b.inputs['Metallic'].default_value=me
    if bump:
        N=T.nodes.new; tc=N('ShaderNodeTexCoord'); z=N('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=sc; z.inputs['Detail'].default_value=10; T.links.new(tc.outputs['Object'],z.inputs['Vector']); r_=N('ShaderNodeValToRGB'); r_.color_ramp.elements[0].position=.3; r_.color_ramp.elements[0].color=(*[v*.62 for v in c],1); r_.color_ramp.elements[1].position=.72; r_.color_ramp.elements[1].color=(*[v*1.25 for v in c],1); T.links.new(z.outputs[0],r_.inputs[0]); T.links.new(r_.outputs[0],b.inputs['Base Color']); bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.01; T.links.new(z.outputs[0],bp.inputs['Height']); T.links.new(bp.outputs[0],b.inputs['Normal'])
        mr=N('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.35; mr.inputs['From Max'].default_value=.65; mr.inputs['To Min'].default_value=ro*.6; mr.inputs['To Max'].default_value=ro*1.25; T.links.new(z.outputs[0],mr.inputs[0]); T.links.new(mr.outputs[0],b.inputs['Roughness'])
    return m
def em(n,c,s): m=D.materials.new(n); T=nodes(m); T.nodes.clear(); o=T.nodes.new('ShaderNodeOutputMaterial'); e=T.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*c,1); e.inputs[1].default_value=s; T.links.new(e.outputs[0],o.inputs[0]); return m
def shopm(n,c,s):      # витрина: тёплый свет сверху, внутри угадываются полки
    m=em(n,c,s); T=m.node_tree; N=T.nodes.new; L=T.links.new; e=next(x for x in T.nodes if x.type=='EMISSION'); g=N('ShaderNodeNewGeometry'); sp=N('ShaderNodeSeparateXYZ'); L(g.outputs['Position'],sp.inputs[0])
    mr=N('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.5; mr.inputs['From Max'].default_value=3.; mr.inputs['To Min'].default_value=.10; mr.inputs['To Max'].default_value=1.; L(sp.outputs['Z'],mr.inputs[0])
    v=N('ShaderNodeTexNoise'); v.inputs['Scale'].default_value=1.25; v.inputs['Detail'].default_value=1.; L(g.outputs['Position'],v.inputs['Vector']); a=N('ShaderNodeMapRange'); a.inputs['From Min'].default_value=.42; a.inputs['From Max'].default_value=.62; a.inputs['To Min'].default_value=.55; a.inputs['To Max'].default_value=1.; L(v.outputs[0],a.inputs[0]); q=N('ShaderNodeMath'); q.operation='MULTIPLY'; L(a.outputs[0],q.inputs[0]); L(mr.outputs[0],q.inputs[1]); w=N('ShaderNodeMath'); w.operation='MULTIPLY'; w.inputs[1].default_value=s*1.9; L(q.outputs[0],w.inputs[0]); L(w.outputs[0],e.inputs[1]); return m
def city():
    BG.inputs[0].default_value=(.020,.045,.12,1); BG.inputs[1].default_value=1.3
    fl=pm('wet',(.018,.019,.022),.20,0,.25,1.3); bpy.ops.mesh.primitive_plane_add(size=240); bpy.context.object.data.materials.append(fl)
    ln=pm('ln',(.5,.5,.47),.5); [box(k*6.,3.2,.003,2.4,.12,.004,ln) for k in range(-12,8)]
    curb=pm('curb',(.10,.10,.105),.7,0,.2); box(-20,-4.6,.07,160,2.6,.15,curb); box(-20,9.6,.07,160,2.6,.15,curb)
    walls=[pm(f'w{k}',c,.8,0,.2,2) for k,c in enumerate(((.045,.042,.042),(.035,.038,.046),(.06,.05,.042)))]; warm=[em('win1',(1.,.50,.18),.8),em('win2',(1.,.64,.34),.6),em('win3',(.50,.70,1.),.4),em('win4',(1.,.40,.12),1.1)]
    shop=[shopm('shop1',(1.,.50,.17),.62),shopm('shop2',(1.,.62,.32),.55),shopm('shop3',(1.,.38,.10),.75)]; dk=pm('fr',(.01,.01,.011),.4)
    V=[];
    for s,y0 in((-1,-6.),(1,11.)):
        x=-95
        while x<26:
            w=random.uniform(9,16); h=random.uniform(13,26); d=10; box(x+w/2,y0+s*d/2,h/2,w-.15,d,h,random.choice(walls)); n=int(w/1.9)
            for i in range(n):
                xx=x+1.1+i*(w-1.6)/max(1,n-1)*.94
                for f in range(int((h-4.6)/3.1)):
                    if random.random()<.34: box(xx,y0-s*.03,5.6+f*3.1,.95,.06,1.7,random.choice(warm))
            sm=random.choice(shop); k=max(1,int(w/3.4))
            for i in range(k):
                if random.random()<.82: box(x+w*(i+.5)/k,y0-s*.04,1.75,w/k-.7,.06,2.5,sm)
            box(x+w/2,y0-s*.35,3.35,w-.6,.8,.12,dk); x+=w
    lamp=em('lamp',(1.,.70,.40),60.); pole=pm('pole',(.02,.02,.022),.5)
    for k in range(-8,3): 
        for y,s in((-3.9,1),(8.9,-1)): box(k*11.+4,y,2.9,.09,.09,5.8,pole); box(k*11.+4,y+s*.5,5.8,.16,1.0,.07,pole); box(k*11.+4,y+s*.8,5.74,.14,.42,.03,lamp)
    red=em('tail',(1.,.02,.01),30.); wht=em('hd',(1.,.93,.82),50.)
    for x,y,m in((-34,0,red),(-52,.2,red),(-46,6.3,wht),(-70,6.4,wht),(-27,6.4,wht)):
        for q in(-.62,.62): box(x,y+q,.72,.05,.30 if m is red else .16,.10,m)
    area('c1',(1.5,-5.6,2.2),(.3,0,.6),7,1.6,430,(1.,.68,.40),.3,.6); area('c2',(2.4,7.5,3.2),(.2,0,.6),8,1.0,760,(.52,.72,1.),.3,.6); area('c3',(5.6,1.,3.6),(1,0,.6),4,.6,200,(1.,.80,.58),.3,.5); area('c4',(-6,0,3),(-1,0,.8),4,1,160,(1.,.55,.28)); heads_c(90); cabin(3); LED.inputs[1].default_value=26
    look((6.4,3.7,.72),(-.25,-.25,.70),50); cam.dof.use_dof=True; cam.dof.focus_distance=5.9; cam.dof.aperture_fstop=.55
def heads_c(p):
    for s in(-1,1): spot('fr',(2.16,s*.68,.62),(12,s*1.0,-.4),p,60,.9,(.84,.92,1.),.05)
def garage():
    BG.inputs[1].default_value=.0; con=pm('con',(.17,.168,.165),.78,0,.35,1.6); flo=pm('flo',(.105,.106,.110),.17,0,.05,.8); wd=pm('wd',(.115,.060,.030),.5,0,.3,3)
    bpy.ops.mesh.primitive_plane_add(size=1); f=bpy.context.object; f.scale=(15,13,1); f.data.materials.append(flo)
    box(-6.3,0,1.6,.2,13,3.2,con); box(0,-5.3,1.6,15,.2,3.2,con); box(0,0,3.25,15,13,.1,con)
    for k in range(3): box(-6.19,-3.6+k*3.6,1.6,.012,.02,3.2,pm(f'jn{k}',(.03,.03,.03)))
    for k in range(58): box(-5.6+k*.135,-5.12,1.6,.065,.10,3.1,wd)
    L=em('pan',(1.,.95,.88),11.); a,b=5.2,2.7
    for x,y,w,h in((0,b/2,a,.09),(0,-b/2,a,.09),(a/2,0,.09,b),(-a/2,0,.09,b)): box(x,y,2.92,w,h,.05,L)
    WM=em('cove',(1.,.62,.32),9.); box(-1.8,-5.02,.06,7.6,.03,.03,WM); box(-1.8,-5.02,3.12,7.6,.03,.03,WM); box(-6.16,0,3.12,.03,9,.03,WM)
    sh=pm('sh',(.02,.02,.021),.4); [box(3.4,-5.05,.9+k*.55,2.2,.36,.035,sh) for k in range(3)]; tl=pm('tl',(.20,.20,.21),.3,.8); [box(2.7+random.random()*1.4,-5.02,1.0+k*.55,random.uniform(.12,.3),.2,.16,tl) for k in(0,0,1,1,2)]
    area('g0',(0,0,2.85),(0,0,0),4.8,2.4,E('G0',330),(1.,.95,.88),.6,.6); area('g1',(4.6,4.6,2.2),(.5,0,.6),4,1.4,300,(.74,.85,1.),.4,.7); area('g2',(-1.5,-4.7,.4),(0,0,.6),6,.3,45,(1.,.66,.38)); cabin(5); LED.inputs[1].default_value=6
    look((6.6,4.4,1.28),(-.45,-.35,.80),40)
(city if SC=='city' else garage)()
if POR:=(E('H',9)>E('W',16)):
    cam.sensor_fit='HORIZONTAL'
if 'TEST' in os.environ: go(f'../r/{SC}.png')
