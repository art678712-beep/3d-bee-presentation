"""Срез: 70 кадров грубо -> точно; заодно точки подписей и рамка машины"""
exec(open('srez.py').read()); import json; from bpy_extras.object_utils import world_to_camera_view as wv
OUT='../f/srez'; P=dict(front=(1.35,.35,.50),shaft=(.15,.0,.30),pdk=(-.70,.0,.38),engine=(-1.62,.0,.50))
V=[(sx*2.27,sy*(.95+.42*(sy>0)),z) for sx in(-1,1) for sy in(-1,1) for z in(0.,1.0)]+[(-.2,.5,1.3),(-.2,-.5,1.3)]
q=lambda p:[round(v,4) for v in(lambda c:(c.x,1-c.y))(wv(S,co,Vector(p)))]
if not os.path.exists(OUT+'/pts.json'):
    J=dict(box=[],pts={k:[] for k in P})
    for i in range(NF):
        pose(i); bpy.context.view_layer.update(); a=[q(v) for v in V]; J['box'].append([min(x for x,_ in a),min(y for _,y in a),max(x for x,_ in a),max(y for _,y in a)]); [J['pts'][k].append(q(p)) for k,p in P.items()]
    json.dump(J,open(OUT+'/pts.json','w'))
seq=[]; [seq.append(i) for st in(16,8,4,2,1) for i in range(0,NF,st) if i not in seq]
for i in seq:
    if not os.path.exists(f'{OUT}/{i:03d}.png'): pose(i); go(f'{OUT}/{i:03d}.png')
print('ГОТОВО')
