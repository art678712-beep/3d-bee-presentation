"""Дверь открывается, камера садится за руль. 36 кадров"""
exec(open('stills.py').read()); warm(1.25); [setattr(o,'hide_render',True) for o in CAR if o['door'] and o.name.startswith('windows')]; POR=E('H',9)>E('W',16); cam.sensor_fit='HORIZONTAL' if POR else 'AUTO'; OUT='../f/dverp' if POR else '../f/dver'; OUT=os.environ.get('OUT',OUT); os.makedirs(OUT,exist_ok=True)
SM=lambda x:(lambda t:t*t*(3-2*t))(max(0,min(1,x))); KE,PE=D.lights['key'].energy,D.lights['pool'].energy
K=[(0,(3.6,5.0,1.10),(.1,.2,.60),46),(.38,(1.0,3.1,1.12),(.0,.35,.66),40),(.68,(-.42,1.55,1.10),(.22,.15,.70),29),(1,(-.46,.36,1.0),(.60,.33,.70),25)] if POR else [(0,(3.6,5.0,1.10),(.1,.2,.56),46),(.38,(1.0,3.1,1.12),(.05,.35,.62),34),(.68,(-.35,1.55,1.06),(.30,.15,.70),24),(1,(-.34,.36,.96),(.60,.30,.70),19)]
def cr(p0,p1,p2,p3,t): return .5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3)
def path(u):
    j=max(i for i in range(len(K)-1) if u>=K[i][0]-1e-9); t=(u-K[j][0])/(K[j+1][0]-K[j][0]); g=lambda i:K[max(0,min(len(K)-1,i))]
    return [Vector([cr(g(j-1)[q][x],g(j)[q][x],g(j+1)[q][x],g(j+2)[q][x],t) for x in range(3)]) for q in(1,2)]+[g(j)[3]+(g(j+1)[3]-g(j)[3])*t]
N=36; seq=[]; [seq.append(i) for st in(7,1) for i in range(0,N,st) if i not in seq]
if 'KADRY' in os.environ: seq=[int(x) for x in os.environ['KADRY'].split(',')]
for i in seq:
    f=f'{OUT}/{i:03d}.png'
    if os.path.exists(f): continue
    u=i/(N-1); door(SM((u-.02)/.40)); q=SM(u)*.35+u*.65; D.lights['key'].energy=KE*(1-.8*SM(q/.55)); D.lights['pool'].energy=PE*(1-.7*SM(q/.6)); look(*path(q)); go(f)
print('ГОТОВО')
