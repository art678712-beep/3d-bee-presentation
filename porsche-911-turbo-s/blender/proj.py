"""Рамка машины в каждом кадре круга (доли кадра)"""
exec(open('st.py').read()); import json,numpy as np
V=[]
for o in CAR:
    n=len(o.data.vertices); a=np.empty(n*3); o.data.vertices.foreach_get('co',a); V.append(a.reshape(-1,3)[::25])
V=np.concatenate(V); H=np.c_[V,np.ones(len(V))]; r.resolution_x,r.resolution_y=1600,900
def box():
    bpy.context.view_layer.update(); M=np.array(cam.id_data.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(),x=1600,y=900) if 0 else co.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(),x=1600,y=900))@np.array(co.matrix_world.inverted()); p=H@M.T; x=p[:,0]/p[:,3]*.5+.5; y=.5-p[:,1]/p[:,3]*.5; return [round(float(v),4) for v in(x.min(),y.min(),x.max(),y.max())]
B=[]
for i in range(120): az=34+3*i; orbit(az,8.6,1.95+.45*math.cos(math.radians(az)),60,(0,0,.42)); B.append(box())
json.dump(B,open('box.json','w')); print(B[0],B[30],B[48])
