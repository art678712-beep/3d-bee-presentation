"""renders (transparent PNG) -> webp on the page colour. python pack.py SEQ_DIR STILL_DIR HERO_DIR"""
import sys,os,glob; from PIL import Image,ImageDraw,ImageFont; import numpy as np
from concurrent.futures import ThreadPoolExecutor
seq,still,hero=sys.argv[1:4]; H=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(H,'../img'); WALL=(0xe3,0xe2,0xde); SHEET=(0xf3,0xf2,0xef)
def flat(p,bg,feather=False,crop=None,sh=1):
    a=np.asarray(Image.open(p).convert('RGBA')).astype(np.float32)/255; al=a[...,3:]; al=np.where((a[...,:3].max(-1,keepdims=True)<.03)&(al<.9),al*sh,al)   # sh: how strong the shadow is
    if feather:                                            # the shadow melts into the page before the picture ends
        n=a.shape[0]; q=(np.arange(n)-n/2+.5)/(n/2); r=np.sqrt(q[:,None]**2+q[None,:]**2); e=np.clip((1.0-r)/.42,0,1); e=e*e*(3-2*e); al=np.where(al>.97,al,np.clip(al-.035,0,1)*e[...,None])
    b=np.array(bg,np.float32)/255; im=Image.fromarray(((a[...,:3]*al+b*(1-al))*255+.5).astype(np.uint8)); return im.crop(crop) if crop else im
def save(im,n,q): os.makedirs(os.path.dirname(f'{OUT}/{n}'),exist_ok=True); im.save(f'{OUT}/{n}.webp',quality=q,method=6)
J=[]
for p in glob.glob(f'{seq}/*/*.png'): J.append(lambda p=p:save(flat(p,WALL,True,sh=.4+.6*min(1,max(0,(int(os.path.basename(p)[:-4])-38)/10))),p.split('/')[-2]+'/'+os.path.basename(p)[:-4],82))
for p in glob.glob(f'{still}/*.png'):
    k,r=os.path.basename(p)[:-4].split('_',1); J.append(lambda p=p,k=k,r=r:save(flat(p,SHEET,sh=.65),{'cards':'card-','close':'close-','items':'item-'}[k]+r.replace('_','-'),84))
for n in('hero-w','hero-p'):
    p=f'{hero}/{n}.png'
    if os.path.exists(p): J.append(lambda p=p,n=n:save(Image.open(p).convert('RGB'),n,84))
list(ThreadPoolExecutor(4).map(lambda f:f(),J)); i=Image.new('RGB',(64,64),(0x18,0x42,0xb4)); d=ImageDraw.Draw(i)
for y,w in((14,36),(28,28),(42,36)): d.rounded_rectangle((14,y,14+w,y+8),2,fill='white')
i.save(f'{OUT}/icon.png'); print(len(J),'files')
