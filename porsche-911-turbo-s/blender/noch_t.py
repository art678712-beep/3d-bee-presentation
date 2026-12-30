exec(open('st.py').read()); exec(open('mir.py').read()); world(); 
def light():
    if MOOD=='night':
        sky([(-.02,(.03,.075,.17)),(.06,(.045,.11,.25)),(.25,(.014,.040,.10)),(1,(.002,.006,.018))],.55); area('n1',(3.5,0,5.5),(.8,0,.6),5,3,150,(.35,.62,1.)); area('n2',(-3,5.5,2.6),(0,0,.7),8,.5,170,(.45,.70,1.)); area('n3',(-3,-5.5,2.6),(0,0,.7),8,.5,170,(.45,.70,1.)); heads(75); cabin(1.5)
        LED.inputs[1].default_value=40
    if MOOD=='dusk':
        sky([(-.02,(.52,.30,.24)),(.05,(.42,.27,.28)),(.18,(.14,.16,.30)),(.6,(.03,.05,.12)),(1,(.015,.03,.08))],1.); area('d1',(-3,5.5,2.4),(0,0,.7),8,.7,240,(1.,.66,.48)); area('d2',(-6,-3,3.),(-1,0,.8),4,1,150,(.6,.75,1.)); heads(500); cabin(2)
    if MOOD=='morning':
        sky([(-.02,(.95,.76,.62)),(.05,(.85,.76,.70)),(.16,(.45,.58,.78)),(.5,(.17,.32,.62)),(1,(.09,.19,.46))],.85); su=D.lights.new('sun','SUN'); su.energy=8.; su.angle=.02; su.color=(1.,.74,.50); so=D.objects.new('sun',su); S.collection.objects.link(so); so.rotation_euler=(-Vector((.55,1.,.42))).to_track_quat('-Z','Y').to_euler(); cabin(9)
light(); wheels()
SH=dict(night=((9.5,1.0,.62),(0,.25,.62),52),dusk=((-6.9,3.3,.62),(-.25,.05,.74),52),morning=((6.9,5.2,1.15),(-.2,-.5,.95),40))[MOOD]
if __name__=='__main__' and 'TEST' in os.environ:
    look(*SH); drive(22,60); S.frame_set(10); go(f'../r/m-{MOOD}.png')
