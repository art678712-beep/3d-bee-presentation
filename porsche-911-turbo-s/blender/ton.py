"""Синий пол спокойнее: темнее и глубже. Вес считается по кадру серебристой машины, поэтому синий кузов не страдает"""
import numpy as np; from PIL import Image
def ves(im):
    a=np.asarray(im,np.float32)/255; r,g,b=a[...,0],a[...,1],a[...,2]; s=(b-r)/np.maximum(b,.02); t=np.clip((s-.42)/.36,0,1); u=np.clip((b-.06)/.12,0,1); return (t*t*(3-2*t)*u)[...,None]
def ton(im,w=None):
    a=np.asarray(im,np.float32)/255; w=ves(im) if w is None else w; y=(a@np.array([.2126,.7152,.0722],np.float32))[...,None]; n=(y+(a-y)*.82)*.62
    return Image.fromarray(np.uint8(np.clip(a+(n-a)*w,0,1)*255+.5))
