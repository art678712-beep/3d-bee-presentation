"""Крупные планы и салон. NAMES=имя,имя  OUT=папка"""
exec(open('st.py').read()); studio(); OUT=os.environ.get('OUT','../f/st'); os.makedirs(OUT,exist_ok=True)
def eye(p,to,lens,f=None): look(p,to,lens); cam.dof.use_dof=bool(f); cam.dof.aperture_fstop=f or 8; cam.dof.focus_distance=(Vector(to)-Vector(p)).length
def pw(n,k): D.lights[n].energy*=k
IN=[]
def warm(k=.85):
    D.lights['cab'].energy=0
    for i,(x,y,z,sx,sy,p) in enumerate(((.10,0,1.14,.5,1.0,15),(-.55,.0,1.13,.25,1.0,14),(.30,.62,.42,.8,.03,1.6),(.30,-.62,.42,.8,.03,1.6),(.25,0,.30,.5,.5,1.))): IN.append(area(f'in{i}',(x,y,z),(x-.2,y*.2,.5),sx,sy,p*k,(1.,.90,.78) if i!=1 else (.90,.95,1.)))
J={}
def job(f): J[f.__name__]=f; return f
@job
def fara(): pw('key',.42); pw('strip',1.6); LED.inputs[1].default_value=22; eye((2.95,1.75,.80),(1.72,.62,.62),70,5.6)
@job
def koleso(): pw('key',.5); pw('low',2); eye((2.35,2.35,.52),(1.215,.80,.36),78,4)
@job
def vozduh(): pw('key',.45); eye((-2.2,2.9,1.05),(-.92,.86,.68),75,5.6)
@job
def krylo(): eye((-3.6,1.5,1.30),(-2.0,.15,.86),62,5.6)
@job
def korma():
    for n in('key','roof'): pw(n,.05)
    pw('pool',.12); pw('tail',.5); REAR.inputs[1].default_value=9; eye((-5.6,-.9,.55),(-2.0,0,.62),58)
@job
def salon(): warm(); eye((-.70,-.02,1.0),(.55,.05,.70),18)
@job
def siden(): warm(); eye((.30,-.42,.98),(-.75,.28,.58),22)
@job
def shov(): warm(1.); eye((-.10,-.16,.92),(-.50,.33,.72),42,2.8)
@job
def pdk(): warm(1.); eye((-.42,.16,.90),(.18,-.02,.52),32,4)
if __name__=='__main__' and os.environ.get('NAMES'):
    EN={l.name:l.energy for l in D.lights}
    for n in os.environ['NAMES'].split(','):
        if os.path.exists(f'{OUT}/{n}.png'): continue
        for l in D.lights:
            if l.name in EN: l.energy=EN[l.name]
        for o in IN: D.objects.remove(o)
        IN.clear(); REAR.inputs[1].default_value=5; LED.inputs[1].default_value=16; J[n](); go(f'{OUT}/{n}.png')
