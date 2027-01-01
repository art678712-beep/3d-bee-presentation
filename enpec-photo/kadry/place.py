import numpy as np,sys
from PIL import Image
G='/tmp/claude-0/s/681490529041/scratchpad/gen/';O='/home/user/3d-bee-presentation/enpec-photo/img/'
rng=np.random.default_rng(1)
def smooth(r,k=121):
    p=np.pad(r,((k//2,k//2),(0,0)),'edge'); return np.stack([np.convolve(p[:,i],np.ones(k)/k,'valid') for i in range(3)],1)
def grow(a,l,t,r,b):
    """continue the plain studio background past the edge"""
    h,w=a.shape[:2]; s=50
    if l: L=smooth(a[:,:12].mean(1)); al=np.linspace(0,1,s)[None,:,None]; a[:,:s]=L[:,None]*(1-al)+a[:,:s]*al; a=np.concatenate([np.repeat(L[:,None],l,1),a],1)
    if r: L=smooth(a[:,-12:].mean(1)); al=np.linspace(0,1,s)[None,:,None]; a[:,-s:]=a[:,-s:]*(1-al)+L[:,None]*al; a=np.concatenate([a,np.repeat(L[:,None],r,1)],1)
    if t: L=smooth(a[:12].mean(0)); al=np.linspace(0,1,s)[:,None,None]; a[:s]=L[None]*(1-al)+a[:s]*al; a=np.concatenate([np.repeat(L[None],t,0),a])
    if b: L=smooth(a[-12:].mean(0)); al=np.linspace(0,1,s)[:,None,None]; a[-s:]=a[-s:]*(1-al)+L[None]*al; a=np.concatenate([a,np.repeat(L[None],b,0)])
    return a
def cut(src,box,name,W):
    a=np.asarray(Image.open(G+src).convert('RGB')).astype(float); h,w=a.shape[:2]; x0,y0,x1,y1=map(int,box)
    c=a[max(y0,0):min(y1,h),max(x0,0):min(x1,w)].copy(); g=(max(-x0,0),max(-y0,0),max(x1-w,0),max(y1-h,0)); c=grow(c,*g)
    if any(g): c=c+rng.normal(0,.9,c.shape[:2])[...,None]
    i=Image.fromarray(c.clip(0,255).astype('uint8')); W=min(W,i.width); i=i.resize((W,round(W*i.height/i.width)),3); i.save(O+name+'.webp',quality=86,method=6); print(name,i.size)
def mid(cx,cy,h,r): w=h*r; return cx-w/2,cy-h/2,cx+w/2,cy+h/2
import os;os.makedirs(O,exist_ok=True)
cut('hero.jpg',(-420,-170,2752,1610),'01-wide',2600)
cut('hero.jpg',(548,-310,2639,3402),'01-short',1100)
cut('hero.jpg',(800,-420,2390,-420+1590*844/390),'01-tall',1200)
cut('hero.jpg',mid(1592,812,1640,2),'18',2200); cut('hero.jpg',mid(1592,812,2100,.8),'18-tall',1100)
cut('hero.jpg',mid(1500,340,600,2),'22',1600); cut('hero.jpg',mid(1450,350,690,.8),'22-tall',900)
cut('driver.jpg',mid(1290,950,1800,2),'04',2200); cut('driver.jpg',mid(1290,950,1880,.8),'04-tall',1100)
cut('driver.jpg',mid(1250,540,680,2),'08',1600); cut('driver.jpg',mid(1180,560,760,.8),'08-tall',900)
from PIL import ImageFilter,ImageDraw
def soft(size,box,r,b): m=Image.new('L',size,0); ImageDraw.Draw(m).rounded_rectangle(box,r,fill=255); return m.filter(ImageFilter.GaussianBlur(b))
k=1024/665
# saw case: round pins in place of the flat American one
s=Image.open(G+'c-saw2.png'); v=Image.open(G+'c-driver.png').convert('RGB')
b=[int(t*k) for t in(181,485.5,194,511)]; s.paste(Image.new('RGB',s.size,(14,14,15)),(0,0),soft(s.size,b,3,1.2))
dr=Image.open(G+'c-drill.png').convert('RGB'); pin=dr.crop([int(t*k) for t in(262.2,519,267.8,540)])
for x in(227.2,245): v.paste(pin,(int(x*k),int(496*k)),soft(pin.size,(1,0,pin.width-2,pin.height-2),1,.6))
v.save(G+'c-driver2.png')
for x in(182.5,193): s.paste(pin,(int(x*k),int(486*k)),soft(pin.size,(1,0,pin.width-2,pin.height-2),1,.6))
s.save(G+'c-saw3.png')
# saw: close the stray hole in the blade
a=Image.open(G+'saw.png').convert('RGB'); q=a.crop((570,652,604,690)); a.paste(q,(600,652),soft(q.size,(4,4,q.width-4,q.height-4),8,3)); a.save(G+'saw2.png')
full=lambda n,o,W=1600:cut(n,(0,0)+Image.open(G+n).size,o,W)
full('trio.png','02',2400)
for n,o,x in(('w-driver','03',470),('w-saw','10',330),('w-drill','17',600)): full(n+'.png',o); cut(n+'.png',(x,0,x+714,864),o+'-tall',900)
full('c-driver2.png','09');full('c-saw3.png','16');full('c-drill.png','23')
for n in range(24,31): full(f'{n}.png',str(n))
cut('saw2.png',mid(615,455,760,2),'11',1600);cut('saw2.png',mid(615,455,1310,.8),'11-tall',1000)
cut('w-saw.png',mid(720,455,390,2),'15',1600);cut('w-saw.png',mid(700,440,480,.8),'15-tall',900)
cut('f-driver.png',mid(512,520,1000,2),'05',1600);cut('f-driver.png',mid(512,520,1060,.8),'05-tall',1000)

cut('26.png',(-20,-50,1104,1074),'26',1024)
w=np.asarray(Image.open(G+'28.png').convert('RGB')).astype(float); g=w.mean(2,keepdims=True); d=((110-g)/60).clip(0,1); o=((w.max(2,keepdims=True)-w.min(2,keepdims=True))<45)*1.; w=w*(1-d*o)+(g*1.12+3)*d*o
Image.fromarray(w.clip(0,255).astype('uint8')).save(O+'28.webp',quality=86,method=6)
