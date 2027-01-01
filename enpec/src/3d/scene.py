from lib3d import *
def setup(w=1100,h=1100,spp=24,scale=3.6,lens=85,bg=.62):
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.samples=spp; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=6; c.use_adaptive_sampling=True; c.adaptive_threshold=.02
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.film_transparent=True; s.view_settings.view_transform='Khronos PBR Neutral'; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; s.render.use_persistent_data=True
    W=bpy.data.worlds.new('w'); s.world=W; W.use_nodes=True; b=W.node_tree.nodes['Background']; b.inputs[0].default_value=(.80,.86,.93,1); b.inputs[1].default_value=bg
    N=W.node_tree.nodes; L=W.node_tree.links; lp=N.new('ShaderNodeLightPath'); tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'],sp.inputs[0]); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.30; r.color_ramp.elements[0].color=(.05,.055,.065,1); r.color_ramp.elements[1].position=.95; r.color_ramp.elements[1].color=(.85,.9,1,1); m=N.new('ShaderNodeMapRange'); m.inputs[1].default_value=-1; m.inputs[2].default_value=1; L.new(sp.outputs[2],m.inputs[0]); L.new(m.outputs[0],r.inputs[0])
    b2=N.new('ShaderNodeBackground'); b2.inputs[1].default_value=.8; L.new(r.outputs[0],b2.inputs[0]); mx=N.new('ShaderNodeMixShader'); L.new(lp.outputs['Is Glossy Ray'],mx.inputs[0]); L.new(b.outputs[0],mx.inputs[1]); L.new(b2.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],N['World Output'].inputs[0]); return s
def area(p,t,sx,sy,e,c=(1,1,1),par=None):
    l=bpy.data.lights.new('l','AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.energy=e; l.color=c; q=link(bpy.data.objects.new('l',l),par); q.location=p; q.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler(); return q
def cam(loc,tgt,lens=85,ortho=None,up='Y'):
    c=bpy.data.cameras.new('c'); c.lens=lens; c.clip_end=500
    if ortho: c.type='ORTHO'; c.ortho_scale=ortho
    o=link(bpy.data.objects.new('c',c)); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z',up).to_euler(); bpy.context.scene.camera=o; return o
def studio(k=1):
    area((-6,-5,7),(0,0,0),5,4,900*k,(1,.985,.96)); area((7,2,3),(0,0,0),1.6,5,420*k,(.90,.95,1)); area((-1,7,5),(0,0,0),6,1.4,520*k,(1,1,1)); area((-6,-8,-2),(0,0,-.3),4,2.4,190*k); area((2.5,-13,4),(0,0,0),7,5,380*k)
def bounds(o):
    bpy.context.view_layer.update(); P=[c.matrix_world@Vector(v) for c in o.children_recursive if c.type in('MESH','FONT','CURVE') for v in c.bound_box]; return Vector([min(p[i] for p in P) for i in range(3)]),Vector([max(p[i] for p in P) for i in range(3)])
def shot(path): bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True)
