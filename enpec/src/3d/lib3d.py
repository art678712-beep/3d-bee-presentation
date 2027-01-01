"""ENPEC tools: housings are signed-distance shapes (mm) turned into meshes, metal parts are lathed."""
import bpy, math, os, numpy as np
from mathutils import Vector, Matrix
from skimage.measure import marching_cubes
from PIL import Image, ImageDraw, ImageFont
HERE=os.path.dirname(os.path.abspath(__file__)); S=.01
FONT=os.path.join(HERE,'../fonts/semi.ttf')
H=float(os.environ.get('VOX','.6'))
# ---------- fields
def smin(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*k*.25
def smax(a,b,k): return -smin(-a,-b,k)
class Grid:
    def __init__(s,x,y,z,h=None):
        h=h or H; s.h=h; s.o=(x[0],y[0],z[0])
        a=[np.arange(r[0],r[1]+h,h,dtype=np.float32) for r in(x,y,z)]
        s.X=a[0][:,None,None]; s.Y=a[1][None,:,None]; s.Z=a[2][None,None,:]; s.shape=tuple(len(i) for i in a)
    def poly(s,pts,plane='xz'):
        A,B={'xz':(s.X,s.Z),'xy':(s.X,s.Y),'yz':(s.Y,s.Z)}[plane]; P=np.array(pts,np.float32); d=None; sg=1.
        n=len(P); j=n-1
        for i in range(n):
            ex,ey=P[j]-P[i]; wx=A-P[i,0]; wy=B-P[i,1]; t=np.clip((wx*ex+wy*ey)/(ex*ex+ey*ey+1e-9),0,1)
            q=(wx-ex*t)**2+(wy-ey*t)**2; d=q if d is None else np.minimum(d,q)
            c1=B>=P[i,1]; c2=B<P[j,1]; c3=ex*wy>ey*wx; f=(c1&c2&c3)|(~c1&~c2&~c3); sg=np.where(f,-sg,sg); j=i
        return sg*np.sqrt(d)
    def cyl(s,axis,c,r,a,b,k=2):
        X,Y,Z=s.X-c[0],s.Y-c[1],s.Z-c[2]; q={'x':(Y,Z,s.X),'y':(X,Z,s.Y),'z':(X,Y,s.Z)}[axis]
        return smax(np.sqrt(q[0]**2+q[1]**2)-r,np.maximum(a-q[2],q[2]-b),k)
    def box(s,c,e,r=2):
        q=[np.abs(v-ci)-ei+r for v,ci,ei in zip((s.X,s.Y,s.Z),c,e)]
        return np.sqrt(sum(np.maximum(i,0)**2 for i in q))+np.minimum(np.maximum(np.maximum(q[0],q[1]),q[2]),0)-r
    def cap(s,a,b,r1,r2):
        a=np.array(a,float); d=np.array(b,float)-a; X,Y,Z=s.X-a[0],s.Y-a[1],s.Z-a[2]
        t=np.clip((X*d[0]+Y*d[1]+Z*d[2])/(d@d),0,1); return np.sqrt((X-t*d[0])**2+(Y-t*d[1])**2+(Z-t*d[2])**2)-(r1+(r2-r1)*t)
    def wide(s,w): return np.abs(s.Y)-w
def ch(pts,n=3,closed=True,mx=13):
    P=[tuple(map(float,p)) for p in pts]
    for _ in range(n):
        Q=[]
        for i in range(len(P)):
            a,b=P[i],P[(i+1)%len(P)]; k=min(.25,mx/(math.hypot(a[0]-b[0],a[1]-b[1])+1e-6)); Q+=[(a[0]*(1-k)+b[0]*k,a[1]*(1-k)+b[1]*k),(a[0]*k+b[0]*(1-k),a[1]*k+b[1]*(1-k))]
        P=Q
    return P
def link(o,par=None):
    bpy.context.scene.collection.objects.link(o)
    if par: o.parent=par
    return o
def smesh(g,f,name,mat,par=None,sharp=None):
    f=np.broadcast_to(f,g.shape).astype(np.float32); f=np.pad(f,1,constant_values=9)
    V,F,_,_=marching_cubes(f,0,spacing=(g.h,)*3); V=(V-g.h+np.array(g.o))*S; F=F[:,::-1]
    me=bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(np.float32).ravel())
    me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,3,dtype=np.int32))
    me.update(calc_edges=True); me.validate(); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.materials.append(mat)
    o=link(bpy.data.objects.new(name,me),par); return o
def lathe(prof,name,mat,par=None,axis='x',c=(0,0,0),seg=96,fn=None,ang=32,sub=1):
    """prof: [(along,r)...]; fn(along,theta,r)->r"""
    P=[]
    for (a,r),(b,q) in zip(prof,prof[1:]): P+=[(a+(b-a)*i/sub,r+(q-r)*i/sub) for i in range(sub)]
    P.append(prof[-1]); V=[];F=[]
    for a,r in P:
        for k in range(seg):
            t=2*math.pi*k/seg; R=fn(a,t,r) if fn else r; u,v=R*math.cos(t),R*math.sin(t)
            V.append({'x':(a,u,v),'y':(v,a,u),'z':(u,v,a)}[axis])
    n=len(P)
    for i in range(n-1):
        for k in range(seg): F.append((i*seg+k,(i+1)*seg+k,(i+1)*seg+(k+1)%seg,i*seg+(k+1)%seg)[::-1])
    F.append(tuple(range(seg))[::-1][::1]); F.append(tuple((n-1)*seg+k for k in range(seg)))
    return pmesh(V,F,name,mat,par,c,ang)
def pmesh(V,F,name,mat,par=None,c=(0,0,0),ang=32,smooth=True):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple((v[i]+c[i])*S for i in range(3)) for v in V],[],F); me.update()
    import bmesh; b=bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); b.free()
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(ang))
    me.materials.append(mat); return link(bpy.data.objects.new(name,me),par)
def plate(pts,t0,t1,name,mat,par=None,plane='xz',bevel=.6,holes=(),c=(0,0,0)):
    """flat part: outline with real holes, bevelled edge"""
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; bv=min(bevel,abs(t1-t0)/2-.01); cu.extrude=(abs(t1-t0)/2-bv)*S; cu.bevel_depth=bv*S; cu.bevel_resolution=2; cu.offset=-bv*S
    for ring in [pts,*holes]:
        s=cu.splines.new('POLY'); s.points.add(len(ring)-1); s.use_cyclic_u=True
        for p,q in zip(s.points,ring): p.co=(q[0]*S,q[1]*S,0,1)
    o=link(bpy.data.objects.new(name,cu)); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    m=(t0+t1)/2; M={'xz':Matrix(((1,0,0,0),(0,0,-1,m*S),(0,1,0,0),(0,0,0,1))),'xy':Matrix.Translation((0,0,m*S)),'yz':Matrix(((0,0,1,m*S),(1,0,0,0),(0,1,0,0),(0,0,0,1)))}[plane]
    me.transform(Matrix.Translation(Vector(c)*S)@M); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(30)); me.materials.clear(); me.materials.append(mat); return link(bpy.data.objects.new(name,me),par)
def circ(r,n=72,c=(0,0),a0=0): return [(c[0]+r*math.cos(a0+2*math.pi*i/n),c[1]+r*math.sin(a0+2*math.pi*i/n)) for i in range(n)]
# ---------- materials
def srgb(h): c=[int(h[i:i+2],16)/255 for i in(1,3,5)]; return tuple(((v+.055)/1.055)**2.4 if v>.04045 else v/12.92 for v in c)
def mat(name,col,rough=.4,metal=0,bump=0,scale=60,coat=0,var=.0,emit=0,aniso=0):
    if name in bpy.data.materials: return bpy.data.materials[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']; c=srgb(col) if isinstance(col,str) else col
    b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.12; b.inputs['Anisotropic'].default_value=aniso
    if emit: b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=emit
    tc=N.new('ShaderNodeTexCoord')
    if bump:
        n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=2; L.new(tc.outputs['Object'],n.inputs['Vector']); q=N.new('ShaderNodeBump'); q.inputs['Strength'].default_value=bump; q.inputs['Distance'].default_value=.004; L.new(n.outputs[0],q.inputs['Height']); L.new(q.outputs[0],b.inputs['Normal'])
    if var:
        n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.2; n.inputs['Detail'].default_value=6; L.new(tc.outputs['Object'],n.inputs['Vector']); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.3; r.inputs[2].default_value=.7; r.inputs[3].default_value=rough-var; r.inputs[4].default_value=rough+var; L.new(n.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs['Roughness'])
    return m
BLUE='#1842b4'
def M(k):
    return {'blue':lambda:mat('blue',BLUE,.36,bump=.10,scale=130,var=.05),
     'rubber':lambda:mat('rubber','#25282c',.58,bump=.16,scale=120,var=.04),
     'dark':lambda:mat('dark','#24272b',.42,bump=.10,scale=130,var=.05),
     'mid':lambda:mat('mid','#5b6167',.42,bump=.08,scale=130,var=.05),
     'light':lambda:mat('light','#c9ced2',.38,bump=.06,scale=130),
     'steel':lambda:mat('steel',(.62,.64,.66),.24,1,var=.08,aniso=.4),
     'alu':lambda:mat('alu',(.66,.68,.70),.36,1,bump=.10,scale=160,var=.08),
     'black':lambda:mat('black',(.035,.037,.042),.30,1,var=.08),
     'cast':lambda:mat('cast',(.24,.25,.265),.42,1,bump=.10,scale=170,var=.03),
     'carb':lambda:mat('carb',(.30,.31,.33),.30,1),
     'brass':lambda:mat('brass',(.75,.55,.25),.28,1),
     'wood':lambda:mat('wood','#b98a55',.6),
     'white':lambda:mat('white','#eef1f3',.4),
     'led':lambda:mat('led','#dff3ff',.2,emit=2.5),
     'green':lambda:mat('green','#53e07a',.3,emit=1.6),
     'glass':lambda:mat('glass','#d9e4ea',.08,coat=1),
     'hole':lambda:mat('hole','#08090a',.8)}[k]()
def font(sz,w=800):
    f=ImageFont.truetype(FONT,sz); f.set_variation_by_axes([w]); return f
def printed(base,labels,rect,name,col='#f3f6f8',px=9):
    """copy of a material with text printed on both sides; labels: (text,x,z,height mm,weight[,colour])"""
    x0,z0,x1,z1=rect; W,Hh=int((x1-x0)*px),int((z1-z0)*px); ims=[]
    for flip in(0,1):
        im=Image.new('L',(W,Hh),0)
        for l in labels:
            t,x,z,h,w=l[:5]; f=font(int(h*px*1.42),w); bb=f.getbbox(t); tw,th=bb[2]-bb[0],bb[3]-bb[1]; g=Image.new('L',(tw,th),0); ImageDraw.Draw(g).text((-bb[0],-bb[1]),t,fill=255,font=f)
            if flip: g=g.transpose(Image.FLIP_LEFT_RIGHT)
            im.paste(g,(int((x-x0)*px-tw/2),int((z1-z)*px-th/2)),g)
        p=f'/tmp/lab_{name}_{flip}.png'; im.convert('RGB').save(p); i=bpy.data.images.load(p); i.pack(); i.colorspace_settings.name='Non-Color'; ims.append(i)
    m=M(base).copy(); m.name=f'{base}_{name}'; N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']; g=N.new('ShaderNodeNewGeometry'); tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'],sp.inputs[0])
    def mr(o,a,c): r=N.new('ShaderNodeMapRange'); r.clamp=False; r.inputs[1].default_value=a*S; r.inputs[2].default_value=c*S; L.new(o,r.inputs[0]); return r.outputs[0]
    cb=N.new('ShaderNodeCombineXYZ'); L.new(mr(sp.outputs[0],x0,x1),cb.inputs[0]); L.new(mr(sp.outputs[2],z0,z1),cb.inputs[1]); T=[]
    for i in ims: t=N.new('ShaderNodeTexImage'); t.image=i; t.extension='CLIP'; L.new(cb.outputs[0],t.inputs[0]); T.append(t)
    gt=N.new('ShaderNodeMath'); gt.operation='GREATER_THAN'; gt.inputs[1].default_value=0; L.new(sp.outputs[1],gt.inputs[0]); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(gt.outputs[0],mx.inputs[0]); L.new(T[0].outputs[0],mx.inputs[6]); L.new(T[1].outputs[0],mx.inputs[7])
    m2=N.new('ShaderNodeMix'); m2.data_type='RGBA'; L.new(mx.outputs[2],m2.inputs[0]); m2.inputs[6].default_value=b.inputs['Base Color'].default_value; m2.inputs[7].default_value=(*srgb(col),1); L.new(m2.outputs[2],b.inputs['Base Color']); return m
def text(t,h,mat_,par,loc,rot,ex=.12,w=None):
    f=bpy.data.fonts.get('SofiaX') 
    if not f:
        f=bpy.data.fonts.load(os.path.join(HERE,'../fonts/bold.ttf')); f.name='SofiaX'
    c=bpy.data.curves.new('t','FONT'); c.body=t; c.font=f; c.size=h*1.42*S; c.extrude=ex*S; c.align_x='CENTER'; c.align_y='CENTER'; c.materials.append(mat_); o=link(bpy.data.objects.new('t',c),par); o.location=[v*S for v in loc]; o.rotation_euler=rot; return o
def screw(par,x,y,z,r=3.1,sgn=None):
    s=sgn or (1 if y>0 else -1); lathe([(0,r),(1.2*s,r),(1.6*s,r-.4)],'scr',M('black'),par,'y',(x,y,z),28)
    lathe([(1.0*s,1.5),(1.75*s,1.5)],'scrh',M('hole'),par,'y',(x,y,z),6)
def empty(name): return link(bpy.data.objects.new(name,None))
def reset(): bpy.ops.wm.read_factory_settings(use_empty=True)
