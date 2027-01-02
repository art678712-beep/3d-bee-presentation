# единая обработка снимков + список авторов
import sys,glob,json,html,re;sys.path.insert(0,'tools')
import oi,numpy as np
from PIL import Image
OUT='/home/user/3d-bee-presentation/odezhda/site/assets/photo/';import os;os.makedirs(OUT,exist_ok=True)
M={'cotton_origin':'9eac71','cotton_flower':'c74f8c','cotton_boll':'41832a','cotton_harvest':'39e7eb','cotton_gin':'a48ff5','cotton_wear':'60588c',
'linen_origin':'b89ea5','linen_flower':'6f742c','linen_spin':'9d4a49','linen_fabric':'21a0e6','linen_wear':'bc2249',
'wool_origin':'f0706e','wool_sheep':'f679f2','wool_shear':'d8fd87','wool_fleece':'a0a708','wool_spun':'8593c4','wool_wear':'f5110a',
'silk_origin':'d4e794','silk_cocoon':'f3777d','silk_reel':'6b7c01','silk_thread':'e94dec','silk_fabric':'18a371','silk_wear':'612134',
'viscose_origin':'22abbd','viscose_wood':'242967','viscose_wear':'269c32',
'polyester_origin':'3ea7bd','polyester_plant':'26af9f','polyester_bottle':'009477','polyester_waste':'ab4f5a','polyester_wear':'49ff9e',
'o_cashmere':'1443d3','o_hemp':'f72b76','o_nylon':'3cb082','o_acrylic':'f31c69','o_elastane':'ceabb4','o_lyocell':'5efef0','cover_boll':'268557'}
R={r[0][:6]:r for r in oi.rows()};rng=np.random.default_rng(4);meta={}
# обрезка снизу там, где на снимке полоса с подписью
CUT={'cotton_flower':.06,'polyester_bottle':.05,'viscose_wear':0}
for k,i in M.items():
    r=R[i];im=Image.open(oi.dl(r)).convert('RGB');w,h=im.size
    if k=='o_acrylic': im=im.crop((36,36,988,660));w,h=im.size
    if CUT.get(k): im=im.crop((0,0,w,int(h*(1-CUT[k]))))
    a=np.asarray(im).astype(np.float32)/255
    l=a@np.array([.2126,.7152,.0722],np.float32);l=l[...,None]
    a=l+(a-l)*.80                                   # спокойнее цвет
    a=np.clip(a,0,1);a=a*.55+(a*a*(3-2*a))*.45      # мягкий контраст
    a=.022+a*.958                                    # плёночный чёрный
    a*=np.array([1.018,1.0,.968],np.float32)        # одна температура
    a+=(rng.normal(0,1,a.shape[:2])[...,None]*.016*(1-abs(l-.5))).astype(np.float32)
    im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8));im.save(OUT+k+'.webp',quality=80,method=6)
    meta[k]=dict(a=html.unescape(r[6]),t=html.unescape(r[7])[:90],u=r[3],l='CC BY 2.0',lu=r[4],w=im.width,h=im.height)
json.dump(meta,open('ph/meta.json','w'),ensure_ascii=False,indent=0)
open('/home/user/3d-bee-presentation/odezhda/src/photos.js','w').write('// собрано tools/photos.py: автор, название, ссылка, лицензия\nexport const PH='+json.dumps(meta,ensure_ascii=False,indent=0)+';\n')
print(len(meta),{m['lu'] for m in meta.values()});
for k,m in meta.items(): print(k,'|',m['a'],'|',m['t'],'|',m['w'],m['h'])
