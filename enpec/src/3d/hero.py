import sys,random; from tools_b import *; from scene import *
W,Hh,SPP,out,mode=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5]
bpy.ops.wm.open_mainfile(filepath=f'{HERE}/drill.blend'); T=bpy.data.objects['drill']; s=setup(W,Hh,SPP,bg=.32); s.render.film_transparent=False; s.cycles.max_bounces=7
lo,hi=bounds(T); P=empty('p'); T.parent=P; T.location=(.33,0,-lo.z); P.rotation_euler=(0,0,math.radians(180+38 if mode=='w' else 180+44)); P.location=(0,0,0)
def nodes(m): return m.node_tree.nodes,m.node_tree.links
# plywood: long soft grain, knots, fine pores
m=bpy.data.materials.new('ply'); m.use_nodes=True; N,L=nodes(m); b=N['Principled BSDF']; tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.10,.62,1); L.new(tc.outputs['Object'],mp.inputs[0])
n1=N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=1.1; n1.inputs['Detail'].default_value=3; n1.inputs['Distortion'].default_value=.5; L.new(mp.outputs[0],n1.inputs['Vector'])
mt=N.new('ShaderNodeMath'); mt.operation='MULTIPLY'; mt.inputs[1].default_value=26; L.new(n1.outputs[0],mt.inputs[0]); sn=N.new('ShaderNodeMath'); sn.operation='FRACT'; L.new(mt.outputs[0],sn.inputs[0])
rp=N.new('ShaderNodeValToRGB'); e=rp.color_ramp.elements; e[0].position=0; e[0].color=(*srgb('#d9b98c'),1); e[1].position=1; e[1].color=(*srgb('#dcbf95'),1); q=e.new(.72); q.color=(*srgb('#d2ae7e'),1); q=e.new(.93); q.color=(*srgb('#bd9360'),1); L.new(sn.outputs[0],rp.inputs[0])
mp2=N.new('ShaderNodeMapping'); mp2.inputs['Scale'].default_value=(1.2,34,1); L.new(tc.outputs['Object'],mp2.inputs[0]); n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=2; n2.inputs['Detail'].default_value=8; L.new(mp2.outputs[0],n2.inputs['Vector']); r2=N.new('ShaderNodeValToRGB'); r2.color_ramp.elements[0].position=.36; r2.color_ramp.elements[0].color=(.70,.66,.62,1); r2.color_ramp.elements[1].position=.52; r2.color_ramp.elements[1].color=(1,1,1,1); L.new(n2.outputs[0],r2.inputs[0])
mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.55; L.new(rp.outputs[0],mx.inputs[6]); L.new(r2.outputs[0],mx.inputs[7])
# chalk line: dusty blue band along X at y=YL
YL=-.95 if mode=='w' else -1.0; sp=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'],sp.inputs[0]); wn=N.new('ShaderNodeTexNoise'); wn.inputs['Scale'].default_value=16; wn.inputs['Detail'].default_value=10; wn.inputs['Roughness'].default_value=.8; L.new(tc.outputs['Object'],wn.inputs['Vector'])
def ma(op,a,c): z=N.new('ShaderNodeMath'); z.operation=op; [L.new(v,z.inputs[i]) if not isinstance(v,(int,float)) else setattr(z.inputs[i],'default_value',v) for i,v in enumerate((a,c))]; return z.outputs[0]
dst=ma('ABSOLUTE',ma('SUBTRACT',sp.outputs[1],YL),0); core=ma('SUBTRACT',1,ma('DIVIDE',dst,.075)); halo=ma('MULTIPLY',ma('SUBTRACT',1,ma('DIVIDE',dst,.34)),.5); a1=ma('MAXIMUM',core,halo); a2=ma('SUBTRACT',ma('MULTIPLY',a1,1.9),ma('MULTIPLY',wn.outputs[0],1.15)); cl=N.new('ShaderNodeClamp'); L.new(a2,cl.inputs[0])
m3=N.new('ShaderNodeMix'); m3.data_type='RGBA'; L.new(cl.outputs[0],m3.inputs[0]); L.new(mx.outputs[2],m3.inputs[6]); m3.inputs[7].default_value=(*srgb('#1c49c0'),1); L.new(m3.outputs[2],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.55
bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.12; bp.inputs['Distance'].default_value=.02; L.new(n2.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
# bench with drilled holes on the line
hx=[-6.2,-4.8,-3.4,-2.0] if mode=='w' else [-3.0,-2.05,-1.1]
o=plate([(-4000,-700),(4000,-700),(4000,520),(-4000,520)],-18,0,'bench',m,None,'xy',.8,[circ(4.6,32,(x*100,YL*100))[::-1] for x in hx]); under=pmesh([(-4000,-700,-17),(4000,-700,-17),(4000,520,-17),(-4000,520,-17)],[(0,1,2,3)],'un',mat('un','#3a2a1a',.9))
random.seed(4); dm=mat('dust','#e3c79c',.9); V=[];F=[]
for x in hx:
    for i in range(420):
        r=abs(random.gauss(0,1))*(.20 if i<300 else .5)+.05; a=random.uniform(0,6.28); c=(x*100+r*100*math.cos(a),YL*100+r*100*math.sin(a)*.8,.4); q=random.uniform(.5,1.7); t=random.uniform(0,6.28); k=len(V)
        h=max(0,1-r/.28)*4*random.random(); V+=[(c[0]+q*math.cos(t+j*2.1)*(1+.6*(j==0)),c[1]+q*math.sin(t+j*2.1),h+random.uniform(.1,1.0)) for j in range(3)]; F.append((k,k+1,k+2))
pmesh(V,F,'dust',dm,None,smooth=False)
# plaster wall
w=bpy.data.materials.new('wall'); w.use_nodes=True; N,L=nodes(w); b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(*srgb('#dfe2e1'),1); b.inputs['Roughness'].default_value=.9; tc=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.7; n.inputs['Detail'].default_value=9; n.inputs['Distortion'].default_value=1.2; L.new(tc.outputs['Object'],n.inputs['Vector']); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.55; bp.inputs['Distance'].default_value=.12; L.new(n.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
pmesh([(-4000,520,-400),(4000,520,-400),(4000,520,3000),(-4000,520,3000)],[(0,1,2,3)],'wall',w)
# low sun through a window on the left, sky fill
su=bpy.data.lights.new('sun','SUN'); su.energy=5.2; su.angle=math.radians(.9); su.color=(1,.90,.76); so=link(bpy.data.objects.new('sun',su)); d=Vector((1.0,.62,-.62)); so.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
g=mat('gobo','#222222',.9); dn=d.normalized(); C=Vector((-.75,-.3,1.35) if mode=='w' else (-.5,-.3,1.5))-dn*16; rt=dn.cross(Vector((0,0,1))).normalized(); up=rt.cross(dn)
def pan(x0,x1,y0,y1): pm=pmesh([tuple((C+rt*x+up*y)*100) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))],[(0,1,2,3)],'g',g); pm.visible_camera=False; pm.visible_glossy=False; pm.visible_diffuse=False
hw,hh_=(2.9,2.0) if mode=='w' else (2.2,2.1); pan(-40,-hw,-40,40); pan(hw,40,-40,40); pan(-hw,hw,hh_,40); pan(-hw,hw,-40,-hh_); pan(-.12,.12,-hh_,hh_); pan(-hw,hw,.75,.95)
area((-7,-7,7),(0,0,1),6,5,430,(.86,.93,1)); area((7,1,5),(0,0,1.2),2,5,420,(.9,.95,1)); area((1,-9,3),(0,0,1.2),4,3,120)
if mode=='w': c=cam((-1.75,-15.5,3.6),(-1.75,0,1.22),72); 
else: c=cam((-.42,-15.5,4.2),(-.42,0,2.22),83)
c.data.dof.use_dof=True; c.data.dof.focus_distance=15.0; c.data.dof.aperture_fstop=1.1
if mode=='w': c.data.shift_x=0
s.render.image_settings.color_mode='RGB'; shot(out)
