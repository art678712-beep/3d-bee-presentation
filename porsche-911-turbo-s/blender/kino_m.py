"""Макро для вступления: жалюзи, фара загорается, задняя полоса. 12 к/с, 20 кадров"""
exec(open('stills.py').read()); N=20; OUT=os.environ.get('OUT','../f/kino'); SM=lambda x:(lambda t:t*t*(3-2*t))(max(0,min(1,x))); BASE={l.name:l.energy for l in D.lights}
def reset():
    for l in D.lights: l.energy=BASE.get(l.name,l.energy)
def m_krylo(u): reset(); pw('key',.10); pw('pool',.05); pw('roof',.5); pw('tail',1.3); REAR.inputs[1].default_value=1.2; eye((-3.45+.25*u,1.25-.5*u,1.34),(-1.95,.25-.45*u,.93),70,4)
def m_fara(u): reset(); pw('key',.05+.05*u); pw('pool',.05); pw('roof',.5); pw('nose',.8); LED.inputs[1].default_value=26*SM((u-.28)/.10)*(1-.75*(.40<u<.46)); eye((3.05,1.45-.25*u,.78),(1.74,.60,.63),82-6*u,4.5)
def m_korma(u): reset(); pw('key',.02); pw('roof',.25); pw('pool',.10); pw('tail',.25); w=SM((u-.12)/.3); REAR.inputs[1].default_value=9*w; eye((-5.2+.35*u,-1.6+.7*u,.80),(-2.0,0,.72),62)
FR=[int(x) for x in os.environ['KADRY'].split(',')] if 'KADRY' in os.environ else range(N)
for n,f in(('b',m_fara),('c',m_krylo),('d',m_korma)):
    for i in FR:
        p=f'{OUT}/{n}{i:03d}.png'
        if not os.path.exists(p): f(i/(N-1)); go(p)
print('ГОТОВО')
