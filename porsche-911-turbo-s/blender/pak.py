"""Готовит кадры для сайта: png -> webp, пачки кадров, i/kadry.js. Запуск: python3 pak.py"""
import os,json,base64,sys,subprocess; from PIL import Image,ImageChops,ImageFilter,ImageStat; from concurrent.futures import ThreadPoolExecutor
S='/tmp/claude-0/s/494463264374/scratchpad/'; F=S+'f/'; T=S+'webp2/'; O=S+'site/i/'; K={}; from ton import ton,ves; ST=os.path.getmtime(S+'b/ton.py'); TN=('krug','srez','dver','dverp','st','cvet'); WV={}
def wcv(k):
    if k not in WV: WV[k]=ves(Image.open(f'{F}cvet/{k}-silver.png').convert('RGB'))
    return WV[k]
def sv(src,dst,w,q):
    if os.path.exists(dst) and os.path.getmtime(dst)>max(os.path.getmtime(src),ST if src[len(F):].split('/')[0] in TN else 0): return
    os.makedirs(os.path.dirname(dst),exist_ok=True)
    try: im=Image.open(src).convert('RGB')
    except Exception: return
    d=src[len(F):].split('/'); v=d[-1][:-4].split('-')
    if d[0] in TN: im=ton(im,wcv(v[0]) if d[0]=='cvet' and v[0] in('front','rear') else None)
    if im.width!=w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save(dst,'WEBP',quality=q,method=5)
def sq(n,tot,pat,big,small,q,**x):
    L=[i for i in range(tot) if os.path.exists(F+pat%i)]
    if not L: return
    with ThreadPoolExecutor(3) as ex: [ex.submit(sv,F+pat%i,f'{T}{n}/{z}/{i:03d}.webp',w,q-(6 if z=='s' else 0)) for i in L for z,w in((('l',big),('s',small)) if big else (('s',small),))]
    L=[i for i in L if os.path.exists(f'{T}{n}/s/{i:03d}.webp')]; G=[]; seen=set()
    for s in(10**6,8,4,2,1):
        g=[v for j,v in enumerate(L) if j%s==0 and v not in seen]; seen|=set(g)
        if g: G.append(g)
    PK=dict(l=[],s=[]); os.makedirs(O+'p',exist_ok=True)
    for z in(('l','s') if big else ('s',)):
        k=0
        for g in G:
            for c in [g[i:i+15] for i in range(0,len(g),15)]:
                open(f'{O}p/{n}-{z}{k}.json','w').write(json.dumps([base64.b64encode(open(f'{T}{n}/{z}/{v:03d}.webp','rb').read()).decode() for v in c],separators=(',',':'))); PK[z].append(c); k+=1
    K[n]=dict(n=tot,list=L,p=PK,**x)
B=json.load(open(S+'b/box.json')); sq('krug',120,'krug/%03d.png',1600,1120,76,box=B)
P=json.load(open(F+'srez/pts.json')) if os.path.exists(F+'srez/pts.json') else {}
sq('srez',70,'srez/%03d.png',1600,1120,76,**P); sq('dver',36,'dver/%03d.png',1600,1120,78,box=[[.12,.1,.88,.9]]); sq('dverp',36,'dverp/%03d.png',0,810,74,w=9,h=16)
sq('doroga',36,'doroga/b%03d.png',1280,960,72,box=[[.25,.3,.95,.8]]); sq('dorogap',36,'doroga/p%03d.png',0,720,70,w=9,h=16)
for d,big,small,q in(('st',1760,960,82),('cvet',1600,1000,84),('mech',1600,0,82)):
    for f in sorted(os.listdir(F+d)) if os.path.isdir(F+d) else []:
        if not f.endswith('.png'): continue
        n=f[:-4]; v=n.split('-')
        if d=='cvet' and len(v)>2: continue
        w=900 if d=='mech' and v[0].endswith('p') and v[0]!='p' else big; sv(F+d+'/'+f,f'{O}{d}/{n}.webp',w,q)
        if small: sv(F+d+'/'+f,f'{O}{d}/{n}-s.webp',small,q-6)
# слои конфигуратора: прозрачно там, где ничего не изменилось
OK={}
if os.path.exists(F+'cvet/okna.json'):
    M=json.load(open(F+'cvet/okna.json')); W,H=1600,900
    for f in sorted(os.listdir(F+'cvet')):
        v=f[:-4].split('-')
        if not f.endswith('.png') or len(v)<3: continue
        x0,x1,y0,y1=M[v[0]][v[1]]
        try: im=Image.open(F+'cvet/'+f).convert('RGB'); X,Y=round(x0*W),round((1-y1)*H); b=Image.open(f'{F}cvet/{v[0]}-silver.png').convert('RGB').crop((X,Y,X+im.width,Y+im.height))
        except Exception as e: print(f,e); continue
        B0=Image.open(f'{F}cvet/{v[0]}-silver.png').convert('RGB'); best=None   # Blender иногда сдвигает окно на пиксель: находим точное место
        for dx in(-1,0,1):
            for dy in(-1,0,1):
                e=ImageStat.Stat(ImageChops.difference(im,B0.crop((X+dx,Y+dy,X+dx+im.width,Y+dy+im.height)))).mean; e=sum(e)
                if best is None or e<best[0]: best=(e,X+dx,Y+dy)
        _,X,Y=best; b=B0.crop((X,Y,X+im.width,Y+im.height)); d=ImageChops.difference(im,b); r,g,bb=d.split(); m=ImageChops.lighter(ImageChops.lighter(r,g),bb).point(lambda t:255 if t>16 else 0).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.6))
        e=Image.new('L',im.size,0); e.paste(255,(3,3,im.width-3,round(im.height*(.85 if v[1]!='c' else 1))-3)); m=ImageChops.multiply(m,e.filter(ImageFilter.GaussianBlur(1.5))); im=ton(im,wcv(v[0])[Y:Y+im.height,X:X+im.width]); im.putalpha(m); im.save(f'{O}cvet/{f[:-4]}.webp','WEBP',quality=84,method=5); OK[f[:-4]]=[round(t,5) for t in(X/W,Y/H,im.width/W,im.height/H)]
K['okna']=OK; open(O+'kadry.js','w').write('window.KADRY='+json.dumps(K,separators=(',',':'))+';\n'); print({k:len(v['list']) for k,v in K.items() if 'list' in v},len(OK)); print(subprocess.run(f'du -sh {O}* | tr "\\n" " "',shell=True,capture_output=True,text=True).stdout)
