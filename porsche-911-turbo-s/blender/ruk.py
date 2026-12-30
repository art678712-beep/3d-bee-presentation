"""Вид водителя на закате: 4 кожи, экран и телефон; CHTO=d — петля дороги 36 кадров"""
import os; os.environ['MOOD']=os.environ.get('MOOD','dusk'); exec(open('noch_t.py').read()); OUT=os.environ.get('OUT','../f'); KA=[int(x) for x in os.environ['KADRY'].split(',')] if 'KADRY' in os.environ else range(36)
drive(16.,36,0,loop=round(24/.355/6.283))
if os.environ.get('CHTO','ruk')=='ruk':
    S.frame_set(9); D.lights['cab'].energy=E('CABR',9); LED.inputs[1].default_value=0
    area('dash',(-.35,0,1.12),(.6,0,.72),.3,1.2,E('DSH',7),(1.,.86,.74))
    for pr in('','p'):
        r.resolution_x,r.resolution_y=(E('W',1600),E('H',900)) if not pr else (E('H',900),E('W',1600)); cam.sensor_fit='HORIZONTAL' if pr else 'AUTO'; look((-.32,.36,1.02),(2.,.29,.93 if not pr else .90),20 if not pr else 23)
        for c in ([os.environ['CL']] if 'CL' in os.environ else LEA):
            f=f'{OUT}/mech/ruk{pr}-{c}.png'
            if not os.path.exists(f): leather(c); go(f)
else:
    for pr in ('','p'):
        r.resolution_x,r.resolution_y=(E('W',1280),E('H',720)) if not pr else (E('H',720),E('W',1280)); cam.sensor_fit='HORIZONTAL' if pr else 'AUTO'
        look((-6.9,3.3,.62),(-.25,.05,.74),52) if not pr else look((-8.6,3.0,.80),(-.1,.0,1.25),60)
        for i in KA:
            f=f'{OUT}/doroga/{pr or "b"}{i:03d}.png'
            if not os.path.exists(f): S.frame_set(i); go(f)
print('ГОТОВО')
