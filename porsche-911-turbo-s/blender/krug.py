"""Круг: 120 кадров, начало в три четверти. Кадры идут через один: сначала грубо, потом точнее."""
exec(open('st.py').read()); studio(); N=120; OUT=W0+'/../f/krug'
seq=[]; [seq.append(i) for st in(40,20,10,5,1) for i in range(0,N,st) if i not in seq]
for i in seq:
    p=f'{OUT}/{i:03d}.png'
    if os.path.exists(p): continue
    t=i/N; az=34+360*t; h=1.95+.45*math.cos(math.radians(az)); orbit(az,8.6,h,60,(0,0,.42)); go(p)
print('ГОТОВО')
