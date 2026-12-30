"""Конфигуратор: 7 цветов x 2 ракурса целиком; диски/суппорты/кожа — только окно с ними"""
exec(open('st.py').read()); studio(); from bpy_extras.object_utils import world_to_camera_view as wv; import json
OUT=os.environ.get('OUT','../f/cvet'); os.makedirs(OUT,exist_ok=True); V=dict(front=(36,8.6,1.55,60,(-.05,0,.50)),rear=(143,8.6,1.75,60,(.05,0,.50)))
def reg(pts):
    a=[wv(S,co,Vector(p)) for p in pts]; W_,H_=r.resolution_x,r.resolution_y; f=lambda v,n:max(0,min(1,round(v*n/8)*8/n)); return f(min(c.x for c in a)-.006,W_),f(max(c.x for c in a)+.006,W_),f(min(c.y for c in a)-.01,H_),f(max(c.y for c in a)+.01,H_)
def wh(x,s=1): return [(x+dx,s*y,z) for dx in(-.37,.37) for y in(.62,.97) for z in(-.02,.74)]
CAB=[(x,y,z) for x in(-1.55,1.0) for y in(-.80,.80) for z in(.62,1.32)]
def part(p,R):
    if os.path.exists(p): return
    r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=R; go(p); r.use_border=False
M={}
for v,(az,d,h,l,to) in V.items():
    orbit(az,d,h,l,to); bpy.context.view_layer.update(); A,B,C=reg(wh(1.215)),reg(wh(-1.235)),reg(CAB); M[v]=dict(a=A,b=B,c=C)
    json.dump(M,open(OUT+'/okna.json','w'))
    for k in PAINTS:
        p=f'{OUT}/{v}-{k}.png'
        if not os.path.exists(p): paint(k); go(p)
    paint('silver')
    for a in RIMS:
        for b in CALS:
            if (a,b)==('black','yellow'): continue
            rims(a); cal(b); part(f'{OUT}/{v}-a-{a}-{b}.png',A); part(f'{OUT}/{v}-b-{a}-{b}.png',B)
    rims('black'); cal('yellow')
    for a in LEA:
        if a!='bordeaux': leather(a); part(f'{OUT}/{v}-c-{a}.png',C)
    leather('bordeaux')
print('ГОТОВО')
