"""Мечта: SC=city|garage|gora, все 7 цветов, экран и телефон"""
SCN=__import__('os').environ['SC']
if SCN in('city','garage'): exec(open('st.py').read()); exec(open('gorod.py').read())
else: __import__('os').environ['MOOD']='morning'; exec(open('noch_t.py').read()); drive(26,60); S.frame_set(10)
OUT=os.environ.get('OUT','../f/mech'); K=dict(city=(((6.4,3.7,.72),(-.25,-.25,.70),50),((7.6,4.2,.85),(-.1,-.1,1.15),50)),garage=(((6.6,4.4,1.28),(-.45,-.35,.80),40),((7.2,4.6,1.3),(-.25,-.1,1.0),40)),gora=(((7.4,2.9,.80),(-.2,-.1,1.05),42),((8.4,3.4,.95),(-.1,.05,1.75),42)))[SCN]
for pr,(p,to,l) in(('',K[0]),('p',K[1])):
    r.resolution_x,r.resolution_y=(E('W',1600),E('H',900)) if not pr else (E('H',900),E('W',1600)); cam.sensor_fit='HORIZONTAL' if pr else 'AUTO'; look(p,to,l*(.92 if pr else 1))
    if SCN=='city': cam.dof.use_dof=True; cam.dof.focus_distance=(Vector(to)-Vector(p)).length-1.1; cam.dof.aperture_fstop=.55
    for c in(os.environ['CV'].split(',') if 'CV' in os.environ else PAINTS):
        f=f'{OUT}/{SCN}{pr}-{c}.png'
        if not os.path.exists(f): paint(c); go(f)
print('ГОТОВО')
