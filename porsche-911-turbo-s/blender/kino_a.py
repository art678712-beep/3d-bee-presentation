"""Вступление: ночная дорога в лоб, 72 кадра 24 к/с"""
import os; os.environ['MOOD']='night'; exec(open('noch_t.py').read()); OUT=os.environ.get('OUT','../f/kino'); N=72; drive(24,N)
POR=E('H',9)>E('W',16); cam.sensor_fit='HORIZONTAL' if POR else 'AUTO'
KA=[int(x) for x in os.environ['KADRY'].split(',')] if 'KADRY' in os.environ else [i for st in(8,1) for i in range(0,N,st)]
for i in KA:
    f=f'{OUT}/{"p" if POR else "a"}{i:03d}.png'
    if os.path.exists(f): continue
    u=i/(N-1); look((12.5-3.6*u,1.35-.35*u,.60),(0,(.22-.05*u) if not POR else .05,.70 if not POR else .86),52 if not POR else 114); S.frame_set(i); go(f)
print('ГОТОВО')
