import bpy,json,numpy as np
D=bpy.data; [D.objects.remove(o) for o in list(D.objects)]
j=json.load(open('geo.meta.json')); B=open('geo.bin','rb').read(); q=j['q']
col=bpy.context.scene.collection
for p in j['parts']:
    P=np.frombuffer(B,np.int16,p['nv']*4,p['P']).reshape(-1,4)[:,:3]/q; N=np.frombuffer(B,np.int8,p['nv']*4,p['N']).reshape(-1,4)[:,:3].astype(float); I=np.frombuffer(B,np.uint32,p['ni'],p['I']).reshape(-1,3)
    N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-6)
    I=I[(I[:,0]!=I[:,1])&(I[:,1]!=I[:,2])&(I[:,0]!=I[:,2])]
    # сварить точки с одинаковым местом
    key=np.round(P*q).astype(np.int64); u,inv=np.unique(key,axis=0,return_inverse=True); inv=inv.reshape(-1); T=inv[I]; ok=(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2]); T=T[ok]; I=I[ok]
    _,f=np.unique(np.sort(T,1),axis=0,return_index=True) if p['m']!='windows' else (0,np.arange(len(T))); f=np.sort(f); T=T[f]; I=I[f]
    me=D.meshes.new(p['m']); me.from_pydata((u/q).tolist(),[],T.tolist()); 
    m=D.materials.get(p['m']) or D.materials.new(p['m']); me.materials.append(m)
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if len(me.polygons)==len(T): me.normals_split_custom_set(N[I.reshape(-1)].tolist())
    o=D.objects.new(p['m']+('_door' if p['p']=='door' else ''),me); o['door']=p['p']=='door'; col.objects.link(o)
    print(p['m'],p['p'],len(u),len(T),np.round((u/q).min(0),2),np.round((u/q).max(0),2))
bpy.context.scene['hinge']=j['hinge']; bpy.ops.wm.save_as_mainfile(filepath='car0.blend')
