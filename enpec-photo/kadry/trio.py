import numpy as np
from PIL import Image,ImageFilter
G='/tmp/claude-0/s/681490529041/scratchpad/gen/'
def ratio(n,box):
    """photo divided by its own plain background: tool and its shadow stay, studio falls away"""
    a=np.asarray(Image.open(G+n).convert('RGB')).astype(float)/255; h,w=a.shape[:2]
    y,x=np.mgrid[0:h,0:w]; y=y/h-.5; x=x/w-.5
    lum=a.mean(2); m=np.zeros((h,w),bool); X0,Y0,X1,Y1=box
    m[:]=1; m[max(Y0-20,0):Y1+60,max(X0-40,0):X1+120]=0; m&=lum>.6
    B=np.stack([np.ones_like(x),x,y,x*x,y*y,x*y,y**3,x**3],2)
    s=B[m][::37]; out=np.empty_like(a)
    for c in range(3): k,*_=np.linalg.lstsq(s,a[...,c][m][::37],rcond=None); out[...,c]=B@k
    return (a/out.clip(.3,1)).clip(0,1.0)
W,H=2752,1548; pm=2.75
# one studio background
yy=np.linspace(0,1,H)[:,None]; xx=np.linspace(0,1,W)[None]
base=.845+.075*np.clip((yy-.45)/.55,0,1)**.8+.02*xx; can=np.stack([base*1.0,base*.985,base*.968],2)
rng=np.random.default_rng(2)
def put(n,box,ppm,cx,floor):
    global can
    r=ratio(n,box); s=pm/ppm; im=[Image.fromarray((r[...,c]*65535).astype('uint16').astype('int32'),'I').convert('F').resize((round(r.shape[1]*s),round(r.shape[0]*s)),3) for c in range(3)]
    r=np.stack([np.asarray(i) for i in im],2)/65535; r=r.clip(0,1)
    h,w=r.shape[:2]; f=np.ones((h,w)); e=int(60)
    ramp=np.clip(np.arange(w)/e,0,1); f*=np.minimum(ramp,ramp[::-1]); rv=np.clip(np.arange(h)/e,0,1); f*=np.minimum(rv,rv[::-1])[:,None]
    r=1-(1-r)*f[...,None]; r=np.where(r.min(2,keepdims=True)>.985,1,r)
    x=round(cx-(box[0]+box[2])/2*s); y=round(floor-box[3]*s)
    X0,Y0,X1,Y1=max(x,0),max(y,0),min(x+w,W),min(y+h,H); can[Y0:Y1,X0:X1]*=r[Y0-y:Y1-y,X0-x:X1-x]
F=1130
put('driver.jpg',(630,230,1950,1660),6.3,398,F)
put('saw2.png',(130,140,1100,770),2.77,1284,F)
put('hero.jpg',(860,160,2326,1450),5.3,2262,F)
can+=rng.normal(0,.0035,(H,W))[...,None]
o=Image.fromarray((can.clip(0,1)*255).astype('uint8')); o.save(G+'trio.png'); o.resize((1376,774),3).save(G+'trio-s.png')
